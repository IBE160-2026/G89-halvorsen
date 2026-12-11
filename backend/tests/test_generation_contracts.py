"""Execute the frontend's generated-schema boundary with owned metadata only."""
import json
from pathlib import Path
import subprocess

from backend.app.contracts import SessionView, Lease

ROOT = Path(__file__).resolve().parents[2]


def test_generation_intent_dictionary_at_frontend_wire_boundary():
    view = SessionView(documentId='own-pdf-owned', documentInstanceId='a' * 43,
        language='nb', detail='brief', acknowledged=True, lease=Lease(remainingMs=1800000),
        attempt=None, summary=None, quizAttempt=None, quiz=None, flashcardAttempt=None, flashcards=None).model_dump()
    code = r'''
import { readFileSync } from 'node:fs';
import { stripTypeScriptTypes } from 'node:module';
import { runInNewContext } from 'node:vm';
import assert from 'node:assert/strict';
const schema = JSON.parse(readFileSync('frontend/src/api/schema.json', 'utf8'));
const source = readFileSync('frontend/src/api/validate.ts', 'utf8')
  .replace("import schema from './schema.json'", '')
  .replace('export function validContract', 'function validContract');
const context = { schema };
runInNewContext(stripTypeScriptTypes(source), context);
const view = JSON.parse(process.argv[1]);
assert.equal(context.validContract(view, 'SessionView'), true); // saved empty map
view.generationIntents = { summary: 'b'.repeat(43), quiz: 'c'.repeat(43), flashcards: 'd'.repeat(43) };
assert.equal(context.validContract(view, 'SessionView'), true);
for (const invalid of [{ unknown: 'a'.repeat(43) }, { summary: 'short' }, { summary: 42 }, { summary: null }]) {
  view.generationIntents = invalid;
  assert.equal(context.validContract(view, 'SessionView'), false);
}
'''
    result = subprocess.run(['node', '--input-type=module', '-e', code, json.dumps(view)],
                            cwd=ROOT, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr


def test_shared_saved_browser_fixtures_match_generated_wire_schema():
    code = r'''
import { readFileSync } from 'node:fs';
import { stripTypeScriptTypes } from 'node:module';
import { runInNewContext } from 'node:vm';
import assert from 'node:assert/strict';
const schema = JSON.parse(readFileSync('frontend/src/api/schema.json', 'utf8'));
const validator = readFileSync('frontend/src/api/validate.ts', 'utf8')
  .replace("import schema from './schema.json'", '')
  .replace('export function validContract', 'function validContract');
const fixtures = readFileSync('frontend/tests/fixtures/study/synthetic.ts', 'utf8')
  .replace(/^import type .*$/m, '').replaceAll('export ', '');
const context = { schema, assert };
runInNewContext(stripTypeScriptTypes(validator + '\n' + fixtures + `
assert.equal(validContract(session(), 'SessionView'), true);
for (const status of ['loading', 'accepted', 'rejected']) {
  const view = session({ attempt: { id: attempt, status }, summary: status === 'accepted' ? summary() : null });
  assert.equal(view.attempt.code, null);
  assert.equal(validContract({status:'active', session:view}, 'ReadSessionOutcome'), true);
}
const quiz = {version:1, id:'fixture-quiz', documentId:'strategisk-ledelse-v2', language:'en', actualCount:1,
  questions:[{id:'question-1', question:'Question?', options:['One','Two','Three','Four'], correctOptionIndex:0,
    explanation:'Explanation.', sourceIds:['synthetic-source']}], sources:summary().sources, notices:summary().notices};
const cards = {version:1, id:'fixture-cards', documentId:'strategisk-ledelse-v2', language:'en', actualCount:1,
  cards:[{id:'card-1', front:'Question?', answer:{text:'Answer.', sourceIds:['synthetic-source']}}],
  sources:summary().sources, notices:summary().notices};
for (const extra of [{quizAttempt:{id:'q'.repeat(43),status:'accepted',code:null},quiz},
                     {flashcardAttempt:{id:'f'.repeat(43),status:'accepted',code:null},flashcards:cards}]) {
  const view=session({attempt:{id:attempt,status:'accepted'},summary:summary(),...extra});
  assert.equal(validContract({status:'active',session:view}, 'ReadSessionOutcome'), true);
}
// Intentional malformed payloads added by individual tests stay malformed.
const malformed={...session(),private:'unexpected'};
assert.equal(validContract(malformed,'SessionView'),false);
`), context);
'''
    result = subprocess.run(['node', '--input-type=module', '-e', code], cwd=ROOT,
                            capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr


def test_existing_routes_delegate_saved_and_bound_intents_without_sockets():
    from fastapi.testclient import TestClient
    from backend.app.contracts import GenerationIntent, SessionFailure
    from backend.app.main import create_app

    class Spy:
        def __init__(self):
            self.calls = []

        async def start(self):
            pass

        async def shutdown(self):
            pass

        async def start_summary(self, handle, *, intent=None):
            return self.called('summary', handle, intent)

        async def start_quiz(self, handle, *, intent=None):
            return self.called('quiz', handle, intent)

        async def start_flashcard(self, handle, *, intent=None):
            return self.called('flashcards', handle, intent)

        def called(self, function, handle, intent):
            self.calls.append((function, handle, intent))
            return SessionFailure(code='invalid-request')

    spy = Spy()
    headers = {'X-Study-Session': 'h' * 43}
    bound = {'sourceAttemptId': 's' * 43, 'intentId': 'i' * 43}
    with TestClient(create_app(session_factory=lambda: spy)) as client:
        for function in ('summary', 'quiz', 'flashcards'):
            path = '/api/study/' + function
            assert client.post(path, headers=headers, json={}).status_code == 200
            assert spy.calls[-1] == (function, 'h' * 43, None)
            assert client.post(path, headers=headers, json=bound).status_code == 200
            assert spy.calls[-1][:2] == (function, 'h' * 43)
            assert type(spy.calls[-1][2]) is GenerationIntent
            assert spy.calls[-1][2].model_dump() == bound
            previous = len(spy.calls)
            for invalid in ({'sourceAttemptId': 's' * 43}, {**bound, 'extra': 'forbidden'},
                            {**bound, 'intentId': 'short'}):
                assert client.post(path, headers=headers, json=invalid).status_code == 422
                assert len(spy.calls) == previous
