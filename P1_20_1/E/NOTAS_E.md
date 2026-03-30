# P1_20_1 — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p1201_duplicar_variable_funcion_local.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: dos declaraciones `funcion f` en el mismo bloque de `principal` (variable ya declarada en el alcance).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_duplicar_variable_funcion_local.jasb`](./e_cu_p1201_duplicar_variable_funcion_local.jasb).

---

## `e_cu_p1201_fin_funcion_faltante.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: bloque de funcion global sin `fin_funcion` antes del siguiente constructo (`principal`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_fin_funcion_faltante.jasb`](./e_cu_p1201_fin_funcion_faltante.jasb).

---

## `e_cu_p1201_flotante_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: asignar a `flotante` el nombre de una funcion global (`duplicar`) sin contexto `funcion`.
  - El compilador rechaza usar el identificador de funcion global como valor escalar.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_flotante_funcion_global.jasb`](./e_cu_p1201_flotante_funcion_global.jasb).

---

## `e_cu_p1201_funcion_global_sin_nombre.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: definicion de funcion global requiere identificador de nombre despues de `funcion`; no puede ir `(` directo.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_funcion_global_sin_nombre.jasb`](./e_cu_p1201_funcion_global_sin_nombre.jasb).

---

## `e_cu_p1201_funcion_nombre_sin_contexto.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: el nombre de una funcion global no puede usarse como valor en una asignacion a `entero`
  - (solo es valido donde se espera tipo `funcion`, p. ej. argumento o `funcion f = ...`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_funcion_nombre_sin_contexto.jasb`](./e_cu_p1201_funcion_nombre_sin_contexto.jasb).

---

## `e_cu_p1201_funcion_orden_superior_sin_retornar.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: funcion que declara `retorna entero` pero no contiene ninguna sentencia `retornar` (analisis semantico).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_funcion_orden_superior_sin_retornar.jasb`](./e_cu_p1201_funcion_orden_superior_sin_retornar.jasb).

---

## `e_cu_p1201_iife_arity_incorrecta.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: invocacion inmediata de lambda: cantidad de argumentos distinta a la de parametros (parser / semantica flecha).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_iife_arity_incorrecta.jasb`](./e_cu_p1201_iife_arity_incorrecta.jasb).

---

## `e_cu_p1201_imprimir_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: `imprimir` espera una expresion evaluable; el nombre solo de una funcion global no es valor en ese contexto.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_imprimir_funcion_global.jasb`](./e_cu_p1201_imprimir_funcion_global.jasb).

---

## `e_cu_p1201_imprimir_variable_funcion.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: `imprimir` directo sobre variable `funcion` (sin llamada g(...)).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_imprimir_variable_funcion.jasb`](./e_cu_p1201_imprimir_variable_funcion.jasb).

---

## `e_cu_p1201_interpolacion_param_funcion.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: en "${...}" no puede ir un parametro/variable tipo `funcion` (no es imprimible; antes se mostraba un entero falso).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_interpolacion_param_funcion.jasb`](./e_cu_p1201_interpolacion_param_funcion.jasb).

---

## `e_cu_p1201_lambda_cuerpo_vacio.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: despues de `=>` debe haber expresion o bloque `{ ... }` antes del `)` que cierra la lambda.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_lambda_cuerpo_vacio.jasb`](./e_cu_p1201_lambda_cuerpo_vacio.jasb).

---

## `e_cu_p1201_llamada_funcion_inexistente.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: llamada a un identificador que no es funcion conocida, macro ni variable `funcion`.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_llamada_funcion_inexistente.jasb`](./e_cu_p1201_llamada_funcion_inexistente.jasb).

---

## `e_cu_p1201_llamada_variable_entero.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: `x(2)` cuando `x` es variable `entero`: no existe funcion con ese nombre; error de llamada.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_llamada_variable_entero.jasb`](./e_cu_p1201_llamada_variable_entero.jasb).

---

## `e_cu_p1201_llamar_sin_forma_llamada.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: tras la palabra `llamar` debe seguir una llamada `nombre( ... )`, no una expresion arbitraria.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_llamar_sin_forma_llamada.jasb`](./e_cu_p1201_llamar_sin_forma_llamada.jasb).

---

## `e_cu_p1201_macro_flecha_faltan_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: llamada a macro flecha con menos argumentos que parametros declarados entre parentesis.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_macro_flecha_faltan_argumentos.jasb`](./e_cu_p1201_macro_flecha_faltan_argumentos.jasb).

---

## `e_cu_p1201_macro_flecha_sobran_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: llamada a macro flecha con mas argumentos que parametros en su definicion.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_macro_flecha_sobran_argumentos.jasb`](./e_cu_p1201_macro_flecha_sobran_argumentos.jasb).

---

## `e_cu_p1201_mientras_condicion_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: la condicion de `mientras ... hacer` no puede ser el nombre solo de una funcion global (mismo rechazo que en `si`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_mientras_condicion_funcion_global.jasb`](./e_cu_p1201_mientras_condicion_funcion_global.jasb).

---

## `e_cu_p1201_nested_funcion_en_otra_funcion.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: no se puede anidar `funcion nombre(` dentro del cuerpo de otra funcion.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_nested_funcion_en_otra_funcion.jasb`](./e_cu_p1201_nested_funcion_en_otra_funcion.jasb).

---

## `e_cu_p1201_nested_funcion_en_principal.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: no se puede definir `funcion nombre(` dentro de `principal`; solo a nivel superior.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_nested_funcion_en_principal.jasb`](./e_cu_p1201_nested_funcion_en_principal.jasb).

---

## `e_cu_p1201_nombre_funcion_global_reservado.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: el nombre de una funcion global no puede ser una palabra reservada (`mientras`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_nombre_funcion_global_reservado.jasb`](./e_cu_p1201_nombre_funcion_global_reservado.jasb).

---

## `e_cu_p1201_param_funcion_tipo_invalido_en_firma.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: en la lista de parametros se espera un tipo valido; `fin_funcion` no es tipo de parametro.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_param_funcion_tipo_invalido_en_firma.jasb`](./e_cu_p1201_param_funcion_tipo_invalido_en_firma.jasb).

---

## `e_cu_p1201_parametro_reservado_y.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: `y` es palabra reservada; no puede ser nombre de parametro (aqui segundo parametro de tipo `entero`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_parametro_reservado_y.jasb`](./e_cu_p1201_parametro_reservado_y.jasb).

---

## `e_cu_p1201_retornar_fuera_de_funcion.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: `retornar` solo tiene sentido dentro del cuerpo de una funcion; no en `principal`.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_retornar_fuera_de_funcion.jasb`](./e_cu_p1201_retornar_fuera_de_funcion.jasb).

---

## `e_cu_p1201_retornar_funcion_desde_firma_entero.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: la firma dice `retorna entero` pero se intenta `retornar` un parametro de tipo `funcion`
  - (no hay conversion implicita a entero).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_retornar_funcion_desde_firma_entero.jasb`](./e_cu_p1201_retornar_funcion_desde_firma_entero.jasb).

---

## `e_cu_p1201_si_condicion_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: la condicion de `si ... entonces` no puede ser solo el nombre de una funcion global
  - (no es llamada ni contexto `funcion`; error semantico al usar el identificador).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_si_condicion_funcion_global.jasb`](./e_cu_p1201_si_condicion_funcion_global.jasb).

---

## `e_cu_p1201_suma_con_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: en una suma, el operando no puede ser el nombre de una funcion global (no es llamada ni valor `funcion`).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_suma_con_funcion_global.jasb`](./e_cu_p1201_suma_con_funcion_global.jasb).

---

## `e_cu_p1201_ternario_rama_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: en un operador ternario con resultado `entero`, una rama no puede ser solo el nombre de una funcion global.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_ternario_rama_funcion_global.jasb`](./e_cu_p1201_ternario_rama_funcion_global.jasb).

---

## `e_cu_p1201_texto_funcion_global.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: asignar a `texto` el nombre de una funcion global; mismo rechazo que con `entero`/`flotante`.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p1201_texto_funcion_global.jasb`](./e_cu_p1201_texto_funcion_global.jasb).
