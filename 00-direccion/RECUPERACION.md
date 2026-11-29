# Recuperación desde una sesión nueva

No depende del contexto de ninguna conversación anterior.

1. **Clonar** (requiere acceso de Edwin al repo privado):
   ```bash
   git clone https://github.com/compuforero-web/francisco-julian-olaya.git && cd francisco-julian-olaya
   git checkout claude/fase-00-infraestructura   # hasta que la PR se fusione en main
   ```
2. **Leer, en orden:** `CLAUDE.md` → `ESTADO_PROYECTO.md` → `TAREAS.md` → `DECISIONES.md`.
3. **Requisitos:** Node ≥ 20, npm, FFmpeg/FFprobe, Chromium.
4. **Instalar y compilar:**
   ```bash
   cd 07-animacion && npm ci && npx tsc
   ```
5. **Renderizar la prueba y verificarla** (en contenedores sin Chromium propio añadir `--browser-executable=<ruta> --chromium-options="--no-sandbox"`):
   ```bash
   npx remotion render src/index.ts PruebaTecnica ../08-render/prueba-tecnica-5s.mp4 --codec=h264 --crf=18 --pixel-format=yuv420p
   cd .. && tools/verificar_render.sh 08-render/prueba-tecnica-5s.mp4
   ```
   Resultado esperado: cinco líneas `OK`. El render es determinista (mismo SHA-256 en dos ejecuciones, ver MANIFIESTO_ASSETS.json).
6. **Recursos pesados:** no están en Git. Ver `00-direccion/DRIVE.md` (`tools/drive.sh bajar <carpeta>`).
7. **Punto de recuperación ante límite de créditos:** commit del trabajo, actualizar ESTADO_PROYECTO.md y TAREAS.md, push de la rama de la fase.
8. **Respaldo offline de la fase 00:** el commit `0da741d` conserva el trabajo original; el bundle de Git se entregó a Edwin por separado.

## Nota
Cada carpeta numerada contiene `.gitkeep` para que exista en Git aunque esté vacía.
