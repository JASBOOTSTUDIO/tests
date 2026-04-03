# `madurez_p0_p34` — integración multiarchivo hasta P3_34

Suite de estrés **multiarchivo** enfocada en verificar que el lenguaje siga maduro desde **P0_01** hasta **P3_34** combinando:

- `usar todas`, `usar todo`, `usar { ... }`, `activar_modulo`
- funciones, macros, `seleccionar`, `intentar`, `romper`, `continuar`
- `registro`, listas, mapas, bits, `mat4`/`vec4`
- cadenas, `contiene_texto`, `extraer_subtexto`
- **JSON nativo**
- **sentencias AST** `copiar_texto(expr) en destino` y `ultima_palabra(expr) en destino`

## Ejecución

Desde esta carpeta:

```powershell
Set-Location tests\estres\madurez_p0_p34
& ..\..\..\sdk-dependiente\jas-compiler-c\bin\jbc.exe madurez_p0_p34_main.jasb -e
```

## Salida esperada

Con la configuración actual, imprime:

1. `593989`
2. Línea vacía
3. `120`
4. Línea vacía
5. `2897`
6. Línea vacía
7. `12`
8. Línea vacía
9. `ok`

## Estructura

- `libs/m00_seed.jasb`: constantes base
- `libs/m01_core.jasb`: mezcla numérica, bits, listas y mapas
- `libs/m02_texto_json.jasb`: texto + JSON nativo
- `libs/m03_ast_texto.jasb`: `copiar_texto` y `ultima_palabra` como sentencias AST
- `libs/m04_gpu_cpu.jasb`: carga `mat4`/`vec4`
- `libs/m05_wrap.jasb`: integración nominal entre módulos
- `madurez_p0_p34_main.jasb`: orquestación principal
