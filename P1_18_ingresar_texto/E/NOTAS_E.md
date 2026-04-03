# P1_18_ingresar_texto — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p18_ingresar_texto_destino_reservado.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p18_ingresar_texto_destino_reservado.jasb`](./e_cu_p18_ingresar_texto_destino_reservado.jasb).

---

## `e_cu_p18_ingresar_texto_sin_variable.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p18_ingresar_texto_sin_variable.jasb`](./e_cu_p18_ingresar_texto_sin_variable.jasb).

---

## `e_cu_p18_pausa_con_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — `pausa` usada con más de un argumento cuando solo admite `pausa` o `pausa("mensaje")`.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje claro de aridad / uso válido.
- **Fuente:** [`e_cu_p18_pausa_con_argumento.jasb`](./e_cu_p18_pausa_con_argumento.jasb).

---

## `e_ej_p18_str_a_entero_no_numerico_sin_intentar.jasb`
- **Convención de nombre:** Prefijo **`e_ej_`**: error de **ejecución** o runtime documentado en la batería (no solo compilador).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecucion): texto no entero en `str_a_entero` — compila; sin `intentar`, la VM aborta (codigo != 0).
  - stderr debe mencionar "str_a_entero" y "no es un entero decimal valido"; no debe imprimirse no_deberia.
  - Entrada stdin: gg\n
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_ej_p18_str_a_entero_no_numerico_sin_intentar.jasb`](./e_ej_p18_str_a_entero_no_numerico_sin_intentar.jasb).
