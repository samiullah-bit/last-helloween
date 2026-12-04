#!/usr/bin/env python3
"""
=============================================================================
  VERIFICADOR PEDAGÓGICO DE CONTRATOS — EL ÚLTIMO HALLOWEEN (1º DAW)
  Fichero docente inmutable · PROHIBIDA SU MODIFICACIÓN
=============================================================================
Ejecuta este verificador desde la terminal con:
    python3 ejecutar_pruebas.py

Comprueba de manera progresiva tus 5 módulos, la gestión de casos límite,
la captura de excepciones, el inventario y las debilidades arcanas,
mostrando un informe limpio y pedagógico sin volcados de traceback.
"""

import contextlib
import importlib
import io
import os
import sys
from unittest.mock import patch

DIRECTORIO_RAIZ = os.path.dirname(os.path.abspath(__file__))
if DIRECTORIO_RAIZ not in sys.path:
    sys.path.insert(0, DIRECTORIO_RAIZ)

# Colores ANSI
VERDE = "\033[92m"
ROJO = "\033[91m"
AMARILLO = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
BLANCO = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"

ES_MODO_SOLUCION = os.environ.get("TEST_SOLUCION") == "1"
PREFIJO_PAQUETE = "solucion_profesor" if ES_MODO_SOLUCION else "modulos"


class RegistradorPruebas:
    """Acumula resultados por fase y presenta un informe claro y limpio en consola."""

    def __init__(self):
        self.superadas = 0
        self.totales = 0
        self.fallos_fase = []

    def verificar(self, nombre_prueba, condicion, detalle_fallo=""):
        self.totales += 1
        if condicion:
            self.superadas += 1
            print(f"  {VERDE}[✔]{RESET} {nombre_prueba}")
        else:
            print(f"  {ROJO}[✗]{RESET} {nombre_prueba}")
            if detalle_fallo:
                print(f"      {DIM}↳ Observado: {detalle_fallo}{RESET}")
            self.fallos_fase.append((nombre_prueba, detalle_fallo))

    def verificar_igualdad(self, nombre_prueba, obtenido, esperado):
        igual = (obtenido == esperado) and (type(obtenido) is type(esperado))
        detalle = f"se obtuvo {repr(obtenido)} ({type(obtenido).__name__}); se esperaba {repr(esperado)}"
        self.verificar(nombre_prueba, igual, "" if igual else detalle)


def cargar_modulo_seguro(nombre_modulo):
    """Importa un submódulo protegiendo contra bloqueos de input() o errores de importación."""
    ruta_completa = f"{PREFIJO_PAQUETE}.{nombre_modulo}"
    try:
        with patch("builtins.input", side_effect=AssertionError("Importar un módulo no debe invocar input()")):
            with contextlib.redirect_stdout(io.StringIO()):
                mod = importlib.import_module(ruta_completa)
                return mod, None
    except NotImplementedError:
        return None, "NotImplementedError (módulo aún no implementado)"
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


