# P1_15_flotante — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `m_flotante_usar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera:** *(ninguno; usar el cuerpo del programa y el nombre del archivo.)*
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`m_flotante_usar.jasb`](./m_flotante_usar.jasb).

---

## `r_decimal_formato.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - decimal(flotante, entero): retorna texto con N digitos fraccionarios (redondeo como printf %.*f).
  - VM: OP_STR_FLOTANTE_PREC; precision 0..20 (segundo arg literal o expresion entera).
  - Salida esperada (tres lineas imprimir + interpolacion):
  - 3.14
  - 3.1416
  - Pi~3.1
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_decimal_formato.jasb`](./r_decimal_formato.jasb).

---

## `r_division_cero_flotante.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Contrato VM: division flotante por 0.0 no aborta; el resultado es 0 (no NaN IEEE).
  - espera: 0.0000
  - Ver tambien E/NOTAS_E.md
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_division_cero_flotante.jasb`](./r_division_cero_flotante.jasb).

---

## `r_estres_suma_flotantes.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Estres: muchas sumas en flotante (5000 iteraciones, +1.0 por vuelta).
  - espera: 5000.0000
  - Si el resultado se desvia, revisar redondeo float32 o optimizaciones de la VM.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_estres_suma_flotantes.jasb`](./r_estres_suma_flotantes.jasb).

---

## `r_flotante_aritmetica.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Aritmetica basica en flotante: + - * / y literales.
  - Salida esperada (orden):
  - 3.2500  (fa + fb = 1.25 + 2.0)
  - linea de texto con la suma interpolada (mismo valor)
  - 0.7500  (fb - fa)
  - linea texto resta
  - 5.0000  (fa * 4.0)
  - linea texto multiplicacion
  - 0.5000  (fb / 4.0)
  - linea texto division
  - La VM imprime flotantes con 4 decimales; las lineas con imprimir "\n..." dependen del formato de texto.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_flotante_aritmetica.jasb`](./r_flotante_aritmetica.jasb).

---

## `r_flotante_comparaciones.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Comparadores flotantes: < > == != <= >= con variables, negativos, cero y literales a la izquierda.
  - Transcripcion completa esperada (40 digitos, uno por cada imprimir): ver NOTAS_R.md en esta carpeta.
  - Resumen: bloque1 doce lineas 111111000000; bloque2 100110; bloque3 110001; bloque4 111111; bloque5 1111; bloque6 000000.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_flotante_comparaciones.jasb`](./r_flotante_comparaciones.jasb).

---

## `r_flotante_menos_unario.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Menos unario sobre flotante: 0.0 - p.
  - espera: -3.2500
  - esperado: -3.2500
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_flotante_menos_unario.jasb`](./r_flotante_menos_unario.jasb).

---

## `r_flotante_mezcla_entero.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Promocion entero -> flotante en expresiones mixtas.
  - espera linea 1: 5.5000  (u = 2 + 3.5)
  - espera linea 2: 6.0000  (v = 10.0 - 4)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_flotante_mezcla_entero.jasb`](./r_flotante_mezcla_entero.jasb).

---

## `r_usar_flotante_bucle_cond.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Bucle + `si`/`sino` en el principal llamando `max_fl` importado (carga ligera, regresion P14+P15).
  - acc = suma por ramas (ver NOTAS_R.md): aritmetica exacta 24.5; VM float32 suele mostrar 24.5000.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_usar_flotante_bucle_cond.jasb`](./r_usar_flotante_bucle_cond.jasb).

---

## `r_usar_flotante_nominal.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Import nominal `usar { clamp_pos, iva_de } de` (sin max_fl). Condicional en main sobre entero; modulo sigue usando `si` en flotante.
  - Salida esperada:
  - 0.0000   iva_de(-5.0)
  - 4.2000   iva_de(20.0)
  - 0.0000   clamp_pos(-0.25)
  - 7.0000   rama si (entero k > 2) elige suma de literales
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_usar_flotante_nominal.jasb`](./r_usar_flotante_nominal.jasb).

---

## `r_usar_flotante_todas.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - P1_14 usar + P1_15 flotante: `usar todas de` y llamadas a funciones importadas.
  - El modulo usa `si`/`sino` en su interior; aqui el principal tambien ramifica antes de imprimir.
  - Salida esperada (4 lineas imprimir_flotante):
  - 0.0000   clamp_pos(-3.5)
  - 12.0000  clamp_pos(12.0)
  - 2.5200   iva_de(12.0)
  - 2.2500   max_fl(1.5, 2.25)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_usar_flotante_todas.jasb`](./r_usar_flotante_todas.jasb).
