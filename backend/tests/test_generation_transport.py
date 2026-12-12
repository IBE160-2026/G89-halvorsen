"""Network-denied response resource and independent envelope limits."""
import asyncio
import json

import httpx2 as httpx
import pytest

from backend.app.generation import HTTPXAdapter, Receipt, GenerationFailure, RESPONSE_BYTES
from backend.tests.test_generation import candidate, envelope, no_network
from backend.tests.test_preflight import configuration, plan


class Stream(httpx.AsyncByteStream):
    def __init__(self, chunks, *, before=None):
        self.chunks, self.before = chunks, before
        self.closed = False
        self.read = 0

    async def __aiter__(self):
        for chunk in self.chunks:
            if self.before:
                await self.before()
            self.read += len(chunk)
            yield chunk

    async def aclose(self):
        self.closed = True


@pytest.mark.parametrize('case', ['oversized', 'declared-oversized', 'compressed', 'redirect', 'truncated',
    'bad-json', 'duplicate-json', 'refusal', 'length', 'tools', 'multiple', 'auth', 'rate', 'null-content'])
def test_rejects_without_retry_and_closes(case):
    value = envelope(candidate())
    headers, status = {}, 200
    if case == 'refusal': value['choices'][0]['message']['refusal'] = 'Refused'
    elif case == 'length': value['choices'][0]['finish_reason'] = 'length'
    elif case == 'tools': value['choices'][0]['message']['tool_calls'] = [{'name': 'hostile'}]
    elif case == 'multiple': value['choices'].append(value['choices'][0])
    elif case == 'null-content': value['choices'][0]['message']['content'] = None
    raw = json.dumps(value).encode()
    if case == 'oversized': raw = b' ' * (RESPONSE_BYTES + 1)
    elif case == 'declared-oversized': headers['content-length'] = str(RESPONSE_BYTES + 1)
    elif case == 'compressed': headers['content-encoding'] = 'gzip'
    elif case == 'redirect': status, headers['location'] = 307, 'https://unverified.invalid/'
    elif case == 'truncated': headers['content-length'] = str(len(raw) + 1)
    elif case == 'bad-json': raw = b'{'
    elif case == 'duplicate-json': raw = b'{"usage":{},"usage":{"cost":0}}'
    elif case == 'auth': status = 401
    elif case == 'rate': status = 429
    stream, calls = Stream([raw]), []
    def handler(request):
        calls.append(request)
        return httpx.Response(status, headers=headers, stream=stream)
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure):
            await HTTPXAdapter(httpx.MockTransport(handler)).dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
        assert receipt.sent and len(calls) == 1 and stream.closed
        if case in ('refusal', 'length', 'tools', 'multiple', 'auth', 'rate', 'null-content', 'redirect'):
            assert receipt.actual == 1_000_000
        else:
            assert receipt.actual is None
    asyncio.run(scenario())


def test_deadline_during_receipt_closes_before_return_and_keeps_unknown_usage():
    clock = [1]
    async def advance(): clock[0] = 120
    stream = Stream([json.dumps(envelope(candidate())).encode()], before=advance)
    adapter = HTTPXAdapter(httpx.MockTransport(lambda _: httpx.Response(200, stream=stream)))
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure, match='timeout'):
            await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: clock[0])
        assert stream.closed and receipt.sent and receipt.actual is None
    asyncio.run(scenario())


@pytest.mark.parametrize('cost', [True, -1, 'NaN', 'Infinity', {}, [], None])
def test_ambiguous_usage_never_declared_free(cost):
    raw = json.dumps(envelope(candidate(), cost)).encode()
    adapter = HTTPXAdapter(httpx.MockTransport(lambda _: httpx.Response(200, stream=Stream([raw]))))
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        assert await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
        assert receipt.actual is None
    asyncio.run(scenario())


def test_deadline_expiring_during_request_build_is_provably_unsent(monkeypatch):
    clock, calls = [1], []
    original = httpx.AsyncClient.build_request
    def delayed(self, *args, **kwargs):
        request = original(self, *args, **kwargs)
        clock[0] = 120
        return request
    monkeypatch.setattr(httpx.AsyncClient, 'build_request', delayed)
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure, match='timeout'):
            await HTTPXAdapter(httpx.MockTransport(lambda request: calls.append(request))).dispatch(
                request_plan, configuration(), receipt, clock=lambda: clock[0])
        assert not receipt.sent and receipt.actual is None and not calls
    asyncio.run(scenario())


@pytest.mark.parametrize('field,value', [
    ('refusal', False), ('refusal', {}), ('refusal', ''),
    ('tool_calls', False), ('tool_calls', {}),
    ('function_call', False), ('function_call', {}), ('function_call', [])])
def test_falsey_malformed_message_controls_fail_closed(field, value):
    payload = envelope(candidate())
    payload['choices'][0]['message'][field] = value
    stream, calls = Stream([json.dumps(payload).encode()]), []
    def handler(request):
        calls.append(request)
        return httpx.Response(200, stream=stream)
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure):
            await HTTPXAdapter(httpx.MockTransport(handler)).dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
        assert len(calls) == 1 and stream.closed and receipt.actual == 1_000_000
    asyncio.run(scenario())


