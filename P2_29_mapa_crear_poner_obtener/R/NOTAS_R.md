# P2_29_mapa_crear_poner_obtener — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_r_p29_mapa_basico_tres_claves.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (01): mapa basico; clave inexistente dispara error de VM capturable con intentar/atrapar (como listas).
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), linea a linea:
  - 1) 10
  - 2) linea vacia
  - 3) 20
  - 4) linea vacia
  - 5) 30
  - 6) linea vacia
  - 7) 200 — misma clave 2, valor actualizado
  - 8) linea vacia
  - 9) ok — entro al atrapar
  - 10) linea vacia
  - 11) texto del error (contiene "clave de mapa inexistente")
  - 12) linea vacia
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`01_r_p29_mapa_basico_tres_claves.jasb`](./01_r_p29_mapa_basico_tres_claves.jasb).

---

## `02_r_p29_corchetes_mapa.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (02): indexacion m[clave] equivale a mapa_obtener (NODE_INDEX_ACCESS + tipo mapa).
  - 
  - Salida esperada, linea a linea:
  - 1) 7
  - 2) linea vacia
  - 3) 7 — misma lectura con mapa_obtener
  - 4) linea vacia
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`02_r_p29_corchetes_mapa.jasb`](./02_r_p29_corchetes_mapa.jasb).

---

## `03_r_p29_impresion_de_mapa.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (03): imprimir una variable mapa muestra resumen [mapa id=… tamano=…] (paridad con lista).
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), linea a linea:
  - 1) una linea que empieza por "[mapa id=" y contiene " tamano=1]" — un mapa_poner previo.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`03_r_p29_impresion_de_mapa.jasb`](./03_r_p29_impresion_de_mapa.jasb).

---

## `04_r_p29_mapa_de_funciones.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (04): mapa cuyos valores son funciones (direcciones de codigo en runtime, guardadas como enteros en JMN).
  - Se almacenan con mapa_poner, se recuperan con mapa_obtener a variables `funcion` y se invocan (orden superior).
  - 
  - Requiere: tercer argumento de mapa_poner admite nombre de funcion global (codegen: expr_allow_func_literal).
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), linea a linea:
  - 1) 14 — aplicar(doble, 7)
  - 2) linea vacia
  - 3) 21 — aplicar(triple, 7)
  - 4) linea vacia
  - 5) 0 — aplicar(cero_const, 99)
  - 6) linea vacia
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`04_r_p29_mapa_de_funciones.jasb`](./04_r_p29_mapa_de_funciones.jasb).
