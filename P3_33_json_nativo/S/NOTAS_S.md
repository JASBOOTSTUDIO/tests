# Estrés P3_33 (`S/`)

## `s_p33_estres_tabla_y_tipos.jasb`

- Documento con `items` (array de objetos), `meta` (objeto con entero y flotante), `sin_elementos` (`[]`), `flags` (booleans) y round-trip `json_stringify` → `json_parse`.
- Tras cargar `items`, `meta`, `vacia` y `flags`, hace de inmediato `json_stringify(doc)` → `json_parse` e imprime el tamaño de `items` en el documento reparsed (primera línea de salida del bloque: debe coincidir con `2`).
- Luego comprueba tamaños (`2`, `0`, `3`), un boolean en `flags`, campos de filas de `items`, y `pi` con `imprimir_flotante`.
- El round-trip se coloca **antes** de las expresiones anidadas profundas sobre `items` para no depender del orden de reutilización de registros en el codegen.

## `s_p33_estres_profundidad_y_sumas.jasb`

- Árbol `l1`…`l4`, suma de `[10,20,30]` (= 60), suma de 0…19 (= 190) y un `json_stringify(..., sangria)` multilínea al final.

## `s_p33_estres_declarativo_muchos_escalares.jasb`

- Literal `json { }` solo con **escalares**: 30 enteros `escala_01`…`escala_30`, `suma_triangular` 465, flotante `pi_aprox`, texto `etiqueta`, y claves reservadas del lenguaje como JSON entre comillas (`"a"`, `"de"`, `"que"`).
- Comprueba lectura puntual, `imprimir_flotante` al final (evita concatenar salida con el siguiente `imprimir`).

## `s_p33_estres_declarativo_hibrido_suma.jasb`

- **Capsula declarativa** (`json { }` plano) junto a **array largo** construido con `json_parse` sobre un texto embebido (`nums` 1…25); bucle suma = 325 y coincide con `suma_esperada` en la capsula.

## `s_p33_estres_declarativo_roundtrip_plano.jasb`

- Objeto declarativo con muchas claves hermanas (`k01`…`k20`, `titulo`, `"a"`), luego `json_stringify` → `json_parse` y lectura de varias propiedades; al final `json_stringify(..., sangria)` sobre la copia.

## `s_p33_estres_declarativo_bloque_objeto.jasb`

- Declaración `objeto paquete { clave: valor ... }` (sin alias `json`), 15 enteros `p01`…`p15`, `checksum` = 120 (triangular), clave reservada `"que"` entre comillas.

## `s_p33_estres_integracion_json_completo.jasb`

- **Un solo programa** que encadena lo cubierto en P3_33 hasta aquí: `objeto manifest { … }` (expectativas), `objeto capsula = json { … }` (solo escalares + clave reservada `"de"`), documento tipo **tabla** vía `json_parse`, **round-trip** `json_stringify` → `json_parse` sobre `doc` **antes** del uso intensivo de `items`/`meta`/`flags`, cadena **`l1`…`l4`** con suma de `y` (= 60), serie **0…19** (= 190), payload **1…25** (= 325), lectura de `capsula`/`manifest`, **stringify** compacto de `capsula`, **stringify con sangría** del árbol, y **`imprimir_flotante`** de `pi` en `meta` al final.
- Salida referencia (órden de líneas): `2` `2` `0` `3` `1` `1` `b` `1` `99` `60` `190` `325` … textos y enteros de capsula/manifest, JSON compacto de capsula, bloque multilínea del árbol, `3.2500`.

### Nota (limitación actual del compilador)

- En el `jbc` probado, los literales `json { }` con **listas `[…]`** u **objetos `json { }` anidados** como valores provocan fallo del compilador (acceso inválido). Estos estrés usan solo mapas planos de escalares en el literal y delegan tablas en `json_parse` cuando hace falta.
