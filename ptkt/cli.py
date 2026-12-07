"""Command line entry point.

The CLI is the verification and operations surface. The Telegram bot is the surface
the user actually reads, but every number the bot sends must be reproducible from a
command here — that is what makes a wrong message traceable.

Commands that are not implemented yet fail loudly and name the phase that will build
them, rather than returning an empty result that looks like "no signals today".
"""

from __future__ import annotations

import sys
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

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Screener and position-sizing engine for the KT06 and KT07 methods.",
)
console = Console()
err_console = Console(stderr=True)

# Phase numbers refer to the approved plan; see the session log in memory/sessions/.
_PENDING: dict[str, str] = {
    "ingest": "Phase 1 — data layer",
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
    settings.add_row("VN source", f"{cfg.vn.default_source} ({cfg.vn.vnstock_source})")
    settings.add_row("price unit", f"{cfg.vn.price_unit} (x{cfg.vn.price_to_vnd} to VND)")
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

@app.command()
def ingest(
    market: Annotated[str, typer.Argument(help="vn or crypto.")],
    source: Annotated[str | None, typer.Option("--source", help="vnstock or fireant (VN only).")] = None,
    count: Annotated[int | None, typer.Option("--count", help="Number of daily bars to fetch.")] = None,
    symbols: Annotated[str | None, typer.Option("--symbols", help="Comma-separated symbols.")] = None,
) -> None:
    """Fetch OHLCV into the database."""
    _not_implemented("ingest")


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
