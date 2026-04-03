# P3_37 — Notas S

## `s_p37_recordar_reabrir_lote.jasb`

- **Objetivo:** someter a un lote corto la doble forma de `recordar` en una sola sesión de memoria.
- **Fases:** se abre una memoria, se registran 30 conceptos simples `nodo_i` y 30 pares `clave_i -> dato_i`; luego se agrega un concepto final literal `nodo_final` y un par final único `clave_final -> dato_final`; por último se verifican `nodo_final` y `clave_final` sin cerrar entre medias.
- **Salida esperada:** `nodo_final`, línea vacía, `dato_final`, línea vacía.
