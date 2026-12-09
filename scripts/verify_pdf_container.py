"""Focused local-only PDF container evidence; no workspace mount or private input."""
import json
from pathlib import Path
import secrets
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.docker_demo import ROOT, controlled_client, docker, local_engine

IMAGE = "ai-study-buddy-demo:story-4.1"
OPTIONS = ["--pull=never", "--init", "--network=none", "--read-only",
           "--user=10001:10001", "--cap-drop=ALL", "--security-opt=no-new-privileges:true",
           "--pids-limit=64", "--memory=256m",
           "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777"]

# Actual fixed worker paused at launch handoff, not a replacement parser. This
# exercises signal forwarding, cancellation while adopting a real process, and
# complete reaping/copy release under the image's non-root/tmpfs constraints.
SIGNAL_PROBE = r'''
import asyncio,json,os,signal
from pathlib import Path
import psutil,uvicorn
from pypdf import PdfWriter
from backend.app.sessions import SessionStore

async def check():
    assert os.geteuid() == 10001
    scratch=Path('/tmp/owned-signal-scratch')
    source=Path('/tmp/owned-signal-original.pdf')
    assert not scratch.exists() and not source.exists()
    writer=PdfWriter()
    writer.add_blank_page(width=72,height=72)
    with source.open('wb') as output: writer.write(output)
    before=source.read_bytes()
    stop,launched,release=asyncio.Event(),asyncio.Event(),asyncio.Event()
    asyncio.get_running_loop().add_signal_handler(signal.SIGTERM,stop.set)
    original=asyncio.create_subprocess_exec
    children=[]
    async def delayed(*args,**kwargs):
        child=await original(*args,**kwargs)
        children.append(child)
        launched.set()
        await release.wait()
        return child
    asyncio.create_subprocess_exec=delayed
    store=SessionStore(pdf_scratch=scratch)
    await store.start()
    request=await store.register_pdf()
    running=asyncio.create_task(store.run_pdf(request,source))
    await launched.wait()
    assert list(scratch.glob('job-*/input.pdf'))
    print(json.dumps({'status':'ready','uid':os.geteuid(),'freshTmpfs':True}),flush=True)
    await stop.wait()
    started=asyncio.get_running_loop().time()
    await store.end(request.session)
    release.set()
    await asyncio.gather(running,return_exceptions=True)
    await store.shutdown()
    assert children[0].returncode is not None and not psutil.pid_exists(children[0].pid)
    assert not list(scratch.iterdir()) and store._heavy is None
    assert source.read_bytes()==before
    assert asyncio.get_running_loop().time()-started < 5
    print(json.dumps({'status':'released','reaped':True,'scratchReleased':True}),flush=True)

config=uvicorn.Config('unused',loop='asyncio',workers=1,reload=False)
asyncio.run(check(),loop_factory=config.get_loop_factory())
'''


def ready(name, count=1):
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        output = docker("logs", name, capture=True, timeout=5).stdout
        records = [json.loads(line) for line in output.splitlines()]
        if sum(record.get("status") == "ready" for record in records) >= count:
            return
        time.sleep(.1)
    raise RuntimeError("Container PDF launch did not become ready")


def exit_code(name):
    return int(docker("inspect", "--format", "{{.State.ExitCode}}", name,
                      capture=True, timeout=5).stdout)


def verify():
    local_engine()
    # Send only the committed synthetic harness code; no filesystem bind mounts.
    code = (ROOT / "scripts/verify_pdf_extraction.py").read_text()
    with controlled_client() as (command, environment):
        outcome = subprocess.run([*command, "run", "--rm", "-i", *OPTIONS, IMAGE,
                                  "python", "-"], env=environment, input=code,
                                 text=True, capture_output=True, timeout=15)
    if outcome.returncode:
        raise RuntimeError("Container synthetic extraction failed")
    assert json.loads(outcome.stdout)["status"] == "pass"
    names = []
    try:
        for mode in ("graceful", "forced"):
            name = "study-buddy-pdf-" + secrets.token_hex(6)
            names.append(name)
            docker("run", "-d", "--name", name, *OPTIONS, IMAGE,
                   "python", "-u", "-c", SIGNAL_PROBE, capture=True, timeout=15)
            ready(name)
            if mode == "forced":
                docker("kill", "--signal=KILL", name, capture=True, timeout=10)
                assert exit_code(name) == 137
                docker("start", name, capture=True, timeout=10)
                ready(name, count=2)  # restart asserts old raw/scratch are absent
            docker("stop", "-t", "5", name, capture=True, timeout=10)
            assert exit_code(name) == 0
            records = [json.loads(line) for line in docker("logs", name, capture=True).stdout.splitlines()]
            assert records[-1] == {"status": "released", "reaped": True, "scratchReleased": True}
        print(json.dumps({"status": "pass", "platform": "linux/arm64",
                          "nonRootExtraction": True, "signalReaping": True,
                          "forcedRestartTmpfs": True, "network": "none"}))
    finally:
        for name in names:
            docker("rm", "-f", name, capture=True, timeout=10)


if __name__ == "__main__":
    verify()
