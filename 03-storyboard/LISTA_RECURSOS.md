# Lista de recursos visuales — tamaños y criterios de aceptación

> **Generado** por `tools/storyboard/generar_storyboard.py`. Todos los recursos están en estado `no_generado`. Ruta de destino en Drive tras aprobación: `fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya/` (`04-personajes`, `05-escenarios`).

## Criterios comunes de aceptación

1. Sin texto, letras, firmas, marcas de agua ni logotipos dentro de la imagen.
2. Rostros estilizados e interpretativos: se permiten rasgos parciales y expresivos (boca firme, un ojo con luz), nunca presentados como retrato auténtico ni con parecido a una persona real concreta.
3. Sin violencia explícita, sangre, armas disparadas ni símbolos heráldicos inventados.
4. Paleta dentro de la definida en estilo.json (desviación revisada a ojo por dirección).
5. Densidad de píxeles ≥ zoom máximo de los planos que la usan (verificada por tools/storyboard/validar_storyboard.py).
6. Capas con alfa: bordes limpios, sin halos; el recorte se revisa sobre fondo de contraste.
7. Registro de herramienta, versión, fecha, parámetros, semilla y licencia antes de aprobar.
8. Aprobación de dirección antes de pasar a producción definitiva (CLAUDE.md).

## Recursos

| ID | Recurso | Tipo | Objetivo (px) | Ancho mínimo aceptable | Alfa | z | Paralaje | Semilla | Planos | Carpeta Drive |
|---|---|---|---|---|---|---|---|---|---|---|
| R-E01-L1 | Cielo y bruma de amanecer | fondo | 2880×1620 | 2366 | no | 100 | 0,1 | 8160001 | P01 | 05-escenarios |
| R-E01-L2 | Cordillera lejana | capa | 3200×1800 | 2366 | sí | 80 | 0,25 | 8160002 | P01 | 05-escenarios |
| R-E01-L3 | Ladera con tejados lejanos | capa | 3200×1800 | 2366 | sí | 50 | 0,5 | 8160003 | P01 | 05-escenarios |
| R-E01-L4 | Vegetación de primer plano | capa | 3840×2160 | 2581 | sí | 10 | 1,0 | 8160004 | P01 | 05-escenarios |
| R-E02-L1 | Cielo de mañana a media tarde (gradiente cálido) | fondo | 2880×1620 | 2281 | no | 100 | 0,1 | 8160005 | P02 | 05-escenarios |
| R-E02-L2 | Fachadas del fondo | capa | 3200×1800 | 2281 | sí | 70 | 0,35 | 8160006 | P02 | 05-escenarios |
| R-E02-L3 | Calle y casas del plano medio | capa | 3200×1800 | 2281 | sí | 40 | 0,6 | 8160007 | P02 | 05-escenarios |
| R-E02-L4 | Muro de primer plano | capa | 3840×2160 | 2489 | sí | 10 | 1,0 | 8160008 | P02 | 05-escenarios |
| R-E03-L1 | Cielo de crepúsculo | fondo | 2880×1620 | 2218 | no | 100 | 0,1 | 8160009 | P03 | 05-escenarios |
| R-E03-L2 | Colinas del crepúsculo | capa | 3200×1800 | 2218 | sí | 70 | 0,3 | 8160010 | P03 | 05-escenarios |
| R-E03-L3 | Camino de tierra | capa | 3200×1800 | 2218 | sí | 30 | 0,6 | 8160011 | P03 | 05-escenarios |
| R-E04-L1 | Muro de adobe nocturno | fondo | 2880×1620 | 2239 | no | 80 | 0,2 | 8160012 | P04, P08 | 05-escenarios |
| R-E04-L2 | Puerta de madera | capa | 3200×1800 | 2239 | sí | 40 | 0,6 | 8160013 | P04, P08 | 05-escenarios |
| R-E05-L1 | Interior de casa humilde (fondo) | fondo | 3200×1800 | 2535 | no | 80 | 0,2 | 8160014 | P05, P07, P09, P10 | 05-escenarios |
| R-E05-L2 | Mesa y objetos domésticos | capa | 3200×1800 | 2535 | sí | 40 | 0,5 | 8160015 | P05, P07, P10 | 05-escenarios |
| R-E05-L3 | Marco de puerta de primer plano | capa | 3840×2160 | 2765 | sí | 10 | 1,0 | 8160016 | P05, P07, P09, P10 | 05-escenarios |
| R-E06-D01 | Hoja recreada sin texto | documento | 3840×2160 | 2429 | no | 30 | 0,5 | 8160017 | P06, P11, P12, P15, P16 | 05-escenarios |
| R-E06-D02 | Mesa de madera con tintero | fondo | 2880×1620 | 2429 | no | 90 | 0,1 | 8160018 | P06, P11, P12, P15, P16 | 05-escenarios |
| R-E06-D03 | Mano anónima con pluma | capa | 2048×1024 | 704 | sí | 20 | 0,8 | 8160019 | P06, P11 | 05-escenarios |
| R-E07-L1 | Cielo frío de amanecer | fondo | 2880×1620 | 2324 | no | 100 | 0,1 | 8160020 | P13 | 05-escenarios |
| R-E07-L2 | Fachadas alrededor de la plaza | capa | 3200×1800 | 2324 | sí | 60 | 0,35 | 8160021 | P13 | 05-escenarios |
| R-E07-L3 | Suelo de plaza vacío | capa | 3200×1800 | 2324 | sí | 20 | 0,7 | 8160022 | P13 | 05-escenarios |
| R-E08-L1 | Cielo de tarde dorada | fondo | 2880×1620 | 2281 | no | 100 | 0,1 | 8160023 | P14 | 05-escenarios |
| R-E08-L2 | Edificios de la plaza actual | capa | 3200×1800 | 2281 | sí | 60 | 0,35 | 8160024 | P14 | 05-escenarios |
| R-E08-L3 | Suelo y árboles de la plaza actual | capa | 3200×1800 | 2281 | sí | 20 | 0,7 | 8160025 | P14 | 05-escenarios |
| R-C01-A | Hoja de modelo del niño (referencia, no se anima) | personaje | 3072×2048 | 1536 | no | 0 | 0,0 | 8160026 | referencia | 04-personajes |
| R-C01-B | Niño tres cuartos de espalda, cuerpo completo | personaje | 2048×3072 | 840 | sí | 25 | 0,6 | 8160027 | P07 | 04-personajes |
| R-C01-D | Cabeza y hombros tres cuartos, rostro interpretativo parcialmente iluminado | personaje | 2048×2048 | 1080 | sí | 25 | 0,6 | 8160028 | P09 | 04-personajes |
| R-C01-E | Manos apretadas | personaje | 2048×1024 | 720 | sí | 20 | 0,7 | 8160029 | P09 | 04-personajes |
| R-C02-A | Hoja de modelo del padre (referencia) | personaje | 3072×2048 | 1536 | no | 0 | 0,0 | 8160030 | referencia | 04-personajes |
| R-C02-B | Hombre adulto de espaldas en contraluz | personaje | 2048×3072 | 874 | sí | 25 | 0,6 | 8160031 | P05 | 04-personajes |
| R-C03-A | Siluetas de autoridades junto a la puerta | personaje | 3072×2048 | 1484 | sí | 35 | 0,55 | 8160032 | P04, P08 | 04-personajes |
| R-C03-B | Jinetes lejanos en silueta | personaje | 3072×1536 | 1260 | sí | 60 | 0,3 | 8160033 | P03 | 04-personajes |
| R-C05-A | Pobladores actuales en silueta | personaje | 3072×2048 | 1620 | sí | 30 | 0,6 | 8160034 | P14 | 04-personajes |

