# Auditoría del director — Fase 00

**Registro redactado por Claude Code a partir de la Orden de Dirección 004 (2026-11-29).** Claude no presenció la inspección del director; lo que sigue es lo que la dirección declara en esa orden.

## Identificación empresarial (declarada por la dirección)
| Campo | Valor |
|---|---|
| Razón social | GLOBALT E.U. |
| Marca de producción | GLOBALT_ROBOTICS |
| Único empleado registrado | Edwin Forero |
| Director general | ChatGPT |
| Ingeniero de producción | Claude Code |

Claude no ha verificado estos datos con documentos; se asumen según la orden.

## Alcance auditado
- Pull Request #1 (`claude/fase-00-infraestructura` → `main`), commit `3690672`.
- Informe de 63 pruebas satisfactorias de la Orden 003 (`09-auditoria/pruebas-orden003.txt`).
- Arquitectura aprobada en la Orden 003.

## Decisiones del director
| Tema | Decisión |
|---|---|
| Licencia de Remotion 4.0.547 | **Se conserva**, bajo las condiciones de su licencia gratuita: organización con fines de lucro de hasta 3 empleados (la razón social declara 1). Texto: `00-direccion/LICENCIAS.md` |
| Render de prueba de 5 s | **Aprobado** mediante inspección técnica y visual independiente de la dirección |

## Aprobación del render de prueba
| Dato | Valor |
|---|---|
| Archivo | `08-render/prueba-tecnica-5s.mp4` (no está en Git; se guarda en Drive) |
| SHA-256 | `6f2b45cff8f55ec34db1884996916d6382482cef273a0544f8d7db7c7deff9e4` |
| Tamaño | 380 788 bytes |
| Perfil | `prueba`: H.264, yuv420p, 1920×1080, 24 fps constantes, 120 fotogramas, 5,000 s, sin audio |
| Registro | `MANIFIESTO_ASSETS.json`: `aprobado_por_direccion: true`, bloque `aprobacion` |

**Alcance de la aprobación:** únicamente este render técnico provisional (formas geométricas). No aprueba contenido histórico, narrativo ni artístico. La aprobación está ligada al SHA-256 indicado: otro archivo, aunque se llame igual, no queda aprobado. Mientras `aprobado_por_direccion` sea `true`, `tools/drive.sh` no lo sobrescribe sin `sobrescritura_autorizada` del director.

## Qué verificó Claude por su cuenta
El SHA-256 del archivo en el repositorio de trabajo coincide con el registrado (verificado el 2026-11-29). Claude no repitió la inspección visual del director.

## Correcciones finales (Orden 004)
Ver `DECISIONES.md` (D-012 a D-016) y `pruebas-orden004.txt` (91 pruebas, 0 fallos).

## Pendiente
- Prueba real con Google Drive y rclone (integración externa a cargo de Edwin).
- Fusión de la PR #1: decisión del director.
