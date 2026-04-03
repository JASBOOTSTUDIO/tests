# P4_54 — casos **R** (regresión, camino feliz)

Programas válidos: `jbc` genera `.jbo` y la VM termina con código 0.

**Importante:** ejecutar la VM con **directorio de trabajo** `tests/P4_54_archivos_sistema/R` para que las rutas relativas (`p54_r_*.txt`, etc.) coincidan con los archivos creados por el propio programa.

| Archivo | Salida esperada (resumen) |
|---------|---------------------------|
| `r_p54_smoke_lineas_existe.jasb` | Varias líneas: longitudes, `existe_archivo` 1/0, comprobaciones por `contiene_texto`. |
| `r_p54_fs_alias_y_bytes.jasb` | `fs_abrir` / `fs_escribir` / `fs_leer_linea` / `fs_cerrar`; luego bytes 65, 0, 255 en tres líneas. |
| `r_p54_listar_glob.jasb` | Crea dos archivos `p54_r_gl_*.txt`, lista con patrón; imprime `2` y dos veces `1` (contiene cada nombre). |
| `r_p54_ruta_inexistente.jasb` | `existe_archivo` → 0; `longitud` del resultado de `fs_leer_texto` sobre archivo ausente → 0. |
| `r_p54_rutas_subcarpeta.jasb` | Crea la carpeta `p54_r_sub_<timestamp>/` con `sistema_ejecutar("cmd /c md …")` (Windows), escribe **10** archivos con rutas `sub/fN.txt`, `listar_archivos("sub/f*.txt")` (el listado devuelve solo **nombres base**), `fs_leer_texto`, `existe_archivo` en ruta anidada vs fantasma. Salida: `10`, `1`, `1`, `1`, `0`, `1`. **Unix:** adaptar el comando a `mkdir -p` o crear el directorio a mano. |

Tras ejecutar **R/** pueden quedar archivos `p54_r_*` y carpetas `p54_r_sub_*`; pueden eliminarse a mano.
</think>


<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>
Read
