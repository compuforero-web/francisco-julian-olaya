#!/usr/bin/env python3
"""Verificador de renders con FFprobe/FFmpeg.

Uso: tools/verificar_render.sh --perfil prueba|final <archivo.mp4> [--duracion S]
Perfiles:
  prueba  video H.264 yuv420p 1920x1080 24 fps constantes; duración por defecto 5 s; audio OPCIONAL.
  muestra013  H.264 yuv420p 1280x720 24 fps constantes, 10,25 s = 246 fotogramas, SIN flujo de audio (muestra comparativa, orden 013).
  final   igual, exactamente 60 s = 1440 fotogramas, y EXACTAMENTE un flujo de audio AAC a 48 kHz (1-2 canales).
Tolerancias (ver 00-direccion/VERIFICACION.md): duración de video y de audio ±0,05 s;
desfase audio/video ±0,05 s; paso entre fotogramas ±1 ms respecto a 1/24 s; errores de decodificación: ninguno.
Salida 0 si todo OK; 1 si algo FALLA.
"""
import json, subprocess, sys

ANCHO, ALTO, FPS = 1920, 1080, 24
TOL_DURACION = 0.05
TOL_DESFASE = 0.05
TOL_PASO = 0.001
PERFILES = {"prueba": {"duracion": 5.0, "audio_obligatorio": False},
            "final": {"duracion": 60.0, "audio_obligatorio": True},
            # Orden 013: muestra de movimiento 720p de 10,25 s (246 f), SIN audio. Perfil propio; no relaja prueba ni final.
            "muestra013": {"duracion": 10.25, "audio_obligatorio": False, "sin_audio": True, "ancho": 1280, "alto": 720}}
resultados = []


def chk(nombre, ok, detalle=""):
    resultados.append(ok)
    print(("OK   " if ok else "FALLA"), nombre, detalle)
    return ok


def advertencia(nombre, detalle=""):
    print("ADVERT", nombre, detalle)


def ffprobe(args, ruta):
    r = subprocess.run(["ffprobe", "-v", "error", "-of", "json", *args, ruta], capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr.strip()
    return json.loads(r.stdout or "{}"), ""


def num(v, por_defecto=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return por_defecto


def fraccion(s):
    try:
        n, d = s.split("/")
        return int(n) / int(d) if int(d) else 0.0
    except (AttributeError, ValueError):
        return 0.0


def main(argv):
    perfil, ruta, dur = None, None, None
    it = iter(argv[1:])
    for a in it:
        if a == "--perfil":
            perfil = next(it, None)
        elif a == "--duracion":
            dur = num(next(it, None), None)
        elif ruta is None:
            ruta = a
        else:
            print(__doc__, file=sys.stderr)
            return 1
    if perfil not in PERFILES or not ruta or (dur is not None and dur <= 0):
        print(__doc__, file=sys.stderr)
        return 1
    p = PERFILES[perfil]
    duracion = dur if (dur and perfil == "prueba") else p["duracion"]
    ANCHO_P, ALTO_P = p.get("ancho", ANCHO), p.get("alto", ALTO)
    frames_esperados = round(duracion * FPS)
    print(f"Perfil: {perfil} · {ruta}")

    info, err = ffprobe(["-count_frames", "-show_entries",
                         "stream=index,codec_type,codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_read_frames,duration,sample_rate,channels:format=duration,format_name"], ruta)
    if info is None or not info.get("streams"):
        chk("archivo legible por FFprobe", False, err[:200])
        return 1
    v = [s for s in info["streams"] if s.get("codec_type") == "video"]
    a = [s for s in info["streams"] if s.get("codec_type") == "audio"]
    if not chk("exactamente un flujo de video", len(v) == 1, f"({len(v)})"):
        return 1
    v = v[0]
    fmt = info.get("format", {})
    chk("codec de video H.264", v.get("codec_name") == "h264", f"({v.get('codec_name')})")
    chk("formato de píxel yuv420p", v.get("pix_fmt") == "yuv420p", f"({v.get('pix_fmt')})")
    chk(f"resolución {ANCHO_P}x{ALTO_P}", (v.get("width"), v.get("height")) == (ANCHO_P, ALTO_P), f"({v.get('width')}x{v.get('height')})")
    r, avg = fraccion(v.get("r_frame_rate")), fraccion(v.get("avg_frame_rate"))
    chk(f"{FPS} fps constantes (r_frame_rate = avg_frame_rate)", abs(r - FPS) < 1e-6 and abs(avg - FPS) < 1e-3,
        f"(r={v.get('r_frame_rate')}, avg={v.get('avg_frame_rate')})")
    nb = int(num(v.get("nb_read_frames"), -1))
    chk(f"{frames_esperados} fotogramas", nb == frames_esperados, f"({nb})")
    dv = num(v.get("duration"), num(fmt.get("duration")))
    chk(f"duración de video {duracion:g} s ±{TOL_DURACION} s", abs(dv - duracion) <= TOL_DURACION, f"({dv:.3f} s)")

    # Fotogramas a paso constante (pts)
    pk, _ = ffprobe(["-select_streams", f"v:0", "-show_entries", "packet=pts_time"], ruta)
    pts = sorted(num(x.get("pts_time"), -1) for x in (pk or {}).get("packets", []))
    if len(pts) > 1:
        pasos = [b - a_ for a_, b in zip(pts, pts[1:])]
        peor = max(abs(x - 1 / FPS) for x in pasos)
        chk(f"paso entre fotogramas = 1/{FPS} s ±{TOL_PASO * 1000:g} ms", peor <= TOL_PASO, f"(desviación máx {peor * 1000:.3f} ms)")
    else:
        chk("paso entre fotogramas medible", False)

    # Audio
    if len(a) > 1:
        chk("a lo sumo un flujo de audio", False, f"({len(a)})")
    if p.get("sin_audio"):
        chk("sin flujo de audio (perfil muestra013)", not a, f"({len(a)} flujos)")
    elif a:
        au = a[0]
        chk("codec de audio AAC", au.get("codec_name") == "aac", f"({au.get('codec_name')})")
        chk("audio a 48 kHz", au.get("sample_rate") == "48000", f"({au.get('sample_rate')} Hz)")
        ch = au.get("channels")
        chk("audio de 1 o 2 canales", ch in (1, 2), f"({ch})")
        if ch == 1:
            advertencia("audio mono", "se recomienda estéreo")
        da = num(au.get("duration"), num(fmt.get("duration")))
        chk(f"duración de audio {duracion:g} s ±{TOL_DURACION} s", abs(da - duracion) <= TOL_DURACION, f"({da:.3f} s)")
        chk(f"desfase audio/video ≤ {TOL_DESFASE} s", abs(da - dv) <= TOL_DESFASE, f"({abs(da - dv):.3f} s)")
    elif p["audio_obligatorio"] and not p.get("sin_audio"):
        chk("audio AAC presente (obligatorio en perfil final)", False, "(sin flujo de audio)")
    else:
        advertencia("sin audio", "permitido en el perfil prueba")
    if "mp4" not in fmt.get("format_name", ""):
        advertencia("contenedor no MP4", fmt.get("format_name", ""))

    # Decodificación completa
    d = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", ruta, "-f", "null", "-"], capture_output=True, text=True)
    chk("decodificación completa sin errores", d.returncode == 0 and not d.stderr.strip(), d.stderr.strip()[:200])

    ok = all(resultados)
    print("RESULTADO:", "APROBADO" if ok else "RECHAZADO")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
