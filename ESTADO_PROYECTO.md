# Estado del proyecto

**Fecha:** 2026-11-29 · **Fase actual:** 00 (infraestructura) — cerrada técnicamente; PR #1 abierta, sin fusionar. La arquitectura fue aprobada por el director (Orden 003); mejoras de la Orden 003 aplicadas en la misma PR, a la espera de nueva revisión.

## Hecho
- Repo remoto privado `compuforero-web/francisco-julian-olaya` (accesible; estaba vacío). `main` inicial vacío + rama `claude/fase-00-infraestructura` con el historial conservado (commit original `0da741d`).
- Estructura de 11 carpetas, todas con `.gitkeep`; documentos base; `.gitignore`.
- Entorno: Node 22.23.5, npm 10.9.9, FFmpeg/FFprobe 6.1.1 (libx264, aac, drawtext), Python 3.13, Chromium de Playwright. Remotion 4.0.547 y React 18.3.1 fijados (`package-lock.json`).
- Repetidas desde cero (`npm ci`, `tsc`, render): compilación OK; render 1920×1080, 24 fps, 120 fotogramas, 5,000 s, `yuv420p`, ~381 KB, en ~31 s. SHA-256 idéntico a la ejecución anterior en el mismo entorno (sin garantía entre plataformas distintas).
- Tres fotogramas para inspección: `09-auditoria/fotogramas/`.
- Licencias registradas: `00-direccion/LICENCIAS.md`. Recuperación: `00-direccion/RECUPERACION.md`.

## Orden 003 (mejoras previas a la fusión)
- **A. Drive seguro:** `tools/drive.sh` restringido (carpetas autorizadas, sin rutas absolutas/`..`/enlaces, formatos permitidos, SHA-256 contra el manifiesto, no sobrescribe aprobados). Ver `00-direccion/DRIVE.md`.
- **B. Verificador:** perfiles `prueba` y `final`, tolerancias y decodificación. Ver `00-direccion/VERIFICACION.md`.
- **C. Recuperación:** el determinismo solo está comprobado en el mismo entorno (`RECUPERACION.md`).
- **D. Arquitectura 2.5D híbrida:** registrada, sin implementar (`ARQUITECTURA_ARTISTICA.md`, D-008).
- **Pruebas:** 63 positivas y negativas, 63 pasaron (`09-auditoria/pruebas-orden003.txt`). Drive probado solo con almacén simulado.

## Limitaciones
1. Licencia de Remotion condicionada por tipo/tamaño de organización; uso provisional (D-001, D-006).
2. rclone no instalado en el entorno de Claude; el camino real con Google Drive no está probado (solo almacén simulado). El MP4 y el bundle se entregan como archivos descargables, no por Drive.
3. Sin audio/voz en off evaluados. Tipografía provisional (DejaVu Sans).
4. Alternativa Motion Canvas (MIT) no probada.

## Siguiente
Nueva revisión del director de la PR #1 y fusión. No iniciar fase 01 hasta su aprobación.
