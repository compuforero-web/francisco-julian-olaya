# Prototipo de movimiento orgánico — Orden 013

**Estado:** prototipo técnico para evaluación de dirección. **No hay aprobación artística.** Es animación determinista por capas y mallas locales sobre arte estático; **no es animación generativa** ni vídeo sintetizado por un modelo.
Muestra: `muestra_013_720p.mp4` (10,25 s, 246 f = 114 + 48 + 36 + 48, 1280×720, 24 fps, H.264 `yuv420p`, sin audio). `Muestra012` y sus datos se conservan intactos para la comparación.

## 1. Auditoría del movimiento de la muestra 012
| Plano | Qué se movía | Problema |
|---|---|---|
| P07 | Zoom 1,0→1,1 de toda la escena; el niño «respiraba» desplazando la capa entera ±4 px | Los pies y la sombra de contacto flotaban con la respiración; un único bloque rígido; sin paralaje (paneo 0) |
| P09a | Zoom + giro de ±0,4° de toda la cabeza-hombros como bloque | Hombros y sombrero giraban a la vez; todo el plano era una fotografía con zoom |
| P09b | Zoom y desplazamiento de la capa de manos | Sin movimiento propio de mangas; (el torso artificial de 012 se corrige con el encuadre cerrado) |
| P10 | Zoom lento; la vela solo brillaba por un resplandor **global** | La llama estaba pintada y fija; el parpadeo modulaba el brillo de toda la imagen |
Defecto de render descubierto en esta auditoría (**también afectaba a la muestra 012 entregada**): con el renderizador en paralelo (concurrencia por defecto) aparecían fotogramas aislados corruptos (la imagen reducida y repetida en mosaico, o un destello). Con `--concurrency=1` no aparecen. La 013 se renderiza así y se vigila con un detector de saltos de luminancia. Se generó además `muestra_012_reproceso_720p.mp4` (mismo código de la 012, sin fotogramas corruptos) para que la comparación sea justa; el MP4 original de la 012 (SHA-256 `bd018add…fa13`) se conserva sin tocar.

## 2. Qué se implementó (`07-animacion/src/movimiento.ts`, `EscenaE05V13.tsx`)
Todas las funciones son puras de (posición, tiempo): sin `Math.random`, sin estado.
| Plano | Técnica | Amplitud nominal (1080p) |
|---|---|---|
| P07 cuerpo | Malla vertical de 48 tiras con solape de 2 px; cada tira recibe desplazamiento y escala horizontal según la altura. Peso: 0 en los pies (y ≥ 0,93) y 1 en la cabeza. Respiración: hombros suben ≈ 1,6 px, tórax ± 0,65 % de ancho (≈ ±1,7 px por lado); balanceo lateral del tronco ≤ 2,2 px, periodo 5,4 s | Pies y sombra de contacto **fijos**; la sombra es independiente de la respiración |
| P07/P10 llama | **Pieza propia** (`R-E05-llama.png`, alfa por color: borde naranja + núcleo blanco) sobre una mesa en la que la llama se rellenó (`R-E05-L2-sinllama.png`). Escala de alto ±5 %, inclinación ≤ 2,6° con pivote en la mecha, ancho acoplado al alto; ruido suave de banda 2,2–5,6 Hz. **Luz local** (resplandor alrededor de la llama que oscila ±9 %), no un parpadeo global | Llama ±5 px de alto y ±2 px en la punta |
| P09a | Cabeza **rígida** (sombrero, ojos, nariz y fondo no se deforman) con giro ≤ 0,33° alrededor de la base del cuello; una base con respiración de hombros (pecho ±0,7 %); la cabeza se funde sobre la base opaca entre y = 0,58 y 0,68 para evitar costura y doble contorno | Punta del sombrero ≈ ±3,5 px |
| P09b | Encuadre cerrado de manos y mangas (arte a 2600 px, ya no se ve torso ni borde superior); respiración de mangas ±0,22 % de alto y ±0,4 % de ancho. **Dedos quietos**: no se deforman por riesgo de anatomía imposible | ≈ ±1 px |
| Cámara | Deriva de mano de baja frecuencia (≤ 13 px en x, ≤ 4,5 px en y) multiplicada por el paralaje de cada capa: fondo 0,2, mesa 0,5, personaje 0,6–0,7 → **paralaje diferencial** de hasta ≈ 5 px entre fondo y personaje; zoom de 012 sin cambios (mismo encuadre) | |
Las luces, filtros de noche, bordes oscuros, polvo, grano, subtítulos por frases, etiqueta de IA y nota de la muestra son los de 012. Se eliminó el brillo global parpadeante.

## 3. Efectos evaluados y descartados
| Efecto | Resultado | Decisión |
|---|---|---|
| **Parpadeo** (P09a) | Se intentó construir párpados cerrados con dos métodos (tira de piel estirada sobre el ojo; relleno por inpainting con línea de pestañas). Ambos dejan **manchas, bordes irregulares y una línea de pestañas dentada** a 3× (evidencia: `09-auditoria/escenas-reales/ensayo_parpadeo_DESCARTADO.jpg`). Las máscaras de párpados que la orden exige como condición **no se pueden construir de forma coherente** a partir de un único PNG de rostro | **Desactivado.** `derivados_013.py --ensayo-parpadeo` conserva el intento; no entra en el render |
| Movimiento de dedos (P09b) | No se probó la deformación: sin capas separadas por dedo cualquier malla produciría anatomía imposible | Manos quietas; solo mangas |
| Flujo óptico con línea base larga como métrica | El modelo global de zoom no absorbe bien los desplazamientos grandes (residual de fondo 9–17 px que tapaba el movimiento local) | Descartada; se usa el flujo entre fotogramas contiguos |

