"""Offline final-image probe: synthetic text, temporary numbers, no mounts/network.

Run only after the hash-bound local build. This is delivery evidence, never real
provider/token/cost/quality evidence. No credential is read or supplied.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.docker_demo import docker, local_engine

IMAGE = 'ai-study-buddy-demo:story-4.6'
OPTIONS = ['--pull=never', '--init', '--network=none', '--read-only',
           '--user=10001:10001', '--cap-drop=ALL', '--security-opt=no-new-privileges:true',
           '--pids-limit=64', '--memory=256m',
           '--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777']
PROBE = r'''
import asyncio,json,os,platform,socket,sys,tempfile
from pathlib import Path
from dataclasses import replace
from importlib.metadata import version,PackageNotFoundError
assert os.geteuid()==10001 and platform.system()=='Linux'
assert version('httpx2')=='2.17.0'
try:version('pytest')
except PackageNotFoundError:pass
else:raise AssertionError('Development package in runtime')
def denied(*a,**k):raise AssertionError('Network forbidden')
socket.create_connection=socket.getaddrinfo=denied
socket.socket.connect=socket.socket.connect_ex=denied
from backend.app.sessions import SessionStore
from backend.app.contracts import CreateSessionRequest
async def saved():
    store=SessionStore()
    try:
        made=await store.create(CreateSessionRequest(documentId='strategisk-ledelse-v2',language='en',detail='brief',acknowledged=True))
        start=await store.start_summary(made.session_handle)
        await asyncio.gather(*store._workspaces[made.session_handle].tasks.values())
        assert (await store.read(made.session_handle)).session.summary is not None
        assert not {'backend.app.generation','backend.app.preflight','backend.app.budget','httpx2'} & sys.modules.keys()
    finally:await store.shutdown()
asyncio.run(saved())
import httpx2 as httpx
from backend.app import preflight as p
from backend.app.budget import Budget
from backend.app.generation import Service,HTTPXAdapter
from backend.app.contracts import PreparationRegistration,GenerationIntent
from backend.app.pdf_ipc import PdfResult,PhysicalPage
from backend.app.source_policy import assess_source
config=p.Configuration(revision='fixture',account_revision='fixture',policy_revision='fixture',parameter_revision='fixture',enabled=True,synthetic=True)
def evidence(plan):
    count=p.CountProof(p.digest(plan.body),config.fingerprint,plan.schema_sha256,'fixture',1000,0,'included',2000,8192,10192)
    facts=tuple((n,'confirmed','fixture') for n in sorted(p.FACTS))
    return p.Evidence(config.fingerprint,'fixture',True,facts,count,plan.deadline,input_rate=300_000_000,output_rate=2_500_000_000,reasoning_rate=2_500_000_000,other_charge_bound=0,provider_lifetime_limit=p.PROJECT_ALLOWANCE,provider_known_and_held=0,local_known_and_held=0)
async def check(function,language,detail):
    sent=[]
    refs=[{'physicalPage':1,'excerpt':'Owned original source.'}]
    if function=='summary':
        value={'language':language,'detail':detail,'blocks':[{'type':'heading','level':2,'content':[{'text':'Study','emphasis':'plain'}]},{'type':'prose','content':[{'text':'Learning text.','emphasis':'plain'}],'references':refs}]}
    elif function=='quiz':
        value={'version':1,'language':language,'questions':[{'question':'Question?','options':['A','B','C','D'],'correctOptionIndex':0,'explanation':'Explanation.','references':refs}]}
    else:value={'version':1,'language':language,'cards':[{'front':'Question?','answer':'Answer.','references':refs}]}
    def handler(request):
        sent.append(request.content)
        return httpx.Response(200,stream=httpx.ByteStream(json.dumps({'usage':{'cost':'0.001'},'choices':[{'finish_reason':'stop','message':{'content':json.dumps(value)}}]}).encode()))
    with tempfile.TemporaryDirectory() as temporary:
        directory=Path(temporary)/'numbers';directory.mkdir()
        with Budget(directory,initial_known=0,initial_held=[],verified=True) as budget:
            store=SessionStore(clock=lambda:1,pdf_scratch=Path(temporary)/'scratch',generation_service=Service(config,evidence,budget,HTTPXAdapter(httpx.MockTransport(handler))))
            try:
                reg=await store.register_preparation(PreparationRegistration(sourceSha256='c'*64,language=language,detail=detail,acknowledged=True))
                workspace=store._workspaces[reg.session_handle];prep=workspace.preparation;prep.expiry.cancel()
                prep.scope=(await assess_source(PdfResult(reg.session_handle,reg.attempt_id,(PhysicalPage(1,'Owned original source.'),)))).scope
                prep.state,prep.completed,prep.transport_released='source-ready',True,True
                store._heavy=None
                await store.read(reg.session_handle)
                intent=GenerationIntent(sourceAttemptId=reg.attempt_id,intentId=workspace.generation_intents[function])
                start=await store.start_generation(reg.session_handle,function,intent)
                await asyncio.gather(workspace.tasks[start.attempt_id])
                result=getattr((await store.read(reg.session_handle)).session,function)
                assert result is not None and result.sources[0].segments[0].text=='Owned original source.'
                assert len(sent)==1 and sent[0]==p.build(prep.scope,function,language,detail,config,admitted_at=1,deadline=121).body
                assert (await store.start_generation(reg.session_handle,function,intent)).attempt_id==start.attempt_id and len(sent)==1
                assert budget.snapshot=={'version':1,'known':1_000_000,'held':[]}
                assert store._heavy is None
            finally:await store.shutdown()
async def main():
    for language in ('nb','en'):
        for detail in ('brief','detailed'):await check('summary',language,detail)
        for function in ('quiz','flashcards'):await check(function,language,'brief')
asyncio.run(main())
print(json.dumps({'status':'pass','variants':8,'savedLazyIndependent':True,'replayDispatches':0,'network':'none','realProviderEvidence':False}))
'''


def verify():
    local_engine()
    result = docker('run', '--rm', *OPTIONS, IMAGE, 'python', '-c', PROBE,
                    capture=True, timeout=45)
    print(result.stdout.strip())


if __name__ == '__main__':
    verify()
