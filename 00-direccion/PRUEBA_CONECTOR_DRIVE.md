# Prueba del conector autorizado de Google Drive — PAQ-01_integracion.zip

**Fecha:** 2026-11-30 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR #2:** sin fusionar
Solo se usó el conector de Google Drive autorizado en la cuenta; no se pidieron credenciales, no se cambiaron permisos, no se compartió ni se movió ningún archivo, y no se tocó el servidor.

## Resultado
**Se puede localizar el archivo y consultar sus metadatos, pero NO se puede acceder a su contenido binario con este conector: la descarga está bloqueada por el límite de 10 MB del conector.** Por tanto **no se verificó el SHA-256 ni se extrajeron los siete PNG.**

| # | Comprobación | Resultado |
|---|---|---|
| 1 | Localizar el archivo | **Correcto.** `search_files` lo encuentra por nombre y por carpeta |
| 2 | Nombre, tamaño y metadatos | **Correcto** (tabla abajo) |
| 3 | Transferirlo al entorno de ejecución | **FALLA.** `download_file_content` respondió: «This file is over Google's 10 MB limit for downloads through this connector… Trying again won't help.» No se reintentó. `read_file_content` tampoco sirve: «unsupported mime type» para `application/zip` |
| 4 | Verificar el SHA-256 | **No realizable:** sin los bytes no se puede calcular. El conector tampoco devuelve ningún hash del archivo (ni md5 ni sha256) en los metadatos ni en `list_file_revisions` |
| 5 | Extraer los siete PNG | **No realizable:** depende del paso 3. La carpeta de Drive no contiene los PNG sueltos, solo el ZIP |

## Metadatos obtenidos
| Campo | Valor |
|---|---|
| Nombre | `PAQ-01_integracion.zip` |
| ID | `1zqqbAwA24rkl1uQrpX9V2YK9_jVa_uUr` (coincide con la orden 010) |
| Tamaño | **37 345 304 bytes** (coincide con la orden 010) |
| Tipo | `application/zip` |
| Propietario / último en modificar | Compu Forero (`compuforero@gmail.com`) |
| Creado / modificado | 2026-11-30T02:25:26Z |
| Visibilidad | `PRIVATE` · no está en la papelera |
| Revisión | una sola (`0B1o4N9g_eQYva2t4Q1EvM0tkeE5sWTNabkc5cTBvcG91dWJJPQ`, 2026-11-30T02:25:26Z, `canDownload: true`) |
| Capacidades vistas por el conector | `canEdit`, `canTrash`, `canMoveItemWithinDrive`, `canAddChildren` = false (el archivo no lo creó este conector; es lo esperado y no impide leer) |
| Ruta | `GLOBALT-AUDIOVISUAL` (`1Eye4c8f…`) → `Francisco-Julian-Olaya` (`1rQSZtGQ…`) → `PAQ-01_integracion.zip`: **coincide con la ruta aprobada** |
| Contenido de la carpeta `Francisco-Julian-Olaya` | `Pruebas-de-voz` (carpeta), `prueba_conexion.txt` (30 bytes) y `PAQ-01_integracion.zip`; la búsqueda devolvió además un token de página siguiente que no se siguió |
Lo único que coincide con la orden son el ID, el tamaño y la ruta; el **SHA-256 de la orden (`df168b0a…a4dd`) no se pudo contrastar con nada**.

## Control positivo: el mecanismo de descarga funciona con archivos pequeños
`download_file_content` sobre `prueba_conexion.txt` (30 bytes, ID `1VE4NRXM8tKJcoDDbWfjpugST7_iBX5TU`) guardó el contenido en el entorno de ejecución: 30 bytes, SHA-256 `d25a195ae48afc6e2911a647a4d53bca997b1a7f9cd0ea9058c35b2ade64564b`. Es decir, el conector sí entrega bytes y se pueden hashear; **el único obstáculo es el tamaño del ZIP**. Ese hash solo prueba el mecanismo; no se contrastó con ningún valor de referencia.

## Qué lo desbloquearía (decisión del productor o de dirección; yo no cambio nada)
1. **Partir el paquete en archivos de menos de 10 MB** en Drive (por ejemplo, los siete PNG por separado o en varios ZIP) y guardar un manifiesto con el SHA-256 de cada pieza: así el conector podría descargarlos. Hay que ver si cada PNG pesa menos de 10 MB (el ZIP completo pesa 37 MB, unos 5,3 MB de media por archivo, pero eso es una media y no está comprobado pieza por pieza).
2. **O** ejecutar `tools/paquete/integrar_paq01.py` en el equipo del productor con el ZIP descargado (procedimiento en `03-storyboard/INTEGRACION_PAQ01.md`) y subir el `registro_integracion.json` resultante.
Mientras tanto, las escenas P07, P09 y P10 siguen probadas solo con imágenes sintéticas (Orden 010) y no hay render con arte real.

## Qué no hice
No intenté trocear la descarga ni usar `rclone`, `curl` u otra vía fuera del conector; no usé `share_file`, `update_file`, `copy_file` ni `request_access`; no pedí tokens ni credenciales; no modifiqué ningún otro archivo del repositorio.
