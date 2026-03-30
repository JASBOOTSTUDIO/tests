# S_estres_cpu_lenguaje — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `s_estres_cpu_func_trig_acumula.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés — 2_000_000 llamadas a funcion con sin/cos y acumulador flotante.
  - Esperado (jb): -0.0693 y linea vacia (recalibrar si cambia la VM).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_cpu_func_trig_acumula.jasb`](./s_estres_cpu_func_trig_acumula.jasb).

---

## `s_estres_cpu_mat3_mat4_vec_hybrid.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés — 600000 ciclos: mat3_mul_vec3 + mat4_mul_vec4 + mat3_mul + cos/sin por vuelta.
  - Esperado (jb): 600588.0625 y linea vacia (acumulador tr).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_cpu_mat3_mat4_vec_hybrid.jasb`](./s_estres_cpu_mat3_mat4_vec_hybrid.jasb).

---

## `s_estres_cpu_mega_mat4_mul.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés — 2_000_000 iteraciones × 2× mat4_mul(I,I) (sigue siendo identidad).
  - Esperado (jb): 1.0000 y linea vacia (ac.e0).
  - Carga: 4e6 productos mat4×4 (FMAD intensivo; tiempo muy dependiente de CPU/VM).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_cpu_mega_mat4_mul.jasb`](./s_estres_cpu_mega_mat4_mul.jasb).

---

## `s_estres_cpu_rejilla_mvp_xxl.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés — rejilla MVP densa (mat4_mul_vec4 + ramas si/sino + cos/sin + mat4_inversa una vez).
  - Esperado (jb): 2311.3569 y linea vacia (paso 0.016/0.02; ~25k vertices).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_cpu_rejilla_mvp_xxl.jasb`](./s_estres_cpu_rejilla_mvp_xxl.jasb).

---

## `s_estres_cpu_vec_trig_millones.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés — 4e7 iteraciones: vec3_normalizar + vec3_dot + sin/cos por vuelta.
  - Esperado (jb): 0.6077, 0.7941, 0.0088, 8.0000 y linea vacia (float32; VM actual).
  - Carga: ~1.6e8 ops flotantes aprox; puede tardar ~1–3 min segun CPU.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_cpu_vec_trig_millones.jasb`](./s_estres_cpu_vec_trig_millones.jasb).
