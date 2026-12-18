"""Command line entry point.

The CLI is the verification and operations surface. The Telegram bot is the surface
the user actually reads, but every number the bot sends must be reproducible from a
command here — that is what makes a wrong message traceable.

Commands that are not implemented yet fail loudly and name the phase that will build
them, rather than returning an empty result that looks like "no signals today".
"""

from __future__ import annotations

import logging
import sys
from datetime import date, timedelta
from typing import Annotated

import typer
from rich.console import Console
from rich.table import Table

from ptkt import __version__
from ptkt.config import Config, ConfigError


def _force_utf8_output() -> None:
    """Make stdout and stderr UTF-8 regardless of the console code page.

    A Windows console defaults to a legacy code page (cp1252 here), which turns
    Vietnamese diacritics and dashes into replacement characters. Most of this
    system's user-facing text is Vietnamese, so a mangled console is not cosmetic:
    it makes the output unreadable and untrustworthy. ``errors="replace"`` keeps a
    terminal that genuinely cannot render a glyph from crashing the process.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):  # pragma: no cover - redirected or closed stream
                pass


_force_utf8_output()


def _configure_logging() -> None:
    """Send the data layer's log lines to stderr.

    It reports repaired rows, dropped rows and unit mismatches that way, and those
    are facts about the market data, so they belong on screen rather than discarded.

    Called from the Typer callback rather than at import time: configuring the root
    logger is a decision for a program, not for a module, and `ptkt.cli` is imported
    by the test suite and will be imported by the bot.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        stream=sys.stderr,
    )


app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Screener and position-sizing engine for the KT06 and KT07 methods.",
)
console = Console()
err_console = Console(stderr=True)

# Phase numbers refer to the approved plan; see the session log in memory/sessions/.
_PENDING: dict[str, str] = {
    "scan": "Phase 2 — KT06 engine",
    "backtest": "Phase 3 — backtest and SQN",
    "analyze": "Phase 4 — KT07 engine",
    "recommend": "Phase 5 — decision layer",
    "push": "Phase 6 — Telegram push",
    "bot": "Phase 6 — Telegram bot",
    "schedule": "Phase 6 — scheduler",
    "import-ref": "Phase 9 — external reference adapters",
}


def _not_implemented(command: str) -> None:
    phase = _PENDING[command]
    err_console.print(
        f"[yellow]`ptkt {command}` is not implemented yet.[/] It is scheduled for {phase}.\n"
        "Nothing was read and nothing was written."
    )
    raise typer.Exit(code=2)


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"ptkt {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            callback=_version_callback,
            is_eager=True,
            help="Show the version and exit.",
        ),
    ] = False,
) -> None:
    """Screener and position-sizing engine for the KT06 and KT07 methods."""
    _configure_logging()


# --------------------------------------------------------------------------- #
# config
# --------------------------------------------------------------------------- #

