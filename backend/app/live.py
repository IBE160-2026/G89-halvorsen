"""Explicit native browser authority. No credential reads until the live factory runs.

Private JSON references contain reviewed metadata, not provider credentials or study
text. Startup and checks never query the provider, create a ledger or reset costs.
"""
from dataclasses import replace
import json
import os
from pathlib import Path
import stat
import sys
import time

from backend.app import preflight as p
from backend.app.budget import Budget, BudgetError, CONDITIONAL_SEED, PROJECT_ALLOWANCE
from backend.app.generation import GenerationFailure
from backend.app.provider_config import ProviderConfigurationError, service_from_env_file
from backend.app.pdf_jobs import finish_cleanup
from backend.app.sessions import SessionStore

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_AUTHORITY = 'private/live-browser/authority.json'
TEST_CEILING = 1_500_000_000
EXCLUDED = {'.git', '.venv', 'node_modules', '.next', '__pycache__'}


class LiveUnavailable(ValueError):
    """Fixed error, safe to show without paths, content or credentials."""


def _path(root, relative):
    if (type(relative) is not str or Path(relative).is_absolute()
            or '..' in Path(relative).parts or not relative.startswith('private/')
            or not relative.endswith('.json')):
        raise LiveUnavailable('Live setup unavailable.')
    path = root / relative
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise LiveUnavailable('Live setup unavailable.')
    return path


def _read(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
                or info.st_mode & 0o077 or info.st_size > 1_000_000):
            raise LiveUnavailable('Live setup unavailable.')
        return stream.read(1_000_001)


def _json(raw):
    def unique(pairs):
        result = {}
        for name, value in pairs:
            if name in result:
                raise ValueError()
            result[name] = value
        return result
    return json.loads(raw, object_pairs_hook=unique,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))


def _reference(root, ref):
    if type(ref) is not dict or set(ref) != {'path', 'sha256'}:
        raise LiveUnavailable('Live setup unavailable.')
    raw = _read(_path(root, ref['path']))
    if p.digest(raw) != ref['sha256']:
        raise LiveUnavailable('Live setup unavailable.')
    return raw


def _ledgers(root):
    found = set()
    def unavailable(_):
        raise LiveUnavailable('Live setup unavailable.')
    for current, directories, files in os.walk(root, followlinks=False, onerror=unavailable):
        directories[:] = [name for name in directories if name not in EXCLUDED]
        if 'budget.json' in files:
            found.add(str((Path(current) / 'budget.json').relative_to(root)))
    return found


def check_authority(root=ROOT, authority=DEFAULT_AUTHORITY, *, owned_reservation=False):
    """Read only private JSON and .env stat metadata. Never open the key file."""
    try:
        if sys.platform != 'darwin':
            raise ValueError()
        root = Path(root).absolute()
        raw = _read(_path(root, authority))
        value = _json(raw)
        if (value['version'] != 1 or value['scope'] != 'owner-browser-generations'
                or value['request_ceiling'] != CONDITIONAL_SEED
                or value['test_ceiling'] != TEST_CEILING
                or value['project_ceiling'] != PROJECT_ALLOWANCE
                or not time.time() < value['expires_at'] <= value['issued_at'] + 7 * 86400
                or value['issued_at'] > time.time()
                or type(value['accounting_floor']) is not int or value['accounting_floor'] < 0):
            raise ValueError()
        config = p.Configuration(**value['configuration'])
        default = p.Configuration()
        if (not config.enabled or config.synthetic or not p.valid_configuration(config)
                or (config.service, config.model, config.upstream) != (default.service, default.model, default.upstream)
                or any(getattr(config, name) == 'unverified' for name in
                       ('revision', 'policy_revision', 'account_revision', 'parameter_revision'))):
            raise ValueError()
        facts_json = _json(_reference(root, value['facts_reference']))
        if set(facts_json) != p.FACTS:
            raise ValueError()
        facts = []
        for name, item in sorted(facts_json.items()):
            if item['status'] != 'confirmed':
                raise ValueError()
            digest = p.digest(_reference(root, item['reference']))
            facts.append((name, 'confirmed', p.PILOT_ESTIMATE_METHOD if name == 'count-method' else digest))
        # The browser's existing server-checked upload acknowledgement supplies
        # per-document permission. Historical T1 permission is not reused.
        permission = _json(_reference(root, value['browser_permission_reference']))
        if permission != {'scope': 'owner-browser-generations', 'require_upload_acknowledgement': True}:
            raise ValueError()
        facts = tuple((name, status, p.digest(p.canonical(permission)) if name == 'material-use' else ref)
                      for name, status, ref in facts)
        env = root / '.env'
        info = env.lstat()  # metadata only; backend credential loader owns all reads
        metadata = {name: getattr(info, 'st_' + name) for name in ('dev', 'ino', 'size', 'mtime_ns', 'ctime_ns')}
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
                or info.st_mode & 0o077 or metadata != value['credential_metadata']):
            raise ValueError()
        ledger = value['ledger']
        state = _json(_read(_path(root, ledger)))
        if (_ledgers(root) != {ledger} or set(state) != {'version', 'known', 'held'}
                or state['version'] != 1 or type(state['known']) is not int
                or state['known'] < value['accounting_floor']
                or state['held'] != ([CONDITIONAL_SEED] if owned_reservation else [])
                or state['known'] + CONDITIONAL_SEED > TEST_CEILING):
            raise ValueError()
        return value, p.digest(raw), config, facts
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError, RecursionError):
        raise LiveUnavailable('Live setup unavailable. Check private authority, evidence and existing accounting locally.') from None


