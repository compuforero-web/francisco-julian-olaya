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
mkdir -p "$T/bin"; cp "$REPO/tools/pruebas/rclone_simulado.sh" "$T/bin/rclone"; chmod +x "$T/bin/rclone"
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
cond "subida real con rclone simulado: archivo remoto presente" test -f "$T/drive_stub/GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya/06-audio/a.wav"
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

echo; echo "=== Orden 007: Piper (servidor simulado), Drive real (autoensayo) y tiempos del animatic ==="
echo "--- Piper: flujo completo con voces y piper SIMULADOS (valida el script, no las voces)"
MP="$T/mockpiper"
for vz in "ald medium unlicense" "claude high apache-2.0"; do set -- $vz; mkdir -p "$MP/resolve/main/es/es_MX/$1/$2"
  head -c 3000 /dev/urandom > "$MP/resolve/main/es/es_MX/$1/$2/es_MX-$1-$2.onnx"; echo '{"audio":{"sample_rate":22050}}' > "$MP/resolve/main/es/es_MX/$1/$2/es_MX-$1-$2.onnx.json"
  printf "# Model card\nDataset license: %s\n" "$3" > "$MP/resolve/main/es/es_MX/$1/$2/MODEL_CARD"; done
mkdir -p "$T/fakepiper/piper"; cat > "$T/fakepiper/piper/__main__.py" <<'FAKE'
import sys, wave, argparse
a = argparse.ArgumentParser(); a.add_argument("-m"); a.add_argument("-c"); a.add_argument("-f"); o = a.parse_args()
t = sys.stdin.read(); n = int(22050 * max(1, len(t)) * 0.065)
w = wave.open(o.f, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes(b"\x00\x00" * n); w.close()
FAKE
PP() { PYTHONPATH="$T/fakepiper" python3 -I "$REPO/tools/voces/probar_piper.py" "$@"; }
esperar "Piper: descarga, hashes, fichas y síntesis (rc=0)" 0 PP --salida "$T/pp1" --base "file://$MP"
cond "Piper: informe JSON y Markdown generados" bash -c "[ -f '$T/pp1/informe_piper.json' ] && [ -f '$T/pp1/informe_piper.md' ] && [ -f '$T/pp1/hashes_obtenidos.json' ]"
cond "Piper: 13 WAV por voz (7 bloques + 6 frases de pronunciación)" bash -c "[ \$(ls '$T/pp1/audio' | grep -c 'es_MX-ald-medium') = 13 ]"
cond "Piper: las dos fichas de licencia coinciden con lo declarado" python3 -c "
import json,sys; d=json.load(open('$T/pp1/informe_piper.json')); sys.exit(0 if all(v['ficha']['coincide_con_lo_declarado'] for v in d['voces']) and not d['errores'] else 1)"
cond "Piper: detecta desborde del epílogo en el hueco literal y no en P1" python3 -c "
import json,sys; d=json.load(open('$T/pp1/informe_piper.json')); r=d['voces'][0]['sintesis']['resumen']; sys.exit(0 if 'b7' in r['desbordes_literal'] and 'b7' not in r['desbordes_P1'] else 1)"
python3 - "$T/pp1/hashes_obtenidos.json" "$T/hex.json" <<'P'
import json,sys; h=json.load(open(sys.argv[1])); h["es_MX-ald-medium"]["onnx"]="0"*64; json.dump(h,open(sys.argv[2],"w"))
P
esperar "Piper: hash esperado distinto → rc=3" 3 PP --salida "$T/pp2" --base "file://$MP" --hashes-esperados "$T/hex.json" --sin-sintesis
esperar "Piper: reutilizar los hashes obtenidos → rc=0" 0 PP --salida "$T/pp3" --base "file://$MP" --hashes-esperados "$T/pp1/hashes_obtenidos.json" --sin-sintesis
cp -r "$MP" "$T/mockpiper2"; printf "# Model card\nDataset license: mit\n" > "$T/mockpiper2/resolve/main/es/es_MX/claude/high/MODEL_CARD"
esperar "Piper: ficha que no menciona la licencia declarada → rc=3" 3 PP --salida "$T/pp4" --base "file://$T/mockpiper2" --sin-sintesis
esperar "Piper: origen inalcanzable → rc=2 (no se rodea)" 2 PP --salida "$T/pp5" --base "file://$T/no_existe" --sin-sintesis

echo "--- Drive real: autoensayo del script contra rclone SIMULADO (no es Google Drive)"
mkdir -p "$T/stub7"
esperar "drive_real.sh con rclone simulado correcto (rc=0)" 0 env PATH="$T/bin:$PATH" STUB_DIR="$T/stub7" STUB_MODE=ok "$REPO/tools/pruebas/drive_real.sh" --si --informe "$T/inf_ok.txt"
cond "drive_real.sh: 16 pasaron, 0 fallaron" grep -q "RESUMEN: 16 pasaron, 0 fallaron" "$T/inf_ok.txt"
cond "drive_real.sh: borró el subárbol desechable" bash -c "[ -z \"\$(find '$T/stub7' -type f)\" ]"
esperar "drive_real.sh con errores de autenticación simulados no aprueba (rc=1)" 1 env PATH="$T/bin:$PATH" STUB_DIR="$T/stub7" STUB_MODE=auth "$REPO/tools/pruebas/drive_real.sh" --si --informe "$T/inf_auth.txt"
esperar "drive_real.sh con copia remota corrupta no aprueba (rc=1)" 1 env PATH="$T/bin:$PATH" STUB_DIR="$T/stub7" STUB_MODE=corrompe "$REPO/tools/pruebas/drive_real.sh" --si --informe "$T/inf_corr.txt"
esperar "drive_real.sh sin rclone: falla con rc=2" 2 env -i PATH="/usr/bin:/bin" HOME="$T" bash "$REPO/tools/pruebas/drive_real.sh" --si --informe "$T/inf_sin.txt"

echo "--- Animatic: lógica de tiempos (desbordes y huecos) con audios sintéticos"
AN="$T/an"; mkdir -p "$AN/w"
ffmpeg -v error -y -f lavfi -i "sine=frequency=300:sample_rate=22050:duration=7" "$AN/w/m1.wav"
ffmpeg -v error -y -f lavfi -i "sine=frequency=400:sample_rate=22050:duration=4" "$AN/w/m2.wav"
cat > "$AN/g.json" <<'JSON'
{"fps":24,"duracion_s":20,"etiqueta_ia":"IA","credito":"X","segmentos":[
 {"id":"m1","nombre":"Uno","grupo":"principal","inicio_s":0,"fin_s":6,"texto":"uno","visual":""},
 {"id":"m2","nombre":"Dos","grupo":"principal","inicio_s":6,"fin_s":12,"texto":"dos","visual":""},
 {"id":"m3","nombre":"Tarjeta","grupo":"tarjeta","inicio_s":12,"fin_s":20,"texto":"","visual":""}]}
JSON
echo '{"huecos":{"m1":[0,7.5],"m2":[7.5,12],"m3":[12,20]}}' > "$AN/aj.json"
echo '{"huecos":{"m1":[0,7.5],"m2":[8.0,12],"m3":[12,20]}}' > "$AN/aj_malo.json"
PA() { python3 -I "$REPO/tools/animatic/preparar_animatic.py" --guion "$AN/g.json" --wavs "$AN/w" --ajuste "$AN/aj.json" "$@"; }
esperar "animatic literal: genera datos y audio (rc=0)" 0 PA --variante literal --props "$AN/lit.json" --audio "$AN/lit.wav"
cond "animatic literal: 2 avisos (voz que rebasa + voz tardía)" python3 -c "
import json,sys; d=json.load(open('$AN/lit.json')); sys.exit(0 if len(d['avisos'])==2 and abs(d['avisos'][0]['exceso_s']-1.0)<0.01 else 1)"
cond "animatic literal: la voz de m2 espera a la anterior (7,3 s)" python3 -c "
import json,sys; d=json.load(open('$AN/lit.json')); b={x['id']:x for x in d['bloques']}; sys.exit(0 if abs(b['m2']['voz_inicio_s']-7.3)<0.01 else 1)"
cond "animatic: la pista de audio dura 20 s, estéreo 48 kHz" bash -c "[ \"\$(ffprobe -v error -show_entries stream=sample_rate,channels,duration -of csv=p=0 '$AN/lit.wav')\" = '48000,2,20.000000' ]"
esperar "animatic ajustado: sin avisos (rc=0)" 0 PA --variante ajustado --props "$AN/ajd.json" --audio "$AN/ajd.wav"
cond "animatic ajustado: 0 avisos" python3 -c "
import json,sys; sys.exit(0 if len(json.load(open('$AN/ajd.json'))['avisos'])==0 else 1)"
esperar "animatic: huecos discontinuos se rechazan (rc=1)" 1 python3 -I "$REPO/tools/animatic/preparar_animatic.py" --guion "$AN/g.json" --wavs "$AN/w" --ajuste "$AN/aj_malo.json" --variante ajustado --props "$AN/x.json" --audio "$AN/x.wav"
esperar "animatic: variante ajustado sin --ajuste se rechaza" 1 python3 -I "$REPO/tools/animatic/preparar_animatic.py" --guion "$AN/g.json" --wavs "$AN/w" --variante ajustado --props "$AN/y.json" --audio "$AN/y.wav"

echo; echo "=== D. Storyboard y recursos visuales (Orden 008) ==="
SB="$T/sb"; mkdir -p "$SB/tools/storyboard" "$SB/03-storyboard/datos" "$SB/03-storyboard/esquemas"
mkdir -p "$SB/02-guion"; cp "$REPO/02-guion/GUION_V04.md" "$SB/02-guion/"; cp "$REPO"/tools/storyboard/*.py "$SB/tools/storyboard/"; mkdir -p "$SB/tools/paquete" "$SB/07-animacion/src/datos"; cp "$REPO"/tools/paquete/*.py "$SB/tools/paquete/"; cp "$REPO/07-animacion/src/datos/escenas_e05.props.json" "$SB/07-animacion/src/datos/"; cp "$REPO"/03-storyboard/datos/*.json "$SB/03-storyboard/datos/"
GS() { python3 -I "$SB/tools/storyboard/generar_storyboard.py" "$@"; }
MUT() {  # MUT archivo "codigo python que modifica d"  (restaura el original después)
  cp "$SB/03-storyboard/datos/$1" "$SB/orig.json"
  python3 -c "
import json; f='$SB/03-storyboard/datos/$1'; d=json.load(open(f)); $2
json.dump(d,open(f,'w'),ensure_ascii=False)"
}
REST() { cp "$SB/orig.json" "$SB/03-storyboard/datos/$1"; }
esperar "storyboard: datos del repositorio válidos (rc=0)" 0 GS --comprobar
esperar "storyboard: genera documentos y esquema (rc=0)" 0 GS
cond "storyboard: hoja de esquema PNG creada" test -s "$SB/03-storyboard/esquemas/hoja_storyboard.png"
cond "storyboard: los cuatro documentos derivados del repositorio están al día" bash -c "for f in STORYBOARD_V04_P1.md PROMPTS_RECURSOS.md LISTA_RECURSOS.md PAQUETE_PRODUCCION_01.md; do cmp -s '$SB/03-storyboard/'\$f '$REPO/03-storyboard/'\$f || exit 1; done"
MUT storyboard_v04_p1.json "d['planos'][3]['f0']+=1"
esperar "storyboard: hueco entre planos se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][-1]['f1']=1400"
esperar "storyboard: total distinto de 1440 se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][0]['capas'].append('R-NO-EXISTE')"
esperar "storyboard: recurso inexistente se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][0]['etiqueta_ia']=False"
esperar "storyboard: etiqueta de IA ausente en una recreación se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][0]['camara']['zoom']=[1.0,1.6]"
esperar "storyboard: zoom fuera de reglas se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT recursos.json "d['recursos'][0]['cubre_px']=1900"
esperar "recursos: capa que mostraría bordes se rechaza (rc=1)" 1 GS --comprobar; REST recursos.json
MUT recursos.json "d['recursos'][0]['ancho']=2000"
esperar "recursos: densidad insuficiente para el zoom se rechaza (rc=1)" 1 GS --comprobar; REST recursos.json
MUT recursos.json "d['recursos'][0]['sujeto']+=', bloody execution scene'"
esperar "recursos: prompt con violencia se rechaza (rc=1)" 1 GS --comprobar; REST recursos.json
MUT recursos.json "d['recursos'][4]['sujeto']+=', portrait of Francisco Olaya'"
esperar "recursos: prompt con retrato de persona real se rechaza (rc=1)" 1 GS --comprobar; REST recursos.json
MUT estilo.json "d['paleta']['blanco_calido']='#777777'"
esperar "estilo: contraste insuficiente de la etiqueta se rechaza (rc=1)" 1 GS --comprobar; REST estilo.json
MUT estilo.json "d['etiqueta_ia']['tamano_px_1080p']=30"
esperar "estilo: etiqueta de 30 px se rechaza (rc=1)" 1 GS --comprobar; REST estilo.json
MUT storyboard_v04_p1.json "d['planos'][11]['accion']=d['planos'][11]['accion'].replace('Francisco Julián Olaya','José Antonio Olaya')"
esperar "Orden 009: identidad errónea en P12 (padre en el registro) se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['bloques'][6]['texto']=d['bloques'][6]['texto'].replace('registro realista','registro')"
esperar "Orden 009: b7 sin «realista» (no literal de V04) se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][15]['accion']=d['planos'][15]['accion'].replace('La fecha exacta sigue en estudio','Fuentes secundarias discrepan')"
esperar "Orden 009: P16 con «discrepan» en plural se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][16]['entrada']={'tipo':'Fundido desde negro','fotogramas':12}"
esperar "Orden 009: P17 con fundido de entrada se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
MUT storyboard_v04_p1.json "d['planos'][14]['texto_pantalla']='Rango atribuido (H01) + subtítulo'; d['planos'][14]['accion']='Línea resaltada: teniente'"
esperar "Orden 009: rango sin atribuir al «registro realista» se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
PQ="$T/paq"; mkdir -p "$PQ"
python3 -I - "$SB" "$PQ" <<'PYEOF'
import json, sys
from PIL import Image, ImageDraw
sb, out = sys.argv[1], sys.argv[2]
rc = json.load(open(sb + "/03-storyboard/datos/recursos.json"))
for r in rc["recursos"]:
    if r["id"] not in rc["paquetes"][0]["recursos"]: continue
    w, h = r["ancho"], r["alto"]
    if r["alfa"]:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rectangle([w*0.3, h*0.3, w*0.7, h*0.9], fill=(120, 80, 50, 255))
    else:
        im = Image.new("RGB", (w, h), (40, 50, 70))
    im.save(out + "/" + r["id"] + ".png")
PYEOF
VP() { python3 -I "$SB/tools/storyboard/verificar_paquete.py" --paquete PAQ-01 "$@"; }
esperar "paquete PAQ-01 sintético supera la verificación técnica (rc=0)" 0 VP --carpeta "$PQ" --registro "$PQ/reg.json"
cond "paquete: el registro tiene 7 recursos con SHA-256 y sin aprobar" python3 -c "
import json,sys; d=json.load(open('$PQ/reg.json')); sys.exit(0 if len(d['recursos'])==7 and all(len(r['sha256'])==64 and r['aprobado_por_direccion'] is False for r in d['recursos']) else 1)"
esperar "paquete: previsualización de P07 (rc=0)" 0 VP --carpeta "$PQ" --previsualizar P07 --salida "$PQ/p07.png"
cond "paquete: la previsualización existe" test -s "$PQ/p07.png"
rm "$PQ/R-E05-L1.png"
esperar "paquete: falta un recurso se rechaza (rc=1)" 1 VP --carpeta "$PQ"
python3 -I -c "
from PIL import Image; Image.new('RGB',(3200,1800),(40,50,70)).save('$PQ/R-E05-L1.png')
Image.new('RGB',(1200,675),(40,50,70)).save('$PQ/R-E05-L1_pequeno.png')"
cp "$PQ/R-E05-L1_pequeno.png" "$PQ/R-E05-L1.png"
esperar "paquete: ancho inferior al mínimo se rechaza (rc=1)" 1 VP --carpeta "$PQ"
python3 -I -c "
from PIL import Image; Image.new('RGB',(3200,1800),(40,50,70)).save('$PQ/R-E05-L1.png')
Image.new('RGB',(2048,3072),(200,0,200)).save('$PQ/R-C01-B.png')"
esperar "paquete: personaje sin alfa (fondo sin recortar) se rechaza (rc=1)" 1 VP --carpeta "$PQ"
python3 -I -c "
from PIL import Image; Image.new('RGBA',(3200,1800),(40,50,70,255)).save('$PQ/R-E05-L2.png')"
esperar "paquete: capa con alfa totalmente opaca se rechaza (rc=1)" 1 VP --carpeta "$PQ"
MUT storyboard_v04_p1.json "d['planos'][8]['capas'].append('R-C01-B')"
esperar "Orden 010: cuerpo completo junto con cabeza/manos (duplicado) se rechaza (rc=1)" 1 GS --comprobar; REST storyboard_v04_p1.json
esperar "Orden 010: props de las escenas P07/P09/P10 al día con el storyboard (rc=0)" 0 python3 -I "$REPO/tools/storyboard/generar_props_escenas.py" --comprobar
echo "--- Integración local del PAQ-01 (Orden 010) con imágenes sintéticas ---"
SY="$T/syn"; python3 -I "$SB/tools/paquete/crear_sinteticos.py" --salida "$SY" >/dev/null
mkzip() {  # mkzip salida.zip dir [extra_nombre extra_contenido]
  python3 -I - "$@" <<'PYEOF'
import sys, os, zipfile, json, hashlib
out, d = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, "w") as z:
    reg = []
    for f in sorted(os.listdir(d)):
        z.write(os.path.join(d, f), "PAQ-01/" + f); reg.append({"id": f[:-4], "sha256": hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()})
    z.writestr("PAQ-01/registro.json", json.dumps({"recursos": reg})); z.writestr("PAQ-01/LEEME.txt", "x")
    if len(sys.argv) > 3: z.writestr(sys.argv[3], sys.argv[4])
PYEOF
}
mkzip "$T/ok.zip" "$SY"; HOK="$(sha256sum "$T/ok.zip" | cut -d' ' -f1)"
IN() { python3 -I "$SB/tools/paquete/integrar_paq01.py" "$@"; }
esperar "integración: ZIP correcto con su hash (rc=0)" 0 IN --zip "$T/ok.zip" --destino "$T/out1" --sha256 "$HOK"
cond "integración: original/ y trabajo/ extraídos con los 7 PNG" bash -c "[ \$(ls '$T/out1/PAQ-01/original'/R-*.png | wc -l) = 7 ] && [ \$(ls '$T/out1/PAQ-01/trabajo'/R-*.png | wc -l) = 7 ]"
esperar "integración: hash distinto del esperado se rechaza sin extraer (rc=2)" 2 IN --zip "$T/ok.zip" --destino "$T/out2" --sha256 "$(printf 0%.0s $(seq 64))"
cond "integración: nada extraído tras rechazo por hash" test ! -e "$T/out2/PAQ-01/original"
mkzip "$T/slip.zip" "$SY" "PAQ-01/../evil.png" "x"; HS="$(sha256sum "$T/slip.zip" | cut -d' ' -f1)"
esperar "integración: ZIP con «..» (zip-slip) se rechaza (rc=2)" 2 IN --zip "$T/slip.zip" --destino "$T/out3" --sha256 "$HS"
cond "integración: nada escapó del destino (evil.png no existe)" bash -c "! find '$T' -name evil.png | grep -q ."
mkzip "$T/extra.zip" "$SY" "PAQ-01/script.sh" "x"; HE="$(sha256sum "$T/extra.zip" | cut -d' ' -f1)"
esperar "integración: archivo inesperado en el ZIP se rechaza (rc=2)" 2 IN --zip "$T/extra.zip" --destino "$T/out4" --sha256 "$HE"
esperar "integración: destino dentro del repositorio se rechaza (rc=2)" 2 IN --zip "$T/ok.zip" --destino "$SB/dentro" --sha256 "$HOK"
SY2="$T/syn2"; cp -r "$SY" "$SY2"
python3 -I - "$SY2" <<'PYEOF'
import sys
from PIL import Image
r = sys.argv[1] + "/R-C01-D.png"; im = Image.open(r).convert("RGBA"); im.putpixel((0, im.height - 1), (90, 62, 40, 45)); im.save(r)
PYEOF
mkzip "$T/borde.zip" "$SY2"; HB="$(sha256sum "$T/borde.zip" | cut -d' ' -f1)"
esperar "integración: alfa 45 en esquina se detecta y la verificación técnica falla (rc=1)" 1 IN --zip "$T/borde.zip" --destino "$T/out5" --sha256 "$HB"
esperar "integración: --corregir-bordes repara y supera la verificación (rc=0)" 0 IN --zip "$T/borde.zip" --destino "$T/out6" --sha256 "$HB" --corregir-bordes
cond "integración: el original conserva alfa 45 y la copia corregida 0" python3 -I -c "
from PIL import Image
o=Image.open('$T/out6/PAQ-01/original/R-C01-D.png').convert('RGBA'); t=Image.open('$T/out6/PAQ-01/trabajo/R-C01-D.png').convert('RGBA')
import sys; sys.exit(0 if o.getpixel((0,o.height-1))[3]==45 and t.getpixel((0,t.height-1))[3]==0 else 1)"
cond "integración: correcciones.json registra hash original y nuevo distintos" python3 -I -c "
import json,sys; c=json.load(open('$T/out6/PAQ-01/correcciones.json'))['correcciones']; sys.exit(0 if len(c)==1 and c[0]['id']=='R-C01-D' and c[0]['sha256_original']!=c[0]['sha256_corregido'] else 1)"
for P in P07 P09 P10; do esperar "composición $P (sintética): sin solapamientos incoherentes (rc=0)" 0 python3 -I "$SB/tools/storyboard/verificar_paquete.py" --paquete PAQ-01 --carpeta "$SY" --analizar $P; done
SY3="$T/syn3"; cp -r "$SY" "$SY3"; python3 -I -c "
from PIL import Image; Image.new('RGBA',(3840,2160),(30,20,10,255)).save('$SY3/R-E05-L3.png')"
esperar "composición P07: marco opaco que tapa al niño se detecta (rc=1)" 1 python3 -I "$SB/tools/storyboard/verificar_paquete.py" --paquete PAQ-01 --carpeta "$SY3" --analizar P07
esperar "storyboard: tras restaurar vuelve a ser válido (rc=0)" 0 GS --comprobar
cond "drive: ruta unificada GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya en drive.py y drive_real.sh" bash -c "grep -q 'GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya' '$REPO/tools/drive.py' && grep -q 'GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya' '$REPO/tools/pruebas/drive_real.sh' && ! grep -q 'GLOBALT_ROBOTICS/francisco-julian-olaya' '$REPO/tools/drive.py' '$REPO/tools/pruebas/drive_real.sh'  '$REPO/MANIFIESTO_ASSETS.json'"

echo; echo "=== O. Orden 013: movimiento orgánico y perfil muestra013 ==="
VR="$REPO/tools/verificar_render.py"
mk "$T/m013_ok.mp4" 10.25 24 1280x720 yuv420p none
esperar "perfil muestra013: 720p, 246 f, 24 fps, sin audio se aprueba (rc=0)" 0 python3 -I "$VR" --perfil muestra013 "$T/m013_ok.mp4"
mk "$T/m013_1080.mp4" 10.25 24 1920x1080 yuv420p none
esperar "perfil muestra013: 1080p se rechaza (rc=1)" 1 python3 -I "$VR" --perfil muestra013 "$T/m013_1080.mp4"
mk "$T/m013_audio.mp4" 10.25 24 1280x720 yuv420p 48000
esperar "perfil muestra013: con audio se rechaza (rc=1)" 1 python3 -I "$VR" --perfil muestra013 "$T/m013_audio.mp4"
mk "$T/m013_30.mp4" 10.25 30 1280x720 yuv420p none
esperar "perfil muestra013: 30 fps se rechaza (rc=1)" 1 python3 -I "$VR" --perfil muestra013 "$T/m013_30.mp4"
mk "$T/m013_corto.mp4" 9 24 1280x720 yuv420p none
esperar "perfil muestra013: 9 s (216 f) se rechaza (rc=1)" 1 python3 -I "$VR" --perfil muestra013 "$T/m013_corto.mp4"
mk "$T/m013_444.mp4" 10.25 24 1280x720 yuv444p none
esperar "perfil muestra013: yuv444p se rechaza (rc=1)" 1 python3 -I "$VR" --perfil muestra013 "$T/m013_444.mp4"
esperar "perfil final NO se relaja: la muestra de 10,25 s a 720p se rechaza (rc=1)" 1 V --perfil final "$T/m013_ok.mp4"
esperar "perfil prueba NO se relaja: la muestra a 720p se rechaza (rc=1)" 1 V --perfil prueba "$T/m013_ok.mp4"
MOV="$T/mov"; mkdir -p "$MOV"; echo '{"type":"module"}' > "$MOV/package.json"
(cd "$REPO/07-animacion" && node_modules/.bin/tsc src/movimiento.ts --outDir "$MOV" --module es2020 --target es2020 --skipLibCheck --noResolve --lib es2020 --types node) >/dev/null 2>&1
VM="$REPO/tools/animacion/verificar_movimiento.mjs"; PR="$REPO/07-animacion/src/datos/escenas_e05.props.json"
esperar "movimiento 013: límites, continuidad, determinismo, anclajes y cobertura (rc=0)" 0 node "$VM" --mov "$MOV/movimiento.js" --props "$PR"
mutar() {  # mutar nombre sed-expr -> crea $T/mut_nombre/movimiento.js con una alteración
  mkdir -p "$T/mut_$1"; echo '{"type":"module"}' > "$T/mut_$1/package.json"; sed -E "$2" "$MOV/movimiento.js" > "$T/mut_$1/movimiento.js"
  cmp -s "$MOV/movimiento.js" "$T/mut_$1/movimiento.js" && return 1; return 0
}
mutar giro 's/0\.26 \* Math\.sin/3.0 * Math.sin/' && esperar "movimiento 013: giro de cabeza de 3° se rechaza (rc=1)" 1 node "$VM" --mov "$T/mut_giro/movimiento.js" --props "$PR"
mutar pies 's/smooth\(0\.93, 0\.18, y\)/smooth(1.5, 0.18, y)/' && esperar "movimiento 013: pies que se mueven se rechazan (rc=1)" 1 node "$VM" --mov "$T/mut_pies/movimiento.js" --props "$PR"
mutar azar 's/semilla \* 1\.7/Math.random() * 1.7/' && esperar "movimiento 013: ruido no determinista se rechaza (rc=1)" 1 node "$VM" --mov "$T/mut_azar/movimiento.js" --props "$PR"
mutar llama 's/\[2\.2, 3\.7, 5\.6\]/[11, 11.5, 11.9]/' && esperar "movimiento 013: parpadeo brusco de la llama se rechaza (rc=1)" 1 node "$VM" --mov "$T/mut_llama/movimiento.js" --props "$PR"
mutar camara 's/x: 9 \*/x: 40 */' && esperar "movimiento 013: cámara de 40 px se rechaza (rc=1)" 1 node "$VM" --mov "$T/mut_camara/movimiento.js" --props "$PR"
mutar escala 's/0\.0065 \* r/0.03 * r/' && esperar "movimiento 013: tórax que se ensancha 3 % se rechaza (rc=1)" 1 node "$VM" --mov "$T/mut_escala/movimiento.js" --props "$PR"
cond "props 013 al día respecto al generador" python3 -I "$REPO/tools/storyboard/generar_props_escenas.py" --comprobar

echo; echo "RESUMEN: $PASS pasaron, $FAIL fallaron"
[ "$FAIL" = 0 ]
