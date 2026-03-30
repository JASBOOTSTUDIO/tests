# P2_23_mat3 — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p23_mat3_identidad_vec3.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: mat3 identidad manual + mat3_mul_vec3 conserva el vector.
  - Esperado (jb / stdout; cada imprimir "" es una linea vacia):
  - 3.0000
  - <linea vacia>
  - 4.0000
  - <linea vacia>
  - 5.0000
  - <linea vacia>
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p23_mat3_identidad_vec3.jasb`](./r_cu_p23_mat3_identidad_vec3.jasb).

---

## `r_cu_p23_mat3_mul_y_vec.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: mat3_mul_vec3 con escala en X; mat3_mul(L, I) copia L (comprueba e1).
  - Esperado (jb; entre cada numero y el siguiente hay imprimir ""):
  - 2.0000  <vacio>  1.0000  <vacio>  0.0000  <vacio>  2.0000  <vacio>
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p23_mat3_mul_y_vec.jasb`](./r_cu_p23_mat3_mul_y_vec.jasb).
