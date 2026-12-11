"""Synthetic offline diagnostic only; never a full-request approval or live toggle.

Use the isolated google-genai environment and an already populated public HF cache:
python evaluation/epic-4/check_model_tokenizer.py --cache-dir /path/to/cache
No automatic installation/download, application credential or study file access.
"""
import argparse
import hashlib
from importlib.metadata import version
import json
import logging
import os
from pathlib import Path
import socket
import sys
import warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", required=True)
    args = parser.parse_args()
    os.environ.update(HF_HOME=args.cache_dir, HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
                      HF_HUB_DISABLE_IMPLICIT_TOKEN="1", HF_HUB_DISABLE_TELEMETRY="1")

    def denied(*_args, **_kwargs):
        raise RuntimeError("Offline diagnostic: network denied")
    socket.socket.connect = socket.socket.connect_ex = socket.socket.sendto = denied
    socket.getaddrinfo = socket.gethostbyname = denied
    logging.disable(logging.CRITICAL)
    warnings.simplefilter("ignore")
    stage = "dependencies"
    try:
        versions = {name: version(name) for name in ("google-genai", "transformers", "tokenizers")}
        from google.genai import types
        from google.genai import local_tokenizer
        from google.genai.local_tokenizer import LocalTokenizer
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from backend.app.contracts import SummaryCandidate, QuizCandidate, FlashcardCandidate
        stage = "cached-tokenizer"
        counter = LocalTokenizer("gemini-3.1-flash-lite")
        cache = Path(args.cache_dir) / "hub/models--google--gemma-4-E4B-it"
        revision = (cache / "refs/main").read_text().strip()
        if len(revision) != 40 or any(c not in "0123456789abcdef" for c in revision):
            raise ValueError("Invalid public asset revision")
        assets = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in sorted((cache / "snapshots" / revision).iterdir()) if p.is_file()}
        counter_sha256 = hashlib.sha256(Path(local_tokenizer.__file__).read_bytes()).hexdigest()

        def count(schema=None, native_json=None):
            generation = types.GenerationConfig(response_schema=schema, response_json_schema=native_json)
            config = types.CountTokensConfig(system_instruction="Owned instruction.", generation_config=generation)
            return counter.count_tokens("Owned synthetic text.", config=config).total_tokens

        stage = "schema-counts"
        baseline = count()
        candidates = []
        for model in (SummaryCandidate, QuizCandidate, FlashcardCandidate):
            schema = model.model_json_schema()
            total = count(native_json=schema)
            try:
                types.Schema.from_json_schema(json_schema=types.JSONSchema.model_validate(schema),
                                              api_option="VERTEX_AI", raise_error_on_unsupported_field=True)
                conversion = "accepted"
            except Exception as exc:
                conversion = type(exc).__name__
            fingerprint = hashlib.sha256(json.dumps(schema, sort_keys=True).encode()).hexdigest()
            candidates.append(dict(candidate=model.__name__, schema_sha256=fingerprint,
                                   text_only_tokens=baseline, with_schema_tokens=total,
                                   schema_changes_count=total > baseline, strict_conversion=conversion))
        factories = {
            "direct_description": lambda text: types.Schema(type="OBJECT", description=text),
            "any_of": lambda text: types.Schema(type="ARRAY", items=types.Schema(
                any_of=[types.Schema(type="STRING", description=text)])),
            "ref_definition": lambda text: types.Schema(type="OBJECT",
                defs={"Node": types.Schema(type="STRING", description=text)},
                properties={"field": types.Schema(ref="#/defs/Node")}),
        }
        stage = "feature-counts"
        features = {}
        for name, factory in factories.items():
            small, large = count(factory("short")), count(factory("owned synthetic description " * 500))
            features[name] = dict(small_tokens=small, large_tokens=large, changed=large > small)
        deltas_pass = all(c["schema_changes_count"] for c in candidates) and all(f["changed"] for f in features.values())
        print(json.dumps(dict(model="gemini-3.1-flash-lite", versions=versions,
                              tokenizer_revision=revision, asset_sha256=assets, counter_sha256=counter_sha256,
                              candidates=candidates, features=features, coverage_deltas_pass=deltas_pass,
                              proves_full_request_coverage=False, provider_calls=0), indent=2))
        return 0 if deltas_pass else 1
    except Exception as exc:
        print(json.dumps(dict(status="diagnostic-unavailable", stage=stage, error_type=type(exc).__name__,
                              proves_full_request_coverage=False, provider_calls=0)))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
