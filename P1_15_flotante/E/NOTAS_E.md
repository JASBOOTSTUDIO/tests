# P1_15_flotante — Notas E (errores / límites)

Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.


Este documento lista **cada** `.jasb` de la carpeta con el mismo criterio que [GUIA_NOTAS_E_R_S.md](../../docs/GUIA_NOTAS_E_R_S.md): una sección por archivo, comportamiento esperado y enlace al fuente.

---

## `e_modulo_flotante.jasb`
- **Convención de nombre:** Prefijo **`e_`**: error esperado.
- **Comentarios de cabecera en el `.jasb`:**
  - Debe FALLAR al compilar: el operador % no esta definido para flotantes.
  - Mensaje esperado (o similar): Error: operador '%' no aplicable a flotante
  - 
  - Si en cambio compila y al ejecutar imprime 1.0000, el compilador aplico modulo ENTERO
  - (1 % 2 == 1) y guardo el resultado como flotante: eso NO es el comportamiento deseado.
  - Solucion: usar jas-compiler-c\bin\jbc.exe o desde la raiz del boot: bin\jbc.cmd / bin\jbc.bat
  - (no confiar en bin\jbc.exe si sigue siendo un exe viejo bloqueado al enlazar).
  - Build: sdk-dependiente/jas-compiler-c/build.bat
  - - Compilador actual: sdk-dependiente/jas-compiler-c/bin/jbc.exe
  - - bin/jbc.exe en la raiz es un launcher que reenvia al anterior (tras build).
  - Si bin/jbc.exe no se pudo actualizar (archivo en uso), build.bat genera bin/jbc_next.exe:
  - cerrar procesos que usen jbc.exe, renombrar jbc_next.exe -> jbc.exe, o invocar jbc_next.exe.
- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).
- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.
- **Fuente:** [`e_modulo_flotante.jasb`](./e_modulo_flotante.jasb).
