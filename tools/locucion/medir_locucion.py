#!/usr/bin/env python3
"""Mide la duración real de los segmentos sintetizados y la compara con su hueco.
Uso: medir_locucion.py <segmentos.json> <dir_con_wavs> [--margen 0.4]
Segunda estimación independiente: sílabas / ritmo (heurística de silabeo español; error esperado ±5 %)."""
import json, re, subprocess, sys, os, unicodedata

def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip())

NUM = {"1816": "mil ochocientos dieciséis", "1934": "mil novecientos treinta y cuatro", "7 de": "siete de"}
VOC = "aeiouáéíóúü"; FUERTES = "aeoáéó"; DEB_TON = "íú"

def silabas(texto):
    t = texto.lower()
    for k, v in NUM.items(): t = t.replace(k, v)
    n = 0
    for pal in re.findall(r"[a-záéíóúüñ]+", t):
        # núcleos vocálicos: dos vocales fuertes forman hiato; fuerte+débil átona = diptongo
        i, cnt = 0, 0
        while i < len(pal):
            if pal[i] in VOC:
                cnt += 1; j = i + 1
                while j < len(pal) and pal[j] in VOC:
                    a, b = pal[j - 1], pal[j]
                    if (a in FUERTES and b in FUERTES) or b in DEB_TON or a in DEB_TON: break
                    j += 1
                i = j
            else: i += 1
        n += max(cnt, 1)
    return n

def main(a):
    seg = json.load(open(a[0], encoding="utf-8"))["segmentos"]; d = a[1]
    margen = float(a[a.index("--margen") + 1]) if "--margen" in a else 0.4
    filas = []
    for s in seg:
        p = os.path.join(d, s["id"] + ".wav")
        if not os.path.exists(p): continue
        t = dur(p); hueco = s["fin_s"] - s["inicio_s"]; sil = silabas(s["texto"]); pal = len(s["texto"].split())
        filas.append({"id": s["id"], "grupo": s["grupo"], "palabras": pal, "silabas": sil, "hueco_s": hueco, "dur_s": round(t, 2),
                      "encaja": t + margen <= hueco, "sobra_s": round(hueco - t, 2),
                      "est_5sil_s": round(sil / 5.0, 2), "est_4_5sil_s": round(sil / 4.5, 2)})
    print(json.dumps(filas, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main(sys.argv[1:])
