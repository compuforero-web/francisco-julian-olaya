#!/usr/bin/env python3
"""Prueba REPRODUCIBLE de voces neuronales Piper (es_MX-ald-medium y es_MX-claude-high) para el guion V04.
Pensado para un equipo local autorizado (el de Edwin). Solo biblioteca estándar + `piper-tts` ya instalado.

Qué hace: (1) descarga cada voz (.onnx, .onnx.json y MODEL_CARD) con la revisión indicada, (2) registra versión
exacta del repositorio (cabecera X-Repo-Commit si existe), tamaños y SHA-256, (3) guarda la ficha de licencia y
comprueba que mencione la licencia que declara dirección, (4) sintetiza cada segmento de V04 y frases de
pronunciación, (5) mide las duraciones frente a los huecos literal y P1, (6) escribe un informe JSON y Markdown.
NO se contratan servicios, NO hay credenciales, NO se rodea ninguna política: si un host está bloqueado, falla y lo dice.

Uso: probar_piper.py --salida DIR [--base https://huggingface.co/rhasspy/piper-voices] [--revision main]
        [--guion ../../07-animacion/src/datos/guion_v04.json] [--ajuste .../ajuste_P1.json]
        [--hashes-esperados hashes.json] [--sin-sintesis]
Códigos de salida: 0 correcto · 1 uso/errores · 2 descarga fallida · 3 hash o licencia no coinciden."""
import argparse, hashlib, json, os, platform, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, wave
from importlib import metadata

VOCES = [
    {"id": "es_MX-ald-medium", "familia": "es", "codigo": "es_MX", "voz": "ald", "calidad": "medium", "declarada": "Unlicense", "tokens": ["unlicense"]},
    {"id": "es_MX-claude-high", "familia": "es", "codigo": "es_MX", "voz": "claude", "calidad": "high", "declarada": "Apache-2.0", "tokens": ["apache"]},
]
FRASES = {  # pronunciación: nombres y cifras del guion
    "p01": "Daniel Arias Argáez.", "p02": "Andrés Quijano y José Antonio Olaya.", "p03": "Francisco Julián Olaya.",
    "p04": "La Mesa, Cundinamarca.", "p05": "El siete de octubre de 1816.", "p06": "Boletines de Historia y Antigüedades.",
}

