from django.shortcuts import render, redirect
import random
from .prolog_bridge import PrologBridge
from .models import ConsultaDiagnostico

bridge = PrologBridge()

CATEGORIAS = {
    'energia': {
        'tipo': 'hardware',
        'pregunta_pivot': '¿Tu equipo tiene problemas para encender, se apaga de la nada o tiene problemas de energía/batería?',
        'sintomas': ['no_enciende', 'olor_quemado', 'pitidos_cortos', 'pitidos_largos', 'led_motherboard_parpadea', 'apagado_inmediato_sin_cargador', 'bateria_no_carga', 'alerta_bateria_windows', 'corte_energia_al_mover_cable', 'voltaje_cargador_correcto', 'apagado_automatico_15_segundos', 'mensaje_usb_current_status', 'apagado_inmediato_al_encender', 'hora_sistema_incorrecta', 'error_cmos_checksum', 'perdida_configuracion_bios', 'ventiladores_al_maximo', 'led_debug_cpu_encendido']
    },
    'video': {
         'tipo': 'hardware',
         'pregunta_pivot': '¿Tienes problemas con la pantalla, la imagen, gráficos o ves cosas extrañas en el monitor?',
         'sintomas': ['sin_video', 'pantalla_parpadea', 'resolucion_baja_bloqueada', 'artefactos_visuales_en_bios', 'artefactos_visuales_pantalla', 'lineas_de_colores', 'pantalla_funciona_con_graficos_integrados', 'pantalla_negra_intermitente', 'sin_audio_hdmi', 'pantalla_blanca', 'imagen_cambia_al_mover_tapa']
    },
    'almacenamiento_so': {
         'tipo': 'hardware',
         'pregunta_pivot': '¿La computadora hace ruidos físicos por dentro, se calienta demasiado o no reconoce el disco duro?',
         'sintomas': ['disco_hace_ruido', 'temperatura_alta', 'ventilador_ruidoso', 'apagado_por_estres', 'bomba_liquida_detenida', 'error_no_bootable_device', 'intermitencia_deteccion_disco', 'disco_detectado_en_bios', 'instalador_no_detecta_particion', 'unidad_ssd_detectada', 'puerto_m2_utilizado', 'falla_hardware_disco']
    },
    'sistema_operativo': {
         'tipo': 'software',
         'pregunta_pivot': '¿Tienes errores de Windows, pantallazos azules, lentitud extrema o el sistema se congela?',
         'sintomas': ['pantalla_azul', 'reinicios_constantes', 'sistema_lento', 'congelamientos_aleatorios']
    },
    'redes': {
         'tipo': 'software',
         'pregunta_pivot': '¿Tienes problemas con la conexión a internet, el Wi-Fi, la red local o el cable de red?',
         'sintomas': ['sin_conexion_internet', 'cable_red_desconectado', 'luz_red_apagada', 'conexion_intermitente_red_local', 'ping_a_ip_funciona', 'error_dns_probe_finished', 'sin_conexion_al_router', 'latencia_alta', 'perdida_de_paquetes', 'velocidad_descarga_baja', 'cable_red_conectado', 'error_ip_autoconfigurada_169', 'conexion_limitada_10mbps', 'distancia_cable_menor_a_10_metros']
    },
    'perifericos': {
         'tipo': 'hardware',
         'pregunta_pivot': '¿Te falla el teclado, el ratón o los puertos físicos de tu equipo?',
         'sintomas': ['teclado_no_responde', 'mouse_no_responde', 'puerto_fisico_danyado', 'teclado_usb_conectado', 'cursor_salta_aleatoriamente', 'led_mouse_apagado', 'pc_escritorio']
    }
}

def index(request):
    return render(request, 'diagnostico/landing.html')

def historial(request):
    consultas = ConsultaDiagnostico.objects.all()
    return render(request, 'diagnostico/historial.html', {'consultas': consultas})

def akinator_init(request):
    request.session['fase'] = 'inicio'
    request.session['categorias_pendientes'] = []
    request.session['categorias_activas'] = []
    request.session['sintomas_pendientes'] = []
    request.session['sintomas_si'] = []
    request.session['sintomas_no'] = []
    request.session['total_sintomas_fase2'] = 0
    return redirect('akinator_step')

