"""Local synthetic HTTP/ownership evidence in the reviewed non-root runtime image."""
import json
from pathlib import Path
import secrets
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.docker_demo import docker, local_engine

IMAGE = "ai-study-buddy-demo:story-4.3"
OPTIONS = ["--pull=never", "--init", "--network=none", "--read-only",
           "--user=10001:10001", "--cap-drop=ALL", "--security-opt=no-new-privileges:true",
           "--pids-limit=64", "--memory=256m",
           "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777"]

PROBE = r'''
import hashlib,http.client,io,json,os,signal,socket,subprocess,sys,time
from pathlib import Path
import psutil
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject,NameObject,DecodedStreamObject

mode=sys.argv[1]
assert os.geteuid()==10001
scratch=Path('/tmp/study-buddy-pdf-10001')
original=Path('/tmp/owned-original.pdf')
stream,writer=io.BytesIO(),PdfWriter()
for index in range(2):
    page=writer.add_blank_page(width=72,height=72)
    if index==0:
        font=DictionaryObject({NameObject('/Type'):NameObject('/Font'),NameObject('/Subtype'):NameObject('/Type1'),NameObject('/BaseFont'):NameObject('/Helvetica')})
        page[NameObject('/Resources')]=DictionaryObject({NameObject('/Font'):DictionaryObject({NameObject('/F1'):writer._add_object(font)})})
        content=DecodedStreamObject();content.set_data(b'BT /F1 10 Tf 5 50 Td (Cells use ATP for energy.) Tj ET')
        page[NameObject('/Contents')]=writer._add_object(content)
writer.write(stream)
raw=stream.getvalue()
original.write_bytes(raw)
with socket.socket() as listener:
    listener.bind(('127.0.0.1',0))
    port=listener.getsockname()[1]

# Fault-only modes keep the actual isolated worker blocked on owned FIFO input.
# Its original uploaded bytes are renamed inside the same owned scratch job,
# allowing independent parent-loss guard and startup cleanup to be observed.
bootstrap="""
from backend.app.container_entry import install_network_boundary
install_network_boundary()
import asyncio,os,sys
from pathlib import Path
if sys.argv[1]!='receipt':
    launch=asyncio.create_subprocess_exec
    async def blocked(*args,**kwargs):
        directory=Path(kwargs['cwd'])
        (directory/'input.pdf').rename(directory/'held.pdf')
        os.mkfifo(directory/'input.pdf')
        return await launch(*args,**kwargs)
    asyncio.create_subprocess_exec=blocked
from backend.app.main import main
sys.argv=['server','--container-bind','--port',sys.argv[2]]
raise SystemExit(main())
"""

def request(method,path,handle=None,body=None,chunked=False):
    connection=http.client.HTTPConnection('127.0.0.1',port,timeout=3)
    headers={} if handle is None else {'X-Study-Session':handle}
    if isinstance(body,dict):
        body=json.dumps(body).encode()
        headers['Content-Type']='application/json'
    try:
        data=(body[n:n+31] for n in range(0,len(body),31)) if chunked else body
        connection.request(method,path,body=data,headers=headers,encode_chunked=chunked)
        response=connection.getresponse()
        assert response.status==200
        payload=response.read(65537)
        assert len(payload)<=65536
        return json.loads(payload)
    finally:connection.close()

def start():
    process=subprocess.Popen([sys.executable,'-c',bootstrap,mode,str(port)],
        stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    deadline=time.monotonic()+8
    while time.monotonic()<deadline:
        if process.poll() is not None:raise RuntimeError('Owned server failed startup')
        try:
            if request('GET','/api/health')['status']=='ok':return process
        except (OSError,http.client.HTTPException):pass
        time.sleep(.02)
    process.kill();process.wait()
    raise RuntimeError('Owned server startup timeout')

def register():
    value=request('POST','/api/study/preparations',body={
        'sourceSha256':hashlib.sha256(raw).hexdigest(),'language':'nb',
        'detail':'brief','acknowledged':True})
    assert value['status']=='registered'
    return value['sessionHandle'],'/api/study/preparations/'+value['attemptId']

server=start()
pending=None
try:
    handle,path=register()
    if mode=='receipt':
        # Real normal worker and chunked HTTP, followed by an open second receipt.
        assert request('PUT',path+'/pdf',handle,raw,True)['phase']=='extracting'
        deadline=time.monotonic()+5
        while True:
            status=request('GET',path,handle)
            if status['phase']=='source-ready':break
            assert status['phase'] in {'extracting','assessing'},status
            assert time.monotonic()<deadline
            time.sleep(.01)
        assert status['pageCount']==2 and status['receivedBytes']==len(raw)
        assert 'text' not in status and 'pages' not in status
        assert not list(scratch.glob('job-*'))
        assert request('POST',path+'/cancel',handle,{})['phase']=='cancelled'
        assert request('POST','/api/study/end',handle,{})['status']=='ended'
        handle,path=register()
        pending=http.client.HTTPConnection('127.0.0.1',port,timeout=3)
        pending.putrequest('PUT',path+'/pdf')
        pending.putheader('X-Study-Session',handle)
        pending.putheader('Content-Length',str(len(raw)))
        pending.endheaders();pending.send(raw[:10])
        deadline=time.monotonic()+3
        while request('GET',path,handle)['receivedBytes']!=10:
            assert time.monotonic()<deadline
            time.sleep(.01)
    else:
        assert request('PUT',path+'/pdf',handle,raw,True)['phase']=='extracting'
        deadline=time.monotonic()+3
        children=[]
        while not children:
            children=psutil.Process(server.pid).children()
            assert time.monotonic()<deadline
            time.sleep(.01)
        child=children[0]
        assert request('GET',path,handle)['phase']=='extracting'
        assert list(scratch.glob('job-*/held.pdf'))
    assert request('POST','/api/study/heartbeat',handle,{})['status']=='renewed'
    assert request('POST','/api/study/preparations',body={
        'sourceSha256':hashlib.sha256(raw).hexdigest(),'language':'nb',
        'detail':'brief','acknowledged':True})['code']=='busy'
    began=time.monotonic()
    if mode=='crash':
        server.kill();server.wait(timeout=3)
        deadline=time.monotonic()+5
        while True:
            try:live=child.is_running() and child.status()!=psutil.STATUS_ZOMBIE
            except psutil.NoSuchProcess:live=False
            if not live:break
            assert time.monotonic()<deadline
            time.sleep(.02)
        assert list(scratch.glob('job-*/held.pdf'))  # raw cleanup belongs to restart
        server=start()
        assert request('GET',path,handle)['code']=='unavailable'
        assert not list(scratch.glob('job-*'))
        while psutil.pid_exists(child.pid):
            assert time.monotonic()<deadline
            time.sleep(.02)
        fresh,_=register()
        assert fresh!=handle
        request('POST','/api/study/end',fresh,{})
    else:
        server.terminate();server.wait(timeout=5)
        assert time.monotonic()-began<5
        assert not list(scratch.glob('job-*'))
        if mode=='detached':assert not psutil.pid_exists(child.pid)
    assert original.read_bytes()==raw
    print(json.dumps({'status':'pass','mode':mode,'uid':os.geteuid(),
                      'transport':'real-http','scratchReleased':True}))
finally:
    if pending:pending.close()
    if server.poll() is None:
        server.terminate()
        try:server.wait(timeout=5)
        except subprocess.TimeoutExpired:server.kill();server.wait()
'''


def verify():
    local_engine()
    records = []
    for mode in ("receipt", "detached", "crash"):
        name = "study-buddy-upload-" + secrets.token_hex(6)
        try:
            result = docker("run", "--name", name, *OPTIONS, IMAGE,
                            "python", "-u", "-c", PROBE, mode,
                            capture=True, timeout=30)
            record = json.loads(result.stdout)
            assert record["status"] == "pass" and record["uid"] == 10001
            records.append(record)
        finally:
            try:
                docker("rm", "-f", name, capture=True, timeout=10)
            except subprocess.CalledProcessError:
                pass  # a failed run may not have created this owned container
    print(json.dumps({"status": "pass", "platform": "linux/arm64",
                      "network": "none", "checks": records}))


if __name__ == "__main__":
    verify()