# =============================================================================
# FASE 1: utils.py
# =============================================================================
def probar_fase_1_utils(reg: RegistradorPruebas):
    print(f"\n{CYAN}══ FASE 1 · Módulo '{PREFIJO_PAQUETE}.utils' (E/S, Excepciones y Azar) ══{RESET}")
    mod, err = cargar_modulo_seguro("utils")
    if not mod:
        reg.verificar("Importación limpia de utils.py", False, err)
        return

    reg.verificar("Importación limpia de utils.py", True)

    # 1. leer_entero dentro de rango
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            with patch("builtins.input", side_effect=["5"]):
                res = mod.leer_entero("Introduce: ", 1, 10)
        reg.verificar_igualdad("leer_entero acepta entero válido en rango", res, 5)
    except Exception as exc:
        reg.verificar("leer_entero acepta entero válido en rango", False, f"{type(exc).__name__}: {exc}")

    # 2. leer_entero reintento con letras y fuera de rango
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            with patch("builtins.input", side_effect=["abc", "50", "-2", "8"]):
                res = mod.leer_entero("Introduce: ", 1, 10)
        reg.verificar_igualdad("leer_entero captura ValueError y reintenta hasta acertar", res, 8)
    except Exception as exc:
        reg.verificar("leer_entero captura ValueError y reintenta", False, f"{type(exc).__name__}: {exc}")

    # 3. leer_texto normalización y opciones válidas
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            with patch("builtins.input", side_effect=["  NORTE  "]):
                res = mod.leer_texto("Dirección: ", opciones_validas=["norte", "sur"])
        reg.verificar_igualdad("leer_texto normaliza minúsculas y valida lista de opciones", res, "norte")
    except Exception as exc:
        reg.verificar("leer_texto normaliza y valida opciones", False, f"{type(exc).__name__}: {exc}")

    # 4. leer_texto rechazo de cadenas vacías
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            with patch("builtins.input", side_effect=["", "   ", "buscar"]):
                res = mod.leer_texto("Acción: ", permitir_vacio=False)
        reg.verificar_igualdad("leer_texto rechaza cadenas vacías si permitir_vacio=False", res, "buscar")
    except Exception as exc:
        reg.verificar("leer_texto rechaza cadenas vacías", False, f"{type(exc).__name__}: {exc}")

    # 5. tirar_dados determinista y bordes
    try:
        res_forzado = mod.tirar_dados(6, 2, valor_forzado=11)
        reg.verificar_igualdad("tirar_dados devuelve valor_forzado cuando se especifica", res_forzado, 11)
        res_cero = mod.tirar_dados(6, 0)
        reg.verificar_igualdad("tirar_dados con cantidad <= 0 devuelve 0", res_cero, 0)
        res_azar = mod.tirar_dados(6, 2)
        reg.verificar("tirar_dados (2d6) genera suma dentro del intervalo [2, 12]", 2 <= res_azar <= 12)
    except Exception as exc:
        reg.verificar("tirar_dados ejecución correcta", False, f"{type(exc).__name__}: {exc}")

    # 6. comprobar_probabilidad
    try:
        p0 = mod.comprobar_probabilidad(0)
        reg.verificar_igualdad("comprobar_probabilidad con 0% siempre es False", p0, False)
        p100 = mod.comprobar_probabilidad(100)
        reg.verificar_igualdad("comprobar_probabilidad con 100% siempre es True", p100, True)
        p_exito = mod.comprobar_probabilidad(50, valor_azar=30)
        reg.verificar_igualdad("comprobar_probabilidad inyectando valor_azar <= porcentaje (éxito)", p_exito, True)
        p_fallo = mod.comprobar_probabilidad(50, valor_azar=70)
        reg.verificar_igualdad("comprobar_probabilidad inyectando valor_azar > porcentaje (fallo)", p_fallo, False)
    except Exception as exc:
        reg.verificar("comprobar_probabilidad extremos y valor_azar", False, f"{type(exc).__name__}: {exc}")


