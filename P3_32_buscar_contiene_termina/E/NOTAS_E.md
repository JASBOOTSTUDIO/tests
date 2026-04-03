# P3_32 — Notas E (errores / aridad)

Los `e_cu_p32_*.jasb` deben **fallar en la compilación** con `jbc` (código de salida distinto de 0). Las tres APIs incorporadas exigen **exactamente dos** argumentos de texto.

Los mensajes los genera `codegen_error_sistema_incorporada_arity` en `jas-compiler-c/src/codegen.c` (`codegen_error_if_bad_arity_buscar_contiene_termina`). Deben ser **legibles en una sola línea** y contener: cuántos argumentos faltan o sobran, nombre de la API, descripción de los dos parámetros, **ejemplo** entre comillas y un **consejo** entre paréntesis según el caso.

**Importante:** si `jbc.exe` está desactualizado respecto a `codegen.c`, puede aparecer el mensaje genérico *«no coincide con ninguna firma… (se pasaron N)»*. Recompilar con `sdk-dependiente\jas-compiler-c\build.bat` (desde esa carpeta).

---

## `e_cu_p32_contiene_texto_sin_args.jasb`

- **Prueba:** `contiene_texto()` sin argumentos.
- **Esperado en el mensaje:** «Faltan 2 argumento(s)»; «contiene_texto»; «subcadena o patron a localizar»; ejemplo `contiene_texto("hola mundo", "mun")`; sinónimo **buscar_en_texto**.

---

## `e_cu_p32_contiene_texto_un_argumento.jasb`

- **Prueba:** un solo argumento.
- **Esperado:** «Falta 1 argumento(s)» o formulación equivalente; consejo sobre el **segundo** argumento (subcadena tras la coma) y retorno 0/1.

---

## `e_cu_p32_contiene_texto_tres_argumentos.jasb`

- **Prueba:** tres argumentos.
- **Esperado:** «Sobran …»; solo **dos** expresiones; «tercer argumento» o «sobran».

---

## `e_cu_p32_buscar_en_texto_sin_args.jasb`

- **Prueba:** `buscar_en_texto()` vacío.
- **Esperado:** «Faltan 2»; ejemplo con **buscar_en_texto**; sinónimo **contiene_texto**.

---

## `e_cu_p32_buscar_en_texto_tres_argumentos.jasb`

- **Prueba:** tres argumentos en `buscar_en_texto`.
- **Esperado:** «Sobran»; solo texto y patrón.

---

## `e_cu_p32_termina_con_sin_args.jasb`

- **Prueba:** `termina_con()` sin argumentos.
- **Esperado:** «Faltan 2»; «sufijo final»; ejemplo `termina_con("foto.png", ".png")`; consejo sobre texto + sufijo (p. ej. extensión).

---

## `e_cu_p32_termina_con_un_argumento.jasb`

- **Prueba:** solo el texto; falta el sufijo.
- **Esperado:** «Falta …» respecto a 2; segundo texto / **sufijo**.

---

## `e_cu_p32_termina_con_tres_argumentos.jasb`

- **Prueba:** tres argumentos en `termina_con`.
- **Esperado:** «Sobran»; solo dos argumentos; «sobrantes» o «elimine».
