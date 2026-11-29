# Fuentes

Registro obligatorio de toda fuente histórica. Las filas H01–H04 recogen lo que **dirección** leyó y declaró; **Claude no ha leído directamente ninguna fuente histórica** (acceso bloqueado).

| ID | Dato respaldado | Fuente (autor, título, URL/archivo, fecha de consulta) | Confiabilidad | Aprobado por dirección |
|---|---|---|---|---|
| H01 | Registro realista de Santafé 1816: nombre completo, rango atribuido al protagonista y ejecución de ambos bajo el 7 de octubre (guion V04, b5 y b7) | Academia Colombiana de Historia, Boletín de Historia y Antigüedades 222 (julio de 1932), pp. 449 y 465 (PDF índice 65), https://academiahistoria.org.co/boletines/BHA-222.pdf. Lectura e inspección visual **de dirección** (`AUDITORIA_DIRECCION_006.md`); Claude no la ha verificado | Reproducción de un impreso realista; las imputaciones militares no son hechos corroborados | Sí (dirección) |
| H02 | Edad atribuida (12 años y 3 meses), parentesco y negativa a revelar el escondite, según Arias; discrepancia interna 7 frente a 17 de octubre (b3, b4, b7) | Daniel Arias Argáez, «El niño-mártir Francisco Julián Olaya», informe de 14-jun-1934, BHA 248 (marzo de 1935), pp. 147–150, https://academiahistoria.org.co/boletines/BHA-248.pdf. Lectura **de dirección**; Claude no la ha verificado | Informe secundario; cita a Gregorio Lara Cortés (1911), cuyo artículo no se ha recuperado | Sí (dirección) |
| H03 | Parentesco y negativa a delatar (b2, b4) | Banco de la República, Enciclopedia, «José Antonio Olaya Bolívar y José Ignacio Rodríguez», https://enciclopedia.banrepcultural.org/Jos%C3%A9_Antonio_Olaya_Bol%C3%ADvar_y_Jos%C3%A9_Ignacio_Rodr%C3%ADguez. Lectura **de dirección** | Secundaria | Sí (dirección) |
| H04 | La Mesa conserva la memoria de los personajes (b1, b6) | Alcaldía de La Mesa, «Pasado, Presente y Futuro», https://www.lamesa-cundinamarca.gov.co/MiMunicipio/Paginas/Pasado-Presente-y-Futuro-.aspx. Lectura **de dirección** | Memoria institucional, no acta original | Sí (dirección) |

## Fuentes técnicas (fase 00)
- Remotion: https://www.remotion.dev (licencia: https://www.remotion.dev/license)
- FFmpeg: https://ffmpeg.org (LGPL/GPL según compilación; libx264 es GPL)

## Orden 005 (2026-11-29)
Ninguna fuente histórica se consultó directamente (acceso web bloqueado: ver `01-investigacion/REVISION_INDEPENDIENTE.md`, §1). Por eso **no se añade ninguna fila a la tabla de arriba**. Las referencias que el buscador devolvió están en la sección 4 de ese documento como candidatas **no leídas** y no respaldan ningún dato.

## Investigación de dirección — 29 noviembre 2026
Ver `01-investigacion/DICTAMEN_DIRECCION.md` para URLs, páginas, alcance y contradicciones. H01–H04 pasajes leídos directamente; H05–H07 referencias indexadas, no equiparables a lectura directa. La nota anterior describe exclusivamente la entrega de Claude.

## Orden 006 (2026-11-29)
Claude **no consultó fuentes históricas nuevas** (acceso web bloqueado; no se repitió la investigación). La auditoría del guion se apoya en `01-investigacion/DICTAMEN_DIRECCION.md`, cuyas lecturas **no he podido verificar**. Para la tarjeta final se proponen como fuentes visibles, sin URL, las respaldadas por lectura directa según el dictamen: Academia Colombiana de Historia (BHA 222 y 248, H01 y H02), Banco de la República (H03) y Alcaldía de La Mesa (H04). H05 (Gobernación) y H06 (Ministerio de Educación) son referencias indexadas y no se proponen.

## Orden 007 (2026-11-29)
Las filas H01–H04 de la tabla recogen lo que **dirección** leyó y declaró (`AUDITORIA_DIRECCION_006.md`, `DICTAMEN_DIRECCION.md`) y lo que usa V04. **Claude no consultó fuentes históricas** (acceso bloqueado y orden de no repetir investigación): se transcriben con esa salvedad. H05–H07 siguen siendo referencias indexadas y no respaldan ningún dato de V04.
Fuentes técnicas añadidas: voces candidatas Piper `es_MX-ald-medium` (dataset Unlicense, declarado por dirección) y `es_MX-claude-high` (Apache-2.0, declarado por dirección), https://huggingface.co/rhasspy/piper-voices (fichas `MODEL_CARD` por verificar en el equipo local).

## Orden 008 (2026-11-29)
Claude **no consultó fuentes históricas nuevas** y **no añade filas** a la tabla H01–H04. El diseño visual usa solo lo ya respaldado (edad atribuida a Arias, padre, persecución de 1816, registro realista, 7 de octubre como fecha registrada, rango atribuido, La Mesa conserva la memoria). **Todo lo demás es decisión artística, no dato histórico**, y se registra aparte en `03-storyboard/BIBLIA_VISUAL.md` §7 (V-01 a V-07): vestuario, arquitectura, noche y antorchas, plaza vacía, documentos recreados y plaza actual. Antes de producción definitiva V-01 y V-02 necesitan contraste con fuentes iconográficas. No se afirma ningún rostro auténtico (H07: retrato no localizado ni acreditado).

## Orden 009 (2026-11-29)
Claude **no consultó fuentes históricas nuevas.** Correcciones editoriales a partir de la auditoría de dirección: (1) el plano P12 nombra ahora «Francisco Julián Olaya · Andrés Quijano» como figuran en el registro realista (H01); el padre no figura como ejecutado en ese registro; (2) el bloque b7 reproduce literalmente V04, incluida la palabra «realista»; (3) P16 usa «La fecha exacta sigue en estudio» y no habla de varias fuentes, porque solo consta una contradicción interna en Arias (H02). Noche, vivienda y vestuario siguen siendo **supuestos visuales** (no datos).
