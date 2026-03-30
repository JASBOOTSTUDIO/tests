# P2_24_trig_exp_log — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p24_atan2_arity_tres.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: atan2 con tres argumentos (aridad incorrecta).
  - Esperado: jbc codigo != 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p24_atan2_arity_tres.jasb`](./e_cu_p24_atan2_arity_tres.jasb).

---

## `e_cu_p24_atan2_arity_uno.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: atan2 requiere exactamente dos argumentos (y, x).
  - Esperado: jbc codigo != 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p24_atan2_arity_uno.jasb`](./e_cu_p24_atan2_arity_uno.jasb).

---

## `e_cu_p24_exp_sin_args.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: exp() requiere un argumento.
  - Esperado: jbc codigo != 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p24_exp_sin_args.jasb`](./e_cu_p24_exp_sin_args.jasb).

---

## `e_cu_p24_sin_sin_args.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: sin() requiere un argumento.
  - Esperado: jbc codigo != 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p24_sin_sin_args.jasb`](./e_cu_p24_sin_sin_args.jasb).
