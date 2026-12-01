#!/usr/bin/env python3
"""Genera los datos de las escenas Remotion P07, P09 y P10 (Orden 010) desde el storyboard y los recursos.
  python3 -I tools/storyboard/generar_props_escenas.py [--comprobar]
Salida: 07-animacion/src/datos/escenas_e05.props.json. Sin red, sin imágenes.
"""
import argparse, copy, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from generar_storyboard import cargar, RAIZ  # noqa: E402

ESCENAS = ["P07", "P09", "P10"]
SUBTITULO = {"P07": "b3", "P09": "b4", "P10": "b4"}
ROTULO = {"P10": "según ese relato · D. Arias Argáez, 1934"}
# Vela: si la escena incluye la capa de la mesa (R-E05-L2) el resplandor se ancla a la vela dibujada
# (fracción de esa imagen, medida sobre el arte real, Orden 011); si no, posición fija estimada (%).
VELA_FIJA = {"P07": [68, 46], "P09": [86, 52], "P10": [68, 46]}


# Orden 012 (refinamiento cinematográfico): variantes de los planos de muestra. Se parte de los planos P07, P09 y P10
# del storyboard y se aplican las correcciones de dirección (sin marco L3 superpuesto, sombra de contacto, rostro en el
# tercio superior, plano detalle de manos separado dentro de los 84 f de P09, ambiente nocturno, frases breves).
GRADO_FONDO = "brightness(0.82) saturate(0.92)"
GRADO_PJ = "brightness(0.74) saturate(0.86) contrast(1.05)"


def _sin(capas, rid):
    return [c for c in capas if c["id"] != rid]


def _capa(capas, rid):
    return next(c for c in capas if c["id"] == rid)


def variantes_012(esc, est):
    base = {k: copy.deepcopy(v) for k, v in esc.items()}
    etq = est["etiqueta_ia"]["texto"]
    comun = {"etiquetaIa": etq, "tamanoEtiquetaPx": 44, "bordes_oscuros": 0.7, "luz_vela": 0.3, "subtitulo_px": 52, "orden": "012"}
    out = {}
    # P07: sin marco; cuerpo más pequeño y alto para que subtítulo y etiqueta no tapen las piernas; sombra de contacto
    a = base["P07"]; a["capas"] = _sin(a["capas"], "R-E05-L3")
    _capa(a["capas"], "R-E05-L1")["filtro"] = GRADO_FONDO
    b = _capa(a["capas"], "R-C01-B"); b["cubre_px"] = 500; b["anclaje"] = [37.7, 47.5]; b["filtro"] = GRADO_PJ
    a.update(comun, zoom=[1.0, 1.1], id="P07", subtitulo="",
             frases=[{"f0": 0, "f1": 60, "texto": "Según el informe de Daniel Arias Argáez,"}, {"f0": 60, "f1": 114, "texto": "su hijo Francisco Julián tenía apenas doce años."}],
             sombra={"capa": "R-C01-B", "fx": 0.5, "fy": 0.974, "ancho_px": 420, "opacidad": 1.0})
    out["P07"] = a
    # P09a: rostro en el tercio superior; el pecho se funde en sombra (sin costura de manos)
    c = copy.deepcopy(base["P09"]); c["capas"] = [x for x in c["capas"] if x["id"] in ("R-E05-L1", "R-C01-D")]
    _capa(c["capas"], "R-E05-L1")["filtro"] = "brightness(0.62) saturate(0.85)"
    d = _capa(c["capas"], "R-C01-D"); d["cubre_px"] = 1100; d["anclaje"] = [43.0, 53.6]; d["fundido_inferior"] = 0.42; d["filtro"] = "brightness(0.6) saturate(0.8) contrast(1.06) sepia(0.12)"
    c.update(comun, id="P09a", fotogramas=48, zoom=[1.0, 1.08], plano="Primer plano (rostro en el tercio superior)", subtitulo="",
             frases=[{"f0": 0, "f1": 48, "texto": "El niño se negó a revelar"}], bordes_oscuros=0.6)
    out["P09a"] = c
    # P09b: plano detalle separado de las manos (36 f), fondo desenfocado y oscuro
    e = copy.deepcopy(base["P09"]); e["capas"] = [x for x in e["capas"] if x["id"] in ("R-E05-L1", "R-C01-E")]
    _capa(e["capas"], "R-E05-L1")["filtro"] = "brightness(0.42) saturate(0.8) blur(7px)"
    h = _capa(e["capas"], "R-C01-E"); h["cubre_px"] = 1900; h["anclaje"] = [50.0, 47.0]; h["fundido_superior"] = 0.62; h["filtro"] = "brightness(0.62) saturate(0.82) contrast(1.05)"
    e.update(comun, id="P09b", fotogramas=36, zoom=[1.0, 1.05], plano="Plano detalle de las manos", subtitulo="",
             frases=[{"f0": 0, "f1": 36, "texto": "su escondite,"}], bordes_oscuros=0.5)
    out["P09b"] = e
    # P10: habitación vacía sin marco superpuesto; la atribución va como rótulo discreto arriba a la izquierda
    g = base["P10"]; g["capas"] = _sin(g["capas"], "R-E05-L3")
    _capa(g["capas"], "R-E05-L1")["filtro"] = GRADO_FONDO
    g.update(comun, id="P10", zoom=[1.0, 1.06], subtitulo="", frases=[{"f0": 0, "f1": 48, "texto": "según ese relato."}], rotulo="D. Arias Argáez, 1934")
    out["P10"] = g
    return out


