# Índice de baterías (carpetas)

Cada fila enlaza al `README.md` de la batería cuando existe. Las descripciones resumen el **foco** principal según los documentos del monorepo Jasboot.

## P0 — Núcleo del lenguaje

| Carpeta | Enfoque |
|---------|---------|
| [P0_01_principal_fin_principal](../P0_01_principal_fin_principal/README.md) | Envoltorio `principal` … `fin_principal`. |
| [P0_02_imprimir_literal_expresion](../P0_02_imprimir_literal_expresion/README.md) | `imprimir` con literales y expresiones. |
| [P0_03_entero_declaracion_asignacion](../P0_03_entero_declaracion_asignacion/README.md) | Tipo `entero`, declaración y `=`. |
| [P0_04_aritmetica_enteros](../P0_04_aritmetica_enteros/README.md) | `+ - * / %` enteros; errores de división. |
| [P0_05_comparaciones](../P0_05_comparaciones/README.md) | `== != < > <= >=`. |
| [P0_06_condicionales_sino_cuando](../P0_06_condicionales_sino_cuando/README.md) | `si`/`cuando`, `sino`, cortocircuito `y`/`o`. |
| [P0_07_mientras](../P0_07_mientras/README.md) | `mientras` … `fin_mientras`. |
| [P0_08_romper_continuar](../P0_08_romper_continuar/README.md) | `romper`, `continuar`, bucles anidados. |
| [P0_09_texto_literal_interpolacion](../P0_09_texto_literal_interpolacion/README.md) | Texto, interpolación `${…}`. |
| [P0_10_io_inmediato_consola](../P0_10_io_inmediato_consola/README.md) | E/S inmediata por consola. |
| [P0_estres_produccion_P01_P09_integracion](../P0_estres_produccion_P01_P09_integracion/README.md) | Estrés integrado P0·1–P0·9. |
| [P0_P14_cascada_funcional](../P0_P14_cascada_funcional/README.md) | Cascada funcional entre módulos (P0/P14). |

## P1 — Funciones, módulos, tipos escalares ampliados

| Carpeta | Enfoque |
|---------|---------|
| [P1_11_funcion_retorna_retornar](../P1_11_funcion_retorna_retornar/README.md) | `funcion` … `fin_funcion`, `retorna`/`retornar`. |
| [P1_12_funciones_flecha](../P1_12_funciones_flecha/README.md) | Flechas `=>`, `macro`, IIFE. |
| [P1_13_llamar_funcion](../P1_13_llamar_funcion/README.md) | Palabra clave `llamar`, frames. |
| [P1_14_usar_modulos](../P1_14_usar_modulos/README.md) | `usar`/`enviar`, imports, ciclos. |
| [P1_15_flotante](../P1_15_flotante/README.md) | `flotante`, aritmética y comparaciones. |
| [P1_16_conversiones](../P1_16_conversiones/README.md) | Conversiones entero↔flotante. |
| [P1_17_caracter](../P1_17_caracter/README.md) | `caracter` y utilidades de texto/carácter. |
| [P1_17_entrada_filtrada](../P1_17_entrada_filtrada/README.md) | Entrada filtrada / APIs relacionadas con P1·17. |
| [P1_18_ingresar_texto](../P1_18_ingresar_texto/README.md) | `ingresar_texto`, stdin, control de flujo con texto. |
| [P1_19_imprimir_variantes](../P1_19_imprimir_variantes/README.md) | `imprimir_sin_salto`, `imprimir_flotante`, `imprimir_id`. |
| [P1_19_seleccionar_intentar_lanzar](../P1_19_seleccionar_intentar_lanzar/README.md) | `seleccionar`/`caso`, `intentar`/`atrapar`/`lanzar`. |
| [P1_20_1](../P1_20_1/README.md) | Tipo `funcion`, orden superior, llamada indirecta (sin `registro` en esta batería). |

## P2 — Registros, matemáticas, listas, mapas

| Carpeta | Enfoque |
|---------|---------|
| [P2_20_registro](../P2_20_registro/README.md) | `registro` … `fin_registro`, campos, miembros. |
| [P2_21_vectores](../P2_21_vectores/README.md) | `vec2`/`vec3`/`vec4`, operaciones. |
| [P2_22_mat4](../P2_22_mat4/README.md) | `mat4`, MVP, builtins matriciales. |
| [P2_23_mat3](../P2_23_mat3/README.md) | `mat3` y operaciones. |
| [P2_24_trig_exp_log](../P2_24_trig_exp_log/README.md) | `sin`, `cos`, `tan`, `atan2`, `exp`, `log`, … |
| [P2_25_bits_unsigned](../P2_25_bits_unsigned/README.md) | Bits, `u32`/`u64`, comparaciones unsigned. |
| [P2_26_operadores_asignacion_y_dobles](../P2_26_operadores_asignacion_y_dobles/README.md) | `+=`, `-=`, `==`, `<<`, etc. |
| [P2_27_listas_tipo_y_crear](../P2_27_listas_tipo_y_crear/README.md) | Tipo `lista`, literales `[]`, crear/agregar. |
| [P2_28_listas_obtener_agregar](../P2_28_listas_obtener_agregar/README.md) | `mem_lista_*`, índices, estrés. |
| [P2_29_mapa_crear_poner_obtener](../P2_29_mapa_crear_poner_obtener/README.md) | `mapa_crear`/`poner`/`obtener`, `intentar`. |

## P3 — Cadenas y utilidades de texto

| Carpeta | Enfoque |
|---------|---------|
| [P3_30_cadenas_utilidades](../P3_30_cadenas_utilidades/README.md) | APIs de texto: `concatenar` (2), `longitud`/`longitud_texto` (1), `dividir`/`dividir_texto` (2: texto y separador), `minusculas`/`str_minusculas` (1), `copiar_texto`/`str_copiar` (1). **E/** aridad inválida y mensajes claros en `jbc`; **R/** alias y caminos válidos; **S/** concatenación masiva + `dividir_texto`. |
| [P3_31_extraer_subtexto_y_alrededor](../P3_31_extraer_subtexto_y_alrededor/README.md) | `extraer_subtexto` (2–3 args), `extraer_antes_de` / `extraer_despues_de` (2). **E/** aridad; **R/** subcadena y patrones; **S/** bucle sobre cadena ~5k caracteres. |

## Estrés y demos adicionales

| Carpeta | Enfoque |
|---------|---------|
| [estres/S_estres_cpu_lenguaje](../estres/S_estres_cpu_lenguaje/README.md) | Carga CPU: matrices, vectores, trig. |
| [estres/S_estres_usar_cadena_4nivel](../estres/S_estres_usar_cadena_4nivel/README.md) | Cadena de `usar` en cuatro niveles de paquete. |
| [estres/madurez_maxima](../estres/madurez_maxima/README.md) | Integración amplia (módulos `libs/`). |
| [estres/cajero_ATM](../estres/cajero_ATM/) | Demo tipo cajero (`cajero_ATM.jasb`). |
| [estres/Juego_madurez_void_runner](../estres/Juego_madurez_void_runner/README.md) | Demo/juego void runner. |
| [estres/P1_20_1_banco_sim_ordensuperior](../estres/P1_20_1_banco_sim_ordensuperior/) | Banco simulación orden superior (`banco_sim_ordensuperior.jasb`). |
| [S_estres_vital_analytics](../S_estres_vital_analytics/README.md) | Escenario analítico multiarchivo (`v00`…`vital_main`). |

---

*Si añades una batería nueva en el monorepo, actualiza esta tabla en el mismo commit o en uno inmediato.*
