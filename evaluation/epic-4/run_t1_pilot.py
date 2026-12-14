#!/usr/bin/env python3
"""Narrow operator composition. Offline by default; never imported by app startup.

Private reviewed evidence is required before credential loading. No authentication,
count, polling, repair or retry API is used. Local rubric assessment waits retain
this process's session and exclusive durable owner. A crash leaves claims intact.
"""
import base64
from decimal import Decimal
import importlib.metadata
import platform
import tomllib

import argparse
import asyncio
from dataclasses import asdict, replace
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.app import preflight as p
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED, PROJECT_ALLOWANCE
from backend.app.contracts import GenerationIntent, PreparationRegistration
from backend.app.generation import GenerationFailure, HTTPXAdapter, Service, strict_json
from backend.app.provider_config import service_from_env_file
from backend.app.sessions import SessionStore

APPROVAL = ROOT / '_bmad-output/implementation-artifacts/spec-4-8-run-authorised-estimated-token-pilot.md'
APPROVAL_SHA256 = '0ec2d2574024390faed92a87d26b9550b5e587e2e9439b5f5adade3aae75f0c1'
MATERIAL_SHA256 = '60e8e03ef19f8f325c0c99aa268ed7de3666e22bf6ac08a2ad5d0ae59e2da363'
PRIVATE = ROOT / 'private/evaluation/t1-live-pilot-2026-12-11'
FUNCTIONS = ('summary', 'quiz', 'flashcards')
RUBRIC = ROOT / 'evaluation/epic-4/protocol.md'
REVIEW_SECONDS = 600


class PilotBlocked(ValueError):
    """Safe fixed reason codes only; never include paths or external exceptions."""


def private_path(path, *, directory=False):
    path = Path(path).absolute()
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise PilotBlocked('private-storage')
    info = path.stat()
    if (info.st_uid != os.getuid() or info.st_mode & 0o077
            or not (stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))):
        raise PilotBlocked('private-storage')
    return path


