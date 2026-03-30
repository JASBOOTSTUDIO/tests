# P2_28_listas_obtener_agregar — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_s_estres_p28_obtener_cada_elemento.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (01): muchos agregar y lectura secuencial por índice (sin OOR).
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), línea a línea:
  - 1) 2000 — tamano
  - 2) línea vacía
  - 3) 1999 — último elemento (= último índice agregado)
  - 4) línea vacía
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`01_s_estres_p28_obtener_cada_elemento.jasb`](./01_s_estres_p28_obtener_cada_elemento.jasb).

---

## `02_s_estres_p28_millon_agregar_consulta.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (02): 1 000 000 de mem_lista_agregar sobre una sola lista; luego tamano y lectura en extremos.
  - Puede tardar varios minutos en la VM (crecimiento del buffer JMN, bucle interpretado).
  - 
  - Salida esperada (jasboot-ir-vm tras `jbc`), linea a linea:
  - 1) 1000000 — tamano
  - 2) linea vacia
  - 3) 0 — obtener indice 0 (primer agregado fue 0)
  - 4) linea vacia
  - 5) 999999 — obtener ultimo indice
  - 6) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`02_s_estres_p28_millon_agregar_consulta.jasb`](./02_s_estres_p28_millon_agregar_consulta.jasb).

---

## `03_s_estres_p28_dos_millones_suma_en_intentar.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (03): 2 000 000 incrementos dentro de intentar (sin fallo) — estresa OP_TRY_ENTER/LEAVE + bucle.
  - 
  - Salida esperada, linea a linea:
  - 1) 2000000
  - 2) linea vacia
  - 3) hecho
  - 4) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`03_s_estres_p28_dos_millones_suma_en_intentar.jasb`](./03_s_estres_p28_dos_millones_suma_en_intentar.jasb).

---

## `04_s_estres_p28_millon_obtener_mod1000.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (04): lista de 1000 elementos (valores 0..999); 1 000 000 de mem_lista_obtener con indice i % 1000
  - y acumulacion. Cada bloque de 1000 indices suma 0+1+...+999 = 499500; hay 1000 bloques.
  - Acumulado = 1000 * 499500 = 499500000 (cabe en entero de 32 bits con margen).
  - 
  - Salida esperada, linea a linea:
  - 1) 499500000
  - 2) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`04_s_estres_p28_millon_obtener_mod1000.jasb`](./04_s_estres_p28_millon_obtener_mod1000.jasb).

---

## `05_s_estres_p28_doscientos_mil_crear_liberar.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (05): 200 000 iteraciones crear_lista + un agregar + mem_lista_liberar (pool JMN bajo presion).
  - Sin intentar; comprueba que no se agota el pool de 10k slots al reciclar.
  - 
  - Salida esperada, linea a linea:
  - 1) 200000 — contador de vueltas completadas
  - 2) linea vacia
  - 3) 42 — lista final: un elemento
  - 4) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`05_s_estres_p28_doscientos_mil_crear_liberar.jasb`](./05_s_estres_p28_doscientos_mil_crear_liberar.jasb).

---

## `06_s_estres_p28_millon_limpiar_reagregar.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (06): 1 000 000 de ciclos lista_limpiar + mem_lista_agregar (una sola lista, tamano siempre 0 o 1).
  - Estresa OP_MEM_LISTA_LIMPIAR y agregar sin crecer la lista mas alla de un elemento.
  - 
  - Salida esperada, linea a linea:
  - 1) 1 — tamano final
  - 2) linea vacia
  - 3) 999999 — ultimo valor agregado
  - 4) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`06_s_estres_p28_millon_limpiar_reagregar.jasb`](./06_s_estres_p28_millon_limpiar_reagregar.jasb).
