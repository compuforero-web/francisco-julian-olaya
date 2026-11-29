# Informe — Orden 005: investigación histórica independiente

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion`
**Commit de trabajo (previo a este informe):** `1039c29fd9341c9014be594db0e7c0ed7f009a93`

## Resultado en una línea
**Entrega parcial por bloqueo:** no se pudo leer ninguna fuente histórica; no se confirmó ningún dato. Se entrega la matriz de verificación y el registro del bloqueo, tal como prevé la orden.

## Orden y alcance
Orden 005 (`00-direccion/ORDEN_ACTUAL.md`): investigar fuentes sobre Francisco Julián Olaya (actas, boletines, padre José Antonio Olaya, edad, fecha y lugar de muerte, Andrés Quijano, tradición oral), registrar URL, autor, fecha, página, cita y certeza, y no inventar. Sin imágenes, audio ni guion. Sin tocar servidores ni otros proyectos.

## Archivos
| Archivo | Cambio |
|---|---|
| `01-investigacion/REVISION_INDEPENDIENTE.md` | Nuevo: registro de intentos, lo que reportó el buscador (no verificado), matriz de verificación (11 filas), fuentes candidatas, riesgos |
| `FUENTES.md` | Nota de la Orden 005; **sin filas nuevas** (ninguna fuente leída) |
| `ESTADO_PROYECTO.md`, `TAREAS.md`, `DECISIONES.md` (D-017) | Actualizados |
| `00-direccion/INFORME_ACTUAL.md` y `informes/005.md` | Este informe y su copia |

## Comandos y pruebas
- `git clone` de `main` (560b89f) y creación de la rama.
- 8 búsquedas web (4 estándar, 4 extendidas): funcionaron, pero devuelven resúmenes del buscador, no el texto de las páginas.
- 4 agentes de lectura sobre 12 URL de 10 dominios: **12 de 12 fallaron** con `getaddrinfo ENOTFOUND` (dominio fuera de los permitidos de la sesión, según el error).
- Prueba con `curl` por el proxy de la sesión para comprobar alcanzabilidad: **denegada por el clasificador de permisos**. No la reintenté ni busqué rodeos.
- No hubo cambios de código; no se ejecutaron pruebas automáticas.

## Resultados
Lo único obtenido son **afirmaciones del buscador, no verificadas**, atribuidas a páginas que no pude abrir: La Mesa (Cundinamarca), ejecución el 7 de octubre de 1816 junto al teniente Andrés Quijano; hijo de José Antonio Olaya; negativa a delatar al padre; grado de alférez; atribución a Morillo. **La edad no apareció.** No apareció ningún acta, boletín con cita archivística, expediente ni documento primario. Detalle y certeza por afirmación: `REVISION_INDEPENDIENTE.md` §2–3.

## Limitaciones
- Sin lectura directa: no hay autor, fecha, página ni cita textual de ninguna fuente.
- Las coincidencias entre resúmenes del buscador no prueban fuentes independientes.
- La mayor parte de lo localizado es secundario, local o escolar; el núcleo «no delató a su padre» parece tradición institucional, aún sin documento que lo respalde.
- Una fila de la matriz (grado de alférez con Nariño) incluye una **hipótesis mía** sobre un posible anacronismo; está marcada como tal y no proviene de ninguna fuente.

## Errores
- La primera comprobación con `curl` falló por un error de comillado mío (URL con paréntesis); la repetición fue denegada por permisos. Sin efecto sobre el repositorio.

## Pendientes
1. Desbloquear acceso: permitir los 10 dominios (www.mesunos.org, enciclopedia.banrepcultural.org, www.eltiempo.com, sites.google.com, prezi.com, rtvcplay.co, academiahistoria.org.co, ruborpuebloscundinamarca.blogspot.com, skrptta.blogspot.com, www.urosario.edu.co) o aportar los textos, y repetir la lectura.
2. Buscar fuentes primarias (AGN, archivo parroquial, Reconquista).
3. Cerrar la matriz y registrar en `FUENTES.md` solo lo leído.
4. Drive real sigue pendiente (integración externa).
