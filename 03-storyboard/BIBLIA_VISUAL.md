# Biblia visual — Orden 008

**Autor:** Claude Code · **Estado:** propuesta pendiente de aprobación de dirección · **Guion:** `02-guion/GUION_V04.md` (intacto) · **Montaje:** P1 provisional (44 / 10 / 6).
Datos canónicos: `03-storyboard/datos/estilo.json`. Este documento no afirma ningún hecho histórico nuevo: todo lo histórico remite a `FUENTES.md` (H01–H04, lectura de dirección); lo demás son **decisiones artísticas** y se registran como tales (sección 7).

## 1. Intención
Un recuerdo contado con sobriedad: un niño y su padre en una noche de 1816, narrados «según ese relato», y un cierre documental que reconoce la discusión histórica. Tono respetuoso, contenido, sin épica ni violencia. La imagen acompaña a la voz; nunca la contradice ni añade hechos.

## 2. Reglas de prudencia (obligatorias)
1. **Recreación interpretativa:** ningún rostro es retrato auténtico (H07: no se ha localizado ni acreditado ninguna imagen). Desde la Orden 009 se **permiten rasgos parciales y expresivos** (boca firme, un ojo con luz, mejilla y mandíbula) en un rostro estilizado y parcialmente iluminado; nunca nítido como un retrato ni presentado como el rostro real.
2. **Sin violencia explícita:** la ejecución no se muestra; P13 es una elipsis (plaza vacía). No se afirma el lugar de la ejecución.
3. **Sin invención biográfica:** no se muestran la madre ni otros familiares, hazañas, rangos, últimas palabras, torturas ni escondite (dictamen de dirección).
4. **Atribución visible:** los rótulos «según ese relato», «Informe de Daniel Arias Argáez (1934)», «Rango atribuido por el registro realista» y «Fecha registrada» llevan la atribución de V04 y del dictamen.
5. **Autoridades realistas** solo como siluetas anónimas, sin uniformes, banderas ni emblemas, hasta que exista fuente iconográfica verificada.
6. **Documentos recreados sin texto legible.** El facsímil auténtico (BHA 222 p. 465, BHA 248) solo se usa con derechos y aprobación; en ese plano se retira la etiqueta de IA y se acredita.
7. **No confundir** con José Olaya, el peruano. **No** usar «GLOBALT_ROBOTICS» en pantalla: crédito «Una producción de GLOBALT EU».
8. **Etiqueta permanente** «Recreación histórica con apoyo de IA» a 60 px (58–64 px), blanco cálido sobre negro cálido (contraste ≥ 7:1, calculado por el script), en el margen seguro inferior derecho; oculta solo en la tarjeta final y sobre facsímil auténtico. Pendiente: inspección en celulares reales (Orden 007).

## 3. Paleta
| Nombre | Hex | Uso |
|---|---|---|
| Papel viejo | `#E8DCC0` | Documentos |
| Sepia oscuro | `#3B2A1E` | Tinta, madera, sombras cálidas |
| Tierra ocre | `#A8794B` | Muros, caminos, luz cálida |
| Verde monte | `#4F5E3F` | Laderas |
| Azul noche | `#1C2A3F` | Escenas nocturnas |
| Azul bruma | `#7C93A8` | Amaneceres y lejanías |
| Luz de vela | `#E9A64B` | Velas, antorchas, tarde de hoy |
| Rojo teja | `#8A3F2B` | Tejados (acento mínimo) |
| Gris humo | `#5E5A55` | Piedra y suelo |
| Blanco cálido | `#F6F1E4` | Texto y subtítulos |
| Negro cálido | `#14100C` | Bandas, tarjeta final |
**Arco cromático:** frío de amanecer (P01–P02, P13) → crepúsculo ocre (P03) → noche azul con luz de vela (P04–P10) → papel y madera (P06, P11–P12, P15–P16) → dorado cálido del presente (P14) → negro (P17). Lo cálido es lo íntimo; lo frío, la distancia histórica.

