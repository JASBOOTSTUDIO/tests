# P1_15_flotante — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `s_estres_p15_hogar_kwh.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Integracion P0–P1_15: consumo kWh simulado (flotante), precios EUR/kWh, IVA 21%, comparaciones y picos.
  - Salidas: 3 lineas de detalle (sem2 dia3) + resumen (IVA acumulado con coste*0.21; evitar macro 1-arg en esta VM).
  - Valores de resumen esperados: ver NOTAS_S.md (tabla generada con la misma formula).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p15_hogar_kwh.jasb`](./s_estres_p15_hogar_kwh.jasb).

---

## `s_estres_p15_macro_cascada.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Estres: 4000 invocaciones de macro flecha sin argumentos (constante 0.25) en acumulador flotante.
  - Nota: evitamos macro (x)=>x+0.25 con asignacion en bucle (regresion VM/compilador); el estres sigue siendo 4000 llamadas a macro.
  - espera: 1000.0000
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p15_macro_cascada.jasb`](./s_estres_p15_macro_cascada.jasb).

---

## `s_estres_p15_malla_comparaciones.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Estres: 50 x 30 celdas; en cada una fa < fb siempre (flotante), acumula +1.0 por acierto. (evitar nombre `a`: reservado)
  - espera: 1500.0000  (50 * 30)
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p15_malla_comparaciones.jasb`](./s_estres_p15_malla_comparaciones.jasb).

---

## `s_estres_p15_suma_ponderada.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Estres: suma entero acc = 1+..+8000 luego promocion a flotante (evita deriva float32 en 8000 sumas flotantes).
  - Formula: acc * 0.001 = 8000*8001/2 * 0.001 = 32004.0 (teorico); VM puede mostrar 32004.0020 por redondeo.
  - espera: 32004.0020  (verificar con jb.cmd; si cambia, actualizar comentario y NOTAS_S.md)
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p15_suma_ponderada.jasb`](./s_estres_p15_suma_ponderada.jasb).

---

## `s_estres_p15_triple_bucle_cuadrado.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Estres P1_15: triple bucle (3x5x7) acumulando t^2 con t = c + 0.1*s + 0.01*d (flotante).
  - Referencia double Python: 647.08; salida VM (float32): 646.3868 — actualizar si cambia la VM.
  - Ver NOTAS_S.md.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p15_triple_bucle_cuadrado.jasb`](./s_estres_p15_triple_bucle_cuadrado.jasb).
