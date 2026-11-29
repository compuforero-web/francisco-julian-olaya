#!/usr/bin/env bash
# Pruebas positivas y negativas de tools/drive.sh (almacén simulado) y tools/verificar_render.sh.
# Uso: tools/pruebas/ejecutar_pruebas.sh [render_prueba_5s.mp4]
# Trabaja en directorios temporales; no modifica el repositorio. Sale 0 si todas las pruebas pasan.
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
PRUEBA="${1:-$REPO/08-render/prueba-tecnica-5s.mp4}"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
PASS=0; FAIL=0
V() { "$REPO/tools/verificar_render.sh" "$@"; }

esperar() {  # esperar "nombre" rc_esperado comando...
  local n="$1" rc="$2"; shift 2
  local out; out="$("$@" 2>&1)"; local got=$?
  if [ "$got" = "$rc" ]; then PASS=$((PASS+1)); echo "PASS  $n (rc=$got)"
  else FAIL=$((FAIL+1)); echo "FALLA $n (esperado rc=$rc, obtenido rc=$got)"; echo "$out" | sed 's/^/      /' | head -8; fi
}
cond() {  # cond "nombre" comando-de-prueba...   (pasa si el comando devuelve 0)
  local n="$1"; shift
  if "$@" >/dev/null 2>&1; then PASS=$((PASS+1)); echo "PASS  $n"; else FAIL=$((FAIL+1)); echo "FALLA $n"; fi
}

echo "=== B. Verificador de render ==="
mk() {  # mk archivo duracion fps WxH pixfmt audio(hz|none|2streams|mono) [extra]
  local f="$1" d="$2" fps="$3" sz="$4" px="$5" au="$6"
  local in=(-f lavfi -i "testsrc2=s=$sz:r=$fps:d=$d")
  local aopt=(-an)
  case "$au" in
    none) ;;
    mono) in+=(-f lavfi -i "sine=frequency=440:sample_rate=48000:d=$d"); aopt=(-c:a aac -b:a 96k -ac 1) ;;
    short) in+=(-f lavfi -i "sine=frequency=440:sample_rate=48000:d=$(( d - 2 ))"); aopt=(-c:a aac -b:a 128k -ac 2) ;;
    2streams) in+=(-f lavfi -i "sine=frequency=440:sample_rate=48000:d=$d" -f lavfi -i "sine=frequency=880:sample_rate=48000:d=$d"); aopt=(-map 0:v -map 1:a -map 2:a -c:a aac -b:a 128k -ac 2) ;;
    *) in+=(-f lavfi -i "sine=frequency=440:sample_rate=$au:d=$d"); aopt=(-c:a aac -b:a 128k -ac 2) ;;
  esac
  ffmpeg -v error -y "${in[@]}" -c:v libx264 -preset ultrafast -pix_fmt "$px" -r "$fps" "${aopt[@]}" -t "$d" "$f"
}
mk "$T/final_ok.mp4"   60 24 1920x1080 yuv420p 48000
mk "$T/prueba_audio.mp4" 5 24 1920x1080 yuv420p 48000
mk "$T/final_sinaudio.mp4" 60 24 1920x1080 yuv420p none
mk "$T/final_44k.mp4"  60 24 1920x1080 yuv420p 44100
mk "$T/final_30fps.mp4" 60 30 1920x1080 yuv420p 48000
mk "$T/final_59s.mp4"  59 24 1920x1080 yuv420p 48000
mk "$T/final_720p.mp4" 60 24 1280x720 yuv420p 48000
mk "$T/final_444.mp4"  60 24 1920x1080 yuv444p 48000
mk "$T/final_2audios.mp4" 60 24 1920x1080 yuv420p 2streams
mk "$T/final_audiocorto.mp4" 60 24 1920x1080 yuv420p short
mk "$T/final_mono.mp4" 60 24 1920x1080 yuv420p mono
mk "$T/prueba_720p.mp4" 5 24 1280x720 yuv420p none
# VFR real: se alteran los tiempos de los paquetes sin recodificar (recodificar los normalizaría)
ffmpeg -v error -y -i "$PRUEBA" -c copy -bsf:v "setts=ts=TS+mod(N\,2)*200" "$T/prueba_vfr.mp4"
cp "$PRUEBA" "$T/prueba_corrupta.mp4"; dd if=/dev/urandom of="$T/prueba_corrupta.mp4" bs=1 count=4000 seek=150000 conv=notrunc 2>/dev/null
echo "esto no es un video" > "$T/basura.mp4"

