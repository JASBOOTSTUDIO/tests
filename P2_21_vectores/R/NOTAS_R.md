# P2_21_vectores — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p21_lab_interactivo_vectores.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R (interactivo): laboratorio de vec2/vec3/vec4 — menu por teclado (entrada_flotante).
  - Ejecutar: .\bin\jb.cmd tests\P2_21_vectores\R\r_cu_p21_lab_interactivo_vectores.jasb
  - Prueba: longitud+normalizar, dot+cross, distancia 2D, mezcla vec4, proyeccion vec3.
  - Opcion 0 = salir. Vector casi nulo: aviso sin normalizar.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_lab_interactivo_vectores.jasb`](./r_cu_p21_lab_interactivo_vectores.jasb).

---

## `r_cu_p21_vec2_distancia_movimiento.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: uso 2D — distancia entre puntos (||B-A||) y paso de Euler pos += v*dt.
  - Salidas (no vacias): 5; 1; -0.5. Lineas en blanco entre imprimir.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vec2_distancia_movimiento.jasb`](./r_cu_p21_vec2_distancia_movimiento.jasb).

---

## `r_cu_p21_vec3_iluminacion_dot.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: iluminacion simplificada — factor N·L con normales y direcciones de luz normalizadas.
  - Normal +Z; luz frontal +Z -> dot 1; luz lateral +X -> dot 0.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vec3_iluminacion_dot.jasb`](./r_cu_p21_vec3_iluminacion_dot.jasb).

---

## `r_cu_p21_vec3_normal_triangulo.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: geometria — normal de triangulo en el plano XY: (pb-pa) x (pc-pa), luego normalizar.
  - Vertices (0,0,0), (1,0,0), (0,1,0) -> normal +Z unitaria.
  - Salidas: 0; 0; 1 (n.x, n.y, n.z); 1 (longitud tras normalizar).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vec3_normal_triangulo.jasb`](./r_cu_p21_vec3_normal_triangulo.jasb).

---

## `r_cu_p21_vec3_proyeccion.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: proyeccion de u sobre un eje unitario — t = vec3_dot(u, eje_u); proy = eje_u * t.
  - u = (5,3,2), eje +Y unitario -> proyeccion (0,3,0).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vec3_proyeccion.jasb`](./r_cu_p21_vec3_proyeccion.jasb).

---

## `r_cu_p21_vec4_mezcla_colores.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: mezcla lineal de colores RGBA — c = c0*w0 + c1*w1 con pesos 0.5 / 0.5.
  - Rojo + verde -> amarillo medio (0.5, 0.5, 0, 1).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vec4_mezcla_colores.jasb`](./r_cu_p21_vec4_mezcla_colores.jasb).

---

## `r_cu_p21_vectores_basico.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: constructores vec2/vec3/vec4, acceso .x .y .z .w, longitud, normalizar, dot, vec3_cross.
  - Salidas (jb): 5; 32; 1 (vc.z); 1 (len4 de qn). Lineas en blanco entre imprimir.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p21_vectores_basico.jasb`](./r_cu_p21_vectores_basico.jasb).
