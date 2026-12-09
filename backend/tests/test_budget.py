"""Amounts-only fixtures: no account, provider, session, or study objects."""
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, localcontext
import json

import pytest
from backend.app.budget import Budget, BudgetError, usd, PROJECT_ALLOWANCE, CONDITIONAL_SEED


@pytest.fixture
def owner(tmp_path):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as value:
        yield value


@pytest.mark.parametrize('value,expected', [('0', 0), ('0.00000000001', 1), ('0.3500000001', 350000001),
    (5, 5000000000), (Decimal('0.123456789'), 123456789), ('1e-100', 1)])
def test_exact_round_up(value, expected):
    with localcontext() as context:
        context.prec = 2
        assert usd(value) == expected


@pytest.mark.parametrize('value', [True, 0.1, -1, '-0', 'NaN', 'Infinity', '-0.1', {}, [], 'bad', '1e999'])
def test_invalid_decimal(value):
    with pytest.raises(BudgetError):
        usd(value)


def test_conditional_seed_boundary_and_charge(owner):
    owner.reconcile(PROJECT_ALLOWANCE - CONDITIONAL_SEED, [], verified=True)
    token = owner.reserve(1)
    assert owner.snapshot['held'] == [CONDITIONAL_SEED]
    with pytest.raises(BudgetError):
        owner.reserve(1)
    owner.settle(token, 0, verified=True)
    assert owner.snapshot['known'] == PROJECT_ALLOWANCE - CONDITIONAL_SEED
    assert not owner.snapshot['held']
    owner.reconcile(PROJECT_ALLOWANCE - CONDITIONAL_SEED + 1, [], verified=True)
    with pytest.raises(BudgetError):
        owner.reserve(1)


@pytest.mark.parametrize('value', [0, -1, True, 1.5, None, {}, '0.1', CONDITIONAL_SEED + 1])
def test_bad_bound(owner, value):
    with pytest.raises(BudgetError):
        owner.reserve(value)
    assert owner.snapshot['held'] == []


def test_concurrent_arrivals_cannot_double_allowance(owner):
    owner.reconcile(PROJECT_ALLOWANCE - CONDITIONAL_SEED, [], verified=True)
    def arrive(_):
        try:
            return owner.reserve(1)
        except BudgetError:
            return None
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(arrive, range(32)))
    assert sum(v is not None for v in results) == 1
    assert owner.snapshot['held'] == [CONDITIONAL_SEED]


def test_delayed_duplicate_mismatch_old_callbacks_and_unknown(owner):
    first, second = owner.reserve(1), owner.reserve(2)
    owner.settle(first, None)
    assert len(owner.snapshot['held']) == 2
    owner.settle(second, 13, verified=True)
    owner.settle(second, 13, verified=True)
    with pytest.raises(BudgetError):
        owner.settle(second, 14, verified=True)
    with pytest.raises(BudgetError):
        owner.settle(object(), 0, verified=True)
    owner.settle(first, 7, verified=True)
    assert owner.snapshot == {'version': 1, 'known': 20, 'held': []}
    old = owner.reserve(1)
    owner.reconcile(20, [], verified=True)
    newer = owner.reserve(1)
    with pytest.raises(BudgetError):
        owner.settle(old, 0, verified=True)
    owner.settle(newer, 3, verified=True)


@pytest.mark.parametrize('actual', [-1, True, 1.2, '1', {'cost': 1}])
def test_numeric_only_settlement(owner, actual):
    token = owner.reserve(1)
    with pytest.raises(BudgetError):
        owner.settle(token, actual, verified=True)
    assert owner.snapshot['known'] == 0
    assert owner.snapshot['held'] == [CONDITIONAL_SEED]


def test_verified_only_and_monotonic_reconciliation(owner):
    token = owner.reserve(1)
    with pytest.raises(BudgetError):
        owner.settle(token, 10)
    owner.settle(token, 10, verified=True)
    with pytest.raises(BudgetError):
        owner.reconcile(9, [], verified=True)
    with pytest.raises(BudgetError):
        owner.reconcile(10, [])


def test_above_reserve_truthful_charge_blocks_and_survives_restart(tmp_path):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        token = budget.reserve(1)
        budget.settle(token, PROJECT_ALLOWANCE + 1, verified=True)
        budget.settle(token, PROJECT_ALLOWANCE + 1, verified=True)
        assert budget.snapshot['known'] == PROJECT_ALLOWANCE + 1
        assert budget.snapshot['held'] == [CONDITIONAL_SEED]
        with pytest.raises(BudgetError):
            budget.reserve(1)
    with Budget(tmp_path) as budget:
        with pytest.raises(BudgetError):
            budget.reserve(1)
        budget.reconcile(PROJECT_ALLOWANCE + 1, [], verified=True)
        with pytest.raises(BudgetError):
            budget.reserve(1)


