"""Owned runtime fixtures exercise the saved Quiz authority, never editorial acceptance."""
import asyncio
from copy import deepcopy
from functools import wraps

from fastapi.testclient import TestClient
import pytest

from backend.app.contracts import CreateSessionRequest
from backend.app.main import create_app
from backend.app.quiz_assets import load_quiz_candidate, QuizAssetUnavailable
from backend.app.sessions import SessionStore, LEASE_SECONDS
from backend.tests.test_sessions import Clock, ticks

def run_async(function):
    @wraps(function)
    def run(*args, **kwargs):
        return asyncio.run(function(*args, **kwargs))
    return run

REQUEST = {'documentId': 'strategisk-ledelse-v2', 'language': 'en', 'detail': 'brief', 'acknowledged': True}

async def ready(store, **changes):
    created = await store.create(CreateSessionRequest.model_validate({**REQUEST, **changes}))
    handle = created.session_handle
    await store.start_summary(handle)
    await ticks()
    assert (await store.read(handle)).session.summary
    return handle

@pytest.mark.parametrize('language', ['nb', 'en'])
@pytest.mark.parametrize('detail', ['brief', 'detailed'])
@run_async
async def test_navigation_read_never_loads_and_explicit_request_deduplicates(language, detail):
    calls = []
    release = asyncio.Event()
    async def loader(lang, level):
        calls.append((lang, level))
        await release.wait()
        return load_quiz_candidate(lang, level)[0]
    store = SessionStore(quiz_candidate_loader=loader)
    handle = await ready(store, language=language, detail=detail)
    try:
        assert (await store.read(handle)).session.quiz is None and not calls
        first, repeated = await store.start_quiz(handle), await store.start_quiz(handle)
        assert first.attempt_id == repeated.attempt_id
        await ticks()
        assert calls == [(language, detail)]
        # Starting an unrelated Summary task cannot cancel Quiz-owned work.
        await store.start_summary(handle)
        await ticks()
        assert not release.is_set()
        release.set()
        await ticks()
        view = (await store.read(handle)).session
        assert view.quiz.actual_count == 10 and view.quiz.language == language
        assert (await store.start_quiz(handle)).attempt_id == first.attempt_id
        assert not await store.publish_quiz(handle, first.attempt_id, load_quiz_candidate(language)[0])
        view.quiz.questions[0].options[0] = 'owned caller mutation'
        assert (await store.read(handle)).session.quiz.questions[0].options[0] != 'owned caller mutation'
    finally:
        release.set()
        await store.shutdown()

@pytest.mark.parametrize('case', ['shape', 'source', 'zero', 'accepted-dto', 'wrong-language'])
@run_async
async def test_raw_runtime_validation_is_atomic_and_never_trusts_accepted_dto(case):
    raw = deepcopy(load_quiz_candidate('en')[0])
    if case == 'shape':
        raw['questions'][-1]['options'] = ['only one']
        raw['questions'][0]['references'][0]['excerpt'] = 'unmatched owned fixture'
    elif case in ('source', 'zero'):
        for q in raw['questions'] if case == 'zero' else raw['questions'][:1]:
            q['references'].append({'physicalPage': 1, 'excerpt': 'unmatched owned fixture'})
    elif case == 'wrong-language':
        raw = load_quiz_candidate('nb')[0]
    else:
        from backend.app.quiz_assets import load_quiz
        raw = load_quiz('en').root.quiz
    async def loader(*_): return raw
    store = SessionStore(quiz_candidate_loader=loader)
    handle = await ready(store)
    try:
        original = (await store.read(handle)).session.summary
        await store.start_quiz(handle)
        await ticks()
        view = (await store.read(handle)).session
        assert view.summary == original
        if case == 'source':
            assert view.quiz.actual_count == 9
            assert view.quiz.questions[0].id == 'question-2'
            assert any(n.code == 'reduced-set' for n in view.quiz.notices)
        else:
            assert view.quiz is None and view.quiz_attempt.status == 'rejected'
            assert view.quiz_attempt.code == 'saved-invalid'
    finally: await store.shutdown()

@pytest.mark.parametrize('failure,code', [(QuizAssetUnavailable, 'saved-unavailable'), (ValueError, 'saved-invalid'), (RuntimeError, 'operation-failed')])
@run_async
async def test_explicit_retry_and_safe_failure_preserve_summary(failure, code):
    calls = 0
    async def loader(*_):
        nonlocal calls
        calls += 1
        if calls == 1: raise failure('owned private text must not escape')
        return load_quiz_candidate('en')[0]
    store = SessionStore(quiz_candidate_loader=loader)
    handle = await ready(store)
    try:
        first = await store.start_quiz(handle)
        await ticks()
        failed = (await store.read(handle)).session
        assert failed.quiz_attempt.code == code and failed.summary and failed.quiz is None
        assert calls == 1
        second = await store.start_quiz(handle)
        assert second.attempt_id != first.attempt_id
        await ticks()
        assert (await store.read(handle)).session.quiz and calls == 2
    finally: await store.shutdown()

@pytest.mark.parametrize('ending', ['end', 'expire'])
@run_async
async def test_late_wrong_session_duplicate_publication_cannot_revive(ending):
    clock = Clock()
    release = asyncio.Event()
    async def loader(*_):
        try: await release.wait()
        except asyncio.CancelledError: await release.wait()
        return load_quiz_candidate('en')[0]
    store = SessionStore(clock=clock, quiz_candidate_loader=loader)
    handle = await ready(store)
    other = await ready(store)
    try:
        attempt = await store.start_quiz(handle)
        await ticks()
        raw = load_quiz_candidate('en')[0]
        assert not await store.publish_quiz(other, attempt.attempt_id, raw)
        if ending == 'end': await store.end(handle)
        else: clock.advance(LEASE_SECONDS)
        assert (await store.read(handle)).status == 'rejected'
        assert not await store.publish_quiz(handle, attempt.attempt_id, raw)
        release.set()
        await ticks()
        assert (await store.read(handle)).status == 'rejected'
    finally:
        release.set()
        await store.shutdown()

