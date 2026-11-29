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
| D-012 | 2026-11-29 | Remotion 4.0.547 autorizado por la dirección bajo la licencia gratuita (GLOBALT E.U., marca GLOBALT_ROBOTICS, 1 empleado declarado). Sustituye el carácter provisional de D-006. Motion Canvas sigue como alternativa | Confirmación empresarial; datos declarados, no verificados por Claude | Orden 004 (director) |
| D-013 | 2026-11-29 | Aprobado el MP4 de prueba de 5 s (SHA-256 `6f2b45cf…ff9e4`); registrado en el manifiesto y en 09-auditoria/AUDITORIA_DIRECTOR_FASE00.md. Alcance: solo el render técnico provisional | Inspección técnica y visual de la dirección | Orden 004 (director) |
| D-014 | 2026-11-29 | Drive: se valida cada componente de la ruta de destino (también carpetas inexistentes). Defecto corregido: el código anterior podía escribir fuera del proyecto a través de un enlace simbólico cuya carpeta final no existía | Seguridad | Orden 004 |
| D-015 | 2026-11-29 | `Rclone.existe` solo trata los códigos 3/4 como «no existe»; cualquier otro error detiene la escritura. Tras subir se verifica el SHA-256 remoto y el manifiesto solo se actualiza si coincide | Evitar sobrescrituras por errores confundidos con «no existe» y marcar como subido lo no comprobado | Orden 004 |
| D-016 | 2026-11-29 | La descarga valida todo antes de aplicar, pero NO es transaccional: un fallo durante la escritura puede dejarla parcial (se informa y se repite `bajar`). Corrige la afirmación «todo o nada» de la Orden 003 | Precisión | Orden 004 |
| D-017 | 2026-11-29 | Los resultados de un buscador no se registran en FUENTES.md ni se tratan como hechos: solo constan como «candidatas no leídas» hasta una lectura directa con autor, fecha, página y cita | Orden 005; evitar datos históricos no comprobados | Claude (aplicando CLAUDE.md); pendiente ratificar director |
| D-018 | 2026-11-29 | Estructura de 60 s: historia 46 s, epílogo documental narrado 8 s (rango 5–10 s), fuentes y créditos 6 s. Crédito audiovisual oficial «Una producción de GLOBALT EU»; GLOBALT_ROBOTICS se retira de los créditos audiovisuales y se conserva en el historial interno; razón social interna GLOBALT E.U. | Adenda 006-A (decisión del productor; prevalece sobre la orden 006) | Productor / dirección |
| D-019 | 2026-11-29 | `GUION_V02.md` queda intacto. La condensación V03 y el epílogo C son **propuestas de Claude** pendientes de decisión del director; se señalan riesgos de las opciones A y B de la adenda | Orden 006: no sustituir unilateralmente el guion | Pendiente director |
| D-020 | 2026-11-29 | La pista de eSpeak NG (voz `es-la`) es solo para medir duración; para la entrega se recomienda locutor humano colombiano. Las voces neuronales no se evaluaron: `huggingface.co` bloqueado (403 de política) | Restricciones de la orden; sin servicios de pago | Pendiente director |
| D-021 | 2026-11-29 | Tarjeta final: variante A (fuentes ≥ 58 px, crédito ≥ 84 px) y recorte a ≈ 20 palabras; etiqueta «Recreación histórica con apoyo de IA» permanente y fuera de la tarjeta; validar en celulares reales | Legibilidad en pantallas pequeñas (09-auditoria/LEGIBILIDAD_TARJETA_FINAL.md) | Pendiente director |

## Licencia
Ver `00-direccion/LICENCIAS.md` (texto verificado de Remotion 4.0.547).
