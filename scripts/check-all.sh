#!/usr/bin/env bash
# Corre todos los controles de la plantilla, en el mismo orden que CI.
# Uso: ./scripts/check-all.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

fail=0
step() {
  local name="$1"
  shift
  printf '\n== %s ==\n' "$name"
  if "$@"; then
    printf 'OK: %s\n' "$name"
  else
    printf 'FALLÓ: %s\n' "$name"
    fail=1
  fi
}

step "datos personales y secretos" "./scripts/scan-sensitive.sh" --all
step "estructura" python3 "scripts/check-structure.py"
step "configuración JSON/YAML" python3 "scripts/check-config.py"
step "links internos" python3 "scripts/check-links.py"

if command -v shellcheck >/dev/null 2>&1; then
  step "shellcheck" shellcheck scripts/*.sh .githooks/pre-commit
else
  printf '\nAVISO: shellcheck no está instalado; se saltea.\n'
fi

if command -v npx >/dev/null 2>&1; then
  step "markdownlint" npx --yes markdownlint-cli2@0.24.2
else
  printf '\nAVISO: npx no está instalado; se saltea markdownlint.\n'
fi

printf '\n'
if [ "$fail" -ne 0 ]; then
  printf 'RESULTADO: hay controles que fallaron.\n'
  exit 1
fi
printf 'RESULTADO: todos los controles pasaron.\n'
