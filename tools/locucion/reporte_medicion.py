#!/usr/bin/env python3
"""Genera 06-audio/medicion_locucion.json a partir de los WAV de cada velocidad y de la pista final.
Uso: reporte_medicion.py <segmentos.json> <dir_base_con_v130_v150_v175> <pista_final.wav> <salida.json> [iteracion1.json_resultados]"""
import json, re, subprocess, sys, os
seg, base, wav, out = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
def med(d):
    return json.loads(subprocess.run(["python3", "-I", os.path.join(here, "medir_locucion.py"), seg, d], capture_output=True, text=True, check=True).stdout)
res = {"metodo": "Duración real de la síntesis eSpeak NG (mespeak 2.0.2, voz es-la, variante m3, tono 40) a 130, 150 y 175 ppm + estimación por sílabas (4,5 y 5 sil/s). La voz es robótica: mide temporización, no calidad. Un locutor humano puede diferir.",
       "pausa_entre_segmentos_s": 0.5, "iteraciones": {}, "resumen": {}}
if len(sys.argv) > 5 and os.path.exists(sys.argv[5]):
    prev = json.load(open(sys.argv[5], encoding="utf-8"))
    res["iteraciones"]["1_texto_inicial_150ppm"] = prev["iteraciones"]["1_texto_inicial_150ppm"]
for v in (130, 150, 175):
    res["iteraciones"][f"2_texto_final_{v}ppm"] = med(f"{base}/v{v}")
for k, f in res["iteraciones"].items():
    t = sum(x["dur_s"] for x in f if x["grupo"] == "principal")
    res["resumen"][k] = {"principal_sin_pausas_s": round(t, 2), "principal_con_5_pausas_s": round(t + 2.5, 2),
        "palabras_principal": sum(x["palabras"] for x in f if x["grupo"] == "principal"),
        "silabas_principal": sum(x["silabas"] for x in f if x["grupo"] == "principal"),
        "epilogo_s": {x["id"]: x["dur_s"] for x in f if x["grupo"].startswith("epilogo")}}
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "volumedetect,silencedetect=noise=-45dB:d=0.35", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
voz, t = [], 0.0
for i, s in enumerate(st):
    if s - t > 0.05: voz.append([round(t, 2), round(s, 2)])
    t = en[i] if i < len(en) else 60.0
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], capture_output=True, text=True).stdout)
res["pista_final"] = {"archivo": "06-audio/prueba-locucion-provisional-espeak-150ppm.wav (no se sube a Git; ver MANIFIESTO_ASSETS.json)",
    "formato": f"WAV PCM 16 bit, 48 kHz, mono, {dur:.3f} s", "parametros": {"motor": "mespeak 2.0.2 (eSpeak NG)", "voz": "es-la", "variante": "m3", "velocidad_ppm": 150, "tono": 40, "ganancia_dB": -4, "epilogo": "C"},
    "pico_dB": float(re.search(r"max_volume: (-?[\d.]+) dB", r).group(1)), "volumen_medio_dB": float(re.search(r"mean_volume: (-?[\d.]+) dB", r).group(1)),
    "tramos_con_voz_s": voz, "ultimo_tramo_con_voz_termina_s": voz[-1][1], "silencio_final_s": round(60 - voz[-1][1], 2)}
r150 = res["resumen"]["2_texto_final_150ppm"]; r130 = res["resumen"]["2_texto_final_130ppm"]; r175 = res["resumen"]["2_texto_final_175ppm"]
res["conclusion"] = {"historia_150ppm_con_pausas_s": r150["principal_con_5_pausas_s"], "holgura_historia_150ppm_s": round(46 - r150["principal_con_5_pausas_s"], 2),
    "epilogo_C_s_a_130_150_175": [r130["epilogo_s"]["eC"], r150["epilogo_s"]["eC"], r175["epilogo_s"]["eC"]],
    "historia_130ppm_con_pausas_s": r130["principal_con_5_pausas_s"], "historia_175ppm_con_pausas_s": r175["principal_con_5_pausas_s"],
    "punto_de_equilibrio_ppm_equivalentes": round(r150["principal_sin_pausas_s"] * 150 / (46 - 2.5)),
    "nota": "Si el locutor real es más lento que el punto de equilibrio, la historia no cabe en 46 s y hay que recortar texto. Medir con la grabación real."}
open(out, "w", encoding="utf-8").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(res["resumen"], ensure_ascii=False)); print(json.dumps(res["conclusion"], ensure_ascii=False)); print(res["pista_final"]["tramos_con_voz_s"])