def read_private(path):
    path = private_path(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if info.st_size > 4_000_000 or not stat.S_ISREG(info.st_mode) or info.st_mode & 0o077:
            raise PilotBlocked('private-storage')
        with os.fdopen(fd, 'rb', closefd=False) as stream:
            return stream.read(4_000_001)
    finally:
        os.close(fd)


def evidence_value(value):
    """Tagged tree preserves strict_json types without ambiguous object sentinels."""
    if type(value) is Decimal:
        return ['decimal', str(value)]
    if type(value) is dict:
        return ['object', [[key, evidence_value(item)] for key, item in value.items()]]
    if type(value) is list:
        return ['array', [evidence_value(item) for item in value]]
    return [type(value).__name__, value]


def redact_value(value, adapter):
    if type(value) is str:
        return adapter.redact(value.encode()).decode('utf-8')
    if type(value) is dict:
        return {adapter.redact(k.encode()).decode('utf-8'): redact_value(v, adapter) for k, v in value.items()}
    if type(value) is list:
        return [redact_value(v, adapter) for v in value]
    return value


def record(directory, name, value):
    return record_raw(directory, name, p.canonical(value))


def record_raw(directory, name, raw):
    """Exclusive immutable file + directory fsync. A partial file blocks reuse."""
    directory = private_path(directory, directory=True)
    fd = os.open(directory / name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, 'wb', closefd=False) as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(fd)
        dirfd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(dirfd)
        finally:
            os.close(dirfd)
    finally:
        os.close(fd)
    return p.digest(raw)


def inventory(root):
    """Inspect all project numeric ledgers, excluding dependency/VCS trees."""
    found = {}
    for current, directories, files in os.walk(root, followlinks=False):
        directories[:] = [d for d in directories if d not in ('.git', '.venv', 'node_modules', '.next', '__pycache__')]
        if 'budget.json' in files:
            path = Path(current) / 'budget.json'
            found[str(path.relative_to(root))] = p.digest(read_private(path))
    return found


def generation_claims(private):
    return [path for path in private.glob('api-call-*.claim') if path.name != 'api-call-01.claim']


def reference(private, value):
    if type(value) is not dict or set(value) != {'path', 'sha256'}:
        raise PilotBlocked('evidence-reference')
    path = (private / value['path']).resolve()
    if not path.is_relative_to(private) or p.digest(read_private(path)) != value['sha256']:
        raise PilotBlocked('evidence-reference')
    return value['sha256']


def approval_digest(raw):
    """Mutable status/review notes carry no authority; frozen owner intent does."""
    start = raw.index(b'<frozen-after-approval')
    end = raw.index(b'</frozen-after-approval>', start) + len(b'</frozen-after-approval>')
    block = raw[start:end]
    if raw.count(b'<frozen-after-approval') != 1 or raw.count(b'</frozen-after-approval>') != 1:
        raise PilotBlocked('approval')
    return p.digest(block)


def load_authority(path, *, root=ROOT, private=PRIVATE, material=None):
    """All evidence checks are local and occur before the backend loader."""
    private = private_path(private, directory=True)
    raw = read_private(path)
    value = strict_json(raw)
    if (type(value) is not dict or value.get('approval_sha256') != APPROVAL_SHA256
            or approval_digest(APPROVAL.read_bytes()) != APPROVAL_SHA256
            or value.get('material_sha256') != MATERIAL_SHA256
            or value.get('pilot_ceiling_nanodollars') != 1_500_000_000
            or value.get('billing_dimensions') != ['prompt', 'completion', 'request']):
        raise PilotBlocked('approval')
    if material is not None and (Path(material).name != 'T1-live-pilot.pdf'
            or p.digest(read_private(material)) != MATERIAL_SHA256):
        raise PilotBlocked('material')
    # No blanket conversion of unknown evidence to confirmed facts.
    facts = value.get('facts')
    if type(facts) is not dict or set(facts) != p.FACTS:
        raise PilotBlocked('evidence')
    reviewed = []
    for name, item in sorted(facts.items()):
        if type(item) is not dict or item.get('status') != 'confirmed':
            raise PilotBlocked('evidence')
        evidence_hash = reference(private, item.get('reference'))
        reviewed.append((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else evidence_hash))
    review = value.get('implementation_review')
    if type(review) is not dict or review.get('status') != 'pass':
        raise PilotBlocked('implementation-review')
    reference(private, review.get('reference'))
    # Bind all runtime code to the reviewed implementation, including validators.
    expected = value.get('implementation_hashes')
    actual = {str(path.relative_to(root)): p.digest(path.read_bytes())
              for path in sorted((root / 'backend/app').glob('*.py'))}
    actual['evaluation/epic-4/run_t1_pilot.py'] = p.digest(Path(__file__).read_bytes())
    actual['evaluation/epic-4/protocol.md'] = p.digest(RUBRIC.read_bytes())
    actual.update({name: p.digest((root / name).read_bytes()) for name in ('pyproject.toml', 'uv.lock')})
    if expected != actual:
        raise PilotBlocked('implementation-review')
    verify_runtime(root)
    credential_continuity(root / '.env', private / 'api-call-01.claim', value.get('credential_continuity'))
    account = strict_json(read_private(private / 'account-check-sanitised.json'))
    owner = strict_json(read_private(private / 'owner-policy-confirmation.json'))
    if (account.get('call_number') != 1 or account.get('status') != 'completed'
            or account.get('generation_calls') != 0 or account.get('usage') != 0
            or account.get('limit') != 5 or account.get('limit_remaining') != 5
            or account.get('lifetime_no_reset_cap_verified') is not True
            or owner.get('project_key_dedicated') is not True
            or owner.get('generation_calls') != 0 or owner.get('calls_already_used') != 1):
        raise PilotBlocked('account-reconciliation')
    if not (private / 'api-call-01.claim').is_file() or generation_claims(private):
        raise PilotBlocked('existing-claim')
    reconciliation = value.get('reconciliation')
    if (type(reconciliation) is not dict or reconciliation.get('known') != 0
            or reconciliation.get('held') != [] or reconciliation.get('inventory') != inventory(root)):
        raise PilotBlocked('account-reconciliation')
    reference(private, reconciliation.get('reference'))
    for relative in reconciliation['inventory']:
        state = strict_json(read_private(root / relative))
        if state != {'version': 1, 'known': 0, 'held': []}:
            raise PilotBlocked('account-reconciliation')
    pilot_map = value.get('pilot_map')
    if type(pilot_map) is not dict or pilot_map.get('status') != 'reviewed':
        raise PilotBlocked('pilot-map')
    reference(private, pilot_map.get('reference'))
    map_raw = read_private(private / pilot_map['reference']['path'])
    if p.digest(map_raw) != pilot_map['reference']['sha256']:
        raise PilotBlocked('pilot-map')
    map_value = strict_json(map_raw)
    core = map_value.get('brief_core_ids')
    points = map_value.get('points')
    if (map_value.get('source_sha256') != MATERIAL_SHA256 or type(core) is not list
            or len(core) != 5 or any(type(item) is not str or not item for item in core)
            or len(set(core)) != 5 or type(points) is not list
            or not set(core) <= {item.get('point_id') for item in points if type(item) is dict}):
        raise PilotBlocked('pilot-map')
    reference(private, pilot_map.get('review_reference'))
    config = p.Configuration(revision=APPROVAL_SHA256, account_revision=p.digest(read_private(private / 'account-check-sanitised.json')),
        policy_revision=p.digest(read_private(private / 'owner-policy-confirmation.json')),
        parameter_revision=APPROVAL_SHA256, enabled=True)
    return value, p.digest(raw), config, tuple(reviewed)


def implementation_hashes(root):
    result = {str(path.relative_to(root)): p.digest(path.read_bytes())
              for path in sorted((root / 'backend/app').glob('*.py'))}
    result.update({name: p.digest((root / name).read_bytes()) for name in
        ('evaluation/epic-4/run_t1_pilot.py', 'evaluation/epic-4/protocol.md', 'pyproject.toml', 'uv.lock')})
    return result


def referenced_json(private, ref):
    reference(private, ref)
    raw = read_private(private / ref['path'])
    if p.digest(raw) != ref['sha256']:
        raise PilotBlocked('evidence-reference')
    return strict_json(raw)


def source_snapshot(scope):
    return {'source_sha256': MATERIAL_SHA256,
        'pages': [{'physical_page': page.physical_page, 'text': page.text} for page in scope.pages],
        'spans': [asdict(span) for span in scope.spans]}


def check_retained_source(scope, private, packet):
    if referenced_json(private, packet.get('retained_source_reference')) != source_snapshot(scope):
        raise PilotBlocked('retained-source')


def check_retry_review(packet, private):
    review = packet.get('implementation_review')
    if type(review) is not dict or review.get('status') != 'pass':
        raise PilotBlocked('implementation-review')
    value = referenced_json(private, review.get('reference'))
    required = {'status': 'pass', 'scope': 'single-summary-retry',
        'implementation_hashes': packet.get('implementation_hashes'),
        'material_sha256': MATERIAL_SHA256, 'body_sha256': packet['request_reference']['sha256'],
        'schema_sha256': packet.get('schema_sha256'),
        'configuration_sha256': packet.get('configuration_sha256')}
    if type(value) is not dict or any(value.get(k) != v for k, v in required.items()) or type(value.get('reviewer')) is not str or not value['reviewer'].strip():
        raise PilotBlocked('implementation-review')


def check_call03_audit(packet, private):
    complete = referenced_json(private, packet.get('reconciliation_reference'))
    intent_ref = packet.get('reconciliation_intent_reference')
    before_ref = packet.get('reconciliation_before_reference')
    intent = referenced_json(private, intent_ref)
    before = referenced_json(private, before_ref)
    after = {'version': 1, 'known': 0, 'held': []}
    held = {'version': 1, 'known': 0, 'held': [CONDITIONAL_SEED]}
    if (type(complete) is not dict or type(intent) is not dict
            or complete.get('status') != 'manually-reconciled'
            or complete.get('intent_sha256') != intent_ref['sha256']
            or complete.get('before_sha256') != before_ref['sha256']
            or complete.get('after_sha256') != next(iter(packet['ledger_inventory'].values()))
            or complete.get('after_state') != after or complete.get('claims_unchanged') is not True
            or type(complete.get('new_calls')) is not int or complete.get('new_calls') != 0
            or complete.get('future_calls_authorized') is not False
            or type(intent.get('reconciled_call_number')) is not int or intent['reconciled_call_number'] != 3
            or before != held or intent.get('before_state') != held
            or intent.get('before_sha256') != before_ref['sha256']
            or intent.get('claims') != packet['prior_claims'] or intent.get('requested_after') != after
            or intent.get('status') != 'operator-reconciliation-intent'
            or any(type(intent.get(k)) is not str or not intent[k].strip() for k in ('basis', 'source', 'activity_period', 'scope'))
            or intent.get('total_spend_usd') != '0.00' or intent.get('balance_usd') != '5.00'
            or type(intent.get('requests')) is not int or intent.get('requests') != 0
            or type(intent.get('token_volume')) is not int or intent.get('token_volume') != 0
            or intent.get('not_assumed_from_http_status') is not True
            or 'provider_usage_cost_in_failed_response' not in intent or intent['provider_usage_cost_in_failed_response'] is not None
            or intent.get('future_calls_authorized') is not False):
        raise PilotBlocked('account-reconciliation')


def check_retry_audit(packet, private):
    """Extend the retained zero-cost audit with actual settled call04, read-only."""
    previous = referenced_json(private, packet.get('previous_retry_reference'))
    if (type(previous) is not dict or type(previous.get('prior_claims')) is not dict
            or type(previous.get('configuration')) is not dict or type(previous.get('request_reference')) is not dict):
        raise PilotBlocked('predecessor')
    check_call03_audit(previous, private)
    for key in ('reconciliation_reference', 'reconciliation_intent_reference', 'reconciliation_before_reference'):
        if packet.get(key) != previous.get(key):
            raise PilotBlocked('account-reconciliation')
    if previous.get('prior_claims') != {k: v for k, v in packet['prior_claims'].items() if k != 'api-call-04.claim'}:
        raise PilotBlocked('predecessor')
    claim = strict_json(read_private(private / 'api-call-04.claim'))
    if type(claim) is not dict or type(claim.get('run_id')) is not str:
        raise PilotBlocked('predecessor')
    try:
        previous_config = replace(p.Configuration(**previous['configuration']), enabled=True)
    except (TypeError, ValueError):
        raise PilotBlocked('predecessor') from None
    if (type(claim.get('call_number')) is not int or claim['call_number'] != 4 or claim.get('function') != 'summary'
            or claim.get('approval_sha256') != packet['previous_retry_reference']['sha256']
            or claim.get('body_sha256') != previous['request_reference'].get('sha256')
            or claim.get('schema_sha256') != previous.get('schema_sha256')
            or claim.get('configuration_sha256') != previous_config.fingerprint):
        raise PilotBlocked('predecessor')
    settlement = referenced_json(private, packet.get('settlement_reference'))
    if type(settlement) is not dict:
        raise PilotBlocked('account-reconciliation')
    receipt = referenced_json(private, settlement.get('transport_reference'))
    result = referenced_json(private, settlement.get('result_reference'))
    after = {'version': 1, 'known': 4_546_700, 'held': []}
    if type(receipt) is not dict or type(result) is not dict:
        raise PilotBlocked('account-reconciliation')
    for accounting in (settlement.get('accounting'), result.get('accounting')):
        if (type(accounting) is not dict or accounting != after
                or any(type(accounting.get(k)) is not int for k in ('version', 'known'))):
            raise PilotBlocked('account-reconciliation')
    if (settlement.get('status') != 'provider-settled' or type(settlement.get('call_number')) is not int or settlement['call_number'] != 4
            or settlement.get('claim_sha256') != packet['prior_claims']['api-call-04.claim']
            or settlement.get('transport_reference', {}).get('path') != claim['run_id'] + '-summary-transport.json'
            or settlement.get('result_reference', {}).get('path') != claim['run_id'] + '-summary-result.json'
            or settlement.get('ledger_inventory') != packet['ledger_inventory']
            or settlement.get('accounting') != after or receipt.get('sent') is not True
            or type(receipt.get('actual_nanodollars')) is not int or receipt['actual_nanodollars'] != 4_546_700
            or result.get('run_id') != claim['run_id'] or result.get('function') != 'summary'
            or result.get('accounting') != after):
        raise PilotBlocked('account-reconciliation')
    limit = referenced_json(private, packet.get('call_limit_reference'))
    required = {'total_api_calls': 6, 'next_call_number': 5, 'max_new_calls': 1,
                'execution_authorized': False, 'material_sha256': MATERIAL_SHA256,
                'pilot_ceiling_nanodollars': 1_500_000_000}
    if type(limit) is not dict:
        raise PilotBlocked('call-limit')
    if (type(limit.get('owner')) is not str or not limit['owner'].strip()
            or any(type(limit.get(k)) is not type(v) or limit.get(k) != v for k, v in required.items())):
        raise PilotBlocked('call-limit')


def check_retry_state(packet, *, root=ROOT, private=PRIVATE):
    """Read-only predecessor/accounting check, repeated immediately before loader."""
    expected = packet.get('prior_claims')
    if (type(expected) is not dict or set(expected) != {'api-call-01.claim', 'api-call-02.claim', 'api-call-03.claim', 'api-call-04.claim'}
            or {path.name for path in private.glob('api-call-*.claim')} != set(expected)):
        raise PilotBlocked('existing-claim')
    for name, digest in expected.items():
        if p.digest(read_private(private / name)) != digest:
            raise PilotBlocked('predecessor')
    ledgers = packet.get('ledger_inventory')
    if type(ledgers) is not dict or len(ledgers) != 1 or ledgers != inventory(root):
        raise PilotBlocked('account-reconciliation')
    for name in ledgers:
        state = strict_json(read_private(root / name))
        if (type(state) is not dict or state != {'version': 1, 'known': 4_546_700, 'held': []}
                or any(type(state.get(k)) is not int for k in ('version', 'known'))):
            raise PilotBlocked('account-reconciliation')
    if packet.get('implementation_hashes') != implementation_hashes(root):
        raise PilotBlocked('implementation-review')
    check_retry_audit(packet, private)
    check_retry_review(packet, private)
    credential_continuity(root / '.env', private / 'api-call-01.claim', packet.get('credential_continuity'))
    verify_runtime(root)


def load_retry_authority(path, *, root=ROOT, private=PRIVATE, material=None):
    """A prepared packet is never permission; old authority supplies reviewed facts only."""
    private = private_path(private, directory=True)
    raw = read_private(path)
    packet = strict_json(raw)
    required = {'status': 'prepared-not-execution-authorised', 'execution_authorized': False,
        'next_call_number': 5, 'max_new_calls': 1, 'calls_used_before': 4,
        'calls_remaining_before': 2, 'total_api_calls': 6, 'function': 'summary', 'language': 'nb', 'detail': 'brief',
        'material_sha256': MATERIAL_SHA256, 'pilot_ceiling_nanodollars': 1_500_000_000,
        'reservation_nanodollars': CONDITIONAL_SEED, 'no_automatic_retries': True}
    if type(packet) is not dict or any(type(packet.get(k)) is not type(v) or packet.get(k) != v for k, v in required.items()):
        raise PilotBlocked('retry-authority')
    if approval_digest(APPROVAL.read_bytes()) != APPROVAL_SHA256:
        raise PilotBlocked('approval')
    if material is None or Path(material).name != 'T1-live-pilot.pdf' or p.digest(read_private(material)) != MATERIAL_SHA256:
        raise PilotBlocked('material')
    reference(private, packet.get('previous_authority_reference'))
    previous = strict_json(read_private(private / packet['previous_authority_reference']['path']))
    if previous.get('approval_sha256') != APPROVAL_SHA256 or previous.get('material_sha256') != MATERIAL_SHA256:
        raise PilotBlocked('approval')
    facts = previous.get('facts')
    if type(facts) is not dict or set(facts) != p.FACTS:
        raise PilotBlocked('evidence')
    reviewed = []
    for name, item in sorted(facts.items()):
        if type(item) is not dict or item.get('status') != 'confirmed':
            raise PilotBlocked('evidence')
        digest = reference(private, item.get('reference'))
        reviewed.append((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else digest))
    for key in ('request_reference', 'retained_source_reference'):
        reference(private, packet.get(key))
    mapping = packet.get('pilot_map')
    if type(mapping) is not dict or mapping.get('status') != 'reviewed' or mapping != previous.get('pilot_map'):
        raise PilotBlocked('pilot-map')
    mapped = referenced_json(private, mapping.get('reference'))
    core, points = mapped.get('brief_core_ids'), mapped.get('points')
    if (mapped.get('source_sha256') != MATERIAL_SHA256 or type(core) is not list
            or len(core) != 5 or any(type(item) is not str or not item for item in core)
            or len(set(core)) != 5 or type(points) is not list
            or not set(core) <= {item.get('point_id') for item in points if type(item) is dict}):
        raise PilotBlocked('pilot-map')
    reference(private, mapping.get('review_reference'))
    config = p.Configuration(**packet['configuration'])
    if (config.enabled or config.fingerprint != packet.get('configuration_sha256')
            or config.model != 'google/gemini-3.5-flash-lite' or config.upstream != 'google-vertex/global'
            or config.service != p.Configuration().service or config.synthetic
            or config.account_revision != packet['settlement_reference']['sha256']
            or config.revision != APPROVAL_SHA256 or config.parameter_revision != packet.get('schema_sha256')
            or config.policy_revision != p.digest(read_private(private / 'owner-policy-confirmation.json'))):
        raise PilotBlocked('configuration')
    check_retry_state(packet, root=root, private=private)
    return packet, p.digest(raw), replace(config, enabled=True), tuple(reviewed)


async def check_prepared_source(material, private, packet, config, facts):
    """Normal source validation without accounting, adapter, credential or send."""
    store = SessionStore(pdf_scratch=private / 'scratch', generation_service=Service(configuration=config))
    await store.start()
    try:
        raw = read_private(material)
        if p.digest(raw) != MATERIAL_SHA256:
            raise PilotBlocked('material')
        ticket = await store.register_preparation(PreparationRegistration(sourceSha256=MATERIAL_SHA256,
            language='nb', detail='brief', acknowledged=True))
        sent = False
        async def receive():
            nonlocal sent
            if sent:
                return {'type': 'http.disconnect'}
            sent = True
            return {'type': 'http.request', 'body': raw, 'more_body': False}
        await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receive)
        workspace = store._workspaces[ticket.session_handle]
        await asyncio.gather(*list(workspace.tasks.values()))
        await asyncio.sleep(0)
        status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
        if getattr(status, 'phase', None) != 'source-ready' or status.page_count != 6:
            raise PilotBlocked('source-validation')
        now = time.monotonic()
        check_retained_source(workspace.preparation.scope, private, packet)
        plan = p.build(workspace.preparation.scope, 'summary', 'nb', 'brief', config,
                       admitted_at=now, deadline=now + 120)
        check_retry_plan(plan, config, packet)
        snapshot = referenced_json(private, packet['settlement_reference'])['accounting']
        proof = estimated_evidence(plan, config, facts, snapshot)
        outcome = p.check(plan, config, proof, now=time.monotonic())
        if outcome.code != 'eligible' or outcome.bound != packet.get('conservative_bound_nanodollars'):
            raise PilotBlocked('preflight')
    finally:
        await store.shutdown()


