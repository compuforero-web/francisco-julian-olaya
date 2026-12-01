# Revisión histórica independiente — Francisco Julián Olaya (Orden 005)

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Rama:** `claude/fase-01-investigacion`

## 0. Estado y advertencia
**Revisión BLOQUEADA en su parte principal: no se pudo leer ninguna fuente directamente.**
Por eso este documento **no confirma ningún dato histórico**. Contiene (a) el registro honesto de lo intentado, (b) lo que el buscador *reportó* sobre el tema, marcado como **no verificado**, y (c) una matriz de verificación con las fuentes candidatas que deben leerse. No hay autor, fecha, página ni cita textual de ninguna fuente, porque no se leyó ninguna. Nada de lo siguiente debe usarse en el guion como hecho.

## 1. Registro de intentos
| Intento | Resultado |
|---|---|
| 8 búsquedas web (4 estándar, 4 extendidas) con el nombre, el padre, Andrés Quijano, La Mesa, 1816, Morillo, AGN y Academia de Historia | Funcionaron: devuelven títulos, URL y un **resumen generado por el buscador** de cada consulta. No son lecturas de las páginas |
| Lectura directa de 12 URL (10 dominios) mediante 4 agentes de lectura | **Las 12 fallaron** con `getaddrinfo ENOTFOUND` (el dominio no resuelve en la red de la sesión). Dominios: www.mesunos.org, enciclopedia.banrepcultural.org, www.eltiempo.com, sites.google.com, prezi.com, rtvcplay.co, academiahistoria.org.co, ruborpuebloscundinamarca.blogspot.com, skrptta.blogspot.com, www.urosario.edu.co |
| Comprobación con `curl` por el proxy de la sesión | **Denegada** por el clasificador de permisos. No se reintentó ni se rodeó |
| Archivo General de la Nación, Academia Colombiana de Historia, otros archivos | No consultados: sin acceso a páginas. La búsqueda tampoco devolvió expediente alguno del AGN sobre el caso |

Para desbloquear, un administrador debe permitir en la red de la sesión los 10 dominios de la tabla (más los que se añadan en la matriz) o proporcionar el texto de las fuentes.

## 2. Qué reportó el buscador (NO VERIFICADO)
Resúmenes del buscador, atribuidos por él a las páginas indicadas. Ninguno se contrastó con el texto original. Los resúmenes de distintas consultas pueden provenir de las mismas páginas, así que **la coincidencia entre ellos no cuenta como corroboración independiente**.

| Afirmación reportada | Página a la que la atribuye el buscador (URL tal como la devolvió) | Tipo probable | Certeza |
|---|---|---|---|
| Francisco Julián Olaya, patriota (mártir) de La Mesa, Cundinamarca, ejecutado en 1816 | mesunos.org/cultura/francisco-julian-olaya-martir-de-la-independencia/ · sites.google.com/view/fjolamesa-edu-co/francisco-julian-olaya | Secundaria local / institucional | No verificado |
| Fecha: 7 de octubre de 1816 | mesunos.org (mismo artículo) | Secundaria local | No verificado |
| Lugar: plaza de La Mesa (de Juan Díaz) | mesunos.org; sites.google.com/…/quienes-somos | Secundaria local / relato escolar | No verificado |
| Ejecutado junto al teniente Andrés Quijano | mesunos.org | Secundaria local | No verificado |
| Hijo de José Antonio Olaya, dirigente patriota de La Mesa; ejecutado por no entregarlo o no delatar su escondite | Historia del colegio (sites.google.com); enciclopedia.banrepcultural.org «José Antonio Olaya Bolívar y José Ignacio Rodríguez» (según el buscador) | Relato institucional + enciclopedia (por leer) | No verificado |
| Luchó junto a su padre en guerrillas; recibió el grado de alférez de Nariño | mesunos.org | Secundaria local | No verificado; ver §4 (cronología) |
| Fusilado por tropas de Pablo Morillo | Historia del colegio; un comentario de lector en mesunos.org (que el propio artículo no afirma) | Relato escolar / comentario no verificado | No verificado |
| Mártires de La Mesa junto al coronel José Ignacio Rodríguez | eltiempo.com/archivo/documento/MAM-427922 | Prensa (archivo) | No verificado |
| «Adolescente» | Un blog (ruborpuebloscundinamarca.blogspot.com) | Blog | No verificado; **la edad exacta no apareció en ningún resumen** |
| Existe una dramatización radial sobre su vida | rtvcplay.co/radioteatros-al-oido/radioteatro-dominical/francisco-julian-olaya | Ficción/divulgación | Es una obra, no evidencia histórica |

**No apareció** en ningún resultado: actas, boletines académicos, expedientes, consejos de guerra ni documentos primarios que respalden el caso. La búsqueda indicó que no halló referencia del AGN.

