"""Offline checks for current-image binding and explicit fixture test selection."""
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
import scripts.verify_own_pdf_container as harness
from scripts.docker_demo import digest, UnsafeContext


@pytest.fixture
def owned_image(tmp_path, monkeypatch):
    root = tmp_path.resolve()
    data = {'backend/app/main.py': b'owned-runtime', 'demo/assets/source.pdf': b'owned-pdf',
            'frontend/src/App.tsx': b'owned-source', 'frontend/dist/index.html': b'owned-index',
            'frontend/dist/assets/owned.js': b'owned-build'}
    for name, raw in data.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    files = {name: digest(raw) for name, raw in data.items() if not name.startswith('frontend/dist/')}
    expected = {name: digest(raw) for name, raw in data.items() if not name.startswith('frontend/src/')}
    monkeypatch.setattr(harness, 'ROOT', root)
    monkeypatch.setattr(harness, 'read_manifest', lambda: files)
    return root, expected


def test_current_image_is_compared_and_selected_by_immutable_id(owned_image, monkeypatch):
    _, expected = owned_image
    calls = []
    image_id = 'sha256:' + 'a' * 64
    def docker(*args, **kwargs):
        calls.append(args)
        return SimpleNamespace(stdout=image_id if args[0] == 'image' else json.dumps(expected))
    monkeypatch.setattr(harness, 'docker', docker)
    assert harness.verified_image('owned:mutable') == image_id
    run = calls[1]
    assert 'owned:mutable' not in run and image_id in run
    assert '--network=none' in run and '--rm' in run
    assert not any('mount' in argument or 'volume' in argument for argument in run)


@pytest.mark.parametrize('changed', ['backend/app/main.py', 'frontend/dist/index.html', 'extra'])
def test_stale_or_extra_image_contents_reject_before_browser_cases(owned_image, monkeypatch, changed):
    _, expected = owned_image
    expected[changed] = 'b' * 64
    monkeypatch.setattr(harness, 'docker', lambda *args, **kwargs: SimpleNamespace(
        stdout='sha256:' + 'a' * 64 if args[0] == 'image' else json.dumps(expected)))
    with pytest.raises(UnsafeContext, match='differs'):
        harness.verified_image()


def test_changed_current_input_rejects_before_any_image_execution(owned_image, monkeypatch):
    root, _ = owned_image
    (root / 'frontend/src/App.tsx').write_bytes(b'changed-after-review')
    def forbidden(*args, **kwargs): raise AssertionError('Unreviewed input reached Docker')
    monkeypatch.setattr(harness, 'docker', forbidden)
    with pytest.raises(UnsafeContext, match='Approved input changed'):
        harness.verified_image()


def test_fixture_launch_uses_verified_id_and_explicit_test_selection(tmp_path, monkeypatch):
    root = tmp_path.resolve()
    fixture = root / harness.FIXTURE
    fixture.parent.mkdir(parents=True)
    fixture.write_text('install_network_boundary()')
    image_id, calls, browser = 'sha256:' + 'c' * 64, [], []
    monkeypatch.setattr(harness, 'ROOT', root)
    monkeypatch.setattr(harness, 'local_engine', lambda: None)
    monkeypatch.setattr(harness, 'read_manifest', lambda: {})
    monkeypatch.setattr(harness, 'verified_image', lambda: image_id)
    monkeypatch.setattr(harness, 'available_port', lambda: 8017)
    monkeypatch.setattr(harness, 'fetch', lambda *args: (200, {}, b''))
    monkeypatch.setattr(harness, 'docker', lambda *args, **kwargs: calls.append(args) or SimpleNamespace(stdout='owned'))
    monkeypatch.setattr(harness.subprocess, 'run', lambda *args, **kwargs: browser.append(kwargs['env']))
    harness.verify('owned-case')
    assert image_id in calls[0] and harness.IMAGE not in calls[0]
    assert browser[0]['PLAYWRIGHT_OWN_PDF_FIXTURE'] == browser[0]['PLAYWRIGHT_EXTERNAL_SERVER'] == '1'
    assert calls[-1][0:2] == ('rm', '-f')
