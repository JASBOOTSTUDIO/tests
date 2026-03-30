# P2_27_listas_tipo_y_crear — Notas R (regresión / válidos)

Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_r_p27_alias_lista_agregar_obtener_tamano.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (01): APIs en español corto lista_agregar / lista_obtener / lista_tamano (sin prefijo mem_).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — lista_tamano(buf)
  - 2) línea vacía
  - 3) 7 — lista_obtener(buf, 0)
  - 4) línea vacía
  - 5) 8 — lista_obtener(buf, 1)
  - 6) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`01_r_p27_alias_lista_agregar_obtener_tamano.jasb`](./01_r_p27_alias_lista_agregar_obtener_tamano.jasb).

---

## `02_r_p27_miembro_tamano_medida_size.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (02): acceso miembro .tamano / .medida / .size -> OP_MEM_LISTA_TAMANO (mismo valor).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — buf.tamano
  - 2) línea vacía
  - 3) 2 — buf.medida
  - 4) línea vacía
  - 5) 2 — buf.size
  - 6) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`02_r_p27_miembro_tamano_medida_size.jasb`](./02_r_p27_miembro_tamano_medida_size.jasb).

---

## `03_r_p27_dos_referencias_alias.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (03): dos variables lista comparten id (asignacion); mutar por una, leer por la otra.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — lista_tamano(prim)
  - 2) línea vacía
  - 3) 200 — lista_obtener(sec, 1)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`03_r_p27_dos_referencias_alias.jasb`](./03_r_p27_dos_referencias_alias.jasb).

---

## `04_r_p27_indexacion_corchetes.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (04): indexacion buf[indice] -> OP_MEM_LISTA_OBTENER (equivalente a lista_obtener).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 11 — buf[0]
  - 2) línea vacía
  - 3) 22 — buf[idx]
  - 4) línea vacía
  - 5) 2 — buf.tamano
  - 6) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`04_r_p27_indexacion_corchetes.jasb`](./04_r_p27_indexacion_corchetes.jasb).

---

## `05_r_p27_funcion_parametro_lista.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (05): funcion con parametro tipo lista (paso por handle).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 42 — p27_sumar_tam_y_cabeza(buf) = tamano(2) + obtener(..., 0) = 2 + 40
  - 2) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`05_r_p27_funcion_parametro_lista.jasb`](./05_r_p27_funcion_parametro_lista.jasb).

---

## `06_r_p27_obtener_indice_valido.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (06): mem_lista_obtener con índice válido (un elemento).
  - El índice fuera de rango aborta la VM — ver tests P2_28 (E).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1 — mem_lista_obtener(buf, 0)
  - 2) línea vacía
  - 3) 1 — mem_lista_tamano(buf)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`06_r_p27_obtener_indice_valido.jasb`](./06_r_p27_obtener_indice_valido.jasb).

---

## `07_r_p27_lista_limpiar_y_mem_alias.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (07): lista_limpiar y mem_lista_limpiar vacian elementos (tamano 0); mismo handle.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — mem_lista_tamano tras dos agregar
  - 2) línea vacía
  - 3) 0 — mem_lista_tamano tras lista_limpiar
  - 4) línea vacía
  - 5) 7 — mem_lista_obtener tras nuevo agregar
  - 6) línea vacía
  - 7) 0 — mem_lista_tamano tras mem_lista_limpiar
  - 8) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`07_r_p27_lista_limpiar_y_mem_alias.jasb`](./07_r_p27_lista_limpiar_y_mem_alias.jasb).

---

## `08_r_p27_tres_elementos_por_agregar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (08): tres elementos vía mem_lista_agregar (misma semántica que [10,20,30]; literal no vacío aún inestable en jbc/Windows).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 3 — mem_lista_tamano(x)
  - 2) línea vacía (imprimir "")
  - 3) 20 — mem_lista_obtener(x, 1)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`08_r_p27_tres_elementos_por_agregar.jasb`](./08_r_p27_tres_elementos_por_agregar.jasb).

---

## `09_r_p27_agregar_segundo_arg_llamada.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (09): segundo argumento de mem_lista_agregar puede ser una llamada (lista en temporal antes del valor).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — mem_lista_tamano(x) tras dos agregar (0 y tamano previo = 1)
  - 2) línea vacía
  - 3) 1 — mem_lista_obtener(x, 1)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`09_r_p27_agregar_segundo_arg_llamada.jasb`](./09_r_p27_agregar_segundo_arg_llamada.jasb).

