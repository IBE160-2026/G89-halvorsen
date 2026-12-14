#!/usr/bin/env python3
"""Evaluation-only continuation: one Quiz06, separately reviewed Flashcards07, or explicitly authorized Quiz07/Flashcards08 controls.

Default is entirely offline. Prepared packets are disabled, never permission.
No saved-content loader, public restoration, Summary generation, retry or polling.
"""
import argparse
import asyncio
import base64
from dataclasses import asdict, replace
from decimal import Decimal
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
_spec = importlib.util.spec_from_file_location('t1_practice_helpers', Path(__file__).with_name('run_t1_pilot.py'))
h = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(h)
from backend.app import preflight as p
from backend.app.budget import Budget, CONDITIONAL_SEED
from backend.app.contracts import GenerationIntent, PreparationRegistration
from backend.app.generation import Service, GenerationFailure, strict_json
from backend.app.provider_config import service_from_env_file
from backend.app.sessions import SessionStore
from backend.app.summary_validation import accept_summary, source_document_id
from backend.app.quiz_validation import accept_quiz

PilotBlocked = h.PilotBlocked
PRIVATE = h.PRIVATE
APPROVAL = ROOT / '_bmad-output/implementation-artifacts/spec-4-8-continue-quiz-flashcards.md'
APPROVAL_SHA256 = h.approval_digest(APPROVAL.read_bytes())
INITIAL_KNOWN = 9_409_000
CEILING = 1_500_000_000
FUNCTIONS = {6: 'quiz', 7: 'flashcards'}
RETRY_APPROVAL_RELATIVE = '_bmad-output/implementation-artifacts/spec-4-8-run-quiz07-schema-check.md'
RETRY_APPROVAL_SHA256 = h.approval_digest((ROOT / RETRY_APPROVAL_RELATIVE).read_bytes())
CARDS_APPROVAL_RELATIVE = '_bmad-output/implementation-artifacts/spec-4-8-flashcards-schema-control.md'
CARDS_APPROVAL_SHA256 = h.approval_digest((ROOT / CARDS_APPROVAL_RELATIVE).read_bytes())

def flashcard_control(packet):
    return packet.get('purpose') == 'flashcards08-schema-control' and packet.get('next_call_number') == 8 and packet.get('function') == 'flashcards'

def call_limit(packet):
    return 8 if flashcard_control(packet) else 7

def account_reference_name(packet):
    if flashcard_control(packet):
        return 'quiz07_settlement_reference'
    return 'quiz06_reconciliation_reference' if quiz_retry(packet) else 'summary05_settlement_reference' if packet['next_call_number'] == 6 else 'quiz06_settlement_reference'


def quiz_retry(packet):
    return packet.get('purpose') == 'quiz06-schema-control' and packet.get('next_call_number') == 7 and packet.get('function') == 'quiz'

def approval_revision(packet):
    return CARDS_APPROVAL_SHA256 if flashcard_control(packet) else RETRY_APPROVAL_SHA256 if quiz_retry(packet) else APPROVAL_SHA256

def expected_function(packet):
    return 'flashcards' if flashcard_control(packet) else 'quiz' if quiz_retry(packet) else FUNCTIONS[packet['next_call_number']]



def implementation_hashes(root=ROOT):
    hashes = h.implementation_hashes(root)
    hashes['evaluation/epic-4/run_t1_practice_pilot.py'] = p.digest((root / 'evaluation/epic-4/run_t1_practice_pilot.py').read_bytes())
    hashes[str(APPROVAL.relative_to(ROOT))] = h.approval_digest((root / APPROVAL.relative_to(ROOT)).read_bytes())
    retry = root / RETRY_APPROVAL_RELATIVE
    if retry.exists():
        hashes[RETRY_APPROVAL_RELATIVE] = h.approval_digest(retry.read_bytes())
    cards = root / CARDS_APPROVAL_RELATIVE
    if cards.exists():
        hashes[CARDS_APPROVAL_RELATIVE] = h.approval_digest(cards.read_bytes())
    return hashes


def decoded(value):
    """Inverse of the existing lossless private candidate evidence encoding."""
    if type(value) is not list or len(value) != 2:
        raise PilotBlocked('candidate-evidence')
    kind, data = value
    if kind == 'object' and type(data) is list:
        result = {}
        for pair in data:
            if type(pair) is not list or len(pair) != 2 or type(pair[0]) is not str or pair[0] in result:
                raise PilotBlocked('candidate-evidence')
            result[pair[0]] = decoded(pair[1])
        return result
    if kind == 'array' and type(data) is list:
        return [decoded(item) for item in data]
    if kind == 'decimal' and type(data) is str:
        return Decimal(data)
    types = {'str': str, 'int': int, 'float': float, 'bool': bool, 'NoneType': type(None)}
    if kind not in types or type(data) is not types[kind]:
        raise PilotBlocked('candidate-evidence')
    return data


