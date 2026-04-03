# Casos S de P3_43

## `s_p43_consolidar_en_bucle.jasb`

- Abre memoria con capacidad algo mayor.
- Crea dos aristas desde `hilo`.
- Ejecuta 10 iteraciones; en cada una llama `consolidar_memoria()`, `dormir()` y `consolidar()` (30 pasadas efectivas de la operación de sueño).
- Imprime las fuerzas finales de ambas aristas y cierra.

Objetivo: estrés de ciclo de vida y ausencia de fugas o corrupción aparente tras muchas consolidaciones.

Salida de referencia (una corrida, `jasboot-ir-vm.exe` desde `S/`, abril 2026): dos líneas `0.9300` (fuerzas iguales en las dos aristas). Si cambia el core JMN, actualizar esta nota.
