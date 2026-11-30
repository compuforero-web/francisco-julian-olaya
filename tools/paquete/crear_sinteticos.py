#!/usr/bin/env python3
"""Crea imágenes SINTÉTICAS del PAQ-01 para probar la integración sin el arte real (Orden 010).
NO son arte ni se parecen al paquete real: formas planas rotuladas «SINTÉTICO». Úsese solo en pruebas.
  python3 -I tools/paquete/crear_sinteticos.py --salida DIR
"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--salida", required=True); a = ap.parse_args()
    rc = json.load(open(os.path.join(RAIZ, "03-storyboard/datos/recursos.json"), encoding="utf-8"))
    os.makedirs(a.salida, exist_ok=True)
    fuente = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", n)
    for r in rc["recursos"]:
        if r["id"] not in rc["paquetes"][0]["recursos"]:
            continue
        w, h, rid = r["ancho"], r["alto"], r["id"]
        if rid == "R-E05-L1":
            im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
            for y in range(h): d.line([(0, y), (w, y)], fill=(28 + y * 20 // h, 42 + y * 25 // h, 63 + y * 30 // h))
        elif rid == "R-C01-A":
            im = Image.new("RGB", (w, h), (120, 120, 120)); d = ImageDraw.Draw(im)
            for k in range(3): d.rectangle([w * (0.1 + 0.3 * k), h * 0.15, w * (0.3 + 0.3 * k), h * 0.9], fill=(90, 62, 40))
        else:
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            if rid == "R-E05-L2":      # mesa en la franja inferior derecha
                d.rectangle([w * 0.55, h * 0.72, w * 0.98, h * 0.82], fill=(120, 84, 48, 255)); d.ellipse([w * 0.72, h * 0.60, w * 0.76, h * 0.72], fill=(233, 166, 75, 255))
            elif rid == "R-E05-L3":    # marco: solo barras de los bordes
                d.rectangle([0, 0, w * 0.06, h], fill=(36, 26, 20, 255)); d.rectangle([0, 0, w, h * 0.06], fill=(36, 26, 20, 255))
            elif rid == "R-C01-B":     # silueta: cabeza, torso y pies
                d.ellipse([w * 0.40, h * 0.08, w * 0.60, h * 0.22], fill=(50, 36, 26, 255)); d.polygon([(w * 0.30, h * 0.25), (w * 0.70, h * 0.25), (w * 0.78, h * 0.86), (w * 0.22, h * 0.86)], fill=(90, 62, 40, 255))
                d.rectangle([w * 0.30, h * 0.86, w * 0.70, h * 0.93], fill=(60, 44, 30, 255))
            elif rid == "R-C01-D":
                d.ellipse([w * 0.30, h * 0.10, w * 0.70, h * 0.60], fill=(70, 50, 36, 255)); d.rectangle([w * 0.15, h * 0.62, w * 0.85, h * 0.95], fill=(90, 62, 40, 255))
            elif rid == "R-C01-E":
                d.ellipse([w * 0.30, h * 0.20, w * 0.70, h * 0.80], fill=(150, 110, 80, 255))
            d.text((w * 0.5, h * 0.5), "SINTÉTICO", font=fuente(max(24, w // 18)), fill=(255, 255, 0, 255), anchor="mm")
        if im.mode == "RGB":
            ImageDraw.Draw(im).text((w * 0.5, h * 0.5), "SINTÉTICO · NO ES ARTE REAL", font=fuente(max(24, w // 25)), fill=(255, 255, 0), anchor="mm")
        im.save(os.path.join(a.salida, rid + ".png"))
    print(f"Imágenes sintéticas escritas en {a.salida}")


if __name__ == "__main__":
    main()
