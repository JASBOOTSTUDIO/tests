# madurez_p0_p34 — Notas S

## `madurez_p0_p34_main.jasb`

- **Qué se prueba:** integración realista multiarchivo desde `P0_01` hasta `P3_34`.
- **Fases:** imports con varios estilos, carga numérica y de colecciones, bloques de texto/JSON, sentencias AST de texto, `mat4`/`vec4`, control de flujo y captura de error.
- **Invariantes:**
  - Debe compilar y ejecutar completo con `jbc`.
  - Debe terminar con el tag `ok`.
  - Los acumulados `json_acc`, `ast_acc` y `gpu_rounds` deben permanecer positivos.
- **Salida esperada actual:** `593989`, `120`, `2897`, `12`, `ok` con líneas vacías intermedias.
