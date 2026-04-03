# S_estres_panorama_P0_P34

Estrés **autocontenido** que extiende el panorama histórico `P0_01 … P3_31` hasta cubrir también **P3_33** (JSON nativo) y **P3_34** (`copiar_texto` / `ultima_palabra` como sentencias AST). No usa `usar` ni módulos externos.

## Ejecución

Desde esta carpeta (o con rutas absolutas):

```text
jbc s_estres_panorama_P0_P34.jasb -e
```

## Resultado esperado (`ITERS = 400`)

Salida estándar, en orden:

1. `46569` — checksum entero final.
2. Línea vacía.
3. `PANORAMA_P0_P34_OK`
4. Línea vacía.
5. `1198` — valor final de `cap.n`.
6. Línea vacía.
7. `3731` — acumulado `json_hits`.
8. Línea vacía.
9. `2800` — acumulado `ast_score`.

Los valores exactos dependen de `ITERS`; si cambias la constante, vuelve a ejecutar y actualiza este documento.

## Alcance

Por vuelta ejercita:

- Núcleo P0: `principal`, `imprimir`, enteros, aritmética, comparaciones, texto, `si`, `mientras`, `romper`, `continuar`.
- P1: funciones, macros, flotantes, conversiones, `seleccionar`.
- P2: `registro`, `mat4`, `vec4`, listas, mapas, bits.
- P3_30–P3_32: `concatenar`, `minusculas`, `contiene_texto`, `extraer_subtexto`.
- **P3_33:** `json_parse`, `json_objeto_obtener`, `json_lista_obtener`, `json_lista_tamano`, `json_a_entero`, `json_a_bool`, `json_stringify`.
- **P3_34:** `copiar_texto(expr) en destino` y `ultima_palabra(expr) en destino`.

## Ajuste de carga

En el propio `.jasb`, `constante entero ITERS = 400`. Sube el valor si quieres más presión; cambiarán el checksum y los acumulados finales.
