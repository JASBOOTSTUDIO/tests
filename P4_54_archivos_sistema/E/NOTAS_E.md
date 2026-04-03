# P4_54 — casos **E** (errores de compilación)

Los `e_cu_p54_*.jasb` deben **fallar al compilar** con `jbc` (código de salida ≠ 0): la llamada incorporada **no coincide con ninguna firma** admitida (en la práctica, faltan argumentos obligatorios).

Comando de referencia:

```bat
sdk-dependiente\jas-compiler-c\bin\jbc.exe tests\P4_54_archivos_sistema\E\<archivo>.jasb -o %TEMP%\t.jbo
```

| Archivo | Qué invalida | Resultado esperado |
|---------|----------------|---------------------|
| `e_cu_p54_abrir_archivo_sin_args.jasb` | `abrir_archivo()` | `jbc` ≠ 0, mensaje semántico (0 argumentos). |
| `e_cu_p54_existe_archivo_sin_args.jasb` | `existe_archivo()` | Igual. |
| `e_cu_p54_listar_archivos_sin_args.jasb` | `listar_archivos()` | Igual. |
| `e_cu_p54_fs_listar_sin_args.jasb` | `fs_listar()` (alias) | Igual. |
| `e_cu_p54_fs_leer_texto_sin_args.jasb` | `fs_leer_texto()` | Igual. |
| `e_cu_p54_escribir_archivo_sin_args.jasb` | `escribir_archivo()` | Igual. |
| `e_cu_p54_fs_escribir_byte_sin_args.jasb` | `fs_escribir_byte()` | Igual. |

## Permisos, rutas host y disco lleno

- **Permisos** (solo lectura, directorio sin listar, etc.): dependen del sistema y del usuario; no hay assertions portables en estos `.jasb`. Probar manualmente o en CI con fixtures y cuentas dedicadas.
- **Discos llenos:** no se automatiza aquí.
- **Argumentos de más:** algunas APIs pueden aceptar en compilación más argumentos de los necesarios y el compilador **ignora** los sobrantes; no se declara error **E** por “sobran N” salvo que el front-end lo rechace explícitamente.
