# Informe — Orden 009: corrección editorial y preparación de producción de arte

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `b4803e2c022deaa1228a48ee86a76d8f22ba136c`
Informes anteriores: `informes/005.md` a `008.md`.

## Resumen
- **Error crítico de P12 corregido:** «Francisco Julián Olaya · Andrés Quijano»; el padre no figura como ejecutado en ese registro. Reconozco el error: lo introduje yo en la Orden 008 y mi informe no lo detectó. Añadí una **prueba negativa de identidad** y el comprobador ahora exige ese nombre siempre que un plano nombre a Quijano.
- **Revisión de todos los textos contra `GUION_V04.md`:** encontré otra desviación mía (b7 sin «realista») y la corregí. El comprobador compara ahora b1–b7 literalmente con el guion. **`GUION_V04.md` no se tocó.**
- **P16:** «La fecha exacta sigue en estudio» (sin plural de fuentes). **P17:** 144 fotogramas (6 s) sin fundido de entrada ni salida a negro previa. **P15:** «teniente» atribuido al registro realista.
- **Criterios aprobados como provisionales:** paleta, capas y etiqueta. **Las 144 pruebas no equivalen a verificación artística**; así consta en biblia, paquete e informe.
- **Primer paquete de producción artística PAQ-01** (C01 y E05, 7 recursos): instrucciones, dimensiones, alfa, prompts, integración 2.5D, criterios y verificador técnico. Dirección (ChatGPT) genera y aprueba; yo no generé nada.
- **Pruebas:** 144 pasaron, 0 fallaron (131 anteriores + 13 nuevas).

## Restricciones cumplidas
Sin servicios contratados, sin RunPod, sin instalar Chatterbox, sin fusionar la PR #2, sin tocar otros repositorios, sin generar imágenes ni voz, `GUION_V04.md` intacto, 44/10/6 provisional, crédito «Una producción de GLOBALT EU».

## Cambios por observación de la auditoría
| Observación | Cambio |
|---|---|
| P12 identidad | Datos canónicos y documentos regenerados; prueba negativa |
| b7 literal | `storyboard_v04_p1.json`, `PLAN_LOCUCION_CHATTERBOX.md`, `EVALUACION_TIEMPOS_V04.md`; comprobación automática contra el guion |
| P16 | Texto nuevo; prohibido «discrepan» por prueba negativa |
| P17 | Corte seco, 144 f; prueba negativa |
| Rostro | Rasgos parciales y expresivos permitidos, sin retrato auténtico (biblia, fichas, prompts de C01) |
| Noche, vivienda, vestuario | Marcados como ambientación interpretativa en biblia, escenarios, fichas y planos |
| Criterios provisionales | Registrados en la biblia §8 y D-034 |
| Locución | Objetivo ≥ 8/10, sin clonar voces de terceros, voz predeterminada autorizada si procede (D-036) |

## Archivos nuevos o modificados
`03-storyboard/PAQUETE_PRODUCCION_01.md` (generado), `tools/storyboard/verificar_paquete.py`, `tools/storyboard/generar_storyboard.py`, `03-storyboard/datos/{storyboard_v04_p1,recursos}.json`, documentos regenerados (`STORYBOARD_V04_P1.md`, `PROMPTS_RECURSOS.md`, `LISTA_RECURSOS.md`), `BIBLIA_VISUAL.md`, `FICHAS_PERSONAJES.md`, `ESCENARIOS.md`, `PLAN_LOCUCION_CHATTERBOX.md`, `FUENTES.md`, `DECISIONES.md` (D-031 a D-036), `ESTADO_PROYECTO.md`, `TAREAS.md`, `09-auditoria/pruebas-orden009.txt`, `informes/008.md` (fe de erratas).

## Paquete PAQ-01
Orden: hoja C01 (aprobar) → capas E05 → cuerpo, cabeza y manos de C01 con la hoja como referencia. Tamaños: objetivo y **ancho mínimo aceptable** por recurso (calculado como `cubre_px × zoom máximo`; hoja de modelo mínima 1536 px). Alfa real o fondo plano `#FF00FF` para recorte. `verificar_paquete.py` comprueba formato, dimensiones, alfa, esquinas transparentes, halos y SHA-256, escribe el registro y genera una **previsualización de montaje** de P07, P09 o P10 (inicio y fin de cámara). Probado solo con **imágenes sintéticas** de prueba.

## Comandos
`python3 -I tools/storyboard/generar_storyboard.py [--comprobar]`, `python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta …`, `bash tools/pruebas/ejecutar_pruebas.sh` → **144 pasaron, 0 fallaron**. Las 13 nuevas cubren identidad, b7, P16, P17, rango, verificador (correcto, previsualización, recurso ausente, ancho insuficiente, personaje sin recortar, capa opaca) y el registro.

## Limitaciones
1. El verificador es **técnico**: no juzga estilo, rostro ni continuidad; eso es de dirección.
2. No pude comprobar con arte real: probé con imágenes sintéticas; la previsualización usa anclajes y tamaños propuestos que quizá haya que ajustar con el arte real.
3. ChatGPT puede no entregar los píxeles objetivo ni alfa real; previ ampliación gratuita local y recorte con fondo plano, que pueden dejar halos.
4. Licencia exacta de Chatterbox, voz de referencia y sus autorizaciones siguen **pendientes**; no pude verificar fuentes ni licencias (acceso web bloqueado).
5. Vestuario y arquitectura siguen sin contraste iconográfico; etiqueta y tarjeta, sin inspección en celulares reales.
6. Drive real 16/16: reportado por el productor, no reproducido.

## Pendientes de dirección
Generar y aprobar PAQ-01 (hoja primero); ejecutar `verificar_paquete.py` y revisar las previsualizaciones; confirmar anclajes y tamaños; subir a Drive lo aprobado con su SHA-256; decidir rótulos opcionales y tipografía; productor: autorización de la voz y licencias de Chatterbox. PR #2 sigue abierta.
