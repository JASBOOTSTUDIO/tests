# P2_27_listas_tipo_y_crear — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_e_p27_mem_lista_obtener_sin_args.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - E (01): mem_lista_obtener sin argumentos -> compilacion falla.
  - 
  - Resultado esperado: `jbc` codigo distinto de 0.
  - Mensaje: aridad de mem_lista_obtener (2 argumentos), no "no existe la funcion".
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`01_e_p27_mem_lista_obtener_sin_args.jasb`](./01_e_p27_mem_lista_obtener_sin_args.jasb).

---

## `02_e_p27_mem_lista_limpiar_sin_args.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - E (02): lista_limpiar / mem_lista_limpiar sin argumentos -> compilacion falla (aridad 1).
  - 
  - Resultado esperado: `jbc` codigo distinto de 0.
  - Mensaje de aridad: hace falta la lista (1 argumento).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`02_e_p27_mem_lista_limpiar_sin_args.jasb`](./02_e_p27_mem_lista_limpiar_sin_args.jasb).

---

## `03_e_p27_crear_lista_literal_cero.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - E (03): crear_lista(0) -> error de compilacion (id 0 no usable en VM/JMN).
  - 
  - Resultado esperado: `jbc` codigo distinto de 0; mensaje semantico sobre `crear_lista(0)` (no generar .jbo ejecutable).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`03_e_p27_crear_lista_literal_cero.jasb`](./03_e_p27_crear_lista_literal_cero.jasb).

---

## `04_e_p27_crear_lista_demasiados_argumentos.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - E (04): crear_lista con 2+ argumentos -> error de compilacion (aridad estricta).
  - 
  - Resultado esperado: `jbc` codigo distinto de 0; mensaje sobre solo 0 o 1 argumento en crear_lista.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`04_e_p27_crear_lista_demasiados_argumentos.jasb`](./04_e_p27_crear_lista_demasiados_argumentos.jasb).

---

## `05_e_p27_lista_generico_agregar_tipo.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - E (05): `lista<entero>` + `mem_lista_agregar` con valor inferido flotante → error de compilación (Fase C).
  - 
  - Se espera que `jbc` falle (exit distinto de 0): mensaje que cite lista<entero> vs tipo inferido flotante.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`05_e_p27_lista_generico_agregar_tipo.jasb`](./05_e_p27_lista_generico_agregar_tipo.jasb).

---

## `e_cu_p27_llamada_lista_desconocida.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: funcion de lista inexistente -> compilacion falla (llamada no resuelta).
  - 
  - Resultado esperado: `jbc` codigo distinto de 0 (llamada no resuelta / sin lowering).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p27_llamada_lista_desconocida.jasb`](./e_cu_p27_llamada_lista_desconocida.jasb).

---

## `e_cu_p27_mem_lista_agregar_sin_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mem_lista_agregar sin argumentos -> llamada no resuelta.
  - 
  - Resultado esperado: `jbc` codigo distinto de 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p27_mem_lista_agregar_sin_argumentos.jasb`](./e_cu_p27_mem_lista_agregar_sin_argumentos.jasb).

---

## `e_cu_p27_mem_lista_agregar_un_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mem_lista_agregar con un solo argumento -> aridad insuficiente.
  - 
  - Resultado esperado: `jbc` codigo distinto de 0 (falta segundo argumento).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p27_mem_lista_agregar_un_argumento.jasb`](./e_cu_p27_mem_lista_agregar_un_argumento.jasb).

---

## `e_cu_p27_mem_lista_obtener_un_argumento.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mem_lista_obtener solo con lista -> aridad insuficiente.
  - 
  - Resultado esperado: `jbc` codigo distinto de 0 (falta indice).
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p27_mem_lista_obtener_un_argumento.jasb`](./e_cu_p27_mem_lista_obtener_un_argumento.jasb).

---

## `e_cu_p27_mem_lista_tamano_sin_argumentos.jasb`
- **Convención de nombre:** Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación).
- **Comentarios de cabecera en el `.jasb`:**
  - E: mem_lista_tamano() sin lista -> error de compilacion (aridad).
  - 
  - Resultado esperado: `jbc` codigo distinto de 0.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_cu_p27_mem_lista_tamano_sin_argumentos.jasb`](./e_cu_p27_mem_lista_tamano_sin_argumentos.jasb).
