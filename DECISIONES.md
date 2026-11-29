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
| D-008 | 2026-11-29 | Arquitectura artística: animación cinematográfica híbrida 2.5D (capas de profundidad, paralaje, cámara, iluminación/partículas, clips IA, subtítulos, pistas de audio independientes). Solo registrada, no implementada | Decisión de dirección; ver 00-direccion/ARQUITECTURA_ARTISTICA.md | Orden 003 (director) |
| D-009 | 2026-11-29 | `tools/drive.sh` restringido: 5 carpetas autorizadas, sin rutas absolutas/`..`/enlaces simbólicos, formatos multimedia permitidos, SHA-256 contra el manifiesto, no sobrescribe aprobados sin `sobrescritura_autorizada`; almacén simulado para pruebas | Seguridad del almacenamiento | Orden 003 |
| D-010 | 2026-11-29 | Verificador con perfiles `prueba` (audio opcional) y `final` (60 s, 1440 fotogramas, AAC 48 kHz obligatorio), tolerancias documentadas y chequeo de decodificación | Validación audiovisual | Orden 003 |
| D-011 | 2026-11-29 | El render determinista solo está comprobado en el mismo entorno; no se garantizan hashes idénticos entre plataformas. Entre entornos se valida con el verificador | Honestidad técnica | Orden 003 |

## Licencia
Ver `00-direccion/LICENCIAS.md` (texto verificado de Remotion 4.0.547).
