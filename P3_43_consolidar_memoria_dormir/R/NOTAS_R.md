# Casos R de P3_43

## `r_p43_tres_alias_consolidar.jasb`

- Abre memoria aislada bajo `tests/salidas/r_consolidar/`.
- Crea dos aristas desde `origen` con el mismo peso inicial en variable `flotante`.
- Imprime etiquetas de texto y fuerzas con `imprimir_flotante mem_obtener_fuerza(...)` directo.
- Aplica en orden `consolidar_memoria()`, `dormir()` y `consolidar()`; tras cada paso vuelve a imprimir las dos fuerzas.
- Cierra la memoria.

Los valores exactos dependen del algoritmo JMN (decaimiento 5 %, umbral 0,01 y refuerzo 5 % a supervivientes en la implementación actual). Lo estable es que el programa compila y termina sin error y que las fuerzas bajan ligeramente en cada bloque con los tres alias (misma arista inicial para ambos destinos).

Salida de referencia (una corrida, `jasboot-ir-vm.exe` desde `R/`, abril 2026):

```
antes
0.7200
0.7200
tras_consolidar_memoria
0.7182
0.7182
tras_dormir
0.7164
0.7164
tras_consolidar
0.7146
0.7146
```
