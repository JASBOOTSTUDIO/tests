#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Regenera NOTAS_E.md, NOTAS_R.md y NOTAS_S.md por batería a partir de cada .jasb.
Convención: sección por archivo, comentarios # iniciales, resultado esperado por prefijo (e_/r_/s_).
Ejecutar desde cualquier cwd:  python tests/scripts/gen_notas_ers.py
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

TESTS_ROOT = Path(__file__).resolve().parents[1]

BATTERY_PREFIXES = (
    "P0_",
    "P1_",
    "P2_",
    "P3_",
    "P4_",
    "P0_estres",
    "P0_P14",
    "S_estres",
)


def is_battery_dir(name: str) -> bool:
    return any(name.startswith(p) for p in BATTERY_PREFIXES)


def read_header_comments(path: Path) -> list[str]:
    out: list[str] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return out
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            out.append(stripped[1:].strip())
        elif stripped == "":
            if out:
                break
        else:
            break
    return out


# Baterías con NOTAS redactadas a mano (no sobrescribir).
SKIP_BATTERIES = frozenset(
    {
        "P3_30_cadenas_utilidades",
        "P3_31_extraer_subtexto_y_alrededor",
    }
)


def prefix_hint(fname: str, kind: str) -> str:
    if fname.startswith("e_ej_"):
        return "Prefijo **`e_ej_`**: error de **ejecución** o runtime documentado en la batería (no solo compilador)."
    if fname.startswith("e_cu_"):
        return "Prefijo **`e_cu_`**: caso de error **curado** (suele ser compilación)."
    if fname.startswith("e_"):
        return "Prefijo **`e_`**: error esperado."
    if kind == "R" and fname.startswith("r_cu_"):
        return "Prefijo **`r_cu_`**: regresión **curada** (salida suele estar descrita en comentarios)."
    if kind == "R":
        return "Prefijo **`r_`**: regresión o camino válido."
    if fname.startswith("s_") or fname.startswith("s_estres"):
        return "Prefijo **`s_` / `s_estres_`**: **estrés** o integración."
    return ""


def section_e(fname: str, comments: list[str]) -> str:
    lines = [f"\n---\n\n## `{fname}`\n"]
    hint = prefix_hint(fname, "E")
    if hint:
        lines.append(f"- **Convención de nombre:** {hint}\n")
    if comments:
        lines.append("- **Comentarios de cabecera en el `.jasb`:**\n")
        for c in comments:
            lines.append(f"  - {c}\n")
    else:
        lines.append(
            "- **Comentarios de cabecera:** *(ninguno; basarse en el nombre del archivo y en el cuerpo leyendo el `.jasb`.)*\n"
        )
    lines.append(
        "- **Qué se prueba:** caso **E** — escenario de error o límite descrito en esta batería (típicamente **compilación** rechazada).\n"
    )
    lines.append(
        "- **Resultado esperado:** `jbc` con **código de salida ≠ 0** y mensaje de error acorde, salvo que el `README` local indique validación solo en VM.\n"
    )
    lines.append(f"- **Fuente:** [`{fname}`](./{fname}).\n")
    return "".join(lines)


def section_r(fname: str, comments: list[str]) -> str:
    lines = [f"\n---\n\n## `{fname}`\n"]
    hint = prefix_hint(fname, "R")
    if hint:
        lines.append(f"- **Convención de nombre:** {hint}\n")
    if comments:
        lines.append("- **Comentarios de cabecera en el `.jasb`:**\n")
        for c in comments:
            lines.append(f"  - {c}\n")
    else:
        lines.append(
            "- **Comentarios de cabecera:** *(ninguno; usar el cuerpo del programa y el nombre del archivo.)*\n"
        )
    lines.append(
        "- **Qué se prueba:** caso **R** — regresión o camino válido algo exigente; debe **compilar** con `jbc` y **ejecutar** en la VM sin fallo no previsto.\n"
    )
    lines.append(
        "- **Salida / verificación:** si el `.jasb` documenta líneas esperadas en los `#`, usarlas como referencia; si no, revisar `README.md` de la batería o ejecutar y anotar la salida en una revisión manual posterior.\n"
    )
    lines.append(f"- **Fuente:** [`{fname}`](./{fname}).\n")
    return "".join(lines)


def section_s(fname: str, comments: list[str]) -> str:
    lines = [f"\n---\n\n## `{fname}`\n"]
    hint = prefix_hint(fname, "S")
    if hint:
        lines.append(f"- **Convención de nombre:** {hint}\n")
    if comments:
        lines.append("- **Comentarios de cabecera en el `.jasb`:**\n")
        for c in comments:
            lines.append(f"  - {c}\n")
    else:
        lines.append(
            "- **Comentarios de cabecera:** *(ninguno; la intención de estrés suele estar en el nombre `s_estres_`…)*\n"
        )
    lines.append(
        "- **Qué se prueba:** caso **S** — estrés (tiempo, memoria, muchas iteraciones); debe **compilar** y **completar** salvo que la batería documente un aborto esperado.\n"
    )
    lines.append(
        "- **Salida / tiempos:** según comentarios en el `.jasb` o `README` local; puede tardar segundos o minutos.\n"
    )
    lines.append(f"- **Fuente:** [`{fname}`](./{fname}).\n")
    return "".join(lines)


