# P3_30 — Notas E (errores / aridad)

Cada `e_cu_p30_*.jasb` debe **fallar al compilar** con `jbc` (código de salida ≠ 0). Se valida **aridad** de llamadas incorporadas de texto. Los mensajes suelen indicar **faltan** o **sobran** argumentos e incluyen un **ejemplo**; cuando hay **alias** (`longitud`/`longitud_texto`, `dividir`/`dividir_texto`, `minusculas`/`str_minusculas`, `copiar_texto`/`str_copiar`), el nombre en el mensaje coincide con el usado en el `.jasb`.

**Regla de `dividir` / `dividir_texto`:** exactamente **dos** argumentos (cadena completa y separador). No está definida la forma con un solo argumento.

---

## `e_cu_p30_concatenar_sin_args.jasb`

- **Código:** `concatenar()` en una expresión asignada o usada en `imprimir`.
- **Prueba:** cero argumentos donde hacen falta **dos** textos.
- **Esperado:** error de aridad; texto tipo “falta(n)… exactamente 2… concatenar(\"Hola\", \"Mundo\")”.
- **Motivo:** `OP_STR_CONCATENAR_REG` / API exigen izquierda y derecha.

---

## `e_cu_p30_concatenar_un_argumento.jasb`

- **Código:** `concatenar("solo")`.
- **Prueba:** un solo argumento (falta el segundo).
- **Esperado:** error de aridad (falta uno respecto a 2); consejo sobre el segundo texto tras la coma.
- **Motivo:** la concatenación binaria no tiene valor por defecto para el segundo operando.

---

## `e_cu_p30_concatenar_tres_argumentos.jasb`

- **Código:** `concatenar("a", "b", "c")` o equivalente con tres expresiones.
- **Prueba:** más de dos argumentos.
- **Esperado:** error de aridad (**sobra** uno); no añadir tercer término.
- **Motivo:** para encadenar tres cadenas se usan dos llamadas anidadas o expresiones `+` según el lenguaje.

---

## `e_cu_p30_longitud_sin_args.jasb`

- **Código:** `longitud()` (sinónimo de contar caracteres en un texto).
- **Prueba:** cero argumentos; la API exige **un** texto.
- **Esperado:** error; ejemplo `longitud("abc")`; consejo que mencione `longitud_texto` como sinónimo si aplica en el mensaje.
- **Motivo:** sin entrada no hay longitud definida.

---

## `e_cu_p30_longitud_dos_argumentos.jasb`

- **Código:** `longitud("ab", "cd")`.
- **Prueba:** dos argumentos donde solo se admite **uno**.
- **Esperado:** error “sobran”; solo un texto, no más tras la coma.
- **Motivo:** no es `longitud_entre_delimitadores`; es conteo de una sola cadena.

---

## `e_cu_p30_longitud_texto_sin_args.jasb`

- **Código:** `longitud_texto()`.
- **Prueba:** misma regla que `longitud`, nombre canónico en tabla de builtins.
- **Esperado:** error con ejemplo `longitud_texto("abc")`; sinónimo `longitud` en consejo.
- **Motivo:** paridad con el caso `longitud_sin_args`.

---

## `e_cu_p30_longitud_texto_dos_argumentos.jasb`

- **Código:** `longitud_texto("ab", "cd")`.
- **Prueba:** sobra un argumento.
- **Esperado:** error de aridad para un solo texto.
- **Motivo:** igual que `longitud_dos_argumentos` con el otro nombre.

---

## `e_cu_p30_minusculas_sin_args.jasb`

- **Código:** `minusculas()`.
- **Prueba:** falta el texto de entrada (un argumento obligatorio).
- **Esperado:** error; ejemplo `minusculas("HOLA")`; mención de `str_minusculas` como sinónimo donde el compilador lo indique.
- **Motivo:** la transformación actúa sobre una cadena concreta.

---

## `e_cu_p30_minusculas_dos_argumentos.jasb`

- **Código:** `minusculas("A", "B")`.
- **Prueba:** dos argumentos; solo se admite **uno**.
- **Esperado:** error “sobran”; un solo texto a pasar a minúsculas.
- **Motivo:** no hay segundo parámetro (p. ej. localización) en esta builtin.

---

## `e_cu_p30_str_minusculas_sin_args.jasb`

- **Código:** `str_minusculas()`.
- **Prueba:** aridad 0 en el alias “str_” de minúsculas.
- **Esperado:** error con ejemplo `str_minusculas("AbC")`; consejo con `minusculas` como sinónimo.
- **Motivo:** misma semántica que `minusculas`.

---

## `e_cu_p30_str_minusculas_dos_argumentos.jasb`

- **Código:** `str_minusculas("X", "Y")`.
- **Prueba:** sobran argumentos en el alias.
- **Esperado:** error para un solo argumento.
- **Motivo:** consistencia con `minusculas_dos_argumentos`.

---

## `e_cu_p30_copiar_texto_sin_args.jasb`

- **Código:** `copiar_texto()`.
- **Prueba:** falta el texto origen (un argumento).
- **Esperado:** error; ejemplo `copiar_texto("hola")`; referencia a `str_copiar` como sinónimo.
- **Motivo:** la copia es de una cadena identificada en caché/JMN según implementación.

---

## `e_cu_p30_copiar_texto_dos_argumentos.jasb`

- **Código:** `copiar_texto("uno", "dos")`.
- **Prueba:** dos argumentos no permitidos.
- **Esperado:** error “sobran”; solo un argumento.
- **Motivo:** no es “copiar fragmento entre…”; firma fija de un solo `texto`.

---

## `e_cu_p30_str_copiar_sin_args.jasb`

- **Código:** `str_copiar()`.
- **Prueba:** alias sin argumentos.
- **Esperado:** error con ejemplo `str_copiar("hola")`; consejo sobre `copiar_texto`.
- **Motivo:** paridad con `copiar_texto_sin_args`.

---

## `e_cu_p30_str_copiar_dos_argumentos.jasb`

- **Código:** `str_copiar("uno", "dos")`.
- **Prueba:** sobra un argumento en el alias.
- **Esperado:** error de un solo texto.
- **Motivo:** paridad con `copiar_texto_dos_argumentos`.

---

## `e_cu_p30_dividir_texto_sin_args.jasb`

- **Código:** `dividir_texto()`.
- **Prueba:** cero argumentos; hacen falta **texto completo** y **separador** (2).
- **Esperado:** error de aridad; ejemplo de dos argumentos; consejo mencionando `dividir` como sinónimo.
- **Motivo:** la lista de tokens requiere cadena y delimitador.

---

## `e_cu_p30_dividir_texto_un_argumento.jasb`

- **Código:** `dividir_texto("solo")`.
- **Prueba:** falta el **segundo** argumento (separador).
- **Esperado:** error “falta…” con texto explécito sobre el separador tras la coma.
- **Motivo:** ya no se admite usar la misma cadena como separador por defecto; son siempre dos parámetros explícitos.

---

## `e_cu_p30_dividir_texto_tres_argumentos.jasb`

- **Código:** `dividir_texto("a,b", ",", "extra")` o similar.
- **Prueba:** más de dos argumentos.
- **Esperado:** error “sobran”; solo texto y separador.
- **Motivo:** evitar ambigüedad con APIs futuras o flags.

---

## `e_cu_p30_dividir_un_argumento.jasb`

- **Código:** `dividir("solo")` (alias de `dividir_texto`).
- **Prueba:** mismo criterio que `dividir_texto_un_argumento` pero el mensaje debe referirse a `dividir` en el ejemplo.
- **Esperado:** falta el separador; mención de `dividir_texto` como sinónimo en consejo.
- **Motivo:** una sola firma para ambos nombres.

---

## Comando típico

```text
sdk-dependiente\jas-compiler-c\bin\jbc.exe tests\P3_30_cadenas_utilidades\E\<archivo>.jasb -o %TEMP%\t.jbo
```

Salida esperada: diagnóstico de error y código de salida ≠ 0.
