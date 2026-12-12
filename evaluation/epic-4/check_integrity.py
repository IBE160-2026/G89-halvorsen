"""Offline draft-package integrity; no app imports, services or private inputs.

Run from the repository root: python3 evaluation/epic-4/check_integrity.py
"""
import json, re

# Legacy validation uses assertions; never permit optimized execution to claim PASS.
if not __debug__:
 raise RuntimeError('Integrity checking requires assertions; python -O is unsupported')

from pathlib import Path
root=Path(__file__).resolve().parents[2]
folder=root/'evaluation/epic-4'
def reject_duplicate_keys(pairs):
 result = {}
 for key, value in pairs:
  if key in result:
   raise ValueError(f'duplicate JSON key: {key}')
  result[key] = value
 return result


def load_json(path):
 return json.loads(path.read_text(), object_pairs_hook=reject_duplicate_keys)


def validate_manifest(data):
 cases=data['cases']
 expected={(s,f,l,d) for f in ('summary','flashcards','quiz') for s in ('T1','T2','T3') for l in ('nb','en') for d in (('brief','detailed') if f=='summary' else (None,))}
 actual={(c['source_id'],c['function'],c['language'],c['detail']) for c in cases}
 assert len(cases)==24 and actual==expected
 assert all(c['id']=='-'.join(str(v) for v in (c['source_id'],c['function'],c['language'],c['detail']) if v is not None) and c['session_id']=='new-'+c['id'] for c in cases)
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
 return cases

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


# This is the preparatory contract only. Real evidence requires a separately
# reviewed contract revision after the pilot, freeze and execution authority.
NULL_FIELDS = {
 'revisions': 'output source source_map model endpoint prompt schema parser configuration protocol environment',
 'evidence': 'output first_outcome upload acknowledgement accepted_snapshot approval quality functional_regressions defects corrections retests retention',
 'observations': 'first_outcome phases readable_content omissions stop_notices functional_regressions platform accessibility uj1',
 'summary': 'covered_core missing_core core_numerator core_denominator covered_additional missing_additional additional_numerator additional_denominator every_factual_claim language readability organisation relevance repetition detail locations_checked locations_total all_locations_verified quality',
 'practice': 'original_count usable_count omitted_count rejected_count notices original_order response_revision position_mapping sample_ids sample_rule correctness_numerator correctness_denominator support_numerator support_denominator joint_numerator joint_denominator item_judgements locations_checked locations_total all_locations_verified quality',
}
SM6_FIELDS = 'manual_task_revision app_task_revision target_revision target_metric units formula direction target_value baseline denominator aggregation failure_interruption_unmatched_rule prerequisite_allocation_rule'
TASK_CONTEXT = 'participant_familiarity prior_exposure order order_rationale environment device platform setup usefulness usefulness_reason friction deliverable_usable speedup learning_claim'
TIMING_FIELDS = 'duration_units start stop elapsed active reading review corrections failures waiting recovery interruptions completion evidence_id'
TASK_BINDINGS = 'manual_task_revision app_task_revision protocol_revision target_revision duration_units comparison'
ATTEMPT_FIELDS = 'first_output first_outcome output_revision evidence_id defects approval_evidence_id transfer_gate_evidence_id verified_cost_bound_usd actual_charge_usd held_amount_usd'
LINK_FIELDS = 'id session_id function source_id language detail prerequisite_summary_detail'.split()


def null_record(value, fields):
 assert isinstance(value, dict) and set(value)==set(fields.split()), 'unexpected/missing observation fields'
 assert all(v is None for v in value.values()), 'preparation cannot contain observations/scores/evidence'


def validate_full_evaluation(results, manifest):
 """Validate public metadata only; no application imports or execution authority."""
 cases=validate_manifest(manifest)
 assert set(results)==set('schema_version scope status execution_authorized manifest manifest_revision protocol report settings prerequisites pilot_snapshot full_evaluation_cost sm6 cases attempts'.split())
 assert results['schema_version']=='1.1'
 assert results['scope']=='local-preparation-only' and results['status']=='blocked'
 assert results['execution_authorized'] is False
 assert results['manifest']=='cases.json' and results['manifest_revision']==manifest['manifest_revision']
 assert results['protocol']=='protocol.md' and results['report']=='full-evaluation.md'
 assert results['settings']==manifest['settings']
 assert results['prerequisites']==dict(story_4_8='incomplete',pilot='incomplete',protocol_freeze='blocked',full_case_authority='unresolved')
 assert results['pilot_snapshot']==dict(calls_used_last_reported=2,calls_remaining_last_reported=2,hold_usd='0.35',actual_cost_usd=None,current_allowance_usd=None,remote_result='HTTP400 INVALID_ARGUMENT',remote_acceptance='unverified',last_report_date='2026-12-12',source_evidence_ref='readiness.md#current-result--12-december-2026',source_revision='3fad71abf9b134317bb10d22ab4cabac9b7b1116',hold_status='historical-last-reported-not-currently-verified')
 null_record(results['full_evaluation_cost'], 'verified_maximum_usd actual_usd current_allowance_usd')
 sm6=results['sm6']
 assert sm6['status']=='blocked'
 null_record({k:v for k,v in sm6.items() if k!='status'}, SM6_FIELDS)
 rows=results['cases']
 assert len(rows)==24 and len({r['id'] for r in rows})==24
 assert {r['id'] for r in rows}=={c['id'] for c in cases}
 by_id={c['id']:c for c in cases}
 for r in rows:
  assert set(r)==set(LINK_FIELDS)|set(NULL_FIELDS)|set('status execution_authorized blockers owner next_action initial_attempt_ids defects sm6'.split())
  c=by_id[r['id']]
  assert all(r[k]==c[k] for k in LINK_FIELDS), 'altered case settings/linkage'
  assert r['status']=='blocked' and r['execution_authorized'] is False
  assert r['blockers']==['incomplete-story-4-8','full-case-authority-unresolved','protocol-not-frozen']
  assert isinstance(r['owner'],str) and r['owner'].strip()
  assert isinstance(r['next_action'],str) and r['next_action'].strip()
  assert r['initial_attempt_ids']==[a['id'] for a in c['initial_attempts']]
  assert set(r['sm6'])=={'status','bindings','manual','app','context'}
  assert r['sm6']['status']=='blocked'
  null_record(r['sm6']['bindings'],TASK_BINDINGS)
  null_record(r['sm6']['context'],TASK_CONTEXT)
  for mode in ('manual','app'):
   null_record(r['sm6'][mode],TIMING_FIELDS)
  assert r['defects'] is None
  for section, fields in NULL_FIELDS.items():
   null_record(r[section],fields)


 # The manifest and per-case ID lists remain authoritative; this adds no attempts.
 expected_attempts={a['id']:(c,a) for c in cases for a in c['initial_attempts']}
 assert set(results['attempts'])==set(expected_attempts)
 for attempt_id, record in results['attempts'].items():
  c,a=expected_attempts[attempt_id]
  assert set(record)==set('case_id function role status execution_authorized'.split())|set(ATTEMPT_FIELDS.split())
  assert record['case_id']==c['id'] and record['function']==a['function']
  assert record['role']==('target' if attempt_id==c['id']+'-initial' else 'prerequisite')
  assert record['status']=='blocked' and record['execution_authorized'] is False
  null_record({k:record[k] for k in ATTEMPT_FIELDS.split()},ATTEMPT_FIELDS)


