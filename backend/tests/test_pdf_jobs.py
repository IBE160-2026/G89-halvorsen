import asyncio
from pathlib import Path
import secrets

import psutil
import pytest

from backend.app import pdf_jobs as jobs
from backend.app.pdf_ipc import PdfFailure, PdfRequest, MAX_IPC_BYTES


def request_id(): return PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))


def adverse(tmp_path, monkeypatch, body):
    worker = tmp_path / "owned_adverse.py"
    worker.write_text("import sys,time,os\n" + body)
    monkeypatch.setattr(jobs, "WORKER", worker)


@pytest.mark.parametrize("case,code", [("partial", "ipc"), ("oversize", "ipc"), ("noisy", "worker"), ("crash", "worker"), ("hang", "timeout"), ("rss", "memory"), ("monitor", "monitor")])
def test_adverse_child_invalidated_reaped_released(tmp_path, monkeypatch, case, code):
    async def scenario():
        invalidated, children = [], []
        original = asyncio.create_subprocess_exec
        async def launch(*args, **kwargs):
            child = await original(*args, **kwargs)
            children.append(child)
            return child
        monkeypatch.setattr(asyncio, "create_subprocess_exec", launch)
        body = {"partial": "sys.stdout.write('{')", "oversize": f"sys.stdout.write('x'*{MAX_IPC_BYTES + 1})",
                "noisy": "sys.stderr.write('owned-private-sentinel'*10000); sys.stderr.flush(); time.sleep(10)",
                "crash": "sys.exit(9)", "hang": "time.sleep(10)", "rss": "time.sleep(10)", "monitor": "time.sleep(10)"}[case]
        adverse(tmp_path, monkeypatch, body)
        if case == "hang": monkeypatch.setattr(jobs, "LIFETIME_SECONDS", .15)
        if case == "rss": monkeypatch.setattr(jobs, "live_rss", lambda _: jobs.MAX_RSS_BYTES)
        if case == "monitor":
            def fail(_): raise psutil.AccessDenied()
            monkeypatch.setattr(jobs, "live_rss", fail)
        async def invalidate(): invalidated.append(True)
        start = asyncio.get_running_loop().time()
        with pytest.raises(PdfFailure) as failure:
            await jobs.extract_pdf(tmp_path, request_id(), invalidate=invalidate)
        assert failure.value.code == code and str(failure.value) == code
        assert invalidated and children[0].returncode is not None
        assert not psutil.pid_exists(children[0].pid)
        assert asyncio.get_running_loop().time() - start < 5
        assert children[0].stdout._transport.is_closing()
        assert not children[0].stdout._buffer
        assert not children[0].stderr._buffer
    asyncio.run(scenario())


def test_cancellation_during_launch_adopts_then_reaps(tmp_path, monkeypatch):
    async def scenario():
        adverse(tmp_path, monkeypatch, "time.sleep(10)")
        launching, release, children, invalid = asyncio.Event(), asyncio.Event(), [], []
        original = asyncio.create_subprocess_exec
        async def launch(*args, **kwargs):
            child = await original(*args, **kwargs)
            children.append(child)
            launching.set()
            await release.wait()
            return child
        monkeypatch.setattr(asyncio, "create_subprocess_exec", launch)
        async def invalidate(): invalid.append(True)
        task = asyncio.create_task(jobs.extract_pdf(tmp_path, request_id(), invalidate=invalidate))
        await launching.wait()
        task.cancel()
        await asyncio.sleep(.02)
        assert not task.done()
        release.set()
        with pytest.raises(asyncio.CancelledError): await task
        assert invalid and children[0].returncode is not None
        assert not psutil.pid_exists(children[0].pid)
    asyncio.run(scenario())


def test_posix_ignoring_terminate_escalates(tmp_path, monkeypatch):
    import os
    if os.name == "nt": pytest.skip("POSIX-specific escalation; Windows verified independently")
    async def scenario():
        adverse(tmp_path, monkeypatch, "import signal\nsignal.signal(signal.SIGTERM, signal.SIG_IGN)\nprint('ready', file=sys.stderr, flush=True)\ntime.sleep(10)")
        monkeypatch.setattr(jobs, "LIFETIME_SECONDS", .2)
        async def invalidate(): pass
        started = asyncio.get_running_loop().time()
        with pytest.raises(PdfFailure, match="timeout"):
            await jobs.extract_pdf(tmp_path, request_id(), invalidate=invalidate)
        elapsed = asyncio.get_running_loop().time() - started
        assert 1 <= elapsed < 5
    asyncio.run(scenario())


def test_live_identity_rss_sampling_uses_quarter_second_intervals(tmp_path, monkeypatch):
    async def scenario():
        adverse(tmp_path, monkeypatch, "time.sleep(10)")
        sampled = []
        def rss(process):
            assert process.create_time() > 0
            sampled.append(asyncio.get_running_loop().time())
            return 1
        monkeypatch.setattr(jobs, "live_rss", rss)
        monkeypatch.setattr(jobs, "LIFETIME_SECONDS", .8)
        async def invalidate(): pass
        with pytest.raises(PdfFailure, match="timeout"):
            await jobs.extract_pdf(tmp_path, request_id(), invalidate=invalidate)
        assert len(sampled) >= 3
        assert all(.23 <= b-a < .5 for a, b in zip(sampled, sampled[1:]))
    asyncio.run(scenario())


def test_actual_live_child_rss_stops_at_observed_limit(tmp_path, monkeypatch):
    """Native live RSS, independent of injected readings and container limits."""
    async def scenario():
        adverse(tmp_path, monkeypatch,
                "memory=[]\nfor _ in range(300):\n memory.append(bytearray(1024*1024))\n time.sleep(.002)\ntime.sleep(10)")
        samples, children = [], []
        read_rss = jobs.live_rss
        launch = asyncio.create_subprocess_exec

        def observe(process):
            value = read_rss(process)
            samples.append(value)
            return value

        async def tracked(*args, **kwargs):
            child = await launch(*args, **kwargs)
            children.append(child)
            return child

        monkeypatch.setattr(jobs, "live_rss", observe)
        monkeypatch.setattr(asyncio, "create_subprocess_exec", tracked)
        invalidated = []

        async def invalidate():
            invalidated.append(True)

        with pytest.raises(PdfFailure, match="memory"):
            await jobs.extract_pdf(tmp_path, request_id(), invalidate=invalidate)
        assert invalidated and max(samples) >= jobs.MAX_RSS_BYTES
        assert children[0].returncode is not None
        assert not psutil.pid_exists(children[0].pid)
    asyncio.run(scenario())
