"""Run only exact-context and bootstrap checks in a disposable public copy.

Uses installed dependencies and an existing built frontend; no downloads/build/API.
"""
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
GUARD = '''import socket
_original_connect = socket.socket.connect
_original_connect_ex = socket.socket.connect_ex
_original_getaddrinfo = socket.getaddrinfo
def local(address):
    if not isinstance(address, tuple) or address[0] != "127.0.0.1":
        raise RuntimeError("Outbound denied in delivery fixture")
def connect(self, address):
    local(address)
    return _original_connect(self, address)
def connect_ex(self, address):
    local(address)
    return _original_connect_ex(self, address)
def getaddrinfo(host, *args, **kwargs):
    if host != "127.0.0.1":
        raise RuntimeError("DNS denied in delivery fixture")
    return _original_getaddrinfo(host, *args, **kwargs)
def denied(*args, **kwargs):
    raise RuntimeError("Outbound denied in delivery fixture")
socket.socket.connect = connect
socket.socket.connect_ex = connect_ex
socket.getaddrinfo = getaddrinfo
socket.gethostbyname = denied
socket.gethostbyname_ex = denied
socket.gethostbyaddr = denied
socket.socket.sendto = denied
socket.socket.sendmsg = denied
'''


def child_environment(stage):
    """Construct the exact scrubbed environment used by both actual helper launches."""
    guard = stage / 'guard'
    guard.mkdir()
    (guard / 'sitecustomize.py').write_text(GUARD)
    home = stage / 'owned-home'
    home.mkdir()
    return {'PATH': os.defpath, 'HOME': str(home), 'PYTHONPATH': str(guard), 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONUNBUFFERED': '1'}


def run_owned(command, stage, environment):
    """The shared actual child launch path, including environment and cleanup."""
    process = subprocess.Popen(command, cwd=stage, env=environment, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=os.name != 'nt')
    try:
        stdout, stderr = process.communicate(timeout=45)
        return stdout, stderr, process.returncode
    finally:
        if os.name != 'nt':
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        elif process.poll() is None:
            process.kill()
        process.wait(timeout=5)


def main():
    from check_integrity import SOURCE_FILES, verified_inputs
    # Verify exact independent inventories, identities and all source/config/build
    # digests before reading asset references or creating the disposable stage.
    identity, verified = verified_inputs(ROOT)
    paths = SOURCE_FILES | {'deployment/context-files.json', 'scripts/docker_demo.py', 'scripts/smoke_bootstrap.py'} | set(identity['built_files'])
    assets = sorted('/' + p.removeprefix('frontend/dist/') for p in identity['built_files'] if p != 'frontend/dist/index.html')
    # Reuse the same public boundary as the integrity checker, before every read.
    with tempfile.TemporaryDirectory(prefix='study-buddy-delivery-') as directory:
        stage = Path(directory)
        for name in sorted(paths):
            destination = stage / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(verified[name])
        env = child_environment(stage)
        for command in ([sys.executable, 'scripts/docker_demo.py', 'verify-context'], [sys.executable, 'scripts/smoke_bootstrap.py']):
            stdout, stderr, returncode = run_owned(command, stage, env)
            print(stdout.strip())
            if returncode:
                print(stderr.strip())
                raise RuntimeError('Isolated delivery check failed; return code ' + str(returncode))
        if (stage / '.local').exists():
            raise ValueError('Saved startup created cost storage')
        print('Built assets: ' + ', '.join(assets))
        print('Platform: ' + platform.platform() + '; Python ' + platform.python_version())
        print('PASS: disposable allowlisted copy removed; only owned loopback traffic permitted; no real ledger or credentials copied.')


if __name__ == '__main__':
    main()
