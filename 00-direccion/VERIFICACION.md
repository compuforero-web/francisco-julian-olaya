# Verificación audiovisual

`tools/verificar_render.sh --perfil prueba|final <archivo.mp4> [--duracion S]` (código de salida 0 = aprobado, 1 = rechazado).

| Control | Perfil `prueba` | Perfil `final` |
|---|---|---|
| Video | H.264, `yuv420p`, 1920×1080 | igual |
| Imagen por segundo | 24 fps constantes | 24 fps constantes |
| Fotogramas | 120 (5 s; `--duracion` permite otra duración) | **1440** |
| Duración | 5 s | **60 s** |
| Audio | **opcional** (si existe, se valida igual) | **obligatorio**: exactamente 1 flujo AAC, 48 kHz, 1–2 canales |
| Decodificación | sin errores | sin errores |

## Tolerancias
| Magnitud | Tolerancia | Motivo |
|---|---|---|
| Duración de video | ±0,05 s | 1 fotograma = 0,0417 s |
| Duración de audio | ±0,05 s | relleno y cebado del codificador AAC (decenas de ms) |
| Desfase audio/video | ±0,05 s | ≈ 1 fotograma |
| Paso entre fotogramas | 1/24 s ±1 ms | marcas de tiempo redondeadas del contenedor |
| Número de fotogramas | exacto | sin tolerancia |
| Resolución, códec, `pix_fmt`, 48 kHz | exactos | sin tolerancia |

"Constante" significa: `r_frame_rate` = 24/1, `avg_frame_rate` ≈ 24 y paso entre fotogramas dentro de la tolerancia (se rechaza el ritmo variable).
Audio mono: aprobado con advertencia (se recomienda estéreo). Más de un flujo de audio: rechazado; las pistas de narración, música y efectos se mezclan antes del render (ver ARQUITECTURA_ARTISTICA.md).

## Errores de decodificación
Se decodifica todo el archivo con `ffmpeg -v error -xerror -i <archivo> -f null -`. Cualquier mensaje de error o código de salida distinto de 0 rechaza el archivo. También se rechaza un archivo ilegible por FFprobe.

## Pruebas
`tools/pruebas/ejecutar_pruebas.sh` cubre: perfiles correctos (prueba sin audio, prueba con audio, final), y rechazos por falta de audio, 44,1 kHz, 30 fps, 59 s, 720p, yuv444p, dos flujos de audio, desfase de audio, ritmo variable, archivo corrupto, archivo que no es video, archivo inexistente, perfil desconocido y uso sin perfil.
