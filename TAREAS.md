# Tareas

## Fase 00 — Infraestructura
- [x] Estructura de carpetas y archivos base
- [x] Evaluación Remotion + FFmpeg (viable)
- [x] Entorno reproducible (package.json con versiones fijas, package-lock.json)
- [x] Prueba técnica 5 s (formas, cámara, transiciones, texto) y verificación FFprobe
- [x] Diseño del almacenamiento en Drive (tools/drive.sh, DRIVE.md)
- [x] Repo privado `compuforero-web/francisco-julian-olaya` y rama subida
- [x] Pull Request de la fase 00 abierta (sin fusionar)
- [x] Bundle verificado, pruebas repetidas, 3 fotogramas, recuperación y licencias documentadas
- [x] Orden 003: Drive seguro, verificador por perfiles, aclaración de determinismo, arquitectura 2.5D registrada, pruebas positivas/negativas (63/63)
- [x] Orden 004: aprobación del render y de la licencia registradas; rutas de destino, `Rclone.existe`, verificación remota tras subir, aclaración de atomicidad; 91 pruebas con regresión
- [x] Integración externa: remote `fjo-drive` y prueba real 16/16 (reportado por el productor); pendiente subir el render de prueba aprobado
- [x] Licencia de Remotion confirmada y autorizada por la dirección (Orden 004, D-012)
- [ ] Decisión de fusión de la PR #1 por el director → fase 01 (solo con su autorización)

## Fase 01 — Investigación histórica
- [x] Orden 005: revisión independiente entregada (rama `claude/fase-01-investigacion`, PR sin fusionar) con bloqueo de acceso web documentado y matriz de verificación
- [ ] **Desbloquear la lectura de fuentes** (dirección/administrador: permitir 10 dominios o aportar textos) y repetir la lectura directa
- [ ] Localizar fuentes primarias (actas, expedientes, partida de bautismo, boletines con cita archivística)
- [ ] Verificar edad, fecha, lugar, responsables, Andrés Quijano y tradición oral (matriz §3)
- [ ] Aprobación del director antes de cualquier guion

## Orden 006 — Revisión narrativa y preproducción sonora (adenda 006-A)
- [x] Auditoría del guion V02 frente al dictamen (`02-guion/AUDITORIA_GUION_V02.md`)
- [x] Propuesta V03 condensada 46 s + epílogo + tarjeta final (`02-guion/PROPUESTA_V03_CLAUDE.md`), sin sustituir V02
- [x] Evaluación de voces gratuitas (`06-audio/EVALUACION_VOCES.md`) y prueba provisional de locución con duración medida (`06-audio/PRUEBA_LOCUCION.md`)
- [x] Evaluación de legibilidad de la tarjeta final, incluido celular (`09-auditoria/LEGIBILIDAD_TARJETA_FINAL.md`)
- [ ] **Director:** elegir epílogo (A/B/C o propio); aclarar si las imputaciones militares de H01 apuntan a Francisco Julián, a su padre o a ambos; verificar en el facsímil BHA 222 p. 465 si el impreso consigna la muerte y el nombre de pila
- [ ] **Director:** decidir locutor humano o TTS; si TTS, autorizar `huggingface.co` o aportar voces
- [ ] Aprobar recorte de fuentes en la tarjeta final y la etiqueta permanente de IA
- [ ] Medir la locución real del locutor elegido (el punto de equilibrio es ≈ 140 ppm)
- [ ] Al componer la entrega final, usar el crédito «Una producción de GLOBALT EU» (`PruebaTecnica.tsx` conserva «GLOBALT_ROBOTICS» porque su render de 5 s ya está aprobado como prueba técnica)

## Orden 007 — Preproducción: animatic, voz y almacenamiento
- [x] Sincronizar `main` y la rama; leer V04 y `AUDITORIA_DIRECCION_006.md`
- [x] Animatic provisional de 60 s (literal y P1) verificado con perfil final (`03-storyboard/ANIMATIC_V04.md`)
- [x] Medición de la locución de V04 por segmento y opciones de ajuste (`02-guion/EVALUACION_TIEMPOS_V04.md`)
- [x] Procedimiento reproducible para Piper y para la prueba real de Drive; ambos ensayados con simulaciones
- [ ] **Director:** decidir P1 (historia 44 s, epílogo 10 s) u otra opción de tiempos; decidir si la etiqueta de IA también va sobre la tarjeta final y su tamaño
- [x] Piper evaluado por el productor (4,6 y 4,8 de 10): descartado como narrador; solo temporización
- [x] **Edwin:** Drive real 16/16 reportado por el productor; ruta unificada (Orden 008)
- [ ] Escuchar las voces Piper (una persona) y verificar licencias y revisión exacta antes de distribuir audio
- [ ] Inspección de la tarjeta final y de la etiqueta en celulares reales