REPORT_NOTICES = (
 'Story 4.8 is incomplete; actual cost/current allowance are unverified; full-evaluation execution is unauthorised; protocol is not frozen.',
 'Historical pilot snapshot: last reported 2026-12-12',
 'source revision `3fad71abf9b134317bb10d22ab4cabac9b7b1116`.',
 'The US$0.35 hold is historical last-reported evidence, not a freshness assertion.',
)


def report_table(report, heading, header):
 """Parse every row of the one table in a named section, without ID filtering."""
 marker='## '+heading
 assert report.splitlines().count(marker)==1, 'missing/duplicate report section'
 section=report.split(marker+'\n',1)[1].split('\n## ',1)[0]
 lines=section.splitlines()
 start=next(i for i,line in enumerate(lines) if line.startswith('|'))
 end=start
 while end<len(lines) and lines[end].strip():
  end+=1
 assert not any('|' in line for line in lines[end:]), 'additional report table/row'
 rows=[]
 for line in lines[start:end]:
  assert line.startswith('|') and line.endswith('|'), 'malformed table row'
  cells=[cell.strip() for cell in line[1:-1].split('|')]
  assert len(cells)==len(header), 'wrong table column count'
  rows.append(cells)
 assert rows[0]==header and all(re.fullmatch(r':?-+:?',cell) for cell in rows[1])
 return rows[2:]


def validate_report(report, cases):
 normalized=' '.join(report.split())
 assert all(notice in normalized for notice in REPORT_NOTICES), 'required blocked handoff notice missing'
 rows=report_table(report,'All 24 required cells',['Case ID','Status','Observations/scores/evidence'])
 expected={'`'+c['id']+'`' for c in cases}
 assert len(rows)==24 and {r[0] for r in rows}==expected, 'report matrix differs'
 assert all(status=='blocked' and observations=='null' for _,status,observations in rows)
 blocks=report_table(report,'Seven pending canonical acceptance blocks',['Block','Obligation status','Owner','Action'])
 assert len(blocks)==7 and {r[0] for r in blocks}==set('1234567')
 assert all(status=='pending' and owner and action for _,status,owner,action in blocks)
 inventory=report_table(report,'Initial attempt inventory',['Case','Initial attempt IDs'])
 assert len(inventory)==24 and {r[0] for r in inventory}==expected
 by_id={'`'+c['id']+'`':c for c in cases}
 for case_id, ids in inventory:
  assert ids==', '.join('`'+a['id']+'`' for a in by_id[case_id]['initial_attempts']), 'attempt inventory differs'
 timing=report_table(report,'SM-6 measurement sheet — blocked, separate from quality',['Measurement group','Current value','Owner/action'])
 assert len(timing)==6 and len({r[0] for r in timing})==6
 assert all(group and value in ('null / blocked','null / unverified') and action for group,value,action in timing)


def main():
 data=load_json(folder/'cases.json')
 cases=validate_manifest(data)
 results=load_json(folder/'full-evaluation-results.json')
 validate_full_evaluation(results, data)
 files=[*folder.glob('*.md'), root/'README.md']
 links=0
 for file in files:
  for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',file.read_text()):
   links+=validate_link(file,target)
 for c in cases:
  assert validate_link(folder/'cases.json',c['timing']['plan'])
 for key in ('manifest','protocol','report'):
  assert validate_link(folder/'full-evaluation-results.json',results[key])
 assert validate_link(folder/'full-evaluation-results.json',results['pilot_snapshot']['source_evidence_ref'])
 report=(folder/results['report']).read_text()
 validate_report(report,cases)
 print('PASS: preparatory record integrity only; 24 blocked/unscored/unauthorised cases, exact 12+6+6 settings and 36 unresolved initial attempts.')
 print(f'PASS: {links} local Markdown links, 24 timing links and three result links; no live quality, timing, cost or execution acceptance.')


if __name__ == '__main__':
 main()
