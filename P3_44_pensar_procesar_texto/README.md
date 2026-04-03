# P3_44 — `pensar`, `procesar_texto`

Ítem de catálogo **P3 · 44** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

- **`pensar(expr)`** — un argumento. Evalúa el id de texto/concepto, ejecuta razonamiento multipath en la VM (`OP_MEM_PENSAR` → `jmn_razonamiento_multipath` cuando hay integración JMN) y escribe el id resultante en la variable sistema **`resultado`** (misma convención que `buscar`).
- **`procesar_texto(expr)`** — un argumento. Invoca `OP_MEM_PROCESAR_TEXTO` / `jmn_procesar_texto` sobre el id de cadena; el valor de la expresión sigue siendo el id en el registro de destino (útil en asignaciones o `imprimir_id`).

- **E/** aridad 0 o 2+ argumentos: error de compilación con `codegen_error_if_bad_arity_pensar_procesar_texto` en `jas-compiler-c/src/codegen.c`. Ver `E/NOTAS_E.md`.
- **R/** memoria temporal, `recordar`, `pensar` y comprobación de `resultado`; `procesar_texto` en expresión. Ver `R/NOTAS_R.md`.
- **S/** muchas iteraciones de `pensar` y `procesar_texto` sobre la misma memoria; salida acotada al final. Ver `S/NOTAS_S.md`.

Compilador: `visit_call_sistema` (`pensar`, `procesar_texto`). VM: `vm.c` (`OP_MEM_PENSAR`, `OP_MEM_PROCESAR_TEXTO`).
