#!/usr/bin/env bash

set -euo pipefail

DB_HOST="${DB_HOST:-localhost}"
DB_USERNAME="${DB_USERNAME:-postgres}"
DB_PASSWORD="${DB_PASSWORD:-postgres}"
DB_NAME="${DB_NAME:-postgres}"

log() { printf "[%s] %s\n" "$(date '+%Y-%m-%d %H:%M:%S')" "$*"; }

die() { printf "❌  %s\n" "$*" >&2; exit 1; }

require_file() { [[ -f "$1" ]] || die "File '$1' not found"; }

require_cmd()  { command -v "$1" >/dev/null 2>&1 || die "'$1' command not found"; }

postgres_url() {
  printf "postgres://%s:%s@%s:5432/%s" \
    "$DB_USERNAME" "$DB_PASSWORD" "$DB_HOST" "$DB_NAME"
}

terminate_existing_sessions() {
  local url
  url="$(postgres_url)"
  log "🔌 Terminating existing sessions ..."
  psql "$url" -c \
    "SELECT pg_terminate_backend(pid)
       FROM pg_stat_activity
      WHERE datname = '${DB_NAME}'
        AND pid <> pg_backend_pid();"
}

reset_public_schema() {
  local url
  url="$(postgres_url)"
  log "♻️  Dropping and recreating schema 'public' (CASCADE) ..."
  psql "$url" <<SQL
DROP SCHEMA IF EXISTS public CASCADE;
CREATE SCHEMA public;
SQL
}

main() {
  require_cmd psql
  log "DB_HOST        = $DB_HOST"
  log "DB_USERNAME    = $DB_USERNAME"
  log "DB_PASSWORD set? $([[ -n "${DB_PASSWORD:-}" ]] && echo 'yes' || echo 'no')"
  log "Using DB_NAME  = $DB_NAME"

  terminate_existing_sessions
  reset_public_schema
}

main "$@"