def write_notas(battery: Path, sub: str, title_suffix: str, intro: str, section_fn, files: list[Path]) -> int:
    if not files:
        return 0
    files = sorted(files, key=lambda p: p.name.lower())
    notas_dir = battery / sub
    depth = len(notas_dir.relative_to(TESTS_ROOT).parts)
    doc_prefix = "/".join([".."] * depth) + "/"
    guia_link = f"[GUIA_NOTAS_E_R_S.md]({doc_prefix}docs/GUIA_NOTAS_E_R_S.md)"
    intro_fixed = intro
    if "[EJECUCION.md](../../docs/EJECUCION.md)" in intro_fixed:
        intro_fixed = intro_fixed.replace(
            "[EJECUCION.md](../../docs/EJECUCION.md)",
            f"[EJECUCION.md]({doc_prefix}docs/EJECUCION.md)",
        )
    parts = [
        f"# {battery.name} — {title_suffix}\n\n",
        intro_fixed,
        f"\nEste documento lista **cada** `.jasb` de la carpeta con el mismo criterio que {guia_link}: una sección por archivo, comportamiento esperado y enlace al fuente.\n",
    ]
    for j in files:
        comments = read_header_comments(j)
        parts.append(section_fn(j.name, comments))
    out_path = battery / sub / f"NOTAS_{sub[0]}.md"
    out_path.write_text("".join(parts), encoding="utf-8")
    print(f"Wrote {out_path.relative_to(TESTS_ROOT)}")
    return 1


def process_root_only_jasb(battery: Path) -> int:
    """Batería sin E/R/S pero con `.jasb` en su raíz (p. ej. `estres/S_estres_*`)."""
    if battery.name in SKIP_BATTERIES:
        return 0
    if any((battery / d).is_dir() for d in ("E", "R", "S")):
        return 0
    jasb = sorted([p for p in battery.glob("*.jasb") if p.is_file()])
    if not jasb:
        return 0
    depth = len(battery.relative_to(TESTS_ROOT).parts)
    doc_prefix = "/".join([".."] * depth) + "/"
    parts = [
        f"# {battery.name} — Notas S (estrés / integración)\n\n",
        f"Casos en la **raíz** de esta carpeta (no hay subdirectorios `E/`/`R/`/`S/`). "
        f"Ejecutar con `jbc` y la VM según [EJECUCION.md]({doc_prefix}docs/EJECUCION.md).\n\n",
        f"Este documento sigue [GUIA_NOTAS_E_R_S.md]({doc_prefix}docs/GUIA_NOTAS_E_R_S.md).\n",
    ]
    for j in jasb:
        parts.append(section_s(j.name, read_header_comments(j)))
    out_path = battery / "NOTAS_S.md"
    out_path.write_text("".join(parts), encoding="utf-8")
    print(f"Wrote {out_path.relative_to(TESTS_ROOT)}")
    return 1


def process_standard_battery(battery: Path) -> int:
    """Genera NOTAS en E/, R/, S/ si existen `.jasb` directos ahí."""
    n = 0
    if battery.name in SKIP_BATTERIES:
        return 0
    configs = (
        (
            "E",
            "Notas E (errores / límites)",
            "Los casos **E** documentan entradas inválidas, reglas del lenguaje rechazadas o límites. Lo habitual es **fallo de compilación** con `jbc` (código de salida ≠ 0), salvo que el `README` de esta batería indique explícitamente error en **ejecución**.\n\n",
            section_e,
        ),
        (
            "R",
            "Notas R (regresión / válidos)",
            "Los casos **R** son programas **válidos** para comprobar regresiones o escenarios exigentes. Deben compilar con `jbc` y ejecutarse con la VM según [EJECUCION.md](../../docs/EJECUCION.md).\n\n",
            section_r,
        ),
        (
            "S",
            "Notas S (estrés / integración)",
            "Los casos **S** presionan tiempo de ejecución, memoria, pilas o combinaciones de APIs. Deben compilar; la salida o el tiempo depende del comentario en cada `.jasb`.\n\n",
            section_s,
        ),
    )
    for sub, title_suf, intro, sec_fn in configs:
        d = battery / sub
        if not d.is_dir():
            continue
        jasb = [p for p in d.glob("*.jasb") if p.is_file()]
        if not jasb:
            continue
        n += write_notas(battery, sub, title_suf, intro, sec_fn, jasb)
    return n


def main() -> int:
    if not TESTS_ROOT.is_dir():
        print("tests root not found", file=sys.stderr)
        return 1
    count = 0
    for name in sorted(os.listdir(TESTS_ROOT)):
        if not is_battery_dir(name):
            continue
        battery = TESTS_ROOT / name
        if not battery.is_dir():
            continue
        count += process_standard_battery(battery)
        if name.startswith("S_estres"):
            count += process_root_only_jasb(battery)

    estres_root = TESTS_ROOT / "estres"
    if estres_root.is_dir():
        for sub in sorted(estres_root.iterdir()):
            if sub.is_dir():
                count += process_standard_battery(sub)
                count += process_root_only_jasb(sub)

    print(f"Done. Generated or updated {count} NOTAS files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
