# P4_55 Red Nativa

Cobertura inicial para la nueva base de red nativa en Jasboot.

Casos incluidos:

- `bytes` como tipo runtime opaco con conversion `texto <-> bytes`
- cliente TCP sin FFI ni procesos externos desde Jasboot
- loopback HTTP/1.1 basico sobre `tcp`
- cliente HTTPS nativo usando `tls_cliente(...)`
- servidor HTTP nativo con handler Jasboot

Alcance actual:

- La base `bytes` y `tcp` compila y ejecuta en la VM.
- `tls_*` ya hace handshake cliente real con backend dinamico de OpenSSL cuando las DLLs estan disponibles.
- La capa HTTP inicial vive en `stdlib/http/http_basico.jasb` y apunta a flujo sincronico simple.
- La primera iteracion del servidor es HTTP/1.1 basico y una sola conexion por ejecucion.
