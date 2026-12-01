# Estado del proyecto

**Fecha:** 2026-11-29 · **Fase actual:** 01 (investigación y preproducción visual). Fase 00 aprobada y PR #1 fusionada; Drive real reportado 16/16 por el productor.

## Hecho
- Repo remoto privado `compuforero-web/francisco-julian-olaya` (accesible; estaba vacío). `main` inicial vacío + rama `claude/fase-00-infraestructura` con el historial conservado (commit original `0da741d`).
- Estructura de 11 carpetas, todas con `.gitkeep`; documentos base; `.gitignore`.
- Entorno: Node 22.23.5, npm 10.9.9, FFmpeg/FFprobe 6.1.1 (libx264, aac, drawtext), Python 3.13, Chromium de Playwright. Remotion 4.0.547 y React 18.3.1 fijados (`package-lock.json`).
- Repetidas desde cero (`npm ci`, `tsc`, render): compilación OK; render 1920×1080, 24 fps, 120 fotogramas, 5,000 s, `yuv420p`, ~381 KB, en ~31 s. SHA-256 idéntico a la ejecución anterior en el mismo entorno (sin garantía entre plataformas distintas).
- Tres fotogramas para inspección: `09-auditoria/fotogramas/`.
- Licencias registradas: `00-direccion/LICENCIAS.md`. Recuperación: `00-direccion/RECUPERACION.md`.

## Orden 003 (mejoras previas a la fusión)
- **A. Drive seguro:** `tools/drive.sh` restringido (carpetas autorizadas, sin rutas absolutas/`..`/enlaces, formatos permitidos, SHA-256 contra el manifiesto, no sobrescribe aprobados). Ver `00-direccion/DRIVE.md`.
- **B. Verificador:** perfiles `prueba` y `final`, tolerancias y decodificación. Ver `00-direccion/VERIFICACION.md`.
- **C. Recuperación:** el determinismo solo está comprobado en el mismo entorno (`RECUPERACION.md`).
- **D. Arquitectura 2.5D híbrida:** registrada, sin implementar (`ARQUITECTURA_ARTISTICA.md`, D-008).
- **Pruebas:** 63 positivas y negativas, 63 pasaron (`09-auditoria/pruebas-orden003.txt`). Drive probado solo con almacén simulado.

## Orden 004 (cierre definitivo de infraestructura)
- **Aprobaciones de la dirección registradas:** Remotion 4.0.547 autorizado bajo licencia gratuita (GLOBALT E.U., marca GLOBALT_ROBOTICS, 1 empleado declarado); MP4 de prueba de 5 s aprobado (SHA-256 `6f2b45cf…ff9e4`). Ver `MANIFIESTO_ASSETS.json`, `09-auditoria/AUDITORIA_DIRECTOR_FASE00.md`, `00-direccion/LICENCIAS.md`. Datos empresariales declarados; Claude no los verificó documentalmente.
- **Correcciones de `tools/drive.py`:** (1) se valida cada componente de la ruta de destino, incluso con carpetas inexistentes: **el código anterior podía escribir fuera del proyecto** vía un enlace simbólico (defecto real, ya corregido); (2) `Rclone.existe` distingue «no existe» (códigos 3/4) de errores de autenticación, conexión o permisos, y estos detienen la escritura; (3) tras subir se verifica el SHA-256 remoto y el manifiesto solo se marca `subido_verificado` si coincide; (4) precisado que la descarga valida todo antes de aplicar pero **no es transaccional**.
- **Pruebas:** 91 pasaron, 0 fallaron (`09-auditoria/pruebas-orden004.txt`). Las 28 nuevas incluyen regresión; contra el `drive.py` anterior fallan 11, así que detectan los defectos.

## Limitaciones
1. Licencia de Remotion: autorizada por la dirección (D-012). Vigilar el tope de 3 empleados y el cambio de licencia en Remotion 5.
2. **Prueba real de Google Drive: PENDIENTE de integración externa (Edwin).** rclone no está instalado en el entorno de Claude; Drive se probó solo con almacén simulado y rclone simulado.
3. La descarga no es transaccional (D-016): un fallo del sistema durante la escritura puede dejarla parcial. El MP4 y el bundle se entregan como archivos descargables, no por Drive.
4. Sin audio/voz en off evaluados. Tipografía provisional (DejaVu Sans).
5. Alternativa Motion Canvas (MIT) no probada.

