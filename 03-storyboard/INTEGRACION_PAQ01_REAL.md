# Integración real del PAQ-01 y escenas P07, P09 y P10 — Orden 011

**Estado:** el ZIP real se obtuvo, se verificó y se integró; las tres escenas se renderizaron con el arte real. **Son candidatos técnicos para auditoría, no arte final ni aprobación artística definitiva.** La revisión de identidad, estilo y continuidad es de dirección.

## 1. Transferencia por el conector autorizado
Solo `download_file_content` del conector de Google Drive; sin `curl`, sin credenciales, sin tocar permisos. Cada fragmento llegó a mi entorno como archivo binario.
| Fragmento | Bytes | SHA-256 | Coincide con la orden |
|---|---|---|---|
| `…zip.part01` | 8 000 000 | `450bc42dd70396810dabe250f919a4875ee86b875adac1ffbf3c9a5a885221c3` | Sí |
| `…zip.part02` | 8 000 000 | `ae1d5f966d7f58fe7f7c275e0bf64d9ba8850a6218c90efdaa13a248f950982a` | Sí |
| `…zip.part03` | 8 000 000 | `8df4be3f858e3e024de54fbdda832c79f50056dd3b2c879286462e4bb51a6db6` | Sí |
| `…zip.part04` | 8 000 000 | `ee25a57fd6672409ebfb783bf5ae1c97ec6ed08f718199a9b31950241db7310d` | Sí |
| `…zip.part05` | 5 345 304 | `4d56d5d428c22c06a69fe9a8c9ab226c5b43ceeab234f6a1891fa0e702ac6eda` | Sí |
Concatenación binaria en orden (fuera de Git): **37 345 304 bytes**, SHA-256 **`df168b0a1a036b46def90441bb6c4284056921be150060b5033bf0ffb9a8a4dd`**, idéntico al de la orden; `zipfile.testzip()` sin errores; contiene `LEEME.txt`, siete PNG y `registro.json`. `manifest.json` (1005 bytes) coincide con los datos de la orden.

## 2. Integración (`tools/paquete/integrar_paq01.py --corregir-bordes`)
- Extracción segura fuera de Git; los hashes de `registro.json` coinciden con los archivos.
- Verificación técnica: **7 de 7 superan** formato, dimensiones, alfa, esquinas y halos.
- **R-C01-D:** confirmada la alfa 45 en la esquina inferior izquierda. Corregida en una copia (915 píxeles de alfa residual ≤ 64 en la franja del borde → 0): hash original `0b2110f4…6a14`, nuevo `07fac19a…31ac`.
- **R-C01-B:** 655 píxeles de alfa residual en el borde, corregidos en copia: original `e2e9faaa…594d`, nuevo `251f6de5…ef8c`. **Pies:** las sandalias están completas y a 80 px del borde inferior; sin avisos de recorte.
- R-E05-L2 y R-E05-L3 tienen alfa residual en el borde (1725 y 5369 px) pero no se tocaron: no afecta a la composición.
- Los originales no se alteraron. Registros: `09-auditoria/paq01-real/registro_integracion.json` y `correcciones.json`.

## 3. Ajustes de composición y anclajes según el arte real
Medidos sobre las cajas de los PNG reales y revisados sobre previsualizaciones; datos en `03-storyboard/datos/recursos.json` (los documentos derivados se regeneraron).
| Recurso | Cambio | Motivo |
|---|---|---|
| R-E05-L3 (marco) | ancho sobre el lienzo 2304 → 3000 px | Con 2304 las hojas de la puerta ocupaban ≈ 30 % del lienzo a cada lado; con 3000 abrazan los bordes y la abertura queda en ≈ 65 % del ancho (la nitidez sigue ≥ 1,28) |
| R-E05-L2 (mesa) | ancho 2112 → 1100 px; anclaje 69 %, 64 %; ya no es capa de borde | La mesa a 2112 medía el doble de alto que el niño; a 1100 mide ≈ la mitad que él |
| R-C01-B (cuerpo) | 700 → 560 px; anclaje 37,7 %, 55,7 % | El niño ocupaba ≈ 94 % de la altura; ahora ≈ 75 %, con los pies en el suelo de la sala |
| R-C01-D (cabeza) | 900 → 820 px; anclaje 50 %, 63,9 % | La cabeza cabe en la abertura del marco; los hombros salen por abajo del encuadre |
| R-C01-E (manos) | 600 → 820 px; anclaje 50 %, 93 %; **máscara superior de 18 %** | Su borde superior es un corte recto: la máscara lo difumina sobre el poncho de la cabeza |
| Vela por código | El resplandor se ancla a la vela dibujada en R-E05-L2 y sigue a la cámara; intensidad 0,55 → 0,38 | El arte ya trae luz propia |
`verificar_paquete.py --analizar` ya no cuenta como tapadura que las piezas del mismo personaje se superpongan a propósito (manos sobre hombros). Con el arte real, ninguna pieza de C01 queda tapada por el marco (0,0 % en P07 y P09) y la mesa queda ≈ 45–49 % detrás del marco y del niño, lo esperado.

