# P1_20_1_banco_sim_ordensuperior — Notas S (estrés / integración)

Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). Ejecutar con `jbc` y la VM según [EJECUCION.md](../../docs/EJECUCION.md).

Este documento sigue [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `banco_sim_ordensuperior.jasb`
- **Comentarios de cabecera en el `.jasb`:**
  - Simulacion tipo cajero / banco: orden superior (funcion recibe funcion).
  - Sin registro; solo entero, texto, si, mientras, globales y punteros a funcion.
  - Salidas esperadas (lineas consecutivas con imprimir):
  - 700
  - 550
  - 450
  - 550
  - 575
  - 13
  - 8
  - (ultima linea: texto con "OK")
  - 
  - Nota compilador: las funciones admiten como maximo 4 parametros en la firma;
  - por eso el retiro encadenado usa monto fijo 200 en el cuerpo de encadenar_mov.
- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.
- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.
- **Fuente:** [`banco_sim_ordensuperior.jasb`](./banco_sim_ordensuperior.jasb).
