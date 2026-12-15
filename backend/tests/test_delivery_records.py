"""Focused public/synthetic delivery regressions; no app/API/private/ledger reads."""
import copy
import importlib.util
import json
import re
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


checker = module('delivery_integrity', ROOT / 'delivery/check_integrity.py')
helper = module('delivery_local', ROOT / 'delivery/verify_local.py')


class DeliveryRecordsTests(unittest.TestCase):
    def setUp(self):
        self.source = checker.public_path(ROOT, checker.CANONICAL).read_text()
        self.rows = checker.load_json(ROOT, 'delivery/requirements.json')
        self.identity = checker.load_json(ROOT, 'delivery/identity.json')
        self.entry = checker.public_path(ROOT, 'delivery/README.md').read_text()

    def test_original_inventory_valid(self):
        checker.validate_records(self.rows, self.source)
        checker.validate_identity(self.identity)
        checker.validate_rendered(checker.public_path(ROOT, 'delivery/requirements.md').read_text(), self.rows)

    def test_missing_duplicate_retired_and_changed_wording_rejected(self):
        variants = [self.rows[:-1], self.rows + [self.rows[0]]]
        for field, value in [('id', 'FR-16'), ('wording', 'waived'), ('owners', '4.10'), ('action', ''), ('evidence', []), ('status', 'pass'), ('index_snapshot', 'execution revision')]:
            rows = copy.deepcopy(self.rows)
            rows[0][field] = value
            variants.append(rows)
        for rows in variants:
            with self.subTest(first=rows[0]['id']), self.assertRaises(ValueError):
                checker.validate_records(rows, self.source)

    def test_fixed_public_inventory_rejects_noncanonical_and_private_paths(self):
        for name in ['.aws/credentials', '.env', 'arbitrary.json', '../README.md', '/README.md', r'C:\outside', 'C:/outside', r'frontend\dist\index.html', './README.md', 'frontend//dist/index.html', 'frontend/dist/../dist/index.html', 'demo/assets/other.pdf']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                checker.public_path(ROOT, name)

    def test_allowlisted_path_symlink_parent_and_file_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            target = root / 'owned-synthetic-target'
            target.write_text('synthetic only')
            (root / 'README.md').symlink_to(target)
            with self.assertRaisesRegex(ValueError, 'Symlink'):
                checker.public_path(root, 'README.md')
            (root / 'frontend').symlink_to(root, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, 'Symlink'):
                checker.public_path(root, 'frontend/dist/index.html')

    def test_identity_fields_and_exact_disjoint_inventories_required(self):
        variants = []
        for field in ['source_base_revision', 'local_source_tree', 'local_workflow_checkpoint', 'spec_baseline_commit', 'planning_revision', 'demo_sha256', 'readiness', 'built_observation']:
            value = copy.deepcopy(self.identity)
            value[field] = 'invented'
            variants.append(value)
        for field in ['source_files', 'configuration', 'built_files', 'evidence_records']:
            missing = copy.deepcopy(self.identity)
            missing[field].pop(next(iter(missing[field])))
            variants.append(missing)
            extra = copy.deepcopy(self.identity)
            extra[field]['.aws/credentials'] = '0' * 64
            variants.append(extra)
        overlap = copy.deepcopy(self.identity)
        overlap['configuration']['Dockerfile'] = overlap['source_files']['Dockerfile']
        variants.append(overlap)
        override = copy.deepcopy(overlap)
        override['configuration']['Dockerfile'] = '0' * 64
        variants.append(override)
        for identity in variants:
            with self.subTest(keys=list(identity)), self.assertRaises(ValueError):
                checker.validate_identity(identity)

    def test_identity_rejected_before_metadata_selected_reads(self):
        value = copy.deepcopy(self.identity)
        value['source_files']['.aws/credentials'] = '0' * 64
        with patch.object(checker, 'load_json', return_value=value), patch.object(checker, 'public_path', side_effect=AssertionError('No metadata-driven read permitted')):
            with self.assertRaisesRegex(ValueError, 'identity inventory'):
                checker.verified_inputs(ROOT)

    def fixture_inputs(self, root):
        names = checker.SOURCE_FILES | checker.CONFIGURATION_FILES | checker.BUILT_FILES | {'delivery/identity.json'}
        for name in names:
            destination = root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(checker.public_path(ROOT, name), destination)

    def test_changed_build_source_and_symlink_index_rejected_before_staging(self):
        built_script = next(name for name in checker.BUILT_FILES if name.endswith('.js'))
        for name in ['Dockerfile', 'frontend/dist/index.html', built_script]:
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory).resolve()
                self.fixture_inputs(root)
                (root / name).write_text('owned changed public bytes')
                with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'Changed public input'):
                    checker.verified_inputs(root)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            self.fixture_inputs(root)
            (root / 'frontend/dist/index.html').unlink()
            target = root / 'owned-synthetic-secret'
            target.write_text('must not be read through symlink')
            (root / 'frontend/dist/index.html').symlink_to(target)
            with patch.object(helper, 'ROOT', root), patch.dict(sys.modules, {'check_integrity': checker}), self.assertRaisesRegex(ValueError, 'Symlink'):
                helper.main()

    def test_extra_retired_duplicate_rendered_heading_rejected(self):
        original = checker.public_path(ROOT, 'delivery/requirements.md').read_text()
        for heading in ['FR-16', 'FR-1', 'UX-DR26', 'FR-16 hidden extra']:
            with self.subTest(heading=heading), self.assertRaisesRegex(ValueError, 'Rendered inventory'):
                checker.validate_rendered(original + '\n## ' + heading + '\n\nextra', self.rows)

    def test_numbered_block_swaps_duplicate_status_and_conflicting_readiness_rejected(self):
        checker.validate_entry(self.entry, self.source)
        pieces = self.entry.split('### Block ')
        swapped = pieces[0] + '### Block ' + pieces[2] + '### Block ' + pieces[1] + ''.join('### Block ' + p for p in pieces[3:])
        variants = [swapped, self.entry + '\n### Block 1 — blocked\n', self.entry.replace('### Block 2', '### Block 1'), self.entry.replace('1 — blocked', '1 — unverified'), self.entry.replace('**Given**', '**Assume**', 1), re.sub(r'Owner/action: [^\n]+', 'Owner/action: ', self.entry, count=1), self.entry + '\nReadiness: complete\n', self.entry + '\nReadiness: blocked-by-missing-evidence\n']
        for entry in variants:
            with self.subTest(length=len(entry)), self.assertRaises(ValueError):
                checker.validate_entry(entry, self.source)

    def test_markdown_anchor_validation_handles_duplicate_headings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / 'README.md').write_text('# Real heading\n\n## Real heading\n')
            checker.validate_link(root, 'delivery/README.md', '../README.md#real-heading')
            checker.validate_link(root, 'delivery/README.md', '../README.md#real-heading-1')
            for link in ['../README.md#missing', '../README.md#', '../README.md#real-heading-2']:
                with self.subTest(link=link), self.assertRaisesRegex(ValueError, 'fragment'):
                    checker.validate_link(root, 'delivery/README.md', link)
            with self.assertRaisesRegex(ValueError, 'Broken public evidence link'):
                checker.validate_link(root, 'delivery/README.md', '../deployment/context-files.json')

    def test_evidence_bindings_and_changed_public_record_rejected(self):
        checker.validate_evidence_bindings(self.rows, self.identity)
        rows = copy.deepcopy(self.rows)
        first = next(iter(rows[0]['evidence_bindings']))
        rows[0]['evidence_bindings'][first]['sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'evidence identity'):
            checker.validate_evidence_bindings(rows, self.identity)
        with tempfile.TemporaryDirectory() as directory:
            changed = Path(directory) / 'owned-public-record'
            changed.write_text('synthetic mutation')
            with patch.object(checker, 'verified_inputs', return_value=(self.identity, {})), patch.object(checker, 'public_path', return_value=changed), self.assertRaisesRegex(ValueError, 'Changed public evidence record'):
                checker.check(ROOT)

    def test_duplicate_metadata_keys_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / 'delivery').mkdir()
            (root / 'delivery/identity.json').write_text('{"source_files": {}, "source_files": {}}')
            with self.assertRaisesRegex(ValueError, 'Duplicate metadata'):
                checker.load_json(root, 'delivery/identity.json')

    def test_actual_child_launch_environment_installs_guard_without_external_operations(self):
        # -S lets us install fake transports BEFORE site.main imports the actual
        # PYTHONPATH-provided sitecustomize. Even a missing/broken guard cannot
        # perform real DNS/socket I/O: every underlying transport is a fake.
        probe = '''import socket
class FakeSocket:
    def connect(self, *args): raise AssertionError("underlying connect reached")
    def connect_ex(self, *args): raise AssertionError("underlying connect_ex reached")
    def sendto(self, *args): raise AssertionError("underlying datagram reached")
    def sendmsg(self, *args): raise AssertionError("underlying sendmsg reached")
def fake_dns(*args, **kwargs): raise AssertionError("underlying DNS reached")
socket.socket = FakeSocket
socket.getaddrinfo = fake_dns
socket.gethostbyname = fake_dns
socket.gethostbyname_ex = fake_dns
socket.gethostbyaddr = fake_dns
import site
site.main()
s = socket.socket()
for operation in (lambda: socket.getaddrinfo("forbidden.invalid", 443), lambda: socket.gethostbyname("forbidden.invalid"), lambda: socket.gethostbyname_ex("forbidden.invalid"), lambda: socket.gethostbyaddr("192.0.2.1"), lambda: s.connect(("192.0.2.1", 443)), lambda: s.connect_ex(("192.0.2.1", 443)), lambda: s.sendto(b"owned", ("192.0.2.1", 443)), lambda: s.sendmsg([b"owned"])):
    try:
        operation()
    except RuntimeError as error:
        assert "denied" in str(error)
    else:
        raise AssertionError("guard absent")
print("PASS: actual child environment guards fake-only forbidden transports")
'''
        with tempfile.TemporaryDirectory() as directory:
            stage = Path(directory).resolve()
            environment = helper.child_environment(stage)
            stdout, stderr, code = helper.run_owned([sys.executable, '-S', '-c', probe], stage, environment)
            self.assertEqual(code, 0, stderr)
            # Removing the launch binding must make this very same probe fail.
            missing = dict(environment)
            missing.pop('PYTHONPATH')
            stdout, stderr, code = helper.run_owned([sys.executable, '-S', '-c', probe], stage, missing)
            self.assertNotEqual(code, 0)
            self.assertIn('underlying DNS reached', stderr)


if __name__ == '__main__':
    unittest.main()
