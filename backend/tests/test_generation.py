"""Owned offline text and numeric directories, never real usage/quality evidence."""
import asyncio
from dataclasses import replace
import json
import socket

import httpx2 as httpx
import pytest

from backend.app import preflight as p
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED
from backend.app.contracts import GenerationIntent, PreparationRegistration
from backend.app.generation import Service, HTTPXAdapter
from backend.app.pdf_ipc import PdfResult, PhysicalPage, PageDiagnostic
from backend.app.sessions import SessionStore
from backend.app.source_policy import assess_source
from backend.tests.test_preflight import configuration, evidence

TEXT = 'Original source with café. More original text.'


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def denied(*args, **kwargs):
        raise AssertionError('External network forbidden')
    for name in ('create_connection', 'getaddrinfo', 'gethostbyname', 'gethostbyname_ex', 'gethostbyaddr'):
        monkeypatch.setattr(socket, name, denied)
    for name in ('connect', 'connect_ex', 'sendto', 'sendmsg'):
        if hasattr(socket.socket, name):
            monkeypatch.setattr(socket.socket, name, denied)


def candidate(function='summary', language='nb', detail='brief', *, refs=None):
    refs = refs or [{'physicalPage': 1, 'excerpt': 'Original source with café.'}]
    if function == 'summary':
        return {'language': language, 'detail': detail, 'blocks': [
            {'type': 'heading', 'level': 2, 'content': [{'text': '<script>inert</script>', 'emphasis': 'plain'}]},
            {'type': 'prose', 'content': [{'text': 'A learning explanation.', 'emphasis': 'plain'}], 'references': refs}]}
    if function == 'flashcards':
        return {'version': 1, 'language': language, 'cards': [{'front': 'Question?', 'answer': 'Answer.', 'references': refs}]}
    return {'version': 1, 'language': language, 'questions': [{'question': 'Question?',
        'options': ['One', 'Two', 'Three', 'Four'], 'correctOptionIndex': 0,
        'explanation': 'An explanation.', 'references': refs}]}


def envelope(value, cost='0.001', *, finish='stop'):
    result = {'choices': [{'finish_reason': finish, 'message': {'content': json.dumps(value)}}]}
    if cost is not None:
        result['usage'] = {'cost': cost}
    return result


def response(value, **kwargs):
    return httpx.Response(200, stream=httpx.ByteStream(json.dumps(value).encode()), **kwargs)


async def setup(tmp_path, handler, *, language='nb', detail='brief', clock=None, budget=None, service=None, diagnostics=()):
    if budget is None:
        directory = tmp_path / 'numeric'
        directory.mkdir()
        budget = Budget(directory, initial_known=0, initial_held=[], verified=True)
    config = configuration()
    service = service or Service(config, lambda plan: replace(evidence(plan, config), valid_until=plan.deadline),
                                  budget, HTTPXAdapter(httpx.MockTransport(handler)))
    store = SessionStore(clock=clock or (lambda: 1), pdf_scratch=tmp_path / 'scratch', generation_service=service)
    registration = PreparationRegistration(sourceSha256='c' * 64, language=language, detail=detail, acknowledged=True)
    registered = await store.register_preparation(registration)
    workspace = store._workspaces[registered.session_handle]
    prep = workspace.preparation
    prep.expiry.cancel()
    prep.scope = (await assess_source(PdfResult(registered.session_handle, registered.attempt_id,
        (PhysicalPage(1, TEXT, diagnostics),)))).scope
    prep.state, prep.completed, prep.transport_released = 'source-ready', True, True
    store._heavy = None
    await store.read(registered.session_handle)
    return store, registered, workspace, budget


def intent(registered, workspace, function='summary'):
    return GenerationIntent(sourceAttemptId=registered.attempt_id, intentId=workspace.generation_intents[function])


async def run(store, registered, workspace, function='summary'):
    started = await store.start_generation(registered.session_handle, function, intent(registered, workspace, function))
    assert started.status == 'loading'
    await asyncio.gather(workspace.tasks[started.attempt_id])
    return started


@pytest.mark.parametrize('function,language,detail', [
    *(('summary', l, d) for l in ('nb', 'en') for d in ('brief', 'detailed')),
    *((f, l, 'brief') for f in ('flashcards', 'quiz') for l in ('nb', 'en'))])