## Fase 01 — Orden 005 (2026-11-29)
Revisión independiente entregada en rama `claude/fase-01-investigacion` (PR sin fusionar), **con bloqueo**: no se pudo leer ninguna fuente (DNS `ENOTFOUND` en 12 URL de 10 dominios; `curl` denegado por el clasificador de permisos y no reintentado). No se confirmó ningún dato histórico; `FUENTES.md` sigue sin filas. Entregables: `01-investigacion/REVISION_INDEPENDIENTE.md` (matriz de verificación y fuentes candidatas), `00-direccion/INFORME_ACTUAL.md`, `00-direccion/informes/005.md`. Sin imágenes, audio, guion ni personajes.

## Fase 01 — Orden 006 y adenda 006-A (2026-11-29)
Rama `claude/fase-01-investigacion` sincronizada con `main` mediante merge no destructivo (se conservan `EXPERIMENTO_POST_ENTREGA.md` y los archivos de dirección). Entregado, sin sustituir el guion de dirección: auditoría de V02, propuesta V03 (46 s historia + 8 s epílogo + 6 s fuentes y crédito «Una producción de GLOBALT EU»), evaluación de voces, prueba provisional de locución con duración real medida (historia 43,2 s y epílogo 8,05 s a 150 ppm; punto de equilibrio ≈ 140 ppm) y evaluación de legibilidad de la tarjeta final. Límites: no se puede escuchar audio (solo se verificó la duración); voces neuronales inaccesibles (`huggingface.co` bloqueado); Drive real sigue pendiente. Sin personajes ni escenarios.

## Fase 01 — Orden 007 (2026-11-29)
`GUION_V04` aprobado narrativamente por dirección (tiempos y voz pendientes); la rama se sincronizó con `main` sin conflictos. Entregado en la PR #2: **animatic provisional de 60 s** en dos variantes (cortes literales de V04 y propuesta P1), solo formas y tarjetas, verificado con el perfil final; **evaluación de tiempos**: a ritmo sobrio los cortes literales no encajan (b2 +1,19 s, epílogo +1,50 s) aunque en conjunto sobran 4,8 s, y recortar palabras no basta; se propone P1 (solo mover cortes); **procedimiento reproducible de Piper** (`es_MX-ald-medium`, `es_MX-claude-high`) y de la **prueba real de Drive**, ensayados con simulaciones (114 pruebas, 0 fallos). Ninguna voz neuronal se ha descargado ni escuchado; Drive real no se ha ejecutado; ambos dependen de Edwin. Sin personajes ni escenarios definitivos.

## Fase 01 — Orden 008 (2026-11-29)
Producción visual preparada, **sin generar imágenes ni voz** y sin fusionar la PR #2: biblia visual, fichas de personajes (recreación interpretativa, rostros nunca nítidos), escenarios, storyboard de 17 planos / 1440 f con montaje P1 provisional, 34 recursos con prompts, semillas, tamaños y criterios, y plan de locución con Chatterbox. Aprobado por el productor Chatterbox **como motor** (no locución completa); Piper descartado como narrador. Drive: ruta unificada a `GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya`; 16/16 reportado por el productor, no reproducido por Claude. 131 pruebas, 0 fallos. Pendiente: aprobación de dirección, herramienta de generación gratuita, licencias de Chatterbox y autorización de la voz de referencia.

## Fase 01 — Orden 009 (2026-11-29)
Corrección editorial tras la auditoría de 008: **error de identidad de P12 corregido** («Francisco Julián Olaya · Andrés Quijano»; el padre no figura como ejecutado en ese registro), b7 literal de V04 («registro realista»), P16 «La fecha exacta sigue en estudio», P17 sin fundido (6 s legibles), rostro interpretativo con rasgos parciales permitidos y noche, vivienda y vestuario como ambientación interpretativa. Paleta, capas y etiqueta aprobadas como criterios provisionales; **las 144 pruebas no equivalen a verificación artística**. Preparado el **paquete PAQ-01** (C01 y E05, 7 recursos) con dimensiones, alfa, prompts, integración y verificador técnico; ChatGPT/dirección genera y aprueba el arte. Locución: objetivo ≥ 8/10, sin clonar voces de terceros. `GUION_V04.md` intacto; PR #2 sin fusionar.

