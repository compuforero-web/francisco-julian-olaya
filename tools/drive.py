#!/usr/bin/env python3
"""Transferencia controlada de multimedia con Google Drive (rclone) o almacén simulado.

Uso: tools/drive.sh subir|bajar|listar <carpeta>   |   tools/drive.sh registrar <archivo>
Controles: carpetas autorizadas, sin rutas absolutas/'..'/enlaces simbólicos, formatos permitidos,
SHA-256 contra MANIFIESTO_ASSETS.json y no sobrescritura de recursos aprobados.
Almacén simulado para pruebas: FJO_ALMACEN_SIMULADO=<directorio>.
Códigos de salida: 0 correcto · 1 rechazado/uso · 2 herramienta o remote no disponible · 3 SHA-256 no coincide.
"""
import hashlib, json, os, re, shutil, subprocess, sys

RAIZ = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MANIFIESTO = os.path.join(RAIZ, "MANIFIESTO_ASSETS.json")
CARPETAS = ("04-personajes", "05-escenarios", "06-audio", "08-render", "10-entrega")
EXTENSIONES = {".mp4", ".mov", ".wav", ".mp3", ".aac", ".flac", ".png", ".jpg", ".jpeg", ".webp"}
REMOTE = os.environ.get("FJO_REMOTE", "fjo-drive")
RAIZ_DRIVE = os.environ.get("FJO_RAIZ", "GLOBALT_ROBOTICS/francisco-julian-olaya")


class Rechazo(Exception):
    codigo = 1


class ShaError(Rechazo):
    codigo = 3


class Faltante(Rechazo):
    codigo = 2


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ext_ok(nombre):
    return os.path.splitext(nombre)[1].lower() in EXTENSIONES


def rel_segura(rel):
    """Ruta relativa tipo 'carpeta/archivo': sin absolutas, '..', vacíos ni barras invertidas."""
    if not rel or "\x00" in rel or "\\" in rel or rel.startswith(("/", "~")):
        return False
    return all(p not in ("", ".", "..") for p in rel.split("/"))


def validar_carpeta(arg):
    arg = arg or ""
    if arg.endswith("/") and len(arg) > 1:
        arg = arg[:-1]
    if not rel_segura(arg):
        raise Rechazo(f"ruta no permitida (absoluta, con '..' o mal formada): {arg!r}")
    if arg not in CARPETAS:
        raise Rechazo(f"carpeta no autorizada: {arg!r}. Autorizadas: {', '.join(CARPETAS)}")
    ruta = os.path.join(RAIZ, arg)
    if os.path.islink(ruta) or (os.path.exists(ruta) and os.path.realpath(ruta) != ruta):
        raise Rechazo(f"la carpeta es un enlace simbólico o sale del proyecto: {arg}")
    return arg, ruta


def archivos_locales(carpeta, ruta):
    """Archivos multimedia permitidos bajo la carpeta; rechaza cualquier enlace o archivo especial."""
    salida, omitidos = [], 0
    for base, dirs, files in os.walk(ruta, followlinks=False):
        for d in dirs:
            if os.path.islink(os.path.join(base, d)):
                raise Rechazo(f"enlace simbólico (carpeta) no permitido: {os.path.relpath(os.path.join(base, d), RAIZ)}")
        for f in files:
            p = os.path.join(base, f)
            rel = os.path.relpath(p, RAIZ).replace(os.sep, "/")
            if os.path.islink(p):
                raise Rechazo(f"enlace simbólico no permitido: {rel}")
            if not os.path.isfile(p):
                raise Rechazo(f"archivo especial no permitido: {rel}")
            if ext_ok(f):
                salida.append(rel)
            else:
                omitidos += 1
    return sorted(salida), omitidos


# ---------- manifiesto ----------
def cargar_manifiesto():
    with open(MANIFIESTO, encoding="utf-8") as f:
        m = json.load(f)
    return m, {a["ruta_local"]: a for a in m["assets"]}


def guardar_manifiesto(m):
    tmp = MANIFIESTO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(m, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, MANIFIESTO)


def aprobado(a):
    return bool(a.get("aprobado_por_direccion"))


def sobrescritura_ok(a):
    return bool(a.get("sobrescritura_autorizada"))


