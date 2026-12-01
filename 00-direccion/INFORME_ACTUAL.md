# Informe — Orden 013: prototipo de movimiento orgánico

**Fecha:** 2026-12-01 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `0c28421d4d567a5adf376f157f1febe311047794`
Detalle técnico completo: `03-storyboard/MOVIMIENTO_ORGANICO_013.md`. **No declaro aprobación artística.** Es animación determinista por capas y mallas locales sobre arte estático, **no animación generativa**.

## Resumen
- **Muestra 013** entregada como adjunto (`SendUserFile`): `muestra_013_720p.mp4`, 10,25 s, 246 f (114+48+36+48), 1280×720, 24 fps, H.264 `yuv420p`, sin audio, **2 160 191 bytes (2,1 MB)**, SHA-256 `88d205103106566df6a813beaa919d7f0a03eb0daffb4d5b53f522a45eb96c75`. Aprobada por el perfil nuevo `muestra013`; decodifica sin errores. **No está en Git.**
- **Movimiento local implementado:** cuerpo de P07 por malla de 48 tiras (pies y sombra fijos); cabeza rígida con microgiro ≤ 0,33° sobre base de hombros con respiración (P09a); encuadre cerrado de manos y mangas con respiración de mangas, dedos quietos (P09b); **llama de la vela como pieza separada** con luz local oscilante (P07 y P10); cámara de mano con paralaje diferencial.
- **Desactivado y explicado:** el **parpadeo** (los dos métodos de párpados dan manchas y línea de pestañas dentada; evidencia en `ensayo_parpadeo_DESCARTADO.jpg`) y cualquier deformación de dedos.
- **Defecto de render encontrado, también presente en la muestra 012 entregada:** con el renderizador en paralelo aparecían fotogramas corruptos aislados (imagen en mosaico o destello). Se corrige con `--concurrency=1`; se generó `muestra_012_reproceso_720p.mp4` (mismo código de 012, SHA-256 `4a189edf0355b1b96f6b64bf4266c97366d3ec405accbe24694ea6e324a53621`) para comparar de forma justa. **El MP4 original de la 012 (SHA-256 `bd018add1231abfbca031686d52aad831b8e72b1279979bc57e1f0f9d549fa13`) y todo su código se conservan sin cambios.** Lamento no haberlo detectado en la orden 012.
- **Pruebas:** 178 pasaron, 0 fallaron (162 anteriores + 16 nuevas; `09-auditoria/pruebas-orden013.txt`). Dos renders completos de 013 dan los mismos 246 fotogramas decodificados (determinismo).

## Qué se pidió y qué se hizo
| Punto de la orden | Resultado |
|---|---|
| 1. P07 respiración localizada, peso mínimo, sombra estable, paralaje, cámara suave | Hecho. Tórax ±0,65 %, hombros ≈ 1,6 px, balanceo ≤ 2,2 px; pies inmóviles; deriva de cámara ≤ 13 px × paralaje (0,2 fondo, 0,5 mesa, 0,6 niño) |
| 1. P09a parpadeo, microgiro, respiración | **Microgiro y respiración hechos; parpadeo descartado** (máscaras de párpados incoherentes) |
| 1. P09b torso artificial, manos | Encuadre cerrado: ya no hay torso ni borde superior; solo mangas respiran; dedos quietos (documentado) |
| 1. P10 llama separada, luz, sin doble llama ni parpadeo global | Hecho: mesa sin llama + pieza de llama; luz local; sin brillo global. Sin doble llama (revisado a 1:1). La vela pequeña del estante (fondo) sigue fija |
| 2. Mantener rostro, etiqueta, texto V04, subtítulos, 114+84+48; alinear `estilo.json` y storyboard | Hecho: etiqueta 44 px arriba (40–48), validador y documentos derivados regenerados, nota de muestra conservada; 1440 f y hechos sin cambios |
| 3. Controles y pruebas, perfil específico, hoja con fotogramas intermedios, comparación 012 vs 013 | Hecho: `verificar_movimiento.mjs`, `verificar_recortes.py`, perfil `muestra013`, 3 hojas JPG, métricas y mapas de movimiento |
| 4. MP4 por `SendUserFile`, hoja ligera en Git, sin MP4 en Git | Cumplido; hojas ≈ 0,94 MB en total |

