# Evaluación de voces gratuitas en español — Orden 006

**Fecha:** 2026-11-29 · **Autor:** Claude Code · Sin servicios de pago, sin credenciales, sin RunPod.
**Nota:** no soy asesor legal; la columna de licencia es información técnica a confirmar por dirección antes de uso comercial.

## 1. Qué pude comprobar en esta sesión y qué no
| Hecho | Estado |
|---|---|
| Motor **Piper** (`piper-tts` 1.8.0, PyPI) se instala | **Verificado.** Licencia declarada: GPL-3.0-or-later (`pip show`) |
| Descarga de **voces** de Piper (alojadas en `huggingface.co`) | **Bloqueada**: el proxy de la sesión respondió *403 Forbidden (no rule or network setting allows this host)*. Es una política de red; **no la rodeé** |
| Paquete npm **mespeak** 2.0.2 (eSpeak NG en JavaScript) con voz `es-la` (español latinoamericano) incluida | **Verificado**: se instala y sintetiza. Licencia: GPL (README y `package.json`) |
| Otros motores/voces (Kokoro, XTTS, MMS, etc.) | **No verificados**: sus pesos están en sitios bloqueados. Lo que sigue sobre ellos viene de mi memoria y debe confirmarse en la ficha de cada modelo |

## 2. Opciones
| Opción | Calidad esperada | Licencia (ver nota) | Español colombiano/latino | ¿Probada? | Veredicto |
|---|---|---|---|---|---|
| **Locutor humano** (Edwin u otra persona con consentimiento escrito de uso comercial) | Profesional | Acuerdo con el locutor, sin costo | Colombiano real | No | **Recomendada para la versión final** |
| **eSpeak NG / mespeak**, voz `es-la` | Robótica, comprensible | GPL (software). La licencia del audio generado no la verifiqué | Latinoamericano genérico, no colombiano | **Sí** (ver `PRUEBA_LOCUCION.md`) | **Solo para medir duración**, no para el producto |
| **Piper** + voz neuronal en español (p. ej. variantes mexicanas o argentinas, según recuerdo) | Buena, natural | Motor GPL-3.0-or-later (verificado). **Cada voz tiene su propia licencia**: leer su ficha | Mexicano/argentino/español, no colombiano (de memoria) | **No**: voces inaccesibles | Candidata si se desbloquea el host |
| **Kokoro** (82 M parámetros) con voces en español | Buena (de memoria) | De memoria, pesos Apache-2.0; confirmar en su ficha | Español de España/México (de memoria) | **No** | Candidata si se desbloquea |
| Coqui **XTTS-v2** | Muy buena | De memoria, licencia **no comercial** (CPML) | Multilingüe | No | **Descartada** salvo confirmación contraria |
| **MMS-TTS** (Meta) español | Aceptable | De memoria, **CC-BY-NC** (no comercial) | Español | No | **Descartada** salvo confirmación contraria |
| TTS en la nube (Google, Azure, ElevenLabs, etc.) | Alta | De pago o con credenciales | Colombiano disponible en algunos | No | **Excluidas** por las restricciones de la orden |
Ninguna opción gratuita verificada ofrece acento **colombiano** propiamente dicho; para eso la vía realista es una voz humana.

## 3. Recomendación
1. **Versión final:** locutor humano colombiano con autorización por escrito para uso comercial; usar `06-audio/medicion_locucion.json` y `02-guion/PROPUESTA_V03_CLAUDE.md` §6 como guía de ritmo (≥140 ppm equivalentes para que la historia quepa en 46 s).
2. **Si dirección prefiere voz sintética:** permitir `huggingface.co` (y los hosts de descarga que indique su error) en la red de la sesión, o aportar los archivos de voz. Entonces verificaré la ficha de licencia de cada voz, generaré una prueba comparativa y mediré.
3. **Mientras tanto:** la pista provisional de eSpeak sirve para encajar tiempos y montaje, no como voz de entrega.

## 4. Pendiente de dirección
Elegir entre locutor humano o TTS; autorizar, si procede, el host de modelos; confirmar el criterio de licencia aceptable para el audio sintético.
