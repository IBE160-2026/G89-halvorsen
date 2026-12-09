import importlib.util
from pathlib import Path
import secrets
import subprocess
import sys

from pypdf import PdfWriter
import pytest

from backend.app.pdf_ipc import PdfFailure, PdfRequest, encode, parse_result, MAX_INPUT_BYTES
from backend.app.pdf_jobs import WORKER, child_environment


def pdf(path, pages=1, encrypted=False):
    writer = PdfWriter()
    for _ in range(pages): writer.add_blank_page(width=72, height=72)
    if encrypted: writer.encrypt("synthetic-owned-password")
    with path.open("wb") as output: writer.write(output)


def owner_marker(directory):
    import json
    import psutil
    process = psutil.Process()
    (directory / "owner.json").write_text(json.dumps({"pid": process.pid, "created": process.create_time()}))


def run(directory):
    owner_marker(directory)
    request = PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    child = subprocess.run([sys.executable, "-I", "-B", str(WORKER)], cwd=directory,
                           env=child_environment(), input=encode(request.payload()),
                           capture_output=True, timeout=5)
    assert child.returncode == 0 and child.stderr == b""
    return parse_result(child.stdout, request)


def test_empty_physical_slots_and_fifty_page_boundary(tmp_path):
    pdf(tmp_path / "input.pdf", pages=50)
    result = run(tmp_path)
    assert [p.physical_page for p in result.pages] == list(range(1, 51))
    assert all(p.text == "" for p in result.pages)


@pytest.mark.parametrize("case,code", [("pages", "page-limit"), ("encrypted", "protected"), ("header", "unsupported"), ("damaged", "damaged"), ("oversize", "input-limit")])
def test_safe_typed_failures(tmp_path, case, code):
    path = tmp_path / "input.pdf"
    if case == "pages": pdf(path, pages=51)
    if case == "encrypted": pdf(path, encrypted=True)
    if case == "header": path.write_bytes(b"owned non pdf")
    if case == "damaged": path.write_bytes(b"%PDF-1.7\nowned damaged sentinel")
    if case == "oversize": path.write_bytes(b"%PDF-" + b" " * MAX_INPUT_BYTES)
    with pytest.raises(PdfFailure) as error: run(tmp_path)
    assert error.value.code == code
    assert "sentinel" not in str(error.value)


def test_inclusive_input_limit(tmp_path):
    path = tmp_path / "input.pdf"
    pdf(path)
    with path.open("ab") as output: output.write(b" " * (MAX_INPUT_BYTES - path.stat().st_size))
    assert len(run(tmp_path).pages) == 1


def test_worker_imports_no_assembly_and_minimal_environment(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "owned-secret-sentinel")
    monkeypatch.setenv("PYTHONPATH", "owned-import-sentinel")
    environment = child_environment()
    assert "OPENROUTER_API_KEY" not in environment and "PYTHONPATH" not in environment
    source = WORKER.read_text()
    assert "from backend" not in source and "import backend" not in source


def test_original_text_and_fatal_decode_independent_limits(tmp_path, monkeypatch):
    from backend.app import pdf_worker as worker
    import pypdf
    from backend.app.pdf_ipc import MAX_CODEPOINTS
    (tmp_path / "input.pdf").write_bytes(b"%PDF-1.7 synthetic owned fake-reader input")
    monkeypatch.chdir(tmp_path)
    class Page:
        def extract_text(self, *, extraction_mode, visitor_operand_before, visitor_operand_after):
            assert extraction_mode == "plain"
            if isinstance(content[0], Exception): raise content[0]
            return content[0]
    class Reader:
        is_encrypted = False
        pages = [Page()]
        def __init__(self, source, *, strict): assert strict is True
    monkeypatch.setattr(pypdf, "PdfReader", Reader)
    request = worker.PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    content = [" " * MAX_CODEPOINTS]
    assert len(worker.extract(request)["pages"][0]["text"]) == MAX_CODEPOINTS
    content[0] += " "
    with pytest.raises(worker.PdfFailure, match="text-limit"): worker.extract(request)
    content[0] = UnicodeDecodeError("utf-8", b"\xff", 0, 1, "owned-fatal")
    with pytest.raises(worker.PdfFailure, match="decode"): worker.extract(request)


