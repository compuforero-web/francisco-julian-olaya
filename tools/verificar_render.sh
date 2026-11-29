#!/usr/bin/env bash
# Envoltorio de tools/verificar_render.py. Uso: tools/verificar_render.sh --perfil prueba|final <archivo.mp4> [--duracion S]
exec python3 -I "$(dirname "$0")/verificar_render.py" "$@"
