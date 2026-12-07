"""Owned runtime fixtures exercise the saved Flashcard authority, never editorial acceptance."""
import asyncio
from copy import deepcopy
from functools import wraps

from fastapi.testclient import TestClient
import pytest

from backend.app.contracts import CreateSessionRequest
from backend.app.main import create_app
from backend.app.flashcard_assets import load_flashcard_candidate, FlashcardAssetUnavailable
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
        return load_flashcard_candidate(lang, level)[0]
    store = SessionStore(flashcard_candidate_loader=loader)
    handle = await ready(store, language=language, detail=detail)
    try:
        assert (await store.read(handle)).session.flashcards is None and not calls
        first, repeated = await store.start_flashcard(handle), await store.start_flashcard(handle)
        assert first.attempt_id == repeated.attempt_id
        await ticks()
        assert calls == [(language, detail)]
        # Starting an unrelated Summary task cannot cancel Flashcard-owned work.
        await store.start_summary(handle)
        await ticks()
        assert not release.is_set()
        release.set()
        await ticks()
        view = (await store.read(handle)).session
        assert view.flashcards.actual_count == 10 and view.flashcards.language == language
        assert (await store.start_flashcard(handle)).attempt_id == first.attempt_id
        assert not await store.publish_flashcard(handle, first.attempt_id, load_flashcard_candidate(language)[0])
        view.flashcards.cards[0].answer.source_ids[0] = 'owned-caller-mutation'
        assert (await store.read(handle)).session.flashcards.cards[0].answer.source_ids[0] != 'owned-caller-mutation'
    finally:
        release.set()
        await store.shutdown()

@pytest.mark.parametrize('case', ['shape', 'source', 'zero', 'accepted-dto', 'wrong-language'])
@run_async
async def test_raw_runtime_validation_is_atomic_and_never_trusts_accepted_dto(case):
    raw = deepcopy(load_flashcard_candidate('en')[0])
    if case == 'shape':
        raw['cards'][-1]['answer'] = []
        raw['cards'][0]['references'][0]['excerpt'] = 'unmatched owned fixture'
    elif case in ('source', 'zero'):
        for q in raw['cards'] if case == 'zero' else raw['cards'][:1]:
            q['references'].append({'physicalPage': 1, 'excerpt': 'unmatched owned fixture'})
    elif case == 'wrong-language':
        raw = load_flashcard_candidate('nb')[0]
    else:
        from backend.app.flashcard_assets import load_flashcards
        raw = load_flashcards('en').root.flashcards
    async def loader(*_): return raw
    store = SessionStore(flashcard_candidate_loader=loader)
    handle = await ready(store)
    try:
        await store.start_summary(handle)
        await ticks()
        original = (await store.read(handle)).session.summary
        await store.start_flashcard(handle)
        await ticks()
        view = (await store.read(handle)).session
        assert view.summary == original
        if case == 'source':
            assert view.flashcards.actual_count == 9
            assert view.flashcards.cards[0].id == 'card-2'
            assert any(n.code == 'reduced-set' for n in view.flashcards.notices)
        else:
            assert view.flashcards is None and view.flashcard_attempt.status == 'rejected'
            assert view.flashcard_attempt.code == 'saved-invalid'
    finally: await store.shutdown()

@pytest.mark.parametrize('failure,code', [(FlashcardAssetUnavailable, 'saved-unavailable'), (ValueError, 'saved-invalid'), (RuntimeError, 'operation-failed')])
@run_async
async def test_explicit_retry_and_safe_failure_preserve_summary(failure, code):
    calls = 0
    async def loader(*_):
        nonlocal calls
        calls += 1
        if calls == 1: raise failure('owned private text must not escape')
        return load_flashcard_candidate('en')[0]
    store = SessionStore(flashcard_candidate_loader=loader)
    handle = await ready(store)
    await store.start_summary(handle)
    await ticks()
    try:
        first = await store.start_flashcard(handle)
        await ticks()
        failed = (await store.read(handle)).session
        assert failed.flashcard_attempt.code == code and failed.summary and failed.flashcards is None
        assert calls == 1
        second = await store.start_flashcard(handle)
        assert second.attempt_id != first.attempt_id
        await ticks()
        assert (await store.read(handle)).session.flashcards and calls == 2
    finally: await store.shutdown()

