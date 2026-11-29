# Informe — Orden 008: producción visual, diseño y storyboard

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `f9a8f662b2891272dfcf3f1439f11ed467117656`
Informes anteriores: `informes/005.md`, `006.md`, `007.md`.

## Resumen
- **Orden y sincronización:** leída `ORDEN_ACTUAL.md` (008) desde `main` y el protocolo; la rama se sincronizó con `origin/main` y con `origin/claude/fase-01-investigacion` por merge sin conflictos. Leídos `GUION_V04.md`, `AUDITORIA_DIRECCION_007.md`, `EVALUACION_PIPER_PRODUCTOR.md`, `EVALUACION_CHATTERBOX.md`, `EVALUACION_TIEMPOS_V04.md`, `DICTAMEN_DIRECCION.md`, `FUENTES.md` y `ARQUITECTURA_ARTISTICA.md`.
- **Entregado (todo propuesta pendiente de dirección, sin imágenes ni voz generadas):** biblia visual, fichas de personajes, escenarios, storyboard de **17 planos / 1440 fotogramas** con montaje P1 (0, 5, 14,75, 22,5, 30,75, 40,25, 44, 54, 60 s), **34 recursos** con prompts, semillas, tamaños y criterios, esquema visual del storyboard y plan de locución con Chatterbox.
- **Drive:** ruta unificada a `fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya`. El 16/16 es **reportado por el productor**; Claude no lo reprodujo.
- **Pruebas:** 131 pasaron, 0 fallaron (114 anteriores + 17 nuevas).

## Restricciones cumplidas
No se contrató ningún servicio, no se instaló Chatterbox, no se usó RunPod, no se fusionó la PR #2, no se tocó ningún otro repositorio ni remoto, no se generó ninguna imagen de IA ni voz, no se modificó `GUION_V04.md`, 44/10/6 sigue provisional y el crédito es «Una producción de GLOBALT EU».

## Archivos
| Archivo | Contenido |
|---|---|
| `03-storyboard/BIBLIA_VISUAL.md` | Intención, reglas de prudencia, paleta, luz, cámara 2.5D, continuidad, supuestos visuales V-01…V-07 |
| `04-personajes/FICHAS_PERSONAJES.md` | C01 niño de 12 años (recreación interpretativa), C02 padre, C03–C05; vestuario; criterios |
| `05-escenarios/ESCENARIOS.md` | E01–E09, iluminación, criterios |
| `03-storyboard/STORYBOARD_V04_P1.md` (generado) | Plano por plano: fotogramas, plano, ángulo, cámara, capas, luz, transición, rótulos, continuidad, prudencia |
| `03-storyboard/esquemas/hoja_storyboard.png` | Esquema de composición (no es arte final) |
| `03-storyboard/PROMPTS_RECURSOS.md` (generado) | Prompt global, negativo, prompt y semilla por recurso |
| `03-storyboard/LISTA_RECURSOS.md` (generado) | Tamaños, alfa, profundidad, paralaje, criterios comunes, plantilla de registro |
| `03-storyboard/datos/{estilo,storyboard_v04_p1,recursos}.json` | Datos canónicos |
| `tools/storyboard/generar_storyboard.py` | Valida y genera los documentos derivados |
| `06-audio/PLAN_LOCUCION_CHATTERBOX.md` | Plan por bloques, parámetros, pronunciación, tomas, criterios y validación de licencia |
| `00-direccion/LICENCIAS.md`, `DRIVE.md`, `MANIFIESTO_ASSETS.json`, `FUENTES.md`, `DECISIONES.md` (D-027 a D-030) | Actualizados |
| `tools/drive.py`, `tools/pruebas/drive_real.sh`, `ejecutar_pruebas.sh`, `09-auditoria/pruebas-orden008.txt` | Ruta de Drive, pruebas nuevas e informe |

## Comandos y pruebas
- `python3 -I tools/storyboard/generar_storyboard.py --comprobar` y sin argumento (genera documentos y esquema).
- `bash tools/pruebas/ejecutar_pruebas.sh`: **131 pasaron, 0 fallaron**. Las 17 nuevas comprueban planos contiguos y 1440 f, recursos existentes, etiqueta de IA, límites de cámara, cobertura de bordes, nitidez frente al zoom, prompts sin violencia ni retratos, contraste ≥ 7:1, etiqueta de 58–64 px, documentos derivados al día y ruta de Drive; 11 casos negativos confirman que cada error se detecta.

## Resultados clave
- El montaje P1 encaja en 17 planos sin tocar el texto; el último plano es la tarjeta sin etiqueta de IA.
- La prudencia está en los datos y se valida: ningún prompt puede contener violencia, nombres propios ni «portrait of».
- Todo lo no respaldado por fuentes figura como **supuesto visual** (BIBLIA §7, FUENTES): vestuario, arquitectura, noche y antorchas, plaza, documentos recreados.

## Limitaciones
1. **No se generó ninguna imagen ni voz:** la herramienta de generación y su licencia no están decididas; los prompts no se han probado.
2. **No verifiqué fuentes ni licencias** (acceso web bloqueado; no se leen repositorios ajenos): la licencia exacta de Chatterbox, del modelo multilingüe y de la voz de referencia **sigue pendiente**.
3. No tengo el WAV de referencia: solo registré su hash; no sé de quién es la voz ni si hay autorización.
4. Parámetros de Chatterbox: uso efectivo en la demo sin confirmar.
5. Vestuario y arquitectura son convención visual sin contraste con fuentes iconográficas.
6. La etiqueta de 60 px y la tarjeta final siguen sin inspección en celulares reales. Tipografía provisional.
7. Drive real: 16/16 según el productor; no reproducido.
8. El esquema usa formas básicas; da composición, no estilo.

## Errores
Un fallo propio: el comprobador marcó «textured» como texto en un prompt; corregido con una expresión de palabra completa antes de generar. Sin otros errores.

## Pendientes y decisiones de dirección
- Aprobar o corregir biblia, fichas, escenarios, storyboard, lista de recursos y prompts.
- Elegir herramienta gratuita de generación (y dónde se ejecuta, sin servidor de producción ni RunPod) y verificar su licencia.
- Productor: confirmar parámetros usados, autorización de la voz de referencia y licencias de §9 del plan de locución; ejecutar la prueba de bloques.
- Confirmar rótulos opcionales (nombre del padre, «según ese relato») y tipografía.
- Decidir si se usa el facsímil auténtico (derechos) y qué contraste iconográfico se exige al vestuario.
- Mantener PR #2 abierta hasta su integración.