## 4. Derivados locales (fuera de Git; hashes en `09-auditoria/derivados-013/registro_derivados.json`)
`python3 -I tools/animacion/derivados_013.py --trabajo <PAQ-01/trabajo> --salida <carpeta>` genera `R-E05-L2-sinllama.png` y `R-E05-llama.png` (+ `llama.json`). Los originales y las copias corregidas de la orden 011 no se modifican. La llama de la vela pequeña del estante (en el fondo L1) sigue pintada y fija.

## 5. Comparación 012 vs 013 (`tools/animacion/comparar_muestras.py`)
Flujo óptico denso (Farneback, 640×360) entre fotogramas contiguos; se excluyen los subtítulos y la etiqueta; el modelo global ajusta zoom + traslación y se mide el **residual** (movimiento propio). RMS en px/fotograma a 640×360. 012 = reproceso sin fotogramas corruptos.
| Plano · región | 012 | 013 | Cambio |
|---|---|---|---|
| P07 · llama | 0,084 | 0,188 | ×2,2 |
| P07 · torso | 0,111 | 0,145 | +31 % |
| P09a · cabeza | 0,152 | 0,175 | +15 % |
| P09a · hombros | 0,150 | 0,146 | ≈ 0 |
| P09b · manos | 0,109 | 0,118 | +8 % |
| P10 · llama | 0,145 | 0,160 | +11 % |
| P07 · fondo | 0,112 | 0,128 | +14 % (deriva y paralaje de cámara) |
Datos completos: `09-auditoria/metricas_012_vs_013.json`; mapas de energía de movimiento: `09-auditoria/escenas-reales/mapas_movimiento_012_vs_013.jpg`.
**Lectura honesta:** las cifras son pequeñas y están **cerca del piso de ruido** del flujo (≈ 0,11–0,14 por grano, polvo y luz; el flujo entre contiguos subestima movimientos de ≤ 2 px repartidos en 40 fotogramas). Muestran que el movimiento nuevo es **local y no global** (la llama se duplica, el torso y la cabeza suben) pero no miden naturalidad. Los mapas de energía siguen dominados por el zoom de cámara, igual que en 012.

## 6. Pruebas (`tools/pruebas/ejecutar_pruebas.sh`, sección O; `tools/animacion/verificar_movimiento.mjs`, `verificar_recortes.py`)
Límites de deformación (balanceo, elevación, tórax, giro, inclinación y alto de la llama, luz, cámara), continuidad entre fotogramas, **determinismo** (dos evaluaciones, orden inverso y dos renders completos), anclajes (pies, cuello, pivote de la llama), continuidad entre tiras contiguas (< 0,35 px), duración 114 + 48 + 36 + 48 = 246 f, cobertura del fondo con zoom y cámara, ausencia de recortes con el arte real (personajes dentro del cuadro; P09a sale por abajo y P09b es plano detalle a propósito). Perfil `muestra013` del verificador (720p, 246 f, 24 fps, sin audio) con rechazos de 1080p, audio, 30 fps, 9 s y yuv444p; los perfiles `prueba` y `final` **no se relajan** y rechazan la muestra. Seis pruebas negativas mutan el módulo de movimiento (giro de 3°, pies móviles, ruido con azar, llama brusca, cámara de 40 px, tórax de 3 %) y todas se detectan.

## 7. Techo técnico y alternativas locales
Con **un único PNG por pieza** el movimiento orgánico creíble está limitado a: respiración (1–3 px), balanceo, microgiro rígido, llama y luz local, paralaje y cámara de mano. **No es viable** sin capas nuevas: parpadeo, mirada, boca, cabello y dedos. Alternativas locales sin servicios de pago ni modelos pesados:
1. Pedir a dirección/ChatGPT piezas separadas del rostro: párpados superiores e inferiores abiertos y cerrados, pupilas, mechones de cabello, cada dedo y la manga (generadas y aprobadas por dirección), y montarlas en esta misma malla.
2. Rig 2D por huesos en local (p. ej. Blender 2D/Grease Pencil o un rig propio en Remotion) sobre esas piezas.
3. Más capas de ambiente (humo de la vela, polvo con profundidad, sombras proyectadas del niño sobre la pared con malla inversa).
4. Modelos de vídeo locales (AnimateDiff o similar) quedan fuera de las restricciones (modelos pesados, GPU).
## 8. Reproducir
```bash
python3 -I tools/animacion/derivados_013.py --trabajo <PAQ-01/trabajo> --salida <derivados>
mkdir -p <pub> && cp <PAQ-01/trabajo>/*.png <derivados>/*.png <pub>/
python3 -I tools/storyboard/generar_props_escenas.py
cd 07-animacion && npx remotion render src/index.ts Muestra013 full13.mp4 --concurrency=1 --public-dir=<pub> --codec=h264 --pixel-format=yuv420p --crf=18 --browser-executable=<chromium> --chromium-options="--no-sandbox"
ffmpeg -i full13.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -crf 21 -maxrate 4000k -bufsize 8000k -pix_fmt yuv420p -r 24 -movflags +faststart -an muestra_013_720p.mp4
python3 tools/verificar_render.py --perfil muestra013 muestra_013_720p.mp4
```
