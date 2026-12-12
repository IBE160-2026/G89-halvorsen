"""One bounded, offline-testable transport. Real defaults remain blocked.

No environment credentials, account lookup, retries, fallback, logging or state
publication. A fixture transport can never enable a real network connection.
"""
import asyncio
from dataclasses import dataclass, field
from decimal import Decimal
import json
from array import array
import time

import httpx2 as httpx

from backend.app import preflight
from backend.app.budget import BudgetError, usd
from backend.app.pdf_jobs import finish_cleanup

RESPONSE_BYTES = 1024 * 1024
GENERATION_SECONDS = 120


class GenerationFailure(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


@dataclass
class Receipt:
    sent: bool = False
    actual: int | None = None


def strict_json(raw):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError('Duplicate field')
            value[key] = item
        return value
    return json.loads(raw, object_pairs_hook=unique, parse_float=Decimal,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError('Invalid number')))


async def owned_thread(function, *args, **kwargs):
    """Cancellation must join numeric/validation work before releasing ownership."""
    task = asyncio.create_task(asyncio.to_thread(function, *args, **kwargs))
    try:
        return await asyncio.shield(task)
    except asyncio.CancelledError:
        await finish_cleanup(asyncio.gather(task, return_exceptions=True))
        raise


class HTTPXAdapter:
    """Live requires separately injected authority and credential; never reads keys.

    Synthetic configuration is constrained to exact MockTransport. A real transport
    is constructed only for explicit non-synthetic live authority supplied by the
    server owner, after service preflight and durable accounting have passed.
    """
    def __init__(self, transport=None, *, credential=None, live_authorized=False, response_evidence_sink=None):
        self._transport = transport
        self._credential = credential
        self._live_authorized = live_authorized
        self._response_evidence_sink = response_evidence_sink

    def redact(self, raw):
        """Redact literal and JSON-escaped credential bytes before private evidence."""
        if not self._credential:
            return bytes(raw)
        original = bytes(raw)
        current = original
        starts = array('I', range(len(original)))
        ends = array('I', range(1, len(original) + 1))
        credential = self._credential.encode('utf-8')
        matches = []
        escapes = {ord('"'): b'"', ord('\\'): b'\\', ord('/'): b'/',
                   ord('b'): b'\b', ord('f'): b'\f', ord('n'): b'\n', ord('r'): b'\r', ord('t'): b'\t'}
        # Deterministic escape decoding plus byte substring search avoids regex
        # backtracking. At most 32 bounded passes; excessive nesting is withheld.
        for _ in range(32):
            offset = 0
            while (found := current.find(credential, offset)) >= 0:
                matches.append((starts[found], ends[found + len(credential) - 1]))
                offset = found + len(credential)
            if b'\\' not in current:
                break
            decoded, next_starts, next_ends = bytearray(), array('I'), array('I')
            index, changed = 0, False
            while index < len(current):
                width, replacement = 1, current[index:index + 1]
                if current[index] == 92 and index + 1 < len(current):
                    following = current[index + 1]
                    if following in escapes:
                        width, replacement = 2, escapes[following]
                    elif following == ord('u') and index + 6 <= len(current):
                        try:
                            code = int(current[index + 2:index + 6], 16)
                            if code <= 127:
                                width, replacement = 6, bytes([code])
                        except ValueError:
                            pass
                changed |= width != 1
                decoded.extend(replacement)
                next_starts.append(starts[index])
                next_ends.append(ends[index + width - 1])
                index += width
            if not changed:
                break
            current, starts, ends = bytes(decoded), next_starts, next_ends
        else:
            return b'[REDACTED: excessive JSON escaping]'
        if not matches:
            return original
        merged = []
        for start, end in sorted(matches):
            if merged and start <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
            else:
                merged.append((start, end))
        output, cursor = bytearray(), 0
        for start, end in merged:
            output.extend(original[cursor:start])
            output.extend(b'[REDACTED]')
            cursor = end
        output.extend(original[cursor:])
        return bytes(output)

    def available(self, configuration):
        if (not preflight.valid_configuration(configuration) or not configuration.enabled
                or configuration.service != preflight.Configuration().service
                or configuration.model != preflight.Configuration().model
                or configuration.upstream != preflight.Configuration().upstream):
            return False
        if configuration.synthetic is True:
            return type(self._transport) is httpx.MockTransport and self._credential is None
        return (configuration.synthetic is False and self._transport is None
                and self._live_authorized is True and type(self._credential) is str
                and bool(self._credential) and not any(c in self._credential for c in "\r\n"))

    async def dispatch(self, plan, configuration, receipt, *, clock=time.monotonic):
        if (not self.available(configuration) or not preflight.valid_plan(plan)
                or plan.configuration_sha256 != configuration.fingerprint or clock() >= plan.deadline):
            raise GenerationFailure('setup-required')
        raw = bytearray()
        response = None
        try:
            transport = self._transport if configuration.synthetic else httpx.AsyncHTTPTransport(retries=0, trust_env=False, verify=True)
            headers = {'Content-Type': 'application/json', 'Accept-Encoding': 'identity'}
            if not configuration.synthetic:
                headers['Authorization'] = 'Bearer ' + self._credential
            async with httpx.AsyncClient(transport=transport, trust_env=False,
                    follow_redirects=False, timeout=None) as client:
                request = client.build_request('POST', configuration.service,
                    content=plan.body, headers=headers)
                if clock() >= plan.deadline:
                    raise GenerationFailure('timeout')
                # No suspension between this marker and the single send invocation.
                receipt.sent = True
                response = await client.send(request, stream=True, follow_redirects=False)
                if response.headers.get('content-encoding', 'identity').lower() != 'identity':
                    raise GenerationFailure('service-failed')
                length = response.headers.get('content-length')
                if length is not None and (not length.isascii() or not length.isdecimal() or int(length) > RESPONSE_BYTES):
                    raise GenerationFailure('service-failed')
                async for chunk in response.aiter_raw():
                    if clock() >= plan.deadline:
                        raise GenerationFailure('timeout')
                    if len(raw) + len(chunk) > RESPONSE_BYTES:
                        raise GenerationFailure('service-failed')
                    raw.extend(chunk)
                if length is not None and len(raw) != int(length):
                    raise GenerationFailure('service-failed')
                envelope = strict_json(raw.decode('utf-8', errors='strict'))
                if type(envelope) is not dict:
                    raise GenerationFailure('service-failed')
                usage = envelope.get('usage')
                if type(usage) is dict and 'cost' in usage:
                    try:
                        # Only documented account cost, never token estimates/model text.
                        receipt.actual = usd(usage['cost'])
                    except BudgetError:
                        pass
                if response.status_code != 200:
                    raise GenerationFailure('service-failed')
                choices = envelope.get('choices')
                if type(choices) is not list or len(choices) != 1 or type(choices[0]) is not dict:
                    raise GenerationFailure('service-failed')
                choice = choices[0]
                message = choice.get('message')
                if (choice.get('finish_reason') != 'stop' or type(message) is not dict
                        or message.get('refusal') is not None or message.get('function_call') is not None
                        or not (message.get('tool_calls') is None
                                or type(message.get('tool_calls')) is list and not message['tool_calls'])
                        or type(message.get('content')) is not str):
                    raise GenerationFailure('service-failed')
                content_bytes = message['content'].encode('utf-8')
                if self._credential and self.redact(content_bytes) != content_bytes:
                    raise GenerationFailure('service-failed')
                return strict_json(message['content'])
        except (ValueError, UnicodeError, RecursionError, httpx.HTTPError):
            raise GenerationFailure('service-failed') from None
        finally:
            if response is not None:
                await finish_cleanup(response.aclose())
            try:
                if self._response_evidence_sink is not None:
                    self._response_evidence_sink(response.status_code if response is not None else None,
                                                 self.redact(raw))
            finally:
                raw.clear()
            response = request = envelope = choices = message = headers = transport = None


@dataclass
class Service:
    """Explicit dependency injection only. Defaults perform no ledger/key access."""
    configuration: preflight.Configuration = field(default_factory=preflight.Configuration)
    evidence: object = None  # trusted owner callable(plan) -> immutable Evidence
    budget: object = None
    adapter: HTTPXAdapter = field(default_factory=HTTPXAdapter)
    accounting_blocked: bool = field(default=False, repr=False)
