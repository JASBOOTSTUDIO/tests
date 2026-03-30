<p align="center">
  <img src="assets/jasboot-icon.png" alt="Jasboot — logo del lenguaje" width="140" height="140">
</p>

# tests — Suite Jasboot

Repositorio de **fuentes de prueba** del lenguaje **Jasboot** (`.jasb`) y su **documentación** (`.md`). Aquí se agrupan regresiones, casos de error, rendimiento y estrés que validan el compilador **jbc** y la máquina virtual **jasboot-ir-vm**.

🔗 **[Documentación del lenguaje](https://github.com/JASBOOTSTUDIOS/JASBOOTSTUDIO)** · **[SDK (compilador + VM)](https://github.com/JASBOOTSTUDIOS/sdk-dependiente)**

---

## Qué hay en este repo

| Tipo | Política |
|------|----------|
| **`.jasb`** | Programas de prueba: correctos, erróneos o de carga. |
| **`.md`** | README por batería, notas E/R/S, guías del repo (`docs/`). |
| **`assets/jasboot-icon.png`** | Logo del lenguaje (única imagen versionada; mismo archivo que en el SDK). |
| **Otros** | **No** se versionan: `.jbo`, `.exe`, scripts `.ps1`/`.cmd`, volcados `.txt`, logs, etc. (ver [`.gitignore`](.gitignore)). |

Así el historial se mantiene **ligero** y alineado con la regla: *solo lo necesario para describir y ejecutar las pruebas desde fuente*.

---

## Cómo se organizan las pruebas

1. **Prioridades P0 → P3** — De lo más básico (`principal`, `imprimir`, enteros) hasta registros, vectores, matrices, listas, mapas y utilidades de texto (p. ej. [P3_30_cadenas_utilidades](P3_30_cadenas_utilidades/README.md)).  
2. **Carpetas E / R / S** — Muchas baterías separan **errores**, casos **válidos exigentes** y **estrés**. Detalle en [docs/CONVENTIONES.md](docs/CONVENTIONES.md).  
3. **`estres/` y `S_*`** — Escenarios grandes, demos y cargas de CPU o de módulos.  
4. **Índice completo** — Tabla de todas las carpetas: [docs/INDICE_BATERIAS.md](docs/INDICE_BATERIAS.md).

El **orden maestro** de construcciones del lenguaje (catálogo interno con ítems P0·1, P1·12, P2·29, …) no se publica en GitHub; la visión pública del proyecto está en [JASBOOTSTUDIO](https://github.com/JASBOOTSTUDIOS/JASBOOTSTUDIO). Este repo es la **evidencia ejecutable** asociada a ese trabajo.

---

## Cómo ejecutar

Resumen en [docs/EJECUCION.md](docs/EJECUCION.md). En la práctica necesitas:

1. Clonar y compilar **[sdk-dependiente](https://github.com/JASBOOTSTUDIOS/sdk-dependiente)**.  
2. Invocar `jbc` sobre un `.jasb` y `jasboot-ir-vm` sobre el `.jbo` generado (o `jbc -e` si tu entorno lo expone así).

Los README locales suelen mostrar ejemplos con rutas tipo `tests\P1_12_...` o `bin\jb.cmd`: adáptalos si clonaste **solo** este repositorio (sin la raíz `jasboot` completa).

---

## Guías destacadas por tema

| Tema | Dónde empezar |
|------|----------------|
| Funciones flecha y `macro` | [P1_12_funciones_flecha/README.md](P1_12_funciones_flecha/README.md) + [guía pública](https://github.com/JASBOOTSTUDIOS/JASBOOTSTUDIO/blob/main/docs/proyecto/guia-flechas-y-macro.md) |
| Módulos `usar` / `enviar` | [P1_14_usar_modulos/README.md](P1_14_usar_modulos/README.md) |
| `intentar` / `atrapar` / `seleccionar` | [P1_19_seleccionar_intentar_lanzar/README.md](P1_19_seleccionar_intentar_lanzar/README.md) |
| Registros y miembros | [P2_20_registro/README.md](P2_20_registro/README.md) |
| Vectores y matrices | [P2_21_vectores](P2_21_vectores/), [P2_22_mat4](P2_22_mat4/), [P2_23_mat3](P2_23_mat3/) |
| Listas y mapas | [P2_27_listas_tipo_y_crear](P2_27_listas_tipo_y_crear/), [P2_28_listas_obtener_agregar](P2_28_listas_obtener_agregar/), [P2_29_mapa_crear_poner_obtener](P2_29_mapa_crear_poner_obtener/) |
| Entrada por consola | [P1_18_ingresar_texto/README.md](P1_18_ingresar_texto/README.md) |

---

## Documentación del propio repositorio

- [docs/README.md](docs/README.md) — Índice de guías.  
- [docs/CONVENTIONES.md](docs/CONVENTIONES.md) — E/R/S y nombres.  
- [docs/EJECUCION.md](docs/EJECUCION.md) — Toolchain.  
- [docs/INDICE_BATERIAS.md](docs/INDICE_BATERIAS.md) — Listado de carpetas.

---

## Mantenimiento

- Al añadir una batería nueva: incluye `README.md` en la carpeta, actualiza [docs/INDICE_BATERIAS.md](docs/INDICE_BATERIAS.md) y verifica que no se cuelen archivos ignorados (`git status`).  
- Para sincronizar desde el monorepo Jasboot: copiar solo `*.jasb` y `*.md` desde `tests/` siguiendo la misma estructura de carpetas.

---

*Suite alineada con el toolchain **jbc** + **jasboot-ir-vm** publicado en [sdk-dependiente](https://github.com/JASBOOTSTUDIOS/sdk-dependiente).*