class SinRedireccion(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def descargar(url, destino):
    """Descarga siguiendo redirecciones a mano para conservar las cabeceras de la primera respuesta."""
    cab, abierto, actual = {}, urllib.request.build_opener(SinRedireccion), url
    for _ in range(6):
        try:
            r = abierto.open(urllib.request.Request(actual, headers={"User-Agent": "fjo-probar-piper"}), timeout=120)
            cab = cab or {k.lower(): v for k, v in getattr(r, "headers", {}).items()}
            with open(destino, "wb") as f:
                for b in iter(lambda: r.read(1 << 20), b""): f.write(b)
            return cab
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                cab = cab or {k.lower(): v for k, v in e.headers.items()}
                actual = urllib.parse.urljoin(actual, e.headers["Location"]); continue
            raise
    raise RuntimeError("demasiadas redirecciones")

def ficha_licencia(texto, tokens):
    lineas = [l.strip() for l in texto.splitlines() if re.search(r"licen[sc]|unlicense|apache|cc0|cc-by|\bmit\b|public domain|dominio p", l, re.I)]
    return lineas[:12], all(any(t in l.lower() for l in lineas) or t in texto.lower() for t in tokens)

def dur_wav(p):
    with wave.open(p, "rb") as w: return w.getnframes() / w.getframerate()

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--salida", required=True); a.add_argument("--base", default="https://huggingface.co/rhasspy/piper-voices")
    a.add_argument("--revision", default="main"); a.add_argument("--guion"); a.add_argument("--ajuste"); a.add_argument("--hashes-esperados")
    a.add_argument("--sin-sintesis", action="store_true")
    o = a.parse_args()
    aqui = os.path.dirname(os.path.abspath(__file__))
    guion_p = o.guion or os.path.join(aqui, "..", "..", "07-animacion", "src", "datos", "guion_v04.json")
    ajuste_p = o.ajuste or os.path.join(aqui, "..", "..", "07-animacion", "src", "datos", "ajuste_P1.json")
    guion = json.load(open(guion_p, encoding="utf-8")); ajuste = json.load(open(ajuste_p, encoding="utf-8"))["huecos"]
    esperados = json.load(open(o.hashes_esperados, encoding="utf-8")) if o.hashes_esperados else {}
    sal = os.path.abspath(o.salida)
    for d in ("voces", "fichas", "audio"): os.makedirs(os.path.join(sal, d), exist_ok=True)
    def ver(n):
        try: return metadata.version(n)
        except metadata.PackageNotFoundError: return None
    inf = {"fecha_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "entorno": {"python": sys.version.split()[0], "sistema": platform.platform(), "piper-tts": ver("piper-tts"), "onnxruntime": ver("onnxruntime")},
           "base": o.base, "revision_pedida": o.revision, "voces": [], "errores": []}
    codigo = 0
    for v in VOCES:
        reg = {"id": v["id"], "licencia_declarada_por_direccion": v["declarada"], "archivos": {}, "ficha": {}}
        ruta = f"{v['familia']}/{v['codigo']}/{v['voz']}/{v['calidad']}/{v['codigo']}-{v['voz']}-{v['calidad']}"
        carpeta = f"{v['familia']}/{v['codigo']}/{v['voz']}/{v['calidad']}"
        for nombre, rel in (("onnx", ruta + ".onnx"), ("onnx.json", ruta + ".onnx.json"), ("MODEL_CARD", carpeta + "/MODEL_CARD")):
            url = f"{o.base}/resolve/{o.revision}/{rel}"
            dest = os.path.join(sal, "fichas" if nombre == "MODEL_CARD" else "voces", f"{v['id']}.{nombre}" if nombre != "MODEL_CARD" else f"{v['id']}.MODEL_CARD.txt")
            try:
                cab = descargar(url, dest)
            except Exception as e:  # política de red, 404, etc.: se informa, no se rodea
                inf["errores"].append(f"{v['id']} {nombre}: {type(e).__name__}: {e} ({url})"); codigo = max(codigo, 2); continue
            h = sha256(dest)
            reg["archivos"][nombre] = {"url": url, "ruta": os.path.relpath(dest, sal), "bytes": os.path.getsize(dest), "sha256": h,
                                       "x_repo_commit": cab.get("x-repo-commit"), "x_linked_etag": (cab.get("x-linked-etag") or "").strip('"') or None}
            le = reg["archivos"][nombre]["x_linked_etag"]
            if le and re.fullmatch(r"[0-9a-f]{64}", le) and le != h:
                inf["errores"].append(f"{v['id']} {nombre}: el SHA-256 descargado no coincide con el publicado por el servidor"); codigo = max(codigo, 3)
            exp = esperados.get(v["id"], {}).get(nombre)
            if exp and exp != h:
                inf["errores"].append(f"{v['id']} {nombre}: SHA-256 distinto del esperado ({exp[:12]}…)"); codigo = max(codigo, 3)
        card = os.path.join(sal, "fichas", f"{v['id']}.MODEL_CARD.txt")
        if os.path.exists(card):
            lineas, ok = ficha_licencia(open(card, encoding="utf-8", errors="replace").read(), v["tokens"])
            reg["ficha"] = {"lineas_de_licencia": lineas, "coincide_con_lo_declarado": ok}
            if not ok:
                inf["errores"].append(f"{v['id']}: la ficha NO menciona «{v['declarada']}» (declarado por dirección): revisar a mano"); codigo = max(codigo, 3)
        commits = {x["x_repo_commit"] for x in reg["archivos"].values() if x["x_repo_commit"]}
        reg["revision_exacta"] = sorted(commits)[0] if len(commits) == 1 else (sorted(commits) or None)
        inf["voces"].append(reg)
    json.dump({v["id"]: {n: x["sha256"] for n, x in v["archivos"].items()} for v in inf["voces"]}, open(os.path.join(sal, "hashes_obtenidos.json"), "w"), indent=1)
    if not o.sin_sintesis and codigo == 0:
        for reg in inf["voces"]:
            onx = os.path.join(sal, reg["archivos"]["onnx"]["ruta"]); cfg = os.path.join(sal, reg["archivos"]["onnx.json"]["ruta"])
            reg["sintesis"] = {"comando": "python -m piper -m <onnx> -c <json> -f <wav> (texto por la entrada estándar; parámetros por defecto)", "segmentos": [], "pronunciacion": []}
            def sint(texto, wav):
                r = subprocess.run([sys.executable, "-m", "piper", "-m", onx, "-c", cfg, "-f", wav], input=texto, text=True, capture_output=True)
                if r.returncode != 0: raise RuntimeError(r.stderr.strip()[-300:])
            for s in guion["segmentos"]:
                if not s["texto"]: continue
                wav = os.path.join(sal, "audio", f"{reg['id']}_{s['id']}.wav")
                try:
                    sint(s["texto"], wav)
                except Exception as e:
                    inf["errores"].append(f"{reg['id']} {s['id']}: síntesis falló: {e}"); codigo = max(codigo, 1); continue
                d = dur_wav(wav)
                reg["sintesis"]["segmentos"].append({"id": s["id"], "dur_s": round(d, 2), "hueco_literal_s": round(s["fin_s"] - s["inicio_s"], 2), "hueco_P1_s": round(ajuste[s["id"]][1] - ajuste[s["id"]][0], 2), "sha256": sha256(wav)})
            for k, t in FRASES.items():
                wav = os.path.join(sal, "audio", f"{reg['id']}_pronunciacion_{k}.wav")
                try: sint(t, wav); reg["sintesis"]["pronunciacion"].append({"id": k, "texto": t, "dur_s": round(dur_wav(wav), 2)})
                except Exception as e: inf["errores"].append(f"{reg['id']} {k}: {e}"); codigo = max(codigo, 1)
            sg = reg["sintesis"]["segmentos"]
            reg["sintesis"]["resumen"] = {"historia_s": round(sum(x["dur_s"] for x in sg if x["id"] != "b7"), 2), "epilogo_s": next((x["dur_s"] for x in sg if x["id"] == "b7"), None),
                "desbordes_literal": [x["id"] for x in sg if x["dur_s"] + 0.3 > x["hueco_literal_s"]], "desbordes_P1": [x["id"] for x in sg if x["dur_s"] + 0.3 > x["hueco_P1_s"]]}
    json.dump(inf, open(os.path.join(sal, "informe_piper.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = ["# Informe de prueba Piper (generado)", "", f"Fecha UTC: {inf['fecha_utc']} · Python {inf['entorno']['python']} · piper-tts {inf['entorno']['piper-tts']} · onnxruntime {inf['entorno']['onnxruntime']} · {inf['entorno']['sistema']}", f"Base: {o.base} · revisión pedida: {o.revision}", ""]
    for r in inf["voces"]:
        md += [f"## {r['id']}", f"Licencia declarada por dirección: **{r['licencia_declarada_por_direccion']}** · revisión exacta del repositorio: `{r.get('revision_exacta')}`", "", "| Archivo | Bytes | SHA-256 |", "|---|---|---|"]
        md += [f"| {n} | {x['bytes']} | `{x['sha256']}` |" for n, x in r["archivos"].items()]
        if r["ficha"]: md += ["", f"Ficha MODEL_CARD: ¿menciona lo declarado? **{'sí' if r['ficha']['coincide_con_lo_declarado'] else 'NO — revisar'}**", *[f"> {l}" for l in r["ficha"]["lineas_de_licencia"]]]
        if r.get("sintesis"):
            md += ["", "| Bloque | Duración (s) | Hueco literal | Hueco P1 |", "|---|---|---|---|"] + [f"| {x['id']} | {x['dur_s']} | {x['hueco_literal_s']} | {x['hueco_P1_s']} |" for x in r["sintesis"]["segmentos"]]
            md += ["", f"Resumen: {r['sintesis']['resumen']}"]
        md += ["", "Escucha (rellenar a mano): claridad [ ] · acento aceptable para el proyecto [ ] · «Argáez» [ ] · «Quijano» [ ] · «Olaya» [ ] · «1816» [ ] · ritmo sobrio [ ] · artefactos [ ]", ""]
    if inf["errores"]: md += ["## Errores", *[f"- {e}" for e in inf["errores"]], ""]
    md += ["Nota: este informe lo genera el script; **nadie del equipo de IA ha escuchado estas voces**. Las casillas de escucha las completa una persona."]
    open(os.path.join(sal, "informe_piper.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    for e in inf["errores"]: print("ERROR:", e, file=sys.stderr)
    print(f"Informe: {os.path.join(sal, 'informe_piper.md')} (código {codigo})")
    return codigo

if __name__ == "__main__":
    sys.exit(main())
