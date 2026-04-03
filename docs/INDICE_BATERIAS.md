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
| [P1_18_ingresar_texto](../P1_18_ingresar_texto/README.md) | `ingresar_texto`, `pausa`, stdin y control de flujo con texto. |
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
| [P3_32_buscar_contiene_termina](../P3_32_buscar_contiene_termina/README.md) | `buscar_en_texto` / `contiene_texto` (sinónimos, 2 args), `termina_con` (2 args). **E/** aridad en `jbc`; **R/** 0/1 y casos límite; **S/** muchas comprobaciones sobre cadena larga en caché. |
| [P3_33_json_nativo](../P3_33_json_nativo/README.md) | `json_parse` / `json_stringify` (compacto o `json_stringify(h, sangria)` 1–16), acceso objeto/lista y conversiones. **R/** stringify y lectura; **S/** tablas anidadas, profundidad, sumas; **E/** JSON inválido y aridad. |
| [P3_34_ultima_palabra_copiar_ast](../P3_34_ultima_palabra_copiar_ast/README.md) | Sentencias AST `copiar_texto(expr) en destino` y `ultima_palabra(expr) en destino`. **E/** exige `en <destino>` y destino válido; **R/** copia literal y extracción de última palabra. |
| [P3_35_define_concepto_ast](../P3_35_define_concepto_ast/README.md) | Sentencia `define_concepto` con y sin `como "descripcion"`. **E/** formas incompletas; **R/** parseo y ejecución mínima correctos. |
| [P3_36_crear_cerrar_memoria](../P3_36_crear_cerrar_memoria/README.md) | Ciclo de vida de memoria neuronal: abrir, usar, cerrar y reabrir. **E/** sintaxis/aridad; **R/** reapertura simple; **S/** crear/cerrar en bucle. |
| [P3_37_recordar_con_y_sin_valor](../P3_37_recordar_con_y_sin_valor/README.md) | `recordar` como concepto simple y como clave con `con valor`; incluye reapertura y consulta posterior con `buscar`. |
| [P3_38_buscar_resultado](../P3_38_buscar_resultado/README.md) | `buscar` escribe en `resultado`, sobrescribe su valor entre consultas, devuelve concepto o valor según el caso y falla si la clave no existe. |
| [P3_39_asociar_mem_asociar](../P3_39_asociar_mem_asociar/README.md) | `asociar` como sentencia y `mem_asociar(...)` como llamada; comprobación de fuerzas con `mem_obtener_fuerza(...)`. |
| [P3_40_aprender_y_aprender_peso](../P3_40_aprender_y_aprender_peso/README.md) | `aprender` como sentencia y `aprender(...)` / `aprender_peso(...)` como llamadas; verificación posterior mediante `buscar`. |
| [P3_41_reforzar_penalizar](../P3_41_reforzar_penalizar/README.md) | `reforzar` / `penalizar` por concepto sobre conexiones JMN; medición con `mem_obtener_fuerza` tras `mem_asociar`. |
| [P3_43_consolidar_memoria_dormir](../P3_43_consolidar_memoria_dormir/README.md) | `consolidar_memoria` / `dormir` / `consolidar` (misma operación, sin argumentos); **E/** aridad; **R/** tres alias seguidos; **S/** bucle alternando los tres. |

## Estrés y demos adicionales

| Carpeta | Enfoque |
|---------|---------|
| [estres/S_estres_cpu_lenguaje](../estres/S_estres_cpu_lenguaje/README.md) | Carga CPU: matrices, vectores, trig. |
| [estres/S_estres_panorama_P0_P34](../estres/S_estres_panorama_P0_P34/README.md) | Panorama autocontenido `P0_01`…`P3_34`: núcleo, P1, P2, texto, JSON nativo y AST `copiar_texto` / `ultima_palabra`. |
| [estres/S_estres_usar_cadena_4nivel](../estres/S_estres_usar_cadena_4nivel/README.md) | Cadena de `usar` en cuatro niveles de paquete. |
| [estres/madurez_maxima](../estres/madurez_maxima/README.md) | Integración amplia (módulos `libs/`). |
| [estres/madurez_p0_p34](../estres/madurez_p0_p34/README.md) | Integración multiarchivo específica `P0_01`…`P3_34`: imports variados, JSON, AST de texto, listas/mapas y `mat4`. |
| [estres/ultra_p0_p34](../estres/ultra_p0_p34/README.md) | Estrés cruzado del toolchain con cadena de `usar`, rutas mixtas, JSON y AST de texto hasta `P3_34`. |
| [estres/cajero_ATM](../estres/cajero_ATM/) | Demo tipo cajero (`cajero_ATM.jasb`). |
| [estres/Juego_madurez_void_runner](../estres/Juego_madurez_void_runner/README.md) | Demo/juego void runner. |
| [estres/P1_20_1_banco_sim_ordensuperior](../estres/P1_20_1_banco_sim_ordensuperior/) | Banco simulación orden superior (`banco_sim_ordensuperior.jasb`). |
| [S_estres_vital_analytics](../S_estres_vital_analytics/README.md) | Escenario analítico multiarchivo (`v00`…`vital_main`). |

---

*Si añades una batería nueva en el monorepo, actualiza esta tabla en el mismo commit o en uno inmediato.*
