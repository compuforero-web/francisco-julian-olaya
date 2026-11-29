#!/usr/bin/env bash
# Verifica un render con FFprobe. Uso: tools/verificar_render.sh archivo.mp4 [duracion_s] [fps] [ancho] [alto]
set -euo pipefail
f="$1"; dur="${2:-5}"; fps="${3:-24}"; w="${4:-1920}"; h="${5:-1080}"
j=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,pix_fmt,nb_read_frames:format=duration -of json "$f")
python3 -I - "$j" "$dur" "$fps" "$w" "$h" <<'P'
import json,sys
d=json.loads(sys.argv[1]); dur,fps,w,h=map(float,sys.argv[2:6]); s=d["streams"][0]
n,dd=map(int,s["r_frame_rate"].split("/")); real=n/dd
ok=[("resolucion",(s["width"],s["height"])==(int(w),int(h))),("fps",real==fps),
    ("duracion",abs(float(d["format"]["duration"])-dur)<0.05),
    ("fotogramas",int(s["nb_read_frames"])==int(dur*fps)),("pix_fmt",s["pix_fmt"]=="yuv420p")]
for k,v in ok: print(("OK  " if v else "FALLA"),k)
sys.exit(0 if all(v for _,v in ok) else 1)
P
