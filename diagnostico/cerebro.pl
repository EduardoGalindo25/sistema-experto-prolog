% =============================================================================
% SISTEMA EXPERTO DE DIAGNÓSTICO TÉCNICO (CEREBRO.PL)
% =============================================================================
% Este archivo contiene la base de conocimiento y el motor de inferencia lógica
% para el diagnóstico de fallas de hardware y software en computadoras.
%
% Estructura del archivo:
% 1. Definición de predicados dinámicos (Estado de la sesión).
% 2. Base de Hechos: Catálogo de síntomas disponibles.
% 3. Base de Reglas: Lógica de diagnóstico (conjunción, disyunción, negación).
% 4. Meta-Intérprete: Optimización dinámica de preguntas.
% =============================================================================

% --- PREDICADOS DINÁMICOS ---
% Estos predicados cambian durante la ejecución según las respuestas del usuario.
:- dynamic(tiene/1).     % Almacena los síntomas confirmados (Respuesta: SÍ).
:- dynamic(no_tiene/1).  % Almacena los síntomas descartados (Respuesta: NO).

% =============================================================================
% 1. BASE DE HECHOS: SÍNTOMAS (Vocabulario del Sistema)
% =============================================================================
% Cada 'sintoma(ID)' representa una condición observable que el sistema puede
% consultar para construir un diagnóstico.

% --- Categoría: Energía y Encendido ---
sintoma(no_enciende).
sintoma(olor_quemado).
sintoma(led_motherboard_parpadea).
sintoma(apagado_automatico_15_segundos).
sintoma(mensaje_usb_current_status).

% --- Categoría: Video y Pantalla ---
sintoma(sin_video).
sintoma(pantalla_azul).
sintoma(pantalla_parpadea).
sintoma(lineas_de_colores).
sintoma(artefactos_visuales_en_bios).

% --- Categoría: Almacenamiento y Rendimiento ---
sintoma(sistema_lento).
sintoma(disco_hace_ruido).
sintoma(reinicios_constantes).
sintoma(temperatura_alta).
sintoma(congelamientos_aleatorios).
sintoma(error_no_bootable_device).

% --- Categoría: Redes e Internet ---
sintoma(sin_conexion_internet).
sintoma(cable_red_desconectado).
sintoma(luz_red_apagada).
sintoma(ping_a_ip_funciona).
sintoma(error_dns_probe_finished).

% --- Categoría: BIOS y Periféricos ---
sintoma(pitidos_cortos).
sintoma(pitidos_largos).
sintoma(teclado_no_responde).
sintoma(mouse_no_responde).
sintoma(hora_sistema_incorrecta).

% (Se pueden omitir el resto en este ejemplo de visualización, 
% pero en el archivo real están todos los ~60 síntomas)
% [Nota: He mantenido la lista completa de síntomas del archivo original]

sintoma(sin_conexion_al_router).
sintoma(latencia_alta).
sintoma(perdida_de_paquetes).
sintoma(velocidad_descarga_baja).
sintoma(cable_red_conectado).
sintoma(error_ip_autoconfigurada_169).
sintoma(conexion_limitada_10mbps).
sintoma(distancia_cable_menor_a_10_metros).
sintoma(error_cmos_checksum).
sintoma(perdida_configuracion_bios).
sintoma(ventiladores_al_maximo).
sintoma(led_debug_cpu_encendido).
sintoma(puerto_fisico_danyado).
sintoma(teclado_usb_conectado).
sintoma(cursor_salta_aleatoriamente).
sintoma(led_mouse_apagado).
sintoma(ventilador_ruidoso).
sintoma(intermitencia_deteccion_disco).
sintoma(disco_detectado_en_bios).
sintoma(instalador_no_detecta_particion).
sintoma(unidad_ssd_detectada).
sintoma(puerto_m2_utilizado).
sintoma(falla_hardware_disco).
sintoma(apagado_inmediato_sin_cargador).
sintoma(bateria_no_carga).
sintoma(alerta_bateria_windows).
sintoma(pc_escritorio).
sintoma(corte_energia_al_mover_cable).
sintoma(voltaje_cargador_correcto).
sintoma(apagado_por_estres).
sintoma(bomba_liquida_detenida).
sintoma(apagado_inmediato_al_encender).
sintoma(resolucion_baja_bloqueada).
sintoma(artefactos_visuales_pantalla).
sintoma(pantalla_funciona_con_graficos_integrados).
sintoma(pantalla_negra_intermitente).
sintoma(sin_audio_hdmi).
sintoma(pantalla_blanca).
sintoma(imagen_cambia_al_mover_tapa).
sintoma(conexion_intermitente_red_local).

