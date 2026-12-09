import json
import os
from pathlib import Path
import subprocess
import sys

import pytest
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED, recover_ownership

ROOT = Path(__file__).resolve().parents[2]


def child(directory, code):
    return subprocess.run([sys.executable, '-c',
        'from backend.app.budget import Budget, BudgetError\nimport os\nfrom pathlib import Path\n'
        + 'directory = Path(' + repr(str(directory)) + ')\n' + code], cwd=ROOT,
        capture_output=True, text=True, timeout=10)


def test_actual_process_conflict_crash_restart_and_numeric_sidecars(tmp_path):
    with Budget(tmp_path, initial_known=12, initial_held=[], verified=True):
        result = child(tmp_path, 'try:\n Budget(directory)\nexcept BudgetError:\n print(1)\nelse:\n raise AssertionError()')
        assert result.returncode == 0 and result.stdout == '1\n'
    result = child(tmp_path, 'b=Budget(directory)\nb.reserve(1)\nos._exit(7)')
    assert result.returncode == 7
    with pytest.raises(BudgetError):
        Budget(tmp_path)
    recover_ownership(tmp_path, verified=True)
    with Budget(tmp_path) as budget:
        assert budget.snapshot == {'version': 1, 'known': 12, 'held': [CONDITIONAL_SEED]}
        with pytest.raises(BudgetError):
            budget.reserve(1)
    assert set(p.name for p in tmp_path.iterdir()) <= {'budget.json', 'budget.lock', 'budget.next'}
    for path in tmp_path.iterdir():
        if path.is_file() and path.stat().st_size:
            value = json.loads(path.read_text())
            assert set(value) == {'version', 'known', 'held'}


@pytest.mark.parametrize('fault', ['write', 'file-fsync', 'replace', 'directory-fsync'])
def test_storage_fault_never_returns_permission_and_poisoned_owner(tmp_path, monkeypatch, fault):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        original_open, original_fsync, original_replace = os.open, os.fsync, os.replace
        def fail_open(path, flags, *args, **kwargs):
            if str(path).endswith('budget.next'):
                raise OSError('numeric fixture fault')
            return original_open(path, flags, *args, **kwargs)
        def fail_fsync(fd):
            if (fault == 'directory-fsync') == (fd == budget._dirfd):
                raise OSError('numeric fixture fault')
            return original_fsync(fd)
        def fail_replace(*args, **kwargs):
            raise OSError('numeric fixture fault')
        with monkeypatch.context() as patch:
            if fault == 'write':
                patch.setattr(os, 'open', fail_open)
            elif fault == 'replace':
                patch.setattr(os, 'replace', fail_replace)
            else:
                patch.setattr(os, 'fsync', fail_fsync)
            with pytest.raises(BudgetError):
                budget.reserve(1)
        with pytest.raises(BudgetError):
            budget.reserve(1)
    with Budget(tmp_path) as reopened:
        assert reopened.snapshot in ({'version': 1, 'known': 0, 'held': []},
            {'version': 1, 'known': 0, 'held': [CONDITIONAL_SEED]})


@pytest.mark.parametrize('point', ['before-replace', 'after-replace'])
def test_process_crash_update_old_or_complete_next(tmp_path, point):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True):
        pass
    result = child(tmp_path, 'original=os.replace\ndef replace(*args,**kwargs):\n'
        + (' os._exit(9)\n' if point == 'before-replace' else ' original(*args,**kwargs)\n os._exit(9)\n')
        + 'os.replace=replace\nb=Budget(directory)\nb.reserve(1)')
    assert result.returncode == 9
    with pytest.raises(BudgetError):
        Budget(tmp_path)
    recover_ownership(tmp_path, verified=True)
    with Budget(tmp_path) as reopened:
        assert reopened.snapshot['held'] == ([] if point == 'before-replace' else [CONDITIONAL_SEED])


@pytest.mark.parametrize('target', ['directory', 'ledger'])
def test_permission_failure_and_missing_no_zero(tmp_path, target):
    with Budget(tmp_path, initial_known=21, initial_held=[], verified=True):
        pass
    path = tmp_path if target == 'directory' else tmp_path / 'budget.json'
    mode = path.stat().st_mode
    path.chmod(0o500 if target == 'directory' else 0o400)
    try:
        with pytest.raises(BudgetError):
            Budget(tmp_path)
    finally:
        path.chmod(mode)
    assert json.loads((tmp_path / 'budget.json').read_text())['known'] == 21


