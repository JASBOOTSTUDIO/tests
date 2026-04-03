# P3_32 — `buscar_en_texto`, `contiene_texto`, `termina_con`

Ítem de catálogo **P3 · 32** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Búsqueda de subcadena (`strstr`) y comprobación de sufijo. En el compilador, `buscar_en_texto` y `contiene_texto` son **sinónimos** (misma emisión: `OP_MEM_CONTIENE_TEXTO_REG`). También existen formas AST de **sentencia** (`NODE_CONTIENE_TEXTO`, `NODE_TERMINA_CON`) que escriben en la variable `resultado`; esta batería prioriza la forma **llamada / expresión** documentada en la referencia del lenguaje.

- **E/** Aridad distinta de **2** en las tres APIs (mensajes claros en `jbc`). Ver `E/NOTAS_E.md`.
- **R/** Valores 0/1 esperados y equivalencia buscar/contiene. Ver `R/NOTAS_R.md`.
- **S/** Varios estrés sobre la misma cadena larga en caché: por API (`contiene_texto`, `buscar_en_texto`, `termina_con`), alternados y casos verdadero/falso. Ver `S/NOTAS_S.md`.
