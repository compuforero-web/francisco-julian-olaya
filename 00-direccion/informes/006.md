# Informe — Orden 006 y adenda 006-A: revisión narrativa y preproducción sonora

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `feb0e499a0c552b6b570dc810220616923940e30`
El informe de la Orden 005 se conserva en `00-direccion/informes/005.md`.

## Resumen
Se ejecutaron las ocho actividades. **El guion V02 queda intacto**; todo lo mío son propuestas. Lo que el director debe decidir está en §7.
- **V02 no cabe en 46 s** con ritmo sobrio: 53,8 s a 150 ppm; solo entra a ≥175 ppm sin holgura.
- **Propuesta V03:** historia 43,2 s a 150 ppm (holgura 2,8 s), epílogo recomendado 8,05 s, tarjeta final de 6 s.
- **Riesgo en V02 (línea 34–44):** el dictamen respalda «constan Olaya y Quijano bajo 7 de octubre» en un impreso **realista**; V02 dice «un registro de la época consigna su muerte». Puede afirmar más de lo respaldado.
- **Las opciones de epílogo A y B de la adenda tienen problemas** que expongo en §4 (A: «hazañas» sin fuente; B: la discrepancia de rango no está respaldada). Recomiendo C.
- **Voz:** no hay voz gratuita verificada con acento colombiano; las neuronales no se pudieron bajar (`huggingface.co` bloqueado). Se recomienda locutor humano. La prueba de eSpeak solo mide tiempo.
- **Tarjeta final:** legible en la variante A; con 27 palabras en 6 s la lectura completa es justa (6,8–9 s de referencia). Recomiendo recortar a ≈20 palabras.

## Orden, alcance y sincronización
Orden 006 (`ORDEN_ACTUAL.md`, `ordenes/006.md`) y adenda 006-A (`ordenes/006-A.md`), que prevalece: 46 s historia + 8 s epílogo + 6 s fuentes y crédito «Una producción de GLOBALT EU»; GLOBALT_ROBOTICS fuera de los créditos audiovisuales.
Sincronización: la rama avanzó por *fast-forward* a `origin` (dictamen, guion V02, órdenes) y se fusionó `origin/main` con merge no destructivo (`8b2478b`), sin conflictos; se conservan `EXPERIMENTO_POST_ENTREGA.md` y todos los archivos de dirección. No se tocó la PR #1 ni otros repositorios. Sin RunPod, sin servicios de pago, sin credenciales.

## Archivos
| Archivo | Contenido |
|---|---|
| `02-guion/AUDITORIA_GUION_V02.md` | Auditoría frase por frase contra el dictamen, coherencia, duración, pronunciación |
| `02-guion/PROPUESTA_V03_CLAUDE.md` | Versión condensada 46+8+6 s, alternativas de epílogo, guion para locutor |
| `06-audio/EVALUACION_VOCES.md`, `PRUEBA_LOCUCION.md` | Opciones de voz y prueba de locución |
| `06-audio/segmentos_locucion_v03.json`, `medicion_locucion.json` | Textos por hueco y mediciones (130/150/175 ppm) |
| `tools/locucion/` | `sintetizar.js`, `medir_locucion.py`, `reporte_medicion.py` (reproducible; `mespeak` 2.0.2 fijado) |
| `09-auditoria/LEGIBILIDAD_TARJETA_FINAL.md`, `legibilidad/` | Evaluación y 4 imágenes + verificación del render de 6 s |
| `07-animacion/src/TarjetaFinalPrueba.tsx`, `Root.tsx` | Composición provisional de la tarjeta (144 fotogramas) |
| `MANIFIESTO_ASSETS.json` | Pista provisional registrada como `local_temporal_no_subido` (SHA-256 `839b4b70…6744f`) |
| `CLAUDE.md`, `LICENCIAS.md`, `FUENTES.md`, `DECISIONES.md` (D-018 a D-021), `ESTADO_PROYECTO.md`, `TAREAS.md`, `.gitignore` | Actualizados |
No se versionan binarios: el WAV está ignorado por Git y se entrega como descarga.