def require_retry_approval(path, packet_hash, config):
    if path is None:
        raise PilotBlocked('execution-approval-required')
    raw = read_private(path)
    approval = strict_json(raw)
    if (type(approval) is not dict or approval.get('execution_authorized') is not True
            or approval.get('prepared_binding_sha256') != packet_hash
            or approval.get('configuration_sha256') != config.fingerprint
            or type(approval.get('call_number')) is not int or approval.get('call_number') != 5
            or type(approval.get('max_new_calls')) is not int or approval.get('max_new_calls') != 1
            or approval.get('function') != 'summary' or type(approval.get('owner')) is not str or not approval.get('owner').strip()
            or approval.get('current_acknowledgement') is not True):
        raise PilotBlocked('execution-approval-required')
    return p.digest(raw)


def check_retry_plan(plan, config, packet):
    prepared_config = replace(config, enabled=False)
    prepared_plan = replace(plan, configuration_sha256=prepared_config.fingerprint)
    if (plan.function != 'summary' or plan.language != 'nb' or plan.detail != 'brief'
            or p.digest(plan.body) != packet['request_reference']['sha256']
            or plan.schema_sha256 != packet.get('schema_sha256')
            or asdict(p.estimated_count(prepared_plan, prepared_config, APPROVAL_SHA256)) != packet.get('estimated_count')):
        raise PilotBlocked('prepared-request')


