#!/usr/bin/env sh
# Instala los archivos de sistema en la raíz del vault y los deja fuera del índice de git.
# Uso: ./scripts/install-system-files.sh
set -eu

ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$ROOT"

for f in AGENTS.md CONVENCION.md; do
  cp ".metmind/system/$f" "$f"
  echo "copiado: .metmind/system/$f -> $f"
done

EXCLUDE="$(git rev-parse --git-path info/exclude 2>/dev/null || true)"
if [ -n "$EXCLUDE" ]; then
  mkdir -p "$(dirname "$EXCLUDE")"
  for f in AGENTS.md CONVENCION.md; do
    grep -qxF "$f" "$EXCLUDE" 2>/dev/null || printf '%s\n' "$f" >> "$EXCLUDE"
  done
  echo "excluidos del índice: AGENTS.md, CONVENCION.md"
else
  echo "no es un repo git: los archivos quedan en la raíz, sin excluir."
fi
