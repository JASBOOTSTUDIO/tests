# P3_38 — `buscar` y variable `resultado`

Ítem de catálogo **P3 · 38** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Esta batería cubre la semántica observable de `buscar`:

- `buscar "clave"` escribe en la variable de sistema `resultado`
- si la clave existe como concepto simple, `resultado` conserva ese mismo concepto
- si la clave existe con `con valor`, `resultado` pasa a ser el valor asociado
- si la clave no existe en JMN, la VM emite error de ejecución capturable con `intentar`

- **E/** clave inexistente sin `intentar`. Ver `E/NOTAS_E.md`.
- **R/** escritura y sobreescritura correcta de `resultado`. Ver `R/NOTAS_R.md`.
- **S/** varias búsquedas consecutivas y captura explícita del error final. Ver `S/NOTAS_S.md`.
