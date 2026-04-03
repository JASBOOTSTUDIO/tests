# P3_36 — Notas S

## `s_estres_p36_reabrir_bucle.jasb`

- **Objetivo:** someter a estrés el ciclo de vida de la memoria neuronal con muchas aperturas y cierres seguidos sobre el mismo archivo.
- **Fases:** 40 iteraciones de `crear_memoria("../salidas/s_stress/p36_stress.jmn", ...)` → `recordar "iteracion" con valor i` → `cerrar_memoria()`; si `salidas/s_stress/` no existe, la implementación debe crearla. Al final se reabre el mismo archivo y se consulta el último valor persistido.
- **Salida esperada:** `40`, línea vacía, `1`, línea vacía.
- **Qué vigila:** que el runtime no quede corrupto tras reaperturas repetidas y que el último valor grabado siga accesible al final.