def test_eight_complete_chains_exact_body_sources_and_settlement(tmp_path, function, language, detail, caplog):
    sent = []
    def handler(request):
        sent.append(request.content)
        assert request.headers['accept-encoding'] == 'identity'
        assert 'authorization' not in request.headers
        return response(envelope(candidate(function, language, detail)))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler, language=language, detail=detail)
        try:
            scope = workspace.preparation.scope
            admitted = await run(store, reg, workspace, function)
            assert len(sent) == 1
            expected = p.build(scope, function, language, detail, configuration(), admitted_at=1, deadline=121)
            assert sent[0] == expected.body
            view = (await store.read(reg.session_handle)).session
            result = getattr(view, {'summary': 'summary', 'quiz': 'quiz', 'flashcards': 'flashcards'}[function])
            assert result.document_id == view.document_id
            assert result.sources[0].file_name == 'Uploaded PDF'
            assert result.sources[0].segments[0].text == 'Original source with café.'
            assert not any(n.code == 'saved-material' for n in result.notices)
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
            assert store._heavy is None and workspace.study_plan is None
            # Replaying admitted intent is never a second charged call.
            replay = GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=workspace.generation_runs[function][0])
            assert (await store.start_generation(reg.session_handle, function, replay)).attempt_id == admitted.attempt_id
            assert len(sent) == 1
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert not caplog.records


@pytest.mark.parametrize('kind', ['blocks', 'heading-runs', 'prose-runs', 'list-items', 'list-runs', 'prose-refs', 'list-refs', 'invalid-source', 'list-invalid-source'])
def test_summary_relaxed_wire_still_rejects_overlimits_and_invalid_sources(tmp_path, kind, caplog, capsys):
    value = candidate()
    prose = value['blocks'][1]
    item = {'content': prose['content'], 'references': prose['references']}
    if kind == 'blocks':
        value['blocks'] = [value['blocks'][0]] + [prose] * 60
    elif kind == 'heading-runs':
        value['blocks'][0]['content'] *= 25
    elif kind == 'prose-runs':
        prose['content'] *= 25
    elif kind == 'prose-refs':
        prose['references'] *= 9
    elif kind.startswith('list-'):
        value['blocks'][1] = {'type': 'list', 'items': [item]}
        if kind == 'list-items':
            value['blocks'][1]['items'] *= 21
        elif kind == 'list-runs':
            item['content'] *= 25
        elif kind == 'list-refs':
            item['references'] *= 9
        else:
            item['references'].append({'physicalPage': 1, 'excerpt': 'Absent from the original source'})
    else:
        prose['references'][0]['excerpt'] = 'Absent from the original source'
    sent = []
    def handler(request):
        sent.append(request.content)
        assert request.url == p.Configuration().service
        assert request.method == 'POST' and 'authorization' not in request.headers
        body = json.loads(request.content)
        assert p.digest(p.canonical(body['response_format']['json_schema']['schema'])) == 'e58084b697a5ba296c53965aa533568789b4cc1b5207697e9b4d523fb83a2d15'
        return response(envelope(value))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            await run(store, reg, workspace)
            assert len(sent) == 1
            assert workspace.attempt.status == 'rejected'
            assert workspace.attempt.code == 'invalid-result'
            assert workspace.summary is None
            assert workspace.preparation.state == 'source-ready'
            assert store._heavy is None and workspace.study_plan is None
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert not caplog.records
    assert capsys.readouterr() == ('', '')


@pytest.mark.parametrize('kind', ['questions', 'options', 'three-options', 'references', 'zero-questions',
                                 'zero-options', 'zero-references', 'invalid-source'])
def test_quiz_relaxed_wire_retains_backend_limits_and_source_rejection(tmp_path, kind, caplog, capsys):
    value = candidate('quiz')
    question = value['questions'][0]
    if kind == 'questions':
        value['questions'] *= 11
    elif kind == 'options':
        question['options'].append('Fifth')
    elif kind == 'three-options':
        question['options'].pop()
    elif kind == 'references':
        question['references'] *= 9
    elif kind == 'zero-questions':
        value['questions'] = []
    elif kind == 'zero-options':
        question['options'] = []
    elif kind == 'zero-references':
        question['references'] = []
    else:
        question['references'][0]['excerpt'] = 'Absent from the original source'
    sent = []
    def handler(request):
        sent.append(request.content)
        assert request.url == p.Configuration().service
        assert request.method == 'POST' and 'authorization' not in request.headers
        wire = json.loads(request.content)['response_format']['json_schema']['schema']
        assert p.digest(p.canonical(wire)) == '9f487181b1c28a8dee9020e8642334b30f44734dc45a3c5624b9bda8e0314bf4'
        return response(envelope(value))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            await run(store, reg, workspace, 'quiz')
            assert len(sent) == 1
            assert workspace.quiz_attempt.status == 'rejected'
            assert workspace.quiz_attempt.code == 'invalid-result'
            assert workspace.quiz is None
            assert workspace.preparation.state == 'source-ready'
            assert store._heavy is None and workspace.study_plan is None
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert not caplog.records
    assert capsys.readouterr() == ('', '')


