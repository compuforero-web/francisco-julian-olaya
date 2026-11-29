# Prueba provisional de locución — Orden 006

**Fecha:** 2026-11-29 · **Autor:** Claude Code
**Qué es:** una síntesis robótica (eSpeak NG, voz `es-la`) del texto de la **propuesta V03**, hecha **solo para medir la duración real** de la narración. **No es una voz profesional ni se propone como entrega.**

## 1. Parámetros
| Parámetro | Valor |
|---|---|
| Motor | `mespeak` 2.0.2 (eSpeak NG), GPL |
| Voz / variante | `es-la` (español latinoamericano) / `m3` (masculina) |
| Velocidad | 150 palabras/min del motor (también 130 y 175 para medir sensibilidad) |
| Tono | 40 |
| Texto | `06-audio/segmentos_locucion_v03.json` (ids p1–p6 y epílogo eC; alternativas eA, eB) |
| Pausa entre segmentos | 0,5 s (en la línea de tiempo, cada segmento arranca en su hueco) |
| Pista final | WAV PCM 16 bit, 48 kHz, mono, **60,000 s**, ganancia −4 dB (pico −4,0 dB) |
| SHA-256 de la pista | `839b4b70897538e08b7d1e8bf27e960f127a5a1150b76fff7772c8497a86744f` |

## 2. Cómo reproducir
```bash
cd tools/locucion && npm install
node sintetizar.js --segmentos ../../06-audio/segmentos_locucion_v03.json --salida /ruta/tmp --velocidad 150 --grupo principal,epilogo_c
python3 -I medir_locucion.py ../../06-audio/segmentos_locucion_v03.json /ruta/tmp
```
`reporte_medicion.py` regenera `06-audio/medicion_locucion.json`. El WAV **no se versiona** (`.gitignore`) y está registrado en `MANIFIESTO_ASSETS.json` como `local_temporal_no_subido`; se entrega a Edwin como descarga. Drive real sigue pendiente.

## 3. Resultados (duración real de cada segmento)
| Segmento | Hueco | 130 ppm | **150 ppm** | 175 ppm | Estimación por sílabas (4,5 / 5 sil/s) |
|---|---|---|---|---|---|
| p1 gancho | 6 s | 6,57 | **5,64** | 4,74 | 5,6 / 5,0 |
| p2 contexto | 10 s | 10,65 | **9,19** | 7,74 | 8,9 / 8,0 |
| p3 edad | 8 s | 8,22 | **7,04** | 5,93 | 6,4 / 5,8 |
| p4 negativa | 8 s | 8,17 | **7,00** | 5,87 | 6,9 / 6,2 |
| p5 impreso | 10 s | 10,95 | **9,47** | 8,00 | 9,3 / 8,3 |
| p6 cierre | 4 s | 2,73 | **2,33** | 1,95 | 1,8 / 1,6 |
| **Historia (suma + 5 pausas)** | **46 s** | 49,8 | **43,2** | 36,7 | — |
| Epílogo C | 8 s | 9,38 | **8,05** | 6,86 | 8,7 / 7,8 |
Fuente de todas las cifras: `06-audio/medicion_locucion.json`. A 130 ppm p2 (10,65 s) y p5 (10,95 s) desbordan su hueco de 10 s.

**Conclusiones**
- A 150 ppm la historia mide **43,2 s** (holgura 2,8 s) y el epílogo **8,05 s** (objetivo 8 s, rango 5–10 s). Todo encaja.
- La historia **deja de caber por debajo de ≈140 ppm equivalentes** (a 130 ppm: 49,8 s). Si el locutor real es más lento, habrá que recortar texto.
- El epílogo C queda dentro de 5–10 s a los tres ritmos (6,9 / 8,1 / 9,4 s). La opción A pasa de 10 s a 130 ppm (10,9 s) y la B queda bajo 5 s a 175 ppm.
- Las dos estimaciones (síntesis y sílabas a 4,5 sil/s) coinciden dentro de ≈5–7 %, lo que da confianza en el orden de magnitud, no en el acento ni la cadencia humana.
- Primera redacción del texto: 49,8 s de historia a 150 ppm (no cabía); se condensó hasta lo actual (iteración registrada en el JSON).

## 4. Limitaciones y errores
- **No puedo escuchar audio.** Verifiqué duración, pico (−4 dB), silencios y encaje por segmento; **no** verifiqué pronunciación, entonación ni cómo se leen «1816» o «7 de octubre».
- Un humano tiene otra cadencia; el eSpeak es plano y su «ppm» no equivale a la de un locutor.
- Error mío corregido durante la prueba: una primera pista mezcló por error las tres variantes de epílogo y saturaba a 0 dB; se regeneró solo con la variante C y −4 dB.
- No se usó ningún servicio ni credencial; las voces neuronales no se pudieron descargar (ver `EVALUACION_VOCES.md`).