## 4. Renders (Remotion, 1920×1080, 24 fps, H.264 `yuv420p`)
| Escena | Fotogramas | Duración | Tamaño | SHA-256 del MP4 (local) |
|---|---|---|---|---|
| `EscenaP07` | 114 | 4,75 s | 3,9 MB | `c8ce4e32…913b` |
| `EscenaP09` | 84 | 3,5 s | 2,6 MB | `262368e3…9cd1` |
| `EscenaP10` | 48 | 2,0 s | 1,6 MB | `aa81f9fb…1229f` |
Los MP4 **no están en Git ni en Drive**: viven solo en el almacenamiento temporal de esta sesión (se pierden al cerrarse). **Hoja de contacto real ligera** para auditoría: `09-auditoria/escenas-reales/hoja_P07_P09_P10_REAL_CANDIDATO.jpg` (≈ 650 KB; un fotograma inicial y uno final por escena). No pude exportar los MP4 por un mecanismo autorizado que sea práctico (el conector exige pasar el contenido por mi contexto); el procedimiento para regenerarlos está en `INTEGRACION_PAQ01.md` §2 con `--public-dir` apuntando a `trabajo/`.

## 5. Defectos y observaciones (para dirección)
1. **Doble puerta:** el fondo R-E05-L1 ya trae una puerta abierta a la derecha y el marco R-E05-L3 añade otra de doble hoja; en la franja entre ambos se ve el patio. Con el marco ampliado queda disimulado, pero la arquitectura no es del todo coherente.
2. **Luces múltiples:** el fondo trae chimenea con fuego, lámpara y luna por la ventana, además de la vela de R-E05-L2; no hay «una sola fuente motivada». La vela sigue estando a la derecha, como pide la continuidad.
3. **Rostro más definido de lo previsto:** el niño (B, D) mira con el rostro **visible y expresivo**, no parcial ni en sombra como decía el storyboard. Encaja con «rasgos parciales expresivos» solo de forma holgada: parece un retrato nítido. Va con la etiqueta de recreación con IA, pero **dirección debe decidir** si lo acepta.
4. **Identidad:** B, D y la hoja de modelo (A) se leen como el mismo niño (pelo rizado oscuro, sombrero de paja, poncho a rayas); la comparación fina es de dirección.
5. **Manos (R-C01-E):** quedan sobre D con la máscara, pero se aprecia una **leve costura translúcida a la altura del cuello**. Las mangas claras de E y el poncho de D coinciden en estilo, no exactamente en forma.
6. **Sin sombra de contacto** bajo los pies de C01-B: se «pega» al suelo solo por la perspectiva. Mejorable por código.
7. **Rótulos que tapan lo esencial:** el subtítulo y la etiqueta de IA a 60 px cubren las piernas del niño en P07 y las manos en P09. Conviene mover el subtítulo o recolocar las piezas; decisión de dirección sobre la etiqueta.
8. **Hoja de modelo (R-C01-A):** contiene texto, fichas, un dibujo de un pueblo con iglesia y el logotipo «Una producción de GLOBALT EU»: es **solo referencia**, no se usa en el vídeo. Declara «Edad aparente: 12 años · Época: 1816 · Rol: Hijo de José Antonio Olaya», que repite lo atribuido por Arias y no añade datos.
9. **Ambientación histórica:** la noche, la vivienda, el vestuario, la iglesia en la ventana, la luna y los objetos son ambientación interpretativa, no hechos documentados. En especial, **la iglesia con torre visible por la ventana** podría leerse como un edificio concreto de La Mesa: no lo es.
10. **Ampliación por interpolación** (declarada en el registro): sin falta de nitidez evidente a 1920×1080; la cabeza a zoom 1,2 se muestra a ≈ 2,1 píxeles de origen por píxel.
11. P09 sigue sin mesa (L2) por el storyboard; las manos no flotan porque salen del encuadre por abajo.
12. Los subtítulos usan el texto de V04 sin sincronía con voz real.

## 6. Pendientes
Revisión visual de dirección y decisión sobre los puntos 3, 5, 7 y 9; decidir si se sube a Drive la versión corregida (hash nuevo) con `aprobado_por_direccion`; exportar los MP4 por un canal autorizado si se necesitan; tarjeta final y resto de planos.