def same_fields(value, required, reason):
    if type(value) is not dict or any(type(value.get(k)) is not type(v) or value.get(k) != v for k, v in required.items()):
        raise PilotBlocked(reason)


def review_binding(packet):
    return p.digest(p.canonical({k: v for k, v in packet.items() if k != 'implementation_review'}))


def owner_review(private, ref, *, function, artifact_hash):
    value = h.referenced_json(private, ref)
    same_fields(value, {'function': function, 'artifact_sha256': artifact_hash,
        'source_sha256': h.MATERIAL_SHA256, 'accepted_for_continuation': True,
        'factual_correctness_accepted': True, 'language_accepted': True,
        'brief_suitability_accepted': True, 'formal_core_point_coverage': 'not-established'}, 'owner-review')
    if any(type(value.get(k)) is not str or not value[k].strip() for k in ('owner', 'statement')):
        raise PilotBlocked('owner-review')
    original = h.referenced_json(private, value.get('original_review_reference'))
    same_fields(original, {'reviewer': value['owner'], 'owner_statement': value['statement'],
        'artifact_sha256': artifact_hash, 'source_sha256': h.MATERIAL_SHA256,
        'function': function}, 'owner-review')
    if not original.get('observations') or value.get('observations') != original['observations']:
        raise PilotBlocked('owner-review')
    return value


def settlement(private, ref, number, *, prior_known, prior_claims, packet_ref=None, function=None):
    """Actual provider settlement, bound to claim, original transport and result."""
    value = h.referenced_json(private, ref)
    claim_name = f'api-call-{number:02}.claim'
    claim = strict_json(h.read_private(private / claim_name))
    if p.digest(h.read_private(private / claim_name)) != prior_claims.get(claim_name):
        raise PilotBlocked('predecessor')
    function = function or ('summary' if number == 5 else FUNCTIONS[number])
    same_fields(claim, {'call_number': number, 'function': function}, 'predecessor')
    if type(claim.get('run_id')) is not str or not claim['run_id']:
        raise PilotBlocked('predecessor')
    if packet_ref is not None and claim.get('approval_sha256') != packet_ref['sha256']:
        raise PilotBlocked('predecessor')
    result_ref, transport_ref = value.get('result_reference'), value.get('transport_reference')
    result = h.referenced_json(private, result_ref)
    transport = h.referenced_json(private, transport_ref)
    cost = transport.get('actual_nanodollars')
    if type(cost) is not int or not 0 <= cost <= CONDITIONAL_SEED:
        raise PilotBlocked('accounting-unresolved')
    accounting = {'version': 1, 'known': prior_known + cost, 'held': []}
    same_fields(value, {'status': 'provider-settled', 'call_number': number,
        'claim_sha256': prior_claims[claim_name], 'accounting': accounting}, 'account-reconciliation')
    same_fields(result, {'run_id': claim['run_id'], 'function': function, 'accounting': accounting}, 'account-reconciliation')
    same_fields(transport, {'sent': True}, 'account-reconciliation')
    if (result_ref['path'] != f"{claim['run_id']}-{function}-result.json"
            or transport_ref['path'] != f"{claim['run_id']}-{function}-transport.json"
            or type(result.get('state')) is not dict or result['state'].get('status') != 'accepted'
            or type(result.get('accepted')) is not dict):
        raise PilotBlocked('predecessor')
    return claim, result, transport, accounting


def seed_evidence(packet, private):
    previous_ref = packet.get('summary05_packet_reference')
    previous = h.referenced_json(private, previous_ref)
    # Preserve the original call03 reconciliation and actual settled04 lineage.
    h.check_retry_audit(previous, private)
    claim, result, transport, accounting = settlement(private, packet.get('summary05_settlement_reference'), 5,
        prior_known=4_546_700, prior_claims=packet['prior_claims'], packet_ref=previous_ref)
    if accounting != {'version': 1, 'known': INITIAL_KNOWN, 'held': []}:
        raise PilotBlocked('account-reconciliation')
    previous_config = replace(p.Configuration(**previous['configuration']), enabled=True)
    if (claim.get('body_sha256') != previous['request_reference']['sha256']
            or claim.get('schema_sha256') != previous.get('schema_sha256')
            or claim.get('configuration_sha256') != previous_config.fingerprint
            or previous.get('material_sha256') != h.MATERIAL_SHA256
            or previous.get('retained_source_reference') != packet.get('retained_source_reference')):
        raise PilotBlocked('predecessor')
    if {k: v for k, v in packet['prior_claims'].items() if k < 'api-call-05.claim'} != previous.get('prior_claims'):
        raise PilotBlocked('predecessor')
    owner_review(private, packet.get('summary05_owner_review_reference'), function='summary',
                 artifact_hash=h.referenced_json(private, packet['summary05_settlement_reference'])['result_reference']['sha256'])
    return decoded(transport.get('candidate_typed')), result['accepted']



