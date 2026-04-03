# P3_36 — Notas E

Los `.jasb` en **E/** cubren tanto errores de compilación como errores de ejecución. El foco es la forma sintáctica de `crear_memoria` / `cerrar_memoria` y la disciplina de cerrar explícitamente la memoria abierta.

## `e_cu_p36_crear_memoria_sin_coma.jasb`

- **Qué prueba:** falta la coma entre la ruta y la capacidad de nodos.
- **Esperado:** error de sintaxis al encontrar un segundo valor pegado a la llamada sin separador válido.

## `e_cu_p36_crear_memoria_cuatro_argumentos.jasb`

- **Qué prueba:** más argumentos de los aceptados por la forma actual (`ruta`, `cap_nodos`, `cap_conexiones`).
- **Esperado:** error de sintaxis / aridad por argumento extra.

## `e_cu_p36_cerrar_memoria_con_argumento.jasb`

- **Qué prueba:** `cerrar_memoria` con argumento cuando la forma actual no lo acepta.
- **Esperado:** error indicando que `cerrar_memoria()` no recibe ese argumento.

## `e_rt_p36_memoria_sin_cerrar.jasb`

- **Qué prueba:** abrir una memoria persistente y terminar el programa sin llamar a `cerrar_memoria()`.
- **Esperado:** error de ejecución indicando que la memoria quedó abierta y que debe cerrarse explícitamente antes de finalizar.
