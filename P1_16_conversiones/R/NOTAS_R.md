# P1_16_conversiones — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_conv_asignacion.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - Conversiones en asignacion = (no solo en declaracion inicial).
  - na = fx+2.5 (F2I -> 5); luego fx = na con na entero 4 (I2F -> 4.0).
  - Salida: 5  y  4.0000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_conv_asignacion.jasb`](./r_conv_asignacion.jasb).

---

## `r_conv_f2i_declaracion.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - F2I implicito: entero desde flotante (truncamiento hacia cero, estilo C).
  - Salida: 3 y 8  (4.25+3.9 = 8.15 -> 8)
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_conv_f2i_declaracion.jasb`](./r_conv_f2i_declaracion.jasb).

---

## `r_conv_i2f_declaracion.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - I2F implicito: flotante desde entero (literal y suma entera).
  - OP_CONV_I2F al guardar en variable flotante.
  - Salida: dos lineas 3.0000 y 7.0000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_conv_i2f_declaracion.jasb`](./r_conv_i2f_declaracion.jasb).

---

## `r_conv_retornar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - retornar con tipo de funcion distinto al de la expresion (F2I e I2F).
  - Salida: 12  y  9.0000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_conv_retornar.jasb`](./r_conv_retornar.jasb).

---

## `r_cu_p16_01_convertir_literals.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 1 — Literales: convertir_entero / convertir_flotante en declaracion.
  - Salida: 42 y 3.5000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_01_convertir_literals.jasb`](./r_cu_p16_01_convertir_literals.jasb).

---

## `r_cu_p16_02_convertir_desde_variable_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 2 — Variable texto pasada a convertir_entero (P0 texto + P1_16 API).
  - Salida: 2026
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_02_convertir_desde_variable_texto.jasb`](./r_cu_p16_02_convertir_desde_variable_texto.jasb).

---

## `r_cu_p16_03_str_desde_numero_y_convertir.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 3 — str_desde_numero (texto) + convertir_entero: ida y vuelta conceptual.
  - Salida: 88
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_03_str_desde_numero_y_convertir.jasb`](./r_cu_p16_03_str_desde_numero_y_convertir.jasb).

---

## `r_cu_p16_04_funcion_parametro_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 4 — Funcion retorna entero desde parametro texto (funcion + retornar + convertir).
  - Salida: 55
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_04_funcion_parametro_texto.jasb`](./r_cu_p16_04_funcion_parametro_texto.jasb).

---

## `r_cu_p16_05_si_sino_rama_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 5 — si / sino elige cadena distinta; convertir_entero (condicionales P0/P1).
  - Salida: 15
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_05_si_sino_rama_texto.jasb`](./r_cu_p16_05_si_sino_rama_texto.jasb).

---

## `r_cu_p16_06_entero_por_flotante_implicito.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 6 — entero * flotante: I2F implicito en expresion (P1_16 + convertir_*).
  - Salida: 10.0000
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_06_entero_por_flotante_implicito.jasb`](./r_cu_p16_06_entero_por_flotante_implicito.jasb).

---

## `r_cu_p16_07_mientras_acumula_str_desde_numero.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 7 — mientras: sumar convertir_entero(str_desde_numero(idx)) para idx 0..19 (bucles P0).
  - Suma 0+1+...+19 = 190. Salida: 190
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_07_mientras_acumula_str_desde_numero.jasb`](./r_cu_p16_07_mientras_acumula_str_desde_numero.jasb).

---

## `r_cu_p16_08_str_a_mas_convertir_flotante.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 8 — Coexistencia str_a_entero y convertir_flotante (alias documentados).
  - Salida: 7 y 2.2500
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_08_str_a_mas_convertir_flotante.jasb`](./r_cu_p16_08_str_a_mas_convertir_flotante.jasb).

---

## `r_cu_p16_09_cadenas_con_signo.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 9 — Signo negativo en cadena (comportamiento VM atoll/atof).
  - Salida: -9 y -1.2500
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_09_cadenas_con_signo.jasb`](./r_cu_p16_09_cadenas_con_signo.jasb).

---

## `r_cu_p16_10_funcion_retorna_flotante_convertir.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 10 — Funcion retorna flotante vía convertir_flotante + decimal para imprimir (P1_15).
  - Salida: 3.1416
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_10_funcion_retorna_flotante_convertir.jasb`](./r_cu_p16_10_funcion_retorna_flotante_convertir.jasb).

---

## `r_cu_p16_11_conversion_invalida_muestra_nan.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - 11 — Cadenas no numericas: convertir_* devuelven NaN (entero imprime "nan", flotante igual).
  - Salida: dos lineas "nan"
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p16_11_conversion_invalida_muestra_nan.jasb`](./r_cu_p16_11_conversion_invalida_muestra_nan.jasb).