def private_reference(private, ref):
    # Check the original path before the inherited helper resolves it.
    if type(ref) is not dict or type(ref.get('path')) is not str:
        raise PilotBlocked('evidence-reference')
    h.private_path(private / ref['path'])
    return h.reference(private, ref)


def checked_facts(packet, private):
    values = h.referenced_json(private, packet.get('facts_reference'))
    if type(values) is not dict or set(values) != p.FACTS:
        raise PilotBlocked('evidence')
    facts = []
    for name, item in sorted(values.items()):
        same_fields(item, {'status': 'confirmed'}, 'evidence')
        digest = private_reference(private, item.get('reference'))
        facts.append((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else digest))
    config = packet.get('configuration')
    if type(config) is not dict or config.get('policy_revision') != p.digest(h.read_private(private / 'owner-policy-confirmation.json')):
        raise PilotBlocked('configuration')
    return tuple(facts)



def retry_accounting(packet, private):
    """Read-only failed06 lineage plus owner-attested zero-cost reconciliation."""
    claims = packet['prior_claims']
    previous_ref = packet.get('quiz06_packet_reference')
    previous = h.referenced_json(private, previous_ref)
    same_fields(previous, {'next_call_number': 6, 'function': 'quiz', 'total_api_calls': 7,
                           'material_sha256': h.MATERIAL_SHA256}, 'retry-predecessor')
    if previous.get('prior_claims') != {k: v for k, v in claims.items() if k != 'api-call-06.claim'}:
        raise PilotBlocked('retry-predecessor')
    for key in ('summary05_packet_reference', 'summary05_settlement_reference', 'summary05_owner_review_reference', 'retained_source_reference'):
        if packet.get(key) != previous.get(key):
            raise PilotBlocked('retry-predecessor')
    claim = h.referenced_json(private, {'path': 'api-call-06.claim', 'sha256': claims['api-call-06.claim']})
    same_fields(claim, {'call_number': 6, 'function': 'quiz', 'approval_sha256': previous_ref['sha256'],
        'body_sha256': previous['request_reference']['sha256'], 'schema_sha256': previous['schema_sha256'],
        'configuration_sha256': replace(p.Configuration(**previous['configuration']), enabled=True).fingerprint}, 'retry-predecessor')
    if type(claim.get('run_id')) is not str or not claim['run_id']:
        raise PilotBlocked('retry-predecessor')
    run = claim['run_id']
    result = h.referenced_json(private, packet.get('quiz06_result_reference'))
    transport = h.referenced_json(private, packet.get('quiz06_transport_reference'))
    if (packet['quiz06_result_reference']['path'] != f'{run}-quiz-result.json'
            or packet['quiz06_transport_reference']['path'] != f'{run}-quiz-transport.json'):
        raise PilotBlocked('retry-predecessor')
    before = {'version': 1, 'known': INITIAL_KNOWN, 'held': [CONDITIONAL_SEED]}
    after = {'version': 1, 'known': INITIAL_KNOWN, 'held': []}
    same_fields(result, {'run_id': run, 'function': 'quiz', 'accepted': None, 'accounting': before}, 'retry-predecessor')
    same_fields(result.get('state'), {'status': 'rejected', 'code': 'service-failed'}, 'retry-predecessor')
    same_fields(transport, {'sent': True, 'actual_nanodollars': None}, 'retry-predecessor')
    audit = h.referenced_json(private, packet.get('quiz06_reconciliation_reference'))
    same_fields(audit, {'status': 'manually-reconciled', 'after_state': after,
        'claims_unchanged': True, 'future_calls_authorized': False, 'new_calls': 0}, 'retry-accounting')
    intent = h.referenced_json(private, audit.get('intent_reference'))
    same_fields(intent, {'status': 'operator-reconciliation-intent', 'reconciled_call_number': 6,
        'reported_call_cost_usd': '0.00', 'owner_statement': 'Det var ingen kostnad i OpenRouter for Quiz06',
        'not_assumed_from_http_status': True, 'provider_usage_cost_in_failed_response': None,
        'before_state': before, 'requested_after': after, 'claims': claims,
        'future_calls_authorized': False, 'new_calls': 0}, 'retry-accounting')
    if type(intent.get('source')) is not str or not intent['source'].strip():
        raise PilotBlocked('retry-accounting')
    snapshot = h.referenced_json(private, intent.get('before_reference'))
    byte_proof = h.referenced_json(private, packet.get('quiz06_reconciliation_bytes_reference'))
    if byte_proof.get('original_reconciliation_reference') != packet.get('quiz06_reconciliation_reference'):
        raise PilotBlocked('retry-accounting')
    before_ref, after_ref = byte_proof.get('before_raw_reference'), byte_proof.get('after_raw_reference')
    raw_before = h.read_private(private / before_ref['path'])
    raw_after = h.read_private(private / after_ref['path'])
    h.reference(private, before_ref)
    h.reference(private, after_ref)
    inventory = packet.get('ledger_inventory')
    if (snapshot != before or strict_json(raw_before) != before or strict_json(raw_after) != after
            or p.digest(raw_before) != before_ref['sha256'] or before_ref['sha256'] != intent.get('before_sha256')
            or audit.get('before_sha256') != intent.get('before_sha256')
            or p.digest(raw_after) != after_ref['sha256'] or audit.get('after_sha256') != after_ref['sha256']
            or type(inventory) is not dict or list(inventory.values()) != [after_ref['sha256']]):
        raise PilotBlocked('retry-accounting')
    return after



