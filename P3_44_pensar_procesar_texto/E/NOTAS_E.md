# P3_44 — Notas E (aridad)

Los `e_cu_p44_*.jasb` deben **fallar en compilación** con `jbc` (código de salida distinto de 0).

Los mensajes los genera `codegen_error_if_bad_arity_pensar_procesar_texto` en `jas-compiler-c/src/codegen.c` (texto propio, no el fallback genérico de *«ninguna firma…»*).

**Importante:** recompilar con `sdk-dependiente\jas-compiler-c\build.bat` si el mensaje sigue siendo genérico (p. ej. `jbc.exe` bloqueado por otro proceso).

---

## `e_cu_p44_pensar_sin_args.jasb`

- **Prueba:** `pensar()` sin argumentos.
- **Esperado:** mención explícita de **`pensar()` sin argumentos**, que hace falta **un** argumento, variable **`resultado`**, y ejemplo `pensar("semilla")`.

---

## `e_cu_p44_pensar_tres_args.jasb`

- **Prueba:** tres argumentos.
- **Esperado:** «Sobran …»; exactamente **un** argumento.

---

## `e_cu_p44_procesar_texto_sin_args.jasb`

- **Prueba:** `procesar_texto()` vacío.
- **Esperado:** «Falta(n) …»; `procesar_texto`; ejemplo `procesar_texto("entrada")`.

---

## `e_cu_p44_procesar_texto_dos_args.jasb`

- **Prueba:** dos argumentos.
- **Esperado:** «Sobra …» o formulación equivalente; un solo texto.
