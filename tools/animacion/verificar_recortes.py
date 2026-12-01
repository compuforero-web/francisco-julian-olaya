#!/usr/bin/env python3
"""Ausencia de recortes con el arte real (orden 013): comprueba, para cada plano de la muestra 013 y en todos los
fotogramas muestreados, que las piezas de personaje no se salen del cuadro por los lados/arriba (la base puede salir
por abajo si el plano lo prevé) y que la sombra de contacto de P07 queda dentro del cuadro.
Uso: verificar_recortes.py --props escenas_e05.props.json --arte CARPETA_CON_PNG   (salida 0 = sin recortes)"""
import argparse, json, math, os, sys
from PIL import Image

ap = argparse.ArgumentParser(); ap.add_argument("--props", required=True); ap.add_argument("--arte", required=True); a = ap.parse_args()
P = json.load(open(a.props, encoding="utf-8"))["escenas_013"]
W, H = 1920, 1080
mal = 0
def cam(t, s):
    return (9 * math.sin(2 * math.pi * 0.31 * t + s) + 3 * math.sin(2 * math.pi * 0.6 * t + 2 * s), 3 * math.sin(2 * math.pi * 0.23 * t + 1.3 * s) + 1.5 * math.sin(2 * math.pi * 0.61 * t + s))
for pid, e in P.items():
    for c in e["capas"]:
        if c["tipo"] != "personaje": continue
        im = Image.open(os.path.join(a.arte, c["archivo"])).convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
        fx0, fy0, fx1, fy1 = bb[0] / im.width, bb[1] / im.height, bb[2] / im.width, bb[3] / im.height
        peor = (1e9, 1e9, 1e9, 1e9)
        for f in range(0, e["fotogramas"], 2):
            t = f / 24; z = e["zoom"][0] + (e["zoom"][1] - e["zoom"][0]) * f / (e["fotogramas"] - 1); cx_, cy_ = cam(t, e["semilla_cam"])
            w = c["cubre_px"] * z; h = w / c["aspecto"]
            cx = W / 2 + (c["anclaje"][0] / 100 * W - W / 2) * z + cx_ * c["parallax"]; cy = H / 2 + (c["anclaje"][1] / 100 * H - H / 2) * z + cy_ * c["parallax"]
            izq, der, sup, inf = cx - w / 2 + fx0 * w, cx - w / 2 + fx1 * w, cy - h / 2 + fy0 * h, cy - h / 2 + fy1 * h
            peor = (min(peor[0], izq), min(peor[1], W - der), min(peor[2], sup), min(peor[3], H - inf))
        # márgenes mínimos (px) a izquierda, derecha, arriba, abajo; P09a sale por abajo a propósito (pecho fundido), P09b es plano detalle
        permiten_borde = {"P09a": (3,), "P09b": (0, 1, 2, 3)}.get(pid, ())
        ok = all(m >= 0 or i in permiten_borde for i, m in enumerate(peor))
        if pid == "P07": ok = ok and peor[3] >= 0.08 * H     # los pies y la sombra quedan por encima del subtítulo
        print(("OK   " if ok else "FALLA"), pid, c["id"], "márgenes izq/der/arr/abj px:", [round(x) for x in peor])
        mal += 0 if ok else 1
sys.exit(1 if mal else 0)
