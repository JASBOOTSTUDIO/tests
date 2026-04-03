# `ultra_p0_p34` — estrés cruzado del toolchain

Suite multiarchivo pensada para presionar el toolchain completo desde **P0_01** hasta **P3_34** combinando:

- cadena de imports en varios niveles
- `usar todas`, `usar { ... }`, `usar todo`, `activar_modulo`
- listas, mapas, bits, texto, JSON
- sentencias AST `copiar_texto(... ) en destino` y `ultima_palabra(... ) en destino`
- `intentar` / `lanzar` / `atrapar`

## Ejecución

Desde esta carpeta:

```powershell
Set-Location tests\estres\ultra_p0_p34
& ..\..\..\sdk-dependiente\jas-compiler-c\bin\jbc.exe ultra_main.jasb -e
```

## Salida esperada

1. `61628`
2. Línea vacía
3. `3200`
4. Línea vacía
5. `120`
6. Línea vacía
7. `ok`
