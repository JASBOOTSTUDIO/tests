# Casos E de P3_40

## `e_cu_p40_aprender_sin_concepto.jasb`

- Usa `aprender` sin proporcionar el concepto.
- Debe fallar en compilación con un mensaje claro.

## `e_cu_p40_aprender_con_incompleto.jasb`

- Usa `aprender "animal" con` sin completar `peso <valor>`.
- Debe fallar en compilación pidiendo `peso <valor>`.

## `e_cu_p40_aprender_peso_sin_peso.jasb`

- Llama `aprender_peso` con un solo argumento.
- Debe fallar en compilación por aridad inválida.
