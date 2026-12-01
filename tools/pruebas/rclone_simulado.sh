#!/usr/bin/env bash
# rclone SIMULADO para pruebas (NO es Google Drive): el remote fjo-drive: apunta a $STUB_DIR.
# Modos ($STUB_MODE): ok (por defecto) · auth · conexion · permisos · corrompe (la subida altera el archivo).
cmd="$1"; shift
loc() { echo "$STUB_DIR/${1#fjo-drive:}"; }
case "$cmd" in
  version) echo "rclone simulado v0" ;;
  listremotes) echo "fjo-drive:" ;;
  lsf)
    case "$STUB_MODE" in
      auth) echo "Failed to create file system: couldn't login: invalid_grant" >&2; exit 1 ;;
      conexion) echo "dial tcp: lookup www.googleapis.com: no such host" >&2; exit 7 ;;
      permisos) echo "googleapi: Error 403: insufficientPermissions" >&2; exit 1 ;;
    esac
    args=(); for a in "$@"; do case "$a" in -*) ;; *) args+=("$a") ;; esac; done
    d="$(loc "${args[0]}")"; [ -d "$d" ] || { echo "directory not found" >&2; exit 3; }
    ( cd "$d" && find . -type f | sed 's|^\./||' ) ;;
  copyto)
    src="$1"; dst="$2"
    case "$src" in
      fjo-drive:*) cp "$(loc "$src")" "$dst" ;;
      *) mkdir -p "$(dirname "$(loc "$dst")")"; cp "$src" "$(loc "$dst")"
         if [ "$STUB_MODE" = corrompe ]; then echo X >> "$(loc "$dst")"; fi ;;
    esac ;;
  purge) rm -rf "$(loc "$1")" ;;
esac
exit 0
