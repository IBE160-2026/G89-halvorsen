"""App-owned private scratch and identity-aware startup orphan cleanup only."""
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile

import psutil

from backend.app.pdf_ipc import PdfFailure, MAX_INPUT_BYTES, decode, validate_owner


def default_root():
    # No project/demo/cost path participates in scratch deletion.
    suffix = str(os.getuid()) if hasattr(os, "getuid") else "local"
    return Path(tempfile.gettempdir()) / ("study-buddy-pdf-" + suffix)


class PdfScratch:
    def __init__(self, root=None):
        self.root = Path(root) if root is not None else default_root()
        self.owned = set()
        self.orphans = set()

    def start(self):
        if self.root.is_symlink():
            raise PdfFailure("cleanup")
        self.root.mkdir(mode=0o700, parents=True, exist_ok=True)
        if hasattr(os, "getuid") and self.root.stat().st_uid != os.getuid():
            raise PdfFailure("cleanup")
        self.root.chmod(0o700)
        self.retry_orphans(discover=True)

    def retry_orphans(self, *, discover=False):
        candidates = set(self.root.glob("job-*")) if discover else set(self.orphans)
        for directory in candidates:
            if directory.is_symlink() or not directory.is_dir():
                self.orphans.discard(directory)
                continue
            try:
                marker = directory / "owner.json"
                info = marker.lstat()
                if not stat.S_ISREG(info.st_mode) or info.st_size > 512:
                    continue
                owner = validate_owner(decode(marker.read_bytes(), 512))
                try:
                    process = psutil.Process(owner["pid"])
                    live = (process.is_running() and process.create_time() == owner["created"]
                            and process.status() != psutil.STATUS_ZOMBIE)
                except psutil.NoSuchProcess:
                    live = False
                if live:
                    self.orphans.discard(directory)
                    continue
                # Remember verified ownership before any deletion can fail.
                self.orphans.add(directory)
                self._delete(directory)
                self.orphans.discard(directory)
            except (OSError, ValueError, PdfFailure, psutil.Error):
                # Invalid/unreadable markers never grant deletion authority.
                continue

    def allocate(self):
        directory = Path(tempfile.mkdtemp(prefix="job-", dir=self.root))
        self.owned.add(directory)
        return directory

    def write_owner(self, directory):
        if directory not in self.owned:
            raise PdfFailure("cleanup")
        process = psutil.Process()
        (directory / "owner.json").write_text(json.dumps({"pid": process.pid, "created": process.create_time()}))

    def _delete(self, directory):
        # Keep the ownership proof until every raw payload is gone. A partial
        # deletion remains identifiable after a crash/restart, without child finally.
        for entry in sorted(directory.iterdir()):
            if entry.name == "owner.json":
                continue
            if entry.is_dir() and not entry.is_symlink():
                shutil.rmtree(entry)
            else:
                entry.unlink()
        marker = directory / "owner.json"
        proof = marker.read_bytes() if marker.is_file() and not marker.is_symlink() else None
        marker.unlink(missing_ok=True)
        try:
            directory.rmdir()
        except OSError:
            # Preserve verified ownership when only the final directory removal
            # fails, so startup/maintenance can retry after a restart as well.
            if proof is not None:
                marker.write_bytes(proof)
            raise

    def release(self, directory):
        if directory not in self.owned:
            raise PdfFailure("cleanup")
        self._delete(directory)
        self.owned.remove(directory)


async def copy_input(source, directory):
    import asyncio
    import stat
    total = 0
    # Reject FIFO/device/directory before open; O_NONBLOCK also closes a path
    # replacement race on POSIX. Revalidate the opened identity before any read.
    before = os.stat(source, follow_symlinks=False)
    if not stat.S_ISREG(before.st_mode):
        raise PdfFailure("unsupported")
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    descriptor = os.open(source, flags)
    with os.fdopen(descriptor, "rb") as original, open(directory / "input.pdf", "xb") as owned:
        info = os.fstat(original.fileno())
        if (not stat.S_ISREG(info.st_mode)
                or (info.st_dev, info.st_ino) != (before.st_dev, before.st_ino)):
            raise PdfFailure("unsupported")
        if info.st_size > MAX_INPUT_BYTES:
            raise PdfFailure("input-limit")
        while chunk := original.read(65536):
            total += len(chunk)
            if total > MAX_INPUT_BYTES:
                raise PdfFailure("input-limit")
            owned.write(chunk)
            del chunk
            await asyncio.sleep(0)
        if total != info.st_size:
            raise PdfFailure("damaged")
