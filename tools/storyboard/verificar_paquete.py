#!/usr/bin/env python3
"""Verificación TÉCNICA de un paquete de recursos visuales (Orden 009). No juzga el arte.

  python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta DIR [--registro out.json]
  python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta DIR --previsualizar P07 --salida previa.png

Espera `<ID>.png` por recurso. Comprueba formato, dimensiones, alfa, recorte limpio y SHA-256.
Código de salida 0 = todo correcto. La aprobación artística es de dirección.
"""
import argparse, hashlib, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.realpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, AQUI)
from generar_storyboard import ancho_minimo, cargar  # noqa: E402
from PIL import Image  # noqa: E402

MAX_BYTES = 50 * 1024 * 1024


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def verificar(r, sb, carpeta):
    """Devuelve (lista_de_fallos, info)."""
    f = []
    ruta = os.path.join(carpeta, r["id"] + ".png")
    if not os.path.isfile(ruta):
        return [f"falta {r['id']}.png"], {}
    if os.path.getsize(ruta) > MAX_BYTES:
        f.append("supera 50 MB")
    try:
        im = Image.open(ruta); im.load()
    except Exception as e:  # noqa: BLE001
        return [f"no es un PNG válido: {e}"], {}
    if im.format != "PNG":
        f.append(f"formato {im.format}, se esperaba PNG")
    w, h = im.size
    if (w, h) != (r["ancho"], r["alto"]):
        asp_ok = abs((w / h) / (r["ancho"] / r["alto"]) - 1) <= 0.01
        if not asp_ok:
            f.append(f"relación de aspecto {w}×{h} distinta de {r['ancho']}×{r['alto']}")
        if w < ancho_minimo(sb, r):
            f.append(f"ancho {w} < mínimo aceptable {ancho_minimo(sb, r)}")
    tiene_alfa = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
    rgba = im.convert("RGBA")
    a = rgba.getchannel("A")
    hist = a.histogram()
    n = w * h
    transp, opaco = hist[0], hist[255]
    semi = n - transp - opaco
    if r["alfa"]:
        if not tiene_alfa:
            f.append("debe tener canal alfa (RGBA)")
        if transp / n < 0.20:
            f.append(f"solo {100 * transp / n:.1f} % transparente (mínimo 20 %)")
        visibles = n - transp
        if visibles and semi / visibles > 0.25:
            f.append(f"{100 * semi / visibles:.1f} % de los píxeles visibles son semitransparentes (posible halo, máximo 25 %)")
        if r["tipo"] == "personaje":
            for nombre, xy in (("sup. izq.", (0, 0)), ("sup. der.", (w - 1, 0)), ("inf. izq.", (0, h - 1)), ("inf. der.", (w - 1, h - 1))):
                if rgba.getpixel(xy)[3] != 0:
                    f.append(f"la esquina {nombre} no es transparente (¿fondo sin recortar?)")
    else:
        if transp or semi:
            f.append("debe ser opaco: contiene píxeles transparentes")
    info = {"ancho": w, "alto": h, "modo": im.mode, "transparente_pct": round(100 * transp / n, 1), "bytes": os.path.getsize(ruta), "sha256": sha256(ruta)}
    return f, info


def colocar(r, im, zoom, pan, W=1920, H=1080):
    """Escala y posiciona una capa como en la composición Remotion; devuelve (imagen, x, y)."""
    cw = r["cubre_px"] * zoom
    ch = cw * im.height / im.width
    im = im.resize((max(1, round(cw)), max(1, round(ch))), Image.LANCZOS)
    fs = r.get("fundido_superior_pct")
    if fs:  # difumina el borde superior plano de la pieza (equivale a la máscara de EscenaE05.tsx)
        rampa = Image.linear_gradient("L").resize((im.width, max(1, round(im.height * fs))))
        mask = Image.new("L", im.size, 255); mask.paste(rampa, (0, 0))
        a = im.getchannel("A"); from PIL import ImageChops
        im.putalpha(ImageChops.multiply(a, mask))
    ax, ay = r.get("anclaje_pct", [50, 50])
    cx = W / 2 + (ax / 100 * W - W / 2) * zoom - pan / 100 * W * r["parallax"]
    cy = H / 2 + (ay / 100 * H - H / 2) * zoom
    return im, round(cx - im.width / 2), round(cy - im.height / 2)


def _capas_plano(plano, sb, rc, carpeta):
    recs = {r["id"]: r for r in rc["recursos"]}
    p = next(x for x in sb["planos"] if x["id"] == plano)
    capas = sorted((recs[c] for c in p["capas"]), key=lambda r: -r["z"])
    for r in capas:
        if not os.path.isfile(os.path.join(carpeta, r["id"] + ".png")):
            raise SystemExit(f"falta {r['id']}.png")
    return p, capas


