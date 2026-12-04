"""
Módulo de Renderizado e Interfaz de Usuario Supervitaminada.
Proporciona efectos ANSI de color, animación de tipeo, barras de estado visuales y distorsión psicológica.
"""

import sys
import time
import os
import random

# Códigos ANSI
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"

BG_RED = "\033[41m"
BG_BLACK = "\033[40m"


def limpiar_pantalla():
    """Limpia la terminal de forma compatible entre Windows y Unix."""
    os.system("cls" if os.name == "nt" else "clear")


def reproducir_beep():
    """Emite un timbre sonoro estándar de terminal."""
    try:
        sys.stdout.write("\a")
        sys.stdout.flush()
    except Exception:
        pass


def escribir_lento(texto: str, velocidad: float = 0.012, color: str = WHITE, salto_final: bool = True):
    """Imprime texto con efecto de máquina de escribir."""
    sys.stdout.write(color)
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(velocidad)
    sys.stdout.write(RESET)
    if salto_final:
        sys.stdout.write("\n")
    sys.stdout.flush()


def distorsionar_texto_paranoia(texto: str, estado_mental: str) -> str:
    """
    Aplica distorsión psicológica en tiempo real según el estado mental del jugador.
    """
    if estado_mental not in ("PARANOICO", "CATATONICO"):
        return texto

    glitch_caracteres = ["#", "@", "%", "!", "ø", "§", "¿", "†"]
    susurros = [" (no mires atrás) ", " (ellos te observan) ", " (la campana doblará) ", " (el velo cae) "]

    palabras = texto.split()
    resultado = []
    for palabra in palabras:
        if random.random() < 0.15:
            # Reemplaza una letra aleatoria
            idx = random.randint(0, len(palabra) - 1)
            char_glitch = random.choice(glitch_caracteres)
            palabra = palabra[:idx] + char_glitch + palabra[idx + 1:]
        resultado.append(palabra)

    distorsionado = " ".join(resultado)
    if random.random() < 0.35:
        distorsionado += f" {DIM}{RED}{random.choice(susurros)}{RESET}"
    return distorsionado


def generar_barra_progreso(actual: int, maximo: int, longitud: int = 14, color_lleno: str = GREEN) -> str:
    """Genera una barra visual de bloques tipo [████████░░░░] con color dinámico."""
    if maximo <= 0:
        maximo = 1
    actual = max(0, min(actual, maximo))
    porcentaje = actual / maximo
    bloques_llenos = int(porcentaje * longitud)
    bloques_vacios = longitud - bloques_llenos

    if porcentaje > 0.5:
        color = GREEN
    elif porcentaje > 0.25:
        color = YELLOW
    else:
        color = RED

    barra = f"{color}{'█' * bloques_llenos}{DIM}{'░' * bloques_vacios}{RESET}"
    return f"[{barra}] {color}{actual:3d}/{maximo:3d}{RESET}"


def mostrar_hud_avanzado(jugador: dict):
    """Dibuja un panel superior HUD con las estadísticas del jugador con estética gótica."""
    nombre = jugador.get("nombre", "Desconocido")
    arquetipo = jugador.get("arquetipo", "Investigador").capitalize()
    vida = jugador.get("vida", 0)
    vida_max = jugador.get("vida_max", 100)
    cordura = jugador.get("cordura", 0)
    cordura_max = jugador.get("cordura_max", 100)
    estado = jugador.get("estado_mental", "ESTABLE")
    turno = jugador.get("turno", 1)
    reliquias = jugador.get("reliquias", 0)
    inventario = jugador.get("inventario", [])

    color_estado = {
        "ESTABLE": f"{GREEN}{BOLD}ESTABLE{RESET}",
        "INQUIETO": f"{YELLOW}{BOLD}INQUIETO{RESET}",
        "PARANOICO": f"{MAGENTA}{BOLD}PARANOICO{RESET}",
        "CATATONICO": f"{RED}{BOLD}CATATÓNICO{RESET}"
    }.get(estado, f"{WHITE}{estado}{RESET}")

    barra_hp = generar_barra_progreso(vida, vida_max, longitud=12, color_lleno=RED)
    barra_san = generar_barra_progreso(cordura, cordura_max, longitud=12, color_lleno=CYAN)

    inv_str = ", ".join(inventario) if inventario else f"{DIM}(mochila vacía){RESET}"

    ancho = 72
    borde_sup = f"{CYAN}╔{'═' * (ancho - 2)}╗{RESET}"
    borde_inf = f"{CYAN}╚{'═' * (ancho - 2)}╝{RESET}"
    separador = f"{CYAN}╟{'─' * (ancho - 2)}╢{RESET}"

    print(borde_sup)
    print(f"{CYAN}║{RESET} {BOLD}{WHITE}EXPEDICIÓN:{RESET} {YELLOW}{nombre:<14}{RESET} | {BOLD}{WHITE}ROL:{RESET} {WHITE}{arquetipo:<11}{RESET} | {BOLD}{WHITE}TURNO:{RESET} {turno:02d}/12 | {BOLD}{YELLOW}RELIQUIAS:{RESET} {reliquias} {CYAN}║{RESET}")
    print(separador)
    print(f"{CYAN}║{RESET}  {BOLD}{RED}SALUD:  {RESET} {barra_hp:<26}  {BOLD}{CYAN}CORDURA:{RESET} {barra_san:<26} {CYAN}║{RESET}")
    print(separador)
    print(f"{CYAN}║{RESET}  {BOLD}{WHITE}ESTADO MENTAL:{RESET} {color_estado:<22} | {BOLD}{WHITE}MOCHILA:{RESET} {inv_str:<30} {CYAN}║{RESET}")
    print(borde_inf)
