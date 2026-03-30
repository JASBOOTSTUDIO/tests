# P3_31 — Notas E (errores / aridad)

Todos los `e_cu_p31_*.jasb` están pensados para **fallar en la compilación** con `jbc` (código de salida distinto de 0). No deben generarse `.jbo` ejecutables. El compilador valida la **aridad** de `extraer_subtexto` (acepta **2 o 3** argumentos), `extraer_antes_de` y `extraer_despues_de` (**exactamente 2**).

En los mensajes ricos aparece si **faltan** o **sobran** argumentos; en `extraer_subtexto` con 0 o 1 argumento el texto indica que hacen falta texto e índice de inicio, con ejemplo de tres argumentos y mención de la forma de dos.

---

## `e_cu_p31_extraer_subtexto_sin_args.jasb`

- **Qué hace el programa (si llegara a compilarse):** en `principal` asigna a `texto t` el resultado de `extraer_subtexto()` sin paréntesis vacíos válidos a nivel semántico, e intentaría imprimir `t`.
- **Qué se prueba:** llamada a `extraer_subtexto` con **cero** argumentos.
- **Resultado esperado:** error **semántico** de `jbc`; no se emite binario. El mensaje debe explicar que faltan argumentos: hace falta el texto y el índice de inicio (y opcionalmente la longitud), con ejemplo tipo `extraer_subtexto("abcdef", 2, 3)` y que con dos argumentos se toma desde el índice hasta el final.
- **Motivo:** la API no admite variadic “vacío”; sin texto ni índice no hay subcadena definida.

---

## `e_cu_p31_extraer_subtexto_un_argumento.jasb`

- **Qué hace el programa:** `texto t = extraer_subtexto("solo")`: solo se pasa el literal de texto.
- **Qué se prueba:** **`extraer_subtexto` con un solo argumento** (falta el índice de inicio obligatorio en la forma de dos o tres argumentos).
- **Resultado esperado:** error semántico; mismo tipo de mensaje que con cero argumentos (faltan datos: aquí hay 1 en lugar de 2 como mínimo).
- **Motivo:** el segundo parámetro es el índice (entero, primer carácter en 0). Un solo argumento no distingue “¿desde dónde?”.

---

## `e_cu_p31_extraer_subtexto_cuatro_argumentos.jasb`

- **Qué hace el programa:** `extraer_subtexto("a", 0, 1, 2)` — cuatro expresiones en la llamada.
- **Qué se prueba:** **demasiados** argumentos; el compilador solo admite hasta **tres** (texto, inicio, longitud opcional).
- **Resultado esperado:** error semántico indicando que **sobran** argumentos; ejemplo válido con tres como `extraer_subtexto("abcdef", 1, 4)`.
- **Motivo:** evitar ambigüedad y alinear la firma con `OP_STR_SUBTEXTO` en la VM (cadena, inicio, longitud).

---

## `e_cu_p31_extraer_antes_de_sin_args.jasb`

- **Qué hace el programa:** `extraer_antes_de()` sin argumentos.
- **Qué se prueba:** aridad 0 en una función que exige **frase y patrón**.
- **Resultado esperado:** error semántico con plantilla de aridad incorporada: indica que hacen falta **exactamente 2**; ejemplo `extraer_antes_de("uno,dos", ",")`; consejo sobre el significado (texto donde buscar y patrón o delimitador).
- **Motivo:** sin frase ni patrón no se puede calcular el prefijo antes del primer `strstr`.

---

## `e_cu_p31_extraer_antes_de_un_argumento.jasb`

- **Qué hace el programa:** `extraer_antes_de("solo")`.
- **Qué se prueba:** un solo argumento — **falta el patrón**.
- **Resultado esperado:** error de aridad (falta 1 argumento respecto a 2); mensaje con ejemplo de dos textos.
- **Motivo:** la VM usa `OP_STR_EXTRAER_ANTES_REG` con registro de frase y registro de patrón; ambos son obligatorios.

---

## `e_cu_p31_extraer_antes_de_tres_argumentos.jasb`

- **Qué hace el programa:** `extraer_antes_de("a", "b", "c")`.
- **Qué se prueba:** **tres** argumentos donde solo se permiten **dos**.
- **Resultado esperado:** error de aridad (**sobra** 1); consejo de no añadir un tercero tras la segunda coma.
- **Motivo:** no hay semántica definida para un tercer parámetro (p. ej. “aparición N”), así que se rechaza en compilación.

---

## `e_cu_p31_extraer_despues_de_sin_args.jasb`

- **Qué hace el programa:** `extraer_despues_de()` vacío.
- **Qué se prueba:** cero argumentos en `extraer_despues_de`.
- **Resultado esperado:** error semántico de aridad; ejemplo `extraer_despues_de("clave:valor", ":")`; consejo sobre devolver lo que sigue a la primera aparición del patrón.
- **Motivo:** misma firma que `extraer_antes_de`: frase + patrón.

---

## `e_cu_p31_extraer_despues_de_un_argumento.jasb`

- **Qué hace el programa:** `extraer_despues_de("solo")`.
- **Qué se prueba:** falta el segundo argumento (patrón).
- **Resultado esperado:** error “faltan” respecto a 2 argumentos.
- **Motivo:** sin patrón no hay punto de corte para el sufijo.

---

## `e_cu_p31_extraer_despues_de_tres_argumentos.jasb`

- **Qué hace el programa:** `extraer_despues_de("a", "b", "c")`.
- **Qué se prueba:** sobra un tercer argumento.
- **Resultado esperado:** error de aridad (“sobran”); solo dos textos permitidos.
- **Motivo:** consistencia con `extraer_antes_de` y con el opcode de registro en la VM.

---

## Comando típico

Desde la raíz del monorepo (ajustar rutas si `jbc` no está en `PATH`):

```text
sdk-dependiente\jas-compiler-c\bin\jbc.exe tests\P3_31_extraer_subtexto_y_alrededor\E\<archivo>.jasb -o %TEMP%\t.jbo
```

Esperado: salida de error en stderr y código de salida ≠ 0.
