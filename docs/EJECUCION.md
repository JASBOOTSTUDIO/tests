# Cómo ejecutar las pruebas

Este repositorio contiene **solo fuentes** (`.jasb`) y **documentación** (`.md`). Los binarios (`.jbo`, `.exe`) se generan en tu máquina y **no** deben subirse a Git.

## Requisitos

1. Clonar y compilar el toolchain desde **[sdk-dependiente](https://github.com/JASBOOTSTUDIOS/sdk-dependiente)** (`jbc`, `jasboot-ir-vm`, `jasboot-jmn-core`).
2. Tener `jbc` y `jasboot-ir-vm` en el `PATH`, o invocar las rutas completas a los ejecutables.

## Comandos típicos

Desde la raíz del **monorepo** donde tengas `tests/` y `bin/` (o equivalente):

```text
jbc ruta/al/archivo.jasb -o salida.jbo
jasboot-ir-vm salida.jbo
```

Compilar y ejecutar en un paso (si tu árbol lo ofrece):

```text
jbc archivo.jasb -e
```

Muchos README de las baterías citan `bin\jbc.cmd`, `bin\jb.cmd` o rutas `tests\...`: son convenciones del **workspace Jasboot** completo. Si trabajas solo con este repo clonado aparte, ajusta las rutas para que apunten a tu instalación de `jbc` y a los `.jasb` dentro de `tests/`.

## Entrada estándar

Varios casos en **P1_18_ingresar_texto** y similares necesitan **stdin** (redirección desde archivo o tubería). Lee el `README.md` de esa carpeta para el protocolo exacto (`--continuo`, líneas de prueba, etc.).

## Limpieza

Tras probar, puedes borrar localmente los `.jbo` generados; el `.gitignore` del repo evita que se suban por error.