## 4. Luz, textura y encuadre
- Luz natural o de vela, una sola fuente motivada por plano. Contraluz y sombra para ocultar rostros.
- Textura de papel y óleo suave; grano de película **por código** (leve, constante). Sin fotorrealismo de personas.
- Encuadres sobrios: planos generales para el lugar, medios y detalles para lo íntimo; el primer plano del niño (P09) es el único cercano y mantiene los ojos en sombra.
- Tipografía provisional DejaVu Sans (pendiente de dirección); rótulos pequeños, nunca sobre el rostro.

## 5. Cámara 2.5D (D-008)
Cámara virtual única; zoom solo de acercamiento entre 1,00 y 1,20; paneo ≤ 6 % del ancho; sin sacudidas; easing `easeInOutSine`; un movimiento principal por plano. Cada capa se desplaza `recorrido de cámara × paralaje` (fondo 0,1 → primer plano 1,0). Transiciones: fundido encadenado de 12 fotogramas por defecto (0,5 s), 18 f entre épocas (P14, P15), corte seco solo dentro de la secuencia de la noche (P08, P09) y fundido desde negro al inicio y a la tarjeta. Tabla por plano en `STORYBOARD_V04_P1.md`.

## 6. Continuidad
| Elemento | Regla |
|---|---|
| Vela | Siempre a la derecha del encuadre en E05; el lado de la luz sobre el niño no cambia |
| Puerta / muro | E04 (exterior) y E05 (interior) comparten la misma puerta; las autoridades siempre quedan fuera |
| Vestuario | Fijo por ficha (`04-personajes/FICHAS_PERSONAJES.md`) |
| Documentos | Mismo papel y mesa en P06, P11, P12, P15, P16; el texto se añade solo por código |
| Tiempo presente | Solo P14 (paleta dorada, siluetas actuales) |
| Etiqueta de IA | Posición y tamaño idénticos en P01–P16; oculta en P17 |

## 7. Registro de supuestos visuales (no son datos históricos)
| ID | Decisión artística | Estado |
|---|---|---|
| V-01 | Vestuario rural genérico (camisa de algodón, ruana de lana, sombrero) | Convención visual; verificar con fuentes iconográficas antes de producción definitiva |
| V-02 | Casas de adobe y teja, calles empedradas | Convención; no representa edificios reales de La Mesa |
| V-03 | Noche y antorchas para la persecución | Recurso narrativo; las fuentes leídas no detallan la escena |
| V-04 | Niño y padre de espaldas / en sombra | Evita afirmar rasgos |
| V-05 | Plaza vacía al amanecer como elipsis | No indica hora ni lugar de la ejecución |
| V-06 | Papel y mesa de escribanía recreados | No reproducen documentos reales |
| V-07 | Plaza actual sin monumento concreto | H04 menciona la plaza principal; falta verificar qué existe |
Cada uno está registrado en `FUENTES.md` como supuesto, no como hecho.

**Orden 009:** la noche, la vivienda, el vestuario y los objetos son **ambientación interpretativa**; ningún rótulo, locución ni documento los afirma como hechos. Se evita atribuirlos como datos históricos en cualquier texto del proyecto.

## 8. Criterios provisionales aprobados por dirección (Orden 009)
Se aprueban como **provisionales** la paleta (§3), el esquema de capas 2.5D (§5, `LISTA_RECURSOS.md`) y la etiqueta «Recreación histórica con apoyo de IA» (60 px). La estructura de 17 planos y 34 recursos es **planificación, no arte final**. Las pruebas automáticas (144) validan datos y scripts: **no equivalen a verificación artística**, que decide dirección sobre el arte generado.

## 9. Qué se aprueba y qué no
Se pide a dirección aprobar: estilo, paleta, reglas de prudencia, ficha de personajes, escenarios, storyboard, lista de recursos y prompts. **No se ha generado ninguna imagen** (la generación y la aprobación del arte corresponden a dirección: ChatGPT), ningún personaje definitivo ni ningún recurso; la herramienta de generación y su licencia siguen pendientes.
