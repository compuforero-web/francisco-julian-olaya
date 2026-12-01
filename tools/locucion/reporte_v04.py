#!/usr/bin/env python3
"""Mediciones de V04 por segmento a 130/150/175 ppm (+ alternativas de texto) -> JSON.
Uso: reporte_v04.py <segmentos_v04.json> <dir_base_con_v130_v150_v175> <salida.json> [<alternativas.json> <dir_base_alt>]"""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
def med(seg, d): return json.loads(subprocess.run(["python3", "-I", os.path.join(here, "medir_locucion.py"), seg, d], capture_output=True, text=True, check=True).stdout)
seg, base, out = sys.argv[1:4]
res = {"metodo": "eSpeak NG (mespeak 2.0.2, voz es-la, variante m3, tono 40) a 130/150/175 ppm + sílabas. Solo temporización; no es voz final.", "ppm": {}, "alternativas": {}}
for v in (130, 150, 175):
    f = med(seg, f"{base}/v{v}")
    res["ppm"][str(v)] = {"segmentos": {x["id"]: {"dur_s": x["dur_s"], "hueco_s": x["hueco_s"], "sobra_s": x["sobra_s"], "silabas": x["silabas"], "est_4_5_sil_s": x["est_4_5sil_s"]} for x in f},
                          "historia_s": round(sum(x["dur_s"] for x in f if x["grupo"] == "principal"), 2), "epilogo_s": next(x["dur_s"] for x in f if x["grupo"] == "epilogo")}
    t = res["ppm"][str(v)]; t["voz_total_s"] = round(t["historia_s"] + t["epilogo_s"], 2)
r150 = res["ppm"]["150"]
res["conclusion"] = {"voz_total_150_s": r150["voz_total_s"], "disponible_46_mas_8_s": 54, "holgura_conjunta_150_s": round(54 - r150["voz_total_s"], 2),
    "desbordes_literal_150": [k for k, x in r150["segmentos"].items() if x["sobra_s"] < 0],
    "punto_de_equilibrio_ppm_equivalentes": round(r150["voz_total_s"] * 150 / (54 - 6 * 0.4))}
if len(sys.argv) > 5:
    for v in (130, 150, 175):
        res["alternativas"][str(v)] = {x["id"]: x["dur_s"] for x in med(sys.argv[4], f"{sys.argv[5]}/v{v}")}
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(out, "a").write("\n")
print(json.dumps(res["conclusion"], ensure_ascii=False))