@pytest.mark.parametrize('overflow', [False, True])
def test_inclusive_raw_cap_and_split_chunk_accumulation(overflow):
    payload = envelope(candidate())
    payload['choices'][0]['message'].update(refusal=None, tool_calls=[], function_call=None)
    encoded = json.dumps(payload).encode()
    raw = encoded + b' ' * (RESPONSE_BYTES + int(overflow) - len(encoded))
    stream, calls = Stream([raw[:RESPONSE_BYTES // 2], raw[RESPONSE_BYTES // 2:]]), []
    def handler(request):
        calls.append(request)
        return httpx.Response(200, stream=stream)
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        adapter = HTTPXAdapter(httpx.MockTransport(handler))
        if overflow:
            with pytest.raises(GenerationFailure):
                await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
            assert receipt.actual is None
        else:
            assert await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: 1) == candidate()
            assert receipt.actual == 1_000_000
        assert len(calls) == 1 and stream.closed and stream.read == len(raw)
    asyncio.run(scenario())


def test_non_synthetic_transport_construction_is_verified_and_offline(monkeypatch):
    from dataclasses import replace
    observed, sent = {}, []
    raw = json.dumps(envelope(candidate())).encode()
    stream = Stream([raw])
    def handler(request):
        sent.append(request)
        return httpx.Response(200, stream=stream)
    fake_transport = httpx.MockTransport(handler)
    def transport_factory(**kwargs):
        observed['transport'] = kwargs
        return fake_transport
    original_client = httpx.AsyncClient
    class ObservedClient(original_client):
        async def send(self, request, **kwargs):
            observed['send'] = kwargs
            return await super().send(request, **kwargs)
    def client_factory(**kwargs):
        observed['client'] = kwargs
        return ObservedClient(**kwargs)
    monkeypatch.setattr(httpx, 'AsyncHTTPTransport', transport_factory)
    monkeypatch.setattr(httpx, 'AsyncClient', client_factory)
    config = replace(configuration(), synthetic=False)
    request_plan = plan(config=config)
    async def scenario():
        receipt = Receipt()
        result = await HTTPXAdapter(credential='owned-dummy-no-real-key', live_authorized=True).dispatch(
            request_plan, config, receipt, clock=lambda: 1)
        assert result == candidate() and stream.closed and len(sent) == 1
        assert str(sent[0].url) == config.service == 'https://openrouter.ai/api/v1/chat/completions'
        assert sent[0].content == request_plan.body
        assert sent[0].headers['authorization'] == 'Bearer owned-dummy-no-real-key'
        assert sent[0].headers['accept-encoding'] == 'identity'
        assert observed['transport'] == {'retries': 0, 'trust_env': False, 'verify': True}
        assert observed['client']['transport'] is fake_transport
        assert observed['client']['trust_env'] is False and observed['client']['follow_redirects'] is False
        assert observed['send'] == {'stream': True, 'follow_redirects': False}
    asyncio.run(scenario())


@pytest.mark.parametrize('malformed', [False, True, 'nested'])
def test_explicit_private_response_sink_redacts_literal_and_json_escaped_credentials(malformed):
    credential = 'synthetic/key"only'
    escaped = ''.join('\\u%04x' % ord(char) for char in credential)
    raw = (b'{broken ' + credential.encode()) if malformed is True else json.dumps({'error': credential}).encode() + escaped.encode()
    if malformed == 'nested': raw = json.dumps({'error': json.dumps({'echo': credential})}).encode()
    captured = []
    stream = Stream([raw])
    adapter = HTTPXAdapter(httpx.MockTransport(lambda _: httpx.Response(401, stream=stream)),
                           credential=credential, response_evidence_sink=lambda status, body: captured.append((status, body)))
    # Synthetic credential is for redaction coverage only; no live transport.
    adapter.available = lambda _: True
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure):
            await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
        assert receipt.sent and receipt.actual is None and stream.closed
    asyncio.run(scenario())
    assert captured[0][0] == 401
    assert credential.encode() not in captured[0][1]
    assert escaped.encode() not in captured[0][1]
    assert b'[REDACTED]' in captured[0][1]
    assert b'Authorization' not in captured[0][1]


def test_default_adapter_has_no_response_sink():
    adapter = HTTPXAdapter()
    assert adapter._response_evidence_sink is None


def test_redactor_long_almost_matching_prefix_is_bounded():
    credential = 'a' * 96 + 'z'
    raw = (b'a' * 96 + b'x') * 3000
    adapter = HTTPXAdapter(credential=credential)
    assert adapter.redact(raw) == raw
    assert adapter.redact(raw + credential.encode()).endswith(b'[REDACTED]')


def test_credential_echo_never_reaches_candidate_or_publication():
    credential = 'synthetic-credential-never-live'
    value = candidate()
    value['blocks'][1]['content'][0]['text'] = credential
    raw = json.dumps(envelope(value)).encode()
    captured = []
    adapter = HTTPXAdapter(httpx.MockTransport(lambda _: httpx.Response(200, stream=Stream([raw]))),
        credential=credential, response_evidence_sink=lambda status, body: captured.append(body))
    adapter.available = lambda _: True
    request_plan = plan()
    async def scenario():
        receipt = Receipt()
        with pytest.raises(GenerationFailure, match='service-failed'):
            await adapter.dispatch(request_plan, configuration(), receipt, clock=lambda: 1)
        assert receipt.actual == 1_000_000
    asyncio.run(scenario())
    assert credential.encode() not in captured[0] and b'[REDACTED]' in captured[0]
