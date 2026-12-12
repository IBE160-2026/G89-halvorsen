"""Synthetic metadata regressions, never live evaluation or application tests."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parents[2] / 'evaluation' / 'epic-4'
spec = importlib.util.spec_from_file_location('evaluation_integrity', FOLDER / 'check_integrity.py')
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


@pytest.fixture
def metadata():
    # Public empty preparatory templates contain no private or observed results.
    manifest = json.loads((FOLDER / 'cases.json').read_text())
    record = json.loads((FOLDER / 'full-evaluation-results.json').read_text())
    return deepcopy(record), deepcopy(manifest)


def test_empty_blocked_preparation_is_valid(metadata):
    record, manifest = metadata
    checker.validate_full_evaluation(record, manifest)


def mutate(record, manifest, scenario):
    row = record['cases'][0]
    if scenario == 'missing':
        record['cases'].pop()
    elif scenario == 'duplicate':
        record['cases'][-1] = deepcopy(row)
    elif scenario == 'extra':
        record['cases'].append(deepcopy(row))
    elif scenario == 'altered-settings':
        row['detail'] = 'detailed'
    elif scenario == 'manifest-renamed-case':
        manifest['cases'][0]['id'] = row['id'] = 'invented'
    elif scenario == 'pass':
        row['status'] = 'PASS'
    elif scenario == 'score':
        row['summary']['core_numerator'] = 5
    elif scenario == 'zero-score':
        row['practice']['joint_numerator'] = 0
    elif scenario == 'evidence':
        row['evidence']['quality'] = 'synthetic-pass'
    elif scenario == 'revision':
        row['revisions']['output'] = 'invented-revision'
    elif scenario == 'defects-cleared':
        row['defects'] = []
    elif scenario == 'timing':
        record['sm6']['app_elapsed'] = 0
    elif scenario == 'speedup':
        record['sm6']['speedup'] = 'faster'
    elif scenario == 'unknown-cost-free':
        record['pilot_snapshot']['actual_cost_usd'] = 0
    elif scenario == 'allowance':
        record['pilot_snapshot']['current_allowance_usd'] = 5
    elif scenario == 'bound':
        record['full_evaluation_cost']['verified_maximum_usd'] = '8.40'
    elif scenario == 'authority':
        row['execution_authorized'] = True
    elif scenario == 'freeze':
        record['prerequisites']['protocol_freeze'] = 'approved'
    elif scenario == 'budget-settings':
        record['settings']['max_tokens'] = 4096
    elif scenario == 'hold-release':
        record['pilot_snapshot']['hold_usd'] = '0'
    elif scenario == 'pilot-authority-reused':
        row['evidence']['approval'] = 'pilot-approved'
    elif scenario == 'lost-prerequisite':
        record['cases'][12]['initial_attempt_ids'].pop(0)
    elif scenario == 'extra-observation':
        row['practice']['unreviewed_pass'] = True
    elif scenario == 'missing-observation':
        del row['summary']['every_factual_claim']
    elif scenario == 'owner-missing':
        row['owner'] = ''
    elif scenario == 'wrong-report':
        record['report'] = 'readiness.md'
    else:
        raise AssertionError(scenario)


@pytest.mark.parametrize('scenario', [
    'missing', 'duplicate', 'extra', 'altered-settings', 'manifest-renamed-case',
    'pass', 'score', 'zero-score', 'evidence', 'revision', 'defects-cleared',
    'timing', 'speedup', 'unknown-cost-free', 'allowance', 'bound', 'authority',
    'freeze', 'budget-settings', 'hold-release', 'pilot-authority-reused',
    'lost-prerequisite', 'extra-observation', 'missing-observation',
    'owner-missing', 'wrong-report',
])
def test_rejects_unsupported_preparatory_record(metadata, scenario):
    record, manifest = metadata
    mutate(record, manifest, scenario)
    with pytest.raises((AssertionError, KeyError, TypeError)):
        checker.validate_full_evaluation(record, manifest)


@pytest.mark.parametrize('replacement', ['PASS | null', 'blocked | 0', 'blocked | evidence'])
def test_report_rejects_observed_or_scored_cell(metadata, replacement):
    _, manifest = metadata
    report = (FOLDER / 'full-evaluation.md').read_text()
    report = report.replace('blocked | null', replacement, 1)
    with pytest.raises(AssertionError):
        checker.validate_report(report, manifest['cases'])


def test_report_preserves_unique_pending_blocks_and_attempts(metadata):
    _, manifest = metadata
    report = (FOLDER / 'full-evaluation.md').read_text()
    checker.validate_report(report, manifest['cases'])
    for altered in (
        report.replace('| 7 | pending |', '| 6 | pending |'),
        report.replace('`T1-flashcards-nb-prerequisite-summary-initial`, ', ''),
    ):
        with pytest.raises(AssertionError):
            checker.validate_report(altered, manifest['cases'])


@pytest.mark.parametrize('table,extra', [
    ('| Case ID | Status | Observations/scores/evidence |', '| `T4-summary-nb-brief` | PASS | 5 |'),
    ('| Case ID | Status | Observations/scores/evidence |', '| unknown | PASS | 9 |'),
    ('| Case ID | Status | Observations/scores/evidence |', '| malformed | blocked |'),
    ('| Case ID | Status | Observations/scores/evidence |', '| extra | blocked | null | scored |'),
    ('| Block | Obligation status | Owner | Action |', '| 8 | PASS | owner | action |'),
    ('| Case | Initial attempt IDs |', '| unknown | `invented` |'),
    ('| Measurement group | Current value | Owner/action |', '| invented | 2 seconds | evaluator |'),
])
def test_report_parses_all_rows(metadata, table, extra):
    _, manifest = metadata
    report = (FOLDER / 'full-evaluation.md').read_text()
    lines = report.splitlines()
    index = lines.index(table) + 2
    lines.insert(index, extra)
    with pytest.raises(AssertionError):
        checker.validate_report('\n'.join(lines), manifest['cases'])


@pytest.mark.parametrize('alteration', ['owner', 'action', 'sm6-value', 'missing-notices'])
def test_report_requires_pending_owner_actions_null_timing_and_notices(metadata, alteration):
    _, manifest = metadata
    report = (FOLDER / 'full-evaluation.md').read_text()
    if alteration == 'owner':
        report = report.replace('| Camilla / operator |', '| |', 1)
    elif alteration == 'action':
        lines = report.splitlines()
        index = next(i for i, line in enumerate(lines) if line.startswith('| 1 | pending |'))
        lines[index] = '| 1 | pending | Camilla / operator | |'
        report = '\n'.join(lines)
    elif alteration == 'sm6-value':
        report = report.replace('null / unverified |', '0 / unverified |', 1)
    else:
        report = report[report.index('## All 24 required cells'):]
    with pytest.raises(AssertionError):
        checker.validate_report(report, manifest['cases'])


@pytest.mark.parametrize('section,field',
    [(mode, field) for mode in ('manual', 'app') for field in checker.TIMING_FIELDS.split()]
    + [('bindings', field) for field in checker.TASK_BINDINGS.split()]
    + [('context', field) for field in checker.TASK_CONTEXT.split()])
def test_case_timing_cannot_be_invented(metadata, section, field):
    record, manifest = metadata
    record['cases'][0]['sm6'][section][field] = 0
    with pytest.raises(AssertionError):
        checker.validate_full_evaluation(record, manifest)


@pytest.mark.parametrize('mutation', ['missing-case', 'missing-mode', 'extra-field', 'missing-field'])
def test_case_timing_structures_are_complete(metadata, mutation):
    record, manifest = metadata
    timing = record['cases'][0]['sm6']
    if mutation == 'missing-case':
        del record['cases'][0]['sm6']
    elif mutation == 'missing-mode':
        del timing['app']
    elif mutation == 'extra-field':
        timing['manual']['invented'] = None
    else:
        del timing['manual']['review']
    with pytest.raises((AssertionError, KeyError)):
        checker.validate_full_evaluation(record, manifest)


@pytest.mark.parametrize('field', checker.ATTEMPT_FIELDS.split())
def test_attempt_observations_and_charge_bindings_stay_null(metadata, field):
    record, manifest = metadata
    record['attempts']['T1-flashcards-nb-prerequisite-summary-initial'][field] = 0
    with pytest.raises(AssertionError):
        checker.validate_full_evaluation(record, manifest)


@pytest.mark.parametrize('mutation', ['missing', 'extra', 'wrong-case', 'wrong-function', 'wrong-role', 'pass', 'missing-field'])
def test_attempt_inventory_is_bound_to_manifest(metadata, mutation):
    record, manifest = metadata
    attempts = record['attempts']
    key = 'T1-flashcards-nb-prerequisite-summary-initial'
    if mutation == 'missing':
        del attempts[key]
    elif mutation == 'extra':
        attempts['invented'] = deepcopy(attempts[key])
    elif mutation == 'missing-field':
        del attempts[key]['first_outcome']
    else:
        field, value = {
            'wrong-case': ('case_id', 'T2-flashcards-nb'),
            'wrong-function': ('function', 'flashcards'),
            'wrong-role': ('role', 'target'),
            'pass': ('status', 'PASS'),
        }[mutation]
        attempts[key][field] = value
    with pytest.raises((AssertionError, KeyError)):
        checker.validate_full_evaluation(record, manifest)


@pytest.fixture
def public_main_files(metadata, tmp_path, monkeypatch):
    record, manifest = metadata
    (tmp_path / 'cases.json').write_text(json.dumps(manifest))
    (tmp_path / 'full-evaluation-results.json').write_text(json.dumps(record))
    (tmp_path / 'full-evaluation.md').write_text((FOLDER / 'full-evaluation.md').read_text())
    (tmp_path / 'README.md').write_text('Public synthetic test fixture.\n')
    monkeypatch.setattr(checker, 'root', tmp_path)
    monkeypatch.setattr(checker, 'folder', tmp_path)
    # Link failures cannot accidentally satisfy rejection assertions below.
    monkeypatch.setattr(checker, 'validate_link', lambda *args: True)
    return tmp_path


@pytest.mark.parametrize('invalid_in', ['results', 'report'])
def test_main_rejects_invalid_status_before_pass(public_main_files, capsys, invalid_in):
    path = public_main_files / ('full-evaluation-results.json' if invalid_in == 'results' else 'full-evaluation.md')
    content = path.read_text()
    content = content.replace('"status": "blocked"', '"status": "PASS"', 1) if invalid_in == 'results' else content.replace('blocked | null', 'PASS | null', 1)
    path.write_text(content)
    with pytest.raises(AssertionError):
        checker.main()
    assert 'PASS:' not in capsys.readouterr().out


@pytest.mark.parametrize('filename', ['cases.json', 'full-evaluation-results.json'])
def test_main_rejects_duplicate_json_keys(public_main_files, capsys, filename):
    path = public_main_files / filename
    # Duplicate a valid same-valued key: ordinary json.loads would accept this.
    content = path.read_text()
    path.write_text('{"status":"blocked",' + content[1:])
    with pytest.raises(ValueError, match='duplicate JSON key: status'):
        checker.main()
    assert 'PASS:' not in capsys.readouterr().out


def test_nested_duplicate_keys_rejected(tmp_path):
    path = tmp_path / 'public.json'
    path.write_text('{"nested":{"cost":null,"cost":0}}')
    with pytest.raises(ValueError, match='duplicate JSON key: cost'):
        checker.load_json(path)


def test_optimized_mode_fails_before_pass():
    import subprocess
    import sys
    process = subprocess.run([sys.executable, '-O', str(FOLDER / 'check_integrity.py')], capture_output=True, text=True)
    assert process.returncode != 0
    assert 'python -O is unsupported' in process.stderr
    assert 'PASS:' not in process.stdout


@pytest.mark.parametrize('field', ['last_report_date', 'source_evidence_ref', 'source_revision', 'hold_status'])
def test_historical_snapshot_requires_provenance(metadata, field):
    record, manifest = metadata
    record['pilot_snapshot'][field] = 'invented-current-snapshot'
    with pytest.raises(AssertionError):
        checker.validate_full_evaluation(record, manifest)


def test_main_accepts_complete_public_preparation(public_main_files, capsys):
    checker.main()
    assert 'PASS: preparatory record integrity only' in capsys.readouterr().out
