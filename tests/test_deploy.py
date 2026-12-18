"""Tests for the deployment artifacts under deploy/.

⚠️ These are the only mechanical check those files get. There is no docker on the
development machine (measured 2026-12-10: ``command -v docker`` is empty), so the
Dockerfile has never been built and the compose file has never been run. Parsing
and asserting on their contents is weaker than running them -- it cannot catch a
wrong base image or a broken healthcheck command -- but it does catch the
mistakes that are mistakes no matter what the runtime does: a secret in the build
context, a database published to the Internet, a dependency that does not wait
for the database, an unbounded log.

Each assertion below corresponds to a specific failure in the earlier projects
under materials/, named in the test it belongs to. Running these artifacts for
real is gate G1, docs/rollout-plan.md section 2.
"""

from __future__ import annotations

from pathlib import Path

import pytest

yaml = pytest.importorskip(
    "yaml",
    reason="PyYAML is a dev dependency: pip install -e '.[dev]'",
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DEPLOY = REPO_ROOT / "deploy"
COMPOSE_PATH = DEPLOY / "docker-compose.yml"
DOCKERFILE_PATH = DEPLOY / "Dockerfile"
DOCKERIGNORE_PATH = REPO_ROOT / ".dockerignore"


@pytest.fixture(scope="module")
def compose() -> dict:
    """The compose file, parsed.

    Parsed rather than grepped on purpose. A YAML file that cannot be run here
    and also cannot be parsed here would have no check at all, and a typo in it
    would surface for the first time on the VPS.
    """
    return yaml.safe_load(COMPOSE_PATH.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def dockerfile() -> str:
    return DOCKERFILE_PATH.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def dockerignore_patterns() -> list[str]:
    lines = DOCKERIGNORE_PATH.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.strip().startswith("#")]


# ── .dockerignore ────────────────────────────────────────────────────────────


@pytest.mark.parametrize("pattern", [".env", "materials/", ".venv/", ".git/", "*.7z"])
def test_dockerignore_excludes_what_must_never_enter_an_image(pattern, dockerignore_patterns):
    """⭐ The two that matter most are `.env` and `materials/`.

    .gitignore does NOT apply to a Docker build context. Two files on this disk
    hold real credentials -- materials/stock-screener/login_api.txt, a captured
    login with UserName=, Password= and ASP.NET_SessionId, and
    materials/stock-screener/.env.debug.7z, an archive of env files -- and git
    refuses them only because .gitignore lists them. `docker build` reads none of
    that. Without these patterns those secrets are copied into the build context
    and can be baked into an image layer, and an image is far more likely to
    reach a registry than this repository is to reach a remote.

    The rest is size: the context measured 275 MB without this file against
    roughly 3 MB of source.
    """
    assert pattern in dockerignore_patterns


# ── Dockerfile ───────────────────────────────────────────────────────────────


def test_base_image_is_slim_and_not_alpine(dockerfile):
    """pandas and numpy publish no musl wheels for the pinned versions.

    materials/kt06/screener/Dockerfile is on python:3.12-alpine, which compiles
    them from source. On a 2 vCPU / 4 GB VPS that is a very long build that can
    end in an out-of-memory kill.

    Asserted on the FROM instructions rather than on the whole file, because the
    file's own comments discuss alpine at length in order to explain why it is
    not used. Searching the full text for the absence of "alpine" fails on the
    documentation of the very decision it means to protect -- the same trap as
    the price-unit prose test on 2026-12-10.
    """
    from_lines = [
        line.strip() for line in dockerfile.splitlines() if line.strip().upper().startswith("FROM ")
    ]
    assert from_lines, "the Dockerfile has no FROM instruction"
    for line in from_lines:
        assert "python:3.11-slim" in line, f"unexpected base image: {line!r}"
        assert "alpine" not in line.lower()


def test_the_image_runs_as_a_non_root_user(dockerfile):
    """materials/stock-screener/docker/Dockerfile.screener runs pip and the
    program as root. ptkt writes nothing to disk -- logs go to stdout, data goes
    to PostgreSQL -- so there is no reason for the process to be able to write.
    """
    user_lines = [line.strip() for line in dockerfile.splitlines() if line.strip().startswith("USER ")]
    assert user_lines, "the Dockerfile never switches away from root"
    assert user_lines[-1] != "USER root"
    assert "useradd" in dockerfile


def test_the_entrypoint_is_the_cli(dockerfile):
    """So that `docker compose run --rm ptkt db-status` reads as the CLI does."""
    assert 'ENTRYPOINT ["ptkt"]' in dockerfile


def test_the_build_verifies_its_own_migration_files(dockerfile):
    """⭐ The packaging bug, caught at build time rather than at migrate time.

    tests/test_packaging.py pins the pyproject declaration, but under
    `pip install -e .` it cannot observe the install actually carrying the files.
    The image build can: it compares the count in the source tree against the
    count in the installed package. Without this step the failure mode is
    `ptkt migrate` raising on a live database.
    """
    assert "ptkt.data.migrations" in dockerfile
    assert "importlib.resources" in dockerfile or "from importlib" in dockerfile


def test_no_env_file_is_copied_into_the_image(dockerfile):
    """Secrets arrive at run time through env_file. AGENTS.md section 5."""
    copies = [line for line in dockerfile.splitlines() if line.strip().startswith("COPY ")]
    assert not any(".env" in line for line in copies)


# ── docker-compose.yml ───────────────────────────────────────────────────────


def test_the_build_context_is_the_repository_root(compose):
    """.dockerignore only applies to the context root, so the context has to be
    the repository root even though the Dockerfile lives in deploy/.
    """
    build = compose["services"]["ptkt"]["build"]
    assert build["context"] == ".."
    assert build["dockerfile"] == "deploy/Dockerfile"


def test_the_database_image_is_plain_pinned_postgres(compose):
    """Plain PostgreSQL, pinned.

    ⛔ Not timescale/timescaledb: `ohlcv` is partitioned by interval
    (ptkt/data/db.py) and a hypertable is itself a time partitioning, so the two
    cannot be combined. ⭐ alpine is correct here -- PostgreSQL is C and the musl
    build is official. The "never alpine" rule in memory/MEMORY.md is about the
    Python image, where pandas and numpy have no musl wheels.

    Pinned because a major-version change cannot read an existing data directory.
    """
    assert compose["services"]["db"]["image"] == "postgres:17-alpine"


def test_no_timescale_parameters_are_passed_to_postgres(compose):
    """A stock PostgreSQL refuses to start when given an unknown parameter.

    `timescaledb.max_background_workers` was in this command list while the image
    was TimescaleDB. Left behind, it turns the database into a container that exits
    immediately, with the reason buried in the log.
    """
    command = " ".join(str(part) for part in compose["services"]["db"]["command"])
    assert "timescaledb" not in command


def test_the_server_allows_more_connections_than_the_pools_can_open(compose):
    """❗Two numbers in two different files that have to agree.

    SQLAlchemy pools per process. The production shape is three processes -- bot,
    scheduler, and a CLI command -- so the ceiling is 3 x (POOL_SIZE +
    POOL_MAX_OVERFLOW) from ptkt/data/db.py, and it has to stay under the server's
    max_connections here. SQLAlchemy's own defaults (5 + 10) would make that ceiling
    45 against 25, and the failure arrives under load rather than at startup, which
    is why this is pinned rather than left to a comment.
    """
    from ptkt.data.db import POOL_MAX_OVERFLOW, POOL_SIZE

    command = [str(part) for part in compose["services"]["db"]["command"]]
    setting = next(part for part in command if part.startswith("max_connections="))
    max_connections = int(setting.split("=")[1])

    processes = 3  # bot, scheduler, and one CLI invocation
    ceiling = processes * (POOL_SIZE + POOL_MAX_OVERFLOW)
    assert ceiling < max_connections, (
        f"{processes} processes can open {ceiling} connections but the server allows "
        f"{max_connections}. Raise max_connections or lower POOL_SIZE/"
        "POOL_MAX_OVERFLOW in ptkt/data/db.py."
    )


def test_application_services_wait_for_a_healthy_database(compose):
    """❗materials/stock-screener/docker-compose.yml writes `depends_on: - db`.

    The list form waits only for the container to be created, so the application
    races PostgreSQL's startup and fails its first connection. Two other services
    in that file have no depends_on at all.
    """
    for name, service in compose["services"].items():
        if name == "db":
            continue
        depends_on = service.get("depends_on")
        assert depends_on, f"service {name} does not declare depends_on"
        assert isinstance(depends_on, dict), (
            f"service {name} uses the list form of depends_on, which does not wait for health"
        )
        assert depends_on["db"]["condition"] == "service_healthy"


def test_the_database_has_a_healthcheck_that_reads_its_credentials(compose):
    """The earlier project hardcoded `--username=stockadmin --dbname=stockdata`,
    which reports unhealthy forever once either value changes.
    """
    healthcheck = compose["services"]["db"]["healthcheck"]
    test = " ".join(healthcheck["test"])
    assert "pg_isready" in test
    assert "POSTGRES_USER" in test and "POSTGRES_DB" in test
    assert "start_period" in healthcheck, "initdb takes longer than the default grace"


def test_postgres_is_never_published(compose):
    """⭐⭐ 5432 must not be reachable from the Internet.

    Docker writes its own iptables rules and bypasses ufw, so a host firewall
    that allows only 22 does not protect a published port. The loopback binding
    needed for the FireAnt SSH tunnel lives in
    docker-compose.override.yml.example, which is opt-in.
    """
    for name, service in compose["services"].items():
        for published in service.get("ports", []):
            assert "5432" not in str(published), f"service {name} publishes {published}"


def test_unimplemented_services_sit_behind_a_profile(compose):
    """`ptkt bot` and `ptkt schedule` exit 2 today -- the CLI refuses to pretend.

    A profile keeps `docker compose up -d` from starting them, so the deployment
    shape is reviewable now without a crash-looping container on the VPS.
    """
    for name in ("bot", "scheduler"):
        assert compose["services"][name]["profiles"], f"{name} must declare a profile"


def test_every_service_caps_its_logs(compose):
    """❗Docker's json-file driver is unbounded by default. On a 40 GB VPS a
    chatty container fills the disk, and a full disk stops PostgreSQL. The
    earlier compose file sets no limit anywhere.
    """
    for name, service in compose["services"].items():
        options = service.get("logging", {}).get("options", {})
        assert options.get("max-size"), f"service {name} has no log size cap"
        assert options.get("max-file"), f"service {name} has no log file cap"


def test_application_services_have_a_memory_cap_but_the_database_does_not(compose):
    """⭐ On a 4 GB host an unbounded scan that grows can make the kernel's OOM
    killer pick PostgreSQL. Capping the application containers is the fix.

    The database deliberately has no cap: capping a PostgreSQL cgroup makes the
    kernel kill backends inside it instead of letting the server manage its own
    buffers.
    """
    assert "mem_limit" not in compose["services"]["db"]
    for name in ("ptkt", "bot", "scheduler"):
        assert compose["services"][name].get("mem_limit"), f"service {name} has no mem_limit"


def test_containers_run_in_utc(compose):
    """The market calendar is reached only through LOCAL_TZ. A container already
    set to ICT hides timezone bugs rather than exposing them -- the same class as
    the earlier project storing daily bars seven hours off.
    """
    for name, service in compose["services"].items():
        environment = service.get("environment", {})
        assert environment.get("TZ") == "UTC", f"service {name} does not pin TZ=UTC"


def test_the_compose_file_holds_no_secret_values(compose):
    """It is committed. Every credential has to be a ${...} reference resolved
    from .env at run time. AGENTS.md section 5.
    """
    raw = COMPOSE_PATH.read_text(encoding="utf-8")
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if "POSTGRES_PASSWORD" in stripped or "PASSWORD:" in stripped:
            assert "${" in stripped, f"a password appears to be written out: {stripped!r}"


def test_the_database_uses_a_named_volume(compose):
    """A bind mount ties the data directory to a host uid, which is the trap
    materials/kt06/screener/db/docker-compose.yml walked into -- its
    `# chown -R 5050:5050 database/pgadmin` comment is the scar.
    """
    volumes = compose["services"]["db"]["volumes"]
    assert volumes, "the database has no volume: its data would not survive a recreate"
    for mount in volumes:
        source = str(mount).split(":")[0]
        assert not source.startswith((".", "/")), f"{mount} is a bind mount, not a named volume"
    assert "pgdata" in compose["volumes"]


# ── The rest of deploy/ ──────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "relative",
    [
        "Dockerfile",
        "docker-compose.yml",
        "docker-compose.override.yml.example",
        "backup.sh",
        "systemd/ptkt.service",
        "systemd/ptkt-backup.service",
        "systemd/ptkt-backup.timer",
    ],
)
def test_the_deploy_directory_is_complete(relative):
    assert (DEPLOY / relative).is_file(), f"deploy/{relative} is missing"


