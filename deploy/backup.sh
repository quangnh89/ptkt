#!/bin/sh
# ─────────────────────────────────────────────────────────────────────────────
# pg_dump the ptkt database out of the running `db` container, then prune.
#
# ⚠️ UNVERIFIED as of 2026-12-10: never run. There is no docker on the
# development machine and no database to dump.
#
# Usage:
#     deploy/backup.sh [output-directory]
#
# Default output directory: ./backups relative to the repository root
# (gitignored -- a dump holds real data).
#
# ⭐ Run this BEFORE every `ptkt migrate --apply` on a database that holds real
# data. The first `migrate --apply` against a real server is also the first time
# that code meets one (docs/rollout-plan.md §5.2), and migration 002 rewrites a
# primary key.
#
# POSIX sh on purpose: no bashisms, so it runs under the Debian /bin/sh that a
# systemd unit gets.
# ─────────────────────────────────────────────────────────────────────────────
set -eu

KEEP_DAYS=7

# Resolve the repository root from this script's own location, so the script
# works the same from a systemd unit, from cron and from an interactive shell.
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "${SCRIPT_DIR}/.." && pwd)
COMPOSE_FILE="${SCRIPT_DIR}/docker-compose.yml"
OUT_DIR=${1:-"${REPO_ROOT}/backups"}

if [ ! -f "${REPO_ROOT}/.env" ]; then
    echo "backup.sh: ${REPO_ROOT}/.env is missing; cannot know the database name." >&2
    exit 1
fi

# POSTGRES_USER and POSTGRES_DB live in .env. Read them without printing them
# and without sourcing the whole file into this shell -- .env also holds API
# keys and a bot token, and none of those belong in this process's environment.
# AGENTS.md §5: name the key, never the value.
read_key() {
    sed -n "s/^${1}=//p" "${REPO_ROOT}/.env" | tail -n 1
}

PG_USER=$(read_key POSTGRES_USER)
PG_DB=$(read_key POSTGRES_DB)

if [ -z "${PG_USER}" ] || [ -z "${PG_DB}" ]; then
    echo "backup.sh: POSTGRES_USER and POSTGRES_DB must be set in ${REPO_ROOT}/.env." >&2
    echo "            See .env.example for what each key is for." >&2
    exit 1
fi

mkdir -p "${OUT_DIR}"
STAMP=$(date -u +%Y-%m-%d-%H%M)
TARGET="${OUT_DIR}/ptkt-${STAMP}.dump"

echo "backup.sh: dumping database '${PG_DB}' to ${TARGET}"

# -Fc (custom format) so pg_restore can do a selective restore, and so the dump
# is compressed. Written to a temporary name first: a half-written file that
# looks like a backup is worse than no file, because the pruning below would
# then count it as one of the seven good ones.
docker compose -f "${COMPOSE_FILE}" exec -T db \
    pg_dump -U "${PG_USER}" -d "${PG_DB}" -Fc > "${TARGET}.part"
mv "${TARGET}.part" "${TARGET}"

SIZE=$(ls -lh "${TARGET}" | awk '{print $5}')
echo "backup.sh: wrote ${TARGET} (${SIZE})"

# Prune. -mtime +N is "older than N days", so +7 keeps roughly a week.
echo "backup.sh: removing dumps older than ${KEEP_DAYS} days"
find "${OUT_DIR}" -maxdepth 1 -name 'ptkt-*.dump' -mtime "+${KEEP_DAYS}" -print -delete

# Leftover .part files mean a previous run died mid-dump. Say so rather than
# cleaning up quietly: a failed backup that nobody hears about is the reason
# backups are missing on the day they are needed.
PARTIALS=$(find "${OUT_DIR}" -maxdepth 1 -name 'ptkt-*.dump.part' | wc -l)
if [ "${PARTIALS}" -gt 0 ]; then
    echo "backup.sh: WARNING ${PARTIALS} partial dump(s) in ${OUT_DIR} -- an earlier run failed." >&2
fi

echo "backup.sh: done. ⚠️ A dump that has never been restored is not a backup;"
echo "           docs/deployment.md has the restore drill."
