# P2_20_clase_extiende_polimorfismo — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas o reglas del lenguaje rechazadas. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0).

Criterio alineado con [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo.

---

## `e_cu_p20b_sin_fin_clase.jasb`

- **Qué se prueba:** clase sin `fin_clase` antes del `principal`.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0**.
- **Fuente:** [`e_cu_p20b_sin_fin_clase.jasb`](./e_cu_p20b_sin_fin_clase.jasb).

---

## `e_cu_p20b_fin_registro_cierra_clase.jasb`

- **Qué se prueba:** cierre incorrecto: `fin_registro` donde corresponde `fin_clase`.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0**.
- **Fuente:** [`e_cu_p20b_fin_registro_cierra_clase.jasb`](./e_cu_p20b_fin_registro_cierra_clase.jasb).

---

## `e_cu_p20b_fin_clase_cierra_registro.jasb`

- **Qué se prueba:** cierre incorrecto: `fin_clase` donde corresponde `fin_registro`.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0**.
- **Fuente:** [`e_cu_p20b_fin_clase_cierra_registro.jasb`](./e_cu_p20b_fin_clase_cierra_registro.jasb).

---

## `e_cu_p20b_extiende_base_inexistente.jasb`

- **Qué se prueba:** `extiende` referencia un tipo no declarado.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** (registro de struct / `resolve_program`).
- **Fuente:** [`e_cu_p20b_extiende_base_inexistente.jasb`](./e_cu_p20b_extiende_base_inexistente.jasb).

---

## `e_cu_p20b_extiende_base_despues.jasb`

- **Qué se prueba:** tipo derivado antes que la base en el archivo.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0**.
- **Fuente:** [`e_cu_p20b_extiende_base_despues.jasb`](./e_cu_p20b_extiende_base_despues.jasb).

---

## `e_cu_p20b_campo_colision_con_base.jasb`

- **Qué se prueba:** campo en la clase derivada con el mismo nombre que uno heredado.
- **Resultado esperado:** `jbc` con **código de salida ≠ 0**.
- **Fuente:** [`e_cu_p20b_campo_colision_con_base.jasb`](./e_cu_p20b_campo_colision_con_base.jasb).

---

## `e_cu_p20b_funcion_anidada_en_clase.jasb`

- **Qué se prueba:** bloque `funcion … fin_funcion` dentro del cuerpo de `clase` (no permitido; usar campo `funcion nombre`).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** (parser o recuperación).
- **Fuente:** [`e_cu_p20b_funcion_anidada_en_clase.jasb`](./e_cu_p20b_funcion_anidada_en_clase.jasb).
