# Fichas de personajes — Orden 008

**Estado:** diseño conceptual textual, **propuesta pendiente de aprobación de dirección**. No hay imágenes definitivas ni se han generado personajes (CLAUDE.md). Datos: `03-storyboard/datos/recursos.json` (C01–C05) y `estilo.json`.

**Primer paquete de arte:** C01 (hoja de modelo, cuerpo, cabeza, manos) en `03-storyboard/PAQUETE_PRODUCCION_01.md`; lo genera y aprueba dirección (ChatGPT).

## Principio común: recreación interpretativa
No existe un retrato auténtico localizado de Francisco Julián (H07: solo extractos indexados sobre un retrato, sin imagen ni autenticidad acreditada). Los personajes se diseñan como **recreación interpretativa**: la etiqueta «Recreación histórica con apoyo de IA» está visible y los rostros nunca se muestran nítidos. No se afirma parecido ni edad exacta del padre. **Orden 009:** el rostro se mantiene interpretativo, pero se permiten rasgos parciales y expresivos (estilizados, parcialmente iluminados), sin presentarlos como retrato auténtico.

## C01 — Francisco Julián Olaya, 12 años (recreación interpretativa)
| Campo | Diseño |
|---|---|
| Base histórica | «Doce años» es la edad **atribuida por Arias Argáez** (H02, informe de 1934; 12 años y 3 meses) y V04 la presenta «según el informe». Hijo de José Antonio (H02, H03). Negativa a revelar el escondite «según ese relato» (H02, H03) |
| Diseño (no histórico) | Niño delgado de unos doce años, de pie y complexión comunes, postura contenida; cabello corto oscuro bajo un sombrero de paja de ala ancha que sombrea el rostro |
| Vestuario (V-01, ambientación interpretativa, no dato) | Camisa de algodón sin teñir, ruana de lana basta, pantalón corto remangado, pies descalzos o alpargatas. Un único conjunto en todo el corto |
| Rostro | Estilizado y parcialmente iluminado: boca firme, un ojo con luz, mejilla y mandíbula; ala del sombrero sobre la parte alta; **no es un retrato nítido ni auténtico** |
| Lenguaje corporal | Quieto, mandíbula firme, manos apretadas (P09); no desafía ni habla: «se negó» lo dice la locución |
| Animación 2.5D | Capas: cuerpo (R-C01-B), cabeza (R-C01-D), manos (R-C01-E). Solo respiración sutil (≤ 6 px), leve giro de cabeza y paralaje; sin sincronía labial (no habla) |
| Recursos | R-C01-A hoja de modelo (referencia), R-C01-B, R-C01-D, R-C01-E |
| Planos | P07, P09 |
| No hacer | Sonreír, llorar de forma melodramática, armas, sangre, atribuirle palabras o hazañas, mostrarlo cerca de la ejecución |

## C02 — José Antonio Olaya (figura adulta genérica)
| Campo | Diseño |
|---|---|
| Base histórica | Padre de Francisco Julián; patriota perseguido en 1816 (V04; H01–H03). Edad, aspecto y rango **no constan** |
| Diseño (no histórico) | Hombre adulto de espaldas y en contraluz, ruana de lana y sombrero de ala ancha, en el umbral |
| Rostro | Nunca visible |
| Restricciones | Sin armas ni insignias; el «teniente» solo aparece como rótulo atribuido al registro realista (P15), no en el cuerpo del personaje |
| Recursos | R-C02-A (referencia), R-C02-B |
| Planos | P05 |

## C03 — Autoridades realistas (siluetas anónimas)
Siluetas planas por contraluz de antorcha (R-C03-A) y jinetes lejanos (R-C03-B). **Sin uniformes, banderas, emblemas, armas ni rostros** hasta contar con fuente iconográfica verificada. Planos P03, P04, P08.

## C04 — Mano de escribano
Mano adulta anónima con pluma, manga de lino liso, sin anillos ni sellos (R-E06-D03). Planos P06, P11.

## C05 — Pobladores actuales
Siluetas cálidas en la plaza de hoy, ropa informal contemporánea, sin rostros ni logotipos (R-C05-A). Plano P14.

## No se diseña
- **Andrés Quijano:** se nombra en el rótulo de P12 (H01) pero no se dibuja: no hay datos sobre él.
- **La madre y otros familiares:** sin respaldo (dictamen de dirección).
- **El escribano, soldados y verdugos como personas identificables.**

## Vestuario: ficha de continuidad
| Pieza | C01 | C02 |
|---|---|---|
| Sombrero | Paja, ala ancha, sombrea el rostro | Fieltro o paja, ala ancha |
| Torso | Camisa de algodón sin teñir | Camisa clara bajo la ruana |
| Abrigo | Ruana de lana basta (tierra ocre, `#A8794B`) | Ruana de lana oscura (sepia, `#3B2A1E`) |
| Pies | Descalzo o alpargatas | Alpargatas o botas rústicas |
Todo el vestuario es convención visual (V-01): **pendiente de contraste con fuentes iconográficas** antes de generar definitivos.

## Criterios de aceptación del personaje
1. Rostro interpretativo: rasgos parciales y expresivos permitidos; ningún aspecto de retrato auténtico ni parecido con persona real concreta.
2. Vestuario idéntico entre planos (comparación lado a lado).
3. Siluetas legibles a 360 p; contraste del personaje contra fondo ≥ 3:1 en los bordes.
4. Capas separables con bordes limpios y alfa; cabeza, torso y manos independientes.
5. Aprobación expresa de dirección antes de usarlo en producción.
