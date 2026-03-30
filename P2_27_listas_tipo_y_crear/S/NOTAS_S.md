# P2_27_listas_tipo_y_crear — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_s_estres_p27_corchetes_y_miembro_bucle.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (01): miles de lecturas con buf[i] y buf.tamano alternando (PC + JMN).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 399400 — acumulado acc (por cada j: buf[j] + buf.tamano; tamano fijo 400)
  - 2) línea vacía
  - 3) 1197 — buf[399] (= 399 * 3)
  - 4) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`01_s_estres_p27_corchetes_y_miembro_bucle.jasb`](./01_s_estres_p27_corchetes_y_miembro_bucle.jasb).

---

## `02_s_estres_p27_miles_liberar_pool.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (02): muchas creaciones con `mem_lista_liberar` por iteración — el pool JMN (10k slots) debe reciclarse;
  - sin liberar, acercarse a 10k listas distintas agotaría ranuras (comportamiento documentado).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 500 — tamano(acum) (i % 12 == 0 para i en 0..5999 → 500 inserciones)
  - 2) línea vacía
  - 3) 5988 — obtener(acum, 499): índice 499 es el último elemento (i = 12*499 = 5988)
  - 4) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`02_s_estres_p27_miles_liberar_pool.jasb`](./02_s_estres_p27_miles_liberar_pool.jasb).

---

## `s_estres_p27_anidado_doble_bucle.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: bucles anidados (80 x 50) en la misma lista — 4000 agregar; ultimo elemento = 79*100+49 = 7949.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 4000 — mem_lista_tamano(u)
  - 2) línea vacía
  - 3) 0 — mem_lista_obtener(u, 0)
  - 4) línea vacía
  - 5) 7949 — mem_lista_obtener(u, 3999)
  - 6) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_anidado_doble_bucle.jasb`](./s_estres_p27_anidado_doble_bucle.jasb).

---

## `s_estres_p27_cuatro_listas_round_robin.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: cuatro listas, agregar entrelazado (4800 llamadas) — aislamiento y PC estable.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1200 — mem_lista_tamano(lista_w)
  - 2) línea vacía
  - 3) 1200 — mem_lista_tamano(lista_x)
  - 4) línea vacía
  - 5) 1200 — mem_lista_tamano(lista_y)
  - 6) línea vacía
  - 7) 1200 — mem_lista_tamano(lista_z)
  - 8) línea vacía
  - 9) 1199 — mem_lista_obtener(lista_w, 1199)
  - 10) línea vacía
  - 11) 9000 — mem_lista_obtener(lista_z, 0)
  - 12) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_cuatro_listas_round_robin.jasb`](./s_estres_p27_cuatro_listas_round_robin.jasb).

---

## `s_estres_p27_dos_listas_paralelas.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: dos listas independientes con muchas inserciones (aislamiento de ids).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 3000 — mem_lista_tamano(izq)
  - 2) línea vacía
  - 3) 3000 — mem_lista_tamano(der)
  - 4) línea vacía
  - 5) 2999 — mem_lista_obtener(izq, 2999)
  - 6) línea vacía
  - 7) 10000 — mem_lista_obtener(der, 0)
  - 8) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_dos_listas_paralelas.jasb`](./s_estres_p27_dos_listas_paralelas.jasb).

---

## `s_estres_p27_escaneo_obtener_acumulado.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: lista grande + miles de OP_MEM_LISTA_OBTENER (lectura secuencial) y suma en PC.
  - Suma 0..2499 = 2499*2500/2 = 3123750.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 3123750 — suma de todos los elementos 0..2499
  - 2) línea vacía
  - 3) 2500 — mem_lista_tamano(buf)
  - 4) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_escaneo_obtener_acumulado.jasb`](./s_estres_p27_escaneo_obtener_acumulado.jasb).

---

## `s_estres_p27_mil_agregar.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: muchas inserciones con mem_lista_agregar (lista grande).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 8000 — mem_lista_tamano(datos) tras 8000 agregar (0..7999)
  - 2) [lista id=N tamano=8000] — imprimir datos; N es el handle en la VM (puede variar, p. ej. 1)
  - 
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_mil_agregar.jasb`](./s_estres_p27_mil_agregar.jasb).

---

## `s_estres_p27_muchas_creaciones_huerfanas.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: en cada iteracion se crea una lista nueva (handle local) y se pierde al siguiente giro;
  - estresa tabla/hash de listas en JMN y el bucle (PC saltando al condicion).
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 1200 — mem_lista_tamano(principal_lista)
  - 2) línea vacía
  - 3) 0 — mem_lista_obtener(principal_lista, 0)
  - 4) línea vacía
  - 5) 1199 — mem_lista_obtener(principal_lista, 1199)
  - 6) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_muchas_creaciones_huerfanas.jasb`](./s_estres_p27_muchas_creaciones_huerfanas.jasb).

---

## `s_estres_p27_tamano_repetido_en_bucle.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: tras llenar la lista, miles de lecturas de tamano (misma lista, mismo valor) — VM estable.
  - 
  - Salida esperada en consola (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 3500 — último mem_lista_tamano(v) leído en el bucle (sigue siendo el tamaño de la lista)
  - 2) línea vacía
  - 3) 3499 — mem_lista_obtener(v, 3499)
  - 4) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_p27_tamano_repetido_en_bucle.jasb`](./s_estres_p27_tamano_repetido_en_bucle.jasb).
