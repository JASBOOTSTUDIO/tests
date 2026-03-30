# P2_28_listas_obtener_agregar — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_cu_p28_corchetes_indice_fuera_de_rango.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecución): buf[idx] con idx fuera de rango — misma VM que mem_lista_obtener.
  - Esperado: código salida != 0; no imprimir no_deberia.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p28_corchetes_indice_fuera_de_rango.jasb`](./e_cu_p28_corchetes_indice_fuera_de_rango.jasb).

---

## `e_cu_p28_mem_lista_obtener_indice_fuera_de_rango.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecución): índice >= tamano en lista existente — compila; la VM debe terminar con código != 0.
  - Esperado: jbc compila OK; stderr con mensaje "indice fuera de rango en lista";
  - no debe imprimirse la línea no_deberia.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p28_mem_lista_obtener_indice_fuera_de_rango.jasb`](./e_cu_p28_mem_lista_obtener_indice_fuera_de_rango.jasb).

---

## `e_cu_p28_obtener_lista_vacia.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E (ejecución): obtener índice 0 en lista existente pero sin elementos (tamano 0).
  - Esperado: código salida != 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p28_obtener_lista_vacia.jasb`](./e_cu_p28_obtener_lista_vacia.jasb).
