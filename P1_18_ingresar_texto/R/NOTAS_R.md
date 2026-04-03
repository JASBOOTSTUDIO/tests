# P1_18_ingresar_texto — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `r_cu_p18_ctrl_concatenacion_en_bucle.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: acumular texto con `+` en `mientras` hasta longitud minima.
  - Entrada: a\nb\ncd\n
  - Salida: 4 (longitud final "abcd") y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_concatenacion_en_bucle.jasb`](./r_cu_p18_ctrl_concatenacion_en_bucle.jasb).

---

## `r_cu_p18_pausa_basica.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `pausa` muestra un aviso y detiene el flujo hasta pulsar una tecla.
  - Escenario recomendado: `limpiar_consola()` justo antes para poder inspeccionar el estado previo al avance.
- **Qué se prueba:** caso **R** interactivo. Debe **compilar** con `jbc` y, en ejecución manual, detenerse en `pausa` hasta una tecla real.
- **Salida / verificación:** debe verse el mensaje pasado a `pausa("...")`; tras pulsar una tecla, continuar con `despues` y línea vacía. También debe seguir siendo válida la forma corta `pausa` usando el mensaje por defecto.
- **Fuente:** [`r_cu_p18_pausa_basica.jasb`](./r_cu_p18_pausa_basica.jasb).

---