# =============================================================================
# FASE 2: jugador.py
# =============================================================================
def probar_fase_2_jugador(reg: RegistradorPruebas):
    print(f"\n{CYAN}══ FASE 2 · Módulo '{PREFIJO_PAQUETE}.jugador' (Ficha, Psique y Mochila) ══{RESET}")
    mod, err = cargar_modulo_seguro("jugador")
    if not mod:
        reg.verificar("Importación limpia de jugador.py", False, err)
        return

    reg.verificar("Importación limpia de jugador.py", True)

    # 1. Crear arquetipos
    try:
        det = mod.crear_jugador("Holmes", "detective")
        cond_det = (
            det.get("nombre") == "Holmes"
            and det.get("vida_max") == 110
            and det.get("cordura_max") == 90
            and "linterna" in det.get("inventario", [])
            and det.get("turno") == 1
        )
        reg.verificar("crear_jugador inicializa arquetipo 'detective' con vida=110 y linterna", cond_det)

        ocul = mod.crear_jugador("Crowley", "ocultista")
        cond_ocul = (
            ocul.get("vida_max") == 85
            and ocul.get("cordura_max") == 120
            and "amuleto" in ocul.get("inventario", [])
        )
        reg.verificar("crear_jugador inicializa arquetipo 'ocultista' con cordura=120 y amuleto", cond_ocul)

        defecto = mod.crear_jugador("Nadie", "arquetipo_inventado")
        reg.verificar_igualdad("crear_jugador asigna 'detective' ante arquetipos desconocidos", defecto.get("arquetipo"), "detective")
    except Exception as exc:
        reg.verificar("crear_jugador arquetipos válidos", False, f"{type(exc).__name__}: {exc}")

    # 2. Estados mentales
    try:
        reg.verificar_igualdad("calcular_estado_mental: cordura=80, vida=90 -> ESTABLE", mod.calcular_estado_mental(80, 90), "ESTABLE")
        reg.verificar_igualdad("calcular_estado_mental: cordura=60, vida=80 -> INQUIETO", mod.calcular_estado_mental(60, 80), "INQUIETO")
        reg.verificar_igualdad("calcular_estado_mental: cordura=30, vida=80 -> PARANOICO", mod.calcular_estado_mental(30, 80), "PARANOICO")
        reg.verificar_igualdad("calcular_estado_mental: cordura=40, vida=25 -> PARANOICO", mod.calcular_estado_mental(40, 25), "PARANOICO")
        reg.verificar_igualdad("calcular_estado_mental: cordura=0, vida=100 -> CATATONICO", mod.calcular_estado_mental(0, 100), "CATATONICO")
        reg.verificar_igualdad("calcular_estado_mental: cordura=100, vida=0 -> CATATONICO", mod.calcular_estado_mental(100, 0), "CATATONICO")
    except Exception as exc:
        reg.verificar("calcular_estado_mental umbrales", False, f"{type(exc).__name__}: {exc}")

    # 3. Modificar vida acotada
    try:
        p = mod.crear_jugador("Test", "detective")
        v_sup = mod.modificar_vida(p, 50)
        reg.verificar_igualdad("modificar_vida no excede vida_max", v_sup, p["vida_max"])
        v_inf = mod.modificar_vida(p, -500)
        reg.verificar_igualdad("modificar_vida no desciende bajo cero", v_inf, 0)
        reg.verificar_igualdad("modificar_vida actualiza estado a CATATONICO si vida=0", p.get("estado_mental"), "CATATONICO")
    except Exception as exc:
        reg.verificar("modificar_vida acotada", False, f"{type(exc).__name__}: {exc}")

    # 4. Modificar cordura: linterna y Hora Bruja
    try:
        p = mod.crear_jugador("Test", "detective")
        p["turno"] = 1
        p["cordura"] = 90
        # Con luz: -20 se reduce a la mitad (-10) -> queda en 80
        mod.modificar_cordura(p, -20, tiene_luz=True)
        reg.verificar_igualdad("modificar_cordura reduce pérdida a la mitad con luz activa (-20 -> -10)", p["cordura"], 80)

        # En Hora Bruja (turno múltiplo de 3) sin luz: -20 se agrava con -4 -> total -24 -> 80 - 24 = 56
        p["turno"] = 3
        mod.modificar_cordura(p, -20, tiene_luz=False)
        reg.verificar_igualdad("modificar_cordura en Hora Bruja (turno 3) agrava con 4 puntos extra", p["cordura"], 56)
    except Exception as exc:
        reg.verificar("modificar_cordura luz y Hora Bruja", False, f"{type(exc).__name__}: {exc}")

    # 5. Inventario
    try:
        p = mod.crear_jugador("Test", "detective")
        # Detective empieza con 2 objetos: linterna y cuaderno
        agrega_1 = mod.agregar_item(p, "pocion")
        agrega_2 = mod.agregar_item(p, "llave")
        reg.verificar("agregar_item añade elementos si hay espacio", agrega_1 and agrega_2)
        # Mochila llena (4/4)
        agrega_tope = mod.agregar_item(p, "reliquia")
        reg.verificar_igualdad("agregar_item impide superar el límite de 4 objetos", agrega_tope, False)
        # No duplicados
        agrega_dup = mod.agregar_item(p, "linterna")
        reg.verificar_igualdad("agregar_item rechaza objetos duplicados", agrega_dup, False)
        # Eliminar y pertenencia
        elimina_ok = mod.eliminar_item(p, "llave")
        reg.verificar("eliminar_item retira el objeto existente", elimina_ok and not mod.tiene_item(p, "llave"))
    except Exception as exc:
        reg.verificar("gestión de inventario y mochila", False, f"{type(exc).__name__}: {exc}")

    # 6. Usar consumibles
    try:
        p_med = mod.crear_jugador("Watson", "medico")
        p_med["vida"] = 50
        p_med["cordura"] = 50
        with contextlib.redirect_stdout(io.StringIO()):
            mod.usar_item(p_med, "botiquin")
        reg.verificar_igualdad("usar_item('botiquin') sana +35 puntos de salud", p_med["vida"], 85)
        reg.verificar("usar_item retira el consumible tras aplicarlo", not mod.tiene_item(p_med, "botiquin"))
    except Exception as exc:
        reg.verificar("usar_item consumibles", False, f"{type(exc).__name__}: {exc}")

    # 7. esta_vivo y formato
    try:
        p_vivo = mod.crear_jugador("Test", "detective")
        reg.verificar_igualdad("esta_vivo devuelve True con vida y cordura > 0", mod.esta_vivo(p_vivo), True)
        p_vivo["cordura"] = 0
        reg.verificar_igualdad("esta_vivo devuelve False si cordura cae a 0", mod.esta_vivo(p_vivo), False)
        texto_estado = mod.obtener_estado_formateado(p_vivo)
        reg.verificar("obtener_estado_formateado incluye nombre y estado mental", "Test" in texto_estado and "CATATONICO" in texto_estado)
    except Exception as exc:
        reg.verificar("esta_vivo y obtener_estado_formateado", False, f"{type(exc).__name__}: {exc}")


