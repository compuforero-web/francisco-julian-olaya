#!/usr/bin/env python3
"""Integración local y reproducible del ZIP del PAQ-01 (Orden 010). Fuera de Git; sin red; sin credenciales.

  python3 -I tools/paquete/integrar_paq01.py --zip RUTA.zip --destino DIR_FUERA_DE_GIT [--sha256 HASH] [--corregir-bordes]

Pasos: (1) verifica tamaño y SHA-256 del ZIP; (2) extrae de forma segura (solo los 7 PNG, registro.json y LEEME,
sin rutas absolutas, `..`, enlaces ni expansión desmedida); (3) compara los hashes con registro.json;
(4) diagnostica bordes y pies; (5) con --corregir-bordes escribe copias corregidas en `trabajo/` SIN alterar `original/`
y registra los hashes nuevos en `correcciones.json`; (6) ejecuta la verificación técnica sobre `trabajo/`.
Código 0 = el paquete es utilizable; 1 = hay fallos; 2 = uso incorrecto o ZIP no confiable.
"""
import argparse, hashlib, json, os, re, shutil, stat, sys, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.realpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(AQUI, "..", "storyboard"))
from generar_storyboard import cargar  # noqa: E402
from verificar_paquete import verificar  # noqa: E402
from PIL import Image  # noqa: E402

SHA_ORDEN_010 = "df168b0a1a036b46def90441bb6c4284056921be150060b5033bf0ffb9a8a4dd"
BYTES_ORDEN_010 = 37345304
MAX_DESCOMPRIMIDO = 400 * 1024 * 1024
UMBRAL_ALFA_BORDE = 64      # alfa ≤ 64 en la franja del borde se considera residuo de recorte
FRANJA_BORDE_PCT = 0.02     # 2 % del lado


class ZipNoConfiable(Exception):
    pass


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def extraer_seguro(zip_ruta, destino, permitidos):
    """Extrae solo nombres permitidos, planos (sin carpetas), sin enlaces y con tope de tamaño."""
    os.makedirs(destino, exist_ok=True)
    with zipfile.ZipFile(zip_ruta) as z:
        total = 0
        for i in z.infolist():
            nombre = i.filename
            if i.is_dir():
                continue
            base = os.path.basename(nombre)
            partes = nombre.split("/")
            if (".." in partes or nombre.startswith("/") or "\\" in nombre or ":" in nombre or len(partes) > 2
                    or not all(re.fullmatch(r"[A-Za-z0-9_.-]+", x) for x in partes)):
                raise ZipNoConfiable(f"ruta no permitida en el ZIP: {nombre!r}")
            if stat.S_ISLNK(i.external_attr >> 16):
                raise ZipNoConfiable(f"enlace simbólico no permitido: {nombre!r}")
            if base not in permitidos and not base.upper().startswith("LEEME"):
                raise ZipNoConfiable(f"archivo inesperado en el ZIP: {nombre!r}")
            total += i.file_size
            if total > MAX_DESCOMPRIMIDO:
                raise ZipNoConfiable("el contenido descomprimido supera 400 MB")
            with z.open(i) as src, open(os.path.join(destino, base), "wb") as dst:
                shutil.copyfileobj(src, dst)


def diagnosticar(rid, ruta, personaje=False):
    """Avisos de bordes y pies (no son fallos): alfa residual en esquinas/franja y pies pegados al borde."""
    av = []
    im = Image.open(ruta).convert("RGBA"); a = im.getchannel("A"); w, h = im.size
    fx, fy = max(1, round(w * FRANJA_BORDE_PCT)), max(1, round(h * FRANJA_BORDE_PCT))
    px = a.load()
    for nombre, (x, y) in (("sup. izq.", (0, 0)), ("sup. der.", (w - 1, 0)), ("inf. izq.", (0, h - 1)), ("inf. der.", (w - 1, h - 1))):
        if personaje and px[x, y] != 0:
            av.append(f"{rid}: alfa {px[x, y]} en la esquina {nombre}")
    res = 0
    for y in list(range(fy)) + list(range(h - fy, h)):
        res += sum(1 for x in range(w) if 0 < px[x, y] <= UMBRAL_ALFA_BORDE)
    for x in list(range(fx)) + list(range(w - fx, w)):
        res += sum(1 for y in range(fy, h - fy) if 0 < px[x, y] <= UMBRAL_ALFA_BORDE)
    if res:
        av.append(f"{rid}: {res} píxeles de alfa residual (≤ {UMBRAL_ALFA_BORDE}) en la franja del borde")
    if rid == "R-C01-B":
        caja = a.point(lambda v: 255 if v > 128 else 0).getbbox()
        if caja is None:
            av.append(f"{rid}: sin figura visible")
        else:
            margen_inf = h - caja[3]
            if margen_inf < h * 0.01:
                av.append(f"{rid}: los pies tocan el borde inferior (margen {margen_inf} px): revisar el recorte de los pies")
            # los pies deben tener forma: anchura de la fila final visible frente a la de 10 % más arriba
            fila = lambda yy: sum(1 for x in range(w) if px[x, yy] > 128)
            yy_fin = max(0, caja[3] - 2); yy_ref = max(0, caja[3] - round((caja[3] - caja[1]) * 0.10))
            if fila(yy_fin) > 1.6 * max(1, fila(yy_ref)):
                av.append(f"{rid}: la base de la figura se ensancha de forma anómala (posible residuo de suelo del recorte)")
    return av


