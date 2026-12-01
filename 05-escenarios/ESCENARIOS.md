# Escenarios — Orden 008

**Estado:** diseño conceptual, propuesta pendiente de aprobación. Sin imágenes generadas. Datos: `03-storyboard/datos/recursos.json`; capas, tamaños y prompts en `03-storyboard/LISTA_RECURSOS.md` y `PROMPTS_RECURSOS.md`.
Principio: **históricamente prudentes**. La noche, la vivienda humilde y los objetos son **ambientación interpretativa**, no hechos documentados (Orden 009). El escenario E05 forma parte del primer paquete de arte (`PAQUETE_PRODUCCION_01.md`). Ningún escenario reproduce un edificio real ni se afirma que sea La Mesa de 1816; las fuentes leídas no describen lugares (supuestos V-02, V-03, V-05, V-07 en `BIBLIA_VISUAL.md` §7).

| ID | Escenario | Tiempo | Planos | Descripción | Capas (z: lejos→cerca) | Prudencia |
|---|---|---|---|---|---|---|
| E01 | Ladera andina al amanecer | 1816 (amb.) | P01 | Bruma, cordillera y tejados lejanos | cielo → cordillera → ladera → vegetación | Pueblo sin identificar |
| E02 | Calle de pueblo genérica | 1816 (amb.) | P02 | Calle vacía, adobe y teja, luz que se calienta | cielo → fachadas → calle → muro | Sin letreros ni escudos |
| E03 | Camino rural al crepúsculo | 1816 (amb.) | P03 | Camino con jinetes en silueta y rótulo «1816» | cielo → colinas → camino (+ C03) | Sin banderas ni uniformes |
| E04 | Muro y puerta de noche | 1816 (amb.) | P04, P08 | Muro de adobe con sombras de antorchas | muro → puerta (+ C03) | Persecución solo por sombras |
| E05 | Interior humilde con umbral y vela | 1816 (amb.) | P05, P07, P09, P10 | Habitación sencilla, vela a la derecha, puerta | fondo → mesa → marco (+ C01/C02) | Sin escondite; sin familiares |
| E06 | Mesa de escribanía | 1816 / epílogo | P06, P11, P12, P15, P16 | Madera, tintero, hoja recreada sin texto | mesa → hoja → mano | No reproduce facsímil |
| E07 | Plaza vacía al amanecer | 1816 (amb.) | P13 | Elipsis respetuosa, sin objetos ni personas | cielo → fachadas → suelo | No indica lugar de la ejecución |
| E08 | Plaza contemporánea | Hoy | P14 | Tarde dorada, siluetas actuales | cielo → edificios → suelo (+ C05) | Sin monumento concreto (por verificar con H04) |
| E09 | Tarjeta de fuentes | Tarjeta | P17 | Texto sobre negro cálido, por código | — | Crédito «Una producción de GLOBALT EU» |

## Iluminación por escenario
E01/E07 frío con bruma · E02 transición a ocre · E03 crepúsculo · E04 antorcha sobre azul noche · E05 vela cálida · E06 ventana lateral · E08 dorada · E09 sin luz.

## Criterios de aceptación de escenarios
1. Ningún elemento legible (letreros, lápidas, banderas, escudos).
2. Capas separadas con alfa limpio y tamaños de `LISTA_RECURSOS.md`; sin bordes visibles con el paneo del storyboard (comprobado por `tools/storyboard/generar_storyboard.py`).
3. Paleta dentro de `estilo.json`; el arco frío→cálido respetado.
4. Sin personas identificables ni anacronismos en los escenarios de 1816 (cables, vidrio moderno, asfalto, plástico).
5. Aprobación de dirección antes de producción definitiva.