def flashcard_accounting(packet, private):
    """New explicit08 authority continues after settled07 without waiving its quality findings."""
    claims = packet['prior_claims']
    previous_ref = packet.get('quiz07_packet_reference')
    previous = h.referenced_json(private, previous_ref)
    same_fields(previous, {'purpose': 'quiz06-schema-control', 'next_call_number': 7,
        'function': 'quiz', 'total_api_calls': 7, 'material_sha256': h.MATERIAL_SHA256,
        'approval_sha256': RETRY_APPROVAL_SHA256}, 'cards-predecessor')
    if previous.get('prior_claims') != {k: v for k, v in claims.items() if k != 'api-call-07.claim'}:
        raise PilotBlocked('cards-predecessor')
    for key in ('summary05_packet_reference', 'summary05_settlement_reference', 'summary05_owner_review_reference', 'retained_source_reference'):
        if packet.get(key) != previous.get(key):
            raise PilotBlocked('cards-predecessor')
    retry_accounting(previous, private)
    claim, result, transport, accounting = settlement(private, packet.get('quiz07_settlement_reference'), 7,
        prior_known=INITIAL_KNOWN, prior_claims=claims, packet_ref=previous_ref, function='quiz')
    if (claim.get('body_sha256') != previous['request_reference']['sha256']
            or claim.get('schema_sha256') != previous['schema_sha256']
            or claim.get('configuration_sha256') != replace(p.Configuration(**previous['configuration']), enabled=True).fingerprint):
        raise PilotBlocked('cards-predecessor')
    settled = h.referenced_json(private, packet['quiz07_settlement_reference'])
    quality = h.referenced_json(private, packet.get('quiz07_agent_review_reference'))
    same_fields(quality, {'run_id': claim['run_id'], 'result_sha256': settled['result_reference']['sha256'],
        'source_sha256': h.MATERIAL_SHA256, 'review_kind': 'agent-source-review',
        'owner_acceptance': False, 'formal_case_pass': False,
        'whole_items_needing_clarification': 3}, 'cards-quality-history')
    detail_ref = packet.get('quiz07_agent_review_detail_reference')
    detail_hash = private_reference(private, detail_ref)
    if quality.get('detailed_review_sha256') != detail_hash:
        raise PilotBlocked('cards-quality-history')
    # Explicit continuation is not an invented factual/quality approval of Quiz.
    authority = h.referenced_json(private, packet.get('flashcards_owner_authority_reference'))
    same_fields(authority, {'owner': 'Camilla', 'call_number': 8, 'function': 'flashcards',
        'max_new_calls': 1, 'total_api_calls': 8, 'matching_array_limits_found': [8, 10],
        'quiz_quality_findings_waived': False, 'material_sha256': h.MATERIAL_SHA256,
        'reservation_nanodollars': CONDITIONAL_SEED, 'pilot_ceiling_nanodollars': CEILING,
        'project_ceiling_nanodollars': 5_000_000_000}, 'cards-authority')
    if type(authority.get('statement')) is not str or not authority['statement'].strip():
        raise PilotBlocked('cards-authority')
    original = h.referenced_json(private, authority.get('original_instruction_reference'))
    same_fields(original, {'owner': authority['owner'], 'statement': authority['statement'],
        'source': 'current conversation', 'function': 'flashcards',
        'material_sha256': h.MATERIAL_SHA256, 'conditional_single_call': True}, 'cards-authority')
    return accounting