## 3. Matriz de verificación
Estado de todas las filas: **PENDIENTE** (sin acceso a fuentes).
| # | Dato a verificar | Lo que afirman las referencias localizadas | Evidencia necesaria / fuente candidata | Estado |
|---|---|---|---|---|
| 1 | Edad al morir | No consta (solo «adolescente» en un blog) | Partida de bautismo (archivo parroquial de La Mesa), acta o sentencia, biografía académica con cita | Pendiente |
| 2 | Fecha de muerte | 7-oct-1816 | Acta de ejecución, expediente de la Reconquista (AGN), crónica coetánea, boletín de historia con cita archivística | Pendiente |
| 3 | Lugar de muerte | Plaza de La Mesa (de Juan Díaz) | Igual que fila 2 | Pendiente |
| 4 | Quién ordenó y ejecutó | Atribuido a Morillo / tropas realistas (relato escolar y comentario) | Documento del Consejo de Guerra o del Tribunal de Purificación; estudios de la Reconquista | Pendiente |
| 5 | Padre José Antonio Olaya: identidad y papel | Dirigente patriota de La Mesa | Fuente documental; aclarar si la entrada de Banrepcultural «José Antonio Olaya Bolívar» es la misma persona | Pendiente |
| 6 | Andrés Quijano: grado, relación, destino | Teniente, ejecutado con él | Mismos documentos de las filas 2–4 | Pendiente |
| 7 | Actas y expedientes primarios | Ninguno localizado | AGN (Colonia/Reconquista), archivos locales, Archivo Histórico de Cundinamarca | Pendiente |
| 8 | Boletines académicos | Ninguno localizado en la búsqueda | Boletín de Historia y Antigüedades (Academia Colombiana de Historia): se identificó un número (BHA-198) como **candidato sin leer**; no se sabe si trata del caso | Pendiente |
| 9 | Tradición oral (negarse a delatar al padre) | Relato del colegio; base del lema «el precio del silencio» | Distinguir tradición de documento. Registrar quién la fijó por primera vez | Pendiente |
| 10 | Grado de alférez / servicio con Nariño | Mesunos | Hoja de servicios o decreto. **Posible anacronismo a verificar** (hipótesis de Claude, no de una fuente): Nariño estaba preso o fuera del país hacia 1816; comprobar la cronología | Pendiente |
| 11 | Homónimos | El buscador mezcla a **José Olaya (Perú, 1823)** y **Enrique Olaya Herrera** | No fusionar biografías | Control |

## 4. Fuentes candidatas a leer (no leídas)
URL tal como las devolvió el buscador. Su contenido no está comprobado.
1. https://www.mesunos.org/cultura/francisco-julian-olaya-martir-de-la-independencia/
2. https://enciclopedia.banrepcultural.org/Jos%C3%A9_Antonio_Olaya_Bol%C3%ADvar_y_Jos%C3%A9_Ignacio_Rodr%C3%ADguez
3. https://www.eltiempo.com/archivo/documento/MAM-427922
4. https://www.eltiempo.com/colombia/otras-ciudades/los-fusilamientos-de-hace-un-siglo-cronica-sobre-la-ejecucion-de-varios-proceres-en-3526575 (el buscador no dijo que mencione a Olaya)
5. https://sites.google.com/view/fjolamesa-edu-co/francisco-julian-olaya y …/quienes-somos
6. https://academiahistoria.org.co/boletines/BHA-198.pdf (el buscador no confirmó que contenga el caso)
7. https://rtvcplay.co/radioteatros-al-oido/radioteatro-dominical/francisco-julian-olaya (dramatización)
8. https://ruborpuebloscundinamarca.blogspot.com/2013/?m=1 y http://skrptta.blogspot.com/2012/02/historia-de-cundinamarca-martires-de.html (blogs)
9. https://www.urosario.edu.co/sites/default/files/2024-05/quien-es-quien-en-1816.pdf
10. https://prezi.com/e5qi7szs4scz/ied-francisco-julian-olaya-la-mesa/ (presentación escolar)

Por leer, y sin enlace conocido: catálogo del AGN, archivo parroquial de La Mesa, estudios académicos de la Reconquista (1816–1819).

## 5. Riesgos para el guion (si dirección decide avanzar)
- El núcleo narrativo («no delató a su padre») descansa, hasta donde se pudo ver, en **tradición institucional local**, no en documentos.
- La edad, el responsable de la ejecución y el grado militar tienen versiones o vacíos sin resolver.
- Riesgo de confusión con José Olaya (Perú, 1823).
- Las coincidencias entre los resúmenes del buscador no prueban independencia de fuentes.

## 6. Qué no se hizo
No se generaron imágenes, audio, guion ni personajes. No se completó ningún dato no comprobado. No se añadió ninguna fuente a `FUENTES.md`.