Total: **34 recursos**. Estimación **sin comprimir** ≈ 707 MB (los PNG pesan menos). Todo va a Drive; GitHub solo guarda datos y documentos.

## Reglas de tamaño y cobertura (verificadas por el script)
- **Cobertura de bordes:** `cubre_px ≥ 1920 + 2 × recorrido_de_paneo_px × paralaje`. Con el paneo máximo de las reglas (6 %) y paralaje 1,0 serían 1920 + 2 × 115 = 2150 px; las capas cercanas cubren 2304 px.
- **Nitidez:** `ancho_del_archivo / cubre_px ≥ zoom_máximo` de los planos que la usan (≥ 1,2 para los primeros planos).
- **Solo acercamiento:** nunca se aleja la cámara por debajo de 1,00 para no mostrar bordes.
- **Efectos por código (no son imágenes):** bruma, polvo, luz de vela y antorchas, grano, viñeta, fundidos, tipografía de rótulos, subtítulos, etiqueta de IA y tarjeta final.

## Plantilla de registro por recurso (rellenar al generar)
```json
{"id": "R-E01-L1", "herramienta": "", "version": "", "fecha": "", "parametros": {}, "semilla": 0,
 "licencia_herramienta": "", "sha256": "", "aprobado_por_direccion": false, "observaciones": ""}
```