# Orden 013 (movimiento orgánico): mismos planos y duraciones que 012; cada capa recibe un modo de movimiento local.
# La llama de la vela es una pieza propia (R-E05-llama.png, derivada por tools/animacion/derivados_013.py) sobre una mesa
# sin llama (R-E05-L2-sinllama.png). La caja y el pivote salen de llama.json (medidos sobre el arte real).
LLAMA = {"archivo": "R-E05-llama.png", "caja_frac": [0.4584375, 0.17555555555555555, 0.510625, 0.3383333333333333],
         "pivote_frac": [0.5, 0.96], "capa": "R-E05-L2"}


def variantes_013(v12):
    out = {}
    for pid in ("P07", "P09a", "P09b", "P10"):
        e = copy.deepcopy(v12[pid]); e["orden"] = "013"; e["semilla_cam"] = {"P07": 1.0, "P09a": 2.0, "P09b": 3.0, "P10": 4.0}[pid]
        for c in e["capas"]:
            if c["id"] == "R-E05-L2":
                c["archivo"] = "R-E05-L2-sinllama.png"; c["mov"] = "mesa_llama"
            elif c["id"] == "R-C01-B": c["mov"] = "tiras_B"
            elif c["id"] == "R-C01-D": c["mov"] = "D_compuesto"
            elif c["id"] == "R-C01-E": c["mov"] = "manos_E"; c["cubre_px"] = 2600; c["anclaje"] = [50.0, 50.0]; c["fundido_superior"] = 0.30
            c["respira"] = False
        e["llama"] = dict(LLAMA, semilla={"P07": 1, "P10": 5}.get(pid, 1)) if any(c["id"] == "R-E05-L2" for c in e["capas"]) else None
        e["luz_vela"] = 0.30
        out[pid] = e
    return out


def construir():
    sb, rc, est = cargar("storyboard_v04_p1.json"), cargar("recursos.json"), cargar("estilo.json")
    recs = {r["id"]: r for r in rc["recursos"]}; bl = {b["id"]: b for b in sb["bloques"]}
    out = {"version": 1, "orden": "010", "nota": "Datos derivados de storyboard_v04_p1.json y recursos.json (no editar a mano).", "fps": sb["fps"], "escenas": {}}
    for pid in ESCENAS:
        p = next(x for x in sb["planos"] if x["id"] == pid)
        capas = []
        for rid in sorted(p["capas"], key=lambda c: -recs[c]["z"]):
            r = recs[rid]
            capas.append({"id": rid, "archivo": rid + ".png", "tipo": r["tipo"], "z": r["z"], "parallax": r["parallax"],
                          "cubre_px": r["cubre_px"], "aspecto": round(r["ancho"] / r["alto"], 5), "anclaje": r.get("anclaje_pct", [50, 50]),
                          "respira": r["tipo"] == "personaje" and rid.startswith("R-C01"),
                          "fundido_superior": r.get("fundido_superior_pct", 0)})
        out["escenas"][pid] = {"id": pid, "bloque": p["bloque"], "fotogramas": p["f1"] - p["f0"], "plano": p["plano"], "accion": p["accion"],
                               "zoom": p["camara"]["zoom"], "pan_x_pct": p["camara"]["pan_x_pct"], "movimiento": p["camara"]["movimiento"],
                               "fundido_entrada": p["entrada"]["fotogramas"], "capas": capas, "vela": {"x": VELA_FIJA[pid][0], "y": VELA_FIJA[pid][1]},
                               "vela_ancla": ({"capa": "R-E05-L2", "fx": recs["R-E05-L2"]["vela_img"][0], "fy": recs["R-E05-L2"]["vela_img"][1]} if "R-E05-L2" in p["capas"] else None),
                               "subtitulo": bl[SUBTITULO[pid]]["texto"], "rotulo": ROTULO.get(pid, ""), "etiquetaIa": est["etiqueta_ia"]["texto"],
                               "tamanoEtiquetaPx": est["etiqueta_ia"]["tamano_px_1080p"], "sintetico": False}
    out["escenas_012"] = variantes_012(out["escenas"], est)
    out["escenas_013"] = variantes_013(out["escenas_012"])
    out["orden"] = "012"
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--comprobar", action="store_true"); a = ap.parse_args()
    d = construir()
    ids = {c["id"] for e in d["escenas"].values() for c in e["capas"]}
    for e in d["escenas"].values():
        tipos = [c["id"] for c in e["capas"]]
        if "R-C01-B" in tipos and ("R-C01-D" in tipos or "R-C01-E" in tipos):
            print(f"{e['id']}: cuerpo completo junto con cabeza o manos (duplicaría cuerpo/manos)"); return 1
    destino = os.path.join(RAIZ, "07-animacion", "src", "datos", "escenas_e05.props.json")
    txt = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
    if a.comprobar:
        ok = os.path.exists(destino) and open(destino, encoding="utf-8").read() == txt
        print("OK: props al día" if ok else "Props desactualizados: ejecutar sin --comprobar"); return 0 if ok else 1
    open(destino, "w", encoding="utf-8").write(txt)
    print(f"Escritos {destino}: {len(d['escenas'])} escenas, {len(ids)} capas distintas"); return 0


if __name__ == "__main__":
    sys.exit(main())
