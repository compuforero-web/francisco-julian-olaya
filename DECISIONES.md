# Decisiones

| ID | Fecha | Decisión | Motivo | Aprobación |
|---|---|---|---|---|
| D-001 | 2026-11-29 | Motor de animación: Remotion 4.0.547 (React/TypeScript), versión fijada | Video completo por código, reproducible, determinista | Técnica (Claude); pendiente ratificar director |
| D-002 | 2026-11-29 | Codificación y verificación con FFmpeg/FFprobe del sistema | Herramienta estándar, libre | Técnica |
| D-003 | 2026-11-29 | Frames intermedios PNG (no JPEG) | Con JPEG Remotion produjo `yuvj420p` (rango completo); con PNG sale `yuv420p` estándar | Técnica |
| D-004 | 2026-11-29 | Multimedia pesada en Google Drive vía rclone; GitHub solo código/documentos | Evitar repos pesados; ver 00-direccion/DRIVE.md | Técnica |
| D-005 | 2026-11-29 | Repo remoto creado por Edwin; Claude lo adjuntó como único remoto del proyecto | Respetar alcance y no tocar otros repos | Orden 002 |
| D-006 | 2026-11-29 | Conservar Remotion 4.0.547 provisionalmente; Motion Canvas (MIT) como alternativa | Licencia en 00-direccion/LICENCIAS.md; Edwin debe confirmar elegibilidad | Orden 002 (director) |
| D-007 | 2026-11-29 | `main` inicial vacío fusionado en la rama de fase con `--allow-unrelated-histories` | Permitir PR sin reescribir el commit 0da741d | Técnica; Orden 002 |

## Licencia
Ver `00-direccion/LICENCIAS.md` (texto verificado de Remotion 4.0.547).
