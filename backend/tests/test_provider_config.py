"""Synthetic offline checks only. Never open the checkout's real .env."""
import os
from pathlib import Path
import socket
import subprocess
import sys

import pytest

from backend.app import main, provider_config

SYNTHETIC = "owned-synthetic-provider-credential"


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def denied(*args, **kwargs):
        pytest.fail("Unexpected network operation")
    monkeypatch.setattr(socket.socket, "connect", denied)
    monkeypatch.setattr(socket, "getaddrinfo", denied)


def env_file(tmp_path, text):
    path = tmp_path / ".env"
    path.write_text(text)
    path.chmod(0o600)
    return path


@pytest.mark.parametrize("assignment", [
    "OPENROUTER_API_KEY={}", 'OPENROUTER_API_KEY="{}"',
    "OPENROUTER_API_KEY='{}' # local comment", "export OPENROUTER_API_KEY = {} # comment",
])
def test_credential_reaches_only_disabled_backend_adapter(tmp_path, assignment, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "owned-other-credential")
    path = env_file(tmp_path, "# comment\nUNRELATED=ignored\n" + assignment.format(SYNTHETIC) + "\n")
    service = provider_config.service_from_env_file(path)
    assert service.adapter._credential == SYNTHETIC
    assert not service.adapter._live_authorized
    assert not service.configuration.enabled
    assert not service.adapter.available(service.configuration)
    assert service.evidence is None and service.budget is None
    assert SYNTHETIC not in repr(service)
    assert os.environ["OPENROUTER_API_KEY"] == "owned-other-credential"


@pytest.mark.parametrize("text", [
    "", "UNRELATED=only", "OPENROUTER_API_KEY=", 'OPENROUTER_API_KEY=""',
    'OPENROUTER_API_KEY="unterminated', 'OPENROUTER_API_KEY="owned" trailing',
    "OPENROUTER_API_KEY=owned bad", "OPENROUTER_API_KEY=owned\x00bad",
    "OPENROUTER_API_KEY=owned\nOPENROUTER_API_KEY=duplicate",
    "OPENROUTER_API_KEY=ownedé", "OPENROUTER_API_KEY=owned\x85tail",
    "OPENROUTER_API_KEY=owned\x85", "OPENROUTER_API_KEY=owned\x0btail",
])
def test_invalid_file_has_only_safe_error(tmp_path, text, capsys, caplog, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", SYNTHETIC)
    with pytest.raises(provider_config.ProviderConfigurationError) as error:
        provider_config.service_from_env_file(env_file(tmp_path, text))
    assert str(error.value) == "Provider configuration unavailable."
    assert capsys.readouterr() == ("", "") and not caplog.text


@pytest.mark.parametrize("case", ["missing", "directory", "symlink", "public", "oversized", "encoding", "fifo"])
def test_unsafe_inputs_rejected_without_dumping_contents(tmp_path, case):
    if os.name != "posix" and case in {"fifo", "public"}:
        pytest.skip("POSIX filesystem contract")
    path = tmp_path / ".env"
    if case == "directory":
        path.mkdir()
    elif case == "symlink":
        path.symlink_to(tmp_path / "absent")
    elif case == "fifo":
        os.mkfifo(path, 0o600)
    elif case != "missing":
        path = env_file(tmp_path, "OPENROUTER_API_KEY=" + SYNTHETIC)
        if case == "public":
            path.chmod(0o644)
        elif case == "oversized":
            path.write_bytes(b"#" * (provider_config.MAX_ENV_BYTES + 1))
        elif case == "encoding":
            path.write_bytes(b"\xff")
    with pytest.raises(provider_config.ProviderConfigurationError, match="^Provider configuration unavailable.$"):
        provider_config.service_from_env_file(path)


@pytest.mark.skipif(os.name != "posix", reason="POSIX ownership contract")
def test_other_file_owner_is_rejected(tmp_path, monkeypatch):
    path = env_file(tmp_path, "OPENROUTER_API_KEY=" + SYNTHETIC)
    original = os.fstat
    def other_owner(fd):
        info = list(original(fd))
        info[4] += 1
        return os.stat_result(info)
    monkeypatch.setattr(provider_config.os, "fstat", other_owner)
    with pytest.raises(provider_config.ProviderConfigurationError, match="^Provider configuration unavailable.$"):
        provider_config.service_from_env_file(path)


@pytest.mark.parametrize("valid", [True, False])
@pytest.mark.parametrize("explicit", [True, False])
def test_offline_cli_never_launches_server_or_prints_key(tmp_path, monkeypatch, capsys, caplog, valid, explicit):
    path = env_file(tmp_path, "OPENROUTER_API_KEY=" + (SYNTHETIC if valid else ""))
    monkeypatch.setattr(main, "BUILD", tmp_path / "frontend/dist")
    monkeypatch.setattr(main.uvicorn, "Config", lambda *a, **k: pytest.fail("Unexpected server construction"))
    args = ["study-buddy", "--check-provider-config"] + ([str(path)] if explicit else [])
    monkeypatch.setattr(sys, "argv", args)
    assert main.main() == (0 if valid else 1)
    output = capsys.readouterr()
    assert SYNTHETIC not in output.out + output.err + caplog.text
    assert str(path) not in output.out + output.err
    assert not output.err and not caplog.text
    assert ("Live access disabled" in output.out) is valid


@pytest.mark.parametrize("valid", [True, False])
def test_documented_module_command_offline_in_subprocess(tmp_path, valid):
    path = env_file(tmp_path, "OPENROUTER_API_KEY=" + (SYNTHETIC if valid else ""))
    (tmp_path / "sitecustomize.py").write_text(
        "import socket\n"
        "def deny(*args, **kwargs): raise RuntimeError('Network denied')\n"
        "socket.socket.connect = socket.socket.connect_ex = socket.socket.sendto = deny\n"
        "socket.getaddrinfo = socket.gethostbyname = deny\n"
    )
    root = Path(__file__).resolve().parents[2]
    result = subprocess.run(
        [sys.executable, "-m", "backend.app.main", "--check-provider-config", str(path)],
        cwd=tmp_path, env={"PYTHONPATH": os.pathsep.join((str(tmp_path), str(root))),
                          "PYTHONDONTWRITEBYTECODE": "1"},
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == (0 if valid else 1)
    assert ("Live access disabled" in result.stdout) is valid
    assert not result.stderr and SYNTHETIC not in result.stdout
