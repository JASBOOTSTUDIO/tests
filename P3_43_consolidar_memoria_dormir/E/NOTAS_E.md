# Casos E de P3_43

## `e_cu_p43_dormir_argumento.jasb`

- Invoca `dormir("sobrante")` con un argumento de más.
- Debe fallar en compilación: mensaje del estilo `` `dormir` no admite argumentos (se recibieron 1). ``

Las llamadas `consolidar_memoria(...)` y `consolidar(...)` con cualquier número de argumentos distinto de cero quedan cubiertas por la misma comprobación en `visit_call_sistema` (`codegen.c`); este archivo E ejerce una de las tres formas por brevedad.