def credential_metadata(path):
    info = private_path(path).stat()
    return {name: getattr(info, 'st_' + name) for name in ('dev', 'ino', 'size', 'mtime_ns', 'ctime_ns')}


def credential_continuity(env, claim, expected):
    current = credential_metadata(env)
    claimed_at = private_path(claim).stat().st_mtime_ns
    if expected != current or max(current['mtime_ns'], current['ctime_ns']) >= claimed_at:
        raise PilotBlocked('credential-continuity')
    return current


def verify_runtime(root):
    """Offline installed-version checks against reviewed pins and lock closure."""
    from packaging.requirements import Requirement
    project = tomllib.loads((root / 'pyproject.toml').read_text())
    locked = tomllib.loads((root / 'uv.lock').read_text())
    required_python = project['project']['requires-python']
    if required_python != locked['requires-python'] or required_python != '==' + platform.python_version():
        raise PilotBlocked('runtime-lock')
    versions = {item['name'].lower().replace('_', '-'): item['version'] for item in locked['package']}
    pending = project['project']['dependencies'] + ['packaging']
    seen = set()
    while pending:
        requirement = Requirement(pending.pop())
        if requirement.marker is not None and not requirement.marker.evaluate({'extra': ''}):
            continue
        name = requirement.name.lower().replace('_', '-')
        if name in seen:
            continue
        seen.add(name)
        installed = importlib.metadata.version(name)
        if versions.get(name) != installed or installed not in requirement.specifier:
            raise PilotBlocked('runtime-lock')
        pending.extend(importlib.metadata.requires(name) or [])


