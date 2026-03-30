# P2_22_mat4 — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p22_mat4_basico.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: mat4_identidad, mat4_mul_vec4, mat4_transpuesta, mat4_inversa, mat4_mul.
  - I*v = v; T(I)*v = v; I*I^-1*v = v.
  - Esperado (jb): tres bloques iguales de cuatro componentes; entre cada numero y el siguiente, linea vacia (imprimir "").
  - Bloque 1 (o1): 3.0000  4.0000  5.0000  1.0000
  - Bloque 2 (o2): 3.0000  4.0000  5.0000  1.0000
  - Bloque 3 (o3): 3.0000  4.0000  5.0000  1.0000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p22_mat4_basico.jasb`](./r_cu_p22_mat4_basico.jasb).

---

## `r_cu_p22_mat4_transpuesta_valores.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: mat4_transpuesta con matriz no diagonal (e1 y e4 distintos de cero).
  - M.e1=7, M.e4=3 -> T.e1=3, T.e4=7 (intercambio fila0col1 <-> fila1col0).
  - Esperado (jb): 3.0000  <vacio>  7.0000  <vacio>
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p22_mat4_transpuesta_valores.jasb`](./r_cu_p22_mat4_transpuesta_valores.jasb).

---

## `r_cu_p22_mat4_trasl_mul_vec4.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: traslacion homogenea en columna 3 (e3, e7, e11) + mat4_mul_vec4.
  - I con T.e3=2, T.e7=1 y v=(1,0,0,1) -> (3,1,0,1).
  - Esperado (jb): 3.0000  1.0000  0.0000  1.0000  (cada uno seguido de linea vacia por imprimir "").
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p22_mat4_trasl_mul_vec4.jasb`](./r_cu_p22_mat4_trasl_mul_vec4.jasb).