def previsualizar(plano, sb, rc, carpeta, salida):
    p, capas = _capas_plano(plano, sb, rc, carpeta)
    W, H = 1920, 1080
    paneles = []
    for t in (0, 1):
        zoom = p["camara"]["zoom"][t]; pan = p["camara"]["pan_x_pct"][t]
        lienzo = Image.new("RGBA", (W, H), (20, 16, 12, 255))
        for r in capas:
            im, x, y = colocar(r, Image.open(os.path.join(carpeta, r["id"] + ".png")).convert("RGBA"), zoom, pan)
            lienzo.paste(im, (x, y), im)
        paneles.append(lienzo.convert("RGB").resize((960, 540), Image.LANCZOS))
    hoja = Image.new("RGB", (1920 + 16, 540 + 16), (20, 16, 12))
    hoja.paste(paneles[0], (4, 8)); hoja.paste(paneles[1], (968, 8))
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    hoja.save(salida)


UMBRAL_SOLAPE = 0.20


def analizar(plano, sb, rc, carpeta):
    """Mide qué fracción visible de cada capa queda tapada por capas más cercanas (inicio y fin de cámara).
    Avisa si una pieza de personaje queda tapada más del 20 % (marco, mesa o manos incoherentes)."""
    p, capas = _capas_plano(plano, sb, rc, carpeta)
    W, H = 960, 540  # mitad de resolución
    avisos, filas = [], []
    for t in (0, 1):
        zoom = p["camara"]["zoom"][t]; pan = p["camara"]["pan_x_pct"][t]
        masks = []
        for r in capas:
            im = Image.open(os.path.join(carpeta, r["id"] + ".png")).convert("RGBA")
            im, x, y = colocar(r, im, zoom, pan, W * 2, H * 2)
            m = Image.new("L", (W * 2, H * 2), 0)
            m.paste(im.getchannel("A"), (x, y))
            masks.append(m.resize((W, H)))
        for i, r in enumerate(capas):
            vis = sum(masks[i].histogram()[129:])
            if vis == 0:
                continue
            tapado = 0
            # las piezas del mismo personaje (p. ej. manos sobre cabeza y hombros) se superponen a propósito
            cercanas = [masks[k] for k in range(i + 1, len(masks)) if not (r.get("personaje") and capas[k].get("personaje") == r.get("personaje"))]
            if cercanas:
                from PIL import ImageChops
                cerca = cercanas[0]
                for m in cercanas[1:]:
                    cerca = ImageChops.lighter(cerca, m)
                inter = ImageChops.multiply(masks[i].point(lambda v: 255 if v > 128 else 0), cerca.point(lambda v: 255 if v > 200 else 0))
                tapado = inter.histogram()[255] / vis
            filas.append((t, r["id"], vis, tapado))
            if r["tipo"] == "personaje" and r["id"].endswith(("-B", "-D", "-E")) and tapado > UMBRAL_SOLAPE:
                avisos.append(f"{plano} t={t}: {r['id']} queda tapado un {100 * tapado:.0f} % por capas más cercanas (marco o mesa)")
    return filas, avisos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paquete", required=True)
    ap.add_argument("--carpeta", required=True)
    ap.add_argument("--registro")
    ap.add_argument("--previsualizar")
    ap.add_argument("--analizar", help="mide solapamientos de un plano (P07, P09, P10)")
    ap.add_argument("--salida")
    a = ap.parse_args()
    sb, rc = cargar("storyboard_v04_p1.json"), cargar("recursos.json")
    paq = next((x for x in rc.get("paquetes", []) if x["id"] == a.paquete), None)
    if not paq:
        print(f"paquete desconocido: {a.paquete}"); return 2
    if a.analizar:
        filas, avisos = analizar(a.analizar, sb, rc, a.carpeta)
        for t, rid, vis, tap in filas:
            print(f"{a.analizar} t={t} {rid}: visible {vis} px (½ res.), tapado por capas cercanas {100 * tap:.1f} %")
        for av in avisos:
            print("AVISO " + av)
        return 1 if avisos else 0
    if a.previsualizar:
        if not a.salida:
            print("--previsualizar requiere --salida"); return 2
        previsualizar(a.previsualizar, sb, rc, a.carpeta, a.salida)
        print(f"Previsualización de {a.previsualizar} escrita en {a.salida} (comprobación de montaje, no render final)"); return 0
    recs = {r["id"]: r for r in rc["recursos"]}
    fallos, registro = 0, []
    for rid in paq["orden_de_generacion"]:
        f, info = verificar(recs[rid], sb, a.carpeta)
        print(("FALLA " if f else "OK    ") + rid + ("" if not f else ": " + "; ".join(f)))
        fallos += bool(f)
        registro.append({"id": rid, "verificacion_tecnica": "fallida" if f else "superada", "fallos": f, **info,
                         "herramienta": "", "version": "", "fecha": "", "parametros": {}, "semilla": None, "licencia_herramienta": "",
                         "ampliacion": "", "aprobado_por_direccion": False, "observaciones": ""})
    if a.registro:
        with open(a.registro, "w", encoding="utf-8") as fh:
            json.dump({"paquete": a.paquete, "nota": "La verificación técnica no equivale a aprobación artística.", "recursos": registro}, fh, ensure_ascii=False, indent=1)
    print(f"{len(paq['orden_de_generacion']) - fallos} de {len(paq['orden_de_generacion'])} recursos superan la verificación técnica")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
