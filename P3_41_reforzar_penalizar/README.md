# P3_41 — `reforzar` y `penalizar`

Ítem de catálogo **P3 · 41** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Esta batería cubre el refuerzo y la penalización **por concepto** sobre las conexiones JMN en las que el ID del concepto participa como origen o destino (ver documentación del lenguaje).

- `reforzar(concepto [, magnitud])` — magnitud opcional como literal entero 1–100; si falta, usa el valor por defecto del compilador.
- `penalizar(concepto [, magnitud])` — misma forma.
- Verificación con `mem_asociar` + `mem_obtener_fuerza(origen, destino)` (usar variable `flotante` para el peso inicial en `mem_asociar`, no literal problemático). Para imprimir la fuerza, usar `imprimir_flotante mem_obtener_fuerza(...)` directamente; asignar el resultado a un `flotante` intermedio puede dar valores incorrectos en la ruta actual de codegen.

- **E/** aridad inválida. Ver `E/NOTAS_E.md`.
- **R/** secuencia f0 → reforzar → f1 → penalizar → f2 observable. Ver `R/NOTAS_R.md`.
- **S/** varias aristas y varias rondas de refuerzo/penalización. Ver `S/NOTAS_S.md`.
