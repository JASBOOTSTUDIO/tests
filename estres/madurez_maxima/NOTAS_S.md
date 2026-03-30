# madurez_maxima — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `madurez_maxima_main.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Suite madurez_maxima — integracion amplia (CPU, listas, texto, FPU/mat4, modulos).
  - 
  - Modulos: 11 bibliotecas en libs/ + este main. Variantes: usar todas / usar todo / usar { } de /
  - activar_modulo todas de. Ver README.md (mapa y como subir carga).
  - 
  - Salida: checksum entero; tamano lista scratch; GPU_MAT_ROUNDS; flotante gpu_s; tag texto.
  - Valores exactos del checksum dependen de MAD_CPU_OUTER (ajustar README tras primera corrida).
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`madurez_maxima_main.jasb`](./madurez_maxima_main.jasb).
