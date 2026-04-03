# Casos R de P3_38

## `r_p38_resultado_basico.jasb`

- Crea una memoria persistente corta para aislar la prueba.
- Registra un concepto simple (`animal`) y una clave con valor (`edad -> veinticinco`).
- Verifica que `buscar "animal"` deja en `resultado` el mismo concepto.
- Verifica que `buscar "edad"` sustituye `resultado` por el valor asociado.
- Repite una tercera búsqueda para confirmar que `resultado` se sobreescribe entre llamadas.
