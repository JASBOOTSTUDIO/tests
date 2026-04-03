# P4_54 — casos **S** (estrés I/O)

Presión moderada sobre **apertura/cierre** y **escritura** sin volcar megacadenas a la consola: la suma final o un contador acotado valida que el programa llegó al final.

Ejecutar la VM con CWD = `tests/P4_54_archivos_sistema/S`.

| Archivo | Notas |
|---------|--------|
| `s_estres_p54_abrir_cerrar_muchos.jasb` | Miles de pares abrir/cerrar en modo `"w"` sobre un nombre único por iteración (timestamp + índice). |
| `s_estres_p54_escribir_lineas.jasb` | Archivo en modo `"wb"` (bytes LF literales): 8000 veces `"Z"` + `"\n"` → longitud leída **16000** con `fs_leer_texto`. |
