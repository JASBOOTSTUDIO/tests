# P2_23_mat3 — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p23_mat3_mul_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat3_mul con 2 argumentos (falta derecha).
  - Esperado: jbc termina con codigo != 0 (error de aridad).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p23_mat3_mul_arity.jasb`](./e_cu_p23_mat3_mul_arity.jasb).

---

## `e_cu_p23_mat3_mul_no_id.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat3_mul exige tres mat3 identificador; miembro no vale.
  - Esperado: jbc termina con codigo != 0 (error semantico: mizq.e1 no es identificador mat3).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p23_mat3_mul_no_id.jasb`](./e_cu_p23_mat3_mul_no_id.jasb).

---

## `e_cu_p23_mat3_mul_vec3_arity.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat3_mul_vec3 con solo 2 argumentos.
  - Esperado: jbc termina con codigo != 0 (error de aridad); no debe generarse .jbo valido.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p23_mat3_mul_vec3_arity.jasb`](./e_cu_p23_mat3_mul_vec3_arity.jasb).

---

## `e_cu_p23_mat3_mul_vec3_no_id.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mat3_mul_vec3 exige identificador en el vector; no vec3(...).
  - Esperado: jbc termina con codigo != 0 (error semantico: no vec3(...) como 3er argumento).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p23_mat3_mul_vec3_no_id.jasb`](./e_cu_p23_mat3_mul_vec3_no_id.jasb).
