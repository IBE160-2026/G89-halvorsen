"""TEST ONLY: real bounded preparation, synthetic records and in-process transport.

Never import from production composition or ship in a delivery layer. All numeric
state lives below an explicitly selected temporary root. No real evidence/key or
account is read. The CLI denies outbound sockets before importing the app.
"""
import argparse
import asyncio
import io
import json
from pathlib import Path


def owned_pdf(password=None):
    from pypdf import PdfWriter
    from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject
    writer, output = PdfWriter(), io.BytesIO()
    page = writer.add_blank_page(width=200, height=100)
    font = DictionaryObject({NameObject('/Type'): NameObject('/Font'), NameObject('/Subtype'): NameObject('/Type1'), NameObject('/BaseFont'): NameObject('/Helvetica')})
    page[NameObject('/Resources')] = DictionaryObject({NameObject('/Font'): DictionaryObject({NameObject('/F1'): writer._add_object(font)})})
    content = DecodedStreamObject()
    content.set_data(b'BT /F1 12 Tf 10 60 Td (Owned useful text.) Tj ET')
    page[NameObject('/Contents')] = writer._add_object(content)
    if password is not None:
        writer.encrypt(password)
    writer.write(output)
    return output.getvalue()


def create_fixture_app(root: Path, port=8017):
    from dataclasses import replace
    import httpx2 as httpx
    from fastapi import Request
    from fastapi.responses import Response
    from backend.app import preflight as p
    from backend.app.budget import Budget, BudgetError
    from backend.app.contracts import SessionFailure
    from backend.app.generation import HTTPXAdapter, Service
    from backend.app.main import create_app
    from backend.app.sessions import SessionStore

    root.mkdir(parents=True, exist_ok=True)
    numeric = root / 'numeric'
    numeric.mkdir(exist_ok=True)
    budget = Budget(numeric, initial_known=0, initial_held=[], verified=True)
    config = p.Configuration(revision='owned-journey-fixture-v1', account_revision='owned-account-v1',
        policy_revision='owned-policy-v1', parameter_revision='owned-params-v1', enabled=True, synthetic=True)
    counts = {name: 0 for name in ('registrations', 'uploads', 'preparations', 'summary', 'quiz', 'flashcards', 'dispatches', 'ends', 'heartbeats')}
    settings = {'scenario': 'normal', 'delay': 0, 'target': None}

    def evidence(plan):
        count = p.CountProof(p.digest(plan.body), config.fingerprint, plan.schema_sha256,
            'owned-synthetic-protocol-v1', 1000, 0, 'included', 2000, 8192, 10192)
        facts = tuple((name, 'confirmed', count.method_revision if name == 'count-method' else 'owned-fixture-v1') for name in sorted(p.FACTS))
        evidence = p.Evidence(config.fingerprint, 'owned-evidence-v1', True, facts, count, plan.deadline,
            input_rate=300_000_000, output_rate=2_500_000_000, reasoning_rate=2_500_000_000,
            other_charge_bound=0, provider_lifetime_limit=p.PROJECT_ALLOWANCE, provider_known_and_held=0, local_known_and_held=0)
        scenario = settings['scenario'] if settings['target'] in (None, plan.function) else 'normal'
        if scenario == 'context-limit':
            return replace(evidence, count=replace(count, input_tokens=count.input_limit + 1))
        if scenario == 'cost-limit':
            return replace(evidence, output_rate=2_500_000_001)
        if scenario == 'accounting':
            raise BudgetError('Owned fixture cost tracking failure')
        if scenario == 'setup-admitted':
            return replace(evidence, facts=())
        return evidence

    async def transport(request):
        counts['dispatches'] += 1
        if settings['delay']:
            await asyncio.sleep(settings['delay'])
        body = json.loads(request.content)
        kind = body['response_format']['json_schema']['name']
        instruction = body['messages'][0]['content']
        language = 'en' if 'study language en.' in instruction else 'nb'
        refs = [{'physicalPage': 1, 'excerpt': 'Owned useful text.'}]
        if kind == 'summary':
            candidate = {'language': language, 'detail': 'detailed' if 'a detailed Summary' in instruction else 'brief', 'blocks': [
                {'type': 'heading', 'level': 2, 'content': [{'text': 'Owned fixture Summary', 'emphasis': 'plain'}]},
                {'type': 'prose', 'content': [{'text': '<script>inert</script> A learning explanation.', 'emphasis': 'plain'}], 'references': refs}]}
        elif kind == 'quiz':
            candidate = {'version': 1, 'language': language, 'questions': [{'question': 'Owned question?', 'options': ['One', 'Two', 'Three', 'Four'], 'correctOptionIndex': 0, 'explanation': 'Owned explanation.', 'references': refs}]}
        else:
            candidate = {'version': 1, 'language': language, 'cards': [{'front': 'Owned card?', 'answer': 'Owned answer.', 'references': refs}]}
        scenario = settings['scenario'] if settings['target'] in (None, kind) else 'normal'
        if scenario == 'two-cards' and kind == 'flashcards':
            candidate['cards'].append({'front': 'Owned second card?', 'answer': 'Owned second answer.', 'references': refs})
        elif scenario == 'invalid-once':
            settings['scenario'] = 'normal'
            candidate = {'invalid': True}
        elif scenario in ('zero', 'malformed-sources'):
            if kind in ('quiz', 'flashcards') and scenario == 'zero': candidate['questions' if kind == 'quiz' else 'cards'] = []
            elif scenario == 'malformed-sources': refs[0]['excerpt'] = 'Not in the PDF'
        elif scenario == 'reduced' and kind != 'summary':
            items = candidate['questions' if kind == 'quiz' else 'cards']
            invalid = json.loads(json.dumps(items[0])); invalid['references'] = [{'physicalPage': 1, 'excerpt': 'Not present'}]
            items.append(invalid)
        envelope = {'choices': [{'finish_reason': 'stop', 'message': {'content': json.dumps(candidate)}}], 'usage': {'cost': '0.000001'}}
        return httpx.Response(200, stream=httpx.ByteStream(json.dumps(envelope).encode()))

    service = Service(config, evidence, budget, HTTPXAdapter(httpx.MockTransport(transport)))

    class FixtureStore(SessionStore):
        async def register_preparation(self, *args, **kwargs):
            counts['registrations'] += 1
            return await super().register_preparation(*args, **kwargs)
        async def upload_preparation(self, *args, **kwargs):
            counts['uploads'] += 1
            return await super().upload_preparation(*args, **kwargs)
        async def _run_pdf_owned_inner(self, *args, **kwargs):
            counts['preparations'] += 1
            return await super()._run_pdf_owned_inner(*args, **kwargs)
        async def start_generation(self, handle, function, intent):
            counts[function] += 1
            if settings['scenario'] == 'busy-once':
                settings['scenario'] = 'normal'
                return SessionFailure(code='busy')
            if settings['scenario'] == 'setup' and settings['target'] in (None, function):
                return SessionFailure(code='setup-required')
            return await super().start_generation(handle, function, intent)
        async def heartbeat(self, *args, **kwargs):
            counts['heartbeats'] += 1
            return await super().heartbeat(*args, **kwargs)
        async def end(self, *args, **kwargs):
            counts['ends'] += 1
            return await super().end(*args, **kwargs)

    store = FixtureStore(pdf_scratch=root / 'scratch', generation_service=service)
    app = create_app(port=port, session_factory=lambda: store)
    app.state.fixture_budget = budget
    app.state.fixture_counts = counts

    @app.get('/__fixture/pdf')
    def pdf(kind: str = 'normal'): return Response(owned_pdf('owned-fixture-only' if kind == 'protected' else None), media_type='application/pdf')

    @app.get('/__fixture/state')
    def state():
        return {**counts, 'workspaces': len(store._workspaces), 'rawCopies': len(list((root / 'scratch').glob('*'))) if (root / 'scratch').exists() else 0, 'numeric': budget.snapshot}

    @app.post('/__fixture/config')
    async def configure(request: Request):
        body = await request.json()
        for handle in list(store._workspaces): await store.end(handle)
        await asyncio.gather(*(task for w in store._workspaces.values() for task in w.tasks.values()), return_exceptions=True)
        # Reset only this synthetic fixture's injected, pre-reservation failure
        # between tests. Production accounting recovery is never involved.
        if not budget.snapshot['held']:
            service.accounting_blocked = False
        for name in counts: counts[name] = 0
        settings.update(scenario=body.get('scenario', 'normal'), delay=body.get('delay', 0), target=None)
        return {'status': 'configured'}
    @app.post('/__fixture/outcome')
    async def outcome(request: Request):
        body = await request.json()
        settings.update(scenario=body['scenario'], target=body['target'])
        return {'status': 'configured'}
    return app


def main():
    from backend.app.container_entry import install_network_boundary
    install_network_boundary()
    import uvicorn
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--container-bind', action='store_true')
    parser.add_argument('--port', type=int, default=8017)
    args = parser.parse_args()
    app = create_fixture_app(args.root, args.port)
    try:
        uvicorn.run(app, host='0.0.0.0' if args.container_bind else '127.0.0.1', port=args.port, access_log=False, log_level='warning')
    finally:
        app.state.fixture_budget.close()


if __name__ == '__main__': main()
