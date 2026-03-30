# P1_16_conversiones — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `s_estres_p16_acumula_flotante_cadenas.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S3 — Estres: 300 veces sumar convertir_flotante("0.25") (flotante + P1_16).
  - 300 * 0.25 = 75. Salida: 75.00
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p16_acumula_flotante_cadenas.jasb`](./s_estres_p16_acumula_flotante_cadenas.jasb).

---

## `s_estres_p16_doble_bucle_convertir.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S2 — Estres: doble mientras 25x25; cada celda suma convertir_entero("1") => 625.
  - Salida: 625
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p16_doble_bucle_convertir.jasb`](./s_estres_p16_doble_bucle_convertir.jasb).

---

## `s_estres_p16_funcion_en_bucle_digitos.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S4 — Estres: funcion + modulo + str_desde_numero + convertir; 400 iteraciones.
  - sum_{i=0}^{399} (i % 10) = 40 * (0+..+9) = 40*45 = 1800. Salida: 1800
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p16_funcion_en_bucle_digitos.jasb`](./s_estres_p16_funcion_en_bucle_digitos.jasb).

---

## `s_estres_p16_macro_y_conversiones_implicitas.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S5 — Estres: macro flecha (P1_12) + convertir_entero en argumento; 150 iteraciones.
  - dup(x)=x+x con x=convertir_entero("3") => 6 por vuelta => 900. Salida: 900
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p16_macro_y_conversiones_implicitas.jasb`](./s_estres_p16_macro_y_conversiones_implicitas.jasb).

---

## `s_estres_p16_suma_grande_str_desde_numero.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S1 — Estres: 500 iteraciones sumando convertir_entero(str_desde_numero(idx)) (P0 bucles + texto + P1_16).
  - Suma 0..499 = 124750. Salida: 124750
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p16_suma_grande_str_desde_numero.jasb`](./s_estres_p16_suma_grande_str_desde_numero.jasb).
