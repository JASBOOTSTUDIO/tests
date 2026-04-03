# Casos S de P3_41

## `s_p41_varias_conexiones.jasb`

- Tres aristas salientes desde `ctx` con el mismo peso inicial.
- Mide con `imprimir_flotante mem_obtener_fuerza(...)` en varios puntos del flujo.
- Tras `reforzar("ctx", 15)` comprueba subida en `a` y en `c`; tras `penalizar("ctx", 8)` comprueba bajada respecto a esos picos.

Salida de referencia (VM trace, una corrida): `0.8700`, `0.8700`, `1.0000`, `1.0000`, `0.9200`, `0.9200` (seis números separados por líneas vacías en el programa).
