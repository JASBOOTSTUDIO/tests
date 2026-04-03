# Casos E (compilacion) — P3_33

## `e_p33_json_literal_clave_reservada.jasb`

- Clave `a` en `objeto { ... }` (misma regla que `json { ... }`): `a` es palabra reservada del lenguaje.
- Debe fallar en compilación; el mensaje debe indicar usar otro identificador o la clave entre comillas dobles (p. ej. `"a": valor`).

## `e_cu_p33_json_stringify_muchos_args.jasb`

- Tres argumentos en `json_stringify`; el compilador solo permite el handle y la sangria opcional.
- Debe fallar en compilación con mensaje que mencione la aridad de `json_stringify`.