# ---------- almacenes ----------
class Simulado:
    def __init__(self, base):
        self.base = os.path.join(os.path.realpath(base), "fjo-simulado")

    def _p(self, rel):
        return os.path.join(self.base, *rel.split("/"))

    def listar(self, carpeta):
        salida, avisos = [], []
        raiz = self._p(carpeta)
        for base, dirs, files in os.walk(raiz, followlinks=False):
            for n in dirs + files:
                p = os.path.join(base, n)
                if os.path.islink(p):
                    avisos.append(f"IGNORADO enlace simbólico en el almacén: {os.path.relpath(p, self.base)}")
            for f in files:
                p = os.path.join(base, f)
                if not os.path.islink(p):
                    salida.append(os.path.relpath(p, self.base).replace(os.sep, "/"))
        return sorted(salida), avisos

    def existe(self, rel):
        return os.path.lexists(self._p(rel))

    def subir(self, local, rel):
        d = self._p(rel)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copyfile(local, d)

    def bajar(self, rel, destino):
        shutil.copyfile(self._p(rel), destino)


class Rclone:
    def __init__(self):
        if not re.fullmatch(r"[A-Za-z0-9_-]+", REMOTE) or ".." in RAIZ_DRIVE or not re.fullmatch(r"[A-Za-z0-9_./ -]+", RAIZ_DRIVE):
            raise Rechazo("FJO_REMOTE/FJO_RAIZ con formato no permitido")
        if not shutil.which("rclone"):
            raise Faltante("rclone no instalado: ver 00-direccion/DRIVE.md (o usar FJO_ALMACEN_SIMULADO para pruebas)")
        r = subprocess.run(["rclone", "listremotes"], capture_output=True, text=True)
        if f"{REMOTE}:" not in r.stdout.split():
            raise Faltante(f"remote {REMOTE} no configurado: ver 00-direccion/DRIVE.md")

    def _r(self, rel):
        return f"{REMOTE}:{RAIZ_DRIVE}/{rel}"

    def listar(self, carpeta):
        r = subprocess.run(["rclone", "lsf", "-R", "--files-only", self._r(carpeta)], capture_output=True, text=True)
        if r.returncode not in (0, 3):  # 3 = directorio inexistente
            raise Faltante(f"rclone falló: {r.stderr.strip()[:200]}")
        return sorted(f"{carpeta}/{n}" for n in r.stdout.splitlines() if n), []

    def existe(self, rel):
        r = subprocess.run(["rclone", "lsf", self._r(rel)], capture_output=True, text=True)
        return r.returncode == 0 and bool(r.stdout.strip())

    def subir(self, local, rel):
        subprocess.run(["rclone", "copyto", local, self._r(rel)], check=True)

    def bajar(self, rel, destino):
        subprocess.run(["rclone", "copyto", self._r(rel), destino], check=True)


def almacen():
    sim = os.environ.get("FJO_ALMACEN_SIMULADO")
    return Simulado(sim) if sim else Rclone()


def fallar(errores):
    for e in errores:
        print("RECHAZADO:", e, file=sys.stderr)
    sys.exit(3 if any(isinstance(e, ShaError) for e in errores) else 1)


# ---------- acciones ----------
def subir(carpeta):
    carpeta, ruta = validar_carpeta(carpeta)
    if not os.path.isdir(ruta):
        raise Rechazo(f"la carpeta no existe localmente: {carpeta}")
    _, por_rel = cargar_manifiesto()
    archivos, omitidos = archivos_locales(carpeta, ruta)
    alm = almacen()
    errores = []
    for rel in archivos:
        a = por_rel.get(rel)
        if a is None:
            errores.append(Rechazo(f"{rel}: no registrado en el manifiesto (usar 'registrar')"))
            continue
        if sha256(os.path.join(RAIZ, rel)) != a["sha256"]:
            errores.append(ShaError(f"{rel}: SHA-256 local distinto al del manifiesto"))
            continue
        if aprobado(a) and not sobrescritura_ok(a) and alm.existe(rel):
            errores.append(Rechazo(f"{rel}: recurso aprobado ya existe en Drive; sobrescribir requiere 'sobrescritura_autorizada' del director"))
    if errores:
        fallar(errores)
    for rel in archivos:
        alm.subir(os.path.join(RAIZ, rel), rel)
        print("SUBIDO", rel)
    print(f"Listo: {len(archivos)} subidos, {omitidos} omitidos por formato no permitido")


