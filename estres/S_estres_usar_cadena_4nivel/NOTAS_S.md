# S_estres_usar_cadena_4nivel — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `s_estres_usar_main.jasb`
- **Convención de nombre:** Prefijo **`s_` / `s_estres_`**: **estrés** o integración.
- **Comentarios de cabecera en el `.jasb`:**
  - S: estrés `usar` / `enviar` — cadena de 4 módulos (l1→l2→l3→l4) + import nominal directo a la hoja.
  - Cada capa delega y mezcla `bit_shl` / `bit_shr` / `>>`. Bucles grandes en el principal.
  - Ejecutar desde esta carpeta o con ruta absoluta al .jasb (jbc resuelve imports relativos al archivo actual).
  - Esperado (jb, VM actual): acc = 91945262500; luego línea vacía; 361 (hoja_mix(999)); línea vacía.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`s_estres_usar_main.jasb`](./s_estres_usar_main.jasb).