def corregir_borde(ruta_in, ruta_out):
    """Pone alfa = 0 a los píxeles con alfa ≤ umbral en la franja del borde y en las esquinas. No toca el interior."""
    im = Image.open(ruta_in).convert("RGBA"); w, h = im.size
    px = im.load(); fx, fy = max(1, round(w * FRANJA_BORDE_PCT)), max(1, round(h * FRANJA_BORDE_PCT)); n = 0
    for y in range(h):
        borde_y = y < fy or y >= h - fy
        for x in range(w):
            if (borde_y or x < fx or x >= w - fx) and 0 < px[x, y][3] <= UMBRAL_ALFA_BORDE:
                r, g, b, _ = px[x, y]; px[x, y] = (r, g, b, 0); n += 1
    im.save(ruta_out, optimize=True)
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True); ap.add_argument("--destino", required=True)
    ap.add_argument("--sha256", default=SHA_ORDEN_010); ap.add_argument("--corregir-bordes", action="store_true")
    a = ap.parse_args()
    destino = os.path.realpath(a.destino)
    if destino == RAIZ or destino.startswith(RAIZ + os.sep):
        print("El destino no puede estar dentro del repositorio (los binarios no van a Git)."); return 2
    if not os.path.isfile(a.zip):
        print(f"No existe el ZIP: {a.zip}"); return 2
    tam, hz = os.path.getsize(a.zip), sha256(a.zip)
    print(f"ZIP: {tam} bytes · SHA-256 {hz}")
    if hz != a.sha256.lower():
        print(f"FALLA: el SHA-256 no coincide con el esperado ({a.sha256}). No se extrae nada."); return 2
    if a.sha256 == SHA_ORDEN_010 and tam != BYTES_ORDEN_010:
        print(f"FALLA: tamaño {tam} distinto de {BYTES_ORDEN_010}."); return 2
    sb, rc = cargar("storyboard_v04_p1.json"), cargar("recursos.json")
    paq = rc["paquetes"][0]; recs = {r["id"]: r for r in rc["recursos"]}
    permitidos = {r + ".png" for r in paq["recursos"]} | {"registro.json"}
    orig = os.path.join(destino, "PAQ-01", "original"); trab = os.path.join(destino, "PAQ-01", "trabajo")
    for d in (orig, trab):
        if os.path.isdir(d): shutil.rmtree(d)
    try:
        extraer_seguro(a.zip, orig, permitidos)
    except (ZipNoConfiable, zipfile.BadZipFile) as e:
        print(f"ZIP NO CONFIABLE: {e}"); shutil.rmtree(orig, ignore_errors=True); return 2
    fallos = 0
    reg_ruta = os.path.join(orig, "registro.json")
    if os.path.isfile(reg_ruta):
        reg = json.load(open(reg_ruta, encoding="utf-8")); lista = reg.get("recursos", reg) if isinstance(reg, dict) else reg
        hashes = {x.get("id"): x.get("sha256") for x in lista if isinstance(x, dict)}
        for rid in paq["orden_de_generacion"]:
            ruta = os.path.join(orig, rid + ".png")
            if os.path.isfile(ruta) and hashes.get(rid) and hashes[rid] != sha256(ruta):
                print(f"FALLA hash: {rid}.png no coincide con registro.json"); fallos += 1
    else:
        print("AVISO: el ZIP no trae registro.json")
    avisos = []
    for rid in paq["orden_de_generacion"]:
        ruta = os.path.join(orig, rid + ".png")
        if os.path.isfile(ruta) and recs[rid]["alfa"]:
            avisos += diagnosticar(rid, ruta, recs[rid]["tipo"] == "personaje")
    for av in avisos: print("AVISO " + av)
    shutil.copytree(orig, trab)
    correcciones = []
    if a.corregir_bordes:
        for rid in ("R-C01-B", "R-C01-D", "R-C01-E"):
            ruta = os.path.join(trab, rid + ".png")
            if os.path.isfile(ruta) and any(av.startswith(rid + ":") for av in avisos):
                antes = sha256(ruta); n = corregir_borde(os.path.join(orig, rid + ".png"), ruta)
                correcciones.append({"id": rid, "pixeles_corregidos": n, "sha256_original": antes, "sha256_corregido": sha256(ruta), "regla": f"alfa ≤ {UMBRAL_ALFA_BORDE} en franja de {FRANJA_BORDE_PCT * 100:.0f} % → 0"})
                print(f"CORREGIDO {rid}: {n} píxeles; hash nuevo {correcciones[-1]['sha256_corregido']}")
        with open(os.path.join(destino, "PAQ-01", "correcciones.json"), "w", encoding="utf-8") as f:
            json.dump({"nota": "El original no se altera; las copias corregidas viven en trabajo/", "correcciones": correcciones}, f, ensure_ascii=False, indent=1)
    registro = []
    for rid in paq["orden_de_generacion"]:
        f, info = verificar(recs[rid], sb, trab)
        print(("FALLA " if f else "OK    ") + rid + ("" if not f else ": " + "; ".join(f))); fallos += bool(f)
        registro.append({"id": rid, "fallos": f, **info})
    with open(os.path.join(destino, "PAQ-01", "registro_integracion.json"), "w", encoding="utf-8") as fh:
        json.dump({"zip_sha256": hz, "zip_bytes": tam, "avisos": avisos, "recursos": registro, "nota": "Verificación técnica; no es aprobación artística."}, fh, ensure_ascii=False, indent=1)
    print(f"Carpeta de trabajo para Remotion (--public-dir): {trab}")
    print("Resultado: " + ("FALLOS técnicos" if fallos else "verificación técnica superada") + (f"; {len(avisos)} aviso(s) de bordes/pies" if avisos else ""))
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