@pytest.mark.parametrize('ending', ['end', 'expire'])
@run_async
async def test_late_wrong_session_duplicate_publication_cannot_revive(ending):
    clock = Clock()
    release = asyncio.Event()
    async def loader(*_):
        try: await release.wait()
        except asyncio.CancelledError: await release.wait()
        return load_flashcard_candidate('en')[0]
    store = SessionStore(clock=clock, flashcard_candidate_loader=loader)
    handle = await ready(store)
    other = await ready(store)
    try:
        attempt = await store.start_flashcard(handle)
        await ticks()
        raw = load_flashcard_candidate('en')[0]
        assert not await store.publish_flashcard(other, attempt.attempt_id, raw)
        if ending == 'end': await store.end(handle)
        else: clock.advance(LEASE_SECONDS)
        assert (await store.read(handle)).status == 'rejected'
        assert not await store.publish_flashcard(handle, attempt.attempt_id, raw)
        release.set()
        await ticks()
        assert (await store.read(handle)).status == 'rejected'
    finally:
        release.set()
        await store.shutdown()


@pytest.mark.parametrize('body', [{'language': 'en'}, {'flashcards': {}}, {'attemptId': 'x'}, {'answer': 'x'}])
def test_text_free_endpoint_rejects_client_authority(body):
    with TestClient(create_app()) as client:
        created = client.post('/api/study/sessions', json=REQUEST).json()
        headers = {'X-Study-Session': created['sessionHandle']}
        result = client.post('/api/study/flashcards', headers=headers, json=body)
        assert result.status_code == 422
        assert result.json() == {'status': 'rejected', 'code': 'invalid-request'}
        assert client.get('/api/study/session', headers=headers).json()['session']['flashcards'] is None

@pytest.mark.parametrize('second,third', [('quiz', 'flashcard'), ('flashcard', 'quiz')])
@run_async
async def test_two_owned_function_limit_and_expiry_clear_all_card_material(second, third):
    from backend.app.demo_assets import load_candidate
    from backend.app.quiz_assets import load_quiz_candidate
    clock = Clock()
    release = asyncio.Event()
    block_summary = False
    calls = []
    async def summary_loader(language, detail):
        if block_summary:
            calls.append('summary')
            await release.wait()
        return load_candidate(language, detail)
    async def cards_loader(language, detail):
        calls.append('flashcard')
        await release.wait()
        return load_flashcard_candidate(language, detail)[0]
    async def quiz_loader(language, detail):
        calls.append('quiz')
        await release.wait()
        return load_quiz_candidate(language, detail)[0]
    store = SessionStore(clock=clock, candidate_loader=summary_loader, quiz_candidate_loader=quiz_loader,
                         flashcard_candidate_loader=cards_loader)
    handle = await ready(store)
    try:
        await store.start_summary(handle)
        await ticks()
        assert (await store.read(handle)).session.summary
        block_summary = True
        summary = await store.start_summary(handle)
        admitted = await getattr(store, 'start_' + second)(handle)
        await ticks()
        workspace = store._workspaces[handle]
        owned = dict(workspace.tasks)
        assert (await getattr(store, 'start_' + third)(handle)).code == 'capacity'
        assert workspace.tasks == owned
        assert workspace.attempt.id == summary.attempt_id
        assert getattr(workspace, second + '_attempt').id == admitted.attempt_id
        assert getattr(workspace, third + '_attempt') is None
        assert all(not task.done() and not task.cancelling() for task in owned.values())
        assert calls == ['summary', second]
        release.set()
        await ticks()
        view = (await store.read(handle)).session
        assert view.summary and getattr(view, second + '_attempt').status == 'accepted'
        assert getattr(view, third + '_attempt') is None
        clock.advance(LEASE_SECONDS)
        assert (await store.read(handle)).status == 'rejected'
        assert workspace.flashcards is None and workspace.flashcard_attempt is None
        assert workspace.quiz is None and workspace.quiz_attempt is None
        assert workspace.document is None and workspace.summary is None
    finally:
        release.set()
        await store.shutdown()
