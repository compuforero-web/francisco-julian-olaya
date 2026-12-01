# Animatic provisional del guion V04 — Orden 007

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Estado:** provisional, para que el director vea los tiempos. **No hay recursos históricos finales, personajes ni escenarios definitivos**: solo tarjetas y formas geométricas, claramente rotuladas como marcadores de posición.

## 1. Qué se entrega
| Archivo | Contenido |
|---|---|
| `08-render/animatic-v04-literal-provisional.mp4` | **Cortes literales de V04** (46 s historia · 8 s epílogo · 6 s tarjeta) con la voz en cadena natural: muestra dónde V04 no cabe |
| `08-render/animatic-v04-ajustado-provisional.mp4` | Misma voz y mismos textos con la **propuesta P1** de cortes (44 / 10 / 6): no es V04, es una opción |
| `09-auditoria/animatic/` | Hojas de contacto (8 fotogramas por variante) y los fotogramas con aviso de desborde |
| `09-auditoria/verificacion_animatic_literal.txt`, `…_ajustado.txt` | Verificación con **`tools/verificar_render.sh --perfil final`**: APROBADO, 14 comprobaciones OK en cada una |
Los MP4 **no se versionan** (`.gitignore`); están registrados en `MANIFIESTO_ASSETS.json` como `local_temporal_no_subido` y se entregan como descarga. Cada uno cumple el perfil final: H.264 `yuv420p`, 1920×1080, 24 fps constantes, 1440 fotogramas, 60,000 s, AAC 48 kHz estéreo, sin errores de decodificación.

## 2. Qué muestra cada bloque
| Bloque | Visual (marcador de posición) |
|---|---|
| b1 Gancho | Luna y colinas en formas |
| b2 Contexto 1816 | Colinas en capas |
| b3 Padre e hijo | Dos cápsulas abstractas (no son personajes) |
| b4 La búsqueda | Haz de luz sobre colinas, sin violencia |
| b5 El registro | Hoja con líneas y rótulo «MARCADOR DE POSICIÓN · facsímil BHA 222, p. 465 (reproducción de 1932 de un impreso de 1816)»: **no reproduce el documento** |
| b6 Memoria hoy | Plaza simbólica en formas |
| b7 Epílogo | Dos tarjetas: «El registro realista lo presenta como teniente» / «En discusión: trayectoria militar, fecha exacta de la muerte» (solo repiten V04) |
| b8 Tarjeta final | Crédito **«Una producción de GLOBALT EU»** y «FUENTES HISTÓRICAS» abreviadas como en V04 |
Siempre visibles: subtítulo con el texto de la locución, sincronizado con la **voz real**; etiqueta discreta «Recreación histórica con apoyo de IA» (bloques 1–7); y un **HUD de trabajo** (variante, bloque, tiempo) que se elimina en la entrega final. En la variante literal, una banda amarilla «AVISO» marca cada desajuste.

## 3. Tiempos de voz (síntesis provisional a 150 ppm)
| Bloque | Literal: hueco → voz | Ajustado P1: hueco → voz |
|---|---|---|
| b1 | 0–5 → 0,00–4,56 | 0–5 → 0,00–4,56 |
| b2 | 5–13 → 5,00–**14,19** (+1,2 s) | 5–14,75 → 5,00–14,19 |
| b3 | 13–22 → **14,49**–21,37 (llega 1,5 s tarde) | 14,75–22,5 → 14,75–21,63 |
| b4 | 22–32 → 22,00–29,60 | 22,5–30,75 → 22,50–30,10 |
| b5 | 32–42 → 32,00–40,63 | 30,75–40,25 → 30,75–39,38 |
| b6 | 42–46 → 42,00–44,80 | 40,25–44 → 40,25–43,05 |
| b7 | 46–54 → 46,00–**55,50** (+1,5 s sobre la tarjeta) | 44–54 → 44,00–53,50 |
| Avisos | **3** | **0** |
Regla de voz: cada bloque empieza en su hueco salvo que la voz anterior siga sonando; entonces espera 0,3 s. Así el animatic **muestra** los desbordes. Detalle y opciones: `02-guion/EVALUACION_TIEMPOS_V04.md`.

## 4. Tarjeta final y etiqueta (legibilidad)
- Tarjeta V04: 23 palabras (antes 27). Tamaños de la variante A de la Orden 006: crédito 84 px, fuentes 58 px. En un celular vertical de 390 px CSS el texto de fuentes queda en ≈11,8 px y el crédito en ≈17 px (límite de lectura cómoda ≈11–12 px, regla de memoria, no verificada). Lectura de referencia: 23 palabras ≈ 5,8 s a 238 ppm y 7,7 s a 180 ppm. **Falta inspección en celulares reales** (dirección ya aprobó el criterio).
- **Etiqueta de IA a 30 px:** ≈6,1 px CSS en celular vertical (ilegible) y ≈10,8 px en horizontal. Es «discreta» por diseño; si debe leerse en vertical conviene ≥ 40 px (≈8 px) o repetirla en la descripción. **Decisión pendiente:** también se puede mostrar sobre la tarjeta final (hay espacio libre); ahora se oculta ahí.
- Tipografía provisional DejaVu Sans.

## 5. Cómo regenerarlo
```bash
cd tools/locucion && npm install
node sintetizar.js --segmentos ../../06-audio/segmentos_locucion_v04.json --salida /ruta/tmp/v150 --velocidad 150 --grupo principal,epilogo
```
```bash
python3 -I tools/animatic/preparar_animatic.py --guion 07-animacion/src/datos/guion_v04.json --wavs /ruta/tmp/v150 --variante literal --props 07-animacion/src/datos/animatic_v04_literal.props.json --audio /ruta/tmp/audio_literal.wav
```
```bash
cd 07-animacion && npm ci && npx remotion render src/index.ts AnimaticV04 /ruta/tmp/video_literal.mp4 --props=src/datos/animatic_v04_literal.props.json --codec=h264 --crf=20 --pixel-format=yuv420p
```
```bash
ffmpeg -i /ruta/tmp/video_literal.mp4 -i /ruta/tmp/audio_literal.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 48000 -ac 2 -movflags +faststart -t 60 salida.mp4
```
Para la variante ajustada: `--variante ajustado --ajuste 07-animacion/src/datos/ajuste_P1.json`. En contenedores sin Chromium propio añadir `--browser-executable=<ruta> --chromium-options="--no-sandbox"`. Cada render tarda ≈2 min en 4 núcleos.

## 6. Límites
La voz es robótica (eSpeak) y sirve para temporizar, no para valorar la locución. No puedo escuchar el audio: verifiqué tiempos, no pronunciación. Las formas no sustituyen ningún diseño; no se generaron personajes ni escenarios.
