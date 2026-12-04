
def _acotar(valor: int, minimo: int, maximo: int) -> int:
    if valor < minimo:
        return minimo
    if valor > maximo:
        return maximo
    return valor


def calcular_estado_mental(cordura: int, vida: int) -> str:
   
    if cordura <= 0 or vida <= 0:
        return "CATATONICO"
    if cordura < 35 or (cordura < 50 and vida < 30):
        return "PARANOICO"
    if cordura < 70 or vida < 45:
        return "INQUIETO"
    return "ESTABLE"


def crear_jugador(nombre: str, arquetipo: str = "detective") -> dict:
   
    perfiles = {
        "detective": (110, 90, ["linterna", "cuaderno"]),
        "ocultista": (85, 120, ["amuleto", "vela_negra"]),
        "medico": (100, 100, ["botiquin", "bisturi"]),
    }

    clave = arquetipo.strip().lower() if isinstance(arquetipo, str) else "detective"
    if clave not in perfiles:
        clave = "detective"

    vida_max, cordura_max, equipo_base = perfiles[clave]

    return {
        "nombre": nombre,
        "arquetipo": clave,
        "vida": vida_max,
        "vida_max": vida_max,
        "cordura": cordura_max,
        "cordura_max": cordura_max,
        "estado_mental": calcular_estado_mental(cordura_max, vida_max),
        "inventario": list(equipo_base),
        "turno": 1,
        "reliquias": 0,
        "habitacion_actual": "vestibulo",
    }


def modificar_vida(jugador: dict, cantidad: int) -> int:
   
    jugador["vida"] = _acotar(jugador["vida"] + cantidad, 0, jugador["vida_max"])
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["vida"]


def modificar_cordura(jugador: dict, cantidad: int, tiene_luz: bool = False) -> int:
   
    variacion = cantidad
    if variacion < 0:
        if tiene_luz:
            variacion = int(variacion / 2)
        if jugador["turno"] % 3 == 0:
            variacion -= 4

    jugador["cordura"] = _acotar(jugador["cordura"] + variacion, 0, jugador["cordura_max"])
    jugador["estado_mental"] = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["cordura"]


def agregar_item(jugador: dict, item: str, limite: int = 4) -> bool:
    
    if not isinstance(item, str):
        return False
    nombre_item = item.strip().lower()
    mochila = jugador["inventario"]

    if nombre_item == "" or len(mochila) >= limite or nombre_item in mochila:
        return False

    mochila.append(nombre_item)
    return True


def eliminar_item(jugador: dict, item: str) -> bool:
   
    if not isinstance(item, str):
        return False
    nombre_item = item.strip().lower()
    if nombre_item in jugador["inventario"]:
        jugador["inventario"].remove(nombre_item)
        return True
    return False


def tiene_item(jugador: dict, item: str) -> bool:

    if not isinstance(item, str):
        return False
    return item.strip().lower() in jugador["inventario"]


def usar_item(jugador: dict, item: str) -> str:
    
    if not isinstance(item, str):
        return "Objeto no válido."

    nombre_item = item.strip().lower()
    if not tiene_item(jugador, nombre_item):
        return f"No tienes '{nombre_item}' en tu inventario."

    efectos = {
        "botiquin": (35, 0, "Aplicas el botiquín (+35 Vida)."),
        "amuleto": (0, 30, "Empuñas el amuleto (+30 Cordura)."),
        "vela_negra": (15, 20, "Enciendes la vela negra (+15 Vida, +20 Cordura)."),
        "tonico": (20, 15, "Bebes el tónico (+20 Vida, +15 Cordura)."),
    }

    if nombre_item not in efectos:
        return f"El objeto '{nombre_item}' no se puede consumir."

    delta_vida, delta_cordura, texto = efectos[nombre_item]
    eliminar_item(jugador, nombre_item)
    if delta_vida != 0:
        modificar_vida(jugador, delta_vida)
    if delta_cordura != 0:
        modificar_cordura(jugador, delta_cordura)
    return texto


def esta_vivo(jugador: dict) -> bool:
   
    return jugador["vida"] > 0 and jugador["cordura"] > 0


def obtener_estado_formateado(jugador: dict) -> str:
   
    lista_objetos = ", ".join(jugador["inventario"]) if jugador["inventario"] else "Ninguno"
    lineas = [
        
        f"PERSONAJE: {jugador['nombre']} [{jugador['arquetipo'].upper()}]",
        f"SALUD: {jugador['vida']}/{jugador['vida_max']} | CORDURA: {jugador['cordura']}/{jugador['cordura_max']} ({jugador['estado_mental']})",
        f"TURNO: {jugador['turno']}/12 | SALA: {jugador['habitacion_actual']} | RELIQUIAS: {jugador['reliquias']}",
        f"MOCHILA: {lista_objetos}",
        
    ]
    return "\n".join(lineas)
