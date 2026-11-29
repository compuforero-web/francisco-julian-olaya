# Almacenamiento de multimedia en Google Drive

## Principio
GitHub guarda código y documentos. Todo `.mp4/.mov/.wav/.mp3/.png/.jpg/.psd/.blend` va a Drive (ya excluido por `.gitignore`) y se registra en `MANIFIESTO_ASSETS.json` con ruta, SHA-256 y estado.

## Estructura en Drive
`GLOBALT_ROBOTICS/francisco-julian-olaya/` con las mismas carpetas numeradas del repo (`04-personajes`, `06-audio`, `08-render`…).

## Configuración (una vez, la hace Edwin; Claude no recibe credenciales)
1. Instalar rclone (libre, MIT): https://rclone.org/install/
2. `rclone config` → nuevo remote `fjo-drive`, tipo `drive`, alcance `drive.file` (solo archivos creados por la app), autenticación OAuth en el navegador.
3. La configuración queda en `~/.config/rclone/rclone.conf`, **fuera del repo**.
4. Probar: `tools/drive.sh listar`

## Uso
```bash
tools/drive.sh subir 08-render     # sube renders
tools/drive.sh bajar 06-audio      # baja recursos a una sesión nueva
```
Tras subir, actualizar el SHA-256 en el manifiesto (`sha256sum archivo`).

## Límites
Sesiones en la nube de Claude no tienen acceso al Drive de Edwin salvo que él proporcione el remote en un entorno propio; mientras tanto Edwin sincroniza y Claude trabaja con las carpetas bajadas.