def test_quiz_relaxed_wire_accepts_inclusive_question_option_and_reference_limits(tmp_path):
    value = candidate('quiz')
    template = value['questions'][0]
    template['references'] *= 8
    value['questions'] = [dict(json.loads(json.dumps(template)), question=f'Question {i + 1}?')
                          for i in range(10)]
    sent = []
    def handler(request):
        sent.append(request.content)
        wire = json.loads(request.content)['response_format']['json_schema']['schema']
        assert p.digest(p.canonical(wire)) == '9f487181b1c28a8dee9020e8642334b30f44734dc45a3c5624b9bda8e0314bf4'
        return response(envelope(value))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            await run(store, reg, workspace, 'quiz')
            assert len(sent) == 1
            assert workspace.quiz_attempt.status == 'accepted'
            assert workspace.quiz.actual_count == 10
            assert len(workspace.quiz.questions) == 10
            assert all(len(q.options) == 4 and q.source_ids for q in workspace.quiz.questions)
            # Repeated references are valid locations, not evidence of factual quality.
            assert len(workspace.quiz.sources) == 1
            assert not any(n.code == 'reduced-set' for n in workspace.quiz.notices)
            assert store._heavy is None and workspace.study_plan is None
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('kind', ['cards', 'references', 'zero-cards', 'zero-references', 'invalid-source', 'inclusive-maxima'])
def test_flashcards_relaxed_wire_retains_bounds_sources_and_inclusive_limits(tmp_path, kind, caplog, capsys):
    value = candidate('flashcards')
    card = value['cards'][0]
    if kind == 'cards':
        value['cards'] *= 11
    elif kind == 'references':
        card['references'] *= 9
    elif kind == 'zero-cards':
        value['cards'] = []
    elif kind == 'zero-references':
        card['references'] = []
    elif kind == 'invalid-source':
        card['references'][0]['excerpt'] = 'Absent from the source'
    else:
        card['references'] *= 8
        value['cards'] = [dict(json.loads(json.dumps(card)), front=f'Question {i + 1}?') for i in range(10)]
    sent = []
    def handler(request):
        sent.append(request.content)
        wire = json.loads(request.content)['response_format']['json_schema']['schema']
        assert p.digest(p.canonical(wire)) == 'cbc4c0785ff4fefce29182f7fcd301fb4ebe696c6f420bbfdf0a58858f7f3ed3'
        return response(envelope(value))
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            await run(store, reg, workspace, 'flashcards')
            assert len(sent) == 1
            if kind == 'inclusive-maxima':
                assert workspace.flashcard_attempt.status == 'accepted'
                assert workspace.flashcards.actual_count == 10
                assert all(c.answer.source_ids for c in workspace.flashcards.cards)
                assert len(workspace.flashcards.sources) == 1
            else:
                assert workspace.flashcard_attempt.status == 'rejected'
                assert workspace.flashcard_attempt.code == 'invalid-result'
                assert workspace.flashcards is None
            assert workspace.preparation.state == 'source-ready'
            assert store._heavy is None and workspace.study_plan is None
            assert budget.snapshot == {'version': 1, 'known': 1_000_000, 'held': []}
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
    assert not caplog.records and capsys.readouterr() == ('', '')


