## P3_33 JSON Nativo

Cobertura para `json_parse`, `json_stringify`, `json_objeto_obtener`, `json_lista_obtener`, `json_lista_tamano` y conversiones escalares desde JSON.

Subcarpetas:

- `R/`: casos de resultado correcto.
- `S/`: estrés (objetos anidados, arrays largos, round-trip `stringify` → `parse`; casos `objeto` / `json { }` declarativos en `s_p33_estres_declarativo_*`; panorama **`s_p33_estres_integracion_json_completo.jasb`**, ver `S/NOTAS_S.md`).
- `E/`: errores esperados (JSON inválido en tiempo de ejecución; aridad en compilación — ver `E/NOTAS_E.md`).

Contrato:

- `json_parse(texto)` devuelve un handle JSON opaco.
- `json_objeto_obtener` y `json_lista_obtener` devuelven otro handle JSON.
- `json_a_entero`, `json_a_flotante`, `json_a_texto` y `json_a_bool` convierten el handle al tipo pedido. Para mostrar flotantes con seguridad usar `imprimir_flotante json_a_flotante(...)`.
- `json_stringify(handle)` serializa en una sola línea (JSON compacto, sin espacios extra).
- `json_stringify(handle, sangria)` con `sangria` entero entre **1** y **16** produce salida multilínea con esa cantidad de espacios por nivel de anidación; **0** equivale al compacto (útil si el segundo argumento es una variable).
