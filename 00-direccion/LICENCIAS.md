# Licencias de herramientas

| Herramienta | Versión | Licencia | Estado |
|---|---|---|---|
| Remotion (`remotion`, `@remotion/cli`) | 4.0.547 | "SEE LICENSE IN LICENSE.md": licencia propia de Remotion (no OSI) | **Autorizado por la dirección (Orden 004)** bajo la licencia gratuita |
| React / React DOM | 18.3.1 | MIT | OK |
| TypeScript | 5.6.3 | Apache-2.0 | OK |
| FFmpeg/FFprobe | 6.1.1 (Ubuntu) | LGPL/GPL (libx264 es GPL) | OK para uso, sin redistribuir binarios |
| Chromium (Playwright) | 1243 | BSD y otras | OK |
| Motion Canvas (`@motion-canvas/core`) | npm lista 3.17.2 | MIT | **Alternativa reservada**, sin probar |

## Remotion 4.0.547 — texto verificado en `node_modules/remotion/LICENSE.md` (Copyright 2026 Remotion)
Uso gratuito (incluso comercial) si se es: individuo; organización con fines de lucro de hasta 3 empleados; organización sin ánimo de lucro; o evaluando sin uso comercial. Una organización con fines de lucro mayor requiere licencia de empresa de pago. Prohibido copiar/modificar Remotion para vender o sublicenciar un derivado. El propio archivo anuncia cambios de licencia para Remotion 5.0 (revisar antes de actualizar).

**Confirmación empresarial (Orden 004, 2026-11-29):** la dirección declara que la razón social es GLOBALT E.U. (marca GLOBALT_ROBOTICS), con un único empleado registrado, Edwin Forero, y autoriza conservar Remotion 4.0.547 bajo las condiciones de la licencia gratuita (categoría: organización con fines de lucro de hasta 3 empleados). Claude no verificó estos datos documentalmente; constan en `MANIFIESTO_ASSETS.json` (bloque `empresa`) y en `09-auditoria/AUDITORIA_DIRECTOR_FASE00.md`.

**Condiciones a vigilar:** que la organización no supere 3 empleados ni cambie de naturaleza, y revisar la licencia antes de actualizar a Remotion 5. No se paga nada ni se contrata servicio alguno.

## Herramientas de voz evaluadas (Orden 006)
| Herramienta | Versión | Licencia | Uso |
|---|---|---|---|
| mespeak (eSpeak NG en JS) | 2.0.2 | GPL | Solo prueba provisional de duración (`tools/locucion`); no es voz final |
| Piper (`piper-tts`) | 1.8.0 | GPL-3.0-or-later | Motor instalado en pruebas; voces **no** descargadas (host bloqueado); cada voz tiene su propia licencia |
Ver `06-audio/EVALUACION_VOCES.md`. La licencia del audio generado no está verificada; confirmar antes de cualquier uso comercial.

## Voces Piper candidatas (Orden 007)
| Voz | Licencia del dataset (declarada por dirección) | Estado |
|---|---|---|
| `es_MX-ald-medium` | Unlicense | **Sin verificar por Claude**; `tools/voces/probar_piper.py` guarda la ficha y comprueba que la mencione |
| `es_MX-claude-high` | Apache-2.0 | Ídem |
El motor `piper-tts` 1.8.0 es GPL-3.0-or-later (verificado). Antes de distribuir audio generado: revisión exacta del repositorio de voces y condiciones, como pide dirección. Procedimiento: `06-audio/PRUEBA_PIPER_LOCAL.md`.

## Chatterbox (Orden 008) — licencia exacta SIN verificar
Motor aprobado por el productor **como motor**, no como locución completa. Claude no consultó ninguna licencia (huggingface.co bloqueado por política; no se leen repositorios ajenos). Pendiente confirmar, con revisión exacta y fecha: licencia del código, licencia de los pesos `ResembleAI/Chatterbox-Multilingual-es-mx-latam`, uso comercial del audio, atribución, marca de agua y autorización de la voz de referencia (SHA-256 `35d1693d…709a1`). Lista en `06-audio/PLAN_LOCUCION_CHATTERBOX.md` §9. No se instala en el servidor de producción.
Piper: descartado como narrador definitivo (4,6 y 4,8 sobre 10); se conserva solo para temporización.