# =============================================================================
# FASE 3: puzles.py
# =============================================================================
def probar_fase_3_puzles(reg: RegistradorPruebas):
    print(f"\n{CYAN}══ FASE 3 · Módulo '{PREFIJO_PAQUETE}.puzles' (Aritmética y Cajas Fuertes) ══{RESET}")
    mod, err = cargar_modulo_seguro("puzles")
    if not mod:
        reg.verificar("Importación limpia de puzles.py", False, err)
        return

    reg.verificar("Importación limpia de puzles.py", True)

    # 1. calcular_hora_reloj
    try:
        reg.verificar_igualdad("calcular_hora_reloj: 9 + 5 horas = 2", mod.calcular_hora_reloj(9, 5), 2)
        reg.verificar_igualdad("calcular_hora_reloj: 11 + 1 horas = 12 (sin hora cero)", mod.calcular_hora_reloj(11, 1), 12)
        reg.verificar_igualdad("calcular_hora_reloj: 12 + 1 horas = 1", mod.calcular_hora_reloj(12, 1), 1)
        reg.verificar_igualdad("calcular_hora_reloj: vuelta completa 3 + 12 horas = 3", mod.calcular_hora_reloj(3, 12), 3)
    except Exception as exc:
        reg.verificar("calcular_hora_reloj aritmética modular de 12 horas", False, f"{type(exc).__name__}: {exc}")

    # 2. evaluar_codigo_caja_fuerte (Mastermind sin duplicados)
    try:
        p_exacto = mod.evaluar_codigo_caja_fuerte("382", "382")
        reg.verificar_igualdad("evaluar_codigo_caja_fuerte coincidencia total (3, 0)", p_exacto, (3, 0))

        # Intento con dígitos repetidos: "333" vs "382" -> solo un 3 en posición, los otros no suman
        p_repetidos = mod.evaluar_codigo_caja_fuerte("333", "382")
        reg.verificar_igualdad("evaluar_codigo_caja_fuerte sin duplicados ante dígitos repetidos ('333' vs '382')", p_repetidos, (1, 0))

        # Dígitos presentes pero en orden desplazado: "238" vs "382" -> 0 en posición, 3 fuera
        p_desplazados = mod.evaluar_codigo_caja_fuerte("238", "382")
        reg.verificar_igualdad("evaluar_codigo_caja_fuerte aciertos fuera de posición ('238' vs '382')", p_desplazados, (0, 3))
    except Exception as exc:
        reg.verificar("evaluar_codigo_caja_fuerte combinaciones", False, f"{type(exc).__name__}: {exc}")

    # 3. evaluar_proximidad_ritual
    try:
        reg.verificar_igualdad("evaluar_proximidad_ritual exacto", mod.evaluar_proximidad_ritual(350, 350), "EXACTO")
        reg.verificar_igualdad("evaluar_proximidad_ritual diferencia <= 15 mayor", mod.evaluar_proximidad_ritual(350, 345), "ARDIENDO_MAYOR")
        reg.verificar_igualdad("evaluar_proximidad_ritual diferencia <= 15 menor", mod.evaluar_proximidad_ritual(350, 358), "ARDIENDO_MENOR")
        reg.verificar_igualdad("evaluar_proximidad_ritual diferencia > 15 mayor", mod.evaluar_proximidad_ritual(350, 200), "FRIO_MAYOR")
        reg.verificar_igualdad("evaluar_proximidad_ritual diferencia > 15 menor", mod.evaluar_proximidad_ritual(350, 500), "FRIO_MENOR")
    except Exception as exc:
        reg.verificar("evaluar_proximidad_ritual pistas térmicas", False, f"{type(exc).__name__}: {exc}")

    # 4. verificar_palabra_clave y desactivar_mecanismo
    try:
        anagrama_ok = mod.verificar_palabra_clave("  cUErVO  ", "cuervo")
        reg.verificar("verificar_palabra_clave es insensible a mayúsculas y espacios externos", anagrama_ok)

        mecanismo_ok = mod.desactivar_mecanismo("ENGRANAJE", ["engranaje", "vapor"])
        mecanismo_fallo = mod.desactivar_mecanismo("roja", ["engranaje", "vapor"])
        reg.verificar("desactivar_mecanismo valida correctamente opciones seguras", mecanismo_ok and not mecanismo_fallo)
    except Exception as exc:
        reg.verificar("verificar_palabra_clave y desactivar_mecanismo", False, f"{type(exc).__name__}: {exc}")