def estimated_evidence(plan, config, facts, snapshot):
    total = snapshot['known'] + sum(snapshot['held'])
    return p.Evidence(config.fingerprint, APPROVAL_SHA256, config.synthetic, facts,
        p.estimated_count(plan, config, APPROVAL_SHA256), plan.deadline,
        300_000_000, 2_500_000_000, 2_500_000_000, 0, PROJECT_ALLOWANCE, total, total)


class ClaimedAdapter:
    """Wrap the real bounded adapter without adding another transport or retry."""
    def __init__(self, adapter, directory, approval_hash, run_id, *, retry_packet=None, execution_approval_sha256=None):
        self.adapter, self.directory = adapter, directory
        self.approval_hash, self.run_id = approval_hash, run_id
        self.next = 0
        self.retry_packet = retry_packet
        self.execution_approval_sha256 = execution_approval_sha256

    def available(self, configuration):
        return self.adapter.available(configuration)

    async def dispatch(self, plan, configuration, receipt, *, clock=time.monotonic):
        if (self.next >= 3 or plan.function != FUNCTIONS[self.next]
                or plan.language != 'nb' or plan.detail != ('brief' if self.next == 0 else None)):
            raise GenerationFailure('setup-required')
        if clock() >= plan.deadline:
            raise GenerationFailure('timeout')
        if self.retry_packet is not None:
            if self.next != 0:
                raise GenerationFailure('setup-required')
            try:
                check_retry_plan(plan, configuration, self.retry_packet)
            except PilotBlocked:
                raise GenerationFailure('setup-required') from None
        number = 5 if self.retry_packet is not None else self.next + 2
        binding = {'call_number': number, 'function': plan.function, 'run_id': self.run_id,
            'approval_sha256': self.approval_hash, 'body_sha256': p.digest(plan.body),
            'schema_sha256': plan.schema_sha256, 'configuration_sha256': configuration.fingerprint,
            'estimate': asdict(p.estimated_count(plan, configuration, APPROVAL_SHA256))}
        if self.retry_packet is not None:
            binding['execution_approval_sha256'] = self.execution_approval_sha256
        try:
            record(self.directory, f'api-call-0{number}.claim', binding)
            # The durable claim precedes dispatch and survives all outcomes.
            self.next += 1
            record(self.directory, f'{self.run_id}-{plan.function}-request.json',
                   {'binding': binding, 'body': json.loads(plan.body)})
        except (OSError, ValueError):
            raise GenerationFailure('setup-required') from None
        candidate = None
        self.adapter._response_evidence_sink = lambda status, raw: record(self.directory,
            f'{self.run_id}-{plan.function}-response.json', {'status': status,
                'body_redacted_base64': base64.b64encode(raw).decode('ascii')})
        try:
            candidate = await self.adapter.dispatch(plan, configuration, receipt, clock=clock)
            return candidate
        finally:
            # Candidate content remains private, even when the validator rejects it.
            record(self.directory, f'{self.run_id}-{plan.function}-transport.json',
                {'sent': receipt.sent, 'actual_nanodollars': receipt.actual, 'candidate_typed': evidence_value(redact_value(candidate, self.adapter))})


