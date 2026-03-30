# Juego_madurez_void_runner — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `mod_void_core.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Nucleo numerico y constantes del VOID RUNNER (importado con `usar todas de`).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`mod_void_core.jasb`](./mod_void_core.jasb).

---

## `void_runner.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - VOID RUNNER — juego interactivo de madurez del lenguaje (modulos, registro, macros,
  - bucles anidados, ingreso_inmediato, limpiar_consola, interpolacion, flotantes, llamar).
  - Objetivo: esquivar obstaculos "#" que caen; "@ eres tu. a/A izquierda, d/D derecha, q fin.
  - Cada fotograma ejecuta VOID_PERF_ITER mezclas LCG (`mod_void_mix`) para estresar CPU.
  - Victoria de aguante si llegas a VOID_LIM_TICKS ticks sin impacto. Ver README.md (modo benchmark).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`void_runner.jasb`](./void_runner.jasb).