def test_there_is_no_ingest_timer():
    """⛔ Deliberate absence, so a later turn does not read it as an oversight.

    A scheduler needs the hour CafeF publishes the session archive, and that hour
    has never been measured (docs/rollout-plan.md section 5.1). A guessed hour
    gives a job that fetches nothing and reports success, which is worse than no
    job. Phase 8 starts with the measurement.
    """
    timers = {path.name for path in (DEPLOY / "systemd").glob("*.timer")}
    assert "ptkt-ingest.timer" not in timers
    assert timers == {"ptkt-backup.timer"}


def test_the_override_example_binds_loopback_only():
    """`- "5432:5432"` would bind 0.0.0.0 and publish the database. The example
    is what someone copies, so it is where the prefix has to be right.
    """
    parsed = yaml.safe_load((DEPLOY / "docker-compose.override.yml.example").read_text(encoding="utf-8"))
    for published in parsed["services"]["db"]["ports"]:
        assert str(published).startswith("127.0.0.1:"), f"{published} is not loopback-only"


def test_every_makefile_recipe_line_starts_with_a_tab():
    """The one failure mode a Makefile has that an editor introduces silently.

    `make` is not installed on the development machine either (measured
    2026-12-10), so this file's syntax is otherwise completely unchecked. A
    recipe indented with spaces fails with "missing separator", which is a
    confusing message to meet for the first time on a VPS.

    The heuristic: inside a rule, a line that is indented at all must be
    indented with a tab.
    """
    makefile = (REPO_ROOT / "Makefile").read_text(encoding="utf-8")
    in_rule = False
    offenders = []
    for number, line in enumerate(makefile.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("\t"):
            in_rule = True
            continue
        if line.startswith(" "):
            if in_rule:
                offenders.append(number)
            continue
        # An unindented, non-comment line: a target, a variable or a directive.
        in_rule = line.rstrip().endswith(":") or ":" in line.split("=")[0]
    assert not offenders, f"Makefile recipe lines indented with spaces: {offenders}"


def test_the_artifacts_say_they_have_never_been_run():
    """AGENTS.md section 4.1: do not report something unrun as if it had run.

    Every file here is reasoned, not observed. The moment one of them is actually
    built and run, the note comes out of that file -- and this test is the thing
    that makes removing it a conscious act rather than a tidy-up.
    """
    for path in (DOCKERFILE_PATH, COMPOSE_PATH, REPO_ROOT / "Makefile"):
        head = path.read_text(encoding="utf-8")[:2000]
        assert "UNVERIFIED" in head, f"{path.name} does not say it is unverified"
