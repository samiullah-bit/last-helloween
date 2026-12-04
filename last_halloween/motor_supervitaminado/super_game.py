"""
LANZADOR DEL JUEGO SUPERVITAMINADO: EL ÚLTIMO HALLOWEEN (1924).
NO MODIFICAR!!!!

Este motor importa tus módulos ('modulos.utils', 'modulos.jugador',
'modulos.puzles', 'modulos.combate', 'modulos.narrativa') y los eleva
a un entorno visual inmersivo con arte ASCII, distorsión mental, HUD
dinámico y sistema de logros.
"""

import sys
import os
import time

DIRECTORIO_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if DIRECTORIO_RAIZ not in sys.path:
    sys.path.insert(0, DIRECTORIO_RAIZ)

from motor_supervitaminado import arte_ascii
from motor_supervitaminado import interfaz
from motor_supervitaminado import logros

if os.environ.get("TEST_SOLUCION") == "1":
    from solucion_profesor import utils
    from solucion_profesor import jugador as mod_jugador
    from solucion_profesor import puzles
    from solucion_profesor import combate
    from solucion_profesor import narrativa
    ORIGEN_MODULOS = "Solución Docente (Modo Demostración)"
else:
    try:
        from modulos import utils
        from modulos import jugador as mod_jugador
        from modulos import puzles
        from modulos import combate
        from modulos import narrativa
        ORIGEN_MODULOS = "Tus Módulos (modulos/)"
    except ImportError as e:
        print(f"\n{interfaz.RED}[ERROR CRÍTICO]{interfaz.RESET} No se han encontrado los módulos en 'modulos/'.")
        print(f"Detalle: {e}")
        sys.exit(1)


def verificar_compatibilidad():
    """Comprueba que las funciones mínimas requeridas estén definidas."""
    requeridas = [
        (utils, "leer_entero"),
        (utils, "leer_texto"),
        (utils, "tirar_dados"),
        (mod_jugador, "crear_jugador"),
        (mod_jugador, "modificar_vida"),
        (mod_jugador, "modificar_cordura"),
        (mod_jugador, "esta_vivo"),
        (puzles, "calcular_hora_reloj"),
        (puzles, "evaluar_codigo_caja_fuerte"),
        (combate, "crear_monstruo"),
        (combate, "resolver_turno_combate"),
        (narrativa, "determinar_final")
    ]
    faltantes = []
    for mod, func in requeridas:
        if not hasattr(mod, func):
            faltantes.append(f"{mod.__name__}.{func}")

    if faltantes:
        print(f"\n{interfaz.YELLOW}[AVISO DEL MOTOR SUPERVITAMINADO]{interfaz.RESET}")
        print("Hay funciones pendientes de implementar en tu práctica:")
        for f in faltantes:
            print(f"  ❌ {f}")
        print("\nPuedes continuar, pero algunas escenas podrían fallar.\n")
        time.sleep(2)


def introduccion():
    interfaz.limpiar_pantalla()
    print(f"{interfaz.RED}{arte_ascii.TITULO_PORTADA}{interfaz.RESET}")
    print(f"{interfaz.YELLOW}{arte_ascii.CASERON}{interfaz.RESET}")

    interfaz.escribir_lento(
        "Noviembre de 1924. Los susurros del viento agitan las hojas secas ante la Mansión del Cuervo...",
        velocidad=0.015,
        color=interfaz.CYAN
    )
    interfaz.escribir_lento(
        "Dicen que quien cruce el umbral durante la última víspera tiene doce turnos antes de que la niebla lo consuma.",
        velocidad=0.015,
        color=interfaz.WHITE
    )
    print(f"\n{interfaz.DIM}[Motor supervitaminado conectado a: {ORIGEN_MODULOS}]{interfaz.RESET}\n")
    logros.desbloquear_logro("primer_paso")


def crear_personaje() -> dict:
    print(f"{interfaz.CYAN}╔═══════════════════════════════════════════════════════╗{interfaz.RESET}")
    print(f"{interfaz.CYAN}║{interfaz.RESET}      {interfaz.BOLD}{interfaz.YELLOW}SELECCIÓN DE INVESTIGADOR DE LO ARCANO{interfaz.RESET}          {interfaz.CYAN}║{interfaz.RESET}")
    print(f"{interfaz.CYAN}╚═══════════════════════════════════════════════════════╝{interfaz.RESET}")

    nombre = utils.leer_texto("Introduce el nombre de tu personaje: ", permitir_vacio=False)
    print(f"\n{interfaz.WHITE}Elige tu especialidad para esta expedición:{interfaz.RESET}")
    print(f"  {interfaz.YELLOW}1){interfaz.RESET} {interfaz.BOLD}Detective{interfaz.RESET}   (Salud: 110, Cordura: 90  | Linterna y Cuaderno)")
    print(f"  {interfaz.MAGENTA}2){interfaz.RESET} {interfaz.BOLD}Ocultista{interfaz.RESET}   (Salud: 85,  Cordura: 120 | Amuleto y Vela Negra)")
    print(f"  {interfaz.GREEN}3){interfaz.RESET} {interfaz.BOLD}Médico{interfaz.RESET}      (Salud: 100, Cordura: 100 | Botiquín y Bisturí)")

    opc = utils.leer_entero("\nElige tu arquetipo [1-3]: ", 1, 3)
    mapa = {1: "detective", 2: "ocultista", 3: "medico"}
    personaje = mod_jugador.crear_jugador(nombre, mapa.get(opc, "detective"))
    return personaje