def check_state(packet, *, root=ROOT, private=PRIVATE):
    number = packet['next_call_number']
    claims = packet.get('prior_claims')
    names = {f'api-call-{i:02}.claim' for i in range(1, number)}
    if type(claims) is not dict or set(claims) != names or {x.name for x in private.glob('api-call-*.claim')} != names:
        raise PilotBlocked('existing-claim')
    for name, digest in claims.items():
        if p.digest(h.read_private(private / name)) != digest:
            raise PilotBlocked('predecessor')
    checked_facts(packet, private)
    seed_evidence(packet, private)
    expected = {'version': 1, 'known': INITIAL_KNOWN, 'held': []}
    if flashcard_control(packet):
        expected = flashcard_accounting(packet, private)
    elif quiz_retry(packet):
        expected = retry_accounting(packet, private)
    elif number == 7:
        quiz_ref = packet.get('quiz06_packet_reference')
        quiz = h.referenced_json(private, quiz_ref)
        same_fields(quiz, {'next_call_number': 6, 'function': 'quiz', 'total_api_calls': 7,
                          'material_sha256': h.MATERIAL_SHA256}, 'predecessor')
        if quiz.get('prior_claims') != {k: v for k, v in claims.items() if k != 'api-call-06.claim'}:
            raise PilotBlocked('predecessor')
        for key in ('summary05_packet_reference', 'summary05_settlement_reference', 'summary05_owner_review_reference', 'retained_source_reference'):
            if packet.get(key) != quiz.get(key):
                raise PilotBlocked('predecessor')
        claim, result, transport, expected = settlement(private, packet.get('quiz06_settlement_reference'), 6,
            prior_known=INITIAL_KNOWN, prior_claims=claims, packet_ref=quiz_ref)
        quiz_config = replace(p.Configuration(**quiz['configuration']), enabled=True)
        if (claim.get('body_sha256') != quiz['request_reference']['sha256']
                or claim.get('schema_sha256') != quiz['schema_sha256']
                or claim.get('configuration_sha256') != quiz_config.fingerprint):
            raise PilotBlocked('predecessor')
        owner_review(private, packet.get('quiz06_owner_review_reference'), function='quiz',
            artifact_hash=h.referenced_json(private, packet['quiz06_settlement_reference'])['result_reference']['sha256'])
    ledgers = packet.get('ledger_inventory')
    if type(ledgers) is not dict or len(ledgers) != 1 or ledgers != h.inventory(root):
        raise PilotBlocked('account-reconciliation')
    for path in ledgers:
        if strict_json(h.read_private(root / path)) != expected:
            raise PilotBlocked('account-reconciliation')
    if expected['known'] + (call_limit(packet) - number + 1) * CONDITIONAL_SEED > CEILING:
        raise PilotBlocked('cost-limit')
    if packet.get('implementation_hashes') != implementation_hashes(root):
        raise PilotBlocked('implementation-review')
    review = h.referenced_json(private, packet.get('implementation_review'))
    same_fields(review, {'status': 'pass', 'scope': 'single-practice-continuation',
        'prepared_fields_sha256': review_binding(packet)}, 'implementation-review')
    if type(review.get('reviewer')) is not str or not review['reviewer'].strip():
        raise PilotBlocked('implementation-review')
    h.verify_runtime(root)
    h.credential_continuity(root / '.env', private / 'api-call-01.claim', packet.get('credential_continuity'))
    return expected


def load_authority(path, *, material, root=ROOT, private=PRIVATE):
    h.private_path(private, directory=True)
    raw = h.read_private(path)
    packet = strict_json(raw)
    number = packet.get('next_call_number') if type(packet) is dict else None
    if type(number) is not int or (number not in FUNCTIONS and not flashcard_control(packet)):
        raise PilotBlocked('practice-authority')
    same_fields(packet, {'status': 'prepared-not-execution-authorised', 'execution_authorized': False,
        'function': expected_function(packet), 'max_new_calls': 1, 'total_api_calls': call_limit(packet),
        'calls_used_before': number - 1, 'calls_remaining_before': call_limit(packet) - number + 1,
        'language': 'nb', 'detail': 'brief', 'material_sha256': h.MATERIAL_SHA256,
        'approval_sha256': approval_revision(packet), 'pilot_ceiling_nanodollars': CEILING,
        'reservation_nanodollars': CONDITIONAL_SEED, 'no_automatic_retries': True}, 'practice-authority')
    approval_path = root / CARDS_APPROVAL_RELATIVE if flashcard_control(packet) else root / RETRY_APPROVAL_RELATIVE if quiz_retry(packet) else APPROVAL
    if h.approval_digest(approval_path.read_bytes()) != approval_revision(packet):
        raise PilotBlocked('approval')
    if material is None or Path(material).name != 'T1-live-pilot.pdf' or p.digest(h.read_private(material)) != h.MATERIAL_SHA256:
        raise PilotBlocked('material')
    config = p.Configuration(**packet['configuration'])
    if (config.enabled or config.synthetic or config.model != p.Configuration().model
            or config.upstream != 'google-vertex/global' or config.service != p.Configuration().service
            or config.fingerprint != packet.get('configuration_sha256')
            or config.revision != approval_revision(packet) or config.parameter_revision != packet.get('schema_sha256')
            or config.account_revision != packet[account_reference_name(packet)]['sha256']
            or config.policy_revision != p.digest(h.read_private(private / 'owner-policy-confirmation.json'))):
        raise PilotBlocked('configuration')
    facts = checked_facts(packet, private)
    private_reference(private, packet.get('request_reference'))
    check_state(packet, root=root, private=private)
    return packet, p.digest(raw), replace(config, enabled=True), tuple(facts)


