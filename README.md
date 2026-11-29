# Francisco Julián Olaya: el precio del silencio

Microdocumental histórico animado · 60 s · 1920×1080 · 24 FPS · español.
Producción de **GLOBALT_ROBOTICS** — Edwin Forero.

| Rol | Responsable |
|---|---|
| Productor ejecutivo | Edwin Forero |
| Director general (decisiones históricas, narrativas y artísticas) | ChatGPT |
| Ingeniería de producción audiovisual | Claude Code |

## Estructura
`00-direccion` · `01-investigacion` · `02-guion` · `03-storyboard` · `04-personajes` · `05-escenarios` · `06-audio` · `07-animacion` (proyecto Remotion) · `08-render` · `09-auditoria` · `10-entrega`. Herramientas en `tools/`.

## Reproducir el entorno (desde cero)
Requisitos: Node ≥ 20, FFmpeg/FFprobe, Chromium (o el que descargue Remotion).
```bash
cd 07-animacion && npm ci
npx remotion render src/index.ts PruebaTecnica ../08-render/prueba-tecnica-5s.mp4 \
  --codec=h264 --crf=18 --pixel-format=yuv420p
cd .. && tools/verificar_render.sh --perfil prueba 08-render/prueba-tecnica-5s.mp4
```
En contenedores sin Chromium propio añadir `--browser-executable=<ruta> --chromium-options="--no-sandbox"`.

## Para continuar en una sesión nueva
Leer en este orden: `CLAUDE.md` → `ESTADO_PROYECTO.md` → `TAREAS.md` → `DECISIONES.md`.
Verificación de renders: `00-direccion/VERIFICACION.md`. Arquitectura artística: `00-direccion/ARQUITECTURA_ARTISTICA.md`.
Los recursos pesados viven en Google Drive (`00-direccion/DRIVE.md` y `00-direccion/RECUPERACION.md`), nunca en GitHub.
