"""Owned loopback-only guard policy and real asyncio buffered-reply regressions."""
import json
from pathlib import Path
import socket
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[2]
requires_sendmsg = pytest.mark.skipif(not hasattr(socket.socket, "sendmsg"), reason="Platform has no sendmsg; buffered sendmsg evidence unavailable")


def isolated(code, *, timeout=15):
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT,
                            capture_output=True, text=True, timeout=timeout)
    assert result.returncode == 0, result.stdout + result.stderr
    return json.loads(result.stdout)


@requires_sendmsg
@pytest.mark.parametrize("family,address", [("AF_INET", "127.0.0.1"), ("AF_INET6", "::1")])
def test_guard_allows_only_connected_tcp_reply_sendmsg(family, address):
    code = r'''
import json, socket, sys
from backend.app.container_entry import install_network_boundary
family=FAMILY
listener=socket.socket(family,socket.SOCK_STREAM)
try: listener.bind((ADDRESS,0))
except OSError:
    if family==socket.AF_INET6: raise SystemExit(77)
    raise
listener.listen(1)
client=socket.socket(family,socket.SOCK_STREAM)
client.connect(listener.getsockname())
accepted,_=listener.accept()
# Preconnected UDP still cannot send without a destination after the guard.
udp=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
udp.connect(('127.0.0.1',9))
plain=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
local=socket.socketpair() if hasattr(socket,'AF_UNIX') else None
assert 'backend.app.main' not in sys.modules
install_network_boundary()
assert accepted.sendmsg([b'owned TCP reply'])==15
assert client.recv(100)==b'owned TCP reply'
operations=[lambda:accepted.sendmsg([b'owned denied'],[],0,client.getsockname()),
            lambda:plain.sendmsg([b'owned denied']),
            lambda:udp.sendmsg([b'owned denied']),
            lambda:udp.sendmsg([b'owned denied'],[],0,('127.0.0.1',9)),
            lambda:udp.sendto(b'owned denied',('127.0.0.1',9)),
            lambda:socket.socket().connect(('127.0.0.1',9)),
            lambda:socket.getaddrinfo('owned.invalid',443)]
if local: operations.append(lambda:local[0].sendmsg([b'owned denied']))
for operation in operations:
    try: operation()
    except OSError as error:
        assert str(error)=='Outbound networking is unavailable in the saved demo.'
    else: raise AssertionError('Non-reply outbound operation admitted')
accepted.close();client.close();listener.close();udp.close();plain.close()
if local:
    local[0].close();local[1].close()
print(json.dumps({'replyBytes':15,'denied':len(operations)}))
'''.replace("FAMILY", "socket." + family).replace("ADDRESS", repr(address))
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT,
                            capture_output=True, text=True, timeout=10)
    if result.returncode == 77:
        pytest.skip("IPv6 loopback unavailable; IPv6 reply evidence unverified")
    assert result.returncode == 0, result.stdout + result.stderr
    observed = json.loads(result.stdout)
    assert observed["replyBytes"] == 15 and observed["denied"] >= 7


@requires_sendmsg
def test_guard_preserves_complete_asyncio_response_under_real_backpressure():
    observed = isolated(r'''
import asyncio,hashlib,json,socket,sys
from backend.app.container_entry import install_network_boundary
payload=b'x'*(8*1024*1024)  # owned synthetic bytes, never logged
header=b'HTTP/1.1 200 OK\r\nContent-Length: '+str(len(payload)).encode()+b'\r\nContent-Type: application/octet-stream\r\n\r\n'
listener=socket.socket()
listener.bind(('127.0.0.1',0));listener.listen(1)
client=socket.socket();client.connect(listener.getsockname())
accepted,_=listener.accept();listener.close()
accepted.setsockopt(socket.SOL_SOCKET,socket.SO_SNDBUF,4096)
metadata={'sendmsgCalls':0,'bufferedBytes':0}
def observe(event,args):
    if event=='socket.sendmsg':
        stream,destination=args
        assert destination is None and stream.type==socket.SOCK_STREAM
        assert stream.family==socket.AF_INET and stream.getpeername()
        metadata['sendmsgCalls']+=1
sys.addaudithook(observe)
assert 'backend.app.main' not in sys.modules
install_network_boundary()
async def run():
    _,sender=await asyncio.open_connection(sock=accepted)
    receiver,reader_writer=await asyncio.open_connection(sock=client)
    sender.transport.set_write_buffer_limits(high=16384,low=4096)
    sender.write(header+payload)
    metadata['bufferedBytes']=sender.transport.get_write_buffer_size()
    assert metadata['bufferedBytes']>65536, 'Test did not force a buffered reply'
    async def finish_sending():
        await sender.drain()
        sender.close()
        await sender.wait_closed()
    task=asyncio.create_task(finish_sending())
    await asyncio.sleep(.02)  # receiver is deliberately late; sender must drain its buffer
    received_header=await receiver.readuntil(b'\r\n\r\n')
    assert received_header==header
    actual=await receiver.readexactly(len(payload))
    assert await receiver.read()==b''
    assert hashlib.sha256(actual).digest()==hashlib.sha256(payload).digest()
    await task
    reader_writer.close();await reader_writer.wait_closed()
    assert metadata['sendmsgCalls']>0, 'Test never exercised asyncio buffered sendmsg'
    metadata['completeBodyBytes']=len(actual)
asyncio.run(asyncio.wait_for(run(),10))
print(json.dumps(metadata))
''')
    assert observed["completeBodyBytes"] == 8 * 1024 * 1024
    assert observed["bufferedBytes"] > 65536 and observed["sendmsgCalls"] > 0


@pytest.mark.parametrize("remove_install", [False, True])
def test_container_entry_applies_boundary_before_application_import(remove_install):
    from scripts.smoke_containers import ENTRY_IMPORT_PROBE
    code = ENTRY_IMPORT_PROBE
    if remove_install:
        code = code.replace("    assert entry.main()==0", "    entry.install_network_boundary=lambda:None\n    assert entry.main()==0")
    result = subprocess.run([sys.executable, "-c", code], cwd=ROOT,
                            capture_output=True, text=True, timeout=10)
    if remove_install:
        assert result.returncode != 0
        assert "Application import preceded network boundary" in result.stderr
    else:
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout) == {"guardBeforeAppImport": True}
