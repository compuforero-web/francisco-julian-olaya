# Prompts de generación de recursos visuales — Orden 008

> **Generado** por `tools/storyboard/generar_storyboard.py` desde `03-storyboard/datos/recursos.json` y `estilo.json`. **No se ha generado ninguna imagen.** La herramienta de generación está sin decidir: no se contratan servicios, no se usa RunPod y no se instala nada en el servidor de producción. Antes de generar, dirección debe aprobar herramienta, licencia y prompts.

## Cómo se compone cada prompt (reproducible)
1. `prompt = <sujeto del recurso>, <prompt global>`; el **negativo** es el global (más lo que añada la herramienta).
2. **Semilla** = 8 160 000 + posición del recurso en `recursos.json` (la tabla la lista). Con la misma herramienta, versión, parámetros y semilla debe repetirse el resultado; si la herramienta no es determinista, se registra y se conserva el archivo aprobado (hash en el manifiesto).
3. Tamaño en píxeles: el de la tabla (ancho × alto). Formato PNG 8 bits sRGB; los recursos con alfa se generan sobre fondo plano y se recortan, o se piden con transparencia si la herramienta la admite.
4. **Registro obligatorio por recurso**: herramienta, versión, fecha, parámetros (pasos, guía, muestreador), semilla, licencia de la herramienta, SHA-256, aprobador. Plantilla en `LISTA_RECURSOS.md`.
5. Se generan 4 candidatos por recurso (semilla, +1, +2, +3 como variantes) y dirección elige uno; el elegido se archiva con su semilla real.