@app.command("config")
def show_config(
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Show the resolved configuration and what is still missing.

    Prints the *names* of the environment variables that are set, never their values
    (AGENTS.md section 5), so this is safe to paste into a bug report.
    """
    try:
        cfg = Config.load(env_file)
    except ConfigError as exc:
        err_console.print(f"[red]{exc}[/]")
        raise typer.Exit(code=1) from exc

    settings = Table(title="Resolved settings", title_justify="left", show_lines=False)
    settings.add_column("Setting")
    settings.add_column("Value", overflow="fold")
    settings.add_row("time zone", cfg.db.local_tz_name)
    settings.add_row("sizing mode", cfg.risk.sizing_mode)
    settings.add_row("risk per trade (KT07)", f"{cfg.risk.risk_pct_per_trade:%}")
    settings.add_row("risk per unit (KT06)", f"{cfg.risk.risk_pct_per_unit:%}")
    settings.add_row("max weight per symbol", f"{cfg.risk.max_weight_per_symbol:%}")
    settings.add_row(
        "portfolio limits",
        f"{cfg.risk.max_units_per_symbol} units/symbol, "
        f"{cfg.risk.max_symbols} symbols, {cfg.risk.max_units_total} units total",
    )
    settings.add_row("ATR period", str(cfg.indicators.atr_period))
    settings.add_row(
        "Ichimoku",
        f"{cfg.indicators.tenkan}/{cfg.indicators.kijun}/{cfg.indicators.senkou_b}",
    )
    settings.add_row(
        "value area",
        f"{cfg.indicators.value_area_pct:%} over {cfg.indicators.value_area_rows} rows",
    )
    settings.add_row("VN source", cfg.vn.default_source)
    settings.add_row("price unit", f"{cfg.vn.price_unit} (x{cfg.vn.price_to_vnd} to VND)")
    settings.add_row(
        "CafeF",
        f"delay {cfg.cafef.request_delay_sec}s, backfill from {cfg.cafef.backfill_start}",
    )
    settings.add_row(
        "QMV", f"enabled={cfg.qmv.enabled}, nDay={cfg.qmv.nday}" if cfg.qmv.enabled else "disabled"
    )
    settings.add_row("crypto exchange", cfg.crypto.exchange)
    settings.add_row("LLM", f"{cfg.llm.model} effort={cfg.llm.effort} enabled={cfg.llm.enabled}")
    console.print(settings)

    readiness = Table(title="Readiness", title_justify="left")
    readiness.add_column("Capability")
    readiness.add_column("State")
    readiness.add_column("Blocking keys", overflow="fold")
    for label, check in (
        ("database", cfg.db.require),
        ("position sizing", cfg.risk.require_nav),
        ("Telegram chat", cfg.telegram.require_chat),
        ("Telegram push", cfg.telegram.require_push),
    ):
        try:
            check()
        except ConfigError as exc:
            keys = ", ".join(getattr(exc, "keys", []) or [])
            readiness.add_row(label, "[yellow]not ready[/]", keys)
        else:
            readiness.add_row(label, "[green]ready[/]", "")
    # The Anthropic SDK also accepts credentials from `ant auth login`, so a missing
    # ANTHROPIC_API_KEY is reported as unknown rather than as a failure.
    readiness.add_row(
        "Claude narration",
        "[green]key set[/]" if cfg.llm.api_key else "[yellow]no key in .env[/]",
        "" if cfg.llm.api_key else "ANTHROPIC_API_KEY, or run `ant auth login`",
    )
    console.print(readiness)

    keys = cfg.env_keys_used()
    console.print(
        f"\n[dim]Environment variables set ({len(keys)}), names only:[/] "
        + (", ".join(keys) if keys else "none")
    )


# --------------------------------------------------------------------------- #
# Pending commands
# --------------------------------------------------------------------------- #

# --------------------------------------------------------------------------- #
# Data layer
# --------------------------------------------------------------------------- #

def _load_config(env_file: str | None) -> Config:
    try:
        return Config.load(env_file)
    except ConfigError as exc:
        err_console.print(f"[red]{exc}[/]")
        raise typer.Exit(code=1) from exc


def _engine_or_exit(cfg: Config):
    from ptkt.data.db import get_engine

    try:
        url = cfg.db.require()
    except ConfigError as exc:
        err_console.print(f"[red]{exc}[/]")
        raise typer.Exit(code=1) from exc
    return get_engine(url)


def _retention_or_exit(engine, *, what: str) -> list[str]:
    """Names of attached retention policies, or exit 1 if that cannot be determined.

    "Could not check" is not "nothing attached". The first version caught every
    exception here and continued with an empty list, which meant a broken check let a
    1,270-request backfill write into a table that deletes its own history -- exactly
    the thing the check exists to prevent.
    """
    from ptkt.data.db import has_timescaledb, retention_policies

    try:
        if not has_timescaledb(engine):
            console.print(
                "[dim]timescaledb is not installed on this database, so no retention "
                "policy can exist.[/]"
            )
            return []
        return retention_policies(engine)
    except Exception as exc:  # noqa: BLE001 - reported and fatal, never swallowed
        err_console.print(
            f"[red]Could not determine whether a retention policy is attached: {exc}[/]\n"
            f"Refusing to {what}: a 300-day policy would delete history as fast as it "
            "is written. Fix the connection or the permissions and try again."
        )
        raise typer.Exit(code=1) from exc


def _parse_day(value: str, label: str) -> date:
    # date.fromisoformat, not datetime.strptime: a calendar date has no time and no
    # zone, so building a naive datetime here would be a detour through exactly the
    # type the DTZ lint rule exists to keep out of this codebase.
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        err_console.print(
            f"[red]{label}={value!r} is not a date. Use YYYY-MM-DD (AGENTS.md section 4.3).[/]"
        )
        raise typer.Exit(code=1) from exc


def _report_ingest(report, title: str) -> None:
    table = Table(title=title, title_justify="left")
    table.add_column("Measure")
    table.add_column("Value", justify="right")
    table.add_row("days requested", str(report.requested))
    table.add_row("sessions with data", str(report.sessions_with_data))
    table.add_row("days with no session", str(report.sessions_absent))
    if report.skipped_existing:
        table.add_row("already stored, skipped", str(report.skipped_existing))
    table.add_row("rows written", str(report.rows_written))
    table.add_row("distinct symbols", str(len(report.symbols_seen)))
    for exchange, count in sorted(report.exchanges.items()):
        table.add_row(f"  rows from {exchange}", str(count))
    console.print(table)

    for warning in report.warnings:
        err_console.print(f"[yellow]Warning:[/] {warning}")
    if report.failures:
        err_console.print(f"[red]{len(report.failures)} day(s) failed:[/]")
        for day, message in report.failures[:10]:
            err_console.print(f"  {day:%Y-%m-%d}: {message}")
        if len(report.failures) > 10:
            err_console.print(f"  ... and {len(report.failures) - 10} more")


@app.command()
def ingest(
    market: Annotated[str, typer.Argument(help="vn or crypto.")],
    source: Annotated[
        str | None, typer.Option("--source", help="cafef or fireant (VN only).")
    ] = None,
    day: Annotated[
        str | None, typer.Option("--date", help="A single session, YYYY-MM-DD.")
    ] = None,
    count: Annotated[
        int | None, typer.Option("--count", help="Number of recent weekdays to fetch.")
    ] = None,
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Fetch OHLCV into the database.

    CafeF is session-scoped: one request returns every symbol on the market, so this
    iterates over days rather than symbols. With neither --date nor --count it
    fetches the last two weekdays, which covers a late-published session.
    """
    if market not in ("vn", "crypto"):
        err_console.print(f"[red]market must be 'vn' or 'crypto', got {market!r}.[/]")
        raise typer.Exit(code=1)
    if market == "crypto":
        err_console.print(
            "[yellow]`ptkt ingest crypto` is not implemented yet.[/] "
            "It is scheduled for Phase 10 — crypto parity.\n"
            "Nothing was read and nothing was written."
        )
        raise typer.Exit(code=2)

    cfg = _load_config(env_file)
    chosen = source or cfg.vn.default_source
    if chosen != "cafef":
        err_console.print(
            f"[yellow]`--source {chosen}` is not implemented yet.[/] "
            "Only 'cafef' is available; FireAnt is scheduled for a later phase and "
            "only runs on a Windows machine with the FireAnt desktop app.\n"
            "Nothing was read and nothing was written."
        )
        raise typer.Exit(code=2)

    from ptkt.data.ingest import ingest_cafef_days
    from ptkt.data.sources._common import local_today, session_days

    if day is not None:
        if count is not None:
            err_console.print(
                "[red]--date and --count cannot be combined.[/] "
                "--date fetches exactly one session; --count fetches the most recent N."
            )
            raise typer.Exit(code=1)
        days = [_parse_day(day, "--date")]
    else:
        # `--count 0` used to slice `[-0:]`, which in Python is the whole list, so it
        # fetched about five sessions instead of none. A negative count was worse.
        if count is not None and count < 1:
            err_console.print(f"[red]--count must be at least 1, got {count}.[/]")
            raise typer.Exit(code=1)
        end = local_today(cfg.db.local_tz_name)
        span = count if count is not None else 2
        # Reach back far enough in calendar days to find `span` weekdays.
        start = end - timedelta(days=span * 2 + 7)
        days = session_days(start, end)[-span:]

    engine = _engine_or_exit(cfg)
    console.print(
        f"Fetching {len(days)} session(s) from CafeF, "
        f"{days[0]:%Y-%m-%d} to {days[-1]:%Y-%m-%d}."
    )
    report = ingest_cafef_days(
        engine,
        days,
        base_url=cfg.cafef.base_url,
        delay_sec=float(cfg.cafef.request_delay_sec),
        timeout_sec=float(cfg.cafef.timeout_sec),
        tz_name=cfg.db.local_tz_name,
        price_unit=cfg.vn.price_unit,
    )
    _report_ingest(report, "Ingest")
    if report.failures:
        raise typer.Exit(code=1)


@app.command()
def backfill(
    market: Annotated[str, typer.Argument(help="vn (only market supported).")] = "vn",
    start: Annotated[
        str | None, typer.Option("--start", help="First session, YYYY-MM-DD.")
    ] = None,
    end: Annotated[str | None, typer.Option("--end", help="Last session, YYYY-MM-DD.")] = None,
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Backfill deep history from CafeF, one session per request.

    Resumable: days already stored are skipped, so an interrupted run can simply be
    repeated. Fifteen years is roughly 3,900 requests against a free service, so
    CAFEF_REQUEST_DELAY_SEC applies between them.

    Run migration 001_drop_retention.sql first. With a 300-day retention policy
    still attached, the backfill and the policy fight each other.
    """
    if market != "vn":
        err_console.print(f"[red]backfill only supports market 'vn', got {market!r}.[/]")
        raise typer.Exit(code=1)

    cfg = _load_config(env_file)
    from ptkt.data.ingest import backfill_range
    from ptkt.data.sources import vn_cafef
    from ptkt.data.sources._common import local_today, session_days

    start_day = _parse_day(start or cfg.cafef.backfill_start, "--start")
    end_day = _parse_day(end, "--end") if end else local_today(cfg.db.local_tz_name)
    if start_day > end_day:
        err_console.print(f"[red]--start {start_day} is after --end {end_day}.[/]")
        raise typer.Exit(code=1)

    # Measured 2026-12-09: the archive starts at 2022-01-13. Requesting earlier dates
    # is not an error, but it is thousands of certain 404s, so say so and move the
    # start rather than spending the requests.
    if start_day < vn_cafef.EARLIEST_SESSION:
        wasted = len(session_days(start_day, vn_cafef.EARLIEST_SESSION)) - 1
        err_console.print(
            f"[yellow]CafeF's oldest session is {vn_cafef.EARLIEST_SESSION:%Y-%m-%d} "
            f"(measured 2026-12-09).[/] Starting from {start_day:%Y-%m-%d} would spend "
            f"about {wasted} request(s) on guaranteed 404s, so the start moves to "
            f"{vn_cafef.EARLIEST_SESSION:%Y-%m-%d}.\n"
            "For history before that, use FireAnt on a Windows machine."
        )
        start_day = vn_cafef.EARLIEST_SESSION

    engine = _engine_or_exit(cfg)

    # Refuse to spend thousands of requests filling a table that deletes history.
    attached = _retention_or_exit(engine, what="backfill")
    if attached:
        err_console.print(
            "[red]A retention policy is still attached to: "
            f"{', '.join(attached)}.[/]\n"
            "It would delete the history as fast as this backfill writes it. "
            "Apply ptkt/data/migrations/001_drop_retention.sql first."
        )
        raise typer.Exit(code=1)

    console.print(
        f"Backfilling {start_day:%Y-%m-%d} to {end_day:%Y-%m-%d} "
        f"with {cfg.cafef.request_delay_sec}s between requests. Interrupt and re-run to resume."
    )
    report = backfill_range(
        engine,
        start_day,
        end_day,
        base_url=cfg.cafef.base_url,
        delay_sec=float(cfg.cafef.request_delay_sec),
        timeout_sec=float(cfg.cafef.timeout_sec),
        tz_name=cfg.db.local_tz_name,
        price_unit=cfg.vn.price_unit,
    )
    _report_ingest(report, "Backfill")
    if report.failures:
        raise typer.Exit(code=1)


@app.command("probe-source")
def probe_source(
    days: Annotated[
        str,
        typer.Argument(help="Comma-separated dates to try, YYYY-MM-DD."),
    ],
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Ask CafeF for specific sessions and report what came back.

    Touches no database. This is how to measure how far back the archive reaches
    before committing to a backfill range, and how to tell a holiday (404) from an
    outage (anything else).
    """
    cfg = _load_config(env_file)
    from ptkt.data.sources import vn_cafef

    table = Table(title="CafeF probe", title_justify="left")
    table.add_column("Session")
    table.add_column("Present")
    table.add_column("Rows", justify="right")
    table.add_column("Exchanges")
    table.add_column("Median close", justify="right")

    http = vn_cafef.make_session(float(cfg.cafef.timeout_sec))
    any_error = False
    for raw in [part.strip() for part in days.split(",") if part.strip()]:
        probe_day = _parse_day(raw, "date")
        try:
            result = vn_cafef.fetch_session(
                probe_day,
                session=http,
                base_url=cfg.cafef.base_url,
                timeout=float(cfg.cafef.timeout_sec),
                tz_name=cfg.db.local_tz_name,
            )
        except vn_cafef.CafefError as exc:
            any_error = True
            table.add_row(f"{probe_day:%Y-%m-%d}", "[red]error[/]", "-", str(exc), "-")
            continue
        if not result.present:
            table.add_row(
                f"{probe_day:%Y-%m-%d}", "[yellow]no session[/]", "0", "(404)", "-"
            )
            continue
        closes = result.frame["close"].astype(float)
        table.add_row(
            f"{probe_day:%Y-%m-%d}",
            "[green]yes[/]",
            str(result.rows),
            ", ".join(f"{k}:{v}" for k, v in sorted(result.exchanges.items())),
            f"{closes.median():,.2f}" if not closes.empty else "-",
        )
        for problem in vn_cafef.check_price_unit(result.frame, cfg.vn.price_unit):
            err_console.print(f"[yellow]Warning:[/] {problem}")

    console.print(table)
    console.print(
        f"[dim]Prices are reported in the source's own unit; PRICE_UNIT={cfg.vn.price_unit}.[/]"
    )
    if any_error:
        raise typer.Exit(code=1)


def _print_init_report(report) -> None:
    table = Table(title="Schema", title_justify="left")
    table.add_column("Measure")
    table.add_column("Value", overflow="fold")
    table.add_row("tables present", f"{len(report.tables)}: {', '.join(report.tables)}")
    # ⭐ Name the partitions rather than asserting a boolean. Someone running this
    # has to be able to see which timeframes their database can actually store: a
    # bar whose interval has no partition is refused by PostgreSQL, so a missing
    # name here is the explanation for an insert that fails later.
    table.add_row(
        "ohlcv partitions",
        f"[green]{', '.join(report.partitions)}[/]"
        if report.partitions
        else "[red]none -- ohlcv cannot accept any bar[/]",
    )
    table.add_row(
        "retention policies",
        "[green]none[/]" if not report.retention else f"[red]{', '.join(report.retention)}[/]",
    )
    console.print(table)


@app.command("init-db")
def init_db_command(
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Create the schema on a fresh database. Safe to re-run.

    ⭐ This is the only command that can create `ohlcv` and its per-interval
    partitions. The migration files cannot: 001 and 002 only alter a table that
    already exists, and 003 creates the nine supporting tables but not `ohlcv`. So
    this is the first command to run against a new database, before
    `ptkt migrate --apply`.

    Plain PostgreSQL: `ohlcv` is partitioned by interval, one physical table per
    timeframe. It creates nothing destructive and attaches no retention policy; it
    also detaches one if it finds the TimescaleDB extension and a policy on it.
    """
    cfg = _load_config(env_file)
    engine = _engine_or_exit(cfg)
    from ptkt.data.db import UnpartitionedOhlcv, init_db

    try:
        report = init_db(engine)
    except UnpartitionedOhlcv as exc:
        # Reported as an instruction, not a traceback: the operator has to choose
        # between a fresh database and a dump-and-reload, and only they can.
        err_console.print(f"[red]{exc}[/]")
        raise typer.Exit(code=1) from exc
    _print_init_report(report)
    if report.retention:
        err_console.print(
            "[red]A retention policy is still attached.[/] Run `ptkt migrate --apply`."
        )
        raise typer.Exit(code=1)
    console.print("[green]Schema is ready.[/] Next: `ptkt migrate --apply`.")


@app.command()
def migrate(
    apply: Annotated[
        bool, typer.Option("--apply", help="Actually run the migrations.")
    ] = False,
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Show, or apply, the schema migrations in order.

    Prints the SQL and changes nothing unless --apply is passed. These statements
    alter a table that may hold your own price history, so seeing them first is the
    default rather than an option.

    With --apply, `init_db()` runs first. That is not a convenience: on a database
    that does not yet have `ohlcv`, 001 and 002 have nothing to alter, and before they
    were guarded the first of them failed and stopped the run. Creating the schema
    first makes one path work for both a fresh database and the earlier project's.

    Order matters after that. 001 removes the 300-day retention policy, and until that
    is gone a backfill is writing into a table that deletes its own history.
    """
    cfg = _load_config(env_file)
    from ptkt.data.db import MIGRATIONS, apply_migrations, count_rows, init_db, migration_sql

    if not apply:
        console.print(
            "[yellow]Dry run.[/] Nothing was executed. Re-run with [bold]--apply[/] to "
            "run these against the database.\n"
            "With --apply, the schema is created first (the same work as "
            "[bold]ptkt init-db[/]), then these files run in order.\n"
        )
        for name in MIGRATIONS:
            console.print(f"[bold cyan]── {name} ──[/]")
            console.print(migration_sql(name).rstrip())
            console.print()
        return

    engine = _engine_or_exit(cfg)

    console.print("Creating the schema first (init-db)...")
    _print_init_report(init_db(engine))

    before = count_rows(engine, "ohlcv")
    console.print(
        f"Rows in `ohlcv` before: {before if before is not None else 'table does not exist yet'}"
    )

    results = apply_migrations(engine)

    table = Table(title="Migrations", title_justify="left")
    table.add_column("File")
    table.add_column("Result")
    table.add_column("Detail", overflow="fold")
    for result in results:
        table.add_row(
            result.name,
            "[green]applied[/]" if result.applied else "[red]failed[/]",
            result.error or "",
        )
    for name in MIGRATIONS[len(results):]:
        table.add_row(name, "[dim]not reached[/]", "")
    console.print(table)

    after = count_rows(engine, "ohlcv")
    console.print(
        f"Rows in `ohlcv` after:  {after if after is not None else 'table does not exist'}"
    )
    # `count_rows` returns None only when the relation is absent, so a table that was
    # there before and is gone now is a lost table, not an unreadable one. The first
    # version treated any None as "no information" and printed success in green.
    if before is not None and after is None:
        err_console.print(
            "[red]`ohlcv` existed before these migrations and does not exist now.[/] "
            "Stop and investigate; no migration may remove that table."
        )
        raise typer.Exit(code=1)
    if before is not None and after is not None and after != before:
        err_console.print(
            f"[red]Row count changed: {before} -> {after}.[/] "
            "No migration should add or remove a price bar; investigate before continuing."
        )
        raise typer.Exit(code=1)

    if any(not result.applied for result in results):
        raise typer.Exit(code=1)
    console.print("[green]All migrations applied.[/] Next: `ptkt db-status`.")


@app.command("db-status")
def db_status(
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Report how much history is stored and whether anything is deleting it.

    Run this before trusting a backtest. If the oldest bar is about 300 days old,
    the earlier project's retention policy has already removed the deep history.
    """
    cfg = _load_config(env_file)
    engine = _engine_or_exit(cfg)
    from ptkt.data.db import history_span

    attached = _retention_or_exit(engine, what="report on stored history")

    if attached:
        err_console.print(
            f"[red]Retention policy still attached to: {', '.join(attached)}[/] — "
            "apply migrations/001_drop_retention.sql."
        )
    else:
        console.print("[green]No retention policy attached.[/]")

    span = history_span(engine, market="vn", interval="1D")
    if span.empty:
        console.print("[yellow]No VN daily bars stored yet.[/]")
        return

    table = Table(title="Stored history (vn, 1D)", title_justify="left")
    table.add_column("Measure")
    table.add_column("Value", justify="right")
    table.add_row("symbols", str(len(span)))
    table.add_row("oldest bar", str(span["first_ts"].min()))
    table.add_row("newest bar", str(span["last_ts"].max()))
    table.add_row("total bars", str(int(span["bars"].sum())))
    table.add_row("median bars/symbol", f"{span['bars'].median():.0f}")
    enough = int((span["bars"] >= cfg.gates.min_bars_daily).sum())
    table.add_row(f"symbols with >= {cfg.gates.min_bars_daily} bars", str(enough))
    console.print(table)
    if enough == 0:
        err_console.print(
            f"[yellow]No symbol has the {cfg.gates.min_bars_daily} bars the KT07 gate "
            "requires. Backfill before scanning.[/]"
        )


@app.command("resample-weekly")
def resample_weekly(
    market: Annotated[str, typer.Option("--market", help="Market to resample.")] = "vn",
    keep_partial: Annotated[
        bool,
        typer.Option(
            "--keep-partial/--no-keep-partial",
            help="Write the in-progress week too. Scanning wants it; a backtest does not.",
        ),
    ] = True,
    env_file: Annotated[str | None, typer.Option("--env-file", help="Path to a .env file.")] = None,
) -> None:
    """Rebuild the weekly bars (`interval='1W'`) from the stored daily bars.

    KT06 screens on the weekly frame and enters on the daily one, so both have to
    exist. `ohlcv` stores them in separate partitions (`ohlcv_1d`, `ohlcv_1w`).

    Explicit and re-runnable rather than automatic. ⛔ It is deliberately **not**
    attached to `ingest`: deciding how far back a single new session has to re-read
    to rebuild the week it falls in is a Phase 2 question, and guessing it now would
    bake in a rule nobody has checked. Run this after an ingest or a backfill.

    `--no-keep-partial` drops the week that is still filling, which is what a
    backtest wants: an in-progress week has fewer sessions than it will end with, and
    treating it as finished is a look-ahead.
    """
    cfg = _load_config(env_file)
    engine = _engine_or_exit(cfg)
    from ptkt.data.db import query_ohlcv, upsert_ohlcv
    from ptkt.data.resample import to_weekly

    _retention_or_exit(engine, what="rebuild weekly bars")

    # Full history on purpose: this is the deep-read path, the opposite of `scan`.
    # A week is built from its own sessions, so a short read would silently produce
    # weeks that are missing days.
    daily = query_ohlcv(engine, market=market, interval="1D")
    if daily.empty:
        err_console.print(
            f"[yellow]No daily bars stored for market {market!r}. "
            "Run `ptkt ingest` or `ptkt backfill` first.[/]"
        )
        raise typer.Exit(code=1)

    weekly = to_weekly(daily, keep_partial=keep_partial)
    written = upsert_ohlcv(engine, weekly)

    table = Table(title="Weekly resample", title_justify="left")
    table.add_column("Measure")
    table.add_column("Value")
    table.add_row("daily bars read", str(len(daily)))
    table.add_row("symbols", str(daily["symbol"].nunique()))
    table.add_row("weekly bars written", str(written))
    if "partial" in weekly.columns and not weekly.empty:
        table.add_row("of which still partial", str(int(weekly["partial"].sum())))
    console.print(table)
    console.print("[green]Weekly bars rebuilt.[/]")


@app.command()
def scan(
    market: Annotated[str, typer.Option("--market", help="vn or crypto.")] = "vn",
    signal: Annotated[str | None, typer.Option("--signal", help="Comma-separated KT06 signal kinds.")] = None,
    stage: Annotated[str | None, typer.Option("--stage", help="Restrict to a KT06 market stage.")] = None,
) -> None:
    """Screen the market for KT06 entry signals."""
    _not_implemented("scan")


@app.command()
def analyze(symbol: Annotated[str, typer.Argument(help="Symbol or crypto pair.")]) -> None:
    """Run the full KT06 plus KT07 analysis for one symbol."""
    _not_implemented("analyze")


@app.command()
def backtest(
    scenarios: Annotated[str, typer.Option("--scenarios", help="all, or a comma-separated subset.")] = "all",
    bottom_only: Annotated[
        bool, typer.Option("--bottom-only", help="Only enter in the bottom stage.")
    ] = False,
) -> None:
    """Run the entry/exit scenario matrix and report SQN."""
    _not_implemented("backtest")


@app.command()
def recommend(
    nav: Annotated[int | None, typer.Option("--nav", help="Override NAV_VND for this run.")] = None,
    sizing: Annotated[str | None, typer.Option("--sizing", help="min, kt06 or kt07.")] = None,
) -> None:
    """Turn signals into sized positions with stops and take-profit zones."""
    _not_implemented("recommend")


@app.command("import-ref")
def import_ref(
    source: Annotated[str, typer.Argument(help="vnof or qmv.")],
    path: Annotated[str, typer.Argument(help="File to import.")],
) -> None:
    """Import hand-exported VNOrderFlow or QMV data."""
    _not_implemented("import-ref")


@app.command()
def push(
    dry_run: Annotated[
        bool, typer.Option("--dry-run", help="Print the messages instead of sending them.")
    ] = True,
) -> None:
    """Send qualifying setups to the Telegram channel.

    ``--dry-run`` defaults to true: the channel is read by other people, so sending
    is never the accidental outcome of running this command.
    """
    _not_implemented("push")


@app.command()
def bot() -> None:
    """Run the Telegram bot (long polling)."""
    _not_implemented("bot")


@app.command()
def schedule() -> None:
    """Run the scheduler that drives ingest, scan and push."""
    _not_implemented("schedule")


if __name__ == "__main__":
    app()