## Comparación objetiva 012 (reproceso) vs 013
Flujo óptico entre fotogramas contiguos, residual tras zoom/traslación global (px/fotograma a 640×360): llama P07 0,084 → 0,188 (×2,2); torso P07 0,111 → 0,145 (+31 %); cabeza P09a 0,152 → 0,175 (+15 %); manos P09b 0,109 → 0,118 (+8 %); llama P10 0,145 → 0,160 (+11 %); hombros P09a sin cambio. **Las diferencias son pequeñas y cercanas al piso de ruido del método (≈ 0,11–0,14); demuestran que el movimiento es local pero no miden naturalidad.** Los mapas de energía siguen dominados por el zoom de cámara. La evaluación perceptual corresponde a dirección viendo el MP4.

## Archivos
Código: `07-animacion/src/movimiento.ts`, `EscenaE05V13.tsx`, `Root.tsx` (`Escena013*`, `Muestra013`; `Muestra012` intacta), `datos/escenas_e05.props.json` (`escenas_013`); herramientas: `tools/animacion/{derivados_013.py,verificar_movimiento.mjs,verificar_recortes.py,comparar_muestras.py}`, perfil en `tools/verificar_render.py`, `tools/pruebas/ejecutar_pruebas.sh` (sección O), `generar_props_escenas.py`, `generar_storyboard.py`. Datos: `03-storyboard/datos/estilo.json` y documentos derivados regenerados. Evidencia: `09-auditoria/escenas-reales/{hoja_013_intermedios,hoja_013_detalles,mapas_movimiento_012_vs_013,ensayo_parpadeo_DESCARTADO}.jpg`, `09-auditoria/{metricas_012_vs_013.json,pruebas-orden013.txt,derivados-013/}`. Documento técnico: `03-storyboard/MOVIMIENTO_ORGANICO_013.md`. Decisiones D-046 a D-050, estado y tareas.

## Limitaciones técnicas reales (techo)
1. Con **un solo PNG por pieza** el techo es respiración (1–3 px), balanceo, microgiro rígido, llama, luz local, paralaje y cámara. Es una mejora sobre el zoom global, pero **el movimiento sigue siendo sutil y puede seguir leyéndose como ilustración con vida mínima**, no como animación orgánica completa.
2. **Parpadeo, mirada, boca, cabello y dedos no son viables** sin capas nuevas aprobadas (párpados abiertos/cerrados, pupilas, mechones, dedos, manga).
3. La llama separada se obtiene por color; el relleno de la base deja un contorno tenue que la llama animada cubre; si la llama se alargara más de lo documentado se vería. La vela del estante no se anima.
4. El zoom y los encuadres son los de 012 para comparar; la cámara de mano suma ≈ ±13 px.
5. Métricas ópticas cerca del piso de ruido (ver arriba); no hay prueba perceptual.
6. Render en un solo hilo (≈ 2 min 15 s); en paralelo hay fotogramas corruptos, causa exacta sin diagnosticar (se vigila por salto de luminancia, no por inspección de cada fotograma).
7. La 012 original entregada contiene fotogramas corruptos; para la comparación usé su reproceso.
8. Piezas derivadas (mesa sin llama, llama) fuera de Git, con hashes en `09-auditoria/derivados-013/`; ClaudeCode no declara aprobación del arte derivado.

## Alternativas locales (sin servicios ni modelos pesados)
Piezas separadas del rostro y las manos generadas/aprobadas por dirección + rig 2D local (Blender/Grease Pencil o rig propio en Remotion); más capas de ambiente (humo, sombras proyectadas); modelos de vídeo locales quedan descartados por las restricciones. Detalle en `MOVIMIENTO_ORGANICO_013.md` §7.

## Restricciones cumplidas
Sin compras, sin RunPod, sin ComfyUI remoto, sin modelos pesados (solo OpenCV/NumPy locales instalados con pip desde el registro habitual), sin tocar el servidor, PR #2 sin fusionar, `GUION_V04.md` intacto, sin MP4 en Git, sin credenciales. No se iniciaron otros paquetes. Crédito final sin cambios: «Una producción de GLOBALT EU».
