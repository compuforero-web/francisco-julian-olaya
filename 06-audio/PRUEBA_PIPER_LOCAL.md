# Prueba de voces neuronales Piper en equipo local — procedimiento reproducible (Orden 007)

**Fecha:** 2026-11-29 · **Autor:** Claude Code · **Para:** Edwin (equipo local autorizado)
**Candidatas (elegidas por dirección):** `es_MX-ald-medium` y `es_MX-claude-high` del repositorio `rhasspy/piper-voices`.
**Lo que NO hice y por qué:** no descargué ni escuché estas voces. En la sesión de Claude `huggingface.co` está bloqueado por política (403) y **no lo rodeo**. Las licencias que figuran abajo son las que **declara dirección** tras leer las fichas (`AUDITORIA_DIRECCION_006.md`); yo no las he verificado.

## 1. Versiones y licencias (a confirmar con la ficha descargada)
| Componente | Versión fijada | Licencia | Estado |
|---|---|---|---|
| `piper-tts` (motor) | 1.8.0 (PyPI) | GPL-3.0-or-later | Verificada por mí en `pip show` |
| `onnxruntime` | la que instale `piper-tts` 1.8.0 (el script la registra) | MIT | De memoria |
| Voz `es_MX-ald-medium` | revisión: el script registra el *commit* exacto | Dataset: **Unlicense** (declarado por dirección) | **Por verificar** en la ficha `MODEL_CARD` que descarga el script |
| Voz `es_MX-claude-high` | ídem | Dataset: **Apache-2.0** (declarado por dirección) | **Por verificar** |
Dirección pidió «verificar revisión exacta y condiciones antes de distribución». El script lo automatiza: guarda cada `MODEL_CARD`, comprueba que mencione la licencia declarada (si no, falla con código 3) y guarda el *commit* del repositorio (cabecera `X-Repo-Commit`), los tamaños y los SHA-256.

## 2. Requisitos
Python 3.10 o superior con `venv`, conexión a `huggingface.co` desde **su** equipo y ~300 MB libres. No hace falta cuenta ni credenciales. Las voces **no se suben a Git** (`*.onnx` está en `.gitignore`).

## 3. Pasos (uno por vez)
Desde la raíz del repositorio actualizado:
```bash
git switch claude/fase-01-investigacion && git pull
```
Ejecutar la prueba (crea un entorno aislado, instala `piper-tts==1.8.0`, descarga, sintetiza y mide):
```bash
tools/voces/probar_piper.sh ~/prueba_piper
```
Si algo falla, el script lo dice y sale con un código: 2 descarga fallida, 3 hash o licencia no coinciden, 1 otros.
Resultados: abra `~/prueba_piper/informe_piper.md`. Los audios están en `~/prueba_piper/audio/` (un WAV por bloque de V04 y seis frases de pronunciación).

## 4. Qué debe escuchar una persona (el informe trae las casillas)
Claridad; acento aceptable para el proyecto; pronunciación de «Argáez», «Quijano», «Olaya» y «1816»; ritmo sobrio; artefactos. **Nadie del equipo de IA ha escuchado estas voces**: la valoración es humana. Las voces de este repositorio son mexicanas, no colombianas.

## 5. Compartir el resultado con el director (sin binarios)
Copie solo los informes pequeños y las fichas, no los `.onnx` ni los WAV:
```bash
mkdir -p 06-audio/resultados_piper && cp ~/prueba_piper/informe_piper.json ~/prueba_piper/informe_piper.md ~/prueba_piper/hashes_obtenidos.json 06-audio/resultados_piper/ && cp -r ~/prueba_piper/fichas 06-audio/resultados_piper/
```
```bash
git add 06-audio/resultados_piper && git commit -m "Resultados de la prueba local de Piper" && git push origin claude/fase-01-investigacion
```
Los WAV puede enviarlos usted directamente al director si quiere que los escuche.

## 6. Cómo leer los tiempos
El informe compara la duración de cada bloque con el hueco literal de V04 y con el de la propuesta P1 (`02-guion/EVALUACION_TIEMPOS_V04.md`). Piper añade por defecto 0,2 s de silencio tras cada frase; está incluido en las duraciones. Con Piper **no se acelera** la voz (parámetros por defecto).

## 7. Cómo verifiqué el script (sin las voces reales)
Con un servidor de voces simulado local (`file://`) y un `piper` de pega: descarga completa y síntesis (código 0), hash esperado distinto (3), ficha sin la licencia declarada (3), origen inexistente (2) y reutilización de hashes (0). Están en `tools/pruebas/ejecutar_pruebas.sh`. **Eso valida el flujo, no las voces.**
