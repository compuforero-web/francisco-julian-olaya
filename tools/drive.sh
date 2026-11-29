#!/usr/bin/env bash
# Sincroniza recursos multimedia con Google Drive vía rclone. Sin credenciales en el repo.
# Uso: tools/drive.sh subir|bajar|listar [carpeta]   (carpeta: p.ej. 08-render)
# Requisitos: rclone instalado y un remote llamado "fjo-drive" creado por Edwin con `rclone config`
# (la configuración queda en ~/.config/rclone/rclone.conf, fuera del repositorio).
set -euo pipefail
REMOTE="${FJO_REMOTE:-fjo-drive}"; RAIZ="${FJO_RAIZ:-GLOBALT_ROBOTICS/francisco-julian-olaya}"
cd "$(dirname "$0")/.."
command -v rclone >/dev/null || { echo "rclone no instalado: ver 00-direccion/DRIVE.md"; exit 2; }
rclone listremotes | grep -qx "$REMOTE:" || { echo "Remote $REMOTE no configurado: ver 00-direccion/DRIVE.md"; exit 2; }
accion="${1:-}"; dir="${2:-}"
case "$accion" in
  subir)  rclone copy "${dir:-.}" "$REMOTE:$RAIZ/${dir}" --include "*.{mp4,mov,wav,mp3,png,jpg,jpeg,webp,psd,blend}" --progress ;;
  bajar)  rclone copy "$REMOTE:$RAIZ/${dir}" "${dir:-.}" --progress ;;
  listar) rclone lsl "$REMOTE:$RAIZ/${dir}" ;;
  *) echo "uso: $0 subir|bajar|listar [carpeta]"; exit 1 ;;
esac