---

## `10_r_p27_para_cada_suma.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (10): iteración `para_cada` sobre lista (Fase C).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 9 — suma de 2+3+4
  - 2) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`10_r_p27_para_cada_suma.jasb`](./10_r_p27_para_cada_suma.jasb).

---

## `11_r_p27_lista_mapear_filtrar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (11): `lista_filtrar` y `lista_mapear` con funciones globales (Fase C).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2 — tamano tras filtrar no ceros (5 y 7)
  - 2) 10 — doble del primer elemento
  - 3) 14 — doble del segundo
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`11_r_p27_lista_mapear_filtrar.jasb`](./11_r_p27_lista_mapear_filtrar.jasb).

---

## `12_r_p27_mem_lista_liberar.jasb`
- **Convención de nombre:** Prefijo **`r_`**: regresión o camino válido.
- **Comentarios de cabecera en el `.jasb`:**
  - R (12): `mem_lista_liberar` / `lista_liberar` libera el slot JMN (Fase D); el handle en variable queda obsoleto.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 0 — tamano(L) tras liberar (id ya no existe en JMN)
  - 2) línea vacía
  - 3) 1 — nueva lista L2
  - 4) línea vacía
  - 5) 42 — elemento en L2
  - 6) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`12_r_p27_mem_lista_liberar.jasb`](./12_r_p27_mem_lista_liberar.jasb).

---

## `r_cu_p27_crear_lista_expresion_entero.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: crear_lista(expr) con registro (no literal texto): id anonimo desde expresion.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1 — mem_lista_tamano(dinamica)
  - 2) línea vacía
  - 3) 9 — mem_lista_obtener(dinamica, 0)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p27_crear_lista_expresion_entero.jasb`](./r_cu_p27_crear_lista_expresion_entero.jasb).

---

## `r_cu_p27_crear_lista_id_explicito.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: crear_lista(entero) con id != 0 (JMN); un solo argumento.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1 — mem_lista_tamano(x)
  - 2) línea vacía
  - 3) 42 — mem_lista_obtener(x, 0)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p27_crear_lista_id_explicito.jasb`](./r_cu_p27_crear_lista_id_explicito.jasb).

---

## `r_cu_p27_crear_lista_literal_texto.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: crear_lista("texto") emite OP_MEM_LISTA_CREAR con offset de datos (nombre opcional VM).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1 — mem_lista_tamano(nombrada)
  - 2) línea vacía
  - 3) 100 — mem_lista_obtener(nombrada, 0)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p27_crear_lista_literal_texto.jasb`](./r_cu_p27_crear_lista_literal_texto.jasb).

---

## `r_cu_p27_crear_vacio_literal_y_tres_apis.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: tipo lista, [] vacio, crear_lista / mem_lista_crear / lista_crear; tamano y obtener.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 0 — mem_lista_tamano(vacia)
  - 2) línea vacía
  - 3) 1 — mem_lista_tamano(lista_a)
  - 4) línea vacía
  - 5) 1 — mem_lista_tamano(lista_b)
  - 6) línea vacía
  - 7) 1 — mem_lista_tamano(lista_c)
  - 8) línea vacía
  - 9) 40 — mem_lista_obtener(lista_a, 0)
  - 10) línea vacía
  - 11) 50 — mem_lista_obtener(lista_b, 0)
  - 12) línea vacía
  - 13) 60 — mem_lista_obtener(lista_c, 0)
  - 14) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p27_crear_vacio_literal_y_tres_apis.jasb`](./r_cu_p27_crear_vacio_literal_y_tres_apis.jasb).

---

## `r_cu_p27_global_y_reasignacion.jasb`
- **Convención de nombre:** Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios).
- **Comentarios de cabecera en el `.jasb`:**
  - R: variable lista global + reasignacion a otro creador en principal.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1 — mem_lista_tamano(buffer) tras última reasignación y un agregar
  - 2) línea vacía
  - 3) 3 — mem_lista_obtener(buffer, 0)
  - 4) línea vacía
- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.
- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.
- **Fuente:** [`r_cu_p27_global_y_reasignacion.jasb`](./r_cu_p27_global_y_reasignacion.jasb).
