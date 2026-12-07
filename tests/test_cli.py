"""Smoke tests for the command line surface.

Two things are worth pinning here.

First, a command that is not built yet must **fail**, not return an empty result. In a
screener an empty result reads as "no opportunities today", which is a wrong answer
dressed as a correct one. Each unimplemented command exits non-zero and names the
phase that will build it.

Second, user-facing text is Vietnamese. A Windows console defaults to a legacy code
page, so the CLI forces UTF-8 on its streams; without that the output is unreadable.
"""

from __future__ import annotations

import subprocess
import sys

import pytest
from typer.testing import CliRunner

from ptkt import __version__
from ptkt.cli import _PENDING, app

runner = CliRunner()


def test_version_flag():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert __version__ in result.stdout


def test_bare_invocation_shows_help_rather_than_doing_anything():
    result = runner.invoke(app, [])
    assert "Usage" in result.stdout


@pytest.mark.parametrize("command", sorted(_PENDING))
def test_unimplemented_commands_fail_loudly(command: str):
    """An unbuilt command must not look like a successful empty scan."""
    args = [command]
    # Commands with a required argument need a placeholder to reach the guard.
    if command == "ingest":
        args.append("vn")
    elif command == "analyze":
        args.append("VNM")
    elif command == "import-ref":
        args += ["qmv", "placeholder.csv"]

    result = runner.invoke(app, args)
    assert result.exit_code != 0, f"`ptkt {command}` must not exit 0 while unimplemented"
    combined = result.stdout + (result.stderr or "")
    assert "not implemented" in combined
    assert "Nothing was read and nothing was written" in combined


def test_config_runs_without_any_env_and_reports_what_is_missing(tmp_path):
    """A fresh clone must get a useful answer, not a traceback."""
    result = runner.invoke(app, ["config", "--env-file", str(tmp_path / "absent.env")])
    assert result.exit_code == 0
    assert "DATABASE_URL" in result.stdout
    assert "NAV_VND" in result.stdout


def test_config_never_prints_secret_values(tmp_path, monkeypatch):
    """`ptkt config` is meant to be pasteable into a bug report."""
    secret = "telegram-token-that-must-not-appear"
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", secret)
    monkeypatch.setenv("ANTHROPIC_API_KEY", "sk-ant-placeholder-value")
    result = runner.invoke(app, ["config", "--env-file", str(tmp_path / "absent.env")])
    assert result.exit_code == 0
    assert secret not in result.stdout
    assert "sk-ant-placeholder-value" not in result.stdout
    # The name is still reported, so provenance survives.
    assert "TELEGRAM_BOT_TOKEN" in result.stdout


def test_vietnamese_output_survives_a_subprocess():
    """Run the CLI as a real process, which is where a code page actually bites.

    CliRunner captures text in-process and so cannot catch an encoding problem. This
    spawns the module the way a user or the scheduler does.
    """
    completed = subprocess.run(
        [sys.executable, "-m", "ptkt.cli", "scan"],
        capture_output=True,
        check=False,
    )
    assert completed.returncode != 0
    # Decode strictly: a mangled byte sequence raises here instead of passing silently.
    text = (completed.stdout + completed.stderr).decode("utf-8")
    assert "Phase 2" in text
    # The em dash is the character that gets replaced under cp1252.
    assert "—" in text
