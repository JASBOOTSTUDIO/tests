# P2_24_trig_exp_log — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p24_arcotangente2_alias.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: arcotangente2 es alias de atan2 (mismos argumentos y resultado).
  - Esperado (jb): 1.5708, vacio, 1.5708, vacio.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p24_arcotangente2_alias.jasb`](./r_cu_p24_arcotangente2_alias.jasb).

---

## `r_cu_p24_tabla_valores.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: tabla de referencia trig / exp / log (radianes).
  - Esperado (jb; cada valor y luego linea vacia):
  - 0 1 0 | sin(0) cos(0) tan(0)
  - 1 -0.0000 | sin(pi/2) cos(pi/2) (float32; el coseno puede verse como -0)
  - 1 0 2 | exp(0) log(1) log10(100)
  - 0 1.5708 | atan2(0,1) atan2(1,0)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p24_tabla_valores.jasb`](./r_cu_p24_tabla_valores.jasb).
