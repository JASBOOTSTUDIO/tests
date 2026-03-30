# P3_31 — Notas R (regresión)

Los `.jasb` en **R/** deben **compilar** con `jbc` y **ejecutarse** en la VM sin error. Sirven para comprobar semántica correcta de `extraer_subtexto` (formas de dos y tres argumentos), `extraer_antes_de` y `extraer_despues_de` sobre la caché de texto de la VM (sin necesidad de `crear_memoria` para estas extracciones, tras el comportamiento actual de `OP_STR_EXTRAER_ANTES_REG`).

Herramienta y rutas: ver [docs/EJECUCION.md](../../docs/EJECUCION.md).

---

## `r_p31_smoke.jasb`

### Objetivo global

Un único programa **smoke** que recorre las tres familias de builtins del ítem P3·31 y comprueba que los resultados impresos y la longitud calculada coinciden con lo documentado aquí.

### Comportamiento por bloque (orden de ejecución)

1. **`texto t1 = extraer_subtexto("abcdef", 2, 3)`**  
   - **Significado:** subcadena que empieza en el índice **2** (tercer carácter, `'c'`) y tiene **longitud 3**.  
   - **Cadena esperada:** `cde`.  
   - **`imprimir t1`:** imprime esa línea.  
   - **`imprimir ""`:** línea vacía (solo salto de línea).

2. **`texto t2 = extraer_subtexto("abcdef", 3)`**  
   - **Forma de dos argumentos:** desde el índice **3** (`'d'`) **hasta el final** del texto (la longitud se completa en compilación/emisión para abarcar el resto).  
   - **Cadena esperada:** `def`.  
   - **`imprimir t2`:** línea `def`.  
   - **`imprimir ""`:** línea vacía.

3. **`texto t3 = extraer_antes_de("uno,dos", ",")`**  
   - **Significado:** substring **antes** de la **primera** aparición del patrón `","` en la frase.  
   - **Cadena esperada:** `uno`.  
   - **Impresiones:** `uno`, luego línea vacía.

4. **`texto t4 = extraer_despues_de("clave:valor", ":")`**  
   - **Significado:** texto **después** de la primera aparición de `":"`. La implementación en VM puede **saltar espacios en blanco iniciales** tras el patrón; aquí no hay espacio entre `:` y `v`, así que el resultado es literalmente `valor`.  
   - **`imprimir t4`:** línea `valor`.  
   - **`imprimir ""`:** línea vacía.

5. **`imprimir longitud_texto(t4)`**  
   - Cuenta caracteres de `valor`: **5**.  
   - Debe imprimirse la línea con el entero `5` (formato habitual de impresión de enteros en consola).  
   - **`imprimir ""`:** línea vacía final.

### Salida estándar esperada (orden exacto de líneas)

| Orden | Contenido de la línea |
|------:|------------------------|
| 1 | `cde` |
| 2 | *(vacío)* |
| 3 | `def` |
| 4 | *(vacío)* |
| 5 | `uno` |
| 6 | *(vacío)* |
| 7 | `valor` |
| 8 | *(vacío)* |
| 9 | `5` |
| 10 | *(vacío)* |

### Notas para mantenedores

- Los nombres de variables son `t1`…`t4` (no `a`…`d`) porque **`a` es palabra reservada** en Jasboot y el análisis rechaza ese identificador como variable.  
- Si en el futuro cambia el criterio de `extraer_despues_de` respecto a espacios tras el patrón, revisar el literal `"clave:valor"` y la longitud esperada en el último `imprimir`.
