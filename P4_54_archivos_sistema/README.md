# P4_54 — Archivos: `abrir_archivo` / `fs_*`, líneas, bytes, listado

Ítem de catálogo **P4 · 54** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Primitivas de **I/O de archivos** del host (fopen/fclose, glob / FindFirstFile). La VM implementa `OP_FS_LISTAR` (listado con patrón tipo glob) y el resto de opcodes `OP_FS_*` documentados en `ir_format.h`.

- **E/** Firma de llamadas incorporadas: sin argumentos donde hace falta ruta o datos; fallo de compilación con `jbc`. Casos **permisos / disco lleno / rutas del host** no son portables: ver `E/NOTAS_E.md`.
- **R/** Caminos felices: escribir y leer líneas, `fs_leer_texto`, alias `fs_*`, bytes binarios, `listar_archivos` / `fs_listar`, `existe_archivo` y archivo inexistente, y **`r_p54_rutas_subcarpeta.jasb`** (10 archivos en subcarpeta, rutas `sub/fN.txt`, listado con glob, nota sobre `concatenar` + `str_desde_numero`). Ejecutar **con directorio de trabajo** en `R/` (las rutas relativas apuntan ahí).
- **S/** Presión de `abrir_archivo` / `cerrar_archivo` y de escritura línea a línea. Ver `S/NOTAS_S.md`.

**Compilar y ejecutar:** [docs/EJECUCION.md](../../docs/EJECUCION.md). Ejemplo desde `R/`:

```bat
..\..\..\sdk-dependiente\jas-compiler-c\bin\jbc.exe r_p54_smoke_lineas_existe.jasb -o %TEMP%\p54.jbo
..\..\..\sdk-dependiente\jasboot-ir\bin\jasboot-ir-vm.exe %TEMP%\p54.jbo
```

**Artefactos:** los `.jasb` en **R/** y **S/** pueden dejar archivos `p54_r_*` y `p54_s_*` en el mismo directorio; son seguros de borrar tras revisar la salida.

**Nota léxica:** `fin_archivo` es palabra reservada; no usar `imprimir fin_archivo(fh)` (el parser lo confunde con la palabra clave). Asignar antes: `entero x = fin_archivo(fh)` y luego `imprimir x`. Igualmente evitar nombres de variable `a` si es reservado en su contexto.
