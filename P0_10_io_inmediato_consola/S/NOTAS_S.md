# P0_10_io_inmediato_consola — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `s_estres_ingreso_inmediato_polling.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera:** *(ninguno; la intención de estrés suele estar en el nombre `s_estres_`…)*
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_ingreso_inmediato_polling.jasb`](./s_estres_ingreso_inmediato_polling.jasb).

---

## `s_estres_limpiar_consola_repetido.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera:** *(ninguno; la intención de estrés suele estar en el nombre `s_estres_`…)*
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_limpiar_consola_repetido.jasb`](./s_estres_limpiar_consola_repetido.jasb).

---

## `s_estres_mixto_loop_terminal.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera:** *(ninguno; la intención de estrés suele estar en el nombre `s_estres_`…)*
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_mixto_loop_terminal.jasb`](./s_estres_mixto_loop_terminal.jasb).
