# P2_22_mat4 — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p22_mat4_identidad_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_identidad sin argumentos.
  - Esperado: jbc codigo != 0 (aridad incorrecta).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_identidad_arity.jasb`](./e_cu_p22_mat4_identidad_arity.jasb).

---

## `e_cu_p22_mat4_inversa_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_inversa con un solo argumento.
  - Esperado: jbc codigo != 0 (aridad incorrecta).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_inversa_arity.jasb`](./e_cu_p22_mat4_inversa_arity.jasb).

---

## `e_cu_p22_mat4_inversa_singular.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecucion): matriz singular — compila; la VM debe terminar con codigo != 0.
  - Primera fila de la identidad anulada => determinante 0.
  - Esperado: jbc compila OK; jb / VM codigo salida != 0; stderr con mensaje de matriz singular;
  - no debe imprimirse la linea no_deberia.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_inversa_singular.jasb`](./e_cu_p22_mat4_inversa_singular.jasb).

---

## `e_cu_p22_mat4_mul_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_mul con 2 argumentos (falta matR).
  - Esperado: jbc codigo != 0 (aridad incorrecta).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_mul_arity.jasb`](./e_cu_p22_mat4_mul_arity.jasb).

---

## `e_cu_p22_mat4_mul_no_id.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_mul exige tres identificadores mat4; miembro (.e*) no vale como matriz.
  - Esperado: jbc codigo != 0 (error semantico).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_mul_no_id.jasb`](./e_cu_p22_mat4_mul_no_id.jasb).

---

## `e_cu_p22_mat4_mul_vec4_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_mul_vec4 con solo 2 argumentos (falta vec).
  - Esperado: jbc codigo != 0 (aridad incorrecta).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_mul_vec4_arity.jasb`](./e_cu_p22_mat4_mul_vec4_arity.jasb).

---

## `e_cu_p22_mat4_mul_vec4_no_id.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_mul_vec4 exige identificadores; el tercer argumento no puede ser vec4(...).
  - Esperado: jbc codigo != 0 (error semantico).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_mul_vec4_no_id.jasb`](./e_cu_p22_mat4_mul_vec4_no_id.jasb).

---

## `e_cu_p22_mat4_transpuesta_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat4_transpuesta con un solo argumento.
  - Esperado: jbc codigo != 0 (aridad incorrecta).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p22_mat4_transpuesta_arity.jasb`](./e_cu_p22_mat4_transpuesta_arity.jasb).