def test_parent_loss_stops_worker_and_startup_cleans_owned_only(tmp_path):
    import json
    import os
    import time
    import psutil
    from backend.app.pdf_scratch import PdfScratch
    if os.name == "nt": pytest.skip("Native Windows parent-loss evidence remains separate")
    root = tmp_path / "scratch"
    root.mkdir()
    job = root / "job-owned-parent-loss"
    job.mkdir()
    os.mkfifo(job / "input.pdf")
    # Parent intentionally holds worker stdin open before any parser work.
    launcher = r'''
import json,subprocess,sys,time,psutil,secrets
from pathlib import Path
parent=psutil.Process()
Path('owner.json').write_text(json.dumps({'pid':parent.pid,'created':parent.create_time()}))
child=subprocess.Popen([sys.executable,'-I','-B',sys.argv[1]],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
child.stdin.write(json.dumps({'version':2,'session':secrets.token_urlsafe(32),'attempt':secrets.token_urlsafe(32)}).encode())
child.stdin.close()
print(child.pid,flush=True)
time.sleep(60)
'''
    parent = subprocess.Popen([sys.executable, "-c", launcher, str(WORKER)], cwd=job,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    child_pid = int(parent.stdout.readline())
    # Ensure the guard has initialized before forcing owner loss.
    time.sleep(.3)
    started = time.monotonic()
    parent.kill()
    parent.wait(timeout=2)
    parent.stdout.close()
    parent.stderr.close()
    while time.monotonic() - started < 5:
        if not psutil.pid_exists(child_pid): break
        try:
            if psutil.Process(child_pid).status() == psutil.STATUS_ZOMBIE: break
        except psutil.NoSuchProcess: break
        time.sleep(.05)
    else:
        psutil.Process(child_pid).kill()
        pytest.fail("Worker survived parent loss")
    assert not (job / "input.pdf").exists()
    unrelated = root / "unrelated-cost"
    unrelated.mkdir()
    (unrelated / "keep").write_text("owned unrelated sentinel")
    scratch = PdfScratch(root)
    scratch.start()
    assert not job.exists() and (unrelated / "keep").exists()


def test_actual_thirty_second_worker_lifetime(tmp_path):
    import time
    owner_marker(tmp_path)
    child = subprocess.Popen([sys.executable, "-I", "-B", str(WORKER)], cwd=tmp_path,
                             env=child_environment(), stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    started = time.monotonic()
    try:
        assert child.wait(timeout=33) == 70
        assert 29.5 <= time.monotonic() - started < 33
    finally:
        if child.poll() is None: child.kill()
        child.wait()
        child.stdin.close()
        child.stdout.close()
        child.stderr.close()


def test_actual_worker_main_denies_socket_and_subprocess(tmp_path):
    import json
    owner_marker(tmp_path)
    request = PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    code = r'''
import sys,socket,subprocess
sys.path.insert(0,sys.argv[1])
import pdf_worker as worker

def probe(request):
    operations=(lambda:socket.socket(),lambda:subprocess.Popen([sys.executable,'-c','pass']))
    for operation in operations:
        try:
            resource=operation()
        except PermissionError:
            continue
        if hasattr(resource,'close'):resource.close()
        if hasattr(resource,'wait'):resource.wait()
        raise RuntimeError('Boundary absent')
    return worker.PdfResult(request.session,request.attempt,(worker.PhysicalPage(1,''),)).payload()
worker.extract=probe
raise SystemExit(worker.main())
'''
    child = subprocess.run([sys.executable, "-I", "-c", code, str(WORKER.parent)], cwd=tmp_path,
                           env=child_environment(), input=encode(request.payload()), capture_output=True, timeout=5)
    assert child.returncode == 0 and child.stderr == b""
    assert parse_result(child.stdout, request).pages[0].text == ""


def test_expected_owner_dead_before_guard_initialization(tmp_path):
    import json
    import time
    import psutil
    gate = tmp_path / "initialize"
    code = r'''
import os,sys,time
sys.path.insert(0,sys.argv[1])
while not os.path.exists('initialize'):time.sleep(.01)
import pdf_worker
class Block:
    def read(self,_):
        time.sleep(60)
class Input:
    buffer=Block()
sys.stdin=Input()
raise SystemExit(pdf_worker.main())
'''
    # Marker records an actual launching process that exits before worker.main.
    launcher = r'''
import json,subprocess,sys,psutil
from pathlib import Path
owner=psutil.Process()
Path('owner.json').write_text(json.dumps({'pid':owner.pid,'created':owner.create_time()}))
child=subprocess.Popen([sys.executable,'-I','-c',sys.argv[1],sys.argv[2]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print(child.pid,flush=True)
'''
    parent = subprocess.run([sys.executable, "-c", launcher, code, str(WORKER.parent)], cwd=tmp_path,
                            capture_output=True, text=True, timeout=5)
    child_pid = int(parent.stdout)
    # The child delays main until its owner has died, then blocks its input seam.
    # The guard must use the launching identity recorded before interpreter startup.
    (tmp_path / "input.pdf").write_text("owned abandoned copy")
    gate.touch()
    started = time.monotonic()
    while time.monotonic() - started < 5:
        try:
            if not psutil.Process(child_pid).is_running() or psutil.Process(child_pid).status() == psutil.STATUS_ZOMBIE:
                break
        except psutil.NoSuchProcess:break
        time.sleep(.02)
    else:
        psutil.Process(child_pid).kill()
        pytest.fail("Worker monitored an adopter")
    assert not (tmp_path / "input.pdf").exists()


def test_same_pass_bounded_image_and_control_diagnostics(tmp_path, monkeypatch):
    from backend.app import pdf_worker as worker
    import pypdf
    from backend.app.pdf_ipc import PageDiagnostic
    (tmp_path / "input.pdf").write_bytes(b"%PDF-1.7 owned fake-reader input")
    monkeypatch.chdir(tmp_path)
    calls = []
    class Page:
        def extract_text(self, *, extraction_mode, visitor_operand_before, visitor_operand_after):
            calls.append(extraction_mode)
            visitor_operand_before(b"INLINE IMAGE", [], [], [])
            return "Useful text\nunsafe\x00table\nMore text"
    class Reader:
        is_encrypted = False
        pages = [Page()]
        def __init__(self, source, *, strict): pass
    monkeypatch.setattr(pypdf, "PdfReader", Reader)
    request = worker.PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    result = parse_result(encode(worker.extract(request)), request)
    assert calls == ["plain"]  # One admitted extraction, no alternative parser/mode.
    assert result.pages[0].diagnostics == (PageDiagnostic("image"), PageDiagnostic("unsafe-span", 12, 25))


def test_diagnostic_overflow_excludes_exact_whole_page_not_partial_evidence(tmp_path, monkeypatch):
    from backend.app import pdf_worker as worker
    import pypdf
    from backend.app.pdf_ipc import PageDiagnostic
    (tmp_path / "input.pdf").write_bytes(b"%PDF-1.7 owned fake-reader input")
    monkeypatch.chdir(tmp_path)
    content = "unsafe\x00line\n" * 129
    class Page:
        def extract_text(self, **kwargs): return content
    class Reader:
        is_encrypted = False
        pages = [Page()]
        def __init__(self, source, **kwargs): pass
    monkeypatch.setattr(pypdf, "PdfReader", Reader)
    request = worker.PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    result = parse_result(encode(worker.extract(request)), request)
    assert result.pages[0].text == content
    assert result.pages[0].diagnostics == (PageDiagnostic("unsafe-span", 0, len(content)),)


def test_real_nested_form_resource_name_collision_never_fabricates_image(tmp_path):
    from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject, ArrayObject, NumberObject
    writer = PdfWriter()
    page = writer.add_blank_page(width=100, height=100)
    def form(data, resources):
        obj = DecodedStreamObject()
        obj.set_data(data)
        obj.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                    NameObject("/BBox"): ArrayObject([NumberObject(v) for v in (0, 0, 100, 100)]),
                    NameObject("/Resources"): resources})
        return writer._add_object(obj)
    leaf = form(b"q Q", DictionaryObject())
    outer = form(b"/Collision Do", DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/Collision"): leaf})}))
    image = DecodedStreamObject()
    image.set_data(b"\x00")
    image.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                  NameObject("/Width"): NumberObject(1), NameObject("/Height"): NumberObject(1),
                  NameObject("/ColorSpace"): NameObject("/DeviceGray"), NameObject("/BitsPerComponent"): NumberObject(8)})
    page[NameObject("/Resources")] = DictionaryObject({NameObject("/XObject"): DictionaryObject({
        NameObject("/Outer"): outer, NameObject("/Collision"): writer._add_object(image)})})
    stream = DecodedStreamObject()
    stream.set_data(b"/Outer Do")
    page[NameObject("/Contents")] = writer._add_object(stream)
    with (tmp_path / "input.pdf").open("wb") as output: writer.write(output)
    assert run(tmp_path).pages[0].diagnostics == ()
    stream.set_data(b"/Outer Do /Collision Do")
    with (tmp_path / "input.pdf").open("wb") as output: writer.write(output)
    assert [d.kind for d in run(tmp_path).pages[0].diagnostics] == ["image"]


@pytest.mark.parametrize("control,unsafe", [("\v", False), ("\t", False), ("\x1c", False), ("\x00", True)])
def test_whitespace_controls_retained_but_nul_excluded(tmp_path, monkeypatch, control, unsafe):
    from backend.app import pdf_worker as worker
    import pypdf
    (tmp_path / "input.pdf").write_bytes(b"%PDF-1.7 owned fake-reader input")
    monkeypatch.chdir(tmp_path)
    class Page:
        def extract_text(self, **kwargs): return "Useful" + control + "text"
    class Reader:
        is_encrypted = False
        pages = [Page()]
        def __init__(self, source, **kwargs): pass
    monkeypatch.setattr(pypdf, "PdfReader", Reader)
    request = worker.PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
    result = parse_result(encode(worker.extract(request)), request)
    assert result.pages[0].text == "Useful" + control + "text"
    assert bool(result.pages[0].diagnostics) is unsafe
