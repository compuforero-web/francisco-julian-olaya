# Almacenamiento de multimedia en Google Drive

## Principio
GitHub guarda código y documentos. Todo archivo multimedia va a Drive (excluido por `.gitignore`) y se registra en `MANIFIESTO_ASSETS.json` con ruta, SHA-256 y estado.

## Estructura en Drive
`GLOBALT_ROBOTICS/francisco-julian-olaya/` con las carpetas autorizadas: `04-personajes`, `05-escenarios`, `06-audio`, `08-render`, `10-entrega`.

## Controles de seguridad de `tools/drive.sh` (Orden 003)
| Control | Comportamiento |
|---|---|
| Carpetas autorizadas | Solo las 5 de arriba, por nombre exacto (admite una barra final). Cualquier otra se rechaza |
| Rutas | Se rechazan rutas absolutas, `~`, segmentos `..`, `.`, vacíos y barras invertidas |
| Enlaces simbólicos | Se rechaza la operación si la carpeta, un subdirectorio o un archivo es un enlace simbólico; en descargas, el destino tampoco puede pasar por uno; los enlaces del almacén se ignoran |
| Formatos | Solo `.mp4 .mov .wav .mp3 .aac .flac .png .jpg .jpeg .webp`. Otros archivos no se suben y, si están en Drive, no se descargan |
| SHA-256 | Subir: el archivo debe estar registrado y su hash coincidir con el manifiesto (si no, código 3). Bajar: se descarga a un área temporal, se verifica y solo entonces se mueve al proyecto; todo o nada |
| Recursos aprobados | Con `aprobado_por_direccion: true` no se sobrescribe ni en Drive ni en local, ni se cambia su hash, salvo que el director ponga `sobrescritura_autorizada: true` en el manifiesto |

Códigos de salida: 0 correcto · 1 rechazado · 2 rclone/remote no disponible · 3 SHA-256 no coincide.

## Configuración (una vez, la hace Edwin; Claude no recibe credenciales)
1. Instalar rclone (libre, MIT): https://rclone.org/install/
2. `rclone config` → remote `fjo-drive`, tipo `drive`, alcance `drive.file`, OAuth en el navegador.
3. La configuración queda en `~/.config/rclone/rclone.conf`, fuera del repo.
4. Probar: `tools/drive.sh listar 08-render`

## Uso
```bash
tools/drive.sh registrar 08-render/archivo.mp4   # añade/actualiza su SHA-256 en el manifiesto
tools/drive.sh subir 08-render
tools/drive.sh bajar 06-audio
```

## Estado de las pruebas
Los controles se probaron con un **almacén simulado** (`FJO_ALMACEN_SIMULADO=<directorio>`), porque rclone no está instalado en el entorno de Claude. **El camino real con rclone y Google Drive NO se ha probado.** Pruebas: `tools/pruebas/ejecutar_pruebas.sh`; informe: `09-auditoria/pruebas-orden003.txt`.