class LiveStore(SessionStore):
    async def start(self):
        try:
            await super().start()
        except BaseException:
            self._generation_service.budget.close()
            raise

    async def shutdown(self):
        try:
            await finish_cleanup(super().shutdown())
        finally:
            self._generation_service.budget.close()


def session_factory(root=ROOT, authority=DEFAULT_AUTHORITY, *, credential_loader=service_from_env_file):
    """Return a factory; constructing it does not read credentials or own costs."""
    root = Path(root).absolute()

    def create():
        budget = None
        try:
            value, digest, config, facts = check_authority(root, authority)
            budget = Budget(_path(root, value['ledger']).parent)
            if budget.snapshot['held']:
                raise LiveUnavailable('Live setup unavailable.')
            service = credential_loader(root / '.env')
            # Explicit --live and reviewed authority, never possession of a key,
            # authorizes this existing backend transport. No call occurs here.
            service.adapter._live_authorized = True
            if not service.adapter.available(config):
                raise LiveUnavailable('Live setup unavailable.')
            service.configuration, service.budget = config, budget

            def evidence(plan):
                # Check authority/facts/credential identity afresh for every Generate.
                try:
                    current, current_digest, _, _ = check_authority(root, authority)
                except LiveUnavailable:
                    raise GenerationFailure('setup-required') from None
                state = budget.snapshot
                total = state['known'] + sum(state['held'])
                if current_digest != digest or state['held'] or total + CONDITIONAL_SEED > TEST_CEILING:
                    raise GenerationFailure('cost-limit')
                return p.Evidence(config.fingerprint, config.revision, False, facts,
                    p.estimated_count(plan, config, config.revision),
                    min(plan.deadline, time.monotonic() + current['expires_at'] - time.time()),
                    300_000_000, 2_500_000_000, 2_500_000_000, 0,
                    PROJECT_ALLOWANCE, total, total)

            service.evidence = evidence
            service.adapter = CurrentAuthorityAdapter(service.adapter, root, authority, digest)
            return LiveStore(generation_service=service)
        except (LiveUnavailable, ProviderConfigurationError, BudgetError, OSError):
            if budget is not None:
                budget.close()
            raise LiveUnavailable('Live setup unavailable. Check private authority, evidence and existing accounting locally.') from None
    return create


class CurrentAuthorityAdapter:
    """Recheck after durable reservation, before entering the existing transport."""
    def __init__(self, adapter, root, authority, digest):
        self.adapter, self.root, self.authority, self.digest = adapter, root, authority, digest

    def available(self, configuration):
        return self.adapter.available(configuration)

    async def dispatch(self, plan, configuration, receipt, *, clock=time.monotonic):
        try:
            _, digest, config, _ = check_authority(self.root, self.authority, owned_reservation=True)
            if digest != self.digest or config != configuration:
                raise LiveUnavailable('Live setup unavailable.')
        except LiveUnavailable:
            raise GenerationFailure('setup-required') from None
        return await self.adapter.dispatch(plan, configuration, receipt, clock=clock)