## Orden 008 — Producción visual: diseño y storyboard
- [x] Sincronizar `main`; leer V04, auditorías 007, Piper y Chatterbox
- [x] Biblia visual, fichas de personajes, escenarios (`03-storyboard/BIBLIA_VISUAL.md`, `04-personajes/`, `05-escenarios/`)
- [x] Storyboard de 17 planos con montaje P1, capas 2.5D, cámara y continuidad (`STORYBOARD_V04_P1.md`)
- [x] 34 recursos con prompts reproducibles, semillas, tamaños y criterios (`PROMPTS_RECURSOS.md`, `LISTA_RECURSOS.md`)
- [x] Plan de locución con Chatterbox y lista de validación de licencia (`06-audio/PLAN_LOCUCION_CHATTERBOX.md`)
- [x] Ruta de Drive unificada; 131 pruebas, 0 fallos
- [ ] **Director:** aprobar o corregir el diseño visual, los rótulos opcionales y la tipografía
- [ ] **Director:** elegir herramienta gratuita de generación y dónde se ejecuta (sin servidor de producción ni RunPod)
- [ ] **Productor:** confirmar parámetros usados, autorización de la voz de referencia y licencia exacta de Chatterbox y del modelo; probar los bloques
- [ ] Contrastar vestuario y arquitectura (V-01, V-02) con fuentes iconográficas
- [ ] Decidir uso del facsímil auténtico (derechos) y verificar la plaza actual (V-07)
- [ ] Inspeccionar etiqueta y tarjeta en celulares reales

## Orden 009 — Corrección editorial y paquete de arte PAQ-01
- [x] P12 corregido («Francisco Julián Olaya · Andrés Quijano») con prueba negativa de identidad
- [x] Textos revisados contra GUION_V04 (b7 literal; comprobación automática); P15, P16 y P17 corregidos
- [x] Rostro interpretativo y ambientación interpretativa registrados; criterios provisionales aprobados
- [x] `PAQUETE_PRODUCCION_01.md` y `tools/storyboard/verificar_paquete.py` (144 pruebas, 0 fallos)
- [ ] **Dirección (ChatGPT):** generar y aprobar R-C01-A; luego E05 (L1–L3) y C01 (B, D, E)
- [ ] **Dirección:** ejecutar el verificador y revisar las previsualizaciones de P07, P09 y P10; ajustar anclajes y tamaños
- [ ] Subir a Drive lo aprobado y registrar SHA-256 con `aprobado_por_direccion`
- [ ] **Productor:** autorización de la voz de referencia y licencias exactas de Chatterbox; objetivo ≥ 8/10

## Orden 010 — Integración del PAQ-01 y escenas P07, P09, P10
- [x] Sincronizar `main`; leer la orden; comprobar acceso a Drive (bloqueado: proxy 403, sin rclone; no se eludió)
- [x] Procedimiento local reproducible y seguro de integración (`tools/paquete/integrar_paq01.py`)
- [x] Análisis de composición y anclajes (`verificar_paquete.py --analizar`); regla anti-duplicado de cuerpo y manos
- [x] Composición Remotion `EscenaP07`, `EscenaP09`, `EscenaP10` (sintéticas, rotuladas); 162 pruebas, 0 fallos
- [x] ZIP obtenido por fragmentos con el conector autorizado y SHA-256 `df168b0a…a4dd` confirmado (Orden 011)
- [ ] **Dirección:** revisar identidad de C01, rostro nítido, mesa/marco/manos y vela con el arte real (pies de R-C01-B: sin hallazgos)
- [x] Borde de R-C01-D (alfa 45) y de R-C01-B corregidos en copias con hash nuevo; pendiente subir a Drive solo con aprobación
- [ ] Decidir si P09 lleva la mesa (L2) y ver la etiqueta de 60 px sobre el arte real

## Orden 011 — Transferencia por fragmentos e integración real
- [x] Descargar cinco fragmentos y manifiesto por el conector; verificar hashes, reconstruir el ZIP y comprobar integridad
- [x] Integración real, corrección de bordes en copias, ajuste de anclajes al arte real
- [x] Renders reales de P07, P09 y P10 y hoja de contacto real ligera; 162 pruebas, 0 fallos
- [ ] **Dirección:** decidir sobre rostro nítido, costura de manos, rótulos que tapan, doble puerta, luces múltiples e iglesia de la ventana
- [ ] **Dirección:** canal autorizado para exportar los MP4 si se quieren ver; decidir si se sube a Drive la versión corregida
- [ ] Resto de planos del storyboard y tarjeta final

## Fases siguientes (sin iniciar; esperan dirección)
01 investigación · 02 guion · 03 storyboard · 04 personajes · 05 escenarios · 06 audio · 07 animación · 08 render · 09 auditoría · 10 entrega

## Orden 012 — Refinamiento cinematográfico y muestra
- [x] Planos P07, P09a, P09b y P10 refinados; muestra de 10,25 s a 720p; hoja de contacto V2; informes 012 y actual
- [ ] **Director:** evaluar el movimiento real de la muestra; decidir rostro nítido, plano de manos (P09b) y luz
- [ ] **Director:** confirmar etiqueta (44 px arriba) y alinear `estilo.json`/storyboard; sincronía de subtítulos con locución
- [ ] Canal para llevar MP4 a Drive sin pasar el binario por el contexto
- [ ] No iniciar otros paquetes hasta revisar la muestra

## Orden 013 — Movimiento orgánico
- [x] Auditoría del movimiento de 012, prototipo 013, perfil `muestra013`, pruebas, hojas de contacto, métricas 012 vs 013, informes 013 y actual
- [x] `estilo.json` y storyboard alineados con la orden 012 (etiqueta 44 px arriba)
- [ ] **Director:** evaluar `muestra_013_720p.mp4` frente a la 012; decidir si el movimiento local basta
- [ ] **Director:** decidir si se generan piezas separadas (párpados abiertos/cerrados, pupilas, mechones, dedos, manga) para un rig 2D local, o se acepta el techo actual
- [ ] Investigar la causa de los fotogramas corruptos con render en paralelo
- [ ] No iniciar otros paquetes hasta revisar la muestra 013