## Prompt global
```
historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

## Negativo global
```
photorealistic face, identifiable real person, portrait of a named person, explicit violence, blood, wounds, weapons being fired, execution scene, gore, torture, text, letters, watermark, signature, logo, modern objects, anachronistic clothing, heraldic emblems, flags with invented symbols, military insignia with invented details, nudity, caricature, anime, cartoon, 3d render look, extra fingers, deformed hands
```

## Reglas de prudencia

- Ningún rostro es retrato auténtico: se presenta como recreación interpretativa.
- No se representa la ejecución ni violencia; se usan elementos simbólicos o fuera de campo.
- No se muestran la madre ni otros familiares (sin respaldo; dictamen de dirección).
- No se inventan rangos, hazañas, últimas palabras ni torturas.
- Documentos recreados sin texto legible: solo líneas; el facsímil auténtico solo se usa con derechos y aprobación.
- Autoridades realistas solo como siluetas anónimas, sin uniformes ni emblemas detallados hasta que haya fuente iconográfica verificada.
- No confundir con José Olaya, el peruano.

## Recursos

### R-E01-L1 · Cielo y bruma de amanecer
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160001** · profundidad z=100 · paralaje 0,1
- Prompt:
```
wide dawn sky over an Andean valley, cold blue mist, soft pale gold on the horizon, no sun disc, no birds, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E01-L2 · Cordillera lejana
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160002** · profundidad z=80 · paralaje 0,25
- Prompt:
```
distant layered mountain ridges in blue haze, transparent sky, atmospheric perspective, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E01-L3 · Ladera con tejados lejanos
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160003** · profundidad z=50 · paralaje 0,5
- Prompt:
```
green hillside with a small distant cluster of clay-tile roofs and one thin chimney smoke, no identifiable landmark, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E01-L4 · Vegetación de primer plano
- Tipo: capa · 3840×2160 px · RGBA · semilla **8160004** · profundidad z=10 · paralaje 1,0
- Prompt:
```
dark foreground grasses and shrubs framing the lower edge and corners, transparent center, soft dew highlights, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E02-L1 · Cielo de mañana a media tarde (gradiente cálido)
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160005** · profundidad z=100 · paralaje 0,1
- Prompt:
```
calm sky with thin clouds, warm ochre light on the horizon, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E02-L2 · Fachadas del fondo
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160006** · profundidad z=70 · paralaje 0,35
- Prompt:
```
far end of a village street with whitewashed adobe houses and clay tile roofs, closed wooden doors, no signs, no people, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E02-L3 · Calle y casas del plano medio
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160007** · profundidad z=40 · paralaje 0,6
- Prompt:
```
empty cobbled village street in the middle distance, adobe walls with wooden balconies, long soft shadows, no signs, no people, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E02-L4 · Muro de primer plano
- Tipo: capa · 3840×2160 px · RGBA · semilla **8160008** · profundidad z=10 · paralaje 1,0
- Prompt:
```
rough whitewashed wall corner and a wooden door frame at the lower left foreground, transparent elsewhere, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E03-L1 · Cielo de crepúsculo
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160009** · profundidad z=100 · paralaje 0,1
- Prompt:
```
dusk sky, ochre to deep blue gradient, low heavy clouds, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E03-L2 · Colinas del crepúsculo
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160010** · profundidad z=70 · paralaje 0,3
- Prompt:
```
rolling Andean hills in dusk haze, dark green and blue, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E03-L3 · Camino de tierra
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160011** · profundidad z=30 · paralaje 0,6
- Prompt:
```
winding dirt road between low stone walls and scrub, empty, receding to the distance, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E04-L1 · Muro de adobe nocturno
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160012** · profundidad z=80 · paralaje 0,2
- Prompt:
```
night view of a rough adobe wall in deep blue shadow, textured plaster, empty, lit only faintly from the left, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E04-L2 · Puerta de madera
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160013** · profundidad z=40 · paralaje 0,6
- Prompt:
```
heavy wooden door in a stone and adobe frame, closed, night, transparent surroundings for compositing, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L1 · Interior de casa humilde (fondo)
- Tipo: fondo · 3200×1800 px · RGB · semilla **8160014** · profundidad z=80 · paralaje 0,2
- Prompt:
```
interior of a humble rural house at night, plastered adobe wall, small wooden shelf with simple clay pots, warm candle glow spilling from the right, dark blue shadows, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L2 · Mesa y objetos domésticos
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160015** · profundidad z=40 · paralaje 0,5
- Prompt:
```
rustic wooden table with a single lit candle in a clay holder and a clay cup, simple stool, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E05-L3 · Marco de puerta de primer plano
- Tipo: capa · 3840×2160 px · RGBA · semilla **8160016** · profundidad z=10 · paralaje 1,0
- Prompt:
```
dark rough wooden door frame and edge of an open door in the foreground, night blue darkness, transparent center, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E06-D01 · Hoja recreada sin texto
- Tipo: documento · 3840×2160 px · RGB · semilla **8160017** · profundidad z=30 · paralaje 0,5
- Prompt:
```
top-down view of an aged cream laid paper sheet filling the frame, faint horizontal ruled lines and soft fold creases, no writing, no letters, no seals, no emblems, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E06-D02 · Mesa de madera con tintero
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160018** · profundidad z=90 · paralaje 0,1
- Prompt:
```
top-down view of dark worn wooden desk with an inkwell and a quill pen at the edges, warm side light from a window, empty center, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E06-D03 · Mano anónima con pluma
- Tipo: capa · 2048×1024 px · RGBA · semilla **8160019** · profundidad z=20 · paralaje 0,8
- Prompt:
```
anonymous adult hand in a plain linen sleeve holding a quill pen, seen from above, transparent background, no ring, no insignia, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E07-L1 · Cielo frío de amanecer
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160020** · profundidad z=100 · paralaje 0,1
- Prompt:
```
cold pale dawn sky with low mist, pale gold at the horizon, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E07-L2 · Fachadas alrededor de la plaza
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160021** · profundidad z=60 · paralaje 0,35
- Prompt:
```
plain whitewashed adobe buildings with clay tile roofs surrounding a square, shuttered windows, no signs, no people, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E07-L3 · Suelo de plaza vacío
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160022** · profundidad z=20 · paralaje 0,7
- Prompt:
```
empty stone-paved village square ground in morning mist, completely empty, no objects, no structures, transparent upper area, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E08-L1 · Cielo de tarde dorada
- Tipo: fondo · 2880×1620 px · RGB · semilla **8160023** · profundidad z=100 · paralaje 0,1
- Prompt:
```
warm golden late-afternoon sky with soft clouds, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E08-L2 · Edificios de la plaza actual
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160024** · profundidad z=60 · paralaje 0,35
- Prompt:
```
contemporary small-town Colombian main square buildings in warm light, trees, no legible signs, no logos, no specific monument, transparent sky, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-E08-L3 · Suelo y árboles de la plaza actual
- Tipo: capa · 3200×1800 px · RGBA · semilla **8160025** · profundidad z=20 · paralaje 0,7
- Prompt:
```
paved square ground with benches and leafy trees in warm golden light, no people, no signs, transparent upper area, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-A · Hoja de modelo del niño (referencia, no se anima)
- Tipo: personaje · 3072×2048 px · RGB · semilla **8160026** · profundidad z=0 · paralaje 0,0
- Prompt:
```
character model sheet of a 12-year-old rural boy of early 19th century New Granada, simple undyed cotton shirt, rough wool poncho, rolled trousers, bare feet or rope sandals; three views (back, three-quarter, side); stylized painterly face with a few expressive features (firm closed mouth, serious eyes) partly shaded by a straw hat brim, clearly an interpretive illustration and not a likeness; neutral flat grey background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-B · Niño tres cuartos de espalda, cuerpo completo
- Tipo: personaje · 2048×3072 px · RGBA · semilla **8160027** · profundidad z=25 · paralaje 0,6
- Prompt:
```
12-year-old rural boy seen three-quarter from behind, face partly turned toward the candle so only a stylized hint of cheek and jaw is visible, undyed cotton shirt, rough wool poncho, rolled trousers, candle light from the side, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-D · Cabeza y hombros tres cuartos, rostro interpretativo parcialmente iluminado
- Tipo: personaje · 2048×2048 px · RGBA · semilla **8160028** · profundidad z=25 · paralaje 0,6
- Prompt:
```
head and shoulders of a 12-year-old rural boy in three-quarter view, stylized painterly face partially lit with a few expressive features (firm closed mouth, one eye catching the candlelight), straw hat brim shading the upper face, candle rim light, interpretive illustration and not a likeness, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C01-E · Manos apretadas
- Tipo: personaje · 2048×1024 px · RGBA · semilla **8160029** · profundidad z=20 · paralaje 0,7
- Prompt:
```
a boy's clasped small hands tightly together, undyed cotton sleeves, candle rim light, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C02-A · Hoja de modelo del padre (referencia)
- Tipo: personaje · 3072×2048 px · RGB · semilla **8160030** · profundidad z=0 · paralaje 0,0
- Prompt:
```
character model sheet of an anonymous adult rural man of early 19th century New Granada, wool poncho, wide-brim hat, work trousers; back and side views only; no face; neutral grey background; no rank markings, no weapons, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C02-B · Hombre adulto de espaldas en contraluz
- Tipo: personaje · 2048×3072 px · RGBA · semilla **8160031** · profundidad z=25 · paralaje 0,6
- Prompt:
```
adult rural man seen from behind in backlight, wool poncho, wide-brim hat, standing at a doorway, no face visible, no weapons, no rank markings, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C03-A · Siluetas de autoridades junto a la puerta
- Tipo: personaje · 3072×2048 px · RGBA · semilla **8160032** · profundidad z=35 · paralaje 0,55
- Prompt:
```
three anonymous adult figures as flat dark silhouettes cast by torchlight, long shadows, no uniform details, no insignia, no weapons, no faces, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C03-B · Jinetes lejanos en silueta
- Tipo: personaje · 3072×1536 px · RGBA · semilla **8160033** · profundidad z=60 · paralaje 0,3
- Prompt:
```
small group of distant riders on a road as dark silhouettes against dusk haze, no flags, no uniform details, no insignia, no weapons, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

### R-C05-A · Pobladores actuales en silueta
- Tipo: personaje · 3072×2048 px · RGBA · semilla **8160034** · profundidad z=30 · paralaje 0,6
- Prompt:
```
a few contemporary townspeople walking across a square as soft warm silhouettes in golden light, casual modern clothes, no faces, no logos, transparent background, historical illustration, painterly matte style, muted earthy palette (ochre, sepia, moss green, night blue), soft natural or candle light, subtle paper and oil-paint texture, restrained and respectful tone, early 19th century Andean New Granada setting, no real-person likeness
```

