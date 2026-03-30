# P3_31 — Notas S (estrés)

Los programas en **S/** buscan presión sobre el **heap / caché de cadenas** de la VM: una cadena base grande construida por concatenación repetida y muchas llamadas a `extraer_subtexto` que generan textos intermedios sin necesidad de modificar la cadena base entre iteraciones.

---

## `s_estres_p31_extraer_bucle.jasb`

### Objetivo

- Comprobar que el runtime **aguanta** miles de operaciones `extraer_subtexto` sobre una cadena almacenada en la caché (típicamente varios miles de caracteres), sin abortar la VM ni corromper la cadena original conservada en `s`.
- Dar una señal numérica **determinista** al final (`longitud_texto(s)`) para detectar regresiones si algo recortara o sustituyera `s` por error.

### Fase 1 — Construcción de la cadena larga

- **Estado inicial:** `texto s = "x"` (longitud 1).  
- **Bucle:** `mientras i < 2500` con `i` desde 0: en cada iteración `s = concatenar(s, "ab")` e incremento de `i`.  
- **Resultado:** tras 2500 concatenaciones, `s` tiene longitud **1 + 2×2500 = 5001** (un carácter inicial `'x'` más 2500 pares `'a''b'`).  
- **Importancia:** la cadena supera el tamaño de muchos buffers cortos; fuerza rutas de hash/caché y copias internas al extraer subcadenas.

### Fase 2 — Bucle de estrés con `extraer_subtexto`

- **Variables:** `texto tmp = ""`, contador `j` en 0.  
- **Bucle:** `mientras j < 3000`:  
  - `tmp = extraer_subtexto(s, 0, 120)`  
  - **Significado en cada iteración:** se toman los primeros **120** caracteres de `s` (desde índice 0). El resultado se guarda solo en `tmp`; **`s` no se reasigna**, de modo que la cadena base conserva longitud 5001 durante todo el bucle.  
  - Incremento de `j`.  
- **Efecto sobre el sistema:** hasta 3000 cadenas nuevas (o reutilizaciones de ids en caché según la VM) de longitud acotada a 120 caracteres; prueba presión de alloc/caché sin cambiar el contrato de `s`.

### Fase 3 — Comprobación e impresión

- **`imprimir longitud_texto(s)`:** debe mostrar **5001** si `s` no se ha alterado.  
- **`imprimir ""`:** línea vacía a continuación (mismo patrón que otras baterías).  
- **No** se hace `imprimir s`: volcar megabytes por consola (y depuradores que envuelven la VM) no aporta a la prueba y puede tardar minutos.

### Salida estándar esperada

| Orden | Contenido |
|------:|-----------|
| 1 | `5001` |
| 2 | *(vacío)* |

### Tiempo y entorno

- Con `N_CONCAT = 2500` y `N_EXTRACT = 3000` suele acabar en **pocos segundos**. Subir mucho `N_CONCAT` o `N_EXTRACT` dispara el tiempo sobre todo por **`concatenar`** (cada paso copia toda la cadena creciente: coste total cuadrático en la longitud final).

### Posibles falsos positivos en mantenimiento

- Si optimización o cambio en `concatenar` alterara la longitud final de `s`, el número dejaría de ser 5001: actualizar este documento y el comentario del propio `.jasb`.  
- Si `extraer_subtexto` con longitud 120 sobre una cadena corta truncara distinto (p. ej. error de índices), `tmp` podría seguir siendo válido pero habría que revisar la VM; `s` igual debería mantener 5001.