def estimate(plan, config, facts, snapshot, revision=APPROVAL_SHA256):
    return replace(h.estimated_evidence(plan, config, facts, snapshot), revision=revision,
                   count=p.estimated_count(plan, config, revision))


def check_plan(plan, config, packet):
    disabled = replace(config, enabled=False)
    prepared = replace(plan, configuration_sha256=disabled.fingerprint)
    if (plan.function != expected_function(packet) or plan.language != 'nb' or plan.detail is not None
            or p.digest(plan.body) != packet['request_reference']['sha256']
            or plan.schema_sha256 != packet.get('schema_sha256')
            or asdict(p.estimated_count(prepared, disabled, approval_revision(packet))) != packet.get('estimated_count')):
        raise PilotBlocked('prepared-request')


def bind_seed(scope, packet, private, *, file_name='Uploaded PDF'):
    h.check_retained_source(scope, private, packet)
    candidate, approved = seed_evidence(packet, private)
    accepted = accept_summary(candidate, scope, file_name=file_name, language='nb', detail='brief')
    current = accepted.model_dump(mode='json')
    # Identity changes with the new source session; content must remain identical.
    if accepted.document_id != source_document_id(scope) or {k: v for k, v in current.items() if k != 'documentId'} != {k: v for k, v in approved.items() if k != 'documentId'}:
        raise PilotBlocked('summary-seed')
    if packet['next_call_number'] == 7 and not quiz_retry(packet):
        _, quiz_result, transport, _ = settlement(private, packet['quiz06_settlement_reference'], 6,
            prior_known=INITIAL_KNOWN, prior_claims=packet['prior_claims'], packet_ref=packet['quiz06_packet_reference'])
        try:
            quiz = accept_quiz(decoded(transport['candidate_typed']), scope, file_name=file_name, language='nb')
        except ValueError:
            raise PilotBlocked('quiz-seed') from None
        actual = quiz.model_dump(mode='json')
        approved_quiz = quiz_result['accepted']
        if (quiz.document_id != source_document_id(scope)
                or {k: v for k, v in actual.items() if k != 'documentId'} != {k: v for k, v in approved_quiz.items() if k != 'documentId'}):
            raise PilotBlocked('quiz-seed')
    return accepted


