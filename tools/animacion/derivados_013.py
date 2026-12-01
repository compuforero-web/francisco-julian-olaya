#!/usr/bin/env python3
"""Derivados locales de la orden 013 (sin red, sin modelos): a partir de las copias de trabajo del PAQ-01 crea
  R-C01-D-cerrado.png   cabeza con los párpados cerrados (piel estirada de la zona del párpado superior + línea de pestañas)
  R-E05-L2-sinllama.png mesa con la llama de la vela rellenada (inpainting local Telea)
  R-E05-llama.png       solo la llama (RGBA, alfa por luminancia) + llama.json con caja y pivote
Uso: python3 -I tools/animacion/derivados_013.py --trabajo CARPETA_TRABAJO --salida CARPETA_SALIDA
Los originales no se modifican; se escribe registro_derivados.json con SHA-256 de entrada y salida."""
import argparse, hashlib, json, os, sys
import numpy as np, cv2
from PIL import Image

# polígonos de los ojos (px de R-C01-D 2048x2048), medidos sobre el arte real: lista (x, y) en sentido horario
OJO_I = [(1074, 598), (1100, 590), (1150, 594), (1190, 606), (1228, 626), (1232, 642), (1190, 640), (1150, 640), (1100, 642), (1078, 640)]
OJO_D = [(1377, 640), (1400, 616), (1440, 605), (1480, 614), (1505, 636), (1512, 664), (1475, 668), (1440, 660), (1400, 654), (1380, 654)]


def sha(p):
    h = hashlib.sha256(); h.update(open(p, "rb").read()); return h.hexdigest()


# cajas de búsqueda de cada ojo (px de R-C01-D 2048x2048); la máscara del ojo se obtiene por contraste con la piel
CAJA_I = (1060, 575, 1250, 660)
CAJA_D = (1365, 590, 1530, 685)


