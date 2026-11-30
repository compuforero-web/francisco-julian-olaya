# Informe — Orden 012: refinamiento cinematográfico y muestra de movimiento

**Fecha:** 2026-11-30 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `cf47d413696e799a7fa678d1b49055a7da860eaf`

## Resumen
Se aplicaron las correcciones de dirección sobre P07, P09 y P10 con el arte real del PAQ-01 (descargado antes y reutilizado fuera de Git; hashes ya verificados en la orden 011) y se generó una **muestra de movimiento de 10,25 s (246 f = 114 + 48 + 36 + 48)** y una **hoja de contacto V2**. No declaro aprobación artística.

## Cambios por plano
| Punto de la orden | Resultado |
|---|---|
| Marco superpuesto / doble puerta | **Eliminado L3** en P07, P09 y P10; se conserva el fondo L1 original. Sin borde lateral: se oscurecen los bordes por código |
| P07 sombra y escala | Niño 560→500 px y más bajo (pies sobre el suelo, fuera de la zona del subtítulo); **sombra de contacto** elíptica anclada a los pies, que sigue cámara y respiración; zoom 1,0→1,1 (antes 1,2) |
| P09 encuadre | **Plano de rostro P09a (48 f):** ojos en el tercio superior, pecho fundido en sombra (sin costura). **Plano detalle P09b (36 f):** manos separadas con fondo desenfocado y oscuro. Total 84 f, sin cambiar la duración |
| Luces artificiales | Brillo/saturación del fondo y del personaje reducidos (el arte del niño viene con luz diurna dorada), bordes laterales oscurecidos (chimenea, farol), vela 0,38→0,30 |
| Subtítulos | Frases breves, 52 px, con sombra y degradado inferior discreto, margen inferior de 100 px; no cubren ojos, boca ni manos. Reparto provisional de V04: P07 «Según el informe de Daniel Arias Argáez,» / «su hijo Francisco Julián tenía apenas doce años.»; P09a «El niño se negó a revelar»; P09b «su escondite,»; P10 «según ese relato.» (P06 y P08 no se renderizan: sin sincronía definitiva) |
| Etiqueta IA | Esquina superior derecha, una línea, **44 px**, fondo discreto, texto íntegro; legible a 360p (revisado) |
| P10 | No repite subtítulo de P09; atribución como rótulo «D. Arias Argáez, 1934» arriba a la izquierda |
| Muestra | Nota en la etiqueta: «Selección de planos no contiguos · sin locución definitiva»; sin audio |

## Archivos
`07-animacion/src/EscenaE05.tsx`, `Root.tsx` (composiciones `Escena012P07/P09a/P09b/P10` y `Muestra012`), `datos/escenas_e05.props.json` (clave `escenas_012`), `tools/storyboard/generar_props_escenas.py`, `09-auditoria/escenas-reales/hoja_012_V2_REAL_CANDIDATO.jpg` (≈ 290 KB, tomada del MP4 codificado), `09-auditoria/pruebas-orden012.txt`, `DECISIONES.md` (D-043 a D-045), `ESTADO_PROYECTO.md`, `TAREAS.md`.

## Exportación
- MP4: **1280×720, H.264 yuv420p, 24 fps, 10,250 s, 246 f, 2 201 835 bytes (2,1 MB), sin audio**, SHA-256 `bd018add1231abfbca031686d52aad831b8e72b1279979bc57e1f0f9d549fa13`. Decodifica sin errores.
- `verificar_render.sh --perfil prueba` lo **rechaza por diseño** (espera 1080p, 120 f y 5 s): la muestra es otro formato autorizado por la orden; no hay perfil para ella.
- **Transferencia:** el conector de Drive solo sube contenido que pasa por mi contexto (orden: no hacerlo). Usé el canal nativo de la sesión: el MP4 se entregó al usuario como **archivo adjunto** (`SendUserFile`). **No está en Git ni en Drive**; no afirmo exportación a Drive.
- Reproducir: `npx remotion render src/index.ts Muestra012 full.mp4 --public-dir=<trabajo del PAQ-01> --codec=h264 --pixel-format=yuv420p --crf=18` y `ffmpeg -i full.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -crf 21 -maxrate 4000k -bufsize 8000k -pix_fmt yuv420p -r 24 -an muestra_012_720p.mp4`.

## Pruebas
`ejecutar_pruebas.sh`: **162 pasaron, 0 fallaron** (`09-auditoria/pruebas-orden012.txt`). No cubren los nuevos planos; la revisión fue visual sobre fotogramas del propio MP4. Props al día (`--comprobar`). `tsc` sin errores.

## Defectos y limitaciones reales
1. **P09b:** el plano de manos muestra un torso sin cabeza difuminado hacia arriba; el borde superior plano de R-C01-E se oculta con máscara, pero el recorte sigue leyéndose artificial. Valorar regenerar la pieza de manos con más contexto.
2. **Rostro de P09a** sigue nítido y expresivo (decisión de dirección pendiente); el sombrero casi llega a la etiqueta superior.
3. **Iluminación:** la luz del niño viene dorada del arte y se corrige con filtros CSS (aproximación; no es relight). Siguen visibles farol, chimenea y vela con brillos propios del fondo, solo atenuados.
4. **Sombra de contacto** discreta; los pies siguen dependiendo de la perspectiva del recorte.
5. **P10:** la iglesia con torre sigue visible en la ventana (ambientación interpretativa, no un edificio real).
6. Subtítulos: reparto provisional; la atribución de P07 se mantiene completa en un solo plano; P06 y P08 quedan por repartir cuando haya locución.
7. **`estilo.json` y el storyboard** aún dicen 60 px para la etiqueta y esquina inferior derecha; la orden 012 la cambia en estos planos (D-043). Pendiente alinearlos tras la decisión de dirección.
8. Los PNG del PAQ-01 siguen fuera de Git; los hashes de esta sesión coinciden con los de las copias de la orden 011 (copiadas, no vueltas a descargar).

## Restricciones cumplidas
Sin servicios de pago, sin RunPod, sin modificar el servidor, PR #2 sin fusionar, `GUION_V04.md` intacto, sin MP4 en Git, sin credenciales. No se iniciaron otros paquetes.
