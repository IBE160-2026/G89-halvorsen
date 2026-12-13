"""Offline diagnostic: run with isolated google-genai==3.7.0, not app Python.

Usage: /path/to/isolated/python evaluation/epic-4/check_vertex_schema.py
No Client, credential, private study file, installation or API request is used.
SDK acceptance is not proof that the remote provider accepts a new request.
"""
from importlib.metadata import version
import json
import logging
from pathlib import Path
import socket
import sys


def main():
    def denied(*args, **kwargs):
        raise RuntimeError('Offline diagnostic: outbound denied')
    socket.socket.connect = socket.socket.connect_ex = socket.socket.sendto = denied
    socket.getaddrinfo = socket.gethostbyname = denied
    logging.disable(logging.CRITICAL)
    try:
        if version('google-genai') != '3.7.0':
            raise ValueError('Unverified diagnostic version')
        from google.genai import types
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from backend.app.contracts import SummaryCandidate, QuizCandidate, FlashcardCandidate
        from backend.app.preflight import _provider_schema
        results = []
        for function, model in (('summary', SummaryCandidate), ('quiz', QuizCandidate), ('flashcards', FlashcardCandidate)):
            original = model.model_json_schema()
            try:
                types.Schema.model_validate(original)
            except ValueError:
                pass
            else:
                raise ValueError('Negative control unexpectedly accepted')
            wire = _provider_schema(function)
            types.Schema.model_validate(wire)
            types.Schema.from_json_schema(json_schema=types.JSONSchema.model_validate(wire),
                                          api_option='VERTEX_AI', raise_error_on_unsupported_field=True)
            results.append({'candidate': model.__name__, 'original_native_rejected': True,
                            'wire_native': 'pass', 'wire_strict_conversion': 'pass'})
        try:
            types.Schema.model_validate({'type': 'integer', 'enum': [2, 3]})
        except ValueError:
            pass
        else:
            raise ValueError('Integer enum negative control unexpectedly accepted')
        print(json.dumps({'sdk': '3.7.0', 'results': results, 'integer_enum_rejected': True,
                          'provider_calls': 0, 'proves_provider_acceptance': False}))
        return 0
    except Exception as error:
        print(json.dumps({'status': 'diagnostic-failed', 'error_type': type(error).__name__,
                          'provider_calls': 0, 'proves_provider_acceptance': False}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
