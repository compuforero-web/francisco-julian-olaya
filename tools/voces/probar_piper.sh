#!/usr/bin/env bash
# Envoltorio para el equipo local autorizado: crea un entorno aislado con piper-tts 1.8.0 y ejecuta la prueba.
# Uso: tools/voces/probar_piper.sh DIRECTORIO_DE_SALIDA [opciones de probar_piper.py]
set -euo pipefail
SAL="${1:?uso: $0 DIRECTORIO_DE_SALIDA [opciones]}"; shift || true
mkdir -p "$SAL"
python3 -m venv "$SAL/.venv"
"$SAL/.venv/bin/pip" install --quiet "piper-tts==1.8.0"
exec "$SAL/.venv/bin/python" "$(dirname "$0")/probar_piper.py" --salida "$SAL" "$@"
