import json
import secrets

import pytest

from backend.app.pdf_ipc import (MAX_CODEPOINTS, MAX_IPC_BYTES, PdfFailure,
    PdfRequest, PdfResult, PhysicalPage, encode, parse_result)


@pytest.fixture
def request_id():
    return PdfRequest(secrets.token_urlsafe(32), secrets.token_urlsafe(32))


def payload(request_id, texts=("", "  original\n")):
    return PdfResult(request_id.session, request_id.attempt,
                     tuple(PhysicalPage(i, t) for i, t in enumerate(texts, 1))).payload()


def test_strict_request_roundtrip_and_no_services(request_id):
    assert PdfRequest.parse(encode(request_id.payload())) == request_id
    for change in ({"version": True}, {"version": 2}, {"session": "x"}, {"path": "private"}):
        with pytest.raises(PdfFailure):
            PdfRequest.parse(encode(request_id.payload() | change))


def test_complete_empty_slots_original_codepoints_and_inclusive_bounds(request_id):
    data = payload(request_id, (" " * MAX_CODEPOINTS,))
    assert len(parse_result(encode(data), request_id).pages[0].text) == MAX_CODEPOINTS
    data = payload(request_id, ("",) * 50)
    assert len(parse_result(encode(data), request_id).pages) == 50
    data = payload(request_id)
    assert parse_result(encode(data), request_id).pages[0].text == ""
    for texts in ((" " * (MAX_CODEPOINTS + 1),), ("",) * 51):
        with pytest.raises(PdfFailure):
            parse_result(encode(payload(request_id, texts)), request_id)


@pytest.mark.parametrize("case", ["partial", "duplicate", "gap", "page-bool", "wrong", "extra", "version", "nan", "surrogate", "invalid-utf8", "oversize"])
def test_bad_messages_reject_entire_result(request_id, case):
    data = payload(request_id)
    if case == "partial":
        raw = encode(data)[:-1]
    elif case == "duplicate":
        raw = encode(data).replace(b'"version":1', b'"version":1,"version":1')
    elif case == "nan":
        raw = encode(data).replace(b'"version":1', b'"version":NaN')
    elif case == "invalid-utf8":
        raw = b'\xff'
    elif case == "oversize":
        raw = b" " * (MAX_IPC_BYTES + 1)
    else:
        if case == "gap": data["pages"][1]["physicalPage"] = 3
        if case == "page-bool": data["pages"][0]["physicalPage"] = True
        if case == "wrong": data["attempt"] = secrets.token_urlsafe(32)
        if case == "extra": data["unknown"] = "x"
        if case == "version": data["version"] = True
        if case == "surrogate": data["pages"][0]["text"] = "\ud800"
        raw = json.dumps(data).encode()
    with pytest.raises(PdfFailure):
        parse_result(raw, request_id)


def test_inclusive_received_byte_bound_before_decoding(request_id):
    raw = encode(payload(request_id))
    raw += b" " * (MAX_IPC_BYTES - len(raw))
    assert parse_result(raw, request_id).pages[1].text == "  original\n"
    with pytest.raises(PdfFailure):
        parse_result(raw + b" ", request_id)
