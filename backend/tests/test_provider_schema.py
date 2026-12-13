"""Offline wire compatibility and retained strict contract regressions."""
from copy import deepcopy
import json

import pytest
from pydantic import ValidationError

from backend.app.preflight import _vertex_schema, _provider_schema, canonical, digest
from backend.app.contracts import SummaryCandidate, QuizCandidate, FlashcardCandidate
from backend.tests.test_generation import candidate, no_network
from backend.tests.test_preflight import plan


# Reviewed complete projections, also checked by the independent official SDK
# diagnostic. Summary intentionally omits only array maxima. Other changes
# to nested constraints change these hashes; never recompute
# the expectation dynamically from the converter being tested.
WIRE_HASHES = {
    'summary': 'e58084b697a5ba296c53965aa533568789b4cc1b5207697e9b4d523fb83a2d15',
    'quiz': 'eaf5939a4f23e1e539487f082030e3c6e6caa38fd1b99a4a70b39799ac236824',
    'flashcards': '590a61d42ec3ad0c1adfd25138e5caa710eb0254a511832e246deef746f46030',
}


@pytest.mark.parametrize('function', ['summary', 'quiz', 'flashcards'])
def test_complete_request_projection_preserves_all_reviewed_nested_constraints(function):
    request = plan(function=function)
    wire = json.loads(request.body)['response_format']['json_schema']['schema']
    assert digest(canonical(wire)) == WIRE_HASHES[function] == request.schema_sha256


def nodes(schema):
    yield schema
    for value in schema.get('properties', {}).values():
        yield from nodes(value)
    if isinstance(schema.get('items'), dict):
        yield from nodes(schema['items'])
    for value in schema.get('anyOf', []):
        yield from nodes(value)


def test_only_summary_wire_omits_exactly_seven_array_maxima():
    original = SummaryCandidate.model_json_schema()
    equivalent = _vertex_schema(original)
    expected = deepcopy(equivalent)
    arrays = [node for node in nodes(expected) if node.get('type') == 'array']
    assert len(arrays) == 7
    assert sorted(node.pop('maxItems') for node in arrays) == [8, 8, 20, 24, 24, 24, 60]
    actual = json.loads(plan().body)['response_format']['json_schema']['schema']
    assert actual == expected == _provider_schema('summary')
    assert all('maxItems' not in node for node in nodes(actual))
    assert SummaryCandidate.model_json_schema() == original
    for function, model in [('quiz', QuizCandidate), ('flashcards', FlashcardCandidate)]:
        assert _provider_schema(function) == _vertex_schema(model.model_json_schema())


@pytest.mark.parametrize('function,expected', [
    ('summary', 'a7a91caf8107f79a8eaf39dd6ba90703ec36f93de9251eb5816fdea52bbdd8cf'),
    ('quiz', 'b3c762c0dd2f35aa5131740b907b988915f97b782e870539eea64269238fd1e0'),
    ('flashcards', '3d969b4ea97f82ab01fb2611a674d68b9ae4e68dacaae6541e822df6607b7461'),
])
def test_complete_requests_keep_reviewed_prompts_and_envelope(function, expected):
    # Summary explicitly requires verbatim quotes. Quiz/cards retain their prior
    # complete bytes; all three guard schema, roles, source framing and cost knobs.
    assert digest(plan(function=function).body) == expected


def test_summary_prompt_defines_literal_contiguous_quotes_and_omission_rules():
    system = json.loads(plan().body)['messages'][0]['content']
    rules = ('copy one contiguous substring verbatim', 'single eligibleSpans[].text',
             'stated physicalPage', 'Preserve the original characters',
             'insert ellipses or join separate passages', 'use separate references',
             'at most eight references', 'omit the unsupported claim')
    assert all(rule in system for rule in rules)
    for function in ('quiz', 'flashcards'):
        assert 'copy one contiguous substring verbatim' not in json.loads(plan(function=function).body)['messages'][0]['content']


