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

import pathlib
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


# --------------------------------------------------------------------------- #
# Commands that need a database say so, instead of producing a traceback
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("command", ["init-db", "db-status", ["migrate", "--apply"]])
def test_database_commands_name_the_missing_key(tmp_path, command):
    args = ([command] if isinstance(command, str) else list(command)) + [
        "--env-file",
        str(tmp_path / "absent.env"),
    ]
    result = runner.invoke(app, args)
    assert result.exit_code == 1
    combined = result.stdout + (result.stderr or "")
    assert "DATABASE_URL" in combined
    assert result.exception is None or isinstance(result.exception, SystemExit), (
        "a missing setting must not surface as a traceback"
    )


def test_migrate_dry_run_touches_nothing_and_mentions_the_schema_step(tmp_path):
    """Dry run is the default because these statements alter real price history."""
    result = runner.invoke(app, ["migrate", "--env-file", str(tmp_path / "absent.env")])
    assert result.exit_code == 0
    assert "Dry run" in result.stdout
    # It has to disclose that --apply creates the schema first, because that step is
    # what makes a fresh database work at all.
    assert "init-db" in result.stdout
    for name in ("001_drop_retention.sql", "002_add_market_interval.sql", "003_new_tables.sql"):
        assert name in result.stdout


def test_migrate_apply_creates_the_schema_before_running_the_files(monkeypatch, tmp_path):
    """⭐ Order is the fix for the fresh-install gap.

    001 and 002 only alter `ohlcv`; 003 never creates it. On a new database nothing
    had created it either, because no command called `init_db`. Running it first is
    what makes one path work for both a new database and the earlier project's.
    """
    calls: list[str] = []
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://u:p@localhost:5432/d")

    from ptkt.data import db as db_module

    monkeypatch.setattr(db_module, "get_engine", lambda url: object())  # noqa: ARG005
    monkeypatch.setattr(
        db_module,
        "init_db",
        lambda engine: (calls.append("init_db"), db_module.InitReport())[1],  # noqa: ARG005
    )
    monkeypatch.setattr(
        db_module, "count_rows", lambda engine, table: (calls.append("count"), 0)[1]  # noqa: ARG005
    )
    monkeypatch.setattr(
        db_module,
        "apply_migrations",
        lambda engine: (  # noqa: ARG005
            calls.append("apply_migrations"),
            [db_module.MigrationResult(name, True) for name in db_module.MIGRATIONS],
        )[1],
    )

    result = runner.invoke(app, ["migrate", "--apply", "--env-file", str(tmp_path / "a.env")])
    assert result.exit_code == 0, result.stdout + (result.stderr or "")
    assert calls.index("init_db") < calls.index("apply_migrations")


def test_migrate_apply_fails_when_ohlcv_disappears(monkeypatch, tmp_path):
    """A lost table must not be reported as success.

    `count_rows` returns None only for an absent relation, so before=100 and
    after=None means the table is gone. The first version compared the two and said
    nothing, then printed "All migrations applied." in green.
    """
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://u:p@localhost:5432/d")
    counts = iter([100, None])

    from ptkt.data import db as db_module

    monkeypatch.setattr(db_module, "get_engine", lambda url: object())  # noqa: ARG005
    monkeypatch.setattr(db_module, "init_db", lambda engine: db_module.InitReport())  # noqa: ARG005
    monkeypatch.setattr(db_module, "count_rows", lambda engine, table: next(counts))  # noqa: ARG005
    monkeypatch.setattr(
        db_module,
        "apply_migrations",
        lambda engine: [  # noqa: ARG005
            db_module.MigrationResult(name, True) for name in db_module.MIGRATIONS
        ],
    )

    result = runner.invoke(app, ["migrate", "--apply", "--env-file", str(tmp_path / "a.env")])
    assert result.exit_code == 1
    combined = result.stdout + (result.stderr or "")
    assert "does not exist now" in combined
    assert "All migrations applied" not in combined


# --------------------------------------------------------------------------- #
# Argument validation
# --------------------------------------------------------------------------- #

def test_ingest_rejects_a_count_below_one(tmp_path):
    """`--count 0` sliced [-0:], which in Python is the whole list.

    So asking for no sessions fetched about five of them.
    """
    result = runner.invoke(
        app, ["ingest", "vn", "--count", "0", "--env-file", str(tmp_path / "absent.env")]
    )
    assert result.exit_code == 1
    assert "at least 1" in result.stdout + (result.stderr or "")


def test_ingest_refuses_date_and_count_together(tmp_path):
    """They mean different things, so silently ignoring one is worse than refusing."""
    result = runner.invoke(
        app,
        [
            "ingest", "vn", "--date", "2026-12-08", "--count", "5",
            "--env-file", str(tmp_path / "absent.env"),
        ],
    )
    assert result.exit_code == 1
    assert "cannot be combined" in result.stdout + (result.stderr or "")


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


def test_resample_weekly_is_a_real_command():
    """KT06 screens on the weekly frame, so weekly bars have to exist in the database.

    `to_weekly` has existed in ptkt/data/resample.py since 2026-12-09 but nothing ever
    wrote its output: `sessions` and `partial` were not columns of `ohlcv`, so a
    resampled bar could not be stored without losing the one fact that distinguishes
    an in-progress week from a finished one. This command is the write path.
    """
    names = {command.name for command in app.registered_commands}
    assert "resample-weekly" in names
    assert "resample-weekly" not in _PENDING, "it is implemented, not pending"


def test_resample_weekly_is_not_wired_into_ingest():
    """⛔ Deliberate separation, pinned so a later turn does not read it as missing.

    Rebuilding the week a newly ingested session falls into means deciding how far
    back to re-read, and that rule has never been checked against a real calendar.
    Guessing it would silently produce weeks missing their first days. Phase 2 owns
    that decision; until then the rebuild is an explicit command.
    """
    source = (pathlib.Path(__file__).resolve().parent.parent / "ptkt" / "data" / "ingest.py").read_text(
        encoding="utf-8"
    )
    assert "to_weekly" not in source
    assert "resample" not in source.replace("# ", "")