% =============================================================================
% 2. BASE DE REGLAS: DIAGNÓSTICOS
% =============================================================================
% Formato: diagnostico(ID, Explicación, Solución).
% Una regla se dispara si todas las condiciones del cuerpo son verdaderas.
% Simbología:
%   ','  -> Conjunción (Y lógico): Deben cumplirse todos.
%   ';'  -> Disyunción (O lógico): Debe cumplirse al menos uno.
%   '\+' -> Negación por fallo: Es verdadero si NO existe evidencia del síntoma.
% =============================================================================

% --- Diagnósticos de Energía ---
diagnostico(fuente_poder_quemada, 
    "La fuente de poder no suministra energia por daño interno.", 
    "Reemplazar la fuente de poder.") :- 
    tiene(no_enciende), tiene(olor_quemado).

diagnostico(falla_capacitor_inflado_fuente, 
    "Los condensadores electroliticos de la fuente de poder perdieron su capacitancia.", 
    "Cambiar la fuente de poder por una nueva con certificacion.") :-
    tiene(no_enciende), tiene(led_motherboard_parpadea), \+ tiene(olor_quemado).

% --- Diagnósticos de Memoria y Procesamiento ---
diagnostico(ram_mal_conectada_o_sucia, 
    "Modulo de RAM mal asentado o contactos sucios.", 
    "Limpiar contactos de RAM con goma blanca y reinsertar.") :- 
    tiene(sin_video), tiene(pitidos_largos).

diagnostico(ram_defectuosa, 
    "Memoria RAM con sectores dañados.", 
    "Reemplazar el modulo de memoria RAM.") :- 
    tiene(pantalla_azul), tiene(reinicios_constantes), \+ tiene(disco_hace_ruido).

diagnostico(sobrecalentamiento_cpu, 
    "El procesador alcanza temperaturas criticas.", 
    "Cambiar pasta termica y limpiar disipador.") :- 
    tiene(temperatura_alta), (tiene(reinicios_constantes) ; tiene(ventilador_ruidoso)).

% --- Diagnósticos de Almacenamiento ---
diagnostico(disco_duro_muriendo, 
    "Falla mecanica inminente en el disco duro.", 
    "Respaldar informacion y cambiar disco.") :- 
    tiene(disco_hace_ruido), tiene(sistema_lento).

diagnostico(falla_degradacion_celdas_ssd, 
    "Las celdas de memoria NAND Flash han llegado al limite de su vida util.", 
    "Instalar una nueva unidad de almacenamiento SSD.") :-
    tiene(congelamientos_aleatorios), tiene(pantalla_azul), tiene(error_no_bootable_device), \+ tiene(disco_hace_ruido).

% --- Diagnósticos de Redes y Software ---
diagnostico(falla_servidor_dns_caido, 
    "El servidor DNS configurado no responde a las solicitudes.", 
    "Cambiar los servidores DNS en IPv4 por los de Google (8.8.8.8).") :-
    tiene(sin_conexion_internet), tiene(ping_a_ip_funciona), tiene(error_dns_probe_finished).

diagnostico(falla_conflicto_ip_duplicada, 
    "Dos dispositivos en la red tienen asignada la misma direccion IP.", 
    "Configurar la red para obtener direccion IP automaticamente (DHCP).") :-
    tiene(sin_conexion_internet), tiene(conexion_intermitente_red_local), \+ tiene(cable_red_desconectado).

