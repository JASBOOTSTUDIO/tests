# P2_29_mapa_crear_poner_obtener — Notas S (estrés / integración)

Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `01_s_estres_p29_miles_claves_suma.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (01): 30 000 claves consecutivas; valor = clave; suma de mapa_obtener(m,i) para i en 0..29999.
  - Suma = 0+1+...+29999 = 29999*30000/2 = 449985000.
  - 
  - Salida esperada, linea a linea:
  - 1) 449985000
  - 2) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`01_s_estres_p29_miles_claves_suma.jasb`](./01_s_estres_p29_miles_claves_suma.jasb).

---

## `02_s_estres_p29_muchas_claves_dispersas.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S (02): 50 000 inserciones con claves 1000*k y valor k; suma k = 1249975000 (evita imprimirla entera: la VM formatea como fecha si parece timestamp Unix).
  - Se imprime s/10000000 y s%10000000 (124 y 9975000) y una lectura puntual.
  - 
  - Salida esperada, linea a linea:
  - 1) 124
  - 2) linea vacia
  - 3) 9975000
  - 4) linea vacia
  - 5) 25000
  - 6) linea vacia
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`02_s_estres_p29_muchas_claves_dispersas.jasb`](./02_s_estres_p29_muchas_claves_dispersas.jasb).
