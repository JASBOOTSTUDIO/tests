# P1_17_entrada_filtrada — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `mod_p17_alpha.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Modulo hoja: constante + funcion exportada (cadena alpha <- beta <- main del estres P1_17).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_p17_alpha.jasb`](./mod_p17_alpha.jasb).

---

## `mod_p17_beta.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Intermedio: `usar todas de` alpha y reexporta cascada que llama simbolos importados.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_p17_beta.jasb`](./mod_p17_beta.jasb).

---

## `mod_p17_delta.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Import nominal `usar { ... } de`: constante + funcion.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_p17_delta.jasb`](./mod_p17_delta.jasb).

---

## `mod_p17_epsilon.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Solo enlazado con `activar_modulo todas de` (variante activar_modulo vs usar).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_p17_epsilon.jasb`](./mod_p17_epsilon.jasb).

---

## `mod_p17_gamma.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Independiente: segundo `usar` en el main con `usar todo de` (sinonimo operativo de todas).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_p17_gamma.jasb`](./mod_p17_gamma.jasb).

---

## `s_estres_p17_entrada_filtrada_catalogo.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - s_estres_p17_entrada_filtrada_catalogo — estres integrado P0..P1_17 (entrada filtrada / IO inmediato).
  - Modulos: usar todas de (beta+alpha transitivo), usar todo de gamma, usar { } de delta, activar_modulo epsilon.
  - P0: principal, imprimir/imprimir_sin_salto, limpiar_consola, entero/flotante, aritmetica, comparaciones,
  - si/sino/cuando, mientras, hacer/mientras, romper/continuar, texto, interpolacion, ingreso_inmediato, percibir_teclado.
  - P1_11: funcion/retornar, bool, ternario, seleccionar/caso/defecto.
  - P1_12: macro expresion y macro bloque.
  - P1_13: llamar (importadas y locales).
  - P1_14: variantes usar + enviar + activar_modulo.
  - P1_15–P1_16: flotante, convertir_flotante / convertir_entero, str_desde_numero, imprimir_flotante.
  - P1_17: percibir_teclado (bucle acotado), logica tipo filtrado (contiene_texto + codigo_caracter sobre cadena sintetica).
  - Salida: "P17_FPU" + imprimir_flotante; linea final "P17_CHECKSUM = N" (ver NOTAS_S.md).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p17_entrada_filtrada_catalogo.jasb`](./s_estres_p17_entrada_filtrada_catalogo.jasb).