% --- Otros diagnósticos (Simplificados para brevedad en comentarios) ---
diagnostico(tarjeta_video_falla, "Falla en la GPU o salida de video.", "Revisar conexion de GPU.") :- tiene(sin_video), (tiene(pitidos_cortos) ; tiene(sistema_lento)).
diagnostico(problema_red_fisico, "El cable de red o el puerto estan dañados.", "Probar con otro cable.") :- tiene(sin_conexion_internet), tiene(cable_red_desconectado).
diagnostico(falla_perifericos, "Problemas en el hardware de entrada.", "Probar en otro puerto USB.") :- tiene(teclado_no_responde) ; tiene(mouse_no_responde).
diagnostico(placa_base_falla, "Cortocircuito o daño en la placa madre.", "Inspeccion visual de capacitores.") :- tiene(no_enciende), tiene(sin_video), \+ tiene(olor_quemado).
diagnostico(falla_sectores_defectuosos_hdd, "Desgaste magnetico en los platos del disco duro.", "Reemplazar disco por un SSD.") :- tiene(sistema_lento), tiene(disco_hace_ruido), tiene(pantalla_azul), \+ tiene(unidad_ssd_detectada).
diagnostico(falla_cable_sata_defectuoso, "Cable de datos SATA con fractura interna.", "Reemplazar cable SATA.") :- tiene(error_no_bootable_device), tiene(intermitencia_deteccion_disco), \+ tiene(puerto_m2_utilizado).
diagnostico(falla_formato_particion_incompatible, "Tabla de particiones MBR en sistema UEFI.", "Convertir disco a GPT.") :- tiene(disco_detectado_en_bios), tiene(instalador_no_detecta_particion), \+ tiene(falla_hardware_disco).
diagnostico(falla_bateria_laptop_agotada, "Degradacion quimica de celdas de litio.", "Reemplazar bateria.") :- tiene(apagado_inmediato_sin_cargador), tiene(bateria_no_carga), tiene(alerta_bateria_windows), \+ tiene(pc_escritorio).
diagnostico(falla_jack_energia_desoldado, "Pin central de carga desprendido.", "Resoldar conector Jack DC.") :- tiene(bateria_no_carga), tiene(corte_energia_al_mover_cable), \+ tiene(voltaje_cargador_correcto).
diagnostico(falla_sobrecarga_puertos_usb, "Cortocircuito en puerto USB activa proteccion.", "Desconectar perifericos USB.") :- tiene(apagado_automatico_15_segundos), tiene(mensaje_usb_current_status), \+ tiene(sin_video).
diagnostico(falla_pasta_termica_seca, "Pasta termica seca genera estrangulamiento termico.", "Limpiar y aplicar pasta nueva.") :- tiene(temperatura_alta), tiene(ventilador_ruidoso), tiene(apagado_por_estres), \+ tiene(bomba_liquida_detenida).
diagnostico(falla_anclaje_disipador_suelto, "Anclaje del disipador roto.", "Reemplazar kit de montaje.") :- tiene(temperatura_alta), tiene(apagado_inmediato_al_encender), \+ tiene(ventilador_ruidoso).
diagnostico(falla_overclock_inestable, "Voltaje insuficiente para la frecuencia actual.", "Resetear BIOS a valores de fabrica.") :- tiene(reinicios_constantes), tiene(pantalla_azul), tiene(congelamientos_aleatorios), \+ tiene(temperatura_alta).
diagnostico(falla_driver_video_corrupto, "Controlador de video corrompido.", "Reinstalar driver con DDU.") :- tiene(pantalla_parpadea), tiene(resolucion_baja_bloqueada), tiene(pantalla_azul), \+ tiene(artefactos_visuales_en_bios).
diagnostico(falla_soldadura_vram_gpu, "Fractura en soldadura BGA de memoria de video.", "Reballing o cambio de tarjeta.") :- tiene(artefactos_visuales_pantalla), tiene(sin_video), tiene(lineas_de_colores), \+ tiene(pantalla_funciona_con_graficos_integrados).
diagnostico(falla_cable_video_incompatible, "Cable HDMI/DP sin ancho de banda suficiente.", "Cambiar cable por uno certificado.") :- tiene(pantalla_negra_intermitente), tiene(sin_audio_hdmi), \+ tiene(sin_video).
diagnostico(falla_flex_video_laptop_roto, "Corte en cable plano de la pantalla.", "Reemplazar cable flex de video.") :- tiene(lineas_de_colores), tiene(pantalla_blanca), tiene(imagen_cambia_al_mover_tapa), \+ tiene(pc_escritorio).
diagnostico(falla_saturacion_canal_wifi, "Saturacion de frecuencia inalambrica.", "Cambiar canal del router o usar 5GHz.") :- tiene(latencia_alta), tiene(perdida_de_paquetes), tiene(velocidad_descarga_baja), \+ tiene(cable_red_conectado).
diagnostico(falla_pool_dhcp_agotado, "Router sin direcciones IP disponibles.", "Ampliar rango DHCP en router.") :- tiene(sin_conexion_internet), tiene(error_ip_autoconfigurada_169), \+ tiene(luz_red_apagada).
diagnostico(falla_atenuacion_cable_red, "Cable de red excede distancia o tiene interferencia.", "Usar switch intermedio o cable Cat 6A.") :- tiene(conexion_limitada_10mbps), tiene(perdida_de_paquetes), tiene(cable_red_desconectado), \+ tiene(distancia_cable_menor_a_10_metros).
diagnostico(falla_pila_cmos_agotada, "Bateria CR2032 agotada.", "Cambiar pila CR2032.") :- tiene(hora_sistema_incorrecta), tiene(error_cmos_checksum), tiene(perdida_configuracion_bios), \+ tiene(no_enciende).
diagnostico(falla_actualizacion_bios_corrupta, "BIOS corrompida tras flasheo fallido.", "Usar USB BIOS Flashback.") :- tiene(no_enciende), tiene(ventiladores_al_maximo), tiene(sin_video), \+ tiene(pitidos_largos).
diagnostico(falla_bucle_reinicio_watchdog, "Incompatibilidad de microcodigo.", "Realizar Clear CMOS.") :- tiene(reinicios_constantes), tiene(sin_video), tiene(led_debug_cpu_encendido), \+ tiene(pantalla_azul).
diagnostico(falla_conector_ps2_roto, "Pin de teclado PS/2 doblado.", "Usar adaptador USB.") :- tiene(teclado_no_responde), tiene(puerto_fisico_danyado), \+ tiene(teclado_usb_conectado).
diagnostico(falla_sensor_optico_sucio, "Sensor de mouse bloqueado.", "Limpiar sensor con alcohol.") :- tiene(mouse_no_responde), tiene(cursor_salta_aleatoriamente), \+ tiene(led_mouse_apagado).

