# Informe — Orden 010: integración del primer paquete de arte real (PAQ-01)

**Fecha:** 2026-11-30 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `87d95a4d9b22b7b673f1c13733a383e7c77983a8`
Informes anteriores: `informes/005.md` a `009.md`.

## Resumen
- **Bloqueo:** no pude obtener el ZIP del PAQ-01. Una petición HTTPS al enlace de Drive recibió **403 del proxy de salida** y `rclone` no está instalado ni hay remoto configurado en esta sesión. **No eludí la política, no pedí tokens, no amplié permisos ni toqué remotos.** Por tanto **no verifiqué el hash real, no validé el arte, no revisé los pies de C01-B ni la alfa de R-C01-D en el archivo real y no hay ningún render con arte real.**
- **Preparado lo que la orden pide para ese caso:** procedimiento local reproducible (`tools/paquete/integrar_paq01.py`), análisis de composición, composición Remotion de **P07, P09 y P10** con movimiento 2.5D y documentación (`03-storyboard/INTEGRACION_PAQ01.md`).
- **Probado solo con imágenes sintéticas**, rotuladas «PRUEBA SINTÉTICA · NO ES ARTE REAL»: la composición compila, renderiza las tres escenas con la duración correcta (114, 84 y 48 fotogramas a 24 fps) y los scripts se comportan como se espera.
- **Pruebas:** 162 pasaron, 0 fallaron (144 anteriores + 18 nuevas). Recuerdo que **no equivalen a verificación artística**.

## Restricciones cumplidas
Sin servicios contratados, sin RunPod, sin modificar el servidor, sin fusionar la PR #2, sin binarios en Git (solo una hoja de contacto sintética de ≈ 200 KB, rotulada), `GUION_V04.md` intacto, sin credenciales. Crédito «Una producción de GLOBALT EU» reservado a la tarjeta final.

## Lo que hice, por solicitud de la orden
| Solicitud | Resultado |
|---|---|
| Verificar hash del ZIP | **No posible** (sin acceso). El script lo comprueba contra el SHA-256 de la orden y se detiene si no coincide; probado con ZIP sintético |
| Extraer de forma segura fuera de Git | Implementado y probado: rechaza `..`, rutas absolutas, archivos inesperados, destinos dentro del repositorio |
| Ejecutar `verificar_paquete.py` | Integrado en el flujo; probado solo con sintéticos |
| Bordes, composición y anclajes | `--analizar` mide cuánto de cada pieza de C01 queda tapada por capas más cercanas (aviso > 20 %); los anclajes son **estimados** y quizá deban ajustarse con el arte real |
| R-C01-D alfa 45 en esquina | Se detecta; `--corregir-bordes` la pasa a 0 en una copia de `trabajo/`, **sin alterar el original**, y registra el hash viejo y el nuevo. Probado con un caso sintético equivalente (alfa 45 en la esquina inferior izquierda) |
| Pies del recorte de C01-B | Aviso automático si tocan el borde o la base se ensancha; **la revisión visual es de dirección** |
| Superposición marco, mesa y manos; sin duplicar cuerpos ni manos | P07 usa cuerpo (B); P09 usa cabeza (D) y manos (E); una regla impide mezclar B con D o E; análisis de solapamiento |
| Composición Remotion de P07, P09, P10 con 2.5D | `EscenaE05.tsx` y `escenas_e05.props.json` (derivado del storyboard); render sintético a media resolución |

## Archivos
`tools/paquete/integrar_paq01.py`, `tools/paquete/crear_sinteticos.py`, `tools/storyboard/verificar_paquete.py` (`--analizar`), `tools/storyboard/generar_props_escenas.py`, `tools/storyboard/generar_storyboard.py` (regla de duplicados), `07-animacion/src/EscenaE05.tsx`, `Root.tsx`, `datos/escenas_e05.props.json`, `03-storyboard/INTEGRACION_PAQ01.md`, `09-auditoria/escenas-sinteticas/hoja_P07_P09_P10_SINTETICO.png`, `09-auditoria/pruebas-orden010.txt`, `MANIFIESTO_ASSETS.json` (ZIP declarado, **sin verificar**), `DECISIONES.md` (D-037 a D-039), `ESTADO_PROYECTO.md`, `TAREAS.md`.

## Comandos
`curl` al enlace de Drive (403, un intento), `python3 -I tools/storyboard/generar_props_escenas.py`, `npx tsc --noEmit`, `npx remotion render src/index.ts EscenaP07|P09|P10 … --public-dir=<sintéticos> --scale=0.5`, `bash tools/pruebas/ejecutar_pruebas.sh` → **162 pasaron, 0 fallaron**. Procedimiento con arte real en `INTEGRACION_PAQ01.md` §2.

## Limitaciones y observaciones
1. **Sin el ZIP real no puedo afirmar nada sobre el arte:** ni hashes, ni resolución, ni recorte, ni identidad.
2. La **posición de la vela** y los **anclajes** de las piezas son estimaciones; el resplandor por código puede no coincidir con la vela dibujada.
3. La etiqueta de IA a **60 px** ocupa dos líneas y ≈ 780 px de ancho en el margen inferior derecho; es lo que pide el criterio provisional, pero compite con el subtítulo. Conviene que dirección la vea sobre el arte real.
4. P09 no incluye la mesa (L2) porque el storyboard no la lista en ese plano; si las manos quedan flotando, añadir L2 es un cambio de storyboard que decide dirección.
5. Los subtítulos usan el texto de V04 sin sincronía con voz real.
6. Licencias de Chatterbox y voz de referencia siguen pendientes; Drive real 16/16 sigue siendo lo reportado por el productor.
7. Interpolación: la orden indica que las resoluciones fueron ampliadas por interpolación; el verificador mide ancho mínimo pero no detecta falta de nitidez.

## Pendientes de dirección
Hacer llegar el ZIP a un equipo que lo procese (productor) o autorizar un medio para recibirlo aquí; ejecutar §2; revisar pies, identidad, solapamientos y vela; decidir sobre P09/L2; confirmar hashes y subir correcciones a Drive solo con aprobación. PR #2 sigue abierta.
