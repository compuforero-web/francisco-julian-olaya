# Instrucciones para Claude Code — francisco-julian-olaya

Leer primero ESTADO_PROYECTO.md, TAREAS.md y DECISIONES.md.

## Reglas permanentes
- ChatGPT (director general) aprueba decisiones históricas, narrativas y artísticas. Claude es responsable de ingeniería, implementación, automatización, animación, render y revisión técnica.
- No inventar información histórica. Todo dato histórico debe constar en FUENTES.md con su fuente.
- No generar personajes definitivos sin aprobación de dirección. No modificar guiones aprobados sin autorización.
- Una rama y un Pull Request por fase (`claude/fase-NN-nombre`). No fusionar sin auditoría del director.
- No tocar otros repositorios, servidores ni proyectos. Sin servicios de pago ni costos.
- Sin credenciales, tokens ni contraseñas en el repo (ver .gitignore). Multimedia pesada solo en Google Drive; registrarla en MANIFIESTO_ASSETS.json con SHA-256.
- Ante límite de créditos: commit del progreso, actualizar ESTADO_PROYECTO.md y TAREAS.md, dejar punto de recuperación.
- Al terminar cada fase: detenerse y esperar auditoría.

## Especificación técnica del producto
60 s exactos = 1440 fotogramas · 1920×1080 · 24 FPS · H.264 `yuv420p` · español. Más audio AAC 48 kHz. Verificar con `tools/verificar_render.sh --perfil final <archivo>` (perfil `prueba` para pruebas técnicas). Ver 00-direccion/VERIFICACION.md.

## Créditos
Edwin Forero - GLOBALT_ROBOTICS (documentación interna e historial del proyecto).
**Crédito audiovisual oficial (adenda 006-A):** «Una producción de GLOBALT EU». GLOBALT_ROBOTICS no aparece en los créditos audiovisuales; razón social interna GLOBALT E.U.

## Comunicación permanente
Leer `00-direccion/PROTOCOLO_COMUNICACION.md` y `00-direccion/ORDEN_ACTUAL.md` desde main antes de ejecutar. Publicar informes en la rama y PR según ese protocolo; Edwin no necesita copiar informes.
