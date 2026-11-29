# Auditoría del guion V02 — Orden 006 (con adenda 006-A)

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Base:** `01-investigacion/DICTAMEN_DIRECCION.md` (H01–H07) y `02-guion/GUION_V02.md`.
**Alcance y límite:** contrasto cada frase con lo que el dictamen dice haber leído. **No pude verificar el dictamen contra las fuentes** (acceso web bloqueado para mí; ver informe de la Orden 005). Donde digo «sin respaldo» o «riesgo» significa: *el dictamen no lo cubre con esas palabras*, no que el hecho sea falso.

## 1. Frase por frase
Veredictos: **OK**, **OK con ajuste** (cambiar atribución o palabra), **RIESGO** (puede afirmar más de lo respaldado), **SIN FILA** (contexto sin fuente registrada).

| Tiempo V02 | Frase | Respaldo en el dictamen | Veredicto | Ajuste sugerido |
|---|---|---|---|---|
| 00–06 | «En La Mesa, una historia de hace más de dos siglos todavía conserva el nombre de un niño.» | «Dos siglos»: 1816→2026 (210 años). «Conserva el nombre»: H04 (Alcaldía reconoce, lectura directa); H06 (colegio homónimo) solo indexado. «Niño»: la edad la atribuye Arias (H02) | **OK con reserva** | «Niño» aparece sin atribución 14 s antes de que se atribuya la edad; aceptable como gancho. No usar H06 hasta leerlo |
| 06–14 | «En 1816, la Reconquista española perseguía a quienes defendían la independencia de la Nueva Granada.» | El dictamen respalda el impreso realista de Santafé 1816 (H01), no esta frase de contexto | **SIN FILA** | Contexto general plausible; añadir fila de fuente de contexto en `FUENTES.md` o que dirección lo declare como contexto aceptado |
| 14–23 | «Entre ellos estaba José Antonio Olaya. Su hijo, Francisco Julián, tenía apenas doce años, según el historiador Daniel Arias Argáez.» | Padre: H02, H03. Edad 12 años 3 meses: H02 (Arias). Arias cita a Lara Cortés (1911), **artículo original no recuperado** | **OK con ajuste** | (a) El dictamen no califica a Arias de «historiador»: decir «según el informe de Daniel Arias Argáez». (b) «apenas» es editorial; (c) la edad depende de un solo relato, cuya fuente primaria no está recuperada: mantener «según» |
| 23–34 | «Los relatos históricos cuentan que las autoridades buscaban a su padre. Francisco Julián se negó a revelar dónde se ocultaba.» | H02 (negativa a revelar escondite), H03 (negativa a delatar; fuente secundaria) | **OK con ajuste** | «Los relatos históricos» es plural vago; los dos son secundarios y probablemente derivados. Atribuir: «según ese informe». No nombrar a Morillo ni a «tropas»: el dictamen lo excluye |
| 34–44 | «Un registro de la época consigna su muerte y la de Andrés Quijano el siete de octubre de 1816.» | H01: en el impreso oficial de Santafé 1816, reproducido en BHA 222 pp. 449 y 465, «constan Olaya y Quijano bajo 7 de octubre». Las imputaciones militares son afirmaciones **realistas** | **RIESGO** | (a) El dictamen no dice que el impreso «consigna la muerte» ni que traiga el nombre de pila «Francisco Julián»: verificar el facsímil p. 465. (b) «Registro de la época» oculta que el impreso es **realista**. Redacción respaldada: «Un impreso oficial realista de 1816 registra, bajo el 7 de octubre, los nombres de Olaya y Quijano». Alternativa si dirección confirma el texto del facsímil: «…consigna la muerte de…» |
| 44–55 | «Hoy, La Mesa recuerda sus nombres. Y el de Francisco Julián sigue vivo en la memoria de su pueblo.» | H04: reconoce a ambos y la plaza principal (memoria institucional, no acta) | **OK** (retórico) | «Sus nombres» es ambiguo (¿padre e hijo? ¿Olaya y Quijano?); válido en ambos casos. Mantener tono sobrio |
| 55–60 | «Título y créditos exactos: Edwin Forero - GLOBALT_ROBOTICS.» | — | **SUPERADO por 006-A** | Sustituir por «Una producción de GLOBALT EU» y fuentes (ver propuesta V03) |

## 2. Coherencia narrativa
1. **El título promete una causa que ninguna fuente respalda.** «El precio del silencio» sugiere que murió *por* callar. El dictamen documenta (a) la negativa a revelar el escondite (H02, H03, relato secundario) y (b) un impreso realista con nombres y fecha (H01), pero **no un vínculo causal documentado entre ambos**. V02 los yuxtapone sin conectar (bien). Recomiendo no añadir «por eso», «a cambio de» ni equivalentes.
2. **Tensión edad ↔ acusaciones militares.** Un niño de 12 años y «imputaciones militares» (H01) chocan. El dictamen no aclara si esas imputaciones apuntan a Francisco Julián, a su padre o a ambos. El epílogo debe evitar atribuirlas a una persona concreta hasta verificarlo.
3. **Discrepancia de fecha ya documentada** (H02: 7 de octubre frente a «noche del 16 y jornada siguiente»). El dictamen ordena no ocultarla: V02 no la menciona; la cubre el epílogo.
4. **Gancho, ritmo, cierre:** el gancho (nombre + dos siglos) funciona; cinco golpes narrativos en 55 s; el cierre «memoria de su pueblo» es emotivo pero seguro. Con 46 s hay que perder un golpe o fundir dos (ver V03).
5. **Excluido correctamente** por V02: rango, hazañas, últimas palabras, torturas, presencia materna, rostro. Los visuales también respetan H07 (retrato no auténtico).
6. **Etiqueta «recreación histórica mediante IA»:** V02 no dice dónde. Recomiendo una marca discreta permanente durante la historia, además de la tarjeta final, porque la tarjeta de 6 s ya está saturada (ver `09-auditoria/LEGIBILIDAD_TARJETA_FINAL.md`).

## 3. Duración: V02 no cabe en 46 s con ritmo sobrio
Medido con la misma síntesis provisional (detalle en `06-audio/PRUEBA_LOCUCION.md`):
| Ritmo (palabras/min equivalentes) | Narración V02 (111 palabras, 234 sílabas) + 5 pausas de 0,5 s |
|---|---|
| 130 | 62,1 s |
| 150 | 53,8 s |
| 175 | 45,9 s |
En los 55 s originales cabía a 150 ppm. En 46 s solo entra a ≥175 ppm y sin holgura: hay que condensar (ver `PROPUESTA_V03_CLAUDE.md`).

## 4. Pronunciación (para el locutor y para cualquier TTS)
| Palabra | Pronunciación esperada | Riesgo |
|---|---|---|
| Olaya | o-LÁ-ya | Confusión con José Olaya (Perú) en la mente del oyente, no en la pronunciación |
| Quijano | ki-JÁ-no | — |
| Argáez | ar-GÁ-ez (tres sílabas, acento en «gá») | Los TTS suelen leerlo mal |
| Antigüedades | an-ti-güe-DÁ-des | La diéresis |
| Cundinamarca | kun-di-na-MÁR-ka | — |
| 1816 / 7 de octubre | «mil ochocientos dieciséis» / «siete de octubre» | Para locutor humano, escribir las cifras con letras en el guion |
Nota: **no puedo escuchar audio**; no verifiqué la pronunciación de la prueba sintética, solo su duración.
