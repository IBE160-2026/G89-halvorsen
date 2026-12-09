"""Fixed local source-policy checks; no arbitrary document paths or AI calls.

--approved-demo uses only the exact derivative already authorized for local
checking in demo/review/permissions.md. This guard is test permission evidence,
not a product acceptance whitelist. No source text is printed or persisted.
"""
import argparse
import asyncio
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import uvicorn
from scripts.verify_pdf_upload import verify

APPROVED_SHA256 = '5022ba76174adabef1b7dfceaa796f27ff78179231db12ec0e2e29faa0171084'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--approved-demo', action='store_true')
    args = parser.parse_args()
    raw = None
    if args.approved_demo:
        raw = (Path(__file__).resolve().parents[1] / 'demo/assets/source.pdf').read_bytes()
        if hashlib.sha256(raw).hexdigest() != APPROVED_SHA256:
            raise SystemExit('Local-check permission hash mismatch; no extraction performed.')
    config = uvicorn.Config('unused', loop='asyncio', workers=1, reload=False)
    result = asyncio.run(verify(raw), loop_factory=config.get_loop_factory())
    if raw is not None:
        result['sourceSha256'] = APPROVED_SHA256
        result['representativeLimit'] = 'One approved derivative; no visual, semantic, Windows or corpus acceptance claim.'
    print(json.dumps(result))


if __name__ == '__main__':
    main()