def test_restart_loses_authority_not_holds(tmp_path):
    with Budget(tmp_path, initial_known=0, initial_held=[], verified=True) as budget:
        old = budget.reserve(1)
    with Budget(tmp_path) as budget:
        assert budget.snapshot['held'] == [CONDITIONAL_SEED]
        with pytest.raises(BudgetError):
            budget.reserve(1)
        with pytest.raises(BudgetError):
            budget.settle(old, 0, verified=True)
        budget.reconcile(17, [], verified=True)
        budget.reserve(1)


@pytest.mark.parametrize('state', [None, [], {}, {'version': 2, 'known': 0, 'held': []},
    {'version': True, 'known': 0, 'held': []}, {'version': 1, 'known': -1, 'held': []},
    {'version': 1, 'known': 0.0, 'held': []}, {'version': 1, 'known': True, 'held': []},
    {'version': 1, 'known': 0, 'held': [0]}, {'version': 1, 'known': 0, 'held': [True]},
    {'version': 1, 'known': 0, 'held': [], 'filename': '1'},
    {'version': 1, 'known': 0, 'held': [], 'timestamp': 1}])
def test_strict_schema_no_implicit_reset(tmp_path, state):
    path = tmp_path / 'budget.json'
    raw = json.dumps(state)
    path.write_text(raw)
    with pytest.raises(BudgetError):
        Budget(tmp_path)
    assert path.read_text() == raw


@pytest.mark.parametrize('raw', ['{', '{"version":1,"known":NaN,"held":[]}',
    '{"version":1,"known":0,"known":1,"held":[]}'])
def test_corrupt_duplicate_nonfinite(tmp_path, raw):
    (tmp_path / 'budget.json').write_text(raw)
    with pytest.raises(BudgetError):
        Budget(tmp_path)


def test_setup_requires_verified_initial_state(tmp_path):
    with pytest.raises(BudgetError):
        Budget(tmp_path)
    with pytest.raises(BudgetError):
        Budget(tmp_path, initial_known=0, initial_held=[])
    assert not (tmp_path / 'budget.json').exists()
    with Budget(tmp_path, initial_known=1, initial_held=[], verified=True):
        pass
    with pytest.raises(BudgetError):
        Budget(tmp_path, initial_known=0, initial_held=[], verified=True)


def test_usd_conversion_respects_shared_amount_precision_boundary():
    maximum = (1 << 332) - 1
    dollars = f'{maximum // 1_000_000_000}.{maximum % 1_000_000_000:09d}'
    assert usd(dollars) == maximum
    too_large = f'{(maximum + 1) // 1_000_000_000}.{(maximum + 1) % 1_000_000_000:09d}'
    for value in (too_large, '1e100'):
        with pytest.raises(BudgetError):
            usd(value)


@pytest.mark.parametrize('token', [[], {}, set(), '1', 1, None])
def test_unsupported_capability_is_safe(owner, token):
    with pytest.raises(BudgetError):
        owner.settle(token, 0, verified=True)


def test_completed_capability_lifetime_follows_caller(owner):
    import gc
    import weakref
    token = owner.reserve(1)
    owner.settle(token, 0, verified=True)
    owner.settle(token, 0, verified=True)
    reference = weakref.ref(token)
    assert len(owner._completed) == 1
    del token
    gc.collect()
    assert reference() is None
    assert len(owner._completed) == 0


def test_above_reserve_below_allowance_still_pauses(owner):
    token = owner.reserve(1)
    owner.settle(token, CONDITIONAL_SEED + 1, verified=True)
    assert owner.snapshot == {'version': 1, 'known': CONDITIONAL_SEED + 1, 'held': [CONDITIONAL_SEED]}
    assert owner.snapshot['known'] + sum(owner.snapshot['held']) + CONDITIONAL_SEED < PROJECT_ALLOWANCE
    with pytest.raises(BudgetError):
        owner.reserve(1)


@pytest.mark.parametrize('order', [(0, 1), (1, 0)])
def test_settlement_order_keeps_each_hold_bound_to_its_capability(owner, order):
    tokens = [owner.reserve(1), owner.reserve(2)]
    charges = [7, 13]
    owner.settle(tokens[order[0]], charges[order[0]], verified=True)
    assert owner.snapshot == {'version': 1, 'known': charges[order[0]], 'held': [CONDITIONAL_SEED]}
    owner.settle(tokens[order[1]], charges[order[1]], verified=True)
    assert owner.snapshot == {'version': 1, 'known': 20, 'held': []}
