"""Explicit backend-only credential loading. No network, logging or live authority."""
import os
from pathlib import Path
import stat

from backend.app.generation import HTTPXAdapter, Service

DEFAULT_ENV = Path(__file__).resolve().parents[2] / ".env"
MAX_ENV_BYTES = 65536


class ProviderConfigurationError(ValueError):
    """Fixed safe failure; never includes source lines, credentials or paths."""


def service_from_env_file(path=DEFAULT_ENV):
    """Build a disabled Service; possession of a credential grants no live authority.

    Only OPENROUTER_API_KEY is consumed. No shell evaluation, interpolation,
    os.environ mutation or inherited environment fallback is performed.
    """
    try:
        path = Path(path)
        if path.is_symlink():
            raise ValueError()
        flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        with os.fdopen(os.open(path, flags), "rb") as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode):
                raise ValueError()
            if os.name == "posix" and (info.st_uid != os.getuid() or info.st_mode & 0o077):
                raise ValueError()
            raw = stream.read(MAX_ENV_BYTES + 1)
        if len(raw) > MAX_ENV_BYTES:
            raise ValueError()
        text = raw.decode("utf-8")
        values = []
        for line in text.split("\n"):
            name, separator, value = line.removesuffix("\r").strip(" \t").removeprefix("export ").partition("=")
            if not separator or name.strip(" \t") != "OPENROUTER_API_KEY":
                continue
            value = value.strip(" \t")
            if value.startswith(('"', "'")):
                quote = value[0]
                end = value.find(quote, 1)
                if end < 0 or (value[end + 1:].strip(" \t") and not value[end + 1:].lstrip(" \t").startswith("#")):
                    raise ValueError()
                value = value[1:end]
            else:
                value = value.split(" #", 1)[0].rstrip(" \t")
            if not value or any(not 33 <= ord(c) <= 126 for c in value):
                raise ValueError()
            values.append(value)
        if len(values) != 1:
            raise ValueError()
        return Service(adapter=HTTPXAdapter(credential=values[0]))
    except (OSError, ValueError, TypeError):
        raise ProviderConfigurationError("Provider configuration unavailable.") from None
