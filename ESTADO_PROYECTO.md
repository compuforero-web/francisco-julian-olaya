# Estado del proyecto

**Fecha:** 2026-11-29 · **Fase actual:** 00 (infraestructura) — completada técnicamente, a la espera de auditoría del director.

## Hecho
- Repositorio local con estructura, documentos base y .gitignore (rama `claude/fase-00-infraestructura`).
- Entorno: Node 22.23.5, npm 10.9.9, FFmpeg/FFprobe 6.1.1 (libx264, aac, drawtext), Python 3.13, Chromium de Playwright. Remotion 4.0.547 + React 18.3.1 fijados.
- Prueba técnica 5 s: 1920×1080, 24/1 fps, 120 fotogramas, 5,000 s, H.264 `yuv420p`, ~381 KB. Render en ~31 s (CPU, 4 núcleos). Informe en `09-auditoria/`.

## Limitaciones
1. Repo remoto no creado (acceso de Claude acotado a otro repo). Pendiente de Edwin.
2. Licencia de Remotion condicionada por tamaño de empresa (ver DECISIONES.md).
3. rclone no está instalado en el entorno de Claude; Drive sin configurar ni probar.
4. Sin audio ni voz en off: sin TTS ni música evaluados aún (candidatos libres: Piper TTS, Coqui; música CC0 de fuentes registradas en FUENTES.md). Pendiente de dirección.
5. Tipografía de la prueba: DejaVu Sans del sistema; la definitiva requiere decisión artística y licencia.
6. Render a 60 s estimado en minutos con formas simples; animación compleja aumentará el costo.

## Alternativas gratuitas evaluadas
- Remotion (elegida, con reserva de licencia). - FFmpeg puro con filtros (viable para ensamblado y transiciones, pobre para animación). - Motion Canvas (MIT, TypeScript, viable). - Python (Cairo/Skia) + FFmpeg (libre, más trabajo).

## Siguiente
Auditoría del director → crear repo remoto y PR → fase 01.
