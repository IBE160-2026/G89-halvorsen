"""Asynchronous single-child supervisor; SessionStore owns admission and scratch.

RSS is a sampled soft watchdog, never a hard memory ceiling. No raw diagnostics
are stored. A result can leave this module only after process and pipes release.
"""
import asyncio
import os
from pathlib import Path
import sys

import psutil

from backend.app.pdf_ipc import (PdfFailure, PdfRequest, parse_result, encode,
    MAX_IPC_BYTES, LIFETIME_SECONDS, RSS_INTERVAL_SECONDS, MAX_RSS_BYTES)

WORKER = Path(__file__).with_name("pdf_worker.py").resolve()
DIAGNOSTIC_BYTES = 64 * 1024


def child_environment():
    environment = {"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    # Windows interpreter/process APIs require these OS locations, not user settings.
    if os.name == "nt":
        for key in ("SystemRoot", "WINDIR"):
            if key in os.environ:
                environment[key] = os.environ[key]
    return environment


def live_rss(process):
    if not process.is_running() or process.status() == psutil.STATUS_ZOMBIE:
        raise psutil.NoSuchProcess(process.pid)
    # psutil.Process.is_running checks PID + creation time against PID reuse.
    return process.memory_info().rss


async def bounded_stdout(stream):
    result, chunk, complete = bytearray(), None, False
    try:
        while chunk := await stream.read(min(65536, MAX_IPC_BYTES + 1 - len(result))):
            result.extend(chunk)
            if len(result) > MAX_IPC_BYTES:
                raise PdfFailure("ipc")
        complete = True
        return result
    finally:
        if not complete:
            result.clear()
        result = chunk = stream = None


async def discard_stderr(stream):
    total, chunk = 0, None
    try:
        while chunk := await stream.read(8192):
            total += len(chunk)
            # Count and discard immediately. Endless diagnostics are a failed worker.
            if total > DIAGNOSTIC_BYTES:
                raise PdfFailure("worker")
    finally:
        chunk = stream = None


async def monitor(child):
    try:
        process = psutil.Process(child.pid)
        process.create_time()
    except psutil.NoSuchProcess:
        if child.returncode is not None:
            return
        raise PdfFailure("monitor") from None
    except (psutil.Error, OSError):
        raise PdfFailure("monitor") from None
    while child.returncode is None:
        try:
            if live_rss(process) >= MAX_RSS_BYTES:
                raise PdfFailure("memory")
        except psutil.NoSuchProcess:
            # Let asyncio observe exit; an unreadable still-live identity fails closed.
            await asyncio.sleep(0)
            if child.returncode is None:
                try:
                    if process.is_running() and process.status() != psutil.STATUS_ZOMBIE:
                        raise PdfFailure("monitor")
                except psutil.NoSuchProcess:
                    pass
        except (psutil.Error, OSError):
            if child.returncode is None:
                raise PdfFailure("monitor") from None
        await asyncio.sleep(RSS_INTERVAL_SECONDS)


async def stop_and_release(child, tasks):
    if child.returncode is None:
        try:
            child.terminate()  # Windows: TerminateProcess, already forceful.
        except ProcessLookupError:
            pass
        try:
            await asyncio.wait_for(child.wait(), timeout=1)
        except TimeoutError:
            if os.name != "nt":
                try:
                    child.kill()
                except ProcessLookupError:
                    pass
            await child.wait()
    else:
        await child.wait()
    for task in tasks:
        if not task.done():
            task.cancel()
    await asyncio.gather(*tasks, return_exceptions=True)
    for stream in (child.stdout, child.stderr):
        if stream is not None:
            # Public StreamReader has no close API. Its owned subprocess transport
            # is explicitly closed after the child has been reaped.
            stream._transport.close()
            stream._buffer.clear()
    if child.stdin:
        child.stdin.close()
        try:
            await child.stdin.wait_closed()
        except (BrokenPipeError, ConnectionResetError):
            pass


async def finish_cleanup(coroutine):
    """Repeated cancellation must not detach cleanup and release capacity early."""
    task = asyncio.ensure_future(coroutine)
    while not task.done():
        try:
            await asyncio.shield(task)
        except asyncio.CancelledError:
            continue
    return task.result()


async def extract_pdf(directory: Path, request: PdfRequest, *, invalidate):
    child, tasks, raw, result = None, [], None, None
    out = diagnostics = watchdog = wait = None
    failure, cancelled = None, False
    # Shield launch too: cancellation while process creation is in flight must adopt
    # and reap the newly created child, never lose its handle.
    launch = asyncio.create_task(asyncio.create_subprocess_exec(
        sys.executable, "-I", "-B", str(WORKER), cwd=directory,
        env=child_environment(), stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, limit=65536))
    try:
        async with asyncio.timeout(LIFETIME_SECONDS):
            child = await asyncio.shield(launch)
            out = asyncio.create_task(bounded_stdout(child.stdout))
            diagnostics = asyncio.create_task(discard_stderr(child.stderr))
            watchdog = asyncio.create_task(monitor(child))
            tasks = [out, diagnostics, watchdog]
            child.stdin.write(encode(request.payload()))
            await child.stdin.drain()
            child.stdin.close()
            wait = asyncio.create_task(child.wait())
            tasks.append(wait)
            await asyncio.gather(*tasks)
            raw = out.result()
            if child.returncode != 0:
                raise PdfFailure("worker")
            result = parse_result(raw, request)
    except BaseException as error:
        cancelled = isinstance(error, asyncio.CancelledError)
        failure = ("timeout" if isinstance(error, TimeoutError) else
                   error.code if isinstance(error, PdfFailure) else "worker")
        await invalidate()
    finally:
        if child is None:
            try:
                child = await finish_cleanup(asyncio.shield(launch))
            except Exception:
                pass
        try:
            if child is not None:
                await finish_cleanup(stop_and_release(child, tasks))
        finally:
            # A sibling failure can leave a completed stdout result even before
            # gather assigned `raw`. Clear every owned bytearray before dropping tasks.
            for owned_task in tasks:
                if owned_task.done() and not owned_task.cancelled():
                    try:
                        received = owned_task.result()
                    except BaseException:
                        pass
                    else:
                        if isinstance(received, bytearray):
                            received.clear()
            if raw is not None:
                raw.clear()
            raw = received = owned_task = None
            tasks.clear()
            out = diagnostics = watchdog = wait = launch = child = None
    if failure is not None:
        result = None
        # Raise outside the original handler so neither context nor traceback
        # retains parser/JSON exceptions or completed diagnostic tasks.
        if cancelled:
            raise asyncio.CancelledError()
        raise PdfFailure(failure)
    return result