def akinator_step(request):
    fase = request.session.get('fase', 'inicio')
    si = request.session.get('sintomas_si', [])
    no = request.session.get('sintomas_no', [])
    
    if fase == 'inicio':
        pregunta = "¿Tu problema parece ser algo físico/Hardware (piezas, calor, ruidos) o de funcionamiento/Software (Windows, programas, internet)?"
        if request.method == 'POST':
            ans = request.POST.get('respuesta')
            tipo_elegido = 'hardware' if ans == 'si' else 'software'
            
            # Filtrar categorías por el tipo elegido
            categorias_filtradas = [k for k, v in CATEGORIAS.items() if v['tipo'] == tipo_elegido]
            random.shuffle(categorias_filtradas)
            
            request.session['categorias_pendientes'] = categorias_filtradas
            request.session['fase'] = 'pivot'
            return redirect('akinator_step')
        
        return render(request, 'diagnostico/akinator_question.html', {
            'pregunta': pregunta, 
            'progreso': 5,
            'label_si': 'FÍSICO / HARDWARE',
            'label_no': 'LÓGICO / SOFTWARE'
        })

    if fase == 'pivot':
        categorias_pendientes = request.session.get('categorias_pendientes', [])
        categorias_activas = request.session.get('categorias_activas', [])
        
        if not categorias_pendientes:
            if not categorias_activas:
                # Si no activó nada, pero ya terminamos el pivot, intentamos diagnosticar con lo que haya
                # o pasamos a una fase de "último recurso" o simplemente mostramos sin resultados.
                request.session['fase'] = 'sintomas'
                return redirect('akinator_step')
            else:
                request.session['fase'] = 'sintomas'
                sintomas_a_preguntar = []
                for cat in categorias_activas:
                    sintomas_a_preguntar.extend(CATEGORIAS[cat]['sintomas'])
                random.shuffle(sintomas_a_preguntar)
                request.session['sintomas_pendientes'] = sintomas_a_preguntar
                request.session['total_sintomas_fase2'] = len(sintomas_a_preguntar)
                return redirect('akinator_step')
        
        cat_actual = categorias_pendientes[0]
        pregunta = CATEGORIAS[cat_actual]['pregunta_pivot']
        if request.method == 'POST':
            ans = request.POST.get('respuesta')
            if ans == 'si':
                categorias_activas.append(cat_actual)
            categorias_pendientes.pop(0)
            request.session['categorias_activas'] = categorias_activas
            request.session['categorias_pendientes'] = categorias_pendientes
            return redirect('akinator_step')
        
        total_inicial = len(request.session.get('categorias_pendientes', [])) + (0 if not categorias_activas else len(categorias_activas))
        progreso = 10 + int(((total_inicial - len(categorias_pendientes)) / max(total_inicial, 1)) * 20)
        return render(request, 'diagnostico/akinator_question.html', {'pregunta': pregunta, 'progreso': progreso})


    if fase == 'sintomas':
        sintomas_pendientes = request.session.get('sintomas_pendientes', [])
        total_sintomas = request.session.get('total_sintomas_fase2', 1)

        # --- LÓGICA DE OPTIMIZACIÓN AGRESIVA ---
        # 1. Preguntar a Prolog qué síntomas son RELEVANTES según lo que ya sabemos
        relevantes = bridge.obtener_sintomas_relevantes_actuales(si, no)
        
        # 2. Filtrar los pendientes para que SOLO contengan síntomas que aún pueden llevar a un diagnóstico
        sintomas_pendientes = [s for s in sintomas_pendientes if s in relevantes]
        
        # Consultamos a Prolog por diagnósticos finales
        fallas_finales = bridge.diagnosticar(si, no)
        
        if fallas_finales:
            # Si ya tenemos un diagnóstico y ya no hay síntomas críticos pendientes para refinarlo
            # (El meta-intérprete ya filtró los síntomas que no aportan)
            if not sintomas_pendientes:
                for f in fallas_finales:
                    ConsultaDiagnostico.objects.create(
                        sintomas_detectados="GUIADO: " + ", ".join(si),
                        falla_id=f['id'],
                        falla_nombre=f['id'].replace('_', ' ').capitalize(),
                        explicacion=f['explicacion'],
                        solucion=f['solucion']
                    )
                    f['nombre_ui'] = f['id'].replace('_', ' ').capitalize()
                return render(request, 'diagnostico/akinator_result.html', {'fallas': fallas_finales})

        # Si no hay síntomas relevantes pero tampoco hay fallas, terminamos
        if not relevantes or not sintomas_pendientes:
            return render(request, 'diagnostico/akinator_result.html', {'fallas': []})

        sin_actual = sintomas_pendientes[0]
        pregunta = bridge.obtener_pregunta_humana(sin_actual)
        
        if request.method == 'POST':
            ans = request.POST.get('respuesta')
            if ans == 'si':
                si.append(sin_actual)
            else:
                no.append(sin_actual)
            sintomas_pendientes.pop(0)
            request.session['sintomas_si'] = si
            request.session['sintomas_no'] = no
            request.session['sintomas_pendientes'] = sintomas_pendientes
            return redirect('akinator_step')
            
        progreso = 30 + int(((total_sintomas - len(sintomas_pendientes)) / max(total_sintomas, 1)) * 70)
        return render(request, 'diagnostico/akinator_question.html', {'pregunta': pregunta, 'progreso': progreso})

