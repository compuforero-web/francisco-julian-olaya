#!/usr/bin/env python3
"""Valida los datos de diseño visual de la Orden 008 y genera los documentos derivados.

Uso:
  python3 -I tools/storyboard/generar_storyboard.py --comprobar   # solo valida (código 0 = correcto)
  python3 -I tools/storyboard/generar_storyboard.py               # valida y escribe los documentos

Entradas:  03-storyboard/datos/{estilo,storyboard_v04_p1,recursos}.json
Salidas:   03-storyboard/STORYBOARD_V04_P1.md, PROMPTS_RECURSOS.md, LISTA_RECURSOS.md, PAQUETE_PRODUCCION_01.md,
           03-storyboard/esquemas/hoja_storyboard.png (esquema de composición, NO es arte final)
No genera imágenes de IA ni usa red.
"""
import argparse, json, math, os, re, sys

RAIZ = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(RAIZ, "03-storyboard", "datos")
SEMILLA_BASE = 8160000
PROHIBIDAS_EN_SUJETO = re.compile(
    r"\b(blood|gore|wound|execution|executed|hanging|gallows|firing squad|torture|corpse|dead body|shot dead|"
    r"olaya|francisco|quijano|portrait of|real person|photorealistic)\b", re.I)


def cargar(nombre):
    with open(os.path.join(D, nombre), encoding="utf-8") as f:
        return json.load(f)


