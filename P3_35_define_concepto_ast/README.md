# P3_35 — `define_concepto` (`NODE_DEFINE_CONCEPTO`)

Ítem de catálogo **P3 · 35** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Esta batería cubre la sentencia:

- `define_concepto "concepto"`
- `define_concepto "concepto" como "descripcion"`

El foco es el **parser / AST** (`NODE_DEFINE_CONCEPTO`) y su paso por codegen. Aquí no se exige salida visible en consola: el valor principal es comprobar que la sintaxis se acepta y que las formas incompletas se rechazan.

- **E/** uso incompleto o sintácticamente inválido. Ver `E/NOTAS_E.md`.
- **R/** formas válidas mínima y con descripción. Ver `R/NOTAS_R.md`.