## `r_cu_p18_ctrl_condicion_o.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: condicion con `o` entre comparaciones de texto.
  - Entrada: a\n
  - Salida: 1 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_condicion_o.jasb`](./r_cu_p18_ctrl_condicion_o.jasb).

---

## `r_cu_p18_ctrl_contiene_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `contiene_texto` sobre la linea leida.
  - Entrada: abracadabra\n
  - Salida: 7 (contiene "cad") y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_contiene_texto.jasb`](./r_cu_p18_ctrl_contiene_texto.jasb).

---

## `r_cu_p18_ctrl_cuando_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `cuando` / `sino` con condicion sobre texto leido.
  - Entrada: si\n
  - Salida: 100 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_cuando_texto.jasb`](./r_cu_p18_ctrl_cuando_texto.jasb).

---

## `r_cu_p18_ctrl_digitos_son_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: linea solo numerica sigue siendo texto: comparacion con literal "0".
  - Entrada: 0\n
  - Salida: 88 y linea vacia (regresion VM: no guardar entero 0 en variable texto).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_digitos_son_texto.jasb`](./r_cu_p18_ctrl_digitos_son_texto.jasb).

---

## `r_cu_p18_ctrl_doble_lectura_comparar.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: dos lecturas consecutivas y comparacion entre ellas.
  - Entrada: mismo\nmismo\n
  - Salida: 1 (iguales) y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_doble_lectura_comparar.jasb`](./r_cu_p18_ctrl_doble_lectura_comparar.jasb).

---

## `r_cu_p18_ctrl_longitud_condicion.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `longitud` del texto leido como guarda en `si`.
  - Entrada: abc\n
  - Salida: 1 (longitud >= 3) y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_longitud_condicion.jasb`](./r_cu_p18_ctrl_longitud_condicion.jasb).

---

## `r_cu_p18_ctrl_mientras_hasta_palabra.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `mientras` gobernado por linea leida (salida con palabra clave).
  - Entrada: a\nb\nsalir\n
  - Salida: 1, 1, 9, linea vacia (dos lineas utiles antes de salir).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_mientras_hasta_palabra.jasb`](./r_cu_p18_ctrl_mientras_hasta_palabra.jasb).

---

## `r_cu_p18_ctrl_mientras_romper.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `mientras` + `ingresar_texto` + `romper` por comando.
  - Condicion del bucle: salida solo con `romper` (no enviar linea "FIN" en esta prueba).
  - Entrada: uno\nx\n
  - Salida: 1 (una iteracion util) y 8 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_mientras_romper.jasb`](./r_cu_p18_ctrl_mientras_romper.jasb).

---

## `r_cu_p18_ctrl_mientras_str_a_entero.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: leer entero desde texto y `mientras` por contador.
  - Entrada: 3\n
  - Salida: 1, 2, 3, 9 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_mientras_str_a_entero.jasb`](./r_cu_p18_ctrl_mientras_str_a_entero.jasb).

---

## `r_cu_p18_ctrl_reasignar_y_condicion.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: segunda lectura sobrescribe variable; condicion usa ultimo valor.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_reasignar_y_condicion.jasb`](./r_cu_p18_ctrl_reasignar_y_condicion.jasb).

---

## `r_cu_p18_ctrl_seleccionar_multicaso_misma_linea.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `seleccionar` con varios literales en un `caso` (coma).
  - Entrada: q\n
  - Salida: 5 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_seleccionar_multicaso_misma_linea.jasb`](./r_cu_p18_ctrl_seleccionar_multicaso_misma_linea.jasb).

---

## `r_cu_p18_ctrl_seleccionar_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `seleccionar` sobre variable rellenada con ingresar_texto.
  - Entrada: beta\n
  - Salida: 2 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_seleccionar_texto.jasb`](./r_cu_p18_ctrl_seleccionar_texto.jasb).

---

## `r_cu_p18_ctrl_si_igual_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `si` con comparacion texto == literal tras ingresar_texto.
  - Entrada: ok\n
  - Salida esperada (jasboot-ir-vm): 1 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_si_igual_texto.jasb`](./r_cu_p18_ctrl_si_igual_texto.jasb).

---

## `r_cu_p18_ctrl_si_no_es_igual.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: condicion verbal `no es igual a` con texto leido.
  - Entrada: fin\n
  - Salida: 2 (no es "x") y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_si_no_es_igual.jasb`](./r_cu_p18_ctrl_si_no_es_igual.jasb).

---

## `r_cu_p18_ctrl_sino_si_encadenado.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: cadena `si` / `sino si` / `sino` con entrada de texto.
  - Entrada: b\n
  - Salida: 20 y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_sino_si_encadenado.jasb`](./r_cu_p18_ctrl_sino_si_encadenado.jasb).

---

## `r_cu_p18_ctrl_str_a_entero_invalido_intentar.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: `str_a_entero` con texto no numerico dispara error capturable con `intentar`/`atrapar`.
  - Entrada: gg\n
  - Salida: ok, linea vacia, texto de error (contiene "str_a_entero" y "no es un entero"), linea vacia, fin, linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_str_a_entero_invalido_intentar.jasb`](./r_cu_p18_ctrl_str_a_entero_invalido_intentar.jasb).

---

## `r_cu_p18_ctrl_str_a_entero_tras_leer.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: linea leida -> str_a_entero -> aritmetica y condicion entera.
  - Entrada: 15\n
  - Salida: 16 y linea vacia (15+1).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_str_a_entero_tras_leer.jasb`](./r_cu_p18_ctrl_str_a_entero_tras_leer.jasb).

---

## `r_cu_p18_ctrl_ternario_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: expresion ternaria con comparacion de texto leido.
  - Entrada: go\n
  - Salida: linea "SI" y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_ternario_texto.jasb`](./r_cu_p18_ctrl_ternario_texto.jasb).

---

## `r_cu_p18_ctrl_y_o_logicos.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: condiciones compuestas `y` / `o` con texto leido.
  - Entrada: 1x2\n
  - Salida: 5 (longitud 3 y contiene x) y linea vacia.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ctrl_y_o_logicos.jasb`](./r_cu_p18_ctrl_y_o_logicos.jasb).

---

## `r_cu_p18_eof_cadena_vacia.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R (con VM --continuo + stdin vacio): EOF -> cadena vacia, longitud 0.
  - Sin --continuo la VM puede terminar antes de imprimir; ver README.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_eof_cadena_vacia.jasb`](./r_cu_p18_eof_cadena_vacia.jasb).

---

## `r_cu_p18_ingresar_texto_eco.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: una linea desde stdin -> variable texto -> imprimir (incluye lineas solo numericas: se guardan como texto).
  - Ver README.md para tuberia con la VM.
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_ingresar_texto_eco.jasb`](./r_cu_p18_ingresar_texto_eco.jasb).

---

## `r_cu_p18_linea_larga_dos_lecturas.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: buffer interno 256 bytes -> primera fgets como mucho 255 caracteres; resto en segunda ingresar_texto.
  - Entrada: 300 veces 'x' y un salto de linea. Esperado: longitud 255 y 45 (ver NOTAS_E / README).
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p18_linea_larga_dos_lecturas.jasb`](./r_cu_p18_linea_larga_dos_lecturas.jasb).
