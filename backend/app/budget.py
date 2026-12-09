"""Parent-only, amounts-only accounting. Never imported by saved study startup.

USD conversion uses decimal tuples and integer arithmetic, rounded upward to one
nanodollar. Capabilities are transient object identities, never persisted. Reopening
with holds pauses admission until verified whole-project reconciliation: matching
amounts cannot restore a lost capability. This service establishes no transfer,
provider, rate, context, or account authority.
"""
from decimal import Decimal, InvalidOperation
import json
import os
from pathlib import Path
import stat
import threading
import weakref

NANODOLLARS = 1_000_000_000
PROJECT_ALLOWANCE = 5 * NANODOLLARS
CONDITIONAL_SEED = 350_000_000
OUTPUT_CEILING = 8192
INPUT_RATE_PER_MILLION_USD = Decimal('0.30')
OUTPUT_RATE_PER_MILLION_USD = Decimal('2.50')
DEFAULT_DIRECTORY = Path('.local/ai-study-buddy-costs')


class BudgetError(RuntimeError):
    """Safe numeric service failure; does not include paths or supplied values."""


def amount(value):
    if type(value) is not int or value < 0 or value.bit_length() > 332:
        raise BudgetError('Invalid numeric amount')
    return value


def usd(value):
    """Exact nonnegative USD string/Decimal/int to upward-rounded integer units."""
    if type(value) not in (str, Decimal, int):
        raise BudgetError('Invalid decimal amount')
    try:
        number = Decimal(value)
    except (InvalidOperation, ValueError):
        raise BudgetError('Invalid decimal amount') from None
    if not number.is_finite() or number.is_signed():
        raise BudgetError('Invalid decimal amount')
    sign, digits, exponent = number.as_tuple()
    if len(digits) > 100 or abs(exponent) > 100:
        raise BudgetError('Unsupported decimal precision')
    coefficient = int(''.join(map(str, digits)))
    exponent += 9
    if exponent >= 0:
        return amount(coefficient * 10 ** exponent)
    divisor = 10 ** -exponent
    return amount((coefficient + divisor - 1) // divisor)


def _state(known, held):
    amount(known)
    if (type(held) is not list or len(held) > 1000
            or any(type(v) is not int or v <= 0 or v.bit_length() > 332 for v in held)):
        raise BudgetError('Invalid held amounts')
    return {'version': 1, 'known': known, 'held': held.copy()}


def _decode(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise BudgetError('Invalid numeric state')
            result[key] = value
        return result
    try:
        value = json.loads(raw, object_pairs_hook=unique)
        if (type(value) is not dict or set(value) != {'version', 'known', 'held'}
                or type(value['version']) is not int or value['version'] != 1):
            raise BudgetError('Invalid numeric state')
        return _state(value['known'], value['held'])
    except (ValueError, TypeError, KeyError, UnicodeError, RecursionError):
        raise BudgetError('Invalid numeric state') from None


def recover_ownership(directory, *, verified=False):
    """Operator-only recovery AFTER verified shutdown of ALL native/container owners.

    Numeric storage cannot establish cross-kernel liveness. Never infer shutdown
    from age, a missing PID, equal amounts, or an unlocked native advisory lock.
    This removes only the empty fixed ownership claim; it never changes charges.
    """
    if verified is not True:
        raise BudgetError('Verified stopped-owner recovery required')
    directory = Path(directory).absolute()
    if os.name != 'posix' or any(p.is_symlink() for p in (directory, *directory.parents)):
        raise BudgetError('Unsafe recovery storage')
    fd = None
    dirfd = None
    try:
        import fcntl
        dirfd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        fd = os.open('budget.lock', os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dirfd)
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise BudgetError('Unsafe recovery storage')
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        os.rmdir('budget.owner', dir_fd=dirfd)
        os.fsync(dirfd)
    except OSError:
        raise BudgetError('Ownership recovery blocked') from None
    finally:
        if fd is not None:
            os.close(fd)
        if dirfd is not None:
            os.close(dirfd)


class _Capability:
    __slots__ = ('__weakref__',)


class Budget:
    """One process owns a persistent directory. Explicit close releases ownership.

    POSIX implementation; Windows is deliberately blocked until independently
    implemented/verified. Atomic empty-directory claim also excludes owners across
    Docker Desktop kernels where advisory locks do not interoperate. Crash leaves
    this claim blocked until explicit verified stopped-owner recovery.
    """
    def __init__(self, directory=DEFAULT_DIRECTORY, *, initial_known=None,
                 initial_held=None, verified=False):
        self._mutex = threading.RLock()
        self._fd = None
        self._claimidentity = None
        self._poisoned = False
        self._pid = os.getpid()
        self._tokens = {}
        self._completed = weakref.WeakKeyDictionary()
        self._directory = Path(directory).absolute()
        self._path = self._directory / 'budget.json'
        self._lockpath = self._directory / 'budget.lock'
        try:
            if os.name != 'posix':
                raise BudgetError('Storage platform unverified')
            import fcntl
            if any(p.is_symlink() for p in (self._directory, *self._directory.parents)):
                raise BudgetError('Unsafe accounting directory')
            self._dirfd = os.open(self._directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            self._diridentity = os.fstat(self._dirfd)
            self._writable(self._diridentity)
            self._fd = os.open('budget.lock', os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600, dir_fd=self._dirfd)
            fcntl.flock(self._fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self._lockidentity = os.fstat(self._fd)
            if not stat.S_ISREG(self._lockidentity.st_mode):
                raise BudgetError('Unsafe accounting ownership')
            os.mkdir('budget.owner', mode=0o700, dir_fd=self._dirfd)
            self._claimidentity = os.stat('budget.owner', dir_fd=self._dirfd, follow_symlinks=False)
            os.fsync(self._dirfd)
            if initial_known is not None:
                if verified is not True or initial_held is None or self._entry_exists('budget.json'):
                    raise BudgetError('Verified setup required')
                state = _state(initial_known, initial_held)
                self._write(state)
            else:
                if initial_held is not None:
                    raise BudgetError('Invalid setup')
                self._read()
            self._paused = bool(self._state['held'])
        except (OSError, BudgetError):
            self.close()
            raise BudgetError('Accounting unavailable; verified recovery required') from None

    @staticmethod
    def _writable(info):
        if not info.st_mode & 0o222:
            raise BudgetError('Accounting storage not writable')

    def _entry_exists(self, name):
        try:
            os.stat(name, dir_fd=self._dirfd, follow_symlinks=False)
            return True
        except FileNotFoundError:
            return False

    @staticmethod
    def _same(left, right):
        return (left.st_dev, left.st_ino) == (right.st_dev, right.st_ino)

    def _identity(self):
        current = self._directory.lstat()
        if not self._same(current, self._diridentity) or stat.S_ISLNK(current.st_mode):
            raise BudgetError('Accounting directory replaced')
        self._writable(os.fstat(self._dirfd))
        for name, expected in (('budget.lock', self._lockidentity), ('budget.owner', self._claimidentity)):
            current = os.stat(name, dir_fd=self._dirfd, follow_symlinks=False)
            if not self._same(current, expected) or stat.S_ISLNK(current.st_mode):
                raise BudgetError('Accounting ownership lost')

    def _read(self):
        fd = os.open('budget.json', os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=self._dirfd)
        try:
            info = os.fstat(fd)
            self._writable(info)
            if not stat.S_ISREG(info.st_mode) or info.st_size > 1_000_000:
                raise BudgetError('Invalid accounting state')
            with os.fdopen(fd, 'rb', closefd=False) as stream:
                raw = stream.read(1_000_001)
            self._state = _decode(raw)
            self._raw = raw
            self._ledgeridentity = info
        finally:
            os.close(fd)

    def _check(self):
        if self._poisoned or self._fd is None or os.getpid() != self._pid:
            raise BudgetError('Accounting ownership unavailable')
        try:
            import fcntl
            self._identity()
            fcntl.flock(self._fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            previous = self._raw
            self._read()
            if self._raw != previous:
                raise BudgetError('Accounting changed outside owner')
        except (OSError, BudgetError):
            self._poisoned = True
            raise BudgetError('Accounting ownership unavailable') from None

    def _replace_checked(self, source, written, raw):
        current = os.stat(source, dir_fd=self._dirfd, follow_symlinks=False)
        if not self._same(current, written):
            raise BudgetError('Accounting next file substituted')
        os.replace(source, 'budget.json', src_dir_fd=self._dirfd, dst_dir_fd=self._dirfd)
        os.fsync(self._dirfd)
        self._identity()
        self._read()
        canonical = os.stat('budget.json', dir_fd=self._dirfd, follow_symlinks=False)
        if (not self._same(self._ledgeridentity, written) or not self._same(canonical, written)
                or self._raw != raw):
            raise BudgetError('Accounting committed state substituted')
        self._identity()

    def _write(self, state):
        raw = (json.dumps(state, separators=(',', ':')) + '\n').encode('ascii')
        fd = None
        try:
            fd = os.open('budget.next', os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_NONBLOCK,
                         0o600, dir_fd=self._dirfd)
            written = os.fstat(fd)
            with os.fdopen(fd, 'wb', closefd=False) as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            self._replace_checked('budget.next', written, raw)
        except (OSError, BudgetError):
            self._poisoned = True
            raise BudgetError('Accounting durability uncertain') from None
        finally:
            if fd is not None:
                os.close(fd)

    @property
    def snapshot(self):
        with self._mutex:
            self._check()
            return _state(self._state['known'], self._state['held'])

    def reserve(self, full_bound):
        """Conditional seed only; caller must separately verify every billed dimension."""
        amount(full_bound)
        if not 0 < full_bound <= CONDITIONAL_SEED:
            raise BudgetError('Bound requires review')
        with self._mutex:
            self._check()
            if self._paused or self._state['known'] + sum(self._state['held']) + CONDITIONAL_SEED > PROJECT_ALLOWANCE:
                raise BudgetError('Admission blocked')
            token = _Capability()
            held = self._state['held'] + [CONDITIONAL_SEED]
            self._write(_state(self._state['known'], held))
            self._tokens[token] = len(held) - 1
            return token  # No permission returned until directory fsync succeeded.

    def settle(self, token, actual, *, verified=False):
        """Unknown actual (None) keeps hold. Verified numeric charge is study-independent."""
        if type(token) is not _Capability:
            raise BudgetError('Settlement authority unavailable')
        with self._mutex:
            self._check()
            if token in self._completed:
                if verified is True and actual == self._completed[token] and type(actual) is int:
                    return
                raise BudgetError('Mismatched settlement')
            if token not in self._tokens:
                raise BudgetError('Settlement authority unavailable')
            if actual is None:
                return
            amount(actual)
            if verified is not True:
                raise BudgetError('Verified charge required')
            index = self._tokens[token]
            held = self._state['held'].copy()
            reserve = held[index]
            known = self._state['known'] + actual
            if actual <= reserve:
                held.pop(index)
            # Over-reserve charge remains truthful; hold stays unresolved for reconciliation.
            self._write(_state(known, held))
            del self._tokens[token]
            if actual <= reserve:
                for other, slot in self._tokens.items():
                    if slot > index:
                        self._tokens[other] = slot - 1
            else:
                self._paused = True
            self._completed[token] = actual

    def reconcile(self, known, held, *, verified=False):
        """Operator asserts verified whole-project totals, never guesses hold identity.

        Invalidate all capabilities, including old callbacks, even if amounts match.
        Outstanding live operations must first be stopped/reconciled by the operator.
        """
        state = _state(known, held)
        with self._mutex:
            self._check()
            if verified is not True or known < self._state['known']:
                raise BudgetError('Verified monotonic reconciliation required')
            try:
                fd = os.open('budget.next', os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=self._dirfd)
            except FileNotFoundError:
                fd = None
            except OSError:
                raise BudgetError('Pending recovery blocked') from None
            if fd is not None:
                mutating = False
                try:
                    info = os.fstat(fd)
                    if not stat.S_ISREG(info.st_mode) or info.st_size > 1_000_000:
                        raise BudgetError('Pending recovery blocked')
                    with os.fdopen(fd, 'rb', closefd=False) as stream:
                        candidate_raw = stream.read(1_000_001)
                        candidate = _decode(candidate_raw)
                    if known < candidate['known']:
                        raise BudgetError('Pending known charges require reconciliation')
                    if candidate['known'] < self._state['known']:
                        raise BudgetError('Pending state would reduce known charges')
                    # Preserve complete pending charges AND holds before consuming
                    # their only durable copy. A crash before the final requested
                    # reconciliation must leave this conservative canonical state.
                    mutating = True
                    os.fsync(fd)
                    self._replace_checked('budget.next', info, candidate_raw)
                    self._tokens.clear()
                    self._completed.clear()
                    self._paused = bool(self._state['held'])
                except (OSError, BudgetError) as error:
                    if mutating or isinstance(error, OSError):
                        self._poisoned = True
                    raise BudgetError('Pending recovery durability uncertain') from None
                finally:
                    os.close(fd)
            self._write(state)
            self._tokens.clear()
            self._completed.clear()
            self._paused = bool(held)

    def close(self):
        with self._mutex:
            if self._claimidentity is not None and os.getpid() == self._pid:
                try:
                    info = os.stat('budget.owner', dir_fd=self._dirfd, follow_symlinks=False)
                    if (info.st_dev, info.st_ino) == (self._claimidentity.st_dev, self._claimidentity.st_ino):
                        os.rmdir('budget.owner', dir_fd=self._dirfd)
                        os.fsync(self._dirfd)
                except OSError:
                    pass  # Leftover claim intentionally requires verified recovery.
                self._claimidentity = None
            if self._fd is not None:
                os.close(self._fd)
                self._fd = None
            if hasattr(self, '_dirfd'):
                os.close(self._dirfd)
                del self._dirfd

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()
