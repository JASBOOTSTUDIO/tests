# P2_22_mat4 — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `s_estres_p22_escena_mvp_vertices.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S (vida real): rejilla de vertices 4D transformada por cadena MVP (modelo * vista * proyeccion).
  - Profundidad: mat4 por componentes (e0..e15), mat4_mul encadenado, mat4_transpuesta,
  - mat4_inversa (rotacion ortogonal) + comprobacion R*R^-1 ~ I, mat4_mul_vec4 en bucles
  - anidados (mientras + flotante), vec4, ramas si/sino, acumulador flotante.
  - Esperado (jb): primera linea numerica ~ 46.6915 (checksum suma; float32), luego linea vacia. Ver S/NOTAS_S.md.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p22_escena_mvp_vertices.jasb`](./s_estres_p22_escena_mvp_vertices.jasb).

---

## `s_estres_p22_mat4_mul_mil.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: muchas mat4_mul(I,I) en acumulador (sigue siendo identidad).
  - Esperado (jb): 1.0000 y linea vacia (ac.e0 de la identidad). Ver S/NOTAS_S.md.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p22_mat4_mul_mil.jasb`](./s_estres_p22_mat4_mul_mil.jasb).
