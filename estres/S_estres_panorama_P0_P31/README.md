# S_estres_panorama_P0_P31

Estrés **autocontenido** que recorre en un solo `.jasb` buena parte del lenguaje alineado con las baterías **P0_01 … P3_31** (control de flujo, funciones, macros, flotante y trig, conversiones y texto, registro, `vec`/`mat4`, listas, mapas, bits, `seleccionar`, `romper`/`continuar`, `extraer_subtexto` y utilidades de cadena). No usa `usar` ni módulos externos.

## Ejecución

Desde esta carpeta (o con rutas absolutas):

```text
jbc s_estres_panorama_P0_P31.jasb -e
```

## Resultado esperado (`ITERS = 500`)

Salida estándar, en orden:

1. `426200` — checksum entero (depende de `ITERS`; si cambias la constante, vuelve a ejecutar y actualiza esta tabla).
2. Línea vacía.
3. `PANORAMA_P0_P31_OK`
4. Línea vacía.
5. `1495` — valor final acumulado en `cap.n`.

## Ajuste de carga

En el propio `.jasb`, `constante entero ITERS = 500`. Sube el valor para medir rendimiento en máquinas rápidas; el checksum y `cap.n` cambiarán.

## Compilador

`jbc` se enlaza con **`-O2`**. La optimización de IR (`ir_optimize` de jasboot-ir) está disponible con **`jbc ... --ir-opt`** (experimental; validar salida respecto a la misma compilación sin el flag).

## VM

Rendimiento en cadena/subcadenas mejora con la VM reciente (caché `text_len`, `extraer_subtexto` sin copiar la cadena completa, `put` idempotente en caché).
