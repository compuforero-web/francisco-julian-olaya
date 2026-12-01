# PAQ-01 — Primer paquete de producción artística: protagonista C01 y escenario E05

> **Generado** por `tools/storyboard/generar_storyboard.py` desde `03-storyboard/datos/recursos.json`. **ChatGPT (dirección) genera y aprueba el arte;** Claude solo prepara especificaciones, instrucciones de integración y la verificación técnica. No se contrata ningún servicio, no se usa RunPod y no se instala nada en el servidor. Las 131 pruebas del repositorio verifican datos y scripts: **no equivalen a una verificación artística**.

## 1. Alcance
Siete recursos: la hoja de modelo y las tres piezas 2.5D del protagonista **C01** (niño de 12 años, recreación interpretativa) y las tres capas del escenario **E05** (interior humilde con umbral y vela). Planos de prueba: P07, P09, P10.

Criterios provisionales aprobados por dirección (Orden 009): paleta (`estilo.json`), esquema de capas y etiqueta de recreación con IA. El rostro es **interpretativo**: se permiten rasgos parciales y expresivos (boca firme, un ojo con luz), **nunca** presentados como retrato auténtico. La noche, la vivienda y el vestuario son **ambientación interpretativa**, no hechos documentados.

## 2. Orden de generación y dependencias
1. `R-C01-A` hoja de modelo → **aprobación de dirección** (fija rasgos, vestuario y proporciones).
2. `R-E05-L1`, `R-E05-L2`, `R-E05-L3` (fondo, mesa y marco), con la luz de la vela a la derecha.
3. `R-C01-B`, `R-C01-D`, `R-C01-E` **usando la hoja aprobada como imagen de referencia** y la misma luz de E05.
4. Verificación técnica y previsualización (§6), y aprobación final.

## 3. Recursos, dimensiones y alfa
| ID | Recurso | Objetivo (px) | Ancho mínimo aceptable | Alfa | Archivo | Carpeta Drive |
|---|---|---|---|---|---|---|
| R-C01-A | Hoja de modelo del niño (referencia, no se anima) | 3072×2048 | 1536 | RGB opaco | `R-C01-A.png` | 04-personajes |
| R-E05-L1 | Interior de casa humilde (fondo) | 3200×1800 | 2535 | RGB opaco | `R-E05-L1.png` | 05-escenarios |
| R-E05-L2 | Mesa y objetos domésticos | 3200×1800 | 1320 | RGBA | `R-E05-L2.png` | 05-escenarios |
| R-E05-L3 | Marco de puerta de primer plano | 3840×2160 | 3600 | RGBA | `R-E05-L3.png` | 05-escenarios |
| R-C01-B | Niño tres cuartos de espalda, cuerpo completo | 2048×3072 | 672 | RGBA | `R-C01-B.png` | 04-personajes |
| R-C01-D | Cabeza y hombros tres cuartos, rostro interpretativo parcialmente iluminado | 2048×2048 | 984 | RGBA | `R-C01-D.png` | 04-personajes |
| R-C01-E | Manos apretadas | 2048×1024 | 984 | RGBA | `R-C01-E.png` | 04-personajes |

Reglas: PNG 8 bits sRGB; misma relación de aspecto que el objetivo (±1 %); si la herramienta entrega menos píxeles, se puede **ampliar con una herramienta gratuita y local** (registrándolo) siempre que el ancho final llegue al mínimo. Alfa real preferido; si la herramienta no lo ofrece, generar sobre **fondo plano `#FF00FF`** sin ese color en el sujeto y recortar. Bordes sin halo.

## 4. Prompts
Composición: `prompt = <sujeto>, <prompt global>`. Con herramientas sin campo de negativo, añadir al final «Avoid: » + el negativo global. La semilla solo aplica si la herramienta la admite; si no, se registra «no disponible» y se conserva el archivo aprobado con su hash.

**Prompt global**
```
historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```
**Negativo global**
```
photorealistic face, identifiable real person, portrait of a named person, explicit violence, blood, wounds, weapons being fired, execution scene, gore, torture, text, letters, watermark, signature, logo, modern objects, anachronistic clothing, heraldic emblems, flags with invented symbols, military insignia with invented details, nudity, caricature, anime, cartoon, 3d render look, extra fingers, deformed hands
```

