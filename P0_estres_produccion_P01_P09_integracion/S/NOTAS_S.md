# P0_estres_produccion_P01_P09_integracion — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `s_gusanito_demo.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Juego del gusanito (autojugable en consola) para validar P0_01..P0_09.
  - No requiere entrada; cambia direccion periodicamente y suma puntaje al "comer".
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_gusanito_demo.jasb`](./s_gusanito_demo.jasb).

---

## `s_gusanito_interactivo_colision.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Gusanito interactivo con crecimiento y colision de cuerpo.
  - Controles por turno: w(arriba) s(abajo) a(izq) d(der), sin Enter.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_gusanito_interactivo_colision.jasb`](./s_gusanito_interactivo_colision.jasb).

---

## `s_integracion_catalogo_P01_P09.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - Integracion estres P01-P09: un solo binario ejercita todo el catalogo P0 base.
  - Salida final: un checksum entero determinista (detectar regresiones en VM/codegen).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_integracion_catalogo_P01_P09.jasb`](./s_integracion_catalogo_P01_P09.jasb).

---

## `s_prueba_ingreso_inmediato_limpiar.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera:** *(ninguno; la intención de estrés suele estar en el nombre `s_estres_`…)*
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_prueba_ingreso_inmediato_limpiar.jasb`](./s_prueba_ingreso_inmediato_limpiar.jasb).
