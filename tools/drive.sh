#!/usr/bin/env bash
# Envoltorio de tools/drive.py (controles de seguridad). Uso: tools/drive.sh subir|bajar|listar <carpeta> | registrar <archivo>
exec python3 -I "$(dirname "$0")/drive.py" "$@"
