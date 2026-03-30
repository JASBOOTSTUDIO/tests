# P0_09_texto_literal_interpolacion — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_interp_expresion_invalida.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_interp_expresion_invalida.jasb`](./e_interp_expresion_invalida.jasb).

---

## `e_interp_sin_cierre_llave.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_interp_sin_cierre_llave.jasb`](./e_interp_sin_cierre_llave.jasb).

---

## `e_interp_vacia.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_interp_vacia.jasb`](./e_interp_vacia.jasb).

---

## `e_literal_texto_no_cerrada.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_literal_texto_no_cerrada.jasb`](./e_literal_texto_no_cerrada.jasb).
