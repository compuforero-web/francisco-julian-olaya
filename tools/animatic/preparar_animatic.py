#!/usr/bin/env python3
"""Prepara los datos del animatic de V04 y su pista de audio provisional.

Uso: preparar_animatic.py --guion guion_v04.json --wavs DIR_WAVS_POR_SEGMENTO --variante literal|ajustado
        --props SALIDA.json --audio SALIDA.wav [--ajuste ajuste_P1.json] [--pausa 0.3]
Regla de voz: cada bloque empieza en su hueco, salvo que la voz anterior siga sonando: entonces empieza
`pausa` segundos después de que termine. Así el animatic MUESTRA los desbordes en vez de ocultarlos.
Variante 'literal': huecos de GUION_V04. Variante 'ajustado': huecos de la propuesta P1 (no aprobada)."""
import argparse, json, os, subprocess, sys

def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())

def construir(guion, durs, variante, ajuste=None, pausa=0.3):
    bl = []
    for s in guion["segmentos"]:
        b = dict(s)
        if variante == "ajustado":
            b["inicio_s"], b["fin_s"] = ajuste["huecos"][s["id"]]
        bl.append(b)
    fin_prev = -1e9
    for b in bl:
        if b["texto"]:
            ini = max(b["inicio_s"], fin_prev + pausa)
            b["voz_inicio_s"] = round(ini, 3); b["voz_fin_s"] = round(ini + durs[b["id"]], 3)
            fin_prev = b["voz_fin_s"]
    avisos = []
    for i, b in enumerate(bl):
        if not b["texto"]: continue
        if b["voz_fin_s"] > b["fin_s"] + 0.05:  # la voz de este bloque invade lo que sigue
            sig = next((x for x in bl[i + 1:]), None)
            avisos.append({"id": b["id"], "desde_s": round(b["fin_s"], 3), "hasta_s": b["voz_fin_s"], "exceso_s": round(b["voz_fin_s"] - b["fin_s"], 2),
                           "texto": f"AVISO: la locución de «{b['nombre']}» sigue {b['voz_fin_s'] - b['fin_s']:.1f} s dentro del bloque siguiente" +
                                    (f" («{sig['nombre']}»)" if sig else "")})
        if b["voz_inicio_s"] > b["inicio_s"] + 0.05:
            avisos.append({"id": b["id"], "desde_s": b["inicio_s"], "hasta_s": b["voz_inicio_s"], "exceso_s": 0,
                           "texto": f"AVISO: la voz de «{b['nombre']}» llega {b['voz_inicio_s'] - b['inicio_s']:.1f} s tarde (esperó a la anterior)"})
    return bl, avisos

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--guion", required=True); a.add_argument("--wavs", required=True); a.add_argument("--variante", choices=["literal", "ajustado"], required=True)
    a.add_argument("--props", required=True); a.add_argument("--audio", required=True); a.add_argument("--ajuste"); a.add_argument("--pausa", type=float, default=0.3)
    o = a.parse_args()
    g = json.load(open(o.guion, encoding="utf-8"))
    aj = json.load(open(o.ajuste, encoding="utf-8")) if o.ajuste else None
    if o.variante == "ajustado" and not aj: sys.exit("la variante 'ajustado' requiere --ajuste")
    durs = {s["id"]: dur(os.path.join(o.wavs, s["id"] + ".wav")) for s in g["segmentos"] if s["texto"]}
    bl, avisos = construir(g, durs, o.variante, aj, o.pausa)
    # validaciones de estructura
    assert abs(bl[-1]["fin_s"] - g["duracion_s"]) < 1e-6, "los huecos deben terminar en la duración total"
    for x, y in zip(bl, bl[1:]): assert abs(x["fin_s"] - y["inicio_s"]) < 1e-6, f"hueco discontinuo entre {x['id']} y {y['id']}"
    props = {"variante": o.variante, "titulo": "V04 literal (huecos de dirección)" if o.variante == "literal" else "V04 ajustado P1 (propuesta, no aprobada)",
             "fps": g["fps"], "duracion_s": g["duracion_s"], "etiquetaIa": g["etiqueta_ia"], "credito": g["credito"], "bloques": bl, "avisos": avisos}
    json.dump(props, open(o.props, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(o.props, "a").write("\n")
    ent, filt, k = [], [], 0
    for b in bl:
        if not b["texto"]: continue
        ent += ["-i", os.path.join(o.wavs, b["id"] + ".wav")]
        ms = round(b["voz_inicio_s"] * 1000)
        filt.append(f"[{k}:a]aresample=48000,adelay={ms}|{ms}[a{k}]"); k += 1
    mix = ";".join(filt) + ";" + "".join(f"[a{i}]" for i in range(k)) + f"amix=inputs={k}:normalize=0,volume=-4dB,apad=whole_dur={g['duracion_s']}[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", mix, "-map", "[o]", "-t", str(g["duracion_s"]), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", o.audio], check=True)
    print(json.dumps({"variante": o.variante, "voz": [{"id": b["id"], "voz_inicio_s": b.get("voz_inicio_s"), "voz_fin_s": b.get("voz_fin_s"), "hueco": [b["inicio_s"], b["fin_s"]]} for b in bl if b["texto"]],
                      "avisos": [x["texto"] for x in avisos]}, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
