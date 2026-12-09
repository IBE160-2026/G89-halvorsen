"""Owned numeric-only persistence and cross-kernel ownership probe.

Uses the controlled local image and exactly one freshly-created temporary numeric
DIRECTORY mount. No real project ledger, provider, key, source or account evidence.
"""
import json
import platform
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED, recover_ownership
from scripts.docker_demo import docker, local_engine

IMAGE = 'ai-study-buddy-demo:story-4.4'
OPTIONS = ['--pull=never', '--init', '--network=none', '--read-only',
           '--user=10001:10001', '--cap-drop=ALL', '--security-opt=no-new-privileges:true',
           '--pids-limit=64', '--memory=256m',
           '--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777']
PROBE = r'''
import json,os,signal,sys,platform
from pathlib import Path
from backend.app.budget import Budget,BudgetError,CONDITIONAL_SEED
mode=sys.argv[1]
directory=Path('/numeric')
assert os.geteuid()==10001
assert platform.system()=='Linux' and platform.machine() in ('aarch64','arm64')
if mode=='blocked':
    # Ensure denial is ownership, not an unreadable lock file from another UID.
    with (directory/'budget.lock').open('r+b'):pass
    try:
        with Budget(directory):raise AssertionError('Concurrent owner admitted')
    except BudgetError:pass
    print(json.dumps({'status':'pass','mode':mode}))
elif mode=='acquire':
    with Budget(directory) as owner:
        assert owner.snapshot=={'version':1,'known':11,'held':[]}
    print(json.dumps({'status':'pass','mode':mode}))
elif mode=='hold':
    def stop(*_):raise SystemExit(0)
    signal.signal(signal.SIGTERM,stop)
    with Budget(directory) as owner:
        owner.reserve(1)
        print(json.dumps({'ready':1}),flush=True)
        while True:signal.pause()
elif mode=='recreate':
    with Budget(directory) as owner:
        assert owner.snapshot=={'version':1,'known':11,'held':[CONDITIONAL_SEED]}
        try:owner.reserve(1)
        except BudgetError:pass
        else:raise AssertionError('Unknown hold released')
        owner.reconcile(17,[],verified=True)
        token=owner.reserve(1)
        owner.settle(token,13,verified=True)
        owner.settle(token,13,verified=True)
        assert owner.snapshot=={'version':1,'known':30,'held':[]}
    print(json.dumps({'status':'pass','mode':mode,'known':30,'held':[]}))
else:raise AssertionError('Unknown probe')
'''


def accessible_fixture(directory):
    """Fixture-only shared UID permissions; never applied to project cost storage."""
    directory.chmod(0o777)
    for name in ('budget.json', 'budget.lock'):
        path = directory / name
        if path.exists():
            path.chmod(0o666)


def verify():
    local_engine()
    name = 'study-buddy-numeric-' + secrets.token_hex(6)
    with tempfile.TemporaryDirectory(prefix='study-buddy-numeric-fixture-') as temporary:
        directory = Path(temporary).resolve()
        accessible_fixture(directory)
        mount = ['--mount', f'type=bind,source={directory},target=/numeric']
        try:
            with Budget(directory, initial_known=11, initial_held=[], verified=True):
                pass
            accessible_fixture(directory)
            # Positive controls use the same fixture UID permissions as conflicts.
            result = docker('run', '--rm', *OPTIONS, *mount, IMAGE,
                            'python', '-u', '-c', PROBE, 'acquire', capture=True, timeout=15)
            assert json.loads(result.stdout) == {'status': 'pass', 'mode': 'acquire'}
            with Budget(directory) as owner:
                assert owner.snapshot == {'version': 1, 'known': 11, 'held': []}
                result = docker('run', '--rm', *OPTIONS, *mount, IMAGE,
                                'python', '-u', '-c', PROBE, 'blocked', capture=True, timeout=15)
                assert json.loads(result.stdout) == {'status': 'pass', 'mode': 'blocked'}
            docker('run', '-d', '--name', name, *OPTIONS, *mount, IMAGE,
                   'python', '-u', '-c', PROBE, 'hold', capture=True, timeout=15)
            deadline = time.monotonic() + 8
            while True:
                logs = docker('logs', name, capture=True, timeout=5).stdout
                if logs.strip():
                    assert json.loads(logs) == {'ready': 1}
                    break
                assert time.monotonic() < deadline
                time.sleep(.05)
            accessible_fixture(directory)
            try:
                with Budget(directory):
                    raise AssertionError('Native owner bypassed container claim')
            except BudgetError:
                pass
            docker('kill', name, capture=True, timeout=10)
            docker('rm', name, capture=True, timeout=10)
            # The sole fixture owner is now observed stopped; crash claim remains.
            assert (directory / 'budget.owner').is_dir()
            try:
                with Budget(directory):
                    raise AssertionError('Crash claim automatically discarded')
            except BudgetError:
                pass
            before = (directory / 'budget.json').read_bytes()
            recover_ownership(directory, verified=True)
            assert (directory / 'budget.json').read_bytes() == before
            accessible_fixture(directory)
            # Positive native control on the exact container-held fixture proves
            # denial was ownership rather than permissions or malformed amounts.
            with Budget(directory) as owner:
                assert owner.snapshot == {'version': 1, 'known': 11, 'held': [CONDITIONAL_SEED]}
            result = docker('run', '--rm', *OPTIONS, *mount, IMAGE,
                            'python', '-u', '-c', PROBE, 'recreate', capture=True, timeout=15)
            assert json.loads(result.stdout) == {'status': 'pass', 'mode': 'recreate', 'known': 30, 'held': []}
            accessible_fixture(directory)
            with Budget(directory) as owner:
                assert owner.snapshot == {'version': 1, 'known': 30, 'held': []}
            assert {p.name for p in directory.iterdir()} == {'budget.json', 'budget.lock'}
            assert (directory / 'budget.lock').read_bytes() == b''
        finally:
            try:
                docker('rm', '-f', name, capture=True, timeout=10)
            except subprocess.CalledProcessError:
                pass
    print(json.dumps({'status': 'pass', 'nativePlatform': platform.system() + '/' + platform.machine(),
        'containerPlatform': 'Linux/arm64',
        'fixture': 'temporary-numeric-directory-only', 'network': 'none',
        'nativeUncontendedAcquisition': True, 'containerUncontendedAcquisition': True,
        'nativeReadsRecoveredContainerHold': True, 'nativeBlocksContainer': True, 'containerBlocksNative': True,
        'crashClaimBlocksRestart': True, 'verifiedRecoveryPreservesAmounts': True,
        'containerRecreationPreservesHolds': True, 'duplicateSettlementChargedOnce': True,
        'accountUsageEvidence': False}))


if __name__ == '__main__':
    verify()
