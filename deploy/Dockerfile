# syntax=docker/dockerfile:1
#
# ─────────────────────────────────────────────────────────────────────────────
# ptkt runtime image. Pinned by tests/test_deploy.py.
#
# ⚠️ UNVERIFIED as of 2026-12-10: this file has never been built. There is no
# docker on the development machine (measured: `command -v docker` is empty),
# so every line below is reasoned, not observed. Building it is part of opening
# gate G1 (docs/rollout-plan.md §2). Treat the first build as a test, not a
# formality, and read docs/deployment.md before running it.
#
# Build from the REPOSITORY ROOT so that .dockerignore applies:
#     docker build -f deploy/Dockerfile -t ptkt:dev .
# or just `make image`, which does exactly that.
# ─────────────────────────────────────────────────────────────────────────────

# ⛔ NOT alpine. pandas and numpy publish no musl wheels for the versions this
# project pins, so an alpine base compiles them from source: a long build and a
# large toolchain in the image. materials/kt06/screener/Dockerfile is on
# `python:3.12-alpine` and is the mistake this line exists to avoid.
# 3.11 matches pyproject.toml's `requires-python = ">=3.11,<3.13"` and the
# interpreter the test suite actually runs on (3.11.9).
FROM python:3.11-slim AS builder

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1

# A venv rather than the system interpreter: one directory to copy into the
# runtime stage, and nothing from the builder follows it.
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /src

# Only what the build needs. The source tree is small (~1 MB for ptkt/), so
# there is no useful layer split to make here beyond keeping tests and docs out.
COPY pyproject.toml README.md ./
COPY ptkt ./ptkt

# `--only-binary` for the three packages that would otherwise compile: if a
# wheel is ever missing for this platform the build fails in seconds with a
# clear message instead of spending twenty minutes building numpy and then
# running out of memory on a 4 GB VPS.
RUN pip install --only-binary=pandas,numpy,psycopg,psycopg-binary .

# ⭐ The packaging self-check, and the reason it exists.
#
# ptkt/data/db.py reads the migration files at runtime through
# `importlib.resources.files("ptkt.data.migrations")`. Those .sql files are the
# only non-.py files in the package, and a non-editable install drops them
# unless pyproject.toml declares package-data. Measured 2026-12-10 on the tree
# before that declaration existed: `build_py` packaged 0 .sql files out of 11,
# which means `ptkt migrate` raised inside an image built this way. The
# development machine never saw it because it installs with `pip install -e .`,
# where the files are read straight from the source tree.
#
# So the count is compared against the source tree instead of a hardcoded
# number: add a 004_*.sql and this check keeps working.
RUN set -eu; \
    want="$(find /src/ptkt/data/migrations -name '*.sql' | wc -l)"; \
    got="$(python -c "from importlib.resources import files; print(sum(1 for p in files('ptkt.data.migrations').iterdir() if p.name.endswith('.sql')))")"; \
    echo "migration files: ${want} in the source tree, ${got} in the installed package"; \
    test "${want}" = "${got}"; \
    test "${got}" -gt 0


# ─────────────────────────────────────────────────────────────────────────────
FROM python:3.11-slim AS runtime

# tzdata, and why it is not optional.
#
# ptkt resolves every market timestamp through `ZoneInfo("Asia/Ho_Chi_Minh")`
# (ptkt/data/sources/_common.py). Python's zoneinfo reads the system tz
# database; with no tz database it raises ZoneInfoNotFoundError, and every
# command that touches a session date dies on import of the first timestamp.
# ⚠️ UNVERIFIED whether python:3.11-slim already ships tzdata -- the image
# cannot be pulled here to check. Installing it is correct either way and costs
# a few MB, so it is installed unconditionally rather than assumed.
RUN apt-get update \
    && apt-get install --yes --no-install-recommends tzdata \
    && rm -rf /var/lib/apt/lists/*

# TZ=UTC on purpose: the VPS, the containers and PostgreSQL all run in UTC, and
# the market calendar is reached only through LOCAL_TZ. A container whose clock
# is already in ICT hides timezone bugs instead of exposing them -- the same
# class of bug as the old project storing daily bars seven hours off.
ENV TZ=UTC \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:$PATH"

# Non-root. ptkt writes nothing to disk -- logs go to stdout and data goes to
# PostgreSQL -- so there is no reason for this process to be able to write
# anything. A fixed uid keeps behaviour the same across rebuilds.
# materials/stock-screener/docker/Dockerfile.screener runs pip and the program
# as root; that is the habit this line breaks.
RUN useradd --system --create-home --uid 10001 --shell /usr/sbin/nologin ptkt

COPY --from=builder /opt/venv /opt/venv

USER ptkt
WORKDIR /home/ptkt

# ⛔ No HEALTHCHECK here. Every command this image runs today is a CLI command
# that does its work and exits, so a healthcheck on the image would be
# meaningless. The long-running services (bot, scheduler, Phase 6-8) declare
# their own healthcheck in deploy/docker-compose.yml, where it belongs.

# ⛔ Nothing copies .env into this image. Secrets arrive at run time through
# env_file, so the image carries no key and can be rebuilt or shared without
# leaking one. AGENTS.md §5.

LABEL org.opencontainers.image.title="ptkt" \
      org.opencontainers.image.description="Market screener and position-sizing engine (KT06 / KT07)" \
      org.opencontainers.image.source="https://github.com/" \
      org.opencontainers.image.licenses="NOASSERTION"

ENTRYPOINT ["ptkt"]
CMD ["--help"]
