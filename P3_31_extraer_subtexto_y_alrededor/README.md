# P3_31 — `extraer_subtexto`, `extraer_antes_de`, `extraer_despues_de`

Ítem de catálogo **P3 · 31** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Subcadenas por índice y extracción alrededor de un patrón. Compilador: `codegen.c` (`visit_call_sistema`); VM: `OP_STR_SUBTEXTO`, `OP_STR_EXTRAER_ANTES_REG`, `OP_STR_EXTRAER_DESPUES_REG`.

- **E/** Aridad inválida y mensajes claros en `jbc`. Ver `E/NOTAS_E.md`.
- **R/** Caminos felices (dos y tres argumentos en `extraer_subtexto`). Ver `R/NOTAS_R.md`.
- **S/** Muchas repeticiones sobre cadenas largas. Ver `S/NOTAS_S.md`.
