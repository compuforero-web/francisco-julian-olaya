# Plan de locución con Chatterbox — Orden 008

**Estado:** plan; **no se ha generado ni escuchado ninguna voz.** El productor aprobó **el motor** Chatterbox tras escuchar una prueba expresiva y aportar una referencia; **no** aprobó una locución completa (Orden 008). Piper queda solo como temporización (`EVALUACION_PIPER_PRODUCTOR.md`: 4,6 y 4,8 sobre 10). No se instala Chatterbox en el servidor de producción (Ryzen 3 3200U, 5,7 GiB, contenedores activos), no se contrata nada y no se usa RunPod.

## 1. Quién ejecuta y dónde
Solo en el equipo que designe el productor, fuera del servidor de producción, con una persona escuchando. Claude entrega guion por bloques, parámetros y criterios; el productor devuelve los WAV (a Drive tras verificar SHA-256) y las calificaciones. Si no hay equipo con memoria suficiente, la decisión (hardware, locutor humano u otra opción gratuita) es de dirección.

## 2. Referencia de voz
| Dato | Valor |
|---|---|
| Archivo aportado por el productor | WAV de 9,84 s, mono, 24 kHz, PCM 16 bits |
| SHA-256 | `35d1693d3d54615fb553370de708c995b4ecf8ebf92c7bf7a0a2aef8464709a1` |
| Ubicación | Fuera de GitHub (`.gitignore` excluye `*.wav`); a Drive `06-audio` con hash en `MANIFIESTO_ASSETS.json` tras confirmar el archivo |
| **Pendiente** | Confirmar **de quién es la voz** (no se usa si es de un tercero sin autorización) y que existe **autorización expresa y por escrito** para clonarla y usarla en la pieza y su distribución; Claude no tiene el archivo ni esa información |

**Regla (Orden 009):** no se clona la voz de un tercero sin autorización. Si no hay autorización expresa y escrita de la persona de la referencia, se usa la **voz predeterminada autorizada** del motor (si su licencia lo permite) o se elige otra opción.

## 3. Parámetros
Sugeridos por la orden: `exaggeration = 0,65`, `cfg_weight = 0,30`, `temperature = 0,70`. **Su uso efectivo en la demo no está confirmado**; el productor debe indicar con qué valores se hizo. Se propone una rejilla pequeña por bloque: exaggeration {0,50; 0,65}, cfg {0,30}, temperature {0,70}; se registra semilla, versión y hash del modelo.

## 4. Bloques de locución (texto V04 intacto)
| Bloque | Texto | Hueco P1 | Estimación eSpeak a 150 ppm (solo temporización) | Intención |
|---|---|---|---|---|
| b1 | ¿Por qué La Mesa recuerda a un niño de hace más de dos siglos? | 0–5 s | 4,56 s | Pregunta serena; sube ligeramente al final |
| b2 | En 1816, la Reconquista española perseguía a los patriotas. Entre ellos, José Antonio Olaya. | 5–14,75 s | 9,19 s | Contexto; pausa breve antes de «Entre ellos» |
| b3 | Según el informe de Daniel Arias Argáez, su hijo Francisco Julián tenía apenas doce años. | 14,75–22,5 s | 6,88 s | Atribución clara; «apenas» con énfasis suave |
| b4 | Las autoridades buscaban a su padre. El niño se negó a revelar su escondite, según ese relato. | 22,5–30,75 s | 7,60 s | «según ese relato» baja de tono: es atribución, no certeza |
| b5 | Un registro realista consigna la ejecución de Olaya y Andrés Quijano el siete de octubre de 1816. | 30,75–40,25 s | 8,63 s | Tono documental, sin dramatizar la ejecución |
| b6 | Hoy, La Mesa conserva su memoria. | 40,25–44 s | 2,80 s | Cálido, cierre |
| b7 | El registro realista lo presenta como teniente. Su trayectoria militar y la fecha exacta de su muerte siguen en discusión. | 44–54 s | 9,50 s | Neutro, de epílogo documental |
| b8 | (Tarjeta sin locución) | 54–60 s | — | Sin voz |
Las estimaciones son de un sintetizador de reglas y **no predicen** la duración de Chatterbox: la medición real decide si P1 (44/10/6) se mantiene. **No acelerar artificialmente la voz.** Si un bloque no cabe, la propuesta de ajuste de cortes va a dirección; el texto no se toca.