echo "--- positivas"
esperar "prueba: video sin audio (render de la fase 00)" 0 V --perfil prueba "$PRUEBA"
esperar "prueba: video con audio AAC 48 kHz" 0 V --perfil prueba "$T/prueba_audio.mp4"
esperar "final: 60 s, 1440 fotogramas, AAC 48 kHz estéreo" 0 V --perfil final "$T/final_ok.mp4"
esperar "final: audio mono aprobado con advertencia" 0 V --perfil final "$T/final_mono.mp4"
echo "--- negativas"
esperar "final: rechaza video sin audio" 1 V --perfil final "$T/final_sinaudio.mp4"
esperar "final: rechaza el render de prueba de 5 s" 1 V --perfil final "$PRUEBA"
esperar "final: rechaza audio a 44,1 kHz" 1 V --perfil final "$T/final_44k.mp4"
esperar "final: rechaza 30 fps (1800 fotogramas)" 1 V --perfil final "$T/final_30fps.mp4"
esperar "final: rechaza duración de 59 s" 1 V --perfil final "$T/final_59s.mp4"
esperar "final: rechaza 1280x720" 1 V --perfil final "$T/final_720p.mp4"
esperar "final: rechaza yuv444p" 1 V --perfil final "$T/final_444.mp4"
esperar "final: rechaza dos flujos de audio" 1 V --perfil final "$T/final_2audios.mp4"
esperar "final: rechaza audio 2 s más corto (desfase)" 1 V --perfil final "$T/final_audiocorto.mp4"
esperar "prueba: rechaza 1280x720" 1 V --perfil prueba "$T/prueba_720p.mp4"
esperar "prueba: rechaza fotogramas a ritmo variable" 1 V --perfil prueba "$T/prueba_vfr.mp4"
esperar "prueba: rechaza archivo con errores de decodificación" 1 V --perfil prueba "$T/prueba_corrupta.mp4"
esperar "rechaza archivo que no es video" 1 V --perfil prueba "$T/basura.mp4"
esperar "rechaza archivo inexistente" 1 V --perfil prueba "$T/no_existe.mp4"
esperar "rechaza perfil desconocido" 1 V --perfil otro "$PRUEBA"
esperar "rechaza uso sin perfil" 1 V "$PRUEBA"

echo; echo "=== A. Drive seguro (almacén simulado) ==="
mkproj() { local p="$1"; mkdir -p "$p/tools"; cp "$REPO/tools/drive.py" "$REPO/tools/drive.sh" "$p/tools/"
  local c; for c in 04-personajes 05-escenarios 06-audio 08-render 10-entrega 00-direccion; do mkdir -p "$p/$c"; done
  echo '{"version":1,"assets":[]}' > "$p/MANIFIESTO_ASSETS.json"; }
A="$T/A"; B="$T/B"; STORE="$T/store"; mkdir -p "$STORE"
mkproj "$A"; mkproj "$B"
head -c 2048 /dev/urandom > "$A/06-audio/voz.wav"; head -c 4096 /dev/urandom > "$A/08-render/clip.mp4"
head -c 1024 /dev/urandom > "$A/04-personajes/ref.png"; echo texto > "$A/06-audio/nota.txt"; touch "$A/06-audio/.gitkeep"
DA() { ( cd "$A" && FJO_ALMACEN_SIMULADO="$STORE" tools/drive.sh "$@" ); }
DB() { ( cd "$B" && FJO_ALMACEN_SIMULADO="$STORE" tools/drive.sh "$@" ); }
setm() { python3 - "$1" "$2" "$3" "$4" <<'P'
import json,sys
p,ruta,campo,val=sys.argv[1:5]; m=json.load(open(p))
for a in m["assets"]:
    if a["ruta_local"]==ruta: a[campo]=(val=="true")
json.dump(m,open(p,"w"),indent=2)
P
}

