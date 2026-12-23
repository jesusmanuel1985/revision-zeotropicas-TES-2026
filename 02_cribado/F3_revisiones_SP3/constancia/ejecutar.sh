#!/usr/bin/env bash
# Abre una sesión nueva y aislada de Claude Code para el lote R01.
# Ejecutar desde esta carpeta: bash ejecutar.sh
set -euo pipefail
cd "$(dirname "$0")"
test -f registros.md && test -f instrucciones.md
if [ -e decisiones.csv ]; then echo "Ya existe decisiones.csv; muévalo antes de repetir." >&2; exit 1; fi
# Constancia: archivos visibles para la sesión y ausencia de instrucciones que se carguen solas.
{
  echo "fecha_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "claude_code: $(claude --version)"
  echo "--- archivos de la carpeta"; ls -la
  echo "--- sha256"; sha256sum instrucciones.md registros.md permisos.json
  echo "--- CLAUDE.md en la carpeta, sus padres y ~/.claude"
  d="$PWD"; while [ "$d" != "/" ]; do ls "$d"/CLAUDE.md "$d"/CLAUDE.local.md "$d"/.claude/CLAUDE.md 2>/dev/null || true; d="$(dirname "$d")"; done
  ls ~/.claude/CLAUDE.md 2>/dev/null || echo "sin ~/.claude/CLAUDE.md"
} > constancia_entorno.txt 2>&1

CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude -p \
  --model claude-opus-5-5 \
  --safe-mode --restricted --strict-mcp-config \
  --settings permisos.json \
  --tools "Read,Write" \
  --permission-mode dontAsk \
  --no-session-persistence \
  --output-format json \
  "Lea instrucciones.md y aplíquelas a todas las fichas de registros.md. Escriba decisiones.csv como se indica." \
  > registro_corrida.json
echo "Listo. Revise decisiones.csv y registro_corrida.json."