### R-C01-A · Hoja de modelo del niño (referencia, no se anima)
Tamaño objetivo 3072×2048 · RGB opaco · semilla 8160026
```
character model sheet of a 12-year-old rural boy of early 19th century New Granada, simple undyed cotton shirt, rough wool poncho, rolled trousers, bare feet or rope sandals; three views (back, three-quarter, side); stylized painterly face with a few expressive features (firm closed mouth, serious eyes) partly shaded by a straw hat brim, clearly an interpretive illustration and not a likeness; neutral flat grey background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L1 · Interior de casa humilde (fondo)
Tamaño objetivo 3200×1800 · RGB opaco · semilla 8160014
```
interior of a humble rural house at night, plastered adobe wall, small wooden shelf with simple clay pots, warm candle glow spilling from the right, dark blue shadows, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L2 · Mesa y objetos domésticos
Tamaño objetivo 3200×1800 · RGBA · semilla 8160015
```
rustic wooden table with a single lit candle in a clay holder and a clay cup, simple stool, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L3 · Marco de puerta de primer plano
Tamaño objetivo 3840×2160 · RGBA · semilla 8160016
```
dark rough wooden door frame and edge of an open door in the foreground, night blue darkness, transparent center, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-B · Niño tres cuartos de espalda, cuerpo completo
Tamaño objetivo 2048×3072 · RGBA · semilla 8160027
```
12-year-old rural boy seen three-quarter from behind, face partly turned toward the candle so only a stylized hint of cheek and jaw is visible, undyed cotton shirt, rough wool poncho, rolled trousers, candle light from the side, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-D · Cabeza y hombros tres cuartos, rostro interpretativo parcialmente iluminado
Tamaño objetivo 2048×2048 · RGBA · semilla 8160028
```
head and shoulders of a 12-year-old rural boy in three-quarter view, stylized painterly face partially lit with a few expressive features (firm closed mouth, one eye catching the candlelight), straw hat brim shading the upper face, candle rim light, interpretive illustration and not a likeness, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-E · Manos apretadas
Tamaño objetivo 2048×1024 · RGBA · semilla 8160029
```
a boy's clasped small hands tightly together, undyed cotton sleeves, candle rim light, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

## 5. Integración 2.5D (Remotion, más adelante)
Orden de apilado (de lejos a cerca) y movimiento por plano. El desplazamiento de cada capa es `recorrido de cámara × paralaje`; solo zoom de acercamiento.

| Plano | Capas (lejos → cerca) | Zoom | Paneo (% ancho) |
|---|---|---|---|
| P07 | R-E05-L1 (z 80, paralaje 0,2) → R-E05-L2 (z 40, paralaje 0,5) → R-C01-B (z 25, paralaje 0,6) → R-E05-L3 (z 10, paralaje 1,0) | 1.0→1.2 | 0→0 |
| P09 | R-E05-L1 (z 80, paralaje 0,2) → R-C01-D (z 25, paralaje 0,6) → R-C01-E (z 20, paralaje 0,7) → R-E05-L3 (z 10, paralaje 1,0) | 1.05→1.2 | 0→0 |
| P10 | R-E05-L1 (z 80, paralaje 0,2) → R-E05-L2 (z 40, paralaje 0,5) → R-E05-L3 (z 10, paralaje 1,0) | 1.0→1.08 | 0→2 |

Anclaje (centro de la pieza sobre el lienzo de 1920×1080, en % ancho/alto) y tamaño de colocación (`cubre_px`):

| Recurso | Anclaje | Ancho sobre el lienzo (px) |
|---|---|---|
| R-E05-L1 | 50 %, 50 % | 2112 |
| R-E05-L2 | 68.65 %, 63.89 % | 1100 |
| R-E05-L3 | 50 %, 50 % | 3000 |
| R-C01-B | 37.68 %, 55.74 % | 560 |
| R-C01-D | 50.0 %, 63.89 % | 820 |
| R-C01-E | 50.0 %, 93.06 % | 820 |

Reglas de integración:
- Las capas viven en Drive (`fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya`), no en GitHub; se descargan con `tools/drive.sh bajar` y se referencian por `staticFile` en la composición.
- Efectos por código, no en las imágenes: vela y parpadeo, bruma, polvo, grano, viñeta, etiqueta de IA (44 px, esquina superior derecha), rótulos y subtítulos.
- Animación de C01: respiración ≤ 6 px, leve giro de cabeza y paralaje; sin sincronía labial. Cabeza (D), cuerpo (B) y manos (E) se mueven por separado; el punto de unión de cabeza y cuerpo debe quedar tapado por el cuello de la ruana.
- Continuidad: vela a la derecha, misma puerta y mismo vestuario que la hoja aprobada.

## 6. Verificación técnica y previsualización
Colocar los PNG como `<ID>.png` en una carpeta local (por ejemplo `entrega/PAQ-01/`) y ejecutar:
```bash
python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta entrega/PAQ-01 --registro entrega/PAQ-01/registro.json
```
Comprueba existencia, formato, dimensiones, alfa, recorte limpio y SHA-256, y escribe el registro. Previsualización de un plano (inicio y fin del movimiento de cámara) para revisión de dirección:
```bash
python3 -I tools/storyboard/verificar_paquete.py --paquete PAQ-01 --carpeta entrega/PAQ-01 --previsualizar P07 --salida entrega/PAQ-01/previa_P07.png
```
La previsualización es una **comprobación de montaje**, no el render final; no sustituye la aprobación artística.

## 7. Criterios de aceptación
### Técnicos (automáticos)
1. Existe `<ID>.png`, PNG válido de 8 bits.
2. Dimensiones iguales al objetivo, o misma relación de aspecto (±1 %) con ancho ≥ mínimo aceptable.
3. Recursos con alfa: canal alfa real, ≥ 20 % de píxeles transparentes y ≤ 25 % de semitransparentes entre los no transparentes (sin halos); las piezas de personaje tienen las esquinas transparentes.
4. Recursos opacos: sin píxeles transparentes.
5. SHA-256 registrado; archivos ≤ 50 MB.

### Artísticos (los decide dirección)
1. Rostro interpretativo: rasgos parciales y expresivos permitidos, sin aspecto de retrato auténtico ni parecido con una persona real.
2. Vestuario y proporciones idénticos a la hoja aprobada en B, D y E; la luz de vela cae del mismo lado que en E05.
3. Sin texto, letras, marcas, símbolos heráldicos, armas, sangre ni anacronismos.
4. Paleta dentro de `estilo.json` (criterio provisional).
5. E05: sin personas; la vivienda es genérica y humilde, sin afirmar que sea la casa real; mesa y marco recortan limpio sobre el fondo.
6. Previsualización de P07, P09 y P10 sin bordes visibles ni cortes bruscos de luz.
7. Registro de herramienta, versión, fecha, parámetros, licencia y aprobador completo; aprobación expresa antes de subir a Drive con `aprobado_por_direccion` en el manifiesto.

## 8. Registro por recurso
```json
{"id": "R-C01-A", "herramienta": "", "version": "", "fecha": "", "parametros": {}, "semilla": null,
 "licencia_herramienta": "", "ampliacion": "", "sha256": "", "aprobado_por_direccion": false, "observaciones": ""}
```