# =============================================================================
# FASE 4: combate.py
# =============================================================================
def probar_fase_4_combate(reg: RegistradorPruebas):
    print(f"\n{CYAN}══ FASE 4 · Módulo '{PREFIJO_PAQUETE}.combate' (Enfrentamientos y Debilidades) ══{RESET}")
    mod, err = cargar_modulo_seguro("combate")
    mod_jug, _ = cargar_modulo_seguro("jugador")
    if not mod or not mod_jug:
        reg.verificar("Importación limpia de combate.py", False, err)
        return

    reg.verificar("Importación limpia de combate.py", True)

    # 1. Crear monstruo
    try:
        cuervo = mod.crear_monstruo("cuervo_sombrio")
        reg.verificar_igualdad("crear_monstruo('cuervo_sombrio') debilidad es 'linterna'", cuervo.get("debilidad"), "linterna")
        dama = mod.crear_monstruo("dama_del_velo")
        reg.verificar_igualdad("crear_monstruo('dama_del_velo') debilidad es 'bisturi'", dama.get("debilidad"), "bisturi")
    except Exception as exc:
        reg.verificar("crear_monstruo bestiario", False, f"{type(exc).__name__}: {exc}")

    # 2. Daño del jugador con debilidad (crítico +10)
    try:
        p = mod_jug.crear_jugador("Test", "detective")
        m = mod.crear_monstruo("cuervo_sombrio")  # debilidad: "linterna"

        dano_crit, es_crit = mod.calcular_dano_jugador(p, m, dados_manuales=8)
        reg.verificar_igualdad("calcular_dano_jugador activa crítico (+10) al portar la debilidad", dano_crit, 18)
        reg.verificar("calcular_dano_jugador flag es_critico en True", es_crit)

        mod_jug.eliminar_item(p, "linterna")
        dano_norm, es_crit_f = mod.calcular_dano_jugador(p, m, dados_manuales=8)
        reg.verificar_igualdad("calcular_dano_jugador daño base sin debilidad", dano_norm, 8)
        reg.verificar("calcular_dano_jugador flag es_critico en False", not es_crit_f)
    except Exception as exc:
        reg.verificar("calcular_dano_jugador y debilidades", False, f"{type(exc).__name__}: {exc}")

    # 3. Turno de combate: atacar fulminante (sin contraataque)
    try:
        p = mod_jug.crear_jugador("Test", "detective")
        m = mod.crear_monstruo("cuervo_sombrio")
        m["vida"] = 5
        turno_res = mod.resolver_turno_combate(p, m, accion="atacar", dano_jugador_manual=10, dano_monstruo_manual=15)
        reg.verificar("resolver_turno_combate: si el monstruo muere, monstruo_derrotado=True", turno_res.get("monstruo_derrotado"))
        reg.verificar_igualdad("resolver_turno_combate: el monstruo derrotado no contraataca (dano_recibido=0)", turno_res.get("dano_monstruo_recibido"), 0)
    except Exception as exc:
        reg.verificar("resolver_turno_combate ataque fulminante", False, f"{type(exc).__name__}: {exc}")

    # 4. Turno de combate: huir y calmarse
    try:
        p = mod_jug.crear_jugador("Test", "detective")
        m = mod.crear_monstruo("cuervo_sombrio")
        # Huida exitosa (tirada 20 <= 50)
        res_huida_ok = mod.resolver_turno_combate(p, m, accion="huir", tirada_huida=20)
        reg.verificar("resolver_turno_combate: huida exitosa evita daño", res_huida_ok.get("huida_exitosa") and res_huida_ok.get("dano_monstruo_recibido") == 0)

        # Calmarse: recupera cordura y daño enemigo a la mitad
        res_calma = mod.resolver_turno_combate(p, m, accion="calmarse", dano_monstruo_manual=10)
        reg.verificar_igualdad("resolver_turno_combate('calmarse') reduce el daño recibido a la mitad (10 // 2 = 5)", res_calma.get("dano_monstruo_recibido"), 5)
    except Exception as exc:
        reg.verificar("resolver_turno_combate huir y calmarse", False, f"{type(exc).__name__}: {exc}")


