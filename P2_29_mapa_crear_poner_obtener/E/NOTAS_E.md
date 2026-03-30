# P2_29_mapa_crear_poner_obtener — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p29_mapa_obtener_sin_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mapa_obtener() — jbc debe fallar.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p29_mapa_obtener_sin_argumentos.jasb`](./e_cu_p29_mapa_obtener_sin_argumentos.jasb).

---

## `e_cu_p29_mapa_obtener_un_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mapa_obtener(m) sin clave — jbc debe fallar.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p29_mapa_obtener_un_argumento.jasb`](./e_cu_p29_mapa_obtener_un_argumento.jasb).

---

## `e_cu_p29_mapa_poner_dos_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mapa_poner(mapa, clave) sin valor — jbc debe fallar.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p29_mapa_poner_dos_argumentos.jasb`](./e_cu_p29_mapa_poner_dos_argumentos.jasb).

---

## `e_cu_p29_mapa_poner_sin_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mapa_poner sin argumentos — jbc debe fallar (llamada no resuelta / aridad).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p29_mapa_poner_sin_argumentos.jasb`](./e_cu_p29_mapa_poner_sin_argumentos.jasb).

---

## `e_cu_p29_mapa_poner_un_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mapa_poner solo mapa — jbc debe fallar.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p29_mapa_poner_un_argumento.jasb`](./e_cu_p29_mapa_poner_un_argumento.jasb).

---

## `e_ej_p29_mapa_obtener_clave_inexistente.jasb`
- **Convención de nombre:** Prefijo **`e_ej_`**: error de **ejecución** o runtime documentado en la batería (no solo compilador).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecución): clave no definida en el mapa — compila; la VM termina con código != 0 si no hay intentar.
  - stderr debe mencionar "clave de mapa inexistente"; no debe imprimirse no_deberia.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_ej_p29_mapa_obtener_clave_inexistente.jasb`](./e_ej_p29_mapa_obtener_clave_inexistente.jasb).
