"""
Sistema de Logros Especiales: El Último Halloween.
Gamificación y registro de trofeos de la sesión.
"""

from . import interfaz

LOGROS_DISPONIBLES = {
    "primer_paso": {
        "titulo": "🕯️ Cruzar el Umbral",
        "descripcion": "Entra a la Mansión del Cuervo en la última noche de noviembre."
    },
    "relojero_maestro": {
        "titulo": "🕰️ Tiempo Prestado",
        "descripcion": "Resuelve la aritmética modular del reloj de péndulo."
    },
    "erudito_alquimico": {
        "titulo": "📜 El Grimorio de Raven",
        "descripcion": "Descifra el anagrama oculto en la biblioteca."
    },
    "quimico_experto": {
        "titulo": "🧪 Esencia Vital",
        "descripcion": "Obtén un tónico reconstituyente en la botica."
    },
    "desactivador": {
        "titulo": "⚡ Pulso de Cirujano",
        "descripcion": "Desactiva con éxito la trampa de calderas en el sótano."
    },
    "cazador_de_sombras": {
        "titulo": "🗡️ Debilidad Arcano",
        "descripcion": "Vence a un adversario explotando su debilidad específica."
    },
    "mente_de_titanio": {
        "titulo": "🧠 Cordura Intacta",
        "descripcion": "Mantén tu estado mental ESTABLE durante la exploración."
    },
    "coleccionista": {
        "titulo": "🔮 Reliquias del Cuervo",
        "descripcion": "Recupera 2 o más reliquias arcanas de la mansión."
    },
    "pacto_oculto": {
        "titulo": "👁️ Siervo de la Niebla",
        "descripcion": "Acepta el pacto prohibido con las sombras."
    },
    "amanecer_triunfal": {
        "titulo": "☀️ La Luz de Diciembre",
        "descripcion": "Consigue la Victoria Legendaria antes del solsticio."
    }
}

_logros_desbloqueados = set()


def desbloquear_logro(clave: str):
    """
    Desbloquea una insignia si aún no se ha obtenido y muestra la notificación visual.
    """
    if clave in LOGROS_DISPONIBLES and clave not in _logros_desbloqueados:
        _logros_desbloqueados.add(clave)
        logro = LOGROS_DISPONIBLES[clave]

        print(f"\n{interfaz.YELLOW}★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★{interfaz.RESET}")
        print(f"{interfaz.YELLOW}★  ¡LOGRO DESBLOQUEADO! {interfaz.BOLD}{logro['titulo']}{interfaz.RESET}")
        print(f"{interfaz.YELLOW}★  {interfaz.WHITE}{logro['descripcion']}{interfaz.RESET}")
        print(f"{interfaz.YELLOW}★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★{interfaz.RESET}\n")
        interfaz.reproducir_beep()


def mostrar_muro_logros():
    """Imprime el hall de logros y el progreso alcanzado."""
    print(f"\n{interfaz.CYAN}═════════════════════════════════════════════════════════════════{interfaz.RESET}")
    print(f"{interfaz.BOLD}{interfaz.YELLOW}              HALL DE LOGROS: EL ÚLTIMO HALLOWEEN{interfaz.RESET}")
    print(f"{interfaz.CYAN}═════════════════════════════════════════════════════════════════{interfaz.RESET}")

    total = len(LOGROS_DISPONIBLES)
    conseguidos = len(_logros_desbloqueados)

    for clave, datos in LOGROS_DISPONIBLES.items():
        if clave in _logros_desbloqueados:
            estado = f"{interfaz.GREEN}[DESBLOQUEADO]{interfaz.RESET}"
            icono = datos['titulo']
        else:
            estado = f"{interfaz.DIM}[BLOQUEADO]{interfaz.RESET}"
            icono = f"{interfaz.DIM}{datos['titulo']}{interfaz.RESET}"

        print(f" {estado} {icono}")
        print(f"    {interfaz.DIM}-> {datos['descripcion']}{interfaz.RESET}")

    porcentaje = int((conseguidos / total) * 100) if total > 0 else 0
    print(f"\nProgreso: {interfaz.BOLD}{conseguidos}/{total} logros ({porcentaje}% completado){interfaz.RESET}")
    print(f"{interfaz.CYAN}═════════════════════════════════════════════════════════════════{interfaz.RESET}\n")
