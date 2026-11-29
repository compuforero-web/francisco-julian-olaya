# Decisiones

| ID | Fecha | Decisión | Motivo | Aprobación |
|---|---|---|---|---|
| D-001 | 2026-11-29 | Motor de animación: Remotion 4.0.547 (React/TypeScript), versión fijada | Video completo por código, reproducible, determinista | Técnica (Claude); pendiente ratificar director |
| D-002 | 2026-11-29 | Codificación y verificación con FFmpeg/FFprobe del sistema | Herramienta estándar, libre | Técnica |
| D-003 | 2026-11-29 | Frames intermedios PNG (no JPEG) | Con JPEG Remotion produjo `yuvj420p` (rango completo); con PNG sale `yuv420p` estándar | Técnica |
| D-004 | 2026-11-29 | Multimedia pesada en Google Drive vía rclone; GitHub solo código/documentos | Evitar repos pesados; ver 00-direccion/DRIVE.md | Técnica |
| D-005 | 2026-11-29 | Repo remoto NO creado por Claude: su acceso a GitHub está acotado a otro repositorio | Respetar alcance y la regla de no tocar proyectos existentes | Pendiente: Edwin lo crea o amplía acceso |

## Riesgo de licencia (requiere decisión del productor)
Remotion no es MIT: su licencia permite uso gratuito a individuos y a empresas de hasta 3 empleados; mayores requieren licencia de pago. Edwin debe confirmar que GLOBALT_ROBOTICS califica. Alternativa 100 % libre: render con Chromium/Playwright o Skia + FFmpeg propio, con más esfuerzo de ingeniería (ver ESTADO_PROYECTO.md).