@pytest.mark.parametrize('change', ['lock', 'ledger', 'delete'])
def test_lost_ownership_or_external_edit_blocks(tmp_path, change):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        if change == 'lock':
            (tmp_path / 'budget.lock').unlink()
            (tmp_path / 'budget.lock').touch()
        elif change == 'ledger':
            (tmp_path / 'budget.json').write_text('{"version":1,"known":1,"held":[]}')
        else:
            (tmp_path / 'budget.json').unlink()
        with pytest.raises(BudgetError):
            budget.reserve(1)


def test_symlink_storage_rejected(tmp_path):
    other = tmp_path / '1'
    other.mkdir()
    link = tmp_path / '2'
    link.symlink_to(other, target_is_directory=True)
    with pytest.raises(BudgetError):
        Budget(link, initial_known=0, initial_held=[], verified=True)
    (tmp_path / 'budget.json').symlink_to(other / 'budget.json')
    with pytest.raises(BudgetError):
        Budget(tmp_path)


def test_recovery_requires_all_owners_stopped_and_explicit_verification(tmp_path):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True):
        with pytest.raises(BudgetError):
            recover_ownership(tmp_path)
        result = child(tmp_path, 'from backend.app.budget import recover_ownership\n'
            'try:\n recover_ownership(directory, verified=True)\nexcept BudgetError:\n print(1)\nelse:\n raise AssertionError()')
        assert result.returncode == 0 and result.stdout == '1\n'


def test_pending_settlement_requires_monotonic_verified_whole_project_recovery(tmp_path, monkeypatch):
    with Budget(tmp_path, initial_known=2, initial_held=[], verified=True) as budget:
        token = budget.reserve(1)
        with monkeypatch.context() as patch:
            patch.setattr(os, 'replace', lambda *_, **kw: (_ for _ in ()).throw(OSError()))
            with pytest.raises(BudgetError):
                budget.settle(token, 31, verified=True)
    with Budget(tmp_path) as budget:
        assert budget.snapshot['known'] == 2
        with pytest.raises(BudgetError):
            budget.reconcile(2, [], verified=True)
        budget.reconcile(33, [], verified=True)
        assert budget.snapshot == {'version': 1, 'known': 33, 'held': []}
        budget.reserve(1)


@pytest.mark.parametrize('name', ['budget.json', 'budget.next'])
def test_fifo_storage_never_blocks(tmp_path, name):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True):
        pass
    path = tmp_path / name
    if path.exists():
        path.unlink()
    os.mkfifo(path)
    result = child(tmp_path, 'try:\n b=Budget(directory)\n b.reserve(1)\nexcept BudgetError:\n print(1)\nelse:\n raise AssertionError()')
    assert result.returncode == 0 and result.stdout == '1\n'


def test_saved_startup_has_no_budget_import_or_access():
    result = subprocess.run([sys.executable, '-c', 'import sys\nfrom backend.app import main\n'
        'assert "backend.app.budget" not in sys.modules'], cwd=ROOT, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize('operation', ['write', 'flush'])
def test_partial_stream_write_or_flush_never_grants_reservation(tmp_path, monkeypatch, operation):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        original = os.fdopen
        class FaultStream:
            def __init__(self, fd):
                self.stream = original(fd, 'wb', closefd=False)
            def __enter__(self):
                return self
            def __exit__(self, *_):
                self.stream.close()
            def write(self, raw):
                if operation == 'write':
                    self.stream.write(raw[:5])
                    raise OSError()
                return self.stream.write(raw)
            def flush(self):
                raise OSError()
            def fileno(self):
                return self.stream.fileno()
        with monkeypatch.context() as patch:
            patch.setattr(os, 'fdopen', lambda fd, mode, **kw: FaultStream(fd) if mode == 'wb' else original(fd, mode, **kw))
            with pytest.raises(BudgetError):
                budget.reserve(1)
        with pytest.raises(BudgetError):
            budget.reserve(1)
    with Budget(tmp_path) as budget:
        assert budget.snapshot == {'version': 1, 'known': 0, 'held': []}


@pytest.mark.parametrize('point', ['before-replace', 'after-replace'])
def test_settlement_process_crash_retains_hold_or_complete_charge(tmp_path, point):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True):
        pass
    code = 'b=Budget(directory)\nt=b.reserve(1)\noriginal=os.replace\ndef replace(*args,**kwargs):\n'
    code += ' os._exit(9)\n' if point == 'before-replace' else ' original(*args,**kwargs)\n os._exit(9)\n'
    result = child(tmp_path, code + 'os.replace=replace\nb.settle(t,31,verified=True)')
    assert result.returncode == 9
    recover_ownership(tmp_path, verified=True)
    with Budget(tmp_path) as budget:
        assert budget.snapshot == ({'version': 1, 'known': 0, 'held': [CONDITIONAL_SEED]}
            if point == 'before-replace' else {'version': 1, 'known': 31, 'held': []})
        if point == 'before-replace':
            with pytest.raises(BudgetError):
                budget.reserve(1)
            budget.reconcile(31, [], verified=True)


