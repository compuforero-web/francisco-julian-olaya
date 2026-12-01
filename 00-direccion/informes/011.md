# Informe — Orden 011: transferencia autorizada por fragmentos e integración real

**Fecha:** 2026-11-30 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion` · **PR:** #2 (sin fusionar)
**Commit de trabajo (previo a este informe):** `c03bbfae8876ebc7cf05087e51692e355b285a25`
Informes anteriores: `informes/005.md` a `010.md`; prueba del conector: `00-direccion/PRUEBA_CONECTOR_DRIVE.md`.

## Resumen
- **Transferencia correcta:** descargué con `download_file_content` (único mecanismo usado) las cinco partes y el `manifest.json`. **Los cinco hashes individuales coinciden**; el ZIP reconstruido pesa **37 345 304 bytes** y su **SHA-256 es `df168b0a…a4dd`, idéntico al de la orden**; el ZIP se abre sin errores y contiene siete PNG, `registro.json` y `LEEME`.
- **Integración real:** extracción segura fuera de Git, hashes del registro coincidentes, verificación técnica 7/7, **alfa 45 de R-C01-D confirmada y corregida en copia** (hash nuevo registrado, original intacto), bordes de R-C01-B corregidos también en copia, pies de R-C01-B correctos.
- **Composición ajustada al arte real** (anclajes, tamaños, vela anclada, máscara en las manos) y **renders reales de P07, P09 y P10** (1920×1080, 24 fps, H.264 `yuv420p`; 114, 84 y 48 fotogramas).
- **Hoja de contacto real ligera** para auditoría en Git (≈ 650 KB). Los MP4 no están en Git ni en Drive.
- **Pruebas:** 162 pasaron, 0 fallaron. **No equivalen a aprobación artística**, que no declaro.

## Restricciones cumplidas
Solo el conector autorizado (sin `curl`, credenciales ni cambios de permisos); sin servicios, sin RunPod, sin tocar el servidor, sin fusionar la PR #2, `GUION_V04.md` intacto, sin binarios pesados en Git ni exposición de Drive.

## Archivos
`03-storyboard/INTEGRACION_PAQ01_REAL.md` (resultado, ajustes y defectos), `INTEGRACION_PAQ01.md` (aviso de actualización), `03-storyboard/datos/recursos.json` y documentos derivados regenerados (`LISTA_RECURSOS.md`, `PAQUETE_PRODUCCION_01.md`), `07-animacion/src/EscenaE05.tsx` y `datos/escenas_e05.props.json`, `tools/storyboard/verificar_paquete.py`, `generar_props_escenas.py`, `tools/paquete/crear_sinteticos.py`, `09-auditoria/escenas-reales/hoja_P07_P09_P10_REAL_CANDIDATO.jpg`, `09-auditoria/paq01-real/{registro_integracion,correcciones}.json`, `09-auditoria/pruebas-orden011.txt`, `MANIFIESTO_ASSETS.json`, `DECISIONES.md` (D-040 a D-042), `ESTADO_PROYECTO.md`, `TAREAS.md`.

## Comandos
Conector: `download_file_content` ×6. Local: `cat part01…part05`, `sha256sum`, `python3 -I tools/paquete/integrar_paq01.py --zip … --destino … --corregir-bordes`, `verificar_paquete.py --previsualizar/--analizar`, `npx remotion render src/index.ts EscenaP07|P09|P10 … --public-dir=<trabajo>`, `bash tools/pruebas/ejecutar_pruebas.sh` → 162/0.

## Defectos documentados (detalle en `INTEGRACION_PAQ01_REAL.md` §5)
Doble puerta (el fondo ya trae una y el marco añade otra); varias fuentes de luz en el fondo; **rostro del niño nítido y expresivo, más definido de lo previsto**; leve costura translúcida de las manos a la altura del cuello; sin sombra de contacto de los pies; subtítulo y etiqueta de IA tapan las piernas (P07) y las manos (P09); la hoja de modelo trae texto, logotipo y un dibujo de pueblo (solo referencia); la iglesia con torre en la ventana no representa un edificio concreto; ampliación por interpolación sin falta de nitidez evidente.

## Limitaciones
1. **No declaro aprobación artística:** la identidad, el estilo y la continuidad los decide dirección.
2. Los **MP4 no se exportaron**: están solo en el almacenamiento temporal de la sesión; la hoja JPG es el único material visual en Git. El conector solo me permite subir contenido que yo mismo pase por mi contexto, lo cual no es práctico para vídeos.
3. Los ajustes de anclaje se hicieron por inspección visual de previsualizaciones; son de ojo y quizá requieran afinarse.
4. Licencias de Chatterbox y voz de referencia siguen pendientes; Drive real 16/16, reportado por el productor.

## Pendientes de dirección
Revisión visual y decisión sobre rostro, costura de manos, subtítulo y etiqueta, ambientación; decidir si se sube a Drive la versión corregida (con hash nuevo y `aprobado_por_direccion`); canal para exportar MP4 si se desean; siguientes planos y tarjeta final. PR #2 sigue abierta.
