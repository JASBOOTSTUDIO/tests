# P3_36 — `crear_memoria`, `cerrar_memoria`

Ítem de catálogo **P3 · 36** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Esta batería cubre el ciclo de vida básico de la memoria neuronal persistente:

- abrir/crear con `crear_memoria(...)`
- operar sobre la memoria ya abierta
- cerrar con `cerrar_memoria()`
- reabrir sin romper el estado del runtime
- crear automáticamente directorios padre cuando la ruta del `.jmn` todavía no existe

- **E/** uso inválido de la sintaxis, aridad y cierre obligatorio de la memoria antes de finalizar. Ver `E/NOTAS_E.md`.
- **R/** apertura, operación correcta, cierre y reapertura simple. Ver `R/NOTAS_R.md`.
- **R/** incluye también un ejemplo de `intentar`/`atrapar` capturando el error por terminar con memoria abierta. Ver `R/NOTAS_R.md`.
- **S/** crear/cerrar en bucle sobre el mismo archivo para vigilar estabilidad del ciclo de vida. Ver `S/NOTAS_S.md`.
