# P3_30 — Notas R (regresión)

Los programas deben **compilar** con `jbc` y **ejecutarse** en la VM. Documentan el “camino feliz” de utilidades de cadena del ítem P3·30.

Ejecución: ver [docs/EJECUCION.md](../../docs/EJECUCION.md) (`jbc` … `-o` … y `jasboot-ir-vm`, o envoltorios `bin\jb.cmd` / `bin\jbc.cmd` si el monorepo los define).

**Convención importante:** Para valores **texto** devueltos por builtins (`minusculas`, `str_minusculas`, etc.), **asignar primero a una variable `texto`** y luego `imprimir` esa variable. Un `imprimir minusculas("…")` directo puede tiparse u optimizarse como entero en algunos builds y la salida deja de ser legible. Igualmente, usar `lista<texto>` cuando la lista contendrá textos de `dividir_texto`, para que `mem_lista_obtener` y `imprimir` respeten el tipo texto.

---

## `r_p30_smoke.jasb`

### Objetivo

“Smoke” integral: `concatenar`, `longitud` / `longitud_texto`, `minusculas` / `str_minusculas`, `dividir_texto` → `lista<texto>`, recorrido e impresión de elementos y `mem_lista_liberar`.

### Comportamiento por bloque

1. `texto msg = concatenar("Hola", "Mundo")` → **HolaMundo**. `imprimir msg`, luego línea vacía.
2. `imprimir longitud("abc")` → **3** (tres caracteres). Línea vacía.
3. `imprimir longitud_texto("xyz")` → **3**. Línea vacía.
4. `texto tmin = minusculas("HOLA")` → **hola**. `imprimir tmin`. Línea vacía.
5. `texto tmin2 = str_minusculas("AbC")` → normalización a minúsculas de cada carácter según VM → **abc**. `imprimir tmin2`. Línea vacía.
6. `lista<texto> L = dividir_texto("uno,dos,tres", ",")` — tres tokens. `imprimir mem_lista_tamano(L)` → **3**. Línea vacía.
7. `imprimir L` — representación de depuración/resumen de lista (p. ej. línea que contiene algo como `[lista id=… tamano=3]` según versión de VM). Línea vacía **no** suele seguir a esta línea hasta el mismo patrón del bucle (el archivo no imprime "" justo después de `imprimir L`; revisar salida real: tras tamano=3 viene `imprimir L` y luego entra el bucle sin `imprimir ""` intermedio antes de `tres`). *Alineación con el comentario del .jasb:* después de la línea de lista sigue el bucle que imprime cada elemento y `""` cada vez.

   Secuencia del archivo fuente: tras `imprimir L` no hay `imprimir ""`; el bucle hace `imprimir mem_lista_obtener(L, i)` y `imprimir ""`. Por tanto en la salida aparece la línea de lista, luego **tres**, línea vacía, **dos**, línea vacía, **uno**, línea vacía.

8. Bucle `i` de `mem_lista_tamano(L) - 1` down to **0**: imprime **tres**, **dos**, **uno**, cada uno seguido de línea vacía.
9. `mem_lista_liberar(L)` — libera recursos; sin salida extra si el programa termina ahí.

### Tabla de salida estándar (orden)

| Orden | Contenido |
|------:|-----------|
| 1 | `HolaMundo` |
| 2 | *(vacío)* |
| 3 | `3` |
| 4 | *(vacío)* |
| 5 | `3` |
| 6 | *(vacío)* |
| 7 | `hola` |
| 8 | *(vacío)* |
| 9 | `abc` |
| 10 | *(vacío)* |
| 11 | `3` |
| 12 | *(vacío)* |
| 13 | *(formato de lista; contiene tamaño 3)* |
| 14 | `tres` |
| 15 | *(vacío)* |
| 16 | `dos` |
| 17 | *(vacío)* |
| 18 | `uno` |
| 19 | *(vacío)* |

La fila 13 depende del formato exacto de `imprimir` sobre `lista` en tu build; lo relevante para regresión manual es que **11** sea `3` y **14–18** sean los tres strings en orden índice descendente.

---

## `r_p30_dividir_alias.jasb`

### Objetivo

Comprobar que **`dividir`** es alias de **`dividir_texto`**: misma semántica con dos argumentos (texto, separador) y resultado `lista` de fragmentos.

### Comportamiento

- `lista L = dividir("x|y", "|")` — dos partes **x** e **y**.
- `imprimir mem_lista_tamano(L)` → **2**.
- `imprimir ""` → línea vacía.

### Salida esperada

| Orden | Contenido |
|------:|-----------|
| 1 | `2` |
| 2 | *(vacío)* |

### Notas

- Aquí se usa `lista L` sin parámetro de tipo; solo se imprime el tamaño entero, no los elementos, así que no hace falta `lista<texto>` para la salida actual.
- Si se ampliara el `.jasb` para imprimir `mem_lista_obtener`, convendría `lista<texto>` para coherencia con `r_p30_smoke`.
