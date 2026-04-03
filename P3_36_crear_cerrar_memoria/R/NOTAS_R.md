# P3_36 — Notas R

## `r_p36_smoke_reabrir.jasb`

- **Objetivo:** verificar que `crear_memoria(...)` abre una memoria usable, que `cerrar_memoria()` cierra sin error y que una reapertura posterior sobre el mismo archivo no rompe el acceso básico.
- **Flujo:** abrir memoria en `../salidas/r_smoke/p36_smoke.jmn`; si `salidas/r_smoke/` no existe, `crear_memoria(...)` debe crear esa carpeta antes de persistir el `.jmn`. Luego se hace `recordar "edad" con valor 25`, `buscar "edad"` y se guarda el identificador interno en `r1`; se cierra; se reabre el mismo `.jmn`; se repite `buscar "edad"` en `r2`.
- **Salida esperada:** `1` (porque `r1 > 0`), luego `edad` (porque `imprimir_id resultado` resuelve el texto buscado), luego línea vacía, luego `1` (porque `r1 == r2`), y otra línea vacía.

## `r_p36_intentar_atrapa_memoria_sin_cerrar.jasb`

- **Objetivo:** demostrar que el error por retornar desde una función dejando memoria persistente abierta puede capturarse con `intentar`.
- **Flujo:** `abrir_y_salir_mal()` abre una memoria, graba un valor y hace `retornar 0` sin `cerrar_memoria()`. Como esa memoria fue abierta en ese mismo bloque de función, la VM rechaza salir de la función sin cerrarla. La llamada ocurre dentro de `intentar`, así que `atrapar err` recibe el mensaje y luego cierra explícitamente la memoria para que el programa termine limpio.
- **Salida esperada:** `atrapado: ...`, línea vacía, `1` (porque `err` contiene la idea de que la memoria "aun no se ha cerrado"), línea vacía.
