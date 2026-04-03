# P3_35 — Notas E

Los `.jasb` en **E/** deben fallar en compilación con `jbc`. El foco aquí es la sintaxis de `define_concepto`.

## `e_cu_p35_define_concepto_sin_argumento.jasb`

- **Qué prueba:** `define_concepto` sin el texto del concepto.
- **Esperado:** error de sintaxis porque tras la palabra clave debe venir una expresión, típicamente un literal de texto.

## `e_cu_p35_define_concepto_como_sin_descripcion.jasb`

- **Qué prueba:** presencia de `como` sin expresión posterior.
- **Esperado:** error indicando que falta la descripción después de `como`.

## `e_cu_p35_define_concepto_como_palabra_reservada.jasb`

- **Qué prueba:** se usa una palabra reservada (`si`) donde debería ir la descripción.
- **Esperado:** error de sintaxis / expresión inválida tras `como`.