@pytest.mark.parametrize('function', ['summary', 'quiz', 'flashcards'])
@pytest.mark.parametrize('kind', ['shape', 'bad-beside-good', 'zero', 'hostile-field'])
def test_shape_first_and_whole_item_source_rules(tmp_path, function, kind):
    good = candidate(function)
    value = candidate(function)
    if function == 'summary':
        item = value['blocks'][1]
    else:
        items = value['questions' if function == 'quiz' else 'cards']
        items.append(json.loads(json.dumps(items[0])))
        item = items[1]
    if kind == 'shape':
        item['references'] = 'malformed'
    elif kind == 'hostile-field':
        value['documentId'] = 'model-chosen'
    else:
        item['references'].append({'physicalPage': 1, 'excerpt': 'Not original'})
        if kind == 'zero' and function != 'summary':
            value['questions' if function == 'quiz' else 'cards'] = [item]
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope(value)))
        try:
            await run(store, reg, workspace, function)
            attribute = {'summary': 'attempt', 'quiz': 'quiz_attempt', 'flashcards': 'flashcard_attempt'}[function]
            state = getattr(workspace, attribute)
            if kind == 'bad-beside-good' and function != 'summary':
                assert state.status == 'accepted'
                result = getattr(workspace, function)
                assert result.actual_count == 1 and len(result.sources) == 1
                assert 'reduced-set' in {n.code for n in result.notices}
            else:
                assert state.status == 'rejected' and state.code == 'invalid-result'
            assert budget.snapshot['known'] == 1_000_000
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('gate', ['missing-evidence', 'context', 'cost', 'disabled', 'synthetic-real', 'missing-ledger', 'write-fault'])
def test_failed_gates_never_transfer(tmp_path, gate, monkeypatch):
    sent = []
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda r: sent.append(r) or response(envelope(candidate())))
        try:
            service = store._generation_service
            original = service.evidence
            if gate == 'missing-evidence': service.evidence = None
            elif gate == 'context': service.evidence = lambda plan: replace(original(plan), count=replace(original(plan).count, body_sha256='wrong'))
            elif gate == 'cost': service.evidence = lambda plan: replace(original(plan), output_rate=2_500_000_001)
            elif gate == 'disabled': service.configuration = p.Configuration()
            elif gate == 'synthetic-real': service.adapter = HTTPXAdapter(credential='dummy', live_authorized=True)
            elif gate == 'missing-ledger': service.budget = None
            elif gate == 'write-fault':
                def fail(*_): raise BudgetError('Owned injected failure')
                monkeypatch.setattr(budget, '_write', fail)
            await run(store, reg, workspace)
            assert workspace.attempt.status == 'rejected'
            assert workspace.preparation.state == 'source-ready'
            assert not sent and not budget.snapshot['held']
            if gate == 'write-fault':
                assert service.accounting_blocked and not budget._poisoned
                again = await store.start_generation(reg.session_handle, 'summary', intent(reg, workspace))
                assert again.code == 'setup-required' and not sent
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_distinct_manual_retry_busy_controls_and_preserved_results(tmp_path):
    entered, release = None, None
    sent = []
    async def handler(request):
        sent.append(request.content)
        entered.set()
        await release.wait()
        return response(envelope(candidate()))
    async def scenario():
        nonlocal entered, release
        entered, release = asyncio.Event(), asyncio.Event()
        store, reg, workspace, budget = await setup(tmp_path, handler)
        try:
            first_intent = intent(reg, workspace)
            first = await store.start_generation(reg.session_handle, 'summary', first_intent)
            await entered.wait()
            assert budget.snapshot['held'] == [CONDITIONAL_SEED]
            assert (await store.start_generation(reg.session_handle, 'summary', first_intent)).attempt_id == first.attempt_id
            next_intent = intent(reg, workspace)
            assert (await store.start_generation(reg.session_handle, 'summary', next_intent)).code == 'busy'
            assert (await store.heartbeat(reg.session_handle)).status == 'renewed'
            assert (await store.read(reg.session_handle)).session.attempt.status == 'loading'
            assert len(sent) == 1
            release.set()
            await workspace.tasks[first.attempt_id]
            previous = workspace.summary
            # Distinct manual intent after a terminal attempt owns new allowance.
            store._generation_service.adapter = HTTPXAdapter(httpx.MockTransport(lambda _: response(envelope(candidate(), finish='length'))))
            second = await store.start_generation(reg.session_handle, 'summary', next_intent)
            assert second.attempt_id != first.attempt_id
            await workspace.tasks[second.attempt_id]
            assert workspace.attempt.status == 'rejected' and workspace.summary is previous
            assert budget.snapshot['known'] == 2_000_000
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('cost,known,held', [(None, 0, [CONDITIONAL_SEED]), ('0.001', 1_000_000, []), ('0.36', 360_000_000, [CONDITIONAL_SEED])])
def test_invalid_result_unknown_and_excess_charges_are_truthful(tmp_path, cost, known, held):
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope({'bad': 'shape'}, cost)))
        try:
            await run(store, reg, workspace)
            assert workspace.attempt.status == 'rejected'
            assert budget.snapshot == {'version': 1, 'known': known, 'held': held}
            if known > CONDITIONAL_SEED:
                with pytest.raises(BudgetError): budget.reserve(1)
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


