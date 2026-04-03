# P3_43 — `consolidar_memoria`, `dormir` y `consolidar`

Ítem de catálogo **P3 · 43** en [CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md](../../docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md).

Las tres formas invocan la misma operación de consolidación / “sueño” sobre la memoria neuronal (decaimiento global, olvido de conexiones por debajo del umbral y refuerzo relativo de supervivientes). En el IR comparten el opcode `OP_MEM_CONSOLIDAR_SUENO` con factores fijos emitidos por el compilador.

- `consolidar_memoria()` — sin argumentos.
- `dormir()` — sinónimo, sin argumentos.
- `consolidar()` — sinónimo, sin argumentos.

Para medir fuerzas tras los pasos, usar `imprimir_flotante mem_obtener_fuerza(...)` en línea (sin asignar antes a un `flotante` intermedio), igual que en P3_41.

- **E/** argumentos extra: deben rechazarse en compilación. Ver `E/NOTAS_E.md`.
- **R/** tres alias en secuencia sobre la misma memoria y aristas observables. Ver `R/NOTAS_R.md`.
- **S/** muchas rondas alternando los tres nombres. Ver `S/NOTAS_S.md`.
