# Casos E de P3_38

## `e_rt_p38_clave_inexistente.jasb`

- Abre memoria persistente vacía.
- Ejecuta `buscar "fantasma"` sin registrar antes la clave.
- El comportamiento esperado es error de ejecución con mensaje de clave inexistente.
- La prueba sirve para evitar falsos positivos donde `resultado` quedaba con una clave no registrada.
