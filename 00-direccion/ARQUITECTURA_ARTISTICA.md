# Arquitectura artística — decisión de dirección

**Animación cinematográfica híbrida 2.5D** (decisión de ChatGPT, director general; Orden 003). Se registra como requisito de diseño: **ninguna de estas funciones está implementada todavía** ni se han generado recursos históricos.

Qué debe permitir el sistema más adelante, y qué implica para la ingeniería:

| Capacidad futura | Implicación técnica prevista (sin implementar) |
|---|---|
| Capas independientes de profundidad | Cada escenario se compone de capas separadas con valor de profundidad (z) en `05-escenarios`; Remotion compone por capas |
| Paralaje | Desplazamiento por capa proporcional a su profundidad, dirigido por la cámara |
| Movimiento de cámara | Cámara virtual (posición, zoom, rotación) como componente único; la prueba técnica de la fase 00 ya usa zoom y paneo simples |
| Iluminación y partículas | Efectos como capas/componentes separados, activables por plano |
| Integración de clips generados por IA | Entran como assets de video en Drive con registro de procedencia y licencia en `MANIFIESTO_ASSETS.json` y `FUENTES.md`; requieren aprobación del director; deben cumplir el perfil de video del proyecto |
| Subtítulos sincronizados | Archivo de tiempos (p. ej. SRT/JSON) derivado de la narración, renderizado como componente |
| Pistas independientes de narración, música y efectos | Tres pistas separadas en `06-audio`; mezcla final a un único flujo AAC 48 kHz antes de validar con el perfil `final` |

## Pendientes de dirección antes de implementar
Resolución mínima y formato de las capas; criterio de uso de clips IA; herramienta de narración; fuente tipográfica. Se decidirán en las fases correspondientes.