@pytest.mark.parametrize('model', [SummaryCandidate, QuizCandidate, FlashcardCandidate])
def test_all_contracts_keep_shapes_bounds_and_source_fields(model):
    original = model.model_json_schema()
    before = deepcopy(original)
    wire = _vertex_schema(original)
    assert original == before
    assert set(wire['properties']) == set(original['properties'])
    assert wire['required'] == original['required']
    for node in nodes(wire):
        assert not set(node) & {'$defs', '$ref', 'oneOf', 'discriminator', 'const'}
        if node.get('type') == 'object':
            assert node['additionalProperties'] is False
            assert set(node['required']) == set(node['properties'])
        if 'enum' in node:
            assert node['enum'] and all(type(value) is str and value for value in node['enum'])
        if 'references' in node.get('properties', {}):
            refs = node['properties']['references']
            assert refs['minItems'] == 1 and refs['maxItems'] == 8
            assert set(refs['items']['properties']) == {'physicalPage', 'excerpt'}
            assert refs['items']['properties']['physicalPage']['minimum'] == 1
            assert refs['items']['properties']['physicalPage']['maximum'] == 500
    if model is not SummaryCandidate:
        assert wire['properties']['version']['minimum'] == wire['properties']['version']['maximum'] == 1
        items = wire['properties']['cards' if model is FlashcardCandidate else 'questions']
        assert items['minItems'] == 1 and items['maxItems'] == 10
    if model is QuizCandidate:
        options = wire['properties']['questions']['items']['properties']['options']
        assert options['minItems'] == options['maxItems'] == 4
        assert options['items']['pattern'] == r'\S'


def test_summary_union_is_exactly_disjoint_and_heading_levels_remain_two_or_three():
    wire = _vertex_schema(SummaryCandidate.model_json_schema())
    blocks = wire['properties']['blocks']
    assert blocks['minItems'] == 1 and blocks['maxItems'] == 60
    branches = blocks['items']['anyOf']
    assert [branch['properties']['type']['enum'] for branch in branches] == [['heading'], ['prose'], ['list']]
    assert all('type' in branch['required'] for branch in branches)
    level = branches[0]['properties']['level']
    assert level['type'] == 'integer' and level['minimum'] == 2 and level['maximum'] == 3
    assert branches[1]['properties']['content']['maxItems'] == 24
    assert branches[1]['properties']['content']['items']['properties']['text']['maxLength'] == 12000
    assert branches[2]['properties']['items']['minItems'] == 1
    assert branches[2]['properties']['items']['maxItems'] == 20


@pytest.mark.parametrize('bad', [
    {'type': 'integer', 'enum': [2, 4]},
    {'type': 'integer', 'enum': [True, False]},
    {'type': 'string', 'enum': ['']},
    {'type': 'string', 'enum': 'ab'},
    {'type': 'integer', 'enum': ['one']},
    {'type': 'string', 'const': 'a', 'enum': 'ab'},
    {'type': 'integer', 'const': 1, 'minimum': 2},
    {'type': 'string', 'const': 'x', 'enum': ['y']},
    {'type': 'boolean', 'const': True},
    {'allOf': [{'type': 'string'}]},
    {'$ref': '#/$defs/missing'},
    {'$ref': '#/$defs/A', '$defs': {'A': {'type': 'string'}}},
    {'$defs': {'A': {'$ref': '#/$defs/A'}}, 'properties': {'a': {'$ref': '#/$defs/A'}}},
    {'oneOf': [{'type': 'string'}, {'type': 'string'}]},
])
def test_unsupported_or_inequivalent_forms_fail_closed(bad):
    with pytest.raises(ValueError, match='Unsupported provider schema'):
        _vertex_schema(bad)


def test_overlapping_discriminated_branches_are_not_relaxed_to_anyof():
    schema = SummaryCandidate.model_json_schema()
    schema['$defs']['CandidateProse']['properties']['type']['const'] = 'heading'
    with pytest.raises(ValueError):
        _vertex_schema(schema)


def test_discriminator_without_object_type_does_not_prove_disjointness():
    schema = SummaryCandidate.model_json_schema()
    del schema['$defs']['HeadingBlock']['type']
    del schema['$defs']['CandidateProse']['type']
    with pytest.raises(ValueError):
        _vertex_schema(schema)


@pytest.mark.parametrize('function,model', [('summary', SummaryCandidate), ('quiz', QuizCandidate), ('flashcards', FlashcardCandidate)])
def test_canonical_models_still_reject_extra_fields_and_wrong_shape(function, model):
    value = candidate(function)
    assert model.model_validate(value)
    value['unexpected'] = 'must not pass'
    with pytest.raises(ValidationError):
        model.model_validate(value)
    del value['unexpected']
    if function == 'summary':
        value['blocks'][0]['level'] = 4
    else:
        value['version'] = 2
    with pytest.raises(ValidationError):
        model.model_validate(value)
