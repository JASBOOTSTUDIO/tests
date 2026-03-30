# P3_30 — Notas S (estrés)

Presión sobre **caché/heap de cadenas** y sobre la **tokenización** (`dividir_texto`) al construir una cadena muy larga con muchos delimitadores y luego partirla en lista.

---

## `s_estres_p30_concat_dividir.jasb`

### Objetivo

- Construir una cadena cuyo contenido sea esencialmente **3001 tokens** `a` separados por comas (patrón `a,a,a,…`).
- Llamar a `dividir_texto(s, ",")` y comprobar que el **tamaño de la lista** sea **3001**, señal de que la VM y el runtime aguantan el volumen sin fallar de forma silenciosa incorrecta (tamaño distinto).

### Fase 1 — Crecimiento de la cadena

- Inicio: `texto s = "a"`.
- Bucle `i` de **0** a **2999** (2999 iteraciones con condición `i < 3000`): en cada vuelta `s = concatenar(s, ",a")` y se incrementa `i` con `i += 1` según el fuente.
- Tras el bucle: la cadena es `"a" + ",a" * 3000` en sentido semántico, es decir **1** carácter inicial **`a`** más **3000** repeticiones de **`,a'`** (coma + `a`), lo que da **3001** letras `a` si se cuentan solo las `a`, y **3000** comas; la división por `","` produce **3001** campos (incluyendo el primer `a` antes de la primera coma).

### Fase 2 — División y comprobación

- `lista L = dividir_texto(s, ",")` — asignación a lista de los trozos entre comas.
- `imprimir mem_lista_tamano(L)` — debe imprimir el entero **3001**.
- `imprimir ""` — línea vacía final (patrón habitual en baterías).

### Salida estándar esperada

| Orden | Contenido |
|------:|-----------|
| 1 | `3001` |
| 2 | *(vacío)* |

### Tiempo y recursos

- Puede tardar **varios segundos** según CPU; es normal para **S**.

### Mantenimiento

- Si cambia el número de iteraciones del bucle (`3000`), el valor impreso debe ser **iteraciones + 1** para este patrón (`"a"` inicial más cada `",a"` que añade una nueva `a` tokenizable).
- Comando de ejemplo (ajustar rutas):

```text
bin\jb.cmd tests\P3_30_cadenas_utilidades\S\s_estres_p30_concat_dividir.jasb
```

Equivale a compilar el `.jasb` a `.jbo` y ejecutar con la VM del SDK.
