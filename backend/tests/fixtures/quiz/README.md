# Owned Quiz fixtures

These synthetic prompts/options/explanations and three physical slots are owned
validation fixtures, never approved demo material or factual acceptance evidence.
`candidate.json` has three valid questions: normalized original highlight, eligible
text beside exclusions, and a two-reference item. `snapshot.json` also includes an
ineligible metadata slot. Tests explicitly mutate these labelled records to exercise
whole-shape rejection, source filtering/rollback, bounds and inert content. A located
false answer deliberately demonstrates that location is not factual correctness.
Production original-PDF/editorial review lives separately in `demo/review/quiz-*.md`.
