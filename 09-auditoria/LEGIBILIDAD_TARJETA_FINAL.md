# Legibilidad de la tarjeta final (00:54–01:00) — Orden 006 / adenda 006-A

**Fecha:** 2026-11-29 · **Autor:** Claude Code
**Alcance:** evaluar si crédito y fuentes se leen en 6 s, incluida la pantalla de un celular. Es una prueba **provisional**: tipografía DejaVu Sans (del sistema), diseño no definitivo.

## 1. Qué se probó
- Composición `TarjetaFinalPrueba` (`07-animacion/src/TarjetaFinalPrueba.tsx`): 1920×1080, 24 fps, **144 fotogramas = 6,000 s**, estática. Compila (`tsc`) y su render pasa `tools/verificar_render.sh --perfil prueba --duracion 6` (`verificacion_tarjeta_6s.txt`).
- Texto: «Una producción de GLOBALT EU» + «FUENTES»: Academia Colombiana de Historia / Boletines de Historia y Antigüedades 222 y 248 / Banco de la República / Alcaldía de La Mesa, Cundinamarca (sin URL, como pide la adenda).
- **Variante A** (tamaños recomendados: crédito 84 px, etiqueta 46 px, fuentes 58 px) y **variante B** (texto pequeño: 44 / 28 / 30 px) como contraste.
- Simulación de transmisión móvil: reescalado a 360p (350 kb/s) y 240p (150 kb/s) con H.264, y cálculo del tamaño efectivo del texto en celulares típicos.
Imágenes: `09-auditoria/legibilidad/` (`tarjeta_A_1080p.png`, `tarjeta_B_1080p.png`, `simulacion_360p_A_izq_B_der.png`, `simulacion_240p_A_izq_B_der.png`).

## 2. Contraste
Blanco sobre `#0B1220`: **18,7:1**; gris de la etiqueta `#D5DCE8` sobre el mismo fondo: **13,6:1**. Ambos superan con holgura el 7:1 (nivel AAA de WCAG).

## 3. Tamaño efectivo del texto (píxeles CSS en pantalla)
| Pantalla | Escala | A: crédito / FUENTES / fuentes | B: crédito / FUENTES / fuentes |
|---|---|---|---|
| Vertical 360 px (Android pequeño) | 0,188 | 15,8 / 8,6 / **10,9** | 8,2 / 5,2 / **5,6** |
| Vertical 390 px (iPhone típico) | 0,203 | 17,1 / 9,3 / **11,8** | 8,9 / 5,7 / **6,1** |
| Vertical 430 px (iPhone Max) | 0,224 | 18,8 / 10,3 / **13,0** | 9,9 / 6,3 / **6,7** |
| Horizontal 800×360 | 0,333 | 28,0 / 15,3 / **19,3** | 14,7 / 9,3 / **10,0** |
| Horizontal 844×390 | 0,361 | 30,3 / 16,6 / **20,9** | 15,9 / 10,1 / **10,8** |
| Horizontal 932×430 | 0,398 | 33,4 / 18,3 / **23,1** | 17,5 / 11,1 / **11,9** |
Referencia de diseño móvil que uso (regla general de memoria, no verificada aquí): mínimo cómodo ≈ 11–12 px CSS.

## 4. Resultados
- **Variante B (texto pequeño) no es legible en celular vertical**: 5,6–6,7 px CSS. En la simulación a 240p queda prácticamente ilegible; a 360p se lee con esfuerzo. **No usarla.**
- **Variante A**: en horizontal supera 19 px; en vertical el texto de fuentes queda en 10,9–13 px, **en el límite** en el celular más pequeño. En 360p y 240p simulados se lee con claridad (inspección visual mía).
- La etiqueta «FUENTES» (46 px) baja a 8,6–10,3 px en vertical: ya es secundaria, pero conviene subirla o eliminarla.

## 5. Tiempo de lectura: el riesgo real
La tarjeta A tiene **27 palabras / 166 caracteres**. Lectura de referencia (valores generales de memoria, no verificados aquí): ≈238 ppm de lectura silenciosa adulta → **6,8 s**; a 180 ppm (pantalla pequeña) → **9,0 s**. En 6 s **no se alcanza a leer todo con holgura**, sobre todo en celular. Es una tarjeta de créditos que se escanea, pero conviene reducir.

## 6. Recomendaciones (sin sustituir decisiones del director)
1. Fuentes ≥ **58 px** a 1080p (≥ 5,4 % de la altura) y crédito ≥ **84 px**; margen de seguridad 10 % (192×108 px); peso normal o negrita, nunca fino.
2. **Recortar texto a ≈ 20 palabras**, p. ej. «Academia Colombiana de Historia (Boletines 222 y 248)» en lugar de dos líneas. Es una abreviación del rótulo que pide la adenda: requiere aprobación de dirección.
3. Subir «FUENTES» a ≥ 56 px o fundirla con la primera línea.
4. Si se quiere conservar el rótulo íntegro, alargar la tarjeta (p. ej. quitar 1 s al epílogo) o mantener las fuentes también en la descripción del video.
5. La etiqueta «Recreación histórica con apoyo de IA» va **fuera** de esta tarjeta (marca discreta permanente), para no saturarla.
6. Validar con celulares reales (vertical y horizontal) una vez fijada la tipografía final.

## 7. Límites de esta prueba
Imágenes revisadas por mí en una pantalla de escritorio, no en celulares reales; la compresión simulada usa un solo códec; no se evaluó daltonismo ni brillo bajo el sol; la tipografía es provisional.
