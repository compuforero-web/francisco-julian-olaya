#!/usr/bin/env python3
"""Genera los datos de las escenas Remotion P07, P09 y P10 (Orden 010) desde el storyboard y los recursos.
  python3 -I tools/storyboard/generar_props_escenas.py [--comprobar]
Salida: 07-animacion/src/datos/escenas_e05.props.json. Sin red, sin imágenes.
"""
import argparse, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from generar_storyboard import cargar, RAIZ  # noqa: E402

ESCENAS = ["P07", "P09", "P10"]
SUBTITULO = {"P07": "b3", "P09": "b4", "P10": "b4"}
ROTULO = {"P10": "según ese relato · D. Arias Argáez, 1934"}
# Vela: si la escena incluye la capa de la mesa (R-E05-L2) el resplandor se ancla a la vela dibujada
# (fracción de esa imagen, medida sobre el arte real, Orden 011); si no, posición fija estimada (%).
VELA_FIJA = {"P07": [68, 46], "P09": [86, 52], "P10": [68, 46]}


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
