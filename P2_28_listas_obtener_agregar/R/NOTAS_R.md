# P2_28_listas_obtener_agregar — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_r_p28_agregar_obtener_tamano_limpiar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (01): flujo mem_lista_agregar / obtener / tamano / lista_limpiar.
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 3 — tamano tras tres agregar
  - 2) línea vacía
  - 3) 10 — obtener índice 0
  - 4) línea vacía
  - 5) 30 — obtener índice 2
  - 6) línea vacía
  - 7) 0 — tamano tras lista_limpiar
  - 8) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`01_r_p28_agregar_obtener_tamano_limpiar.jasb`](./01_r_p28_agregar_obtener_tamano_limpiar.jasb).

---

## `02_r_p28_intentar_atrapa_indice_lista.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (02): errores de ejecucion de lista (indice invalido) entran en atrapar como `lanzar` implicito.
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), linea a linea:
  - 1) ok — tras capturar
  - 2) linea vacia
  - 3) texto del error (contiene "indice de lista invalido")
  - 4) linea vacia
  - 5) despues — continua el programa
  - 6) linea vacia
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`02_r_p28_intentar_atrapa_indice_lista.jasb`](./02_r_p28_intentar_atrapa_indice_lista.jasb).
