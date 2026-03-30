# Convenciones de la suite de tests

## Ejes E / R / S

En muchas baterías, los archivos se agrupan por **objetivo**:

| Carpeta | Significado |
|---------|-------------|
| **E/** | **Errores** y límites: entradas inválidas, división por cero, aridad incorrecta, sintaxis rechazada, recursos (archivo ausente, índice fuera de rango), etc. Los `.jasb` suelen ir acompañados de `NOTAS_E.md`. |
| **R/** | **Rendimiento** y casos **válidos** más exigentes: bucles grandes, muchas cadenas, operaciones repetidas, escenarios correctos que estresan una construcción concreta. Notas en `NOTAS_R.md` cuando existen. |
| **S/** | **Estrés** e **integración**: presión de pila, muchas llamadas, listas/mapas grandes, escenarios que combinan varias características. `NOTAS_S.md` documenta salidas esperadas o cómo recalibrar si cambia la VM. |

El contenido recomendado de cada `NOTAS_*.md` (un bloque por archivo de prueba, tablas de salida, etc.) está descrito en [GUIA_NOTAS_E_R_S.md](GUIA_NOTAS_E_R_S.md).

No todas las carpetas tienen las tres ramas; algunas solo tienen `R/` o mezclan criterios en el `README.md` local.

## Prioridades P0, P1, P2, …

- **P0** — Núcleo mínimo: `principal`, `imprimir`, enteros, aritmética, comparaciones, condicionales, bucles, texto básico, E/S inmediata.
- **P1** — Funciones, flechas/`macro`, `llamar`, módulos `usar`/`enviar`, flotantes, conversiones, caracter, entrada/salida avanzada, `seleccionar`/`intentar`, etc.
- **P2** — `registro`, vectores, matrices, trigonometría, bits/unsigned, operadores compuestos, listas, mapas.
- **P3** — Cadenas y utilidades de texto (`concatenar`, `longitud`/`dividir`, `extraer_*`, etc.); ejemplos con NOTAS detalladas: [P3_30_cadenas_utilidades](../P3_30_cadenas_utilidades/README.md), [P3_31_extraer_subtexto_y_alrededor](../P3_31_extraer_subtexto_y_alrededor/README.md).

Los nombres de carpeta (`P0_03_entero_...`, `P1_12_funciones_flecha`, …) siguen el **orden pedagógico** del catálogo interno del equipo (no publicado en GitHub). La documentación pública del lenguaje está en **[JASBOOTSTUDIO](https://github.com/JASBOOTSTUDIOS/JASBOOTSTUDIO)**.

## Prefijos de archivo

- **`e_`**, **`e_cu_`**, **`e_ej_`**: casos de error esperado (compilación o ejecución según el README).
- **`r_`**, **`r_cu_`**: casos válidos (“correctos”) para regresión o rendimiento.
- **`s_estres_`**: estrés o integración.

Los nombres exactos varían entre baterías; la autoridad es el `README.md` de cada carpeta.

## Carpetas especiales

- **`estres/`** — Escenarios grandes (CPU, cadenas de `usar`, demos tipo juego, madurez del lenguaje).
- **`P0_estres_produccion_P01_P09_integracion/`** — Integración P0·1–P0·9 con foco en estrés de “producción”.
- **`P0_P14_cascada_funcional/`** — Cascada entre módulos (relacionada con P0/P1_14).
- **`S_estres_vital_analytics/`** — Suite de ejemplo tipo analítica (varios `.jasb` coordinados).

## Coherencia con otros repos

| Recurso | Dónde |
|---------|--------|
| Compilador y VM | [sdk-dependiente](https://github.com/JASBOOTSTUDIOS/sdk-dependiente) |
| Documentación del lenguaje | [JASBOOTSTUDIO](https://github.com/JASBOOTSTUDIOS/JASBOOTSTUDIO) |
| Esta suite | [tests](https://github.com/JASBOOTSTUDIOS/tests) |
