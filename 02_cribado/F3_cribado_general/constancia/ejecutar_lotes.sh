#!/usr/bin/env bash
# Corre en orden los lotes Gnn que todavía no tienen decisiones.csv. Cada lote es una sesión nueva.
# Uso: bash ejecutar_lotes.sh [primer_lote] [ultimo_lote]   (por ejemplo: bash ejecutar_lotes.sh G01 G05)
set -uo pipefail
cd "$(dirname "$0")"
desde="${1:-G00}"; hasta="${2:-G99}"
for d in G[0-9][0-9]; do
  [[ "$d" < "$desde" || "$d" > "$hasta" ]] && continue
  [ -e "$d/decisiones.csv" ] && { echo "$d ya tiene decisiones.csv, se salta"; continue; }
  echo "=== $d $(date +%H:%M:%S)"
  if ! bash "$d/ejecutar.sh"; then echo "Falló $d; se detiene." >&2; exit 1; fi
  [ -s "$d/decisiones.csv" ] || { echo "$d terminó sin decisiones.csv; se detiene." >&2; exit 1; }
done
echo "Terminado $(date +%H:%M:%S)"
