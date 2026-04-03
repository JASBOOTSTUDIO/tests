# P3_34 — Notas E

Los `.jasb` en **E/** deben fallar en compilación con `jbc`. Aquí no se está validando aridad de la llamada normal, sino la sintaxis de la **sentencia AST** con destino explícito.

## `e_cu_p34_copiar_texto_sin_destino.jasb`

- **Qué prueba:** `copiar_texto("hola")` usado como sentencia AST, pero sin la parte `en destino`.
- **Esperado:** error de sintaxis/uso indicando que tras `copiar_texto(...)` se esperaba `en <destino>`.

## `e_cu_p34_ultima_palabra_sin_destino.jasb`

- **Qué prueba:** `ultima_palabra("hola mundo")` sin destino.
- **Esperado:** mismo criterio: el compilador debe exigir la forma `ultima_palabra(...) en destino`.

## `e_cu_p34_ultima_palabra_destino_reservado.jasb`

- **Qué prueba:** destino inválido por usar una palabra reservada (`si`).
- **Esperado:** error indicando que ahí se esperaba un nombre de variable elegido por el usuario, no una palabra reservada.