## Comandos y pruebas
- `git fetch`, `git merge --ff-only origin/claude/fase-01-investigacion`, `git merge origin/main`.
- `pip install piper-tts` (venv aislado) y descarga de una voz con `piper.download_voices`: **403 de política** en `huggingface.co`; no se rodeó.
- `npm install mespeak@2.0.2`; síntesis a 130, 150 y 175 ppm; `ffprobe`/`ffmpeg` para duración, pico y silencios.
- `npx tsc` OK; `npx remotion still/render` de la tarjeta; `tools/verificar_render.sh --perfil prueba --duracion 6`: **APROBADO** (144 fotogramas, 6,000 s).
- Regeneración del render de 5 s aprobado: **SHA-256 idéntico** al del manifiesto (`6f2b45cf…ff9e4`) en una sesión y contenedor distintos; sigue sin haber garantía entre plataformas.
- `tools/pruebas/ejecutar_pruebas.sh`: **91 pasaron, 0 fallaron** (sin regresiones).

## Resultados por actividad
1. **Auditoría de coherencia:** 6 líneas de V02 revisadas: 2 OK, 2 OK con ajuste, 1 riesgo (34–44), 1 sin fila de fuente (contexto de la Reconquista); el crédito de 55–60 queda superado.
2. **Versión condensada:** de 111 a 83 palabras; ver tabla en `PROPUESTA_V03_CLAUDE.md`.
3. **Epílogo:** tres opciones evaluadas; recomendada C («Las acusaciones militares de un impreso realista no están corroboradas. La fecha exacta sigue en estudio.»), 8,05 s. No afirma contradicción de edad.
4. **Voces gratuitas:** ver `EVALUACION_VOCES.md`; nada verificado con acento colombiano.
5. **Prueba de locución:** pista provisional eSpeak NG `es-la`, 150 ppm, 60,000 s, pico −4 dB.
6. **Duración real:** historia 43,2 s (130 ppm: 49,8 s; 175 ppm: 36,7 s); epílogo C 9,4 / 8,05 / 6,9 s; punto de equilibrio ≈140 ppm. Estimación por sílabas coincide ±5–7 %.
7. **Legibilidad de fuentes y crédito:** variante A legible; B no. Detalle y tabla por celular en `LEGIBILIDAD_TARJETA_FINAL.md`.
8. **Recomendaciones:** §7; V02 no se sustituye.

## Limitaciones
- **No pude verificar el dictamen** (acceso web bloqueado para mí): audité contra lo que el dictamen *dice* haber leído. No confirmé el facsímil de BHA 222 p. 465.
- **No puedo escuchar audio:** verifiqué duración, pico y silencios, no pronunciación ni entonación. La voz es robótica y su «ppm» no equivale a un locutor humano.
- Valores de referencia de lectura (≈238 ppm) y de tamaño mínimo móvil (≈11–12 px CSS) son de memoria y no los verifiqué aquí.
- Las voces neuronales y sus licencias no se pudieron evaluar; lo dicho sobre Kokoro, XTTS y MMS es de memoria y está marcado como tal.
- La legibilidad se evaluó en pantalla de escritorio, no en celulares reales.
- Drive real sigue pendiente (integración externa).

## Errores míos (corregidos)
- La primera redacción del texto principal duraba 49,8 s a 150 ppm; se condensó.
- Una primera pista mezcló las tres variantes de epílogo (solapadas) y saturaba a 0 dB; se regeneró con la variante C y −4 dB.
- Una cifra del documento (9,07 s) estaba mal; es 9,47 s.
- Dos pruebas mías fallaron por defectos de la prueba, no del código; no afectan al repositorio.

## Pendientes y decisiones del director (§7)
1. Elegir epílogo (A, B, C o propio) y aclarar si las imputaciones militares de H01 apuntan a Francisco Julián, a su padre o a ambos.
2. Verificar en el facsímil BHA 222 p. 465 si el impreso consigna la muerte y el nombre de pila; de ser así, se puede endurecer la línea 32–42.
3. Elegir locutor humano o TTS; si TTS, autorizar `huggingface.co` o aportar voces.
4. Aprobar el recorte de fuentes en la tarjeta y la etiqueta permanente de IA.
5. Medir la locución real del locutor elegido.
6. Crédito: la composición final debe usar «Una producción de GLOBALT EU»; `PruebaTecnica.tsx` conserva el texto antiguo porque su render de 5 s ya está aprobado como prueba técnica.
