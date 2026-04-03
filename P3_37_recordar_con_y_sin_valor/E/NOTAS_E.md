# P3_37 — Notas E

## `e_cu_p37_recordar_sin_concepto.jasb`

- **Qué prueba:** uso de `recordar` sin ninguna expresión después de la palabra clave.
- **Esperado:** error de compilación por expresión faltante; según el punto en que el parser detecte el corte, el mensaje puede aparecer recién al llegar al siguiente token de bloque.

## `e_cu_p37_recordar_con_valor_sin_valor.jasb`

- **Qué prueba:** forma incompleta `recordar "x" con valor` sin el valor final.
- **Esperado:** error de compilación por valor faltante; según el punto en que el parser detecte el corte, el mensaje puede aparecer recién al llegar al siguiente token de bloque.