echo "--- positivas"
esperar "registrar voz.wav" 0 DA registrar 06-audio/voz.wav
esperar "registrar clip.mp4" 0 DA registrar 08-render/clip.mp4
esperar "registrar ref.png" 0 DA registrar 04-personajes/ref.png
esperar "subir 06-audio" 0 DA subir 06-audio
cond "el almacén recibió voz.wav" test -f "$STORE/fjo-simulado/06-audio/voz.wav"
cond "formato no permitido (nota.txt, .gitkeep) no se subió" bash -c "[ ! -e '$STORE/fjo-simulado/06-audio/nota.txt' ] && [ ! -e '$STORE/fjo-simulado/06-audio/.gitkeep' ]"
esperar "subir 08-render y 04-personajes (con barra final)" 0 DA subir 04-personajes/
DA subir 08-render >/dev/null 2>&1
esperar "listar 06-audio" 0 DA listar 06-audio
cond "listar muestra voz.wav" bash -c "DA() { ( cd '$A' && FJO_ALMACEN_SIMULADO='$STORE' tools/drive.sh \"\$@\" ); }; DA listar 06-audio | grep -q voz.wav"
cp "$A/MANIFIESTO_ASSETS.json" "$B/MANIFIESTO_ASSETS.json"
esperar "bajar 06-audio en proyecto limpio (SHA-256 verificado)" 0 DB bajar 06-audio
cond "archivo bajado idéntico al original" cmp "$A/06-audio/voz.wav" "$B/06-audio/voz.wav"
esperar "bajar de nuevo es idempotente" 0 DB bajar 06-audio

echo "--- negativas: rutas y enlaces"
esperar "rechaza ruta absoluta /etc" 1 DA subir /etc
esperar "rechaza ruta absoluta dentro del proyecto" 1 DA subir "$A/06-audio"
esperar "rechaza '..'" 1 DA subir ../06-audio
esperar "rechaza '08-render/../.git'" 1 DA subir 08-render/../.git
esperar "rechaza 'x/../06-audio'" 1 DA listar x/../06-audio
esperar "rechaza barra invertida" 1 DA subir '06-audio\x'
esperar "rechaza carpeta no autorizada 00-direccion" 1 DA subir 00-direccion
esperar "rechaza carpeta vacía" 1 DA subir ""
esperar "rechaza registrar ruta absoluta" 1 DA registrar /etc/passwd
esperar "rechaza registrar con '..'" 1 DA registrar 06-audio/../00-direccion/x.png
ln -s /etc/hostname "$A/06-audio/enlace.wav"
esperar "rechaza enlace simbólico a archivo fuera del proyecto" 1 DA subir 06-audio
esperar "rechaza registrar un enlace simbólico" 1 DA registrar 06-audio/enlace.wav
rm "$A/06-audio/enlace.wav"
mkdir "$T/fuera"; echo x > "$T/fuera/a.png"; ln -s "$T/fuera" "$A/06-audio/sub"
esperar "rechaza enlace simbólico a carpeta" 1 DA subir 06-audio
rm "$A/06-audio/sub"
mkproj "$T/C"; mv "$T/C/10-entrega" "$T/C/viejo"; ln -s "$T/fuera" "$T/C/10-entrega"
esperar "rechaza carpeta autorizada que es enlace simbólico" 1 bash -c "cd '$T/C' && FJO_ALMACEN_SIMULADO='$STORE' tools/drive.sh subir 10-entrega"

