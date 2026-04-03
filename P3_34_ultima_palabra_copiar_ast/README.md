# P3_34 — `ultima_palabra`, `copiar_texto` (sentencias AST)

Ítem de catálogo **P3 · 34** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Esta batería cubre la forma de **sentencia** con destino explícito:

- `copiar_texto(expr) en destino`
- `ultima_palabra(expr) en destino`

La ruta pasa por nodos AST específicos (`NODE_COPIAR_TEXTO`, `NODE_ULTIMA_PALABRA`) y por opcodes de memoria/texto en la VM. A diferencia de `P3_30`, aquí no se valida la llamada como expresión, sino la escritura del resultado sobre una variable `texto` destino.

- **E/** Uso incompleto o inválido de la sintaxis `... en destino`. Ver `E/NOTAS_E.md`.
- **R/** Copia literal y extracción de última palabra en frases simples. Ver `R/NOTAS_R.md`.
