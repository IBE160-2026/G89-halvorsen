"""Offline draft-package integrity; no app imports, services or private inputs.

Run from the repository root: python3 evaluation/epic-4/check_integrity.py
"""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
folder=root/'evaluation/epic-4'
data=json.loads((folder/'cases.json').read_text())
cases=data['cases']
expected={(s,f,l,d) for f in ('summary','flashcards','quiz') for s in ('T1','T2','T3') for l in ('nb','en') for d in (('brief','detailed') if f=='summary' else (None,))}
actual={(c['source_id'],c['function'],c['language'],c['detail']) for c in cases}
assert len(cases)==24 and actual==expected
assert len({c['id'] for c in cases})==len({c['session_id'] for c in cases})==24
assert [sum(c['function']==f for c in cases) for f in ('summary','flashcards','quiz')]==[12,6,6]
assert data['settings']==dict(max_tokens=8192,project_lifetime_limit_usd=5,provider_lifetime_limit_usd=5,conditional_reservation_usd='0.35',reset_allowed=False)
assert data['execution_authorized'] is False and data['automatic_batch'] is False and data['pilot_is_additional'] is True
for c in cases:
 assert c['status']=='blocked' and c['observed_evidence'] is None
 assert all(c[k] is None for k in ('source_revision','source_sha256','source_map_revision','settings_revision','configuration_revision','protocol_revision'))
 assert c['prerequisite_summary_detail']==(None if c['function']=='summary' else 'brief')
 assert c['timing']['manual_task_revision'] is c['timing']['app_task_revision'] is c['timing']['target'] is None
 assert set(c['gates'])=={'E-LOCAL','E-API','E-POLICY','E-REQUEST','E-BUDGET','E-NATIVE','E-ACK','E-RETAIN','E-PILOT','E-MAPS','E-FREEZE'}
 assert {'pilot-not-performed','protocol-not-frozen'} <= set(c['blockers'])
 assert c['approval']==dict(scope='full-evaluation',case_id=c['id'],evidence_id=None)
 assert all(c[k] is None for k in ('upload_evidence_id','acknowledgement_evidence_id','accepted_snapshot_evidence_id'))
 expected_attempts=([(c['id']+'-prerequisite-summary-initial','summary')] if c['function']!='summary' else [])+[(c['id']+'-initial',c['function'])]
 assert [(a['id'],a['function']) for a in c['initial_attempts']]==expected_attempts
 assert all(a[k] is None for a in c['initial_attempts'] for k in ('approval_evidence_id','transfer_gate_evidence_id','verified_cost_bound_usd'))
assert sum(len(c['initial_attempts']) for c in cases)==36
assert len({a['id'] for c in cases for a in c['initial_attempts']})==36
def validate_link(file, target):
 if re.match(r'\w+://|mailto:',target): return False
 path,_,anchor=target.partition('#')
 dest=(file.parent/path).resolve() if path else file
 assert dest.exists(),(file,target)
 if anchor and dest.suffix=='.md':
  headings=[]
  for h in re.findall(r'^#{1,6}\s+(.+)$',dest.read_text(),re.M):
   headings.append(re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-'))
  assert anchor in headings,(file,target,headings)
 return True

files=[*folder.glob('*.md'), root/'README.md']
links=0
for file in files:
 for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',file.read_text()):
  links+=validate_link(file,target)
for c in cases:
 assert validate_link(folder/'cases.json',c['timing']['plan'])
print('PASS: 24 unique separate sessions; exact 12+6+6 combinations/settings; all required bindings unresolved, gates/blockers retained.')
print(f'PASS: {links} local Markdown links plus 24 JSON timing links (including anchors); 36 unresolved scoped initial attempts; no application imports/network/private reads.')