echo "--- negativas: manifiesto y SHA-256"
echo nuevo > "$A/06-audio/nuevo.wav"
esperar "rechaza subir archivo no registrado" 1 DA subir 06-audio
rm "$A/06-audio/nuevo.wav"
cp "$A/06-audio/voz.wav" "$T/voz.bak"; echo corrompido >> "$A/06-audio/voz.wav"
esperar "rechaza subir con SHA-256 local alterado" 3 DA subir 06-audio
cp "$T/voz.bak" "$A/06-audio/voz.wav"
cp "$STORE/fjo-simulado/08-render/clip.mp4" "$T/clip.bak"; echo malicioso >> "$STORE/fjo-simulado/08-render/clip.mp4"
esperar "rechaza bajar contenido alterado en el almacén (SHA-256)" 3 DB bajar 08-render
cond "no materializó el archivo alterado" test ! -e "$B/08-render/clip.mp4"
cond "no quedan temporales de descarga" bash -c "! ls -d '$B'/.fjo-staging-* 2>/dev/null"
cp "$T/clip.bak" "$STORE/fjo-simulado/08-render/clip.mp4"
echo sh > "$STORE/fjo-simulado/06-audio/script.sh"; head -c 100 /dev/urandom > "$STORE/fjo-simulado/06-audio/virus.exe"
ln -s /etc/passwd "$STORE/fjo-simulado/06-audio/enlace.wav"
rm -f "$B/06-audio/voz.wav"
esperar "bajar ignora .sh/.exe y enlaces simbólicos del almacén" 0 DB bajar 06-audio
cond "no se materializaron .sh, .exe ni el enlace" bash -c "[ ! -e '$B/06-audio/script.sh' ] && [ ! -e '$B/06-audio/virus.exe' ] && [ ! -e '$B/06-audio/enlace.wav' ]"
cond "sí se bajó el archivo legítimo" test -f "$B/06-audio/voz.wav"
head -c 300 /dev/urandom > "$STORE/fjo-simulado/06-audio/extra.wav"
rm -f "$B/06-audio/voz.wav"
esperar "rechaza bajar archivo no registrado (no se aplica nada: se valida todo antes)" 1 DB bajar 06-audio
cond "no se materializó nada por el rechazo" test ! -e "$B/06-audio/voz.wav"
rm "$STORE/fjo-simulado/06-audio/extra.wav"

echo "--- negativas: recursos aprobados"
setm "$A/MANIFIESTO_ASSETS.json" 06-audio/voz.wav aprobado_por_direccion true
cp "$A/MANIFIESTO_ASSETS.json" "$B/MANIFIESTO_ASSETS.json"
esperar "rechaza sobrescribir en Drive un recurso aprobado" 1 DA subir 06-audio
setm "$A/MANIFIESTO_ASSETS.json" 06-audio/voz.wav sobrescritura_autorizada true
esperar "permite sobrescribir con autorización del director" 0 DA subir 06-audio
setm "$A/MANIFIESTO_ASSETS.json" 06-audio/voz.wav sobrescritura_autorizada false
echo distinto > "$B/06-audio/voz.wav"
esperar "rechaza bajar sobre archivo local distinto de recurso aprobado" 1 DB bajar 06-audio
cond "el archivo local aprobado quedó intacto" grep -q distinto "$B/06-audio/voz.wav"
setm "$B/MANIFIESTO_ASSETS.json" 06-audio/voz.wav sobrescritura_autorizada true
esperar "permite bajar sobre aprobado con autorización" 0 DB bajar 06-audio
echo cambio >> "$A/06-audio/voz.wav"
esperar "rechaza registrar nuevo SHA de recurso aprobado sin autorización" 1 DA registrar 06-audio/voz.wav

echo "--- negativas: herramientas"
if command -v rclone >/dev/null; then echo "OMITIDA: rclone está instalado"; else
  esperar "sin rclone ni almacén simulado: falla con código 2" 2 bash -c "cd '$A' && env -u FJO_ALMACEN_SIMULADO tools/drive.sh listar 06-audio"; fi