async def prepare(material, private, packet, config, facts):
    """Normal source preparation, with disabled generation and no ledger handle."""
    store = SessionStore(pdf_scratch=private / 'scratch', generation_service=Service(configuration=replace(config, enabled=False)))
    await store.start()
    try:
        raw = h.read_private(material)
        if p.digest(raw) != h.MATERIAL_SHA256:
            raise PilotBlocked('material')
        ticket = await store.register_preparation(PreparationRegistration(sourceSha256=h.MATERIAL_SHA256,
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
        await store.read(ticket.session_handle)
        workspace.summary = bind_seed(workspace.preparation.scope, packet, private)
        now = time.monotonic()
        plan = p.build(workspace.preparation.scope, packet['function'], 'nb', 'brief', config, admitted_at=now, deadline=now + 120)
        check_plan(plan, config, packet)
        snapshot = strict_json(h.read_private(ROOT / next(iter(packet['ledger_inventory']))))
        outcome = p.check(plan, config, estimate(plan, config, facts, snapshot, approval_revision(packet)), now=time.monotonic())
        if outcome.code != 'eligible' or outcome.bound != packet.get('conservative_bound_nanodollars'):
            raise PilotBlocked('preflight')
        return store, ticket, workspace
    except BaseException:
        await store.shutdown()
        raise


def require_approval(path, packet_hash, packet, config):
    if path is None:
        raise PilotBlocked('execution-approval-required')
    raw = h.read_private(path)
    value = strict_json(raw)
    same_fields(value, {'execution_authorized': True, 'prepared_binding_sha256': packet_hash,
        'configuration_sha256': config.fingerprint, 'call_number': packet['next_call_number'],
        'function': packet['function'], 'max_new_calls': 1, 'current_acknowledgement': True}, 'execution-approval-required')
    if type(value.get('owner')) is not str or not value['owner'].strip():
        raise PilotBlocked('execution-approval-required')
    return p.digest(raw)


class ClaimedAdapter:
    def __init__(self, adapter, private, packet, packet_hash, approval_hash, run_id):
        self.adapter, self.private, self.packet = adapter, private, packet
        self.packet_hash, self.approval_hash, self.run_id = packet_hash, approval_hash, run_id
        self.used = False

    def available(self, config):
        return self.adapter.available(config)

    async def dispatch(self, plan, config, receipt, *, clock=time.monotonic):
        try:
            if self.used or clock() >= plan.deadline:
                raise PilotBlocked('existing-claim')
            check_plan(plan, config, self.packet)
            binding = {'call_number': self.packet['next_call_number'], 'function': plan.function,
                'run_id': self.run_id, 'approval_sha256': self.packet_hash,
                'execution_approval_sha256': self.approval_hash, 'body_sha256': p.digest(plan.body),
                'schema_sha256': plan.schema_sha256, 'configuration_sha256': config.fingerprint,
                'estimate': asdict(p.estimated_count(plan, config, approval_revision(self.packet)))}
            h.record(self.private, f"api-call-{self.packet['next_call_number']:02}.claim", binding)
            self.used = True
            h.record(self.private, f'{self.run_id}-{plan.function}-request.json', {'binding': binding, 'body': json.loads(plan.body)})
        except (OSError, ValueError):
            raise GenerationFailure('setup-required') from None
        candidate = None
        self.adapter._response_evidence_sink = lambda status, raw: h.record(self.private,
            f'{self.run_id}-{plan.function}-response.json', {'status': status, 'body_redacted_base64': base64.b64encode(raw).decode('ascii')})
        try:
            candidate = await self.adapter.dispatch(plan, config, receipt, clock=clock)
            return candidate
        finally:
            h.record(self.private, f'{self.run_id}-{plan.function}-transport.json', {'sent': receipt.sent,
                'actual_nanodollars': receipt.actual, 'candidate_typed': h.evidence_value(h.redact_value(candidate, self.adapter))})


async def run_one(store, ticket, workspace, private, run_id, function):
    if function not in ('quiz', 'flashcards') or workspace.summary is None:
        raise PilotBlocked('practice-function')
    intent = GenerationIntent(sourceAttemptId=ticket.attempt_id, intentId=workspace.generation_intents[function])
    started = await store.start_generation(ticket.session_handle, function, intent)
    if getattr(started, 'status', None) != 'loading':
        raise PilotBlocked('generation-admission')
    await workspace.tasks[started.attempt_id]
    await asyncio.sleep(0)
    state = getattr(workspace, 'quiz_attempt' if function == 'quiz' else 'flashcard_attempt')
    accepted = getattr(workspace, function)
    snapshot = store._generation_service.budget.snapshot
    artifact = {'run_id': run_id, 'function': function, 'state': state.model_dump(mode='json'),
        'accounting': snapshot, 'accepted': accepted.model_dump(mode='json') if accepted else None}
    artifact_hash = h.record(private, f'{run_id}-{function}-result.json', artifact)
    transport_path = private / f'{run_id}-{function}-transport.json'
    candidate = None
    shape = 'no-dispatch-evidence'
    if transport_path.exists():
        transport = strict_json(h.read_private(transport_path))
        candidate = decoded(transport['candidate_typed'])
        shape = 'invalid'
    items = 'questions' if function == 'quiz' else 'cards'
    prefix = 'question-' if function == 'quiz' else 'card-'
    values = candidate.get(items) if type(candidate) is dict else None
    initial = None
    if type(values) is list:
        shape = 'array'
        initial = [prefix + str(i + 1) for i in range(len(values))]
    retained = [item['id'] for item in artifact['accepted'][items]] if accepted else []
    h.record(private, f'{run_id}-{function}-subset.json', {'initial_shape': shape,
        'initial_ids': initial, 'retained_ids': retained,
        'omitted_ids': [item for item in initial if item not in retained] if initial is not None else None,
        'refilled': False, 'quality_review': 'pending-human', 'formal_core_point_coverage': 'not-established'})
    if snapshot['held'] or store._generation_service.accounting_blocked:
        raise PilotBlocked('accounting-unresolved')
    if state.status != 'accepted' or accepted is None:
        raise PilotBlocked('generation-rejected')
    return {'status': 'awaiting-human-quiz-review' if function == 'quiz' else 'awaiting-human-card-review',
        'generation_calls': 1, 'function': function, 'run_id': run_id, 'artifact_sha256': artifact_hash,
        'accounting': snapshot, 'automatic_next_call': False, 'pilot_complete': False,
        'built_app_practice_ux': 'not-established', 'protocol_freeze': False}


async def execute(material, private, packet_path, packet, packet_hash, config, facts, approval):
    approval_hash = require_approval(approval, packet_hash, packet, config)
    check_state(packet, root=ROOT, private=private)
    store = budget = None
    owner = private / 'pilot.owner'
    acquired = False
    run_id = f't1-practice-{time.time_ns()}'
    try:
        os.mkdir(owner, 0o700)
        acquired = True
        dirfd = os.open(private, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(dirfd)
        finally:
            os.close(dirfd)
        store, ticket, workspace = await prepare(material, private, packet, config, facts)
        # Repeat all current bindings just before backend credential loading.
        if p.digest(h.read_private(packet_path)) != packet_hash or p.digest(h.read_private(material)) != h.MATERIAL_SHA256:
            raise PilotBlocked('practice-authority')
        snapshot = check_state(packet, root=ROOT, private=private)
        if require_approval(approval, packet_hash, packet, config) != approval_hash:
            raise PilotBlocked('execution-approval-required')
        workspace.summary = bind_seed(workspace.preparation.scope, packet, private)
        check_exclusions(packet, private, material, packet_path, approval)
        budget = Budget((ROOT / next(iter(packet['ledger_inventory']))).parent)
        if budget.snapshot != snapshot:
            raise PilotBlocked('account-reconciliation')
        loaded = service_from_env_file()
        h.credential_continuity(ROOT / '.env', private / 'api-call-01.claim', packet['credential_continuity'])
        loaded.adapter._live_authorized = True
        service = store._generation_service
        service.configuration, service.budget = config, budget
        service.evidence = lambda plan: estimate(plan, config, facts, budget.snapshot, approval_revision(packet))
        service.adapter = ClaimedAdapter(loaded.adapter, private, packet, packet_hash, approval_hash, run_id)
        result = await run_one(store, ticket, workspace, private, run_id, packet['function'])
        h.record(private, f'{run_id}-completion.json', result)
        return result
    except BaseException as error:
        if acquired:
            h.record(private, f'{run_id}-stopped.json', {'status': 'stopped', 'retry': 'forbidden',
                'reason': error.args[0] if type(error) is PilotBlocked else 'operator-failure',
                'accounting': budget.snapshot if budget else None})
        raise
    finally:
        if store is not None:
            await store.shutdown()
        if budget is not None:
            budget.close()
        if acquired:
            os.rmdir(owner)



def check_exclusions(packet, private, material, packet_path, approval):
    for path in (private, material, ROOT / '.env', packet_path, approval,
                 *(ROOT / name for name in packet['ledger_inventory'])):
        if subprocess.run(['git', 'check-ignore', '-q', str(path)], cwd=ROOT,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode != 0:
            raise PilotBlocked('private-exclusion')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet', type=Path)
    parser.add_argument('--material', type=Path)
    parser.add_argument('--live-approved', action='store_true')
    parser.add_argument('--execution-approval', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.packet is None and not args.live_approved:
            print(json.dumps({'status': 'offline', 'generation_calls': 0, 'live_enabled': False}))
            return 0
        if args.packet is None:
            raise PilotBlocked('practice-authority')
        packet, digest, config, facts = load_authority(args.packet, material=args.material, root=ROOT, private=PRIVATE)
        if not args.live_approved:
            async def dry():
                store, _, _ = await prepare(args.material, PRIVATE, packet, config, facts)
                await store.shutdown()
            asyncio.run(dry())
            print(json.dumps({'status': 'prepared-not-execution-authorised', 'generation_calls': 0, 'live_enabled': False}))
            return 0
        require_approval(args.execution_approval, digest, packet, config)
        check_exclusions(packet, PRIVATE, args.material, args.packet, args.execution_approval)
        result = asyncio.run(execute(args.material, PRIVATE, args.packet, packet, digest, config, facts, args.execution_approval))
        print(json.dumps(result))
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print(json.dumps({'status': 'blocked-or-stopped', 'reason': error.args[0] if type(error) is PilotBlocked else 'operator-failure',
                          'retry': 'forbidden-with-existing-claim', 'generation_calls': 'inspect-private-claims'}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
