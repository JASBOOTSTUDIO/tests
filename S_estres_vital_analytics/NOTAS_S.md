# S_estres_vital_analytics — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../docs/GUIA_NOTAS_E_R_S.md).

---

## `v00_escala.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Escala del bench (un solo lugar para subir/bajar carga).
  - Caso de uso: simular muchos eventos, histograma por tipo, ventana reciente y métricas por estrategia.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`v00_escala.jasb`](./v00_escala.jasb).

---

## `v01_evento.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Generador sintético de “eventos” (entero) a partir del índice de iteración (LCG ligero).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`v01_evento.jasb`](./v01_evento.jasb).

---

## `v02_frecuencias.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Histograma en mapa: claves 0..kinds-1 con conteo inicial 0; incremento seguro (clave siempre existe).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`v02_frecuencias.jasb`](./v02_frecuencias.jasb).

---

## `v03_contrib.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Tres “estrategias” de contribución al acumulador (tabla de funciones en el main).
  - Cubre orden superior: se guardan en un mapa y se invocan vía variable `funcion`.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`v03_contrib.jasb`](./v03_contrib.jasb).

---

## `vital_main.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - S_estres_vital_analytics — bench modular tipo “pipeline de eventos” (mapa + lista + funciones + intentar + texto).
  - 
  - Qué modela: muchas lecturas sintéticas, histograma (mapa), ventana acotada (lista + limpiar),
  - despacho round-robin de funciones (mapa de funciones), recuperación de error capturable,
  - salida numérica + línea texto con escala.
  - 
  - Ejecutar desde ESTA carpeta (rutas relativas de `usar`):
  - Set-Location tests\S_estres_vital_analytics
  - & ..\..\sdk-dependiente\jas-compiler-c\bin\jbc.exe vital_main.jasb -e
  - 
  - Subir carga: edita solo `v00_escala.jasb` (VITAL_OUTER, VITAL_RING_MAX, VITAL_KINDS).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`vital_main.jasb`](./vital_main.jasb).