@pytest.mark.skipif(not hasattr(os, 'fork'), reason='POSIX fork fixture')
def test_forked_child_close_cannot_remove_parent_claim(tmp_path):
    result = child(tmp_path,
        'b=Budget(directory,initial_known=0,initial_held=[],verified=True)\n'
        'pid=os.fork()\nif pid==0:\n b.close()\n os._exit(0)\n'
        'os.waitpid(pid,0)\nassert (directory/"budget.owner").is_dir()\n'
        'b.reserve(1)\nb.close()\n')
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize('pending_known,pending_held', [
    (5_100_000_000, []), (4_600_000_000, [CONDITIONAL_SEED])])
def test_reconciliation_crash_preserves_promoted_pending_charges_and_holds(tmp_path, pending_known, pending_held):
    with Budget(tmp_path, initial_known=4_600_000_000, initial_held=[], verified=True):
        pass
    # A complete fsynced next file survives a failed replacement of an earlier
    # verified reconciliation. Use a real subprocess to create that state.
    result = child(tmp_path,
        'b=Budget(directory)\ndef fail(*args,**kwargs):\n raise OSError()\nos.replace=fail\n'
        f'try:\n b.reconcile({pending_known},{pending_held!r},verified=True)\n'
        'except BudgetError:\n pass\nb.close()\n')
    assert result.returncode == 0, result.stderr
    assert (tmp_path / 'budget.next').is_file()
    # Kill exactly between consuming the pending file and writing the requested
    # reconciled state. Previously this boundary erased its higher known charge.
    result = child(tmp_path,
        'b=Budget(directory)\ndef crash(*args):\n os._exit(9)\nb._write=crash\n'
        f'b.reconcile({pending_known},[],verified=True)\n')
    assert result.returncode == 9
    recover_ownership(tmp_path, verified=True)
    with Budget(tmp_path) as budget:
        assert budget.snapshot == {'version': 1, 'known': pending_known, 'held': pending_held}
        with pytest.raises(BudgetError):
            budget.reserve(1)
        budget.reconcile(pending_known, [], verified=True)


def test_verified_setup_preserves_dangling_ledger_symlink(tmp_path):
    path = tmp_path / 'budget.json'
    path.symlink_to(tmp_path / '0')
    with pytest.raises(BudgetError):
        Budget(tmp_path, initial_known=0, initial_held=[], verified=True)
    assert path.is_symlink()
    assert os.readlink(path) == str(tmp_path / '0')
    assert not (tmp_path / '0').exists()


def test_directory_substitution_at_next_open_never_grants_permission(tmp_path, monkeypatch):
    directory = tmp_path / '0'
    directory.mkdir()
    original_directory = tmp_path / '1'
    with Budget(directory, initial_known=0, initial_held=[], verified=True) as budget:
        original_open = os.open
        def substitute(path, flags, *args, **kwargs):
            if str(path).endswith('budget.next'):
                directory.rename(original_directory)
                directory.mkdir()
            return original_open(path, flags, *args, **kwargs)
        with monkeypatch.context() as patch:
            patch.setattr(os, 'open', substitute)
            with pytest.raises(BudgetError):
                budget.reserve(1)
        with pytest.raises(BudgetError):
            budget.reserve(1)
        assert json.loads((original_directory / 'budget.json').read_text())['held'] == [CONDITIONAL_SEED]
        assert not list(directory.iterdir())


def test_next_substitution_during_replace_never_grants_permission(tmp_path, monkeypatch):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        previous = (tmp_path / 'budget.json').read_bytes()
        original_replace = os.replace
        def substitute(source, target, **kwargs):
            (tmp_path / 'budget.next').unlink()
            (tmp_path / 'budget.next').write_bytes(previous)
            return original_replace(source, target, **kwargs)
        with monkeypatch.context() as patch:
            patch.setattr(os, 'replace', substitute)
            with pytest.raises(BudgetError):
                budget.reserve(1)
        with pytest.raises(BudgetError):
            budget.reserve(1)