@pytest.mark.parametrize('body', [{'language': 'en'}, {'quiz': {}}, {'attemptId': 'x'}, {'answer': 0}])
def test_text_free_endpoint_rejects_client_authority(body):
    with TestClient(create_app()) as client:
        created = client.post('/api/study/sessions', json=REQUEST).json()
        headers = {'X-Study-Session': created['sessionHandle']}
        assert client.post('/api/study/quiz', headers=headers, json={}).json()['code'] == 'invalid-request'
        result = client.post('/api/study/quiz', headers=headers, json=body)
        assert result.status_code == 422 and result.json() == {'status': 'rejected', 'code': 'invalid-request'}


@pytest.mark.parametrize('failure,code', [('validation', 'saved-invalid'), ('operation', 'operation-failed')])
@run_async
async def test_acceptance_failure_distinguishes_invalid_material_from_operation(monkeypatch, failure, code):
    from backend.app import sessions
    from backend.app.quiz_validation import QuizRejected
    store = SessionStore()
    handle = await ready(store)
    original = (await store.read(handle)).session.summary
    def reject(*args, **kwargs):
        raise (QuizRejected if failure == 'validation' else RuntimeError)('owned private detail')
    monkeypatch.setattr(sessions, 'accept_quiz', reject)
    try:
        await store.start_quiz(handle)
        await ticks()
        view = (await store.read(handle)).session
        assert view.quiz is None and view.quiz_attempt.status == 'rejected'
        assert view.quiz_attempt.code == code and view.summary == original
        assert 'owned private detail' not in view.model_dump_json()
    finally:
        await store.shutdown()


@pytest.mark.parametrize('reject', [False, True])
@run_async
async def test_expiry_during_acceptance_never_publishes_or_renews(monkeypatch, reject):
    from backend.app import sessions
    from backend.app.quiz_validation import QuizRejected
    clock = Clock()
    original_accept = sessions.accept_quiz
    def accept_then_expire(*args, **kwargs):
        accepted = original_accept(*args, **kwargs)
        clock.advance(LEASE_SECONDS)
        if reject:
            raise QuizRejected('owned validation failure')
        return accepted
    monkeypatch.setattr(sessions, 'accept_quiz', accept_then_expire)
    store = SessionStore(clock=clock)
    handle = await ready(store)
    try:
        await store.start_quiz(handle)
        workspace = store._workspaces[handle]
        last_contact = workspace.last_contact
        await ticks()
        assert not workspace.active and workspace.quiz is None and workspace.summary is None
        assert workspace.last_contact == last_contact
        assert (await store.read(handle)).code == 'unavailable'
        assert (await store.heartbeat(handle)).code == 'unavailable'
    finally:
        await store.shutdown()


@pytest.mark.parametrize('first_release', ['summary', 'quiz'])
@run_async
async def test_end_with_both_function_tasks_holds_capacity_until_both_release(first_release):
    from backend.app.demo_assets import load_candidate
    releases = {name: asyncio.Event() for name in ('summary', 'quiz')}
    cancelled = {name: asyncio.Event() for name in releases}
    summary_calls = 0
    async def wait_for_release(name):
        try:
            await releases[name].wait()
        except asyncio.CancelledError:
            cancelled[name].set()
            await releases[name].wait()
    async def summary_loader(language, detail):
        nonlocal summary_calls
        summary_calls += 1
        if summary_calls > 1:
            await wait_for_release('summary')
        return load_candidate(language, detail)
    async def quiz_loader(language, detail):
        await wait_for_release('quiz')
        return load_quiz_candidate(language, detail)[0]
    store = SessionStore(candidate_loader=summary_loader, quiz_candidate_loader=quiz_loader)
    handle = await ready(store)
    other = await store.create(CreateSessionRequest.model_validate(REQUEST))
    try:
        quiz_attempt = await store.start_quiz(handle)
        summary_attempt = await store.start_summary(handle)
        await ticks()
        workspace = store._workspaces[handle]
        assert len(workspace.tasks) == 2
        await store.end(handle)
        await ticks()
        assert all(event.is_set() for event in cancelled.values())
        assert not workspace.active and workspace.summary is None and workspace.quiz is None
        assert (await store.read(handle)).code == 'unavailable'
        assert not await store.publish(handle, summary_attempt.attempt_id, load_candidate('en', 'brief'))
        assert not await store.publish_quiz(handle, quiz_attempt.attempt_id, load_quiz_candidate('en')[0])
        assert (await store.create(CreateSessionRequest.model_validate(REQUEST))).code == 'capacity'
        releases[first_release].set()
        await ticks()
        await store.sweep()
        assert len(workspace.tasks) == 1
        assert (await store.create(CreateSessionRequest.model_validate(REQUEST))).code == 'capacity'
        assert (await store.read(other.session_handle)).status == 'active'
        releases['quiz' if first_release == 'summary' else 'summary'].set()
        await ticks()
        await store.sweep()
        assert handle not in store._workspaces
        assert (await store.create(CreateSessionRequest.model_validate(REQUEST))).status == 'created'
    finally:
        for event in releases.values():
            event.set()
        await store.shutdown()
