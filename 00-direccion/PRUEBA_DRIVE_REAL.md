# Prueba real de Google Drive con un archivo desechable (Orden 007)

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Para:** Edwin
**Qué se prueba:** el camino real `tools/drive.sh` ⇄ rclone ⇄ Google Drive, que hasta ahora solo se ha probado con almacenes simulados: subida con verificación remota, `Rclone.existe` (existe / no existe), descarga con SHA-256, detección de un archivo alterado en Drive y controles de configuración.
**Garantías:** no se usan credenciales en Git; la prueba trabaja en un **subárbol desechable** de Drive (`…/_prueba_desechable_<fecha>_<pid>`) y en un proyecto temporal local, sin tocar el manifiesto ni las carpetas del repositorio; al final ofrece borrar el subárbol. Claude no tiene acceso a su Drive: **usted ejecuta los comandos**.

## 1. Instalar rclone
Siga las instrucciones oficiales para su sistema: https://rclone.org/install/ y compruebe:
```bash
rclone version
```

## 2. Configurar el remote `fjo-drive` (una vez, interactivo)
```bash
rclone config
```
Respuestas: `n` (nuevo remote) → nombre **`fjo-drive`** → almacenamiento **`drive`** (Google Drive) → *client_id* y *client_secret* vacíos → *scope*: **`3`** (`drive.file`, solo archivos creados por rclone) → resto por defecto → autenticación en el navegador cuando lo pida.
La configuración queda en `~/.config/rclone/rclone.conf`. **Ese archivo contiene su acceso: no lo copie al repositorio, no lo envíe a nadie.**
Compruebe:
```bash
rclone listremotes
```
Debe aparecer `fjo-drive:`.

## 3. Ejecutar la prueba
Desde la raíz del repositorio actualizado (`git switch claude/fase-01-investigacion && git pull`):
```bash
tools/pruebas/drive_real.sh
```
El script crea dos archivos aleatorios desechables (2 MiB y 100 KiB), ejecuta 16 comprobaciones, imprime `PASS`/`FALLA` y guarda un informe `resultado_drive_real_<fecha>.txt` en la carpeta actual. Al final pregunta si borra el subárbol desechable de Drive; responda `s`. Si responde `N`, el script le da el comando exacto para borrarlo después.

## 4. Qué debe ocurrir
| Comprobación | Resultado esperado |
|---|---|
| Registrar y subir 08-render | rc 0; manifiesto `subido_verificado` (la subida se verifica descargando de vuelta) |
| Recurso aprobado que ya existe en Drive | **rechazado** (rc 1): demuestra que `Rclone.existe` detecta «existe» |
| Recurso aprobado cuya carpeta remota no existe | **sube** (rc 0): demuestra que rclone devuelve código 3 y se trata como «no existe» |
| Bajar tras borrar el local | rc 0 y SHA-256 igual al original |
| Archivo alterado en Drive | bajar falla con rc 3 y no materializa el archivo |
| Ruta `..`, carpeta no autorizada, remote inexistente | rc 1, 1 y 2 |
Resultado final esperado: **`RESUMEN: 16 pasaron, 0 fallaron`**.

## 5. Si algo falla
- Un `FALLA` en «existe=False» puede indicar que su versión de rclone devuelve un código distinto de 3 o 4 para «no encontrado»: **no lo ignore**, envíe el informe. El diseño detiene la escritura ante cualquier error que no reconoce.
- Errores de autenticación o red harán fallar casi todo con rc 2: repita `rclone config` o la conexión; no cambie el código.
- Con `drive.file` rclone solo ve lo que él crea: es suficiente para esta prueba.

## 6. Compartir el resultado
El informe no contiene credenciales (solo rutas, códigos y el nombre del remote). Revíselo y súbalo:
```bash
mkdir -p 09-auditoria/drive_real && cp resultado_drive_real_*.txt 09-auditoria/drive_real/
```
```bash
git add 09-auditoria/drive_real && git commit -m "Resultado de la prueba real de Drive" && git push origin claude/fase-01-investigacion
```

## 7. Cómo verifiqué el script (sin Drive)
Autoensayo contra un `rclone` simulado (`tools/pruebas/rclone_simulado.sh`): 16 de 16 `PASS`; con errores de autenticación simulados el script falla como debe. Eso valida la lógica de la prueba, **no** el comportamiento de Google Drive, que es justo lo que esta prueba comprobará.