def review_units(accepted, function):
    if function == 'summary':
        return [f'summary:block:{index}' for index in range(len(accepted['blocks']))]
    return [item['id'] for item in accepted['questions' if function == 'quiz' else 'cards']]


async def wait_assessment(directory, run_id, function, artifact_hash, *, timeout=REVIEW_SECONDS, heartbeat=None, expected_units=None, pilot_map=None):
    """Only local files are inspected; no provider polling or elapsed-time release."""
    path = directory / f'{run_id}-{function}-assessment.json'
    until = time.monotonic() + timeout
    while time.monotonic() < until:
        if heartbeat is not None:
            await heartbeat()
        if path.exists():
            assessment_raw = read_private(path)
            value = strict_json(assessment_raw)
            if (type(value) is not dict or value.get('run_id') != run_id
                    or value.get('function') != function or value.get('artifact_sha256') != artifact_hash
                    or value.get('source_sha256') != MATERIAL_SHA256
                    or value.get('rubric_sha256') != p.digest(RUBRIC.read_bytes())
                    or value.get('status') != 'pass' or not value.get('reviewer')
                    or not value.get('claim_judgments') or value.get('unresolved') != []):
                raise PilotBlocked('rubric-review')
            judgments = value['claim_judgments']
            if (not expected_units or type(judgments) is not list
                    or len(judgments) != len(expected_units)
                    or {item.get('unit_id') for item in judgments if type(item) is dict} != set(expected_units)
                    or pilot_map is None or value.get('pilot_map_sha256') != pilot_map['reference']['sha256']):
                raise PilotBlocked('rubric-review')
            if any(type(item) is not dict or item.get('status') != 'supported'
                   or not item.get('claim') or not item.get('physical_pages') or not item.get('source_basis')
                   for item in value['claim_judgments']):
                raise PilotBlocked('rubric-review')
            map_raw = read_private(directory / pilot_map['reference']['path'])
            if p.digest(map_raw) != pilot_map['reference']['sha256']:
                raise PilotBlocked('rubric-review')
            if function == 'summary':
                mapped = strict_json(map_raw)
                coverage = value.get('coverage')
                if (type(coverage) is not dict or coverage.get('missing') != []
                        or coverage.get('covered') != mapped['brief_core_ids']):
                    raise PilotBlocked('rubric-review')
                quality = value.get('quality_judgments')
                required = {'language', 'readability', 'organisation', 'relevance', 'repetition', 'detail', 'omissions'}
                if (type(quality) is not dict or set(quality) != required
                        or any(type(item) is not dict or item.get('status') != 'pass' or not item.get('basis')
                               for item in quality.values())):
                    raise PilotBlocked('rubric-review')
            # Snapshot the exact bytes just judged, exclusively; later edits to
            # the input assessment cannot alter accepted completion evidence.
            return record_raw(directory, f'{run_id}-{function}-assessment-accepted.json', assessment_raw)
        await asyncio.sleep(min(1, max(0, until - time.monotonic())))
    raise PilotBlocked('rubric-timeout')


