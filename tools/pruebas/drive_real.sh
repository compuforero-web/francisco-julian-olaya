#!/usr/bin/env bash
# PRUEBA REAL de Google Drive con un archivo desechable. La ejecuta Edwin en su equipo (sin credenciales en Git).
# Requisitos: bash, python3 y rclone con un remote llamado «fjo-drive» (ver 00-direccion/PRUEBA_DRIVE_REAL.md).
# Todo ocurre en un subárbol desechable de Drive («_prueba_desechable_<fecha>») y en un proyecto temporal local:
# no toca el manifiesto ni las carpetas del repositorio. Al terminar ofrece borrar el subárbol de Drive.
# Uso: tools/pruebas/drive_real.sh [--si] [--sin-limpieza] [--informe ARCHIVO]
#   --si             responde «sí» al borrado del subárbol desechable (para el autoensayo)
#   --sin-limpieza   no borra nada (conserva el subárbol remoto y el proyecto temporal para inspeccionar)
# Autoensayo sin Drive: PATH con tools/pruebas/rclone_simulado.sh como «rclone» y STUB_DIR/STUB_MODE definidos.
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
SI=0; LIMPIAR=1; INFORME="resultado_drive_real_$(date +%Y%m%d_%H%M%S).txt"
while [ $# -gt 0 ]; do case "$1" in --si) SI=1;; --sin-limpieza) LIMPIAR=0;; --informe) INFORME="$2"; shift;; *) echo "opción desconocida: $1"; exit 1;; esac; shift; done
command -v rclone >/dev/null || { echo "rclone no está instalado: ver 00-direccion/PRUEBA_DRIVE_REAL.md"; exit 2; }
command -v python3 >/dev/null || { echo "falta python3"; exit 2; }
REMOTE="${FJO_REMOTE:-fjo-drive}"
rclone listremotes | grep -qx "$REMOTE:" || { echo "El remote $REMOTE no está configurado: ver 00-direccion/PRUEBA_DRIVE_REAL.md"; exit 2; }
BASE="${FJO_RAIZ_BASE:-GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya}"
SUB="_prueba_desechable_$(date +%Y%m%d_%H%M%S)_$$"
export FJO_RAIZ="$BASE/$SUB"; export FJO_REMOTE="$REMOTE"
T="$(mktemp -d)"; P="$T/proyecto"; PASS=0; FAIL=0
exec > >(tee "$INFORME") 2>&1
echo "== Prueba real de Drive · $(date -u +%FT%TZ) · remote=$REMOTE · subárbol=$FJO_RAIZ"
echo "== rclone: $(rclone version 2>/dev/null | head -1) · python: $(python3 -V)"

mkdir -p "$P/tools"; cp "$REPO/tools/drive.py" "$REPO/tools/drive.sh" "$P/tools/"
for c in 04-personajes 05-escenarios 06-audio 08-render 10-entrega; do mkdir -p "$P/$c"; done
echo '{"version":1,"assets":[]}' > "$P/MANIFIESTO_ASSETS.json"
head -c 2097152 /dev/urandom > "$P/08-render/prueba-desechable.mp4"     # 2 MiB aleatorios: no es un video real
head -c 102400  /dev/urandom > "$P/06-audio/prueba-desechable.wav"     # 100 KiB aleatorios
H1="$(sha256sum "$P/08-render/prueba-desechable.mp4" | cut -c1-64)"
D() { ( cd "$P" && tools/drive.sh "$@" ); }
mget() { python3 - "$P/MANIFIESTO_ASSETS.json" "$1" "$2" <<'PY'
import json,sys
m=json.load(open(sys.argv[1])); print(next((a.get(sys.argv[3]) for a in m["assets"] if a["ruta_local"]==sys.argv[2]),"NO-EXISTE"))
PY
}
setm() { python3 - "$P/MANIFIESTO_ASSETS.json" "$1" "$2" "$3" <<'PY'
import json,sys
p,r,c,v=sys.argv[1:5]; m=json.load(open(p))
for a in m["assets"]:
    if a["ruta_local"]==r: a[c]=(v=="true")
json.dump(m,open(p,"w"),indent=2)
PY
}
esperar() { local n="$1" rc="$2"; shift 2; local out; out="$("$@" 2>&1)"; local got=$?
  if [ "$got" = "$rc" ]; then PASS=$((PASS+1)); echo "PASS  $n (rc=$got)"; else FAIL=$((FAIL+1)); echo "FALLA $n (esperado rc=$rc, obtenido rc=$got)"; echo "$out" | sed 's/^/      /' | head -6; fi; }
cond() { local n="$1"; shift; if "$@" >/dev/null 2>&1; then PASS=$((PASS+1)); echo "PASS  $n"; else FAIL=$((FAIL+1)); echo "FALLA $n"; fi; }

echo; echo "--- 1. Registro y subida verificada"
esperar "registrar el MP4 desechable" 0 D registrar 08-render/prueba-desechable.mp4
esperar "registrar el WAV desechable" 0 D registrar 06-audio/prueba-desechable.wav
esperar "subir 08-render (la subida se verifica descargando de vuelta)" 0 D subir 08-render
cond "manifiesto: estado = subido_verificado" test "$(mget 08-render/prueba-desechable.mp4 estado)" = subido_verificado
cond "manifiesto: sha256_remoto_verificado = True" test "$(mget 08-render/prueba-desechable.mp4 sha256_remoto_verificado)" = True
esperar "listar 08-render muestra el archivo" 0 bash -c "cd '$P' && tools/drive.sh listar 08-render | grep -q prueba-desechable.mp4"

echo; echo "--- 2. Rclone.existe sobre Drive real (existe / no existe)"
setm 08-render/prueba-desechable.mp4 aprobado_por_direccion true
esperar "recurso aprobado que YA existe en Drive se rechaza (existe=True)" 1 D subir 08-render
setm 06-audio/prueba-desechable.wav aprobado_por_direccion true
esperar "recurso aprobado que NO existe en Drive sube (existe=False con carpeta remota inexistente)" 0 D subir 06-audio
setm 08-render/prueba-desechable.mp4 aprobado_por_direccion false
setm 06-audio/prueba-desechable.wav aprobado_por_direccion false

echo; echo "--- 3. Descarga con verificación"
rm -f "$P/08-render/prueba-desechable.mp4"
esperar "bajar 08-render restituye el archivo" 0 D bajar 08-render
cond "SHA-256 del archivo bajado = original" test "$(sha256sum "$P/08-render/prueba-desechable.mp4" | cut -c1-64)" = "$H1"
esperar "bajar de nuevo es idempotente" 0 D bajar 08-render

echo; echo "--- 4. Manipulación en Drive detectada"
head -c 4096 /dev/urandom > "$T/alterado.mp4"
rclone copyto "$T/alterado.mp4" "$REMOTE:$FJO_RAIZ/08-render/prueba-desechable.mp4" >/dev/null 2>&1
rm -f "$P/08-render/prueba-desechable.mp4"
esperar "archivo alterado en Drive: bajar falla por SHA-256 (rc=3)" 3 D bajar 08-render
cond "el archivo alterado no se materializó" test ! -e "$P/08-render/prueba-desechable.mp4"

echo; echo "--- 5. Controles locales y de configuración"
esperar "ruta con '..' rechazada" 1 D subir ../x
esperar "carpeta no autorizada rechazada" 1 D subir 00-direccion
esperar "remote inexistente → rc=2 (no se interpreta como «no existe»)" 2 env FJO_REMOTE=remote-que-no-existe bash -c "cd '$P' && tools/drive.sh listar 08-render"

echo; echo "RESUMEN: $PASS pasaron, $FAIL fallaron · informe: $INFORME"
echo "Subárbol desechable en Drive: $REMOTE:$FJO_RAIZ"
if [ "$LIMPIAR" = 1 ]; then
  case "$FJO_RAIZ" in */_prueba_desechable_*) ;; *) echo "RUTA DE LIMPIEZA NO RECONOCIDA: no se borra nada"; exit 1;; esac
  R="n"; if [ "$SI" = 1 ]; then R="s"; else read -r -p "¿Borrar de Drive el subárbol desechable $REMOTE:$FJO_RAIZ? [s/N] " R; fi
  case "$R" in s|S|y|Y) rclone purge "$REMOTE:$FJO_RAIZ" && echo "Subárbol remoto borrado";; *) echo "Subárbol remoto CONSERVADO: bórrelo con: rclone purge \"$REMOTE:$FJO_RAIZ\"";; esac
  rm -rf "$T"
else echo "Se conserva el proyecto temporal: $T"; fi
[ "$FAIL" = 0 ]
