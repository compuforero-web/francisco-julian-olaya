# Integración del PAQ-01 y escenas P07, P09 y P10 — Orden 010

**Actualización (Orden 011):** el ZIP real **sí se obtuvo** por fragmentos con el conector autorizado, se verificó y se integró; el resultado real, los defectos y los ajustes están en `03-storyboard/INTEGRACION_PAQ01_REAL.md`. Las §1 y §5 describen la situación y las pruebas sintéticas de la Orden 010 y se conservan como historial. El PAQ-01 es un **candidato técnico, no arte final**.

## 1. Impedimento de acceso a Google Drive
| Dato | Valor |
|---|---|
| Paquete | `GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya/PAQ-01_integracion.zip`, ID `1zqqbAwA24rkl1uQrpX9V2YK9_jVa_uUr`, 37 345 304 bytes |
| SHA-256 esperado | `df168b0a1a036b46def90441bb6c4284056921be150060b5033bf0ffb9a8a4dd` |
| Intento | Una sola petición HTTPS al enlace de descarga de Drive desde esta sesión |
| Resultado | El proxy de salida respondió **403** («CONNECT tunnel failed»): el host no está permitido para esta sesión |
| Otros medios | `rclone` **no está instalado** y no hay remoto `fjo-drive` configurado aquí; el remoto `drive.file` además podría no ver archivos subidos por otro cliente OAuth (Orden 010) |
| Qué **no** hice | No eludí la política de red, no pedí tokens ni credenciales, no amplié permisos, no alteré remotos, no instalé nada en el servidor |
**Qué desbloquearía el trabajo con arte real** (decisión de dirección, sin que yo toque nada): (a) que el productor ejecute el procedimiento de §2 en su equipo con el ZIP descargado, o (b) que el entorno de esta sesión permita el host de Drive o reciba el ZIP por un medio autorizado.

## 2. Procedimiento local reproducible (en el equipo que tenga el ZIP)
Requisitos: Python 3 con Pillow, Node y `npm ci` en `07-animacion`, una carpeta **fuera del repositorio**.
```bash
python3 -I tools/paquete/integrar_paq01.py --zip /ruta/PAQ-01_integracion.zip --destino /ruta/fuera-de-git --corregir-bordes
```
El script: (1) comprueba tamaño y SHA-256 del ZIP contra la orden y **se detiene si no coinciden**; (2) extrae de forma segura (solo los siete PNG, `registro.json` y `LEEME`; rechaza rutas con `..`, absolutas, enlaces, archivos inesperados o más de 400 MB); (3) compara los hashes con `registro.json`; (4) diagnostica bordes y pies; (5) con `--corregir-bordes` crea copias corregidas en `trabajo/` **sin alterar `original/`** y registra hashes viejo y nuevo en `correcciones.json`; (6) ejecuta la verificación técnica sobre `trabajo/` y escribe `registro_integracion.json`.
Después, comprobar la composición de cada escena (solapamientos) y generar la previsualización:
```bash
python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta /ruta/fuera-de-git/PAQ-01/trabajo --analizar P07
python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta /ruta/fuera-de-git/PAQ-01/trabajo --previsualizar P07 --salida /ruta/previa_P07.png
```
Repetir con `P09` y `P10`. Render de cada escena (el arte llega por `--public-dir`, no por Git):
```bash
cd 07-animacion && npx remotion render src/index.ts EscenaP07 /ruta/P07.mp4 --public-dir=/ruta/fuera-de-git/PAQ-01/trabajo --codec=h264 --pixel-format=yuv420p
```
(en contenedores sin Chromium propio, añadir `--browser-executable=<ruta> --chromium-options="--no-sandbox"`). Repetir con `EscenaP09` y `EscenaP10`.

