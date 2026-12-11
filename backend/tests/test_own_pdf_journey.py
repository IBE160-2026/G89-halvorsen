"""Story 4.7 integrated API journey. Owned PDF, synthetic proof and fake transport."""
import asyncio
import hashlib

import pytest
from fastapi.testclient import TestClient
from backend.app.main import create_app
from backend.app.sessions import SessionStore
from backend.tests.own_pdf_server import create_fixture_app, owned_pdf
from backend.tests.test_generation import no_network


@pytest.mark.parametrize('language', ['nb', 'en'])
@pytest.mark.parametrize('detail', ['brief', 'detailed'])
def test_real_preparation_single_bound_continuation_and_both_practice_orders(tmp_path, language, detail):
    app = create_fixture_app(tmp_path.resolve(), port=8000)
    raw = owned_pdf()
    try:
        with TestClient(app) as client:
            assert client.get('/api/study/capability').json() == {'startup': 'own-pdf'}
            registration = client.post('/api/study/preparations', json={'sourceSha256': hashlib.sha256(raw).hexdigest(), 'language': language, 'detail': detail, 'acknowledged': True}).json()
            handle, source = registration['sessionHandle'], registration['attemptId']
            headers = {'X-Study-Session': handle}
            assert client.put(f'/api/study/preparations/{source}/pdf', headers=headers, content=raw).json()['phase'] == 'extracting'
            for _ in range(300):
                outcome = client.get(f'/api/study/preparations/{source}', headers=headers).json()
                if outcome['phase'] == 'source-ready': break
                client.portal.call(asyncio.sleep, .01)
            assert outcome['phase'] == 'source-ready'
            assert app.state.fixture_counts['dispatches'] == 0
            assert client.put(f'/api/study/preparations/{source}/pdf', headers=headers, content=raw).json()['code'] == 'unavailable'
            order = ('summary', 'quiz', 'flashcards') if detail == 'brief' else ('summary', 'flashcards', 'quiz')
            for kind in order:
                view = client.get('/api/study/session', headers=headers).json()['session']
                intent = {'sourceAttemptId': source, 'intentId': view['generationIntents'][kind]}
                admitted = client.post(f'/api/study/{kind}', headers=headers, json=intent).json()
                assert admitted['status'] == 'loading'
                attribute = {'summary': 'attempt', 'quiz': 'quizAttempt', 'flashcards': 'flashcardAttempt'}[kind]
                for _ in range(300):
                    view = client.get('/api/study/session', headers=headers).json()['session']
                    if view[attribute]['status'] != 'loading': break
                    client.portal.call(asyncio.sleep, .01)
                assert view[attribute]['status'] == 'accepted'
                bundle = view[kind]
                assert bundle['language'] == language and bundle['documentId'] == view['documentId']
                assert bundle['sources'][0]['segments'][0]['text'] == 'Owned useful text.'
                if kind == 'summary': assert bundle['detail'] == detail
                else: assert bundle['actualCount'] == 1
                # Server dedup is independent of the browser one-shot guard.
                replay = client.post(f'/api/study/{kind}', headers=headers, json=intent).json()
                assert replay['attemptId'] == admitted['attemptId']
            counts = client.get('/__fixture/state').json()
            assert counts['registrations'] == counts['preparations'] == 1
            assert counts['dispatches'] == 3 and counts['rawCopies'] == 0
            assert client.post('/api/study/end', headers=headers, json={}).json() == {'status': 'ended'}
            assert client.get('/api/study/session', headers=headers).json()['code'] == 'unavailable'
    finally: app.state.fixture_budget.close()


def test_advisory_capability_inspects_only_explicit_composition_not_keys_or_services(tmp_path, monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY', 'owned-dummy-unused')
    class UnreadableService:
        def __getattribute__(self, name): raise AssertionError('Capability must not inspect provider/accounting')
    for service, expected in [(None, 'saved'), (UnreadableService(), 'own-pdf')]:
        app = create_app(tmp_path, session_factory=lambda: SessionStore(pdf_scratch=tmp_path / expected, generation_service=service))
        with TestClient(app) as client:
            response = client.get('/api/study/capability')
            assert response.json() == {'startup': expected}
            assert response.headers['cache-control'] == 'no-store'
            assert client.get('/api/health').json() == {'status': 'ok'}


@pytest.mark.parametrize('scenario', ['busy-once', 'invalid-once', 'setup'])
def test_source_ready_failure_reuses_source_and_never_automatically_admits(tmp_path, scenario):
    app = create_fixture_app(tmp_path.resolve())
    try:
        with TestClient(app) as client:
            client.post('/__fixture/config', json={'scenario': scenario})
            raw = owned_pdf()
            reg = client.post('/api/study/preparations', json={'sourceSha256': hashlib.sha256(raw).hexdigest(), 'language': 'en', 'detail': 'brief', 'acknowledged': True}).json()
            headers = {'X-Study-Session': reg['sessionHandle']}
            path = f"/api/study/preparations/{reg['attemptId']}"
            client.put(path + '/pdf', headers=headers, content=raw)
            for _ in range(300):
                if client.get(path, headers=headers).json()['phase'] == 'source-ready': break
                client.portal.call(asyncio.sleep, .01)
            view = client.get('/api/study/session', headers=headers).json()['session']
            body = {'sourceAttemptId': reg['attemptId'], 'intentId': view['generationIntents']['summary']}
            admitted = client.post('/api/study/summary', headers=headers, json=body).json()
            if scenario in ('busy-once', 'setup'): assert admitted['code'] == ('busy' if scenario == 'busy-once' else 'setup-required')
            else:
                for _ in range(300):
                    view = client.get('/api/study/session', headers=headers).json()['session']
                    if view['attempt']['status'] != 'loading': break
                    client.portal.call(asyncio.sleep, .01)
                assert view['attempt']['status'] == 'rejected'
            for _ in range(5): client.get(path, headers=headers)
            assert app.state.fixture_counts['summary'] == 1
            assert app.state.fixture_counts['registrations'] == app.state.fixture_counts['uploads'] == app.state.fixture_counts['preparations'] == 1
    finally: app.state.fixture_budget.close()
