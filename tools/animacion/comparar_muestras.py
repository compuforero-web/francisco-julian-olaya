#!/usr/bin/env python3
"""Compara dos muestras (p. ej. 012 vs 013) con flujo óptico denso (Farneback) a 640x360, por plano.
Métricas por plano (se excluyen la banda de subtítulos y la esquina de la etiqueta):
  residual_px   RMS del flujo que NO explica un modelo global de zoom + traslación (movimiento local real)
  frac_local    fracción de píxeles con residual > 0,15 px/fotograma (zona que se mueve por su cuenta)
  roi_<n>       RMS del residual dentro de cada región de interés (torso, cabeza, llama, fondo)
  global_px     RMS del flujo explicado por el modelo global (zoom/paneo de cámara)
Se ensayó también el flujo con línea base larga (primer fotograma vs. siguientes): se descartó porque el modelo global
de zoom no absorbe bien los desplazamientos grandes y el residual de fondo (9-17 px) tapaba el movimiento local.
Limitaciones: el flujo tiene un piso de ruido (~0,02-0,05 px) y los fundidos de subtítulos y de entrada alteran la
luminancia; no mide naturalidad, solo cuánto y dónde se mueve la imagen.
Uso: comparar_muestras.py A.mp4 B.mp4 [--json salida.json]"""
import argparse, json, sys
import numpy as np, cv2

PLANOS = {"P07": (0, 114), "P09a": (114, 162), "P09b": (162, 198), "P10": (198, 246)}
# regiones de interés (x0,y0,x1,y1 en fracción del cuadro) por plano; "fondo" = el resto de la imagen útil
ROI = {"P07": {"torso": (0.20, 0.22, 0.45, 0.62), "llama": (0.62, 0.40, 0.70, 0.60)},
       "P09a": {"cabeza": (0.12, 0.10, 0.62, 0.55), "hombros": (0.10, 0.62, 0.60, 0.84)},
       "P09b": {"manos": (0.30, 0.15, 0.80, 0.80)},
       "P10": {"llama": (0.66, 0.50, 0.76, 0.76)}}
W, H = 640, 360


def leer(ruta):
    cap = cv2.VideoCapture(ruta); fr = []
    while True:
        ok, im = cap.read()
        if not ok: break
        fr.append(cv2.cvtColor(cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))
    return fr


def analiza(frames):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    util = np.ones((H, W), bool); util[int(H * 0.80):, :] = False; util[:int(H * 0.20), int(W * 0.45):] = False
    res = {}
    for pid, (a, b) in PLANOS.items():
        rs, gs, fl, roi = [], [], [], {n: [] for n in ROI[pid]}; roi["fondo"] = []
        for i in range(a + 6, b - 1):                      # se omite el fundido de entrada y el último fotograma
            fx = cv2.calcOpticalFlowFarneback(frames[i], frames[i + 1], None, 0.5, 4, 21, 4, 7, 1.5, 0)
            u, v = fx[..., 0], fx[..., 1]
            cx, cy = xx - W / 2, yy - H / 2
            A = np.stack([np.ones(util.sum()), cx[util], cy[util]], 1)       # u = tx + s*cx ; v = ty + s*cy
            Au = np.concatenate([np.stack([np.ones(util.sum()), np.zeros(util.sum()), cx[util]], 1),
                                 np.stack([np.zeros(util.sum()), np.ones(util.sum()), cy[util]], 1)])
            y_ = np.concatenate([u[util], v[util]])
            sol, *_ = np.linalg.lstsq(Au, y_, rcond=None)
            mu = sol[0] + sol[2] * cx; mv = sol[1] + sol[2] * cy
            ru, rv = u - mu, v - mv
            mag = np.sqrt(ru ** 2 + rv ** 2)
            rs.append(float(np.sqrt((mag[util] ** 2).mean()))); gs.append(float(np.sqrt(((mu ** 2 + mv ** 2)[util]).mean())))
            fl.append(float((mag[util] > 0.15).mean()))
            ocup = np.zeros((H, W), bool)
            for n, (x0, y0, x1, y1) in ROI[pid].items():
                m = np.zeros((H, W), bool); m[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = True; m &= util; ocup |= m
                roi[n].append(float(np.sqrt((mag[m] ** 2).mean())))
            roi["fondo"].append(float(np.sqrt((mag[util & ~ocup] ** 2).mean())))
        res[pid] = {"residual_px": round(float(np.mean(rs)), 4), "global_px": round(float(np.mean(gs)), 4), "frac_local": round(float(np.mean(fl)), 4),
                    **{"roi_" + n: round(float(np.mean(v)), 4) for n, v in roi.items()}}
    return res


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("a"); ap.add_argument("b"); ap.add_argument("--json")
    x = ap.parse_args()
    ra, rb = analiza(leer(x.a)), analiza(leer(x.b))
    out = {"A": x.a, "B": x.b, "planos": {p: {"A": ra[p], "B": rb[p]} for p in PLANOS}}
    print(f"{'plano':6} {'métrica':14} {'A':>8} {'B':>8}")
    for p in PLANOS:
        for k in ra[p]:
            print(f"{p:6} {k:14} {ra[p][k]:8.4f} {rb[p][k]:8.4f}")
    if x.json: json.dump(out, open(x.json, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
