#!/usr/bin/env bash
# Escáner de datos personales y secretos.
#
# Uso:
#   ./scripts/scan-sensitive.sh --staged   # solo lo que está en el índice (pre-commit)
#   ./scripts/scan-sensitive.sh --all      # todo el repo (CI o revisión manual)
#
# Sale con 1 si encuentra algo. No modifica archivos.
set -euo pipefail

MODE="${1:---staged}"
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$ROOT"

if [ "$MODE" != "--staged" ] && [ "$MODE" != "--all" ]; then
  echo "uso: $0 [--staged|--all]" >&2
  exit 2
fi

# Patrones base. Se interpretan con grep -E.
# No agregues acá datos reales: la lista local va en pii-denylist.local.
mapfile -t PATTERNS <<'EOF'
/(home|Users)/[A-Za-z0-9._-]+
[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}
\b(DNI|CUIT|CUIL)\b[ :#-]*[0-9]
\+54[0-9 ()-]{6,}
AKIA[0-9A-Z]{16}
gh[pousr]_[A-Za-z0-9]{20,}
sk-[A-Za-z0-9]{20,}
AIza[0-9A-Za-z_-]{35}
BEGIN (RSA |OPENSSH |EC |PGP )?PRIVATE KEY
(api[_-]?key|secret|token|password|passwd)[[:space:]]*[:=][[:space:]]*["'][^"']{8,}
EOF

DENY=".metmind/system/pii-denylist.local"
if [ -f "$DENY" ]; then
  while IFS= read -r p || [ -n "$p" ]; do
    case "$p" in
      ''|'#'*) continue ;;
    esac
    PATTERNS+=("$p")
  done < "$DENY"
fi

list_files() {
  if [ "$MODE" = "--staged" ]; then
    git diff --cached --name-only --diff-filter=ACM -z
  else
    git ls-files -z
  fi
}

is_binary() {
  if command -v file >/dev/null 2>&1; then
    file --brief --mime "$1" 2>/dev/null | grep -q 'charset=binary'
  else
    if grep -Iq . "$1" 2>/dev/null; then
      return 1
    fi
    return 0
  fi
}

found=0
checked=0

while IFS= read -r -d '' f; do
  case "$f" in
    .git/*|scripts/scan-sensitive.sh|.metmind/system/pii-denylist.local.example) continue ;;
  esac

  [ -s "$f" ] || continue
  checked=$((checked + 1))

  # Nombre de archivo sospechoso (la lista local también se aplica al path).
  for p in "${PATTERNS[@]}"; do
    if printf '%s' "$f" | grep -qE -- "$p"; then
      echo "POSIBLE DATO EN EL NOMBRE: $f  (patrón: $p)"
      found=1
    fi
  done

  if is_binary "$f"; then
    size=$(wc -c < "$f" | tr -d ' ')
    echo "BINARIO: $f ($size bytes) — revisá que no sea un PDF, video o base de datos."
    found=1
    continue
  fi

  for p in "${PATTERNS[@]}"; do
    while IFS= read -r hit; do
      echo "POSIBLE DATO: $f:$hit"
      found=1
    done < <(grep -nEI -- "$p" "$f" 2>/dev/null || true)
  done
done < <(list_files)

echo
echo "Archivos revisados: $checked"
if [ "$found" -ne 0 ]; then
  echo "RESULTADO: hay coincidencias. Revisá cada línea antes de commitear o publicar."
  echo "Si es un falso positivo, ajustá el patrón o usá la lista local."
  exit 1
fi

echo "RESULTADO: limpio."
