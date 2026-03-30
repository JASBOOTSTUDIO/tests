# P1_17_caracter — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p17_caracter_a_texto_sin_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p17_caracter_a_texto_sin_argumento.jasb`](./e_cu_p17_caracter_a_texto_sin_argumento.jasb).

---

## `e_cu_p17_codigo_caracter_sin_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p17_codigo_caracter_sin_argumento.jasb`](./e_cu_p17_codigo_caracter_sin_argumento.jasb).

---

## `e_cu_p17_str_extraer_caracter_sin_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p17_str_extraer_caracter_sin_argumentos.jasb`](./e_cu_p17_str_extraer_caracter_sin_argumentos.jasb).
