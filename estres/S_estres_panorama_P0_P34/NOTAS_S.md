# S_estres_panorama_P0_P34 — Notas S

## `s_estres_panorama_P0_P34.jasb`

- **Qué se prueba:** panorama integrado del lenguaje desde `P0_01` hasta `P3_34` en un único `.jasb` autocontenido.
- **Bloques por iteración:** aritmética, bits, bucles, `macro`, flotantes/trig, `registro`, `mat4`/`vec4`, listas, mapas, concatenación/subtexto, `contiene_texto`, JSON nativo y sentencias AST `copiar_texto(... ) en destino` / `ultima_palabra(... ) en destino`.
- **Invariantes importantes:**
  - Debe compilar y completar sin error con `jbc` y la VM.
  - Debe imprimir el marcador fijo `PANORAMA_P0_P34_OK`.
  - `json_hits` y `ast_score` deben ser positivos y crecer al subir `ITERS`.
- **Salida esperada con `ITERS = 400`:**
  - checksum entero final
  - línea vacía
  - `PANORAMA_P0_P34_OK`
  - línea vacía
  - `cap.n`
  - línea vacía
  - `json_hits`
  - línea vacía
  - `ast_score`
- **Mantenimiento:** si cambias `ITERS` o alteras la mezcla de operaciones, vuelve a ejecutar y actualiza el `README.md` con los valores exactos observados.
