# Guía: documentación de `NOTAS_E.md`, `NOTAS_R.md`, `NOTAS_S.md`

Objetivo: cada archivo de notas debe **explicar por completo el comportamiento** de los `.jasb` de su carpeta (**E**, **R** o **S**), para que quien mantenga la batería entienda qué se prueba, qué resultado se espera y por qué, sin tener que adivinar a partir de una tabla de una línea.

## Convención recomendada (por caso)

### `NOTAS_E.md`

1. **Intro breve:** qué tipo de fallo se espera (p. ej. compilación con `jbc`, código ≠ 0), reglas de aridad o tema común.
2. **Por cada `e_*.jasb`:** un encabezado `## nombre_archivo.jasb` con:
   - Qué hace el programa *si compilara*.
   - Qué se valida (aridad, alias, etc.).
   - Resultado esperado (error semántico, fragmento típico del mensaje).
   - Motivo pedagógico / enlace con la API o el compilador.
3. **Comando típico** para reproducir (opcional al final).

### `NOTAS_R.md`

1. Marco (compilar + ejecutar, dependencias `jbc`/VM).
2. **Por cada `r_*.jasb`:** secciones con objetivo, comportamiento **línea a línea** o bloque a bloque, **tabla de salida estándar** si hay varias líneas, notas para mantenedores (tipos, palabras reservadas, cambios de VM).

### `NOTAS_S.md`

1. Marco (estrés: tiempo, memoria, qué presiona).
2. **Por cada `s_*.jasb`:** fases del programa (bucles, tamaños), invariantes (p. ej. longitud de cadena que no debe cambiar), salida esperada, falsos positivos al refactorizar.

## Estado del repositorio (auditoría)

Las baterías enumeradas en `BATTERY_PREFIXES` del script [`gen_notas_ers.py`](../scripts/gen_notas_ers.py) tienen `NOTAS_E.md` / `NOTAS_R.md` / `NOTAS_S.md` **regenerables** con una sección por cada `.jasb` de la carpeta correspondiente: comentarios `#` iniciales del fuente, texto fijo sobre qué implica E/R/S y enlace al archivo.

- **Regenerar todo:** desde la raíz del repo, `python tests/scripts/gen_notas_ers.py`.
- **No se sobrescriben** las baterías en `SKIP_BATTERIES` (ahora mismo `P3_30_cadenas_utilidades` y `P3_31_extraer_subtexto_y_alrededor`), donde las NOTAS están **redactadas a mano** y sirven de referencia de estilo.
- **Alcance:** solo `*.jasb` **directamente** dentro de `E/`, `R/` y `S/` de cada batería (no recorre subcarpetas). Donde haya módulos o casos anidados (p. ej. bajo `P1_14_usar_modulos/S/...`), siguen valiendo las NOTAS locales por tema (`NOTAS_LIMITE200.md`, etc.).
- **Baterías sin `E/`/`R/`/`S/` pero con `.jasb` en la raíz** (p. ej. `S_estres_vital_analytics`, carpetas bajo `tests/estres/`): el script genera u **actualiza** un `NOTAS_S.md` en esa raíz describiendo esos programas.
- **`NOTAS_S.md` vs `NOTAS_S_PRODUCCION.md`:** en algunas baterías conviven ambos; el generador solo toca `NOTAS_S.md`. El archivo `*_PRODUCCION.md` es documentación adicional que no debe borrarse al regenerar.

- **Referencia al estilo narrativo completo (no generado):** [P3_31_extraer_subtexto_y_alrededor/E/NOTAS_E.md](../P3_31_extraer_subtexto_y_alrededor/E/NOTAS_E.md) y **R**/**S** en la misma carpeta.
- **Referencia alineada al mismo criterio:** [P3_30_cadenas_utilidades/E/NOTAS_E.md](../P3_30_cadenas_utilidades/E/NOTAS_E.md) (y **R**/**S** en esa carpeta).

El contenido **autogenerado** es plantilla útil para mantenimiento; si una batería necesita el mismo nivel que P3_30/P3_31, hay que enriquecer o sustituir a mano y **añadir** esa carpeta a `SKIP_BATTERIES` (o quitarla del prefijo procesado) para no perder el trabajo en la siguiente regeneración.

## Relación con otros documentos

- [CONVENTIONES.md](CONVENTIONES.md): significado de las carpetas **E**/**R**/**S**.
- [EJECUCION.md](EJECUCION.md): comandos reales de compilación y VM.
