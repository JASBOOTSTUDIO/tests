# P2_20_clase_extiende_polimorfismo — Notas R (regresión / válidos)

Casos **R**: programas válidos; deben **compilar** con `jbc` y **ejecutar** con la VM.

Criterio alineado con [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `r_cu_p20b_clase_basica.jasb`

- **Qué se prueba:** `clase` sin `extiende`; acceso a miembros e impresión con `${c}`.
- **Salida esperada:** `5`, línea en blanco, bloque `{ contador: 5 }`, línea en blanco (ver comentarios en el `.jasb`).
- **Fuente:** [`r_cu_p20b_clase_basica.jasb`](./r_cu_p20b_clase_basica.jasb).

---

## `r_cu_p20b_herencia_multinivel.jasb`

- **Qué se prueba:** cadena `extiende` de dos niveles; lectura de campos `na`, `nb`, `nc`.
- **Salida esperada:** `6` y `3`.
- **Fuente:** [`r_cu_p20b_herencia_multinivel.jasb`](./r_cu_p20b_herencia_multinivel.jasb).

---

## `r_cu_p20b_registro_extiende.jasb`

- **Qué se prueba:** `registro … extiende` (mismo mecanismo que `clase`).
- **Salida esperada:** `10` (2+3+5).
- **Fuente:** [`r_cu_p20b_registro_extiende.jasb`](./r_cu_p20b_registro_extiende.jasb).

---

## `r_cu_p20b_campo_funcion_indirecta.jasb`

- **Qué se prueba:** campo `funcion`, asignación vía variable `funcion` intermedia (`ref_triplica = triplica`), llamada `inst.ejecutar(100)`.
- **Salida esperada:** `300` y `7`.
- **Nota:** no asignar directamente `campo = nombre_funcion_global` si el compilador exige contexto `funcion` (usar variable `funcion` como puente).
- **Fuente:** [`r_cu_p20b_campo_funcion_indirecta.jasb`](./r_cu_p20b_campo_funcion_indirecta.jasb).
