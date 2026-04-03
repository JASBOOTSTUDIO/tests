# Casos S de P3_38

## `s_p38_busquedas_lote_y_captura.jasb`

- Registra un lote corto de claves con valores distintos.
- Ejecuta búsquedas separadas para comprobar que `resultado` no queda pegado al valor anterior.
- Cierra con una búsqueda inexistente dentro de `intentar`.
- La expectativa es capturar el mensaje de error sin dañar la memoria abierta ni el flujo restante del programa.
