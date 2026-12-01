# Informe — Orden 007: preproducción (animatic, voz y almacenamiento)

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `3c4a06d191045ea8597e90f6d286d2d177cff9c5`
Informes anteriores: `informes/005.md`, `informes/006.md`.

## Resumen
- **Animatic provisional de 60 s** en dos variantes, solo formas y tarjetas, con voz de temporización: **literal** (cortes de V04) y **ajustado P1** (propuesta). Ambas pasan `verificar_render.sh --perfil final` (14/14).
- **Tiempos de V04 a ritmo sobrio (150 ppm):** no encajan con los cortes literales. **b2** necesita 9,19 s en 8 s (+1,19 s) y el **epílogo** 9,50 s en 8 s (+1,50 s), aunque en conjunto sobran 4,8 s de los 54 (b3, b4, b5 y b6 sobran 1,2–2,4 s cada uno). **Recortar palabras no basta** (8,3–9,0 s). Propongo **P1: solo mover cortes** (historia 44 s, epílogo 10 s, tarjeta 6 s), sin tocar texto; requiere su aprobación.
- **Piper:** procedimiento reproducible y script listos para el equipo de Edwin; **no descargué ni escuché ninguna voz**.
- **Drive real:** procedimiento y script con archivo desechable listos; **no se ha ejecutado**: depende de Edwin.
- 114 pruebas del repositorio: 114 pasan, 0 fallan.

## Orden, alcance y sincronización
Orden 007 (`ORDEN_ACTUAL.md`, `ordenes/007.md`). La rama avanzó por *fast-forward* a `origin` (V04 y auditoría de dirección) y se fusionó `origin/main` (`3905f84`), sin conflictos; se conservan adendas, `EXPERIMENTO_POST_ENTREGA.md` y los archivos de dirección. No se tocó ningún otro repositorio ni servidor; sin RunPod, sin servicios de pago, sin credenciales. Lectura de `GUION_V04.md` y `AUDITORIA_DIRECCION_006.md`; `GUION_V04.md` queda intacto.

## Archivos
| Archivo | Contenido |
|---|---|
| `03-storyboard/ANIMATIC_V04.md` | Qué muestra cada bloque, tiempos de voz por variante, legibilidad, cómo regenerarlo |
| `07-animacion/src/AnimaticV04.tsx`, `Root.tsx`, `datos/` | Composición Remotion, datos canónicos de V04 (`guion_v04.json`), propuesta P1 y propiedades de cada variante |
| `tools/animatic/preparar_animatic.py` | Calcula huecos, tiempos de voz, avisos y la pista de audio |
| `02-guion/EVALUACION_TIEMPOS_V04.md` | Medición por bloque a 130/150/175 ppm, diagnóstico, opciones P1–P4, trazabilidad a fuentes |
| `06-audio/segmentos_locucion_v04.json`, `medicion_locucion_v04.json` | Textos por hueco y mediciones (`tools/locucion/reporte_v04.py`) |
| `06-audio/PRUEBA_PIPER_LOCAL.md`, `tools/voces/` | Procedimiento y script de Piper (versiones, revisión, SHA-256, fichas) |
| `00-direccion/PRUEBA_DRIVE_REAL.md`, `tools/pruebas/drive_real.sh`, `rclone_simulado.sh` | Procedimiento y script de la prueba real de Drive |
| `09-auditoria/animatic/`, `verificacion_animatic_*.txt`, `pruebas-orden007.txt` | Hojas de contacto, verificaciones e informe de pruebas |
| `FUENTES.md`, `LICENCIAS.md`, `DECISIONES.md` (D-022 a D-026), `ESTADO_PROYECTO.md`, `TAREAS.md`, `MANIFIESTO_ASSETS.json`, `.gitignore`, `tools/pruebas/ejecutar_pruebas.sh` | Actualizados |
Los MP4 y WAV no se versionan: se entregan como descarga y están registrados como `local_temporal_no_subido`.

## Comandos y pruebas
- `git fetch`, `merge --ff-only` y `merge origin/main`.
- `node sintetizar.js` (130/150/175 ppm) y `medir_locucion.py`/`reporte_v04.py` para V04 y para cinco textos alternativos.
- `preparar_animatic.py` (literal y ajustado) → `npx remotion render … AnimaticV04` (≈2 min cada uno) → `ffmpeg` (AAC 48 kHz) → `tools/verificar_render.sh --perfil final`: **APROBADO, 14 OK, 0 FALLA** en ambas.
- Inspección visual de fotogramas (8 por variante más los de aviso).
- `tools/pruebas/ejecutar_pruebas.sh`: **114 pasaron, 0 fallaron**: las 91 anteriores más 23 nuevas (Piper con servidor de voces y `piper` simulados, autoensayo de `drive_real.sh` contra `rclone` simulado, lógica de tiempos del animatic).

## Resultados
| Actividad | Resultado |
|---|---|
| Animatic | Dos variantes; la literal muestra 3 avisos de desajuste, la ajustada ninguno |
| Tiempos de V04 | 150 ppm: historia 39,66 s, epílogo 9,50 s; punto de equilibrio ≈143 ppm; a 130 ppm no cabe ni en conjunto (57,1 s) |
| Piper | Script con revisión exacta, SHA-256, ficha de licencia y mediciones; validado con simulaciones |
| Drive real | Script de 16 comprobaciones, ensayado con rclone simulado; falla correctamente con autenticación errónea y copia corrupta |

## Limitaciones
- **No pude verificar** las fuentes: la trazabilidad (`EVALUACION_TIEMPOS_V04.md` §4 y filas H01–H04 de `FUENTES.md`) transcribe lo que declara dirección.
- **No puedo escuchar audio**; la voz es robótica y sirve para temporizar. Las voces Piper no se descargaron (`huggingface.co` bloqueado, 403 de política) ni se escucharon; sus licencias son las que declara dirección.
- Las pruebas de Piper y Drive validan los **scripts**, no las voces ni Google Drive.
- Valores de referencia de lectura y tamaño móvil mínimo son de memoria y no los verifiqué.
- La legibilidad de tarjeta y etiqueta se calculó y se vio en pantalla de escritorio, no en celulares reales. **La etiqueta de IA a 30 px queda ≈6 px CSS en celular vertical.**
- Tipografía provisional; formas y tarjetas no sustituyen ningún diseño.

## Errores míos (corregidos)
- Lancé el render con `/usr/bin/time`, que no existe: no se renderizó nada y lo repetí.
- Los subtítulos vivían dentro de la secuencia de cada bloque y se cortaban cuando la voz rebasaba el hueco; los pasé al nivel raíz.
- El rótulo del bloque 5 se solapaba con el documento; reubicado. Esto obligó a renderizar de nuevo ambas variantes.
- En una prueba de Piper reutilicé hashes tras alterar una ficha simulada y obtuve un 3 correcto pero inesperado; reordené el caso.

## Pendientes y decisiones
1. **Director:** P1 u otra opción de tiempos; si la etiqueta de IA también va sobre la tarjeta final y su tamaño (≥40 px para vertical).
2. **Edwin:** ejecutar `tools/voces/probar_piper.sh ~/prueba_piper` y subir los informes (`06-audio/PRUEBA_PIPER_LOCAL.md`).
3. **Edwin:** instalar rclone, configurar `fjo-drive` y ejecutar `tools/pruebas/drive_real.sh` (`00-direccion/PRUEBA_DRIVE_REAL.md`).
4. Una persona debe escuchar las voces; verificar licencias y revisión exacta antes de distribuir audio.
5. Inspección real en celulares; medir la locución del locutor definitivo.
