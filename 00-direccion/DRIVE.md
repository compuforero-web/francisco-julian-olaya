# Almacenamiento de multimedia en Google Drive

## Principio
GitHub guarda código y documentos. Todo archivo multimedia va a Drive (excluido por `.gitignore`) y se registra en `MANIFIESTO_ASSETS.json` con ruta, SHA-256 y estado.

## Estructura en Drive
`GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya/` con las carpetas autorizadas: `04-personajes`, `05-escenarios`, `06-audio`, `08-render`, `10-entrega`.

## Controles de seguridad de `tools/drive.sh` (Orden 003)
| Control | Comportamiento |
|---|---|
| Carpetas autorizadas | Solo las 5 de arriba, por nombre exacto (admite una barra final). Cualquier otra se rechaza |
| Rutas | Se rechazan rutas absolutas, `~`, segmentos `..`, `.`, vacíos y barras invertidas |
| Enlaces simbólicos | Se rechaza la operación si la carpeta, un subdirectorio o un archivo es un enlace simbólico; en descargas, el destino tampoco puede pasar por uno; los enlaces del almacén se ignoran |
| Formatos | Solo `.mp4 .mov .wav .mp3 .aac .flac .png .jpg .jpeg .webp`. Otros archivos no se suben y, si están en Drive, no se descargan |
| Rutas de destino | Se valida **cada componente** de la ruta de destino, aunque las carpetas finales aún no existan: ningún componente existente puede ser un enlace simbólico (ni colgante) ni un archivo donde se necesita una carpeta. Se repite justo antes de escribir y tras crear carpetas |
| SHA-256 al subir | El archivo debe estar registrado y su hash coincidir con el manifiesto (si no, código 3) |
| SHA-256 al bajar | Cada archivo se descarga a un área temporal y se verifica contra el manifiesto. Se **validan todos los recursos antes de aplicar ninguno**: si algo falla, no se aplica nada |
| Verificación tras subir | Tras cada subida se descarga la copia remota y se compara su SHA-256. Solo si coincide, el manifiesto marca `estado: subido_verificado` y `sha256_remoto_verificado: true`; si no, el manifiesto no cambia (código 3) |
| Existencia remota (`Rclone.existe`) | Solo los códigos 3/4 de rclone (no encontrado) se interpretan como «no existe». Cualquier otro error (autenticación, conexión, permisos) detiene la operación de escritura (código 2) |
| Recursos aprobados | Con `aprobado_por_direccion: true` no se sobrescribe ni en Drive ni en local, ni se cambia su hash, salvo que el director ponga `sobrescritura_autorizada: true` en el manifiesto |

Códigos de salida: 0 correcto · 1 rechazado · 2 rclone/remote no disponible · 3 SHA-256 no coincide.

## Limitación: la descarga no es transaccional
La descarga valida todo antes de aplicar, pero **no garantiza atomicidad total**: si el sistema falla (disco lleno, corte, etc.) mientras se mueven los archivos al proyecto, la descarga puede quedar aplicada solo en parte. En ese caso la herramienta informa cuántos se aplicaron y cuáles no, y basta repetir `bajar` (los ya aplicados se reconocen por SHA-256 como «SIN CAMBIOS»). No hay recuperación transaccional; añadirla queda fuera de esta fase.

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
Los controles se probaron con un **almacén simulado** (`FJO_ALMACEN_SIMULADO=<directorio>`) y con un **rclone simulado** (script que imita códigos de salida y errores de autenticación, conexión y permisos; no es Google Drive). rclone no está instalado en el entorno de Claude. **La prueba real con Google Drive sigue PENDIENTE de integración externa (Edwin).** Pruebas: `tools/pruebas/ejecutar_pruebas.sh`; informes: `09-auditoria/pruebas-orden003.txt` (63) y `09-auditoria/pruebas-orden004.txt` (91).

## Estado de la prueba real (Orden 008)
El productor reportó la prueba real con `fjo-drive`: 16 de 16 comprobaciones, ida y vuelta idéntica y limpieza del subárbol. **Claude no tiene acceso a Drive y no la repitió.** Ruta aprobada y unificada en el código: `fjo-drive:GLOBALT-AUDIOVISUAL/Francisco-Julian-Olaya` (antes `GLOBALT_ROBOTICS/francisco-julian-olaya`, que ya no se usa). Solo se tocó la configuración de este proyecto; ningún otro remoto.