## 5. Pronunciación (a verificar escuchando)
| Término | Pronunciación esperada | Riesgo / comprobación |
|---|---|---|
| Olaya | o-LÁ-ya | Que no se lea «o-la-YA» |
| Argáez | ar-GÁ-es (bisílaba tónica en «gá») | Tilde en «Argáez»; revisar el hiato |
| Quijano | ki-JÁ-no | «qui» = /ki/ |
| Andrés Quijano | an-DRÉS ki-JÁ-no | Pausa mínima entre nombres |
| 1816 | «mil ochocientos dieciséis» | Escribir en letras en el texto de entrada si el motor lee mal la cifra |
| siete de octubre | sie-te de oc-TU-bre | — |
| La Mesa | la ME-sa | Sin pausa interna |
| Reconquista | re-con-KIS-ta | — |
| «teniente» | te-NIEN-te | — |
Si hace falta, se entrega un texto de entrada normalizado (cifras en letras), guardando el texto de V04 como canónico.

## 6. Pausas y ritmo
Pausa entre frases de un mismo bloque: 0,4–0,6 s. Colchón entre bloques: ≥ 0,4 s (P1 deja ≥ 0,44 s a 150 ppm). Ritmo sobrio; sin respiraciones sintéticas exageradas ni risas.

## 7. Toma, nombres y registro
- Mínimo 3 tomas por bloque. Nombre: `b{n}_t{toma}_e{exag}_c{cfg}_T{temp}_s{semilla}.wav` (mono 24 kHz → entrega final remuestreada a 48 kHz AAC en la mezcla).
- Registro por toma: motor y revisión exacta, parámetros, semilla, SHA-256 del WAV, duración, quién escuchó y calificación (naturalidad, pronunciación, tono, emoción, general, 1–10, como en la evaluación de Piper).
- Archivos a Drive `06-audio` con `tools/drive.sh`; no aprobar hasta que dirección escuche.

## 8. Criterios de aceptación
1. **Objetivo artístico ≥ 8 de 10** en naturalidad y en la valoración general según el productor (Orden 009; antes se proponía 7; Piper obtuvo 4–5).
2. Pronunciación correcta de todos los nombres de §5.
3. Cada bloque cabe en su hueco P1 con ≥ 0,4 s de colchón sin acelerar; si no, propuesta de ajuste a dirección.
4. Atribuciones («según el informe», «según ese relato», «registro realista») audibles y sin sonar a hecho.
5. Sin recortes, clics ni artefactos; nivel consistente entre bloques.
6. Licencia, marca de agua (si el modelo la inserta) y autorización de la voz documentadas.

## 9. Validación de la licencia exacta (pendiente)
Claude **no pudo consultar** `huggingface.co` (bloqueado por política en esta sesión) ni repositorios ajenos, así que **no verifica** ninguna licencia. Debe confirmarse con el texto vigente en la **revisión exacta** que se use:
| Verificación | Quién | Resultado |
|---|---|---|
| Licencia del código de Chatterbox (repositorio y versión/commit) | Productor o dirección | Pendiente |
| Licencia de los pesos del modelo multilingüe `ResembleAI/Chatterbox-Multilingual-es-mx-latam` (ficha del modelo, revisión exacta con hash) | Productor o dirección | Pendiente |
| ¿Permite uso comercial y distribución de audio generado? ¿Exige atribución? | Productor o dirección | Pendiente |
| Marca de agua del audio generado (¿existe, es obligatoria, es inaudible?) | Productor | Pendiente |
| Licencias de dependencias y de datos de entrenamiento relevantes | Productor | Pendiente |
| Autorización de la voz de referencia (§2) | Productor | Pendiente |
Registrar el resultado en `00-direccion/LICENCIAS.md` con URL, fecha y revisión. Hasta entonces el audio es **solo de prueba**.

Todos los textos de la tabla de §4 son literales de `GUION_V04.md` (comprobado por `tools/storyboard/generar_storyboard.py` para los bloques b1–b7; en esta tabla b7 se corrigió para incluir «realista»).

## 10. Alternativas si no se aprueba
Locutor humano colombiano (recomendado en `EVALUACION_VOCES.md`), u otro motor gratuito evaluado por escucha. Ninguna se contrata sin aprobación.