async def run_session(store, ticket, workspace, directory, run_id, *, reviewer=wait_assessment, summary_only=False):
    """Exactly one serial intent per function; stop on any failed obligation."""
    assessments = {}
    for function in (('summary',) if summary_only else FUNCTIONS):
        if function != 'summary' and workspace.summary is None:
            raise PilotBlocked('summary-required')
        intent = GenerationIntent(sourceAttemptId=ticket.attempt_id, intentId=workspace.generation_intents[function])
        started = await store.start_generation(ticket.session_handle, function, intent)
        if getattr(started, 'status', None) != 'loading':
            raise PilotBlocked('generation-admission')
        task = workspace.tasks[started.attempt_id]
        await task
        # Reap completed ownership before the next serial request.
        await asyncio.sleep(0)
        state = getattr(workspace, {'summary': 'attempt', 'quiz': 'quiz_attempt', 'flashcards': 'flashcard_attempt'}[function])
        snapshot = store._generation_service.budget.snapshot
        result = getattr(workspace, function)
        artifact = {'run_id': run_id, 'function': function, 'state': state.model_dump(mode='json'),
                    'accounting': snapshot, 'accepted': result.model_dump(mode='json') if result else None}
        artifact_hash = record(directory, f'{run_id}-{function}-result.json', artifact)
        if snapshot['held'] or store._generation_service.accounting_blocked:
            raise PilotBlocked('accounting-unresolved')
        if state.status != 'accepted' or result is None:
            raise PilotBlocked('generation-rejected')
        print(json.dumps({'status': 'awaiting-private-rubric', 'run_id': run_id, 'function': function,
                          'artifact_sha256': artifact_hash}), flush=True)
        assessment_hash = await reviewer(directory, run_id, function, artifact_hash,
                       heartbeat=lambda: store.heartbeat(ticket.session_handle))
        assessments[function] = assessment_hash
        record(directory, f'{run_id}-{function}-review-binding.json',
            {'artifact_sha256': artifact_hash, 'assessment_snapshot_sha256': assessment_hash})
    return {'status': 'summary-only-reviewed-pilot-incomplete' if summary_only else 'pilot-attempts-complete',
            'generation_calls': 1 if summary_only else 3,
            'remaining_call_slots': 1 if summary_only else 0,
            'known_nanodollars': store._generation_service.budget.snapshot['known'],
            'assessment_snapshot_sha256': assessments,
            'manual_acceptance': 'not-asserted', 'full_matrix': 'not-performed'}


