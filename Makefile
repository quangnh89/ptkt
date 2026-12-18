# ─────────────────────────────────────────────────────────────────────────────
# ptkt. Run every target from the repository root.
#
# ⚠️ UNVERIFIED as of 2026-12-10: NO target in this file has ever been run, and
# that includes `make test`. Measured on the development machine: neither
# `docker` nor `make` is installed. What was verified is weaker, and worth
# stating exactly -- the commands these recipes wrap were run directly
# (`python -m pytest` -> 207 passed, `python -m ruff check .` -> clean), and
# every recipe line below starts with a tab (pinned by tests/test_deploy.py).
# Whether this file drives them correctly is unobserved.
#
# `make up` now starts plain PostgreSQL (postgres:17-alpine), not TimescaleDB:
# ohlcv is partitioned by interval and a hypertable cannot sit on a partitioned
# table. docs/server-sizing.md §5 has the reasoning and the numbers.
#
# Running the docker targets is gate G1 (docs/rollout-plan.md §2); the order to
# run them in is docs/deployment.md.
#
# This file exists so that nobody has to remember `-f deploy/docker-compose.yml`
# or that the build context is the repository root rather than deploy/.
# ─────────────────────────────────────────────────────────────────────────────

COMPOSE := docker compose -f deploy/docker-compose.yml
RUN     := $(COMPOSE) --profile cli run --rm ptkt

# The interpreter inside .venv, whichever layout this machine has. Falls back to
# whatever `python` is on PATH, which is wrong often enough that `make test`
# prints the path it used.
PY := $(if $(wildcard .venv/Scripts/python.exe),.venv/Scripts/python.exe,$(if $(wildcard .venv/bin/python),.venv/bin/python,python))

.DEFAULT_GOAL := help
.PHONY: help image up down ps logs init migrate migrate-apply status ingest weekly probe shell backup smoke test lint

help:  ## Show this list
	@echo "ptkt targets:"
	@echo ""
	@echo "  Local (no docker needed):"
	@echo "    make test            Run the test suite"
	@echo "    make lint            Run ruff"
	@echo ""
	@echo "  Docker -- in the order that opens gate G1 (docs/deployment.md):"
	@echo "    make image           Build the ptkt image"
	@echo "    make up              Start TimescaleDB and wait for it to be healthy"
	@echo "    make smoke           Check the image can read its own migration files"
	@echo "    make init            Create the schema (ptkt init-db)"
	@echo "    make migrate         Show what migrations would do (dry run)"
	@echo "    make migrate-apply   Apply migrations -- run 'make backup' first"
	@echo "    make status          ptkt db-status"
	@echo "    make ingest          Ingest the latest session"
	@echo "    make weekly          Rebuild the 1W bars from the stored 1D bars"
	@echo ""
	@echo "  Operations:"
	@echo "    make probe DATE=...  Probe CafeF without touching the database"
	@echo "    make ps / make logs  Container state / follow the database log"
	@echo "    make backup          pg_dump into ./backups"
	@echo "    make shell           A shell in a throwaway ptkt container"
	@echo "    make down            Stop everything (the data volume survives)"

# ── Local ────────────────────────────────────────────────────────────────────

test:  ## Run the test suite
	@echo "interpreter: $(PY)"
	$(PY) -m pytest tests/ -p no:cacheprovider

lint:  ## Run ruff
	$(PY) -m ruff check .

# ── Docker ───────────────────────────────────────────────────────────────────

image:  ## Build the ptkt image from the repository root, so .dockerignore applies
	$(COMPOSE) build ptkt

up:  ## Start the database only; the bot and scheduler sit behind the 'prod' profile
	$(COMPOSE) up -d db
	@echo "Waiting for the database to report healthy..."
	@until [ "$$($(COMPOSE) ps --format '{{.Health}}' db)" = "healthy" ]; do \
		sleep 2; \
		printf '.'; \
	done
	@echo " healthy."

down:  ## Stop the stack. The named volume ptkt_pgdata is NOT removed.
	$(COMPOSE) down

ps:  ## Container state
	$(COMPOSE) ps

logs:  ## Follow the database log
	$(COMPOSE) logs -f db

smoke:  ## ⭐ Prove the image can read its migration files, before touching a database
	@echo "1/3  version"
	$(RUN) --version
	@echo "2/3  config (reads .env, prints key names only)"
	$(RUN) config
	@echo "3/3  migrate dry run -- this is the check that the .sql files were packaged"
	$(RUN) migrate
	@echo ""
	@echo "If step 3 listed three .sql files, the packaging fix holds inside the image."

init:  ## Create the schema: tables, the ohlcv hypertable, compression, no retention policy
	$(RUN) init-db

migrate:  ## Dry run: print what the migrations would do. Touches nothing.
	$(RUN) migrate

migrate-apply:  ## ❗Apply migrations. Run 'make backup' first on a database with real data.
	$(RUN) migrate --apply

status:  ## Row counts, hypertable state, retention policies
	$(RUN) db-status

ingest:  ## Ingest the most recent session
	$(RUN) ingest vn

weekly:  ## Rebuild interval='1W' from the stored daily bars. Run after ingest/backfill.
	$(RUN) resample-weekly

probe:  ## Fetch a session from CafeF and report on it. Needs DATE=YYYY-MM-DD.
	@test -n "$(DATE)" || { echo "usage: make probe DATE=2026-12-09"; exit 1; }
	$(RUN) probe-source "$(DATE)"

shell:  ## A shell inside a throwaway ptkt container
	$(COMPOSE) --profile cli run --rm --entrypoint /bin/sh ptkt

backup:  ## pg_dump into ./backups and prune dumps older than 7 days
	./deploy/backup.sh
