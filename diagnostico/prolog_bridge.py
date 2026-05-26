import os
from pyswip import Prolog

class PrologBridge:
    def __init__(self):
        self.prolog = Prolog()
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.cerebro_path = os.path.join(current_dir, 'cerebro.pl')
        path_for_prolog = self.cerebro_path.replace('\\', '/')
        self.prolog.consult(path_for_prolog)

        # DICCIONARIO DE TRADUCCIÓN HUMANA
        self.traducciones = {
            'no_enciende': '¿Tu computadora simplemente no prende?',
            'sin_video': '¿La pantalla se queda negra aunque la computadora esté prendida?',
            'pantalla_azul': '¿Te aparece una pantalla azul de error de vez en cuando?',
            'reinicios_constantes': '¿Tu equipo se apaga y se prende solo a cada rato?',
            'pitidos_cortos': '¿Escuchas ruidos cortos (pitidos) al encenderla?',
            'pitidos_largos': '¿Escuchas ruidos largos y constantes al encenderla?',
            'olor_quemado': '¿Sientes un olor extraño, como a plástico quemado?',
            'disco_hace_ruido': '¿Escuchas ruidos como "clics" o raspados dentro de la máquina?',
            'sistema_lento': '¿Sientes que todo va extremadamente lento, como si se trabara?',
            'sin_conexion_internet': '¿No puedes entrar a ninguna página de internet?',
            'cable_red_desconectado': '¿Ves un aviso de que el cable de internet no está conectado?',
            'luz_red_apagada': '¿La luz donde se conecta el internet atrás está apagada?',
            'temperatura_alta': '¿Sientes que el equipo se calienta demasiado al tocarlo?',
            'ventilador_ruidoso': '¿El ventilador suena muy fuerte, como una turbina?',
            'teclado_no_responde': '¿Escribes y no aparece nada en la pantalla?',
            'mouse_no_responde': '¿Mueves el ratón pero la flecha no se mueve?',
            'congelamientos_aleatorios': '¿La imagen se queda congelada y tienes que apagarla a la fuerza?',
            'error_no_bootable_device': '¿Te sale un mensaje que dice que no se encuentra el disco?',
            'intermitencia_deteccion_disco': '¿A veces el disco aparece y a veces desaparece?',
            'disco_detectado_en_bios': '¿Puedes ver el disco listado en el menú de configuración inicial?',
            'instalador_no_detecta_particion': '¿Al intentar instalar Windows no te aparece dónde guardarlo?',
            'unidad_ssd_detectada': '¿Tu computadora usa un disco moderno de estado sólido (SSD)?',
            'puerto_m2_utilizado': '¿Tu disco está conectado directamente a la placa (formato M.2)?',
            'falla_hardware_disco': '¿Estás seguro de que el disco tiene un daño físico?',
            'led_motherboard_parpadea': '¿Ves una lucecita parpadeando dentro de la computadora?',
            'apagado_inmediato_sin_cargador': '¿En cuanto desconectas el cargador se apaga la laptop?',
            'bateria_no_carga': '¿Conectas el cargador pero el porcentaje de batería no sube?',
            'alerta_bateria_windows': '¿Te salió un aviso de que la batería ya está muy vieja?',
            'pc_escritorio': '¿Tu computadora es de las grandes de escritorio (no laptop)?',
            'corte_energia_al_mover_cable': '¿Si mueves un poco el cable de luz se apaga la máquina?',
            'voltaje_cargador_correcto': '¿Ya probaste con otro cargador y sigue igual?',
            'apagado_automatico_15_segundos': '¿Se apaga solita exactamente después de unos segundos?',
            'mensaje_usb_current_status': '¿Te sale un error sobre los puertos USB al prenderla?',
            'apagado_por_estres': '¿Se apaga solo cuando abres juegos o programas pesados?',
            'bomba_liquida_detenida': '¿Tienes enfriamiento líquido y parece que no se mueve el agua?',
            'apagado_inmediato_al_encender': '¿Se apaga apenas le das al botón de prender?',
            'pantalla_parpadea': '¿La imagen de la pantalla parpadea o brinca?',
            'resolucion_baja_bloqueada': '¿Todo se ve gigante y no puedes cambiar el tamaño de la imagen?',
            'artefactos_visuales_en_bios': '¿Ves rayitas de colores incluso antes de que cargue Windows?',
            'artefactos_visuales_pantalla': '¿Ves puntos o rayas extrañas mientras usas la compu?',
            'lineas_de_colores': '¿Aparecen líneas fijas de colores en la pantalla?',
            'pantalla_funciona_con_graficos_integrados': '¿Si quitas la tarjeta de video, la pantalla sí prende?',
            'pantalla_negra_intermitente': '¿La pantalla se va a negro por un segundo y luego regresa?',
            'sin_audio_hdmi': '¿Tienes imagen pero no se escucha nada por el cable de la tele?',
            'pantalla_blanca': '¿Toda la pantalla se puso blanca de repente?',
            'imagen_cambia_al_mover_tapa': '¿Si mueves la tapa de la laptop la imagen se arregla o se descompone?',
            'conexion_intermitente_red_local': '¿El internet va y viene constantemente?',
            'ping_a_ip_funciona': '¿Puedes conectar con otros equipos pero no abrir páginas?',
            'error_dns_probe_finished': '¿Te sale un error que menciona algo de "DNS"?',
            'sin_conexion_al_router': '¿Ni siquiera puedes conectarte a tu propia señal de WiFi?',
            'latencia_alta': '¿Sientes que el internet reacciona muy tarde cuando juegas o haces videollamadas?',
            'perdida_de_paquetes': '¿La conexión se corta por pedacitos todo el tiempo?',
            'velocidad_descarga_baja': '¿Las descargas van extremadamente lento?',
            'cable_red_conectado': '¿El cable de internet está bien puesto en su lugar?',
            'error_ip_autoconfigurada_169': '¿Ves que la red dice "Sin acceso" y tiene un número extraño?',
            'conexion_limitada_10mbps': '¿Sientes que tu internet está bloqueado a una velocidad muy baja?',
            'distancia_cable_menor_a_10_metros': '¿El cable que usas es corto (menos de 10 metros)?',
            'hora_sistema_incorrecta': '¿Cada vez que prendes la compu la hora está mal?',
            'error_cmos_checksum': '¿Te sale un error que dice "CMOS Error" al prenderla?',
            'perdida_configuracion_bios': '¿Se borran los ajustes que le haces a la computadora?',
            'ventiladores_al_maximo': '¿En cuanto la prendes los ventiladores giran a toda velocidad?',
            'led_debug_cpu_encendido': '¿Hay un foco rojo prendido dentro que dice CPU?',
            'puerto_fisico_danyado': '¿Ves que el conector donde va el teclado está roto o chueco?',
            'teclado_usb_conectado': '¿Estás usando un teclado normal de entrada USB?',
            'cursor_salta_aleatoriamente': '¿La flecha del ratón se mueve loca por toda la pantalla?',
            'led_mouse_apagado': '¿La lucecita de abajo del ratón no prende?',
        }

        # DICCIONARIO DE NEGACIONES (Descartes de fallas)
        self.negaciones_por_falla = {
            'ram_defectuosa': ['disco_hace_ruido'],
            'problema_red_logico': ['cable_red_desconectado', 'luz_red_apagada'],
            'placa_base_falla': ['olor_quemado'],
            'falla_sectores_defectuosos_hdd': ['unidad_ssd_detectada'],
            'falla_degradacion_celdas_ssd': ['disco_hace_ruido'],
            'falla_cable_sata_defectuoso': ['puerto_m2_utilizado'],
            'falla_formato_particion_incompatible': ['falla_hardware_disco'],
            'falla_capacitor_inflado_fuente': ['olor_quemado'],
            'falla_bateria_laptop_agotada': ['pc_escritorio'],
            'falla_jack_energia_desoldado': ['voltaje_cargador_correcto'],
            'falla_sobrecarga_puertos_usb': ['sin_video'],
            'falla_pasta_termica_seca': ['bomba_liquida_detenida'],
            'falla_anclaje_disipador_suelto': ['ventilador_ruidoso'],
            'falla_overclock_inestable': ['temperatura_alta'],
            'falla_driver_video_corrupto': ['artefactos_visuales_en_bios'],
            'falla_soldadura_vram_gpu': ['pantalla_funciona_con_graficos_integrados'],
            'falla_cable_video_incompatible': ['sin_video'],
            'falla_flex_video_laptop_roto': ['pc_escritorio'],
            'falla_conflicto_ip_duplicada': ['cable_red_desconectado'],
            'falla_servidor_dns_caido': ['sin_conexion_al_router'],
            'falla_saturacion_canal_wifi': ['cable_red_conectado'],
            'falla_pool_dhcp_agotado': ['luz_red_apagada'],
            'falla_atenuacion_cable_red': ['distancia_cable_menor_a_10_metros'],
            'falla_pila_cmos_agotada': ['no_enciende'],
            'falla_actualizacion_bios_corrupta': ['pitidos_largos'],
            'falla_bucle_reinicio_watchdog': ['pantalla_azul'],
            'falla_conector_ps2_roto': ['teclado_usb_conectado'],
            'falla_sensor_optico_sucio': ['led_mouse_apagado'],
        }

    def _decode(self, value):
        if isinstance(value, bytes):
            return value.decode('utf-8')
        return str(value)

    def obtener_pregunta_humana(self, id_sintoma):
        return self.traducciones.get(id_sintoma, id_sintoma.replace('_', ' ').capitalize() + "?")

    def obtener_sintomas(self):
        sintomas = []
        for result in self.prolog.query("sintoma(X)"):
            sintomas.append(self._decode(result['X']))
        return sintomas

    def obtener_negaciones_falla(self, id_falla):
        """
        Retorna la lista de síntomas que descartan una falla específica.
        """
        return self.negaciones_por_falla.get(id_falla, [])

    def diagnosticar(self, sintomas_presentes, sintomas_ausentes=None):
        if sintomas_ausentes is None: sintomas_ausentes = []
        
        list(self.prolog.query("retractall(tiene(_))"))
        list(self.prolog.query("retractall(no_tiene(_))"))

        for sintoma in sintomas_presentes:
            list(self.prolog.query(f"assertz(tiene({sintoma}))"))
        
        for sintoma in sintomas_ausentes:
            list(self.prolog.query(f"assertz(no_tiene({sintoma}))"))

        fallas = []
        for result in self.prolog.query("diagnostico(ID, Explicacion, Solucion)"):
            fallas.append({
                'id': self._decode(result['ID']),
                'explicacion': self._decode(result['Explicacion']),
                'solucion': self._decode(result['Solucion'])
            })

        return fallas

    def obtener_sintomas_relevantes_actuales(self, si, no):
        """
        Usa el meta-intérprete de Prolog para encontrar qué síntomas 
        valen la pena preguntar ahora mismo.
        """
        list(self.prolog.query("retractall(tiene(_))"))
        list(self.prolog.query("retractall(no_tiene(_))"))
        for s in si: list(self.prolog.query(f"assertz(tiene({s}))"))
        for s in no: list(self.prolog.query(f"assertz(no_tiene({s}))"))

        relevantes = []
        for res in self.prolog.query("sintoma_relevante(S)"):
            relevantes.append(self._decode(res['S']))
        
        return list(set(relevantes)) # Eliminar duplicados