## 3. Qué revisa el procedimiento y qué no
| Comprobación | Dónde | Naturaleza |
|---|---|---|
| Hash del ZIP, extracción segura, hashes del registro | `integrar_paq01.py` | Automática |
| Formato, dimensiones, alfa, halos, esquinas de personajes | `verificar_paquete.py` | Automática |
| **R-C01-D, alfa 45 en la esquina inferior izquierda** | `integrar_paq01.py` | Se detecta como aviso y falla la verificación; `--corregir-bordes` la fija a 0 en `trabajo/` y registra el hash nuevo; el original no se toca |
| **Pies del recorte de R-C01-B** | `integrar_paq01.py` | Aviso si los pies tocan el borde inferior o la base se ensancha de forma anómala (residuo de GrabCut). **La revisión visual de los pies es de dirección** |
| **Superposición marco / mesa / cuerpo / manos** | `verificar_paquete.py --analizar` | Fracción de cada pieza de C01 tapada por capas más cercanas; aviso si supera 20 %. Es una medida de montaje, no un juicio artístico |
| No duplicar cuerpos ni manos | `generar_storyboard.py` y `generar_props_escenas.py` | P07 usa el cuerpo (B); P09 usa cabeza (D) y manos (E); ningún plano mezcla B con D o E |
| Identidad (misma hoja de modelo, vestuario, vela) | — | **Solo dirección** |

## 4. Escenas y movimiento 2.5D (`07-animacion/src/EscenaE05.tsx`)
Datos derivados del storyboard por `tools/storyboard/generar_props_escenas.py` → `07-animacion/src/datos/escenas_e05.props.json`.
| Escena | Fotogramas | Capas (lejos → cerca) | Cámara (zoom · paneo % ancho) | Notas |
|---|---|---|---|---|
| `EscenaP07` | 114 (4,75 s) | L1 fondo · L2 mesa · C01-B cuerpo · L3 marco | 1,00→1,20 · 0→0 | Fundido de entrada 12 f; acercamiento lento |
| `EscenaP09` | 84 (3,5 s) | L1 fondo · C01-D cabeza · C01-E manos · L3 marco | 1,05→1,20 · 0→0 | Corte seco; la mesa (L2) no está en el storyboard de este plano |
| `EscenaP10` | 48 (2 s) | L1 fondo · L2 mesa · L3 marco | 1,00→1,08 · 0→2 | Habitación vacía; rótulo «según ese relato · D. Arias Argáez, 1934»; sin personaje |
Movimiento: zoom solo de acercamiento y `easeInOutSine`; cada capa se desplaza `recorrido × paralaje` (fondo 0,2 → primer plano 1,0). Respiración de C01 de ≤ 4 px y giro de cabeza de ≤ 0,4°; sin sincronía labial. **Efectos por código:** resplandor y parpadeo de la vela (posición estimada a la derecha: **ajustar con el arte real** en `VELA` de `generar_props_escenas.py`), polvo determinista, viñeta, grano leve y fundido. **Rótulos:** subtítulo con el texto de V04 (bloque b3 en P07 y b4 en P09 y P10; **la sincronía con la voz real está pendiente**) y la etiqueta «Recreación histórica con apoyo de IA» a 60 px en el margen seguro inferior derecho. Crédito «Una producción de GLOBALT EU» solo en la tarjeta final (P17), no en estas escenas.

## 5. Qué se hizo con material sintético
`tools/paquete/crear_sinteticos.py` genera siete PNG de formas planas con el aviso «SINTÉTICO». Con ellos se comprobó que la composición compila (`tsc`), renderiza y respeta capas, paneo y zoom (renders de baja resolución en `09-auditoria/pruebas-orden010.txt` y hojas de contacto), y que los scripts de integración rechazan hash erróneo, rutas peligrosas, archivos inesperados y destinos dentro de Git, y corrigen el alfa de borde sin tocar el original. **Estos resultados no demuestran nada sobre el arte real.**

## 6. Pendientes
1. Obtener el ZIP real (§1) y ejecutar §2; confirmar el SHA-256 de la orden.
2. Revisión visual de dirección: pies de C01-B, identidad, mesa/marco/manos, posición de la vela, anclajes y tamaños (`recursos.json`: `anclaje_pct`, `cubre_px`).
3. Si hay correcciones de borde, registrar el hash corregido en el manifiesto y subir a Drive solo con aprobación.
4. Sincronizar subtítulos con la locución real cuando exista.