# =============================================================================
# FASE 5: narrativa.py
# =============================================================================
def probar_fase_5_narrativa(reg: RegistradorPruebas):
    print(f"\n{CYAN}══ FASE 5 · Módulo '{PREFIJO_PAQUETE}.narrativa' (Desenlaces y Reglas de Final) ══{RESET}")
    mod, err = cargar_modulo_seguro("narrativa")
    mod_jug, _ = cargar_modulo_seguro("jugador")
    if not mod or not mod_jug:
        reg.verificar("Importación limpia de narrativa.py", False, err)
        return

    reg.verificar("Importación limpia de narrativa.py", True)

    try:
        p = mod_jug.crear_jugador("Test", "detective")

        # 1. Colapso físico
        p["vida"] = 0
        cod, _ = mod.determinar_final(p, escapo_con_exito=False)
        reg.verificar_igualdad("determinar_final con vida <= 0 activa 'colapso_fisico'", cod, "colapso_fisico")

        # 2. Locura eterna
        p["vida"] = 50
        p["cordura"] = 0
        cod_locura, _ = mod.determinar_final(p, escapo_con_exito=True)
        reg.verificar_igualdad("determinar_final con cordura <= 0 activa 'locura_eterna'", cod_locura, "locura_eterna")

        # 3. Pacto sombrío
        p["vida"] = 80
        p["cordura"] = 80
        cod_pacto, _ = mod.determinar_final(p, escapo_con_exito=False, pacto_aceptado=True)
        reg.verificar_igualdad("determinar_final con pacto_aceptado=True activa 'pacto_sombrio'", cod_pacto, "pacto_sombrio")

        # 4. Victoria legendaria
        p["reliquias"] = 2
        p["vida"] = 70
        p["cordura"] = 70
        cod_leg, _ = mod.determinar_final(p, escapo_con_exito=True)
        reg.verificar_igualdad("determinar_final con reliquias>=2 y salud/cordura>=50 activa 'victoria_legendaria'", cod_leg, "victoria_legendaria")

        # 5. Victoria agónica
        p["vida"] = 40
        p["reliquias"] = 1
        cod_ago, _ = mod.determinar_final(p, escapo_con_exito=True)
        reg.verificar_igualdad("determinar_final con reliquias>=1 pero vida<50 activa 'victoria_agonica'", cod_ago, "victoria_agonica")

        # 6. Huida cobarde
        p["reliquias"] = 0
        p["vida"] = 100
        cod_cob, _ = mod.determinar_final(p, escapo_con_exito=True)
        reg.verificar_igualdad("determinar_final escapando sin reliquias activa 'huida_cobarde'", cod_cob, "huida_cobarde")
    except Exception as exc:
        reg.verificar("determinar_final precedencia de desenlaces", False, f"{type(exc).__name__}: {exc}")