def bajar(carpeta):
    carpeta, ruta = validar_carpeta(carpeta)
    _, por_rel = cargar_manifiesto()
    alm = almacen()
    remotos, avisos = alm.listar(carpeta)
    for a in avisos:
        print(a, file=sys.stderr)
    errores, plan, omitidos = [], [], 0
    stg = os.path.join(RAIZ, f".fjo-staging-{os.getpid()}")
    os.makedirs(stg)
    try:
        for i, rel in enumerate(remotos):
            if not rel_segura(rel) or not rel.startswith(carpeta + "/"):
                errores.append(Rechazo(f"{rel!r}: ruta remota no permitida"))
                continue
            if not ext_ok(rel):
                omitidos += 1
                continue
            a = por_rel.get(rel)
            if a is None:
                errores.append(Rechazo(f"{rel}: no registrado en el manifiesto"))
                continue
            tmp = os.path.join(stg, str(i))
            alm.bajar(rel, tmp)
            if sha256(tmp) != a["sha256"]:
                errores.append(ShaError(f"{rel}: SHA-256 descargado distinto al del manifiesto"))
                continue
            dest = os.path.join(RAIZ, *rel.split("/"))
            padre = os.path.dirname(dest)
            if os.path.lexists(padre) and os.path.realpath(padre) != padre:
                errores.append(Rechazo(f"{rel}: el destino pasa por un enlace simbólico"))
                continue
            if os.path.lexists(dest):
                if os.path.islink(dest):
                    errores.append(Rechazo(f"{rel}: el destino es un enlace simbólico"))
                    continue
                if sha256(dest) == a["sha256"]:
                    print("SIN CAMBIOS", rel)
                    continue
                if aprobado(a) and not sobrescritura_ok(a):
                    errores.append(Rechazo(f"{rel}: existe localmente distinto y el recurso está aprobado; requiere 'sobrescritura_autorizada'"))
                    continue
            plan.append((tmp, dest, rel))
        if errores:
            fallar(errores)
        for tmp, dest, rel in plan:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            os.replace(tmp, dest)
            print("BAJADO", rel)
        print(f"Listo: {len(plan)} bajados, {omitidos} omitidos por formato no permitido")
    finally:
        shutil.rmtree(stg, ignore_errors=True)


def listar(carpeta):
    carpeta, _ = validar_carpeta(carpeta)
    remotos, avisos = almacen().listar(carpeta)
    for a in avisos:
        print(a, file=sys.stderr)
    for rel in remotos:
        if rel_segura(rel) and ext_ok(rel):
            print(rel)


def registrar(arg):
    if not rel_segura(arg) or arg.split("/")[0] not in CARPETAS or len(arg.split("/")) < 2:
        raise Rechazo(f"archivo fuera de las carpetas autorizadas o ruta no permitida: {arg!r}")
    p = os.path.join(RAIZ, *arg.split("/"))
    acum = RAIZ
    for parte in arg.split("/"):
        acum = os.path.join(acum, parte)
        if os.path.islink(acum):
            raise Rechazo(f"enlace simbólico no permitido en la ruta: {arg}")
    if not os.path.isfile(p):
        raise Rechazo(f"no es un archivo regular: {arg}")
    if not ext_ok(p):
        raise Rechazo(f"formato no permitido: {arg}")
    m, por_rel = cargar_manifiesto()
    h = sha256(p)
    a = por_rel.get(arg)
    if a:
        if aprobado(a) and a["sha256"] != h and not sobrescritura_ok(a):
            raise Rechazo(f"{arg}: recurso aprobado; cambiar su SHA-256 requiere 'sobrescritura_autorizada'")
        a.update(sha256=h, bytes=os.path.getsize(p))
    else:
        m["assets"].append({"id": re.sub(r"[^a-z0-9]+", "-", os.path.splitext(arg)[0].lower()).strip("-"),
                            "fase": "sin_clasificar", "ruta_local": arg, "ruta_drive": arg, "sha256": h,
                            "bytes": os.path.getsize(p), "estado": "local_pendiente_de_subir",
                            "tipo": "sin_clasificar", "aprobado_por_direccion": False,
                            "sobrescritura_autorizada": False})
    guardar_manifiesto(m)
    print("REGISTRADO", arg, h)


def main(argv):
    if len(argv) != 3 or argv[1] not in ("subir", "bajar", "listar", "registrar"):
        print(__doc__, file=sys.stderr)
        return 1
    try:
        {"subir": subir, "bajar": bajar, "listar": listar, "registrar": registrar}[argv[1]](argv[2])
    except Rechazo as e:
        print("RECHAZADO:", e, file=sys.stderr)
        return e.codigo
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
