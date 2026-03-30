# P0_04_aritmetica_enteros — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_division_cero_combinada.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_division_cero_combinada.jasb`](./e_division_cero_combinada.jasb).

---

## `e_division_cero_literal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_division_cero_literal.jasb`](./e_division_cero_literal.jasb).

---

## `e_division_cero_runtime.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_division_cero_runtime.jasb`](./e_division_cero_runtime.jasb).

---

## `e_modulo_cero_literal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_modulo_cero_literal.jasb`](./e_modulo_cero_literal.jasb).

---

## `e_modulo_cero_runtime.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_modulo_cero_runtime.jasb`](./e_modulo_cero_runtime.jasb).