def luminancia(hexcol):
    c = [int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def validar(est, sb, rc, guion=None):
    err = []
    fps, total = sb["fps"], sb["total_fotogramas"]
    cortes = [round(s * fps) for s in sb["cortes_s"]]
    if total != 1440 or fps != 24 or cortes[-1] != total:
        err.append("el montaje debe sumar 1440 fotogramas a 24 fps")
    bloques = {b["id"]: b for b in sb["bloques"]}
    for i, b in enumerate(sb["bloques"]):
        if round(b["inicio_s"] * fps) != cortes[i] or round(b["fin_s"] * fps) != cortes[i + 1]:
            err.append(f"bloque {b['id']} no coincide con los cortes P1")
    planos = sb["planos"]
    prev = 0
    ids_esc = {e["id"] for e in rc["escenarios"]}
    ids_per = {p["id"] for p in rc["personajes"]}
    recs = {r["id"]: r for r in rc["recursos"]}
    for p in planos:
        if p["f0"] != prev:
            err.append(f"{p['id']}: no es contiguo (empieza en {p['f0']}, se esperaba {prev})")
        if p["f1"] <= p["f0"]:
            err.append(f"{p['id']}: duración no positiva")
        prev = p["f1"]
        b = bloques.get(p["bloque"])
        if not b:
            err.append(f"{p['id']}: bloque inexistente"); continue
        i = list(bloques).index(p["bloque"])
        if p["f0"] < cortes[i] or p["f1"] > cortes[i + 1]:
            err.append(f"{p['id']}: sale de su bloque {p['bloque']}")
        if p["escenario"] not in ids_esc:
            err.append(f"{p['id']}: escenario {p['escenario']} inexistente")
        for c in p["personajes"]:
            if c not in ids_per:
                err.append(f"{p['id']}: personaje {c} inexistente")
        if (p["id"] == "P17") == p["etiqueta_ia"]:
            err.append(f"{p['id']}: la etiqueta de IA debe ocultarse solo en la tarjeta final (P17)")
        z0, z1 = p["camara"]["zoom"]
        cam = est["camara"]
        if not (cam["zoom_min"] <= z0 <= z1 <= cam["zoom_max"]):
            err.append(f"{p['id']}: zoom fuera de reglas ({z0}->{z1})")
        pan = p["camara"]["pan_x_pct"]
        if max(abs(pan[0]), abs(pan[1])) > cam["pan_max_pct"]:
            err.append(f"{p['id']}: paneo fuera de reglas")
        delta_px = abs(pan[1] - pan[0]) / 100 * est["ancho_lienzo_px"]
        for rid in p["capas"]:
            r = recs.get(rid)
            if not r:
                err.append(f"{p['id']}: recurso {rid} inexistente"); continue
            if r.get("escenario") and r["escenario"] != p["escenario"]:
                err.append(f"{p['id']}: {rid} pertenece a {r['escenario']}")
            if r.get("personaje") and r["personaje"] not in p["personajes"]:
                err.append(f"{p['id']}: {rid} pertenece a {r['personaje']}, que no figura en el plano")
            if r["borde"]:
                req = est["ancho_lienzo_px"] + 2 * delta_px * r["parallax"]
                if r["cubre_px"] < req:
                    err.append(f"{p['id']}/{rid}: cubre {r['cubre_px']} px, necesita ≥ {req:.0f} para no mostrar bordes")
            if r["cubre_px"] > 0:
                dens = r["ancho"] / r["cubre_px"]
                if dens < z1:
                    err.append(f"{p['id']}/{rid}: densidad {dens:.2f} < zoom {z1} (se vería suave)")
    if prev != total:
        err.append(f"los planos suman {prev} fotogramas, no {total}")
    usados = {rid for p in planos for rid in p["capas"]}
    for r in rc["recursos"]:
        if r["id"] not in usados and not r["id"].endswith("-A"):
            err.append(f"{r['id']}: recurso sin plano que lo use")
        if PROHIBIDAS_EN_SUJETO.search(r["sujeto"]):
            err.append(f"{r['id']}: el sujeto contiene términos prohibidos")
        if re.search(r"(?<!no )\b(text|letters|writing|caption)\b", r["sujeto"], re.I):
            err.append(f"{r['id']}: el sujeto pide texto dentro de la imagen")
    # --- Orden 009: texto literal, identidad, fecha, tarjeta y paquetes ---
    if guion is None:
        err.append("falta 02-guion/GUION_V04.md para comprobar los textos")
    else:
        lineas = [m.group(3).strip() for m in (re.match(r"^(\d\d)[–-](\d\d)\s+(.*)$", l) for l in guion.splitlines()) if m]
        textos = [b["texto"] for b in sb["bloques"] if b["id"] != "b8"]
        if len(lineas) < 8:
            err.append("no se pudieron leer los 8 bloques de GUION_V04.md")
        for b, lin in zip([b for b in sb["bloques"] if b["id"] != "b8"], lineas):
            if b["texto"] != lin:
                err.append(f"{b['id']}: el texto no es literal de GUION_V04.md")
    for p in planos:
        txt = " ".join(str(p.get(k, "")) for k in ("accion", "texto_pantalla"))
        if "Quijano" in txt:
            if "Francisco Julián Olaya" not in txt or "José Antonio" in txt:
                err.append(f"{p['id']}: identidad errónea: el registro con Quijano debe nombrar a «Francisco Julián Olaya» y no a «José Antonio»")
        if re.search(r"discrepan", txt, re.I):
            err.append(f"{p['id']}: «discrepan» sugiere varias fuentes; usar «La fecha exacta sigue en estudio»")
        if p["id"] == "P16" and "La fecha exacta sigue en estudio" not in txt:
            err.append("P16: falta «La fecha exacta sigue en estudio»")
        if "R-C01-B" in p["capas"] and ("R-C01-D" in p["capas"] or "R-C01-E" in p["capas"]):
            err.append(f"{p['id']}: cuerpo completo (R-C01-B) junto con cabeza o manos duplicaría cuerpo y manos")
        if p["id"] == "P15" and "registro realista" not in txt:
            err.append("P15: el rango debe atribuirse al «registro realista»")
    p17 = [p for p in planos if p["id"] == "P17"]
    if not p17 or p17[0]["f1"] - p17[0]["f0"] != 144 or p17[0]["entrada"]["fotogramas"] != 0:
        err.append("P17: la tarjeta debe durar 144 fotogramas (6 s) sin fundido de entrada")
    for paq in rc.get("paquetes", []):
        for rid in paq["recursos"]:
            if rid not in recs:
                err.append(f"{paq['id']}: recurso {rid} inexistente")
        if sorted(paq["orden_de_generacion"]) != sorted(paq["recursos"]):
            err.append(f"{paq['id']}: el orden de generación no coincide con sus recursos")
        for pid in paq["planos_de_prueba"]:
            if pid not in {p["id"] for p in planos}:
                err.append(f"{paq['id']}: plano de prueba {pid} inexistente")
    for par in est["pares_de_contraste"]:
        c = contraste(est["paleta"][par["texto"]], est["paleta"][par["fondo"]])
        if c < par["minimo"]:
            err.append(f"contraste {par['uso']}: {c:.1f} < {par['minimo']}")
    if est["etiqueta_ia"]["tamano_px_1080p"] < 40 or est["etiqueta_ia"]["tamano_px_1080p"] > 48:
        err.append("la etiqueta de IA debe medir 40–48 px a 1080p (orden 012, D-043)")
    return err


def zoom_max_uso(sb, rid):
    z = [p["camara"]["zoom"][1] for p in sb["planos"] if rid in p["capas"]]
    return max(z) if z else 1.0


def ancho_minimo(sb, r):
    """Ancho mínimo aceptable en px: cubre_px × zoom máximo de los planos que lo usan (hojas de referencia: el objetivo)."""
    if r.get("ancho_min"):
        return r["ancho_min"]
    if r["cubre_px"] <= 0:
        return r["ancho"]
    return math.ceil(r["cubre_px"] * zoom_max_uso(sb, r["id"]))


def seg(n, fps=24):
    return f"{n / fps:.2f}".replace(".", ",")


def md_storyboard(est, sb, rc):
    L = ["# Storyboard plano por plano — GUION_V04 con montaje P1 provisional",
         "",
         "> **Generado** por `tools/storyboard/generar_storyboard.py` desde `03-storyboard/datos/storyboard_v04_p1.json` (no editar a mano). **Propuesta de Claude pendiente de aprobación de dirección.** Los esquemas de `03-storyboard/esquemas/` muestran composición y no son arte final. El texto de `GUION_V04.md` no se modifica; los tiempos 44/10/6 son provisionales hasta medir la voz natural (Chatterbox).",
         "",
         f"Total: **{sb['total_fotogramas']} fotogramas** a {sb['fps']} fps = 60 s · 1920×1080 · cortes P1: {', '.join(str(c).replace('.', ',') for c in sb['cortes_s'])} s.",
         "",
         "![Hoja de storyboard (esquema)](esquemas/hoja_storyboard.png)",
         ""]
    bl = {b["id"]: b for b in sb["bloques"]}
    actual = None
    for p in sb["planos"]:
        if p["bloque"] != actual:
            actual = p["bloque"]; b = bl[actual]
            L += [f"## Bloque {actual} · {str(b['inicio_s']).replace('.', ',')}–{str(b['fin_s']).replace('.', ',')} s", "", f"> {b['texto']}", ""]
        dur = p["f1"] - p["f0"]
        cam = p["camara"]
        L += [f"### {p['id']} · fotogramas {p['f0']}–{p['f1']} ({dur} f = {seg(dur)} s) · {p['plano']}",
              "",
              f"| Campo | Detalle |", "|---|---|",
              f"| Escenario / personajes | {p['escenario']} · {', '.join(p['personajes']) or '—'} |",
              f"| Acción | {p['accion']} |",
              f"| Ángulo | {p['angulo']} |",
              f"| Cámara | {cam['movimiento']}; zoom {str(cam['zoom'][0]).replace('.', ',')}→{str(cam['zoom'][1]).replace('.', ',')}; paneo {cam['pan_x_pct'][0]}→{cam['pan_x_pct'][1]} % del ancho |",
              f"| Capas 2.5D | {', '.join(p['capas']) or 'solo código (tipografía)'} |",
              f"| Luz | {p['luz']} |",
              f"| Entrada | {p['entrada']['tipo']}" + (f" ({p['entrada']['fotogramas']} f)" if p['entrada']['fotogramas'] else "") + " |",
              f"| En pantalla | {p['texto_pantalla']} |",
              f"| Etiqueta de IA | {('visible (' + str(est['etiqueta_ia']['tamano_px_1080p']) + ' px, esquina superior)') if p['etiqueta_ia'] else 'oculta'} |",
              f"| Continuidad | {p['continuidad']} |",
              f"| Prudencia histórica | {p['prudencia']} |",
              ""]
    return "\n".join(L) + "\n"


def prompt_completo(est, r):
    return f"{r['sujeto']}, {est['prompt_global']}"


def semillas(rc):
    return {r["id"]: SEMILLA_BASE + i + 1 for i, r in enumerate(rc["recursos"])}


def md_prompts(est, rc):
    sem = semillas(rc)
    L = ["# Prompts de generación de recursos visuales — Orden 008",
         "",
         "> **Generado** por `tools/storyboard/generar_storyboard.py` desde `03-storyboard/datos/recursos.json` y `estilo.json`. **No se ha generado ninguna imagen.** La herramienta de generación está sin decidir: no se contratan servicios, no se usa RunPod y no se instala nada en el servidor de producción. Antes de generar, dirección debe aprobar herramienta, licencia y prompts.",
         "",
         "## Cómo se compone cada prompt (reproducible)",
         "1. `prompt = <sujeto del recurso>, <prompt global>`; el **negativo** es el global (más lo que añada la herramienta).",
         "2. **Semilla** = 8 160 000 + posición del recurso en `recursos.json` (la tabla la lista). Con la misma herramienta, versión, parámetros y semilla debe repetirse el resultado; si la herramienta no es determinista, se registra y se conserva el archivo aprobado (hash en el manifiesto).",
         "3. Tamaño en píxeles: el de la tabla (ancho × alto). Formato PNG 8 bits sRGB; los recursos con alfa se generan sobre fondo plano y se recortan, o se piden con transparencia si la herramienta la admite.",
         "4. **Registro obligatorio por recurso**: herramienta, versión, fecha, parámetros (pasos, guía, muestreador), semilla, licencia de la herramienta, SHA-256, aprobador. Plantilla en `LISTA_RECURSOS.md`.",
         "5. Se generan 4 candidatos por recurso (semilla, +1, +2, +3 como variantes) y dirección elige uno; el elegido se archiva con su semilla real.",
         "",
         "## Prompt global",
         "```", est["prompt_global"], "```", "",
         "## Negativo global", "```", est["negativo_global"], "```", "",
         "## Reglas de prudencia", ""]
    L += [f"- {x}" for x in est["reglas_prudencia"]]
    L += ["", "## Recursos", ""]
    for r in rc["recursos"]:
        L += [f"### {r['id']} · {r['nombre']}",
              f"- Tipo: {r['tipo']} · {r['ancho']}×{r['alto']} px · {'RGBA' if r['alfa'] else 'RGB'} · semilla **{sem[r['id']]}** · profundidad z={r['z']} · paralaje {str(r['parallax']).replace('.', ',')}",
              "- Prompt:", "```", prompt_completo(est, r), "```", ""]
    return "\n".join(L) + "\n"


def md_lista(est, sb, rc):  # noqa
    sem = semillas(rc)
    usos = {}
    for p in sb["planos"]:
        for rid in p["capas"]:
            usos.setdefault(rid, []).append(p["id"])
    L = ["# Lista de recursos visuales — tamaños y criterios de aceptación",
         "",
         "> **Generado** por `tools/storyboard/generar_storyboard.py`. Todos los recursos están en estado `no_generado`. Ruta de destino en Drive tras aprobación: `fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya/` (`04-personajes`, `05-escenarios`).",
         "",
         "## Criterios comunes de aceptación", ""]
    L += [f"{i}. {c}" for i, c in enumerate(rc["criterios_comunes"], 1)]
    L += ["", "## Recursos", "",
          "| ID | Recurso | Tipo | Objetivo (px) | Ancho mínimo aceptable | Alfa | z | Paralaje | Semilla | Planos | Carpeta Drive |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = 0
    for r in rc["recursos"]:
        carpeta = "04-personajes" if r["tipo"] == "personaje" else "05-escenarios"
        L.append(f"| {r['id']} | {r['nombre']} | {r['tipo']} | {r['ancho']}×{r['alto']} | {ancho_minimo(sb, r)} | {'sí' if r['alfa'] else 'no'} | {r['z']} | {str(r['parallax']).replace('.', ',')} | {sem[r['id']]} | {', '.join(usos.get(r['id'], ['referencia']))} | {carpeta} |")
        tot += r["ancho"] * r["alto"] * (4 if r["alfa"] else 3)
    L += ["", f"Total: **{len(rc['recursos'])} recursos**. Estimación **sin comprimir** ≈ {tot / 1e6:.0f} MB (los PNG pesan menos). Todo va a Drive; GitHub solo guarda datos y documentos.", "",
          "## Reglas de tamaño y cobertura (verificadas por el script)",
          "- **Cobertura de bordes:** `cubre_px ≥ 1920 + 2 × recorrido_de_paneo_px × paralaje`. Con el paneo máximo de las reglas (6 %) y paralaje 1,0 serían 1920 + 2 × 115 = 2150 px; las capas cercanas cubren 2304 px.",
          "- **Nitidez:** `ancho_del_archivo / cubre_px ≥ zoom_máximo` de los planos que la usan (≥ 1,2 para los primeros planos).",
          "- **Solo acercamiento:** nunca se aleja la cámara por debajo de 1,00 para no mostrar bordes.",
          "- **Efectos por código (no son imágenes):** bruma, polvo, luz de vela y antorchas, grano, viñeta, fundidos, tipografía de rótulos, subtítulos, etiqueta de IA y tarjeta final.",
          "",
          "## Plantilla de registro por recurso (rellenar al generar)",
          "```json",
          '{"id": "R-E01-L1", "herramienta": "", "version": "", "fecha": "", "parametros": {}, "semilla": 0,',
          ' "licencia_herramienta": "", "sha256": "", "aprobado_por_direccion": false, "observaciones": ""}',
          "```", ""]
    return "\n".join(L) + "\n"


def md_paquete(est, sb, rc):
    paq = rc["paquetes"][0]
    sem = semillas(rc)
    recs = {r["id"]: r for r in rc["recursos"]}
    L = [f"# {paq['id']} — {paq['nombre']}", "",
         "> **Generado** por `tools/storyboard/generar_storyboard.py` desde `03-storyboard/datos/recursos.json`. **ChatGPT (dirección) genera y aprueba el arte;** Claude solo prepara especificaciones, instrucciones de integración y la verificación técnica. No se contrata ningún servicio, no se usa RunPod y no se instala nada en el servidor. Las 131 pruebas del repositorio verifican datos y scripts: **no equivalen a una verificación artística**.", "",
         "## 1. Alcance",
         f"Siete recursos: la hoja de modelo y las tres piezas 2.5D del protagonista **C01** (niño de 12 años, recreación interpretativa) y las tres capas del escenario **E05** (interior humilde con umbral y vela). Planos de prueba: {', '.join(paq['planos_de_prueba'])}.", "",
         "Criterios provisionales aprobados por dirección (Orden 009): paleta (`estilo.json`), esquema de capas y etiqueta de recreación con IA. El rostro es **interpretativo**: se permiten rasgos parciales y expresivos (boca firme, un ojo con luz), **nunca** presentados como retrato auténtico. La noche, la vivienda y el vestuario son **ambientación interpretativa**, no hechos documentados.", "",
         "## 2. Orden de generación y dependencias",
         "1. `R-C01-A` hoja de modelo → **aprobación de dirección** (fija rasgos, vestuario y proporciones).",
         "2. `R-E05-L1`, `R-E05-L2`, `R-E05-L3` (fondo, mesa y marco), con la luz de la vela a la derecha.",
         "3. `R-C01-B`, `R-C01-D`, `R-C01-E` **usando la hoja aprobada como imagen de referencia** y la misma luz de E05.",
         "4. Verificación técnica y previsualización (§6), y aprobación final.", "",
         "## 3. Recursos, dimensiones y alfa",
         "| ID | Recurso | Objetivo (px) | Ancho mínimo aceptable | Alfa | Archivo | Carpeta Drive |", "|---|---|---|---|---|---|---|"]
    for rid in paq["orden_de_generacion"]:
        r = recs[rid]
        carpeta = "04-personajes" if r["tipo"] == "personaje" else "05-escenarios"
        L.append(f"| {rid} | {r['nombre']} | {r['ancho']}×{r['alto']} | {ancho_minimo(sb, r)} | {'RGBA' if r['alfa'] else 'RGB opaco'} | `{rid}.png` | {carpeta} |")
    L += ["",
          "Reglas: PNG 8 bits sRGB; misma relación de aspecto que el objetivo (±1 %); si la herramienta entrega menos píxeles, se puede **ampliar con una herramienta gratuita y local** (registrándolo) siempre que el ancho final llegue al mínimo. Alfa real preferido; si la herramienta no lo ofrece, generar sobre **fondo plano `#FF00FF`** sin ese color en el sujeto y recortar. Bordes sin halo.", "",
          "## 4. Prompts",
          "Composición: `prompt = <sujeto>, <prompt global>`. Con herramientas sin campo de negativo, añadir al final «Avoid: » + el negativo global. La semilla solo aplica si la herramienta la admite; si no, se registra «no disponible» y se conserva el archivo aprobado con su hash.", "",
          "**Prompt global**", "```", est["prompt_global"], "```", "**Negativo global**", "```", est["negativo_global"], "```", ""]
    for rid in paq["orden_de_generacion"]:
        r = recs[rid]
        L += [f"### {rid} · {r['nombre']}", f"Tamaño objetivo {r['ancho']}×{r['alto']} · {'RGBA' if r['alfa'] else 'RGB opaco'} · semilla {sem[rid]}", "```", prompt_completo(est, r), "```", ""]
    L += ["## 5. Integración 2.5D (Remotion, más adelante)",
          "Orden de apilado (de lejos a cerca) y movimiento por plano. El desplazamiento de cada capa es `recorrido de cámara × paralaje`; solo zoom de acercamiento.", "",
          "| Plano | Capas (lejos → cerca) | Zoom | Paneo (% ancho) |", "|---|---|---|---|"]
    planos = {p["id"]: p for p in sb["planos"]}
    for pid in paq["planos_de_prueba"]:
        p = planos[pid]
        capas = sorted((recs[c] for c in p["capas"]), key=lambda r: -r["z"])
        L.append(f"| {pid} | " + " → ".join(f"{r['id']} (z {r['z']}, paralaje {str(r['parallax']).replace('.', ',')})" for r in capas) + f" | {p['camara']['zoom'][0]}→{p['camara']['zoom'][1]} | {p['camara']['pan_x_pct'][0]}→{p['camara']['pan_x_pct'][1]} |")
    L += ["", "Anclaje (centro de la pieza sobre el lienzo de 1920×1080, en % ancho/alto) y tamaño de colocación (`cubre_px`):", "", "| Recurso | Anclaje | Ancho sobre el lienzo (px) |", "|---|---|---|"]
    for rid in paq["orden_de_generacion"]:
        r = recs[rid]
        if r["cubre_px"] > 0:
            a = r.get("anclaje_pct", [50, 50])
            L.append(f"| {rid} | {a[0]} %, {a[1]} % | {r['cubre_px']} |")
    L += ["",
          "Reglas de integración:",
          "- Las capas viven en Drive (`fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya`), no en GitHub; se descargan con `tools/drive.sh bajar` y se referencian por `staticFile` en la composición.",
          "- Efectos por código, no en las imágenes: vela y parpadeo, bruma, polvo, grano, viñeta, etiqueta de IA (44 px, esquina superior derecha), rótulos y subtítulos.",
          "- Animación de C01: respiración ≤ 6 px, leve giro de cabeza y paralaje; sin sincronía labial. Cabeza (D), cuerpo (B) y manos (E) se mueven por separado; el punto de unión de cabeza y cuerpo debe quedar tapado por el cuello de la ruana.",
          "- Continuidad: vela a la derecha, misma puerta y mismo vestuario que la hoja aprobada.", "",
          "## 6. Verificación técnica y previsualización",
          "Colocar los PNG como `<ID>.png` en una carpeta local (por ejemplo `entrega/PAQ-01/`) y ejecutar:",
          "```bash", f"python3 -I tools/storyboard/verificar_paquete.py --paquete {paq['id']} --carpeta entrega/PAQ-01 --registro entrega/PAQ-01/registro.json", "```",
          "Comprueba existencia, formato, dimensiones, alfa, recorte limpio y SHA-256, y escribe el registro. Previsualización de un plano (inicio y fin del movimiento de cámara) para revisión de dirección:",
          "```bash", f"python3 -I tools/storyboard/verificar_paquete.py --paquete {paq['id']} --carpeta entrega/PAQ-01 --previsualizar P07 --salida entrega/PAQ-01/previa_P07.png", "```",
          "La previsualización es una **comprobación de montaje**, no el render final; no sustituye la aprobación artística.", "",
          "## 7. Criterios de aceptación",
          "### Técnicos (automáticos)",
          "1. Existe `<ID>.png`, PNG válido de 8 bits.",
          "2. Dimensiones iguales al objetivo, o misma relación de aspecto (±1 %) con ancho ≥ mínimo aceptable.",
          "3. Recursos con alfa: canal alfa real, ≥ 20 % de píxeles transparentes y ≤ 25 % de semitransparentes entre los no transparentes (sin halos); las piezas de personaje tienen las esquinas transparentes.",
          "4. Recursos opacos: sin píxeles transparentes.",
          "5. SHA-256 registrado; archivos ≤ 50 MB.", "",
          "### Artísticos (los decide dirección)",
          "1. Rostro interpretativo: rasgos parciales y expresivos permitidos, sin aspecto de retrato auténtico ni parecido con una persona real.",
          "2. Vestuario y proporciones idénticos a la hoja aprobada en B, D y E; la luz de vela cae del mismo lado que en E05.",
          "3. Sin texto, letras, marcas, símbolos heráldicos, armas, sangre ni anacronismos.",
          "4. Paleta dentro de `estilo.json` (criterio provisional).",
          "5. E05: sin personas; la vivienda es genérica y humilde, sin afirmar que sea la casa real; mesa y marco recortan limpio sobre el fondo.",
          "6. Previsualización de P07, P09 y P10 sin bordes visibles ni cortes bruscos de luz.",
          "7. Registro de herramienta, versión, fecha, parámetros, licencia y aprobador completo; aprobación expresa antes de subir a Drive con `aprobado_por_direccion` en el manifiesto.", "",
          "## 8. Registro por recurso",
          "```json", '{"id": "R-C01-A", "herramienta": "", "version": "", "fecha": "", "parametros": {}, "semilla": null,',
          ' "licencia_herramienta": "", "ampliacion": "", "sha256": "", "aprobado_por_direccion": false, "observaciones": ""}', "```", ""]
    return "\n".join(L) + "\n"


def hoja(est, sb, ruta):
    from PIL import Image, ImageDraw, ImageFont
    P = est["paleta"]
    f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
    fb = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
    W, H, cols, M = 480, 270, 3, 16
    n = len(sb["planos"]); filas = math.ceil(n / cols)
    hoja_img = Image.new("RGB", (cols * (W + M) + M, 60 + filas * (H + 74 + M) + M), P["negro_calido"])
    d0 = ImageDraw.Draw(hoja_img)
    d0.text((M, 14), "STORYBOARD V04 · P1 — ESQUEMA DE COMPOSICIÓN (no es arte final · sin imágenes de IA)", font=fb(18), fill=P["blanco_calido"])
    for i, p in enumerate(sb["planos"]):
        x = M + (i % cols) * (W + M); y = 60 + (i // cols) * (H + 74 + M)
        im = Image.new("RGB", (W, H), P["azul_noche"]); d = ImageDraw.Draw(im)
        c = p["composicion"]
        def cielo(a, b):
            for yy in range(H):
                t = yy / H
                col = tuple(int(int(a[k:k + 2], 16) * (1 - t) + int(b[k:k + 2], 16) * t) for k in (1, 3, 5))
                d.line([(0, yy), (W, yy)], fill=col)
        if c == "paisaje":
            cielo(P["azul_bruma"], P["papel_viejo"])
            d.polygon([(0, 150), (110, 90), (220, 140), (330, 80), (480, 150), (480, 270), (0, 270)], fill=P["azul_bruma"])
            d.polygon([(0, 200), (160, 140), (330, 190), (480, 150), (480, 270), (0, 270)], fill=P["verde_monte"])
            for k in range(5): d.rectangle([300 + k * 14, 165 + (k % 2) * 4, 308 + k * 14, 172 + (k % 2) * 4], fill=P["rojo_teja"])
        elif c in ("plaza", "plaza_hoy"):
            cielo(P["azul_bruma"] if c == "plaza" else P["luz_de_vela"], P["papel_viejo"])
            for k in range(6): d.rectangle([k * 82, 110 + (k % 3) * 12, k * 82 + 74, 190], fill=P["papel_viejo"] if k % 2 else P["tierra_ocre"])
            d.rectangle([0, 190, W, H], fill=P["gris_humo"] if c == "plaza" else P["tierra_ocre"])
            if c == "plaza_hoy":
                for k, xx in enumerate((90, 200, 330)):
                    d.ellipse([xx, 205, xx + 10, 217], fill=P["negro_calido"]); d.rectangle([xx + 1, 217, xx + 9, 245], fill=P["negro_calido"])
                for xx in (40, 400): d.ellipse([xx, 90, xx + 60, 160], fill=P["verde_monte"])
        elif c == "camino":
            cielo(P["luz_de_vela"], P["azul_noche"])
            d.polygon([(0, 170), (150, 120), (330, 160), (480, 130), (480, 270), (0, 270)], fill=P["verde_monte"])
            d.polygon([(200, 270), (260, 270), (290, 150), (270, 150)], fill=P["tierra_ocre"])
            for k in range(3): d.polygon([(300 + k * 18, 150), (306 + k * 18, 138), (312 + k * 18, 150)], fill=P["negro_calido"])
        elif c == "siluetas":
            d.rectangle([0, 0, W, H], fill=P["azul_noche"]); d.rectangle([0, 190, W, H], fill=P["negro_calido"])
            d.rectangle([300, 50, 400, 190], fill=P["sepia_oscuro"])
            for xx in (80, 150, 220):
                d.ellipse([xx, 100, xx + 26, 126], fill=P["negro_calido"]); d.rectangle([xx - 4, 126, xx + 30, 200], fill=P["negro_calido"])
            for xx in (60, 250): d.ellipse([xx - 20, 60, xx + 20, 100], fill=P["luz_de_vela"])
        elif c == "umbral":
            d.rectangle([0, 0, W, H], fill=P["azul_noche"]); d.rectangle([40, 30, 130, H], fill=P["sepia_oscuro"])
            d.ellipse([330, 110, 400, 180], fill=P["luz_de_vela"]); d.rectangle([358, 150, 372, 215], fill=P["tierra_ocre"])
            if "C02" in p["personajes"]:
                d.ellipse([200, 70, 232, 102], fill=P["negro_calido"]); d.polygon([(180, 108), (252, 108), (262, 270), (170, 270)], fill=P["negro_calido"])
        elif c == "nino":
            d.rectangle([0, 0, W, H], fill=P["azul_noche"]); d.ellipse([360, 40, 460, 140], fill=P["luz_de_vela"])
            d.ellipse([190, 70, 240, 120], fill=P["negro_calido"]); d.polygon([(165, 128), (265, 128), (280, 270), (150, 270)], fill=P["sepia_oscuro"])
            d.polygon([(175, 80), (255, 80), (215, 52)], fill=P["tierra_ocre"])
        elif c in ("documento", "titulo"):
            d.rectangle([0, 0, W, H], fill=P["sepia_oscuro"]); d.rectangle([70, 20, 410, 250], fill=P["papel_viejo"])
            for k in range(9): d.line([(95, 50 + k * 22), (385, 50 + k * 22)], fill=P["tierra_ocre"], width=2)
            if c == "titulo": d.rectangle([110, 120, 370, 150], fill=P["sepia_oscuro"])
            if "C04" in p["personajes"]: d.polygon([(330, 230), (420, 150), (440, 170), (360, 250)], fill=P["gris_humo"])
        elif c == "tarjeta":
            d.rectangle([0, 0, W, H], fill=P["negro_calido"])
            for k, yy in enumerate((50, 90, 120, 150, 180)): d.rectangle([120, yy, 360 - (k % 2) * 40, yy + 12 + (14 if k == 4 else 0)], fill=P["blanco_calido"])
        hoja_img.paste(im, (x, y))
        d0.rectangle([x - 1, y - 1, x + W, y + H], outline=P["tierra_ocre"])
        d0.text((x + 6, y + 6), p["id"], font=fb(20), fill=P["blanco_calido"] if c not in ("documento", "titulo") else P["negro_calido"])
        if p["etiqueta_ia"]: d0.text((x + W - 62, y + H - 20), "IA 44px", font=f(11), fill=P["blanco_calido"])
        cam = p["camara"]
        d0.text((x, y + H + 4), f"f{p['f0']}–{p['f1']} · {p['plano']}", font=fb(13), fill=P["blanco_calido"])
        d0.text((x, y + H + 24), f"{cam['movimiento'][:46]}", font=f(12), fill=P["papel_viejo"])
        d0.text((x, y + H + 42), f"zoom {cam['zoom'][0]}→{cam['zoom'][1]} · pan {cam['pan_x_pct'][0]}→{cam['pan_x_pct'][1]} %", font=f(12), fill=P["papel_viejo"])
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    hoja_img.save(ruta, optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--comprobar", action="store_true")
    a = ap.parse_args()
    est, sb, rc = cargar("estilo.json"), cargar("storyboard_v04_p1.json"), cargar("recursos.json")
    gpath = os.path.join(RAIZ, "02-guion", "GUION_V04.md")
    guion = open(gpath, encoding="utf-8").read() if os.path.exists(gpath) else None
    err = validar(est, sb, rc, guion)
    if err:
        print("ERRORES:"); [print(" -", e) for e in err]; return 1
    print(f"OK: {len(sb['planos'])} planos, {sb['total_fotogramas']} fotogramas, {len(rc['recursos'])} recursos, contrastes ≥ 7:1")
    if a.comprobar: return 0
    sbdir = os.path.join(RAIZ, "03-storyboard")
    for nombre, txt in (("STORYBOARD_V04_P1.md", md_storyboard(est, sb, rc)), ("PROMPTS_RECURSOS.md", md_prompts(est, rc)), ("LISTA_RECURSOS.md", md_lista(est, sb, rc)), ("PAQUETE_PRODUCCION_01.md", md_paquete(est, sb, rc))):
        with open(os.path.join(sbdir, nombre), "w", encoding="utf-8") as f: f.write(txt)
    hoja(est, sb, os.path.join(sbdir, "esquemas", "hoja_storyboard.png"))
    print("Documentos y esquema escritos en 03-storyboard/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
