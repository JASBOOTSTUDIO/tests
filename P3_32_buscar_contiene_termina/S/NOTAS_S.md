# P3_32 — Notas S (estrés)

Todos los programas construyen la misma cadena base **`s`**: `texto s = "x"` y **800** veces `s = concatenar(s, "ab")` → `longitud_texto(s) = 1601`. Así la VM trabaja con una cuerda larga en **caché** sin volcarla por consola.

Cada `.jasb` imprime: longitud, línea vacía, acumulador `acc`, línea vacía.

| Archivo | APIs ejercitadas | Iteraciones / lógica | `acc` esperado |
|---------|------------------|----------------------|----------------|
| `s_estres_p32_contiene_termina_bucle.jasb` | `contiene_texto` + `termina_con` | 6000 vueltas, +1+1 cada una | **12000** |
| `s_estres_p32_contiene_texto_solo.jasb` | solo `contiene_texto` | 15000× `contiene_texto(s,"ab")` | **15000** |
| `s_estres_p32_buscar_en_texto_solo.jasb` | solo `buscar_en_texto` | 15000× `buscar_en_texto(s,"ab")` | **15000** |
| `s_estres_p32_termina_con_solo.jasb` | solo `termina_con` | 18000× `termina_con(s,"b")` | **18000** |
| `s_estres_p32_buscar_y_contiene_alterno.jasb` | `contiene_texto` / `buscar_en_texto` | 8000 vueltas; par → contiene, impar → buscar; patrón `"ab"` | **8000** |
| `s_estres_p32_contiene_acierto_fallo.jasb` | `contiene_texto` | 20000 vueltas; par `"ab"` (1), impar `"~~~"` (0) | **10000** |
| `s_estres_p32_triple_por_vuelta.jasb` | las tres | 5000 vueltas; cada una: contiene + buscar + termina | **15000** |
| `s_estres_p32_termina_verdadero_falso.jasb` | `termina_con` | 16000 vueltas; par `"b"` (1), impar `"z"` (0) | **8000** |

### Objetivo por fichero

- **Solo contiene / solo buscar:** máximo de llamadas a `OP_MEM_CONTIENE_TEXTO_REG` por programa (nombre distinto en fuente).
- **Solo termina:** máximo de `OP_MEM_TERMINA_CON_REG` sin mezclar strstr.
- **Alterno buscar/contiene:** asegura que el compilador emite ambas rutas de llamada en el mismo binario.
- **Acierto/fallo contiene:** mezcla aciertos y fallos de `strstr` (caché + rama falsa).
- **Triple por vuelta:** en cada iteración se ejecutan las tres instrucciones de la batería.
- **Verdadero/falso termina:** sufijo que coincide con el final de `s` y sufijo que no.

### Salida estándar común

| Orden | Contenido |
|------:|-----------|
| 1 | `1601` |
| 2 | *(vacío)* |
| 3 | *(ver tabla `acc`)* |
| 4 | *(vacío)* |

### Tiempo y mantenimiento

- Subir mucho **800** en el bucle de `concatenar` encarece el programa de forma **cuadrática** en la longitud final; para más presión sobre las tres APIs, suele bastar subir solo los contadores del **segundo** bucle.
- Si cambia la construcción de `s`, recalcular longitud y los valores de `acc` y actualizar esta tabla y los comentarios de cabecera de cada `.jasb`.
