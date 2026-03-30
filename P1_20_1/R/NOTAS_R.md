# P1_20_1 — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p1201_funcion_orden_superior.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: tipo funcion, parametro funcion, nombre global como argumento, flecha como valor,
  - llamada indirecta y llamada a variable funcion (sin registro).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p1201_funcion_orden_superior.jasb`](./r_cu_p1201_funcion_orden_superior.jasb).

---

## `r_cu_p1201_R01_param_funcion_callback.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: funcion de orden superior recibe `funcion f` y un `entero v`; aplica `f(v)`.
  - Paso de funcion global por nombre (`duplicar`). Salida esperada: 42
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p1201_R01_param_funcion_callback.jasb`](./r_cu_p1201_R01_param_funcion_callback.jasb).

---

## `r_cu_p1201_R02_param_funcion_dos_estrategias.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: misma funcion `ajustar(funcion op, entero n)` con dos funciones globales distintas.
  - Salida esperada: 11 y 10 (dos lineas)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p1201_R02_param_funcion_dos_estrategias.jasb`](./r_cu_p1201_R02_param_funcion_dos_estrategias.jasb).

---

## `r_cu_p1201_R03_param_funcion_variable_lambda.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: variable `funcion h` con lambda; se pasa a `ejecutar(funcion g, entero n)`.
  - Salida esperada: 49 (7 * 7)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p1201_R03_param_funcion_variable_lambda.jasb`](./r_cu_p1201_R03_param_funcion_variable_lambda.jasb).

---

## `r_cu_p1201_R04_param_funcion_dos_veces.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: orden superior aplica el mismo parametro-funcion dos veces seguidas (composicion manual).
  - Salida esperada: 7 (5+1+1)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p1201_R04_param_funcion_dos_veces.jasb`](./r_cu_p1201_R04_param_funcion_dos_veces.jasb).
