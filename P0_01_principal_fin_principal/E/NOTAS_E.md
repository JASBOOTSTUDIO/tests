# P0_01_principal_fin_principal — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_archivo_vacio.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera en el `.jasb`:**
  - Este archivo esta vacio y no tiene bloque principal
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_archivo_vacio.jasb`](./e_archivo_vacio.jasb).

---

## `e_cierre_incorrecto.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cierre_incorrecto.jasb`](./e_cierre_incorrecto.jasb).

---

## `e_codigo_huerfano.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_codigo_huerfano.jasb`](./e_codigo_huerfano.jasb).

---

## `e_doble_bloque_principal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_doble_bloque_principal.jasb`](./e_doble_bloque_principal.jasb).

---

## `e_doble_fin_principal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_doble_fin_principal.jasb`](./e_doble_fin_principal.jasb).

---

## `e_sin_fin_principal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_sin_fin_principal.jasb`](./e_sin_fin_principal.jasb).

---

## `e_sin_principal_solo_sentencia.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_sin_principal_solo_sentencia.jasb`](./e_sin_principal_solo_sentencia.jasb).

---

## `e_solo_fin_principal.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_solo_fin_principal.jasb`](./e_solo_fin_principal.jasb).