echo; echo "=== Regresión Orden 004 ==="
mget() { python3 - "$1" "$2" "$3" <<'P'
import json,sys
m=json.load(open(sys.argv[1]))
print(next((a.get(sys.argv[3]) for a in m["assets"] if a["ruta_local"]==sys.argv[2]), "NO-EXISTE"))
P
}
echo "--- 1. Escapes por enlaces en rutas de destino que aún no existen"
mkdir -p "$A/08-render/sub/deep"; head -c 500 /dev/urandom > "$A/08-render/sub/deep/x.mp4"
DA registrar 08-render/sub/deep/x.mp4 >/dev/null; DA subir 08-render >/dev/null 2>&1
cond "el almacén recibió la ruta anidada" test -f "$STORE/fjo-simulado/08-render/sub/deep/x.mp4"
mkd() { local dir_nuevo="$T/$1"; mkproj "$dir_nuevo"; cp "$A/MANIFIESTO_ASSETS.json" "$dir_nuevo/MANIFIESTO_ASSETS.json"; echo "$dir_nuevo"; }
DD() { ( cd "$1" && shift && FJO_ALMACEN_SIMULADO="$STORE" tools/drive.sh "$@" ); }
D1="$(mkd D1)"; mkdir "$T/fuera1"; ln -s "$T/fuera1" "$D1/08-render/sub"
esperar "rechaza destino: 'sub' es enlace a carpeta existente (sin 'deep')" 1 DD "$D1" bajar 08-render
cond "no se escribió nada fuera del proyecto (enlace a carpeta existente)" bash -c "[ -z \"\$(ls -A '$T/fuera1')\" ]"
D2="$(mkd D2)"; ln -s "$T/no_existe_destino" "$D2/08-render/sub"
esperar "rechaza destino: 'sub' es enlace colgante" 1 DD "$D2" bajar 08-render
cond "no se creó la carpeta apuntada por el enlace colgante" test ! -e "$T/no_existe_destino"
D3="$(mkd D3)"; mkdir "$D3/08-render/sub"; mkdir "$T/fuera3"; ln -s "$T/fuera3" "$D3/08-render/sub/deep"
esperar "rechaza destino: enlace en un componente intermedio existente" 1 DD "$D3" bajar 08-render
cond "no se escribió nada fuera (componente intermedio)" bash -c "[ -z \"\$(ls -A '$T/fuera3')\" ]"
D4="$(mkd D4)"; echo archivo > "$D4/08-render/sub"
esperar "rechaza destino: un archivo ocupa el lugar de una carpeta" 1 DD "$D4" bajar 08-render
D5="$(mkd D5)"
esperar "acepta destino anidado legítimo que aún no existe" 0 DD "$D5" bajar 08-render
cond "el archivo anidado se materializó dentro del proyecto" test -f "$D5/08-render/sub/deep/x.mp4"