def ejecutar_bateria():
    print(f"\n{CYAN}╔══════════════════════════════════════════════════════════════════════╗{RESET}")
    print(f"{CYAN}║{RESET}  {BOLD}{AMARILLO}🎃  VERIFICADOR DE CONTRATOS — EL ÚLTIMO HALLOWEEN (1º DAW/DAM) {RESET}    {CYAN}║{RESET}")
    print(f"{CYAN}╚══════════════════════════════════════════════════════════════════════╝{RESET}")

    modo_desc = "Solución de Referencia Docente" if ES_MODO_SOLUCION else "Tus Módulos (carpeta 'modulos/')"
    print(f"Modo evaluado: {BOLD}{BLANCO}{modo_desc}{RESET}")

    reg = RegistradorPruebas()
    probar_fase_1_utils(reg)
    probar_fase_2_jugador(reg)
    probar_fase_3_puzles(reg)
    probar_fase_4_combate(reg)
    probar_fase_5_narrativa(reg)

    porcentaje = int((reg.superadas / reg.totales) * 100) if reg.totales else 0

    if porcentaje == 100:
        rango = f"{VERDE}{BOLD}🎃 MAESTRO DE LA VÍSPERA{RESET} — ¡100% de contratos listos! Ya puedes ejecutar: python3 motor_supervitaminado/super_game.py"
    elif porcentaje >= 75:
        rango = f"{AMARILLO}{BOLD}🕯️ CUSTODIO DE LAS RELIQUIAS{RESET} — Excelente avance; pule los casos límite pendientes."
    elif porcentaje >= 40:
        rango = f"{CYAN}{BOLD}🔦 INVESTIGADOR DE LA BOTICA{RESET} — Cimientos sólidos; continúa implementando las siguientes fases."
    else:
        rango = f"{MAGENTA}{BOLD}🌑 APRENDIZ DEL UMBRAL{RESET} — Empieza paso a paso por utils.py y jugador.py consultando el README.md."

    print(f"\n{CYAN}════════════════════════════════════════════════════════════════════════{RESET}")
    print(f"  {BOLD}RESULTADO GLOBAL:{RESET} {reg.superadas}/{reg.totales} comprobaciones superadas ({porcentaje}%)")
    print(f"  {BOLD}RANGO ACTUAL    :{RESET} {rango}")
    print(f"{CYAN}════════════════════════════════════════════════════════════════════════{RESET}\n")

    return 0 if porcentaje == 100 else 1


if __name__ == "__main__":
    sys.exit(ejecutar_bateria())