## Fase 01 — Orden 010 (2026-11-30)
**Bloqueo:** el ZIP del PAQ-01 en Drive no pudo descargarse desde la sesión de Claude (proxy 403, sin rclone); no se eludió la política ni se pidieron credenciales. **No hay verificación del arte real ni render con arte real.** Preparado: procedimiento local (`tools/paquete/integrar_paq01.py`: hash, extracción segura, corrección de borde sin tocar el original), análisis de composición (`verificar_paquete.py --analizar`) y composición Remotion de **P07, P09 y P10** con 2.5D, probada solo con imágenes sintéticas rotuladas. 162 pruebas, 0 fallos (no equivalen a verificación artística). `GUION_V04.md` intacto; PR #2 sin fusionar.

## Fase 01 — Orden 011 (2026-11-30)
**PAQ-01 real integrado.** Descargado por el conector autorizado en cinco fragmentos; los cinco hashes y el SHA-256 total (`df168b0a…a4dd`, 37 345 304 bytes) coinciden. Verificación técnica 7/7; alfa 45 de R-C01-D y bordes de R-C01-B corregidos en copias con hash nuevo (originales intactos). Composición ajustada al arte real y **renders reales de P07, P09 y P10** (1920×1080, 24 fps). Hoja de contacto real en `09-auditoria/escenas-reales/`; los MP4 no están en Git ni en Drive. **No hay aprobación artística:** defectos documentados (doble puerta, rostro muy nítido, costura de manos, rótulos que tapan, etc.) en `03-storyboard/INTEGRACION_PAQ01_REAL.md`. 162 pruebas, 0 fallos. PR #2 sin fusionar.

## Fase 01 — Orden 012 (2026-11-30)
Refinamiento de P07, P09 y P10 según dirección (sin marco superpuesto, sombra de contacto, rostro en tercio superior, P09 dividido en rostro y manos, ambiente nocturno, frases breves, etiqueta arriba a 44 px). **Muestra de movimiento de 10,25 s a 720p (2,1 MB)** y hoja V2 en `09-auditoria/escenas-reales/`; el MP4 se entregó como adjunto, **no está en Git ni en Drive**. 162 pruebas, 0 fallos (no cubren los planos nuevos). Defectos reales en `informes/012.md` (manos P09b, rostro nítido, luz aproximada). Sin aprobación artística; PR #2 sin fusionar.

## Fase 01 — Orden 013 (2026-12-01)
Prototipo de **movimiento orgánico determinista** (cuerpo por malla de tiras, cabeza rígida con microgiro, llama separada con luz local, paralaje diferencial) sobre los mismos planos y duración de 012; `Muestra012` intacta para comparar. Entregada `muestra_013_720p.mp4` (2,1 MB, adjunto; no está en Git). **Parpadeo y dedos descartados** (no hay máscaras coherentes con un solo PNG). Techo técnico documentado: sin capas nuevas el movimiento sigue siendo sutil. Defecto de render (fotogramas corruptos en paralelo) hallado, **también presente en la 012 entregada**; se renderiza con `--concurrency=1`. 178 pruebas, 0 fallos (no miden naturalidad). Sin aprobación artística; PR #2 sin fusionar.

## Siguiente
Dirección revisa los renders reales de P07, P09 y P10 (rostro, costura de manos, rótulos, ambientación) y decide qué se corrige; productor: autorización de la voz y licencias de Chatterbox; el productor valida licencia exacta de Chatterbox y la autorización de la voz de referencia y prueba los bloques; revisar etiqueta y tarjeta en celulares reales. PR #2 sin fusionar. No generar recursos definitivos hasta la aprobación.