echo "--- 2. Rclone.existe distingue 'no existe' de errores; 3. verificación tras subir"
mkdir -p "$T/bin"; cat > "$T/bin/rclone" <<'STUB'
#!/usr/bin/env bash
# rclone SIMULADO para pruebas (no es Google Drive): remote fjo-drive: -> $STUB_DIR
cmd="$1"; shift
loc() { echo "$STUB_DIR/${1#fjo-drive:}"; }
case "$cmd" in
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
esac
exit 0
STUB
chmod +x "$T/bin/rclone"
E="$T/E"; mkproj "$E"; head -c 800 /dev/urandom > "$E/06-audio/a.wav"; head -c 800 /dev/urandom > "$E/06-audio/b.wav"
DR() { local modo="$1"; shift; ( cd "$E" && env PATH="$T/bin:$PATH" STUB_DIR="$T/drive_stub" STUB_MODE="$modo" tools/drive.sh "$@" ); }
( cd "$E" && tools/drive.sh registrar 06-audio/a.wav && tools/drive.sh registrar 06-audio/b.wav ) >/dev/null
M="$E/MANIFIESTO_ASSETS.json"; mkdir -p "$T/drive_stub"
cond "estado inicial: local_pendiente_de_subir" test "$(mget "$M" 06-audio/a.wav estado)" = local_pendiente_de_subir
python3 - "$M" <<'P'
import json,sys
m=json.load(open(sys.argv[1]))
for a in m['assets']: a['aprobado_por_direccion']=True
json.dump(m,open(sys.argv[1],'w'),indent=2)
P
esperar "errores de AUTENTICACIÓN al comprobar existencia detienen la escritura (rc=2)" 2 DR auth subir 06-audio
cond "con error de autenticación no se subió nada" bash -c "[ -z \"\$(find '$T/drive_stub' -type f)\" ]"
esperar "error de CONEXIÓN detiene la escritura (rc=2)" 2 DR conexion subir 06-audio
esperar "error de PERMISOS detiene la escritura (rc=2)" 2 DR permisos subir 06-audio
cond "tras los errores no se subió nada" bash -c "[ -z \"\$(find '$T/drive_stub' -type f)\" ]"
cond "tras los errores el manifiesto sigue sin marcar como subido" test "$(mget "$M" 06-audio/a.wav estado)" = local_pendiente_de_subir
esperar "archivo inexistente (rclone código 3) se trata como 'no existe' y sube (rc=0)" 0 DR ok subir 06-audio
cond "subida real con rclone simulado: archivo remoto presente" test -f "$T/drive_stub/GLOBALT_ROBOTICS/francisco-julian-olaya/06-audio/a.wav"
cond "manifiesto: a.wav estado = subido_verificado" test "$(mget "$M" 06-audio/a.wav estado)" = subido_verificado
cond "manifiesto: a.wav sha256_remoto_verificado = True" test "$(mget "$M" 06-audio/a.wav sha256_remoto_verificado)" = True
esperar "recurso aprobado que ya existe en Drive se detecta y se rechaza (rc=1)" 1 DR ok subir 06-audio
rm -rf "$T/drive_stub"; mkdir "$T/drive_stub"
python3 - "$M" <<'P'
import json,sys
m=json.load(open(sys.argv[1]))
for a in m['assets']: a.update(aprobado_por_direccion=False, estado='local_pendiente_de_subir', sha256_remoto_verificado=False)
json.dump(m,open(sys.argv[1],'w'),indent=2)
P
esperar "copia remota corrupta: la subida falla por SHA-256 (rc=3)" 3 DR corrompe subir 06-audio
cond "copia remota corrupta: el manifiesto NO se marca como verificado" test "$(mget "$M" 06-audio/a.wav estado)" = local_pendiente_de_subir
cond "copia remota corrupta: sha256_remoto_verificado sigue False" test "$(mget "$M" 06-audio/a.wav sha256_remoto_verificado)" = False
rm -rf "$T/drive_stub"; mkdir "$T/drive_stub"; DR ok subir 06-audio >/dev/null 2>&1
rm -f "$E/06-audio/a.wav" "$E/06-audio/b.wav"
esperar "bajar con rclone simulado verifica y materializa (rc=0)" 0 DR ok bajar 06-audio
cond "bajar con rclone simulado: archivos presentes" bash -c "[ -f '$E/06-audio/a.wav' ] && [ -f '$E/06-audio/b.wav' ]"
echo contenido-nuevo >> "$E/06-audio/a.wav"; ( cd "$E" && tools/drive.sh registrar 06-audio/a.wav ) >/dev/null
cond "al cambiar el hash, registrar restablece el estado de verificación" test "$(mget "$M" 06-audio/a.wav estado)" = local_pendiente_de_subir

echo; echo "RESUMEN: $PASS pasaron, $FAIL fallaron"
[ "$FAIL" = 0 ]