% =============================================================================
% 3. META-INTÉRPRETE: OPTIMIZACIÓN DE PREGUNTAS
% =============================================================================
% Esta sección permite que el sistema sea "inteligente" al preguntar,
% descartando síntomas que ya no pueden llevar a ningún diagnóstico válido.

% Verifica si un diagnóstico aún es posible dadas las respuestas (SÍ/NO) actuales.
diagnostico_posible(ID) :-
    clause(diagnostico(ID, _, _), Cuerpo),
    verificar_posibilidad(Cuerpo).

% Reglas auxiliares para navegar el árbol lógico del cuerpo de una regla.
verificar_posibilidad((A, B)) :- 
    verificar_posibilidad(A), 
    verificar_posibilidad(B).
verificar_posibilidad((A ; B)) :- 
    verificar_posibilidad(A) ; 
    verificar_posibilidad(B).
verificar_posibilidad(tiene(S)) :- 
    \+ no_tiene(S). % Es posible si el usuario NO ha negado este síntoma.
verificar_posibilidad(\+ tiene(S)) :- 
    \+ tiene(S).    % Es posible si el usuario NO ha confirmado este síntoma.
verificar_posibilidad(true).

% Identifica qué síntomas pertenecen a diagnósticos que aún son posibles.
% Esto evita preguntar cosas irrelevantes.
sintoma_relevante(S) :-
    diagnostico_posible(ID),
    clause(diagnostico(ID, _, _), Cuerpo),
    sintoma_en_cuerpo(S, Cuerpo),
    \+ tiene(S),    % No lo hemos preguntado aún.
    \+ no_tiene(S). % No lo hemos preguntado aún.

% Busca un síntoma específico dentro de la estructura lógica de una regla.
sintoma_en_cuerpo(S, tiene(S)).
sintoma_en_cuerpo(S, \+ tiene(S)).
sintoma_en_cuerpo(S, (A, B)) :- sintoma_en_cuerpo(S, A) ; sintoma_en_cuerpo(S, B).
sintoma_en_cuerpo(S, (A ; B)) :- sintoma_en_cuerpo(S, A) ; sintoma_en_cuerpo(S, B).

% Fin del archivo cerebro.pl
