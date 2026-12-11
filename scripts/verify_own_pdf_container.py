"""Built-browser evidence against the local reviewed image, using owned fixtures.

Injects the test-only server as code, never as an image input or host mount.
No real provider, credential, cost directory or private document is involved.
The fixture installs the existing outbound Python boundary before app import.
"""
import argparse
import os
import json
import re
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time
from urllib.error import URLError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.docker_demo import docker, local_engine, read_manifest, staged_context, safe_read, digest, UnsafeContext
from scripts.smoke_bootstrap import available_port, fetch

IMAGE = 'ai-study-buddy-demo:story-4.7'
OPTIONS = ['--pull=never', '--init', '--read-only', '--user=10001:10001',
           '--cap-drop=ALL', '--security-opt=no-new-privileges:true',
           '--pids-limit=64', '--memory=256m',
           '--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777']
FIXTURE = 'backend/tests/own_pdf_server.py'


def verified_image(image=IMAGE):
    """Check exact current inputs and native built bytes before selecting an ID."""
    files = read_manifest()
    with staged_context(root=ROOT, files=files):
        expected = {name: expected for name, expected in files.items()
                    if name.startswith(('backend/app/', 'demo/assets/'))}
        dist = ROOT / 'frontend/dist'
        native = {path.relative_to(dist).as_posix(): digest(safe_read(dist, path.relative_to(dist).as_posix()))
                  for path in dist.rglob('*') if path.is_file()}
        if 'index.html' not in native or not 2 <= len(native) <= 20:
            raise UnsafeContext('Current native frontend build is unavailable')
        expected.update({'frontend/dist/' + name: value for name, value in native.items()})
        image_id = docker('image', 'inspect', '--format', '{{.Id}}', image, capture=True, timeout=10).stdout.strip()
        if not re.fullmatch(r'sha256:[a-f0-9]{64}', image_id):
            raise UnsafeContext('Expected one immutable local image ID')
        code = ("from pathlib import Path; import hashlib,json; root=Path('/app'); "
                "print(json.dumps({p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() "
                "for name in ('backend/app','demo/assets','frontend/dist') "
                "for p in (root/name).rglob('*') if p.is_file()}))")
        actual = json.loads(docker('run', '--rm', '--network=none', *OPTIONS, image_id,
                                  'python', '-c', code, capture=True, timeout=20).stdout)
        if actual != expected:
            raise UnsafeContext('Selected image differs from the current manifest or native built assets')
    print('Verified immutable own-PDF test image: ' + image_id)
    return image_id


def verify(grep=None):
    local_engine()
    assert FIXTURE not in read_manifest()
    image_id = verified_image()
    source = (ROOT / FIXTURE).read_text()
    assert 'install_network_boundary()' in source
    # __file__ provides only the same project-relative identity as the native
    # module. The path is never created or mounted inside the runtime image.
    bootstrap = "exec(compile(" + repr(source) + ", '/app/backend/tests/own_pdf_server.py', 'exec'), {'__name__': '__main__', '__file__': '/app/backend/tests/own_pdf_server.py'})"
    port = available_port()
    name = 'study-buddy-own-fixture-' + secrets.token_hex(6)
    original = None
    try:
        docker('run', '-d', '--name', name, *OPTIONS,
               '--publish', f'127.0.0.1:{port}:{port}', image_id,
               'python', '-c', bootstrap, '--port', str(port),
               '--root', '/tmp/owned-story-47', '--container-bind', capture=True, timeout=20)
        deadline = time.monotonic() + 10
        while True:
            try:
                if fetch(port, '/api/health')[0] == 200:
                    break
            except (URLError, ConnectionError, TimeoutError):
                pass
            if time.monotonic() >= deadline:
                raise RuntimeError('Owned fixture startup timed out')
            time.sleep(.05)
        environment = {'PATH': os.environ['PATH'], 'HOME': str(Path.home()),
                       'LANG': 'en_US.UTF-8', 'PLAYWRIGHT_EXTERNAL_SERVER': '1', 'PLAYWRIGHT_OWN_PDF_FIXTURE': '1',
                       'PLAYWRIGHT_BASE_URL': f'http://127.0.0.1:{port}'}
        output = tempfile.mkdtemp(prefix='study-buddy-47-container-')
        command = ['npm', '--prefix', 'frontend', 'run', 'test:e2e', '--', 'tests/own-pdf.spec.ts', '--output', output]
        if grep:
            command += ['--grep', grep]
        subprocess.run(command, cwd=ROOT, env=environment, check=True, timeout=300)
        inventory = docker('exec', name, 'python', '-c',
            "from pathlib import Path; assert not Path('/app/backend/tests').exists(); "
            "assert not Path('/app/.local').exists(); print('PASS: fixture/cost storage absent from application layer')",
            capture=True, timeout=10)
        print(inventory.stdout.strip())
    except BaseException as error:
        original = error
        raise
    finally:
        cleanup_error = None
        for arguments in (('stop', '--timeout', '10', name), ('rm', '-f', name)):
            try:
                docker(*arguments, capture=True, timeout=15)
            except (subprocess.SubprocessError, OSError) as error:
                cleanup_error = cleanup_error or error
        if cleanup_error is not None and original is None:
            raise cleanup_error


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grep', help='Run only matching owned browser cases')
    verify(parser.parse_args().grep)