def renderizar_escena_grafica(sala: str, estado_mental: str):
    """Muestra la ilustración ASCII correspondiente a la estancia actual con efectos."""
    mapa_ascii = {
        "vestibulo": (arte_ascii.VESTIBULO, interfaz.CYAN),
        "biblioteca": (arte_ascii.BIBLIOTECA, interfaz.YELLOW),
        "botica": (arte_ascii.BOTICA, interfaz.GREEN),
        "sotano": (arte_ascii.SOTANO, interfaz.RED),
        "capilla": (arte_ascii.CAPILLA, interfaz.BLUE),
        "desvan_ritual": (arte_ascii.DESVAN, interfaz.MAGENTA)
    }
    if sala in mapa_ascii:
        dibujo, color = mapa_ascii[sala]
        print(f"{color}{dibujo}{interfaz.RESET}")


def ejecutar_juego_supervitaminado():
    verificar_compatibilidad()
    introduccion()
    personaje = crear_personaje()

    escapo = False
    pacto = False

    while mod_jugador.esta_vivo(personaje) and personaje["habitacion_actual"] not in ("fin", "victoria", "pacto"):
        interfaz.limpiar_pantalla()
        interfaz.mostrar_hud_avanzado(personaje)

        sala = personaje["habitacion_actual"]
        renderizar_escena_grafica(sala, personaje.get("estado_mental", "ESTABLE"))

        # Chequeo de logro de cordura
        if personaje["turno"] >= 6 and personaje.get("estado_mental") == "ESTABLE":
            logros.desbloquear_logro("mente_de_titanio")
        if personaje.get("reliquias", 0) >= 2:
            logros.desbloquear_logro("coleccionista")

        if sala == "vestibulo":
            destino = narrativa.escena_vestibulo(personaje)
            if personaje.get("reliquias", 0) > 0:
                logros.desbloquear_logro("relojero_maestro")
        elif sala == "biblioteca":
            destino = narrativa.escena_biblioteca(personaje)
            logros.desbloquear_logro("erudito_alquimico")
        elif sala == "botica":
            destino = narrativa.escena_botica(personaje)
            if mod_jugador.tiene_item(personaje, "tonico"):
                logros.desbloquear_logro("quimico_experto")
        elif sala == "sotano":
            destino = narrativa.escena_sotano(personaje)
            logros.desbloquear_logro("desactivador")
        elif sala == "capilla":
            destino = narrativa.escena_capilla(personaje)
        elif sala == "desvan_ritual":
            destino = narrativa.escena_desvan_ritual(personaje)
        else:
            destino = "fin"

        personaje["habitacion_actual"] = destino

        if destino == "victoria":
            escapo = True
            break
        elif destino == "pacto":
            pacto = True
            logros.desbloquear_logro("pacto_oculto")
            break
        elif personaje["turno"] > 12:
            break

    # Pantalla final cinematográfica
    interfaz.limpiar_pantalla()
    interfaz.mostrar_hud_avanzado(personaje)
    cod_final, descripcion = narrativa.determinar_final(personaje, escapo, pacto)

    if cod_final == "victoria_legendaria":
        logros.desbloquear_logro("amanecer_triunfal")

    print(f"\n{interfaz.RED}╔═══════════════════════════════════════════════════════════════╗{interfaz.RESET}")
    print(f"{interfaz.RED}║{interfaz.RESET}                  {interfaz.BOLD}{interfaz.WHITE}CRÓNICA FINAL DE LA EXPEDICIÓN{interfaz.RESET}              {interfaz.RED}║{interfaz.RESET}")
    print(f"{interfaz.RED}╚═══════════════════════════════════════════════════════════════╝{interfaz.RESET}")
    print(f"\n{interfaz.BOLD}DESENLACE:{interfaz.RESET} {interfaz.YELLOW}{cod_final.upper()}{interfaz.RESET}\n")

    interfaz.escribir_lento(descripcion, velocidad=0.015, color=interfaz.CYAN)
    logros.mostrar_muro_logros()


if __name__ == "__main__":
    ejecutar_juego_supervitaminado()
