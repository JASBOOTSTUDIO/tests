# P2 · 20b — `clase`, `extiende` y polimorfismo manual

Cubre el checklist **P2 | 20b** y la sección *Estado de trabajo — P2·20 Clase, `extiende` y polimorfismo manual* en `docs/PROYECTO/CHECKLIST_INSTRUCCIONES_JASBOOT_CATALOGO_TESTS.md`.

## Carpetas

| Carpeta | Contenido |
|---------|-----------|
| **E/** | Errores de sintaxis / registro de tipos / cierres incorrectos / herencia inválida. Deben fallar al compilar. Ver [E/NOTAS_E.md](./E/NOTAS_E.md). |
| **R/** | Programas válidos: clase simple, herencia multinivel, `registro extiende`, campo `funcion` + llamada indirecta. Ver [R/NOTAS_R.md](./R/NOTAS_R.md). |
| **S/** | Estrés: miles de llamadas vía campo `funcion`. Ver [S/NOTAS_S.md](./S/NOTAS_S.md). |

## Ejecutar (desde la raíz del repo `jasboot`)

Compilar y ejecutar un **R** o **S**:

```powershell
.\bin\jb.cmd tests\P2_20_clase_extiende_polimorfismo\R\r_cu_p20b_clase_basica.jasb
```

Los **E/** deben fallar con `jbc` (código ≠ 0), por ejemplo:

```powershell
.\sdk-dependiente\jas-compiler-c\bin\jbc.exe tests\P2_20_clase_extiende_polimorfismo\E\e_cu_p20b_sin_fin_clase.jasb -o $env:TEMP\t.jbo
if ($LASTEXITCODE -ne 0) { Write-Host "OK: rechazado como se espera" }
```

## Relaciones

- [tests/P2_20_registro/](../P2_20_registro/) — mismas reglas de miembros y tipos compuestos sin herencia.
- [tests/P1_20_1/](../P1_20_1/) — valores `funcion` y llamadas indirectas.
- Smoke adicional en el compilador C: `sdk-dependiente/jas-compiler-c/tests/test_clase_extiende.jasb`.

## Palabras reservadas en campos

Evitar nombres de campo que sean palabras clave (`a`, `o`, `y`, etc.); ver mensajes del compilador y [P2_20_registro/E/NOTAS_E.md](../P2_20_registro/E/NOTAS_E.md).
