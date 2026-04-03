# Casos R de P3_41

## `r_p41_reforzar_penalizar_basico.jasb`

- Abre memoria persistente aislada.
- Crea una arista `alpha -> beta` con `mem_asociar` y peso en variable `flotante`.
- Imprime la fuerza con `imprimir_flotante mem_obtener_fuerza("alpha", "beta")` (directo, sin asignar a `flotante` intermedio).
- Aplica `reforzar("alpha", 20)` y vuelve a imprimir la fuerza (debe subir).
- Aplica `penalizar("alpha", 10)` y vuelve a imprimir la fuerza (debe bajar respecto al valor tras refuerzo).
- Tres valores y líneas vacías de separación.

Salida de referencia (VM trace, una corrida): `1.4000`, `1.0000`, `0.9000`. El primer número depende de cómo quede la arista tras `mem_asociar` con `peso_ini`; lo estable es que el segundo valor refleja el tope `1.0` tras aplicar `reforzar` con magnitud suficiente, y el tercero baja tras `penalizar`.