async def compose(material, private, manifest, config, facts, authority_hash, *, live=False, retry_packet=None, execution_approval=None, retry_path=None):
    if retry_packet is not None:
        # Missing approval fails even before session/ledger setup or loader.
        execution_hash = require_retry_approval(execution_approval, authority_hash, config)
        if retry_path is None or p.digest(read_private(retry_path)) != authority_hash:
            raise PilotBlocked('retry-authority')
    # A durable owner is intentionally never removed automatically after a crash.
    owner = private / 'pilot.owner'
    os.mkdir(owner, 0o700)
    dirfd = os.open(private, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(dirfd)
    finally:
        os.close(dirfd)
    budget = store = None
    run_id = f't1-{time.time_ns()}'
    try:
        if retry_packet is None and generation_claims(private):
            raise PilotBlocked('existing-claim')
        if retry_packet is not None:
            check_retry_state(retry_packet, root=ROOT, private=private)
        if manifest['reconciliation']['inventory'] != inventory(ROOT):
            raise PilotBlocked('account-reconciliation')
        # Existing ledgers are opened, never replaced. Zero creation requires the
        # independently reviewed full inventory and dedicated-key reconciliation.
        ledgers = manifest['reconciliation']['inventory']
        if len(ledgers) > 1:
            raise PilotBlocked('multiple-ledgers')
        if ledgers:
            budget = Budget((ROOT / next(iter(ledgers))).parent)
        else:
            directory = private / 'ledger'
            directory.mkdir(mode=0o700)
            budget = Budget(directory, initial_known=0, initial_held=[], verified=True)
        if not live:
            raise PilotBlocked('offline-no-transport')
        service = Service(configuration=config, budget=budget)
        service.evidence = lambda plan: estimated_evidence(plan, config, facts, budget.snapshot)
        store = SessionStore(pdf_scratch=private / 'scratch', generation_service=service)
        await store.start()
        raw = read_private(material)
        if p.digest(raw) != MATERIAL_SHA256:
            raise PilotBlocked('material')
        ticket = await store.register_preparation(PreparationRegistration(sourceSha256=MATERIAL_SHA256,
            language='nb', detail='brief', acknowledged=True))
        sent = False
        async def receive():
            nonlocal sent
            if sent:
                return {'type': 'http.disconnect'}
            sent = True
            return {'type': 'http.request', 'body': raw, 'more_body': False}
        outcome = await store.upload_preparation(ticket.session_handle, ticket.attempt_id, [], receive)
        workspace = store._workspaces[ticket.session_handle]
        await asyncio.gather(*list(workspace.tasks.values()))
        await asyncio.sleep(0)
        status = await store.preparation_status(ticket.session_handle, ticket.attempt_id)
        if getattr(status, 'phase', None) != 'source-ready' or status.page_count != 6:
            raise PilotBlocked('source-validation')
        await store.read(ticket.session_handle)
        scope = workspace.preparation.scope
        if retry_packet is not None:
            check_retained_source(scope, private, retry_packet)
        record(private, f'{run_id}-retained-source.json', {'source_sha256': MATERIAL_SHA256,
            'pages': [{'physical_page': page.physical_page, 'text': page.text} for page in scope.pages],
            'spans': [asdict(span) for span in scope.spans]})
        # Prebuild and check all three complete current bodies before the first send.
        now = time.monotonic()
        for function in (('summary',) if retry_packet is not None else FUNCTIONS):
            plan = p.build(scope, function, 'nb', 'brief', config, admitted_at=now, deadline=now + 120)
            if retry_packet is not None:
                check_retry_plan(plan, config, retry_packet)
            evidence = estimated_evidence(plan, config, facts, budget.snapshot)
            if p.check(plan, config, evidence, now=time.monotonic()).code != 'eligible':
                raise PilotBlocked('preflight')
        # Only after every material/body/context/price/evidence gate has passed
        # may the existing backend loader touch credentials in memory.
        verify_runtime(ROOT)
        continuity = manifest['credential_continuity']
        credential_continuity(ROOT / '.env', private / 'api-call-01.claim', continuity)
        if retry_packet is not None:
            if p.digest(read_private(retry_path)) != authority_hash or p.digest(read_private(material)) != MATERIAL_SHA256:
                raise PilotBlocked('retry-authority')
            check_retained_source(scope, private, retry_packet)
            check_retry_state(retry_packet, root=ROOT, private=private)
            if require_retry_approval(execution_approval, authority_hash, config) != execution_hash:
                raise PilotBlocked('execution-approval-required')
        loaded = service_from_env_file()
        credential_continuity(ROOT / '.env', private / 'api-call-01.claim', continuity)
        loaded.adapter._live_authorized = True
        service.adapter = ClaimedAdapter(loaded.adapter, private, authority_hash, run_id, retry_packet=retry_packet,
                                         execution_approval_sha256=execution_hash if retry_packet is not None else None)
        async def reviewer(directory, current_run, function, artifact_hash, **kwargs):
            result_raw = read_private(directory / f'{current_run}-{function}-result.json')
            if p.digest(result_raw) != artifact_hash:
                raise PilotBlocked('rubric-review')
            result = strict_json(result_raw)
            accepted = result['accepted']
            units = review_units(accepted, function)
            return await wait_assessment(directory, current_run, function, artifact_hash,
                expected_units=units, pilot_map=manifest['pilot_map'], **kwargs)
        result = await run_session(store, ticket, workspace, private, run_id, reviewer=reviewer, summary_only=retry_packet is not None)
        record(private, f'{run_id}-completion.json', result)
        return result
    except BaseException as error:
        # Fixed private status only: never stringify source, credentials or errors.
        record(private, f'{run_id}-stopped.json', {'status': 'stopped', 'retry': 'forbidden',
            'reason': error.args[0] if type(error) is PilotBlocked else 'operator-failure',
            'accounting': budget.snapshot if budget else None})
        raise
    finally:
        if store is not None:
            await store.shutdown()
        if budget is not None:
            budget.close()
        # Only orderly completion releases the owner; call claims are permanent.
        os.rmdir(owner)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--material', type=Path)
    parser.add_argument('--authority', type=Path, default=PRIVATE / 'reviewed-authority.json')
    parser.add_argument('--live-approved', action='store_true')
    parser.add_argument('--summary-retry', type=Path)
    parser.add_argument('--execution-approval', type=Path)
    parser.add_argument('--review-sha256')
    args = parser.parse_args(argv)
    try:
        if args.summary_retry is not None:
            packet, digest, config, facts = load_retry_authority(args.summary_retry, root=ROOT, private=PRIVATE, material=args.material)
            asyncio.run(check_prepared_source(args.material, PRIVATE, packet, config, facts))
            if not args.live_approved:
                print(json.dumps({'status': 'prepared-not-execution-authorised', 'generation_calls': 0,
                                  'live_enabled': False, 'remaining_call_slots': 2}))
                return 0
            require_retry_approval(args.execution_approval, digest, config)
            manifest = {'reconciliation': {'inventory': packet['ledger_inventory']},
                        'credential_continuity': packet['credential_continuity'], 'pilot_map': packet['pilot_map']}
            for path in (PRIVATE, args.material, ROOT / '.env', args.summary_retry, args.execution_approval):
                checked = subprocess.run(['git', 'check-ignore', '-q', str(path)], cwd=ROOT,
                                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if checked.returncode != 0:
                    raise PilotBlocked('private-exclusion')
            result = asyncio.run(compose(args.material, PRIVATE, manifest, config, facts, digest, live=True,
                                        retry_packet=packet, execution_approval=args.execution_approval, retry_path=args.summary_retry))
            print(json.dumps(result))
            return 0
        if not args.live_approved:
            # The default performs no private reads, credential loading or sends.
            print(json.dumps({'status': 'offline', 'generation_calls': 0, 'live_enabled': False}))
            return 0
        if args.material is None:
            raise PilotBlocked('material')
        authority, digest, config, facts = load_authority(args.authority, material=args.material)
        if args.review_sha256 != digest:
            raise PilotBlocked('implementation-review')
        # Both storage and secrets are ignored by Git; Docker is default deny.
        for path in (PRIVATE, args.material, ROOT / '.env'):
            checked = subprocess.run(['git', 'check-ignore', '-q', str(path)], cwd=ROOT,
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if checked.returncode != 0:
                raise PilotBlocked('private-exclusion')
        result = asyncio.run(compose(args.material, PRIVATE, authority, config, facts, digest, live=True))
        print(json.dumps(result))
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print(json.dumps({'status': 'blocked-or-stopped',
                          'reason': error.args[0] if type(error) is PilotBlocked else 'operator-failure',
                          'generation_calls': 'inspect-private-claims',
                          'retry': 'forbidden-with-existing-claim'}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