def mascara_ojo(rgb, caja):
    x0, y0, x1, y1 = caja
    sub = rgb[y0:y1, x0:x1]
    lum = sub.mean(axis=2)
    piel = cv2.GaussianBlur(cv2.medianBlur(np.uint8(lum), 31).astype(np.float32), (0, 0), 6)
    dif = np.abs(lum - piel)
    m = (dif > 22).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: raise SystemExit("ojo no encontrado")
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    mm = (lab == k).astype(np.uint8) * 255
    mm = cv2.dilate(mm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    full = np.zeros(rgb.shape[:2], np.uint8); full[y0:y1, x0:x1] = mm
    return full


def cerrar_ojos(rgba):
    rgb = np.ascontiguousarray(rgba[..., :3]); al = rgba[..., 3:]
    H, W = rgb.shape[:2]
    out = rgb.astype(np.float32)
    for caja in (CAJA_I, CAJA_D):
        m = mascara_ojo(rgb.astype(np.float32), caja)
        grande = cv2.dilate(m, np.ones((7, 7), np.uint8))
        piel = cv2.inpaint(rgb, grande, 12, cv2.INPAINT_TELEA).astype(np.float32)
        piel = cv2.GaussianBlur(piel, (0, 0), 2.0) * 0.55 + piel * 0.45
        # sombreado del párpado y línea de pestañas cerradas a lo largo del borde inferior del ojo
        ys = np.where(m > 0)[0]; y0, y1 = ys.min(), ys.max()
        yy = np.arange(H, dtype=np.float32)[:, None]
        sh = 1.0 - 0.16 * np.clip((yy - y0) / max(1, (y1 - y0)), 0, 1)
        piel = piel * sh[..., None]
        linea = np.zeros((H, W), np.uint8)
        pts = []
        for x in range(np.where(m.any(axis=0))[0].min() + 3, np.where(m.any(axis=0))[0].max() - 2):
            c = np.where(m[:, x] > 0)[0]
            if len(c): pts.append((x, int(c.max()) - 4))
        cv2.polylines(linea, [np.array(pts, np.int32).reshape(-1, 1, 2)], False, 255, 3)
        lm = cv2.GaussianBlur(linea.astype(np.float32) / 255, (0, 0), 1.4) * 0.8
        piel = piel * (1 - lm[..., None]) + np.array([44, 28, 20], np.float32) * lm[..., None]
        pm = cv2.GaussianBlur(grande.astype(np.float32) / 255, (0, 0), 3.0)
        out = out * (1 - pm[..., None]) + piel * pm[..., None]
    res = np.concatenate([out, al.astype(np.float32)], axis=2)
    return np.clip(res, 0, 255).astype(np.uint8)


def sin_llama(l2):
    """R-E05-L2 es RGBA: el halo es un color casi uniforme (beige) con alfa suave; la llama se distingue por color
    (naranja de borde, núcleo blanco). Devuelve máscara booleana (uint8) y su caja."""
    H, W = l2.shape[:2]
    rgb = l2[..., :3].astype(np.int32); al = l2[..., 3]
    cx, cy = int(0.484 * W), int(0.22 * H)
    x0, x1, y0, y1 = cx - 160, cx + 160, cy - 160, cy + 200
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    borde = (b < 135) & (r > 220)
    nucleo = (b > 232) & (g > 238)
    m = ((borde | nucleo) & (al > 200)).astype(np.uint8)
    win = np.zeros_like(m); win[y0:y1, x0:x1] = 1
    m *= win
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: raise SystemExit("no se encontró la llama")
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == k).astype(np.uint8)
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    m = np.zeros_like(m); cv2.drawContours(m, cont, -1, 1, -1)       # rellena huecos
    ys, xs = np.where(m > 0)
    return m, (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--trabajo", required=True); ap.add_argument("--salida", required=True); ap.add_argument("--ensayo-parpadeo", action="store_true")
    a = ap.parse_args(); os.makedirs(a.salida, exist_ok=True)
    reg = {"orden": "013", "entradas": {}, "salidas": {}}
    d = os.path.join(a.trabajo, "R-C01-D.png"); l2p = os.path.join(a.trabajo, "R-E05-L2.png")
    reg["entradas"] = {"R-C01-D.png": sha(d), "R-E05-L2.png": sha(l2p)}
    if a.ensayo_parpadeo:   # DESCARTADO en la orden 013 (artefactos visibles); se conserva solo como ensayo
        Image.fromarray(cerrar_ojos(np.array(Image.open(d).convert("RGBA")))).save(os.path.join(a.salida, "R-C01-D-cerrado.png"))
    l2 = np.array(Image.open(l2p).convert("RGBA"))
    m, caja = sin_llama(l2)
    zona = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    # base sin llama: RGB = color del halo (mediana fuera de la llama), alfa = promedio suave del alfa exterior
    anillo = cv2.dilate(zona, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    valido = ((anillo > 0) & (zona == 0)).astype(np.float32)       # solo el halo inmediato fuera de la llama
    alf = l2[..., 3].astype(np.float32)
    nu = cv2.GaussianBlur(alf * valido, (0, 0), 22); de = np.maximum(cv2.GaussianBlur(valido, (0, 0), 22), 1e-6)
    alfa_rel = nu / de
    rgbf = l2[..., :3].astype(np.float32)
    rgb_rel = cv2.GaussianBlur(rgbf * valido[..., None], (0, 0), 22) / de[..., None]
    mezcla = cv2.GaussianBlur(zona.astype(np.float32), (0, 0), 3.0)
    base = l2.copy()
    base[..., :3] = np.clip(rgbf * (1 - mezcla[..., None]) + rgb_rel * mezcla[..., None], 0, 255).astype(np.uint8)
    base[..., 3] = np.clip(alf * (1 - mezcla) + alfa_rel * mezcla, 0, 255).astype(np.uint8)
    Image.fromarray(base).save(os.path.join(a.salida, "R-E05-L2-sinllama.png"))
    x0, y0, x1, y1 = caja; pad = 14
    X0, Y0, X1, Y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    alfa_f = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.6)
    pieza = l2.copy(); pieza[..., 3] = (np.clip(alfa_f, 0, 1) * 255).astype(np.uint8)
    Image.fromarray(pieza[Y0:Y1, X0:X1]).save(os.path.join(a.salida, "R-E05-llama.png"))
    H, W = l2.shape[:2]
    meta = {"caja_px": [X0, Y0, X1, Y1], "caja_frac": [X0 / W, Y0 / H, X1 / W, Y1 / H], "pivote_frac": [0.5, 0.96], "origen": [W, H]}
    json.dump(meta, open(os.path.join(a.salida, "llama.json"), "w"), indent=1)
    for f in ("R-E05-L2-sinllama.png", "R-E05-llama.png", "llama.json"):
        reg["salidas"][f] = sha(os.path.join(a.salida, f))
    json.dump(reg, open(os.path.join(a.salida, "registro_derivados.json"), "w"), indent=1)
    print(json.dumps(meta)); return 0


if __name__ == "__main__":
    sys.exit(main())
