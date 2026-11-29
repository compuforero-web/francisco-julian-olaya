# Evaluación de tiempos del guion V04 — Orden 007

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Guion:** `02-guion/GUION_V04.md` (intacto; aprobado narrativamente por dirección, tiempos pendientes).
**Método:** síntesis provisional eSpeak NG (voz `es-la`), **solo para temporización**, a 130, 150 (ritmo sobrio de referencia) y 175 ppm; estimación independiente por sílabas. V04 pide no acelerar artificialmente la voz: 175 ppm se mide solo como sensibilidad. Datos: `07-animacion/src/datos/guion_v04.json`, `06-audio/segmentos_locucion_v04.json`. Un locutor humano debe medirse de nuevo.

## 1. Resultado por bloque (huecos literales de V04)
| Bloque | Hueco | 130 ppm | **150 ppm** | 175 ppm | Sobra a 150 | Sílabas (est. 4,5 sil/s) | ¿Cabe a 150? |
|---|---|---|---|---|---|---|---|
| b1 Gancho | 5 s (00–05) | 5,29 | **4,56** | 3,84 | +0,44 | 20 (4,4 s) | Sí, justo |
| b2 Contexto 1816 | 8 s (05–13) | 10,65 | **9,19** | 7,74 | **−1,19** | 40 (8,9 s) | **No** |
| b3 Padre e hijo | 9 s (13–22) | 8,06 | **6,88** | 5,85 | +2,12 | 32 (7,1 s) | Sí |
| b4 La búsqueda | 10 s (22–32) | 8,86 | **7,60** | 6,40 | +2,40 | 35 (7,8 s) | Sí |
| b5 El registro | 10 s (32–42) | 10,01 | **8,63** | 7,38 | +1,37 | 42 (9,3 s) | Sí |
| b6 Memoria hoy | 4 s (42–46) | 3,29 | **2,80** | 2,33 | +1,20 | 11 (2,4 s) | Sí |
| b7 Epílogo | 8 s (46–54) | 10,96 | **9,50** | 8,02 | **−1,50** | 42 (9,3 s) | **No** |
| Historia (b1–b6) | 46 s | 46,16 | **39,66** | 33,54 | — | — | Sí en conjunto |
Fuente de las cifras: sección `v04` de las mediciones (`06-audio/medicion_locucion_v04.json`, generado con `tools/locucion/reporte_v04.py`).

## 2. Diagnóstico
1. **El problema no es la cantidad de texto, sino el reparto de los cortes.** En conjunto la voz suma 49,2 s a 150 ppm y V04 dispone de 54 s (46 + 8): sobran 4,8 s. Pero b2 y el epílogo se desbordan mientras b3, b4, b5 y b6 sobran entre 1,2 y 2,4 s.
2. **En el animatic literal** (cortes de V04, voz en cadena natural) esto produce: la locución de b2 se mete 1,2 s en el bloque b3; la voz de b3 llega 1,5 s tarde; el epílogo invade 1,5 s la tarjeta final.
3. **Sensibilidad:** a 130 ppm no cabe ni en conjunto (57,1 s frente a 54 s). El punto de equilibrio está en ≈143 ppm equivalentes (voz + 6 pausas de 0,4 s ≤ 54 s). Un locutor más lento obligaría a recortar texto.
4. **Recortar palabras sueltas no basta.** Medido a 150 ppm: b2 sin «española» 8,51 s; b2 con «los realistas» 8,49 s; epílogo sin «exacta» 8,85 s; epílogo «La trayectoria y la fecha de su muerte…» 8,34 s; epílogo con «Un registro» 8,96 s. **Ninguna llega a 8 s** con margen.

## 3. Opciones para el director (no se aplica ninguna a V04)
| Opción | Qué cambia | Efecto a 150 ppm | Costo editorial |
|---|---|---|---|
| **P1 — reasignar cortes** (recomendada) | **Solo los tiempos**: b1 0–5; b2 5–14,75; b3 14,75–22,5; b4 22,5–30,75; b5 30,75–40,25; b6 40,25–44; **epílogo 44–54 (10 s)**; tarjeta 54–60 | Todo cabe, con pausas ≥ 0,44 s; epílogo 9,50 s (dentro del rango 5–10 s de la adenda 006-A); historia 44 s en vez de 46 | Ninguno en el texto. Mueve 2 s del reparto 46/8 a 44/10; **requiere su aprobación** |
| P2 — recortar texto y mantener 46/8/6 | Quitar palabras (p. ej. «española», «exacta») | Sigue sin caber (8,3–9,0 s) | Pierde matices y aun así no cumple; necesitaría cortes mayores |
| P3 — locutor más rápido (≈175 ppm) | Ritmo | Cabe justo (epílogo 8,02 s) | V04 pide no acelerar; suena apresurado |
| P4 — acortar la tarjeta final | 6 s → 4,5 s | Cabe el epílogo | La legibilidad de la tarjeta ya es justa (Orden 006) |
**Recomendación:** P1. Está implementada como variante «ajustado P1» del animatic para que pueda verse; **no es V04**.

## 4. Trazabilidad de V04 a fuentes (según dirección)
Las lecturas son de dirección (`AUDITORIA_DIRECCION_006.md`, `DICTAMEN_DIRECCION.md`); **Claude no las ha verificado**.
| Bloque | Afirmación | Respaldo según dirección |
|---|---|---|
| b1 | «más de dos siglos»; La Mesa recuerda | 1816→2026; H04 Alcaldía de La Mesa (memoria institucional) |
| b2 | Reconquista persiguiendo patriotas; José Antonio Olaya | Contexto general (sin fila propia); BHA 248 (Arias) y Banco de la República para el padre |
| b3 | Edad de doce años según el informe de Arias | BHA 248 pp. 148–149 (12 años 3 meses, atribuida por Arias); su fuente, Lara Cortés (1911), no recuperada |
| b4 | Buscaban al padre; el niño se negó, «según ese relato» | BHA 248 (Arias); Banco de la República (secundaria) |
| b5 | Registro realista consigna la ejecución de Olaya y Quijano el 7 de octubre de 1816 | BHA 222 p. 465 (PDF índice 65): nombre completo, rango atribuido, ejecución de ambos bajo 7 de octubre |
| b6 | La Mesa conserva su memoria | H04 |
| b7 | El registro realista lo presenta como teniente; trayectoria militar y fecha exacta en discusión | BHA 222 p. 465 (rango atribuido); BHA 248: discrepancia interna 7 frente a 17 de octubre; imputaciones realistas no son hechos |

## 5. Observaciones sobre V04 (sin sustituirlo)
- Las dudas que planteé en la Orden 006 sobre la línea 34–44 quedan resueltas por la inspección de dirección (nombre completo, ejecución y rango atribuido en BHA 222 p. 465).
- b4 coloca la atribución al final («según ese relato»): correcto, pero el locutor debe cuidar que no suene a hecho antes de llegar a ella.
- b3 («apenas doce años») y b7 («teniente») conviven por diseño: el epílogo resuelve esa tensión como discusión documentada.
- Pronunciación a cuidar: Argáez (ar-GÁ-ez), Quijano (ki-JÁ-no), Olaya (o-LÁ-ya), «mil ochocientos dieciséis», «siete de octubre».
- V04 no representa violencia explícita; el animatic usa solo formas.
