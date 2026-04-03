# P2_20_clase_extiende_polimorfismo — Notas S (estrés)

Casos **S**: presión de **llamadas indirectas** a través de un campo `funcion` en instancia (pila `LLAMAR`).

Criterio alineado con [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md).

---

## `s_estres_p20b_llamadas_campo_funcion.jasb`

- **Qué se prueba:** bucle 3000× con `acc = w.paso(acc)` donde `w.paso` almacena `inc`.
- **Salida esperada:** `3000`.
- **Fuente:** [`s_estres_p20b_llamadas_campo_funcion.jasb`](./s_estres_p20b_llamadas_campo_funcion.jasb).