def test_observed_omission_notices_attached_and_excluded_gap_rejected(tmp_path):
    async def scenario():
        value = candidate()
        start = TEXT.index('More')
        store, reg, workspace, budget = await setup(tmp_path, lambda _: response(envelope(value)),
            diagnostics=(PageDiagnostic('unsafe-span', start, len(TEXT)), PageDiagnostic('image')))
        try:
            await run(store, reg, workspace)
            previous = workspace.summary
            assert {'excluded-text', 'graphical-material'} <= {n.code for n in previous.notices}
            value['blocks'][1]['references'] = [{'physicalPage': 1, 'excerpt': TEXT}]
            await run(store, reg, workspace)
            assert workspace.attempt.code == 'invalid-result' and workspace.summary is previous
            assert budget.snapshot['known'] == 2_000_000
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('function', ['summary', 'quiz', 'flashcards'])
@pytest.mark.parametrize('token', ['arbitrary', 'other-function'])
def test_owner_rejects_unbound_intent_without_state_or_funds_mutation(tmp_path, function, token):
    sent = []
    async def scenario():
        store, reg, workspace, budget = await setup(tmp_path, lambda request: sent.append(request))
        try:
            before_tokens = workspace.generation_intents.copy()
            before_funds = budget.snapshot
            other = next(name for name in before_tokens if name != function)
            supplied = 'x' * 43 if token == 'arbitrary' else before_tokens[other]
            result = await store.start_generation(reg.session_handle, function,
                GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=supplied))
            assert result.code == 'invalid-request' and not sent
            assert workspace.generation_intents == before_tokens and not workspace.generation_runs
            assert workspace.attempt is workspace.quiz_attempt is workspace.flashcard_attempt is None
            assert store._heavy is None and not workspace.tasks and budget.snapshot == before_funds
            assert workspace.preparation.state == 'source-ready'
        finally:
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())


@pytest.mark.parametrize('same_intent', [True, False])
def test_simultaneous_admissions_have_one_owner_reservation_and_dispatch(tmp_path, same_intent, monkeypatch):
    async def scenario():
        entered, release, admit = asyncio.Event(), asyncio.Event(), asyncio.Event()
        sent, reservations = [], []
        async def handler(request):
            sent.append(request)
            entered.set()
            await release.wait()
            function = json.loads(request.content)['response_format']['json_schema']['name']
            return response(envelope(candidate(function)))
        store, reg, workspace, budget = await setup(tmp_path, handler)
        reserve = budget.reserve
        def observed(bound):
            reservations.append(bound)
            return reserve(bound)
        monkeypatch.setattr(budget, 'reserve', observed)
        try:
            scope = workspace.preparation.scope
            preserved = object()
            workspace.flashcards = preserved
            functions = ['summary', 'summary' if same_intent else 'quiz']
            tokens = workspace.generation_intents.copy()
            async def contender(function):
                await admit.wait()
                return await store.start_generation(reg.session_handle, function,
                    GenerationIntent(sourceAttemptId=reg.attempt_id, intentId=tokens[function]))
            arrivals = [asyncio.create_task(contender(function)) for function in functions]
            admit.set()
            outcomes = await asyncio.gather(*arrivals)
            if same_intent:
                assert all(result.status == 'loading' for result in outcomes)
                assert outcomes[0].attempt_id == outcomes[1].attempt_id
            else:
                assert sorted(result.status for result in outcomes) == ['loading', 'rejected']
                assert next(result for result in outcomes if result.status == 'rejected').code == 'busy'
                loser = functions[next(index for index, result in enumerate(outcomes) if result.status == 'rejected')]
                assert workspace.generation_intents[loser] == tokens[loser]
                assert getattr(workspace, 'attempt' if loser == 'summary' else 'quiz_attempt') is None
            await entered.wait()
            assert len(sent) == len(reservations) == len(workspace.generation_runs) == 1
            assert budget.snapshot['held'] == [CONDITIONAL_SEED]
            assert workspace.preparation.scope is scope and workspace.flashcards is preserved
            winner = next(result for result in outcomes if result.status == 'loading')
            release.set()
            await workspace.tasks[winner.attempt_id]
            assert len(sent) == len(reservations) == 1 and store._heavy is None
            assert workspace.flashcards is preserved and budget.snapshot['known'] == 1_000_000
        finally:
            release.set()
            await store.shutdown()
            budget.close()
    asyncio.run(scenario())
