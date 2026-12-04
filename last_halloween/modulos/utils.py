import random


def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:

     while True:
        entrada = input(f"{mensaje} [{minimo}-{maximo}]: ").strip()
        try:
            numero = int(entrada)
            if minimo <= numero <= maximo:
                return numero
            print(f"Error el número debe entre{minimo} y {maximo}.")
        except ValueError:
            print("Error debes introducir un número entero ")

def leer_texto(
    mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False
) -> str:

    opciones_norm = (
        [op.strip().lower() for op in opciones_validas]
        if opciones_validas is not None
        else None
    )

    while True:
        texto = input(mensaje).strip().lower()
        if not permitir_vacio and texto == "":
            print("Error  entrada no puede  vacía.")
            continue
        if opciones_norm is not None and texto not in opciones_norm:
            print(f"Opcion no valida. Opciones permitidas: {''.join(opciones_norm)}")
            continue
        return texto


def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:

    if valor_forzado is not None:
        return valor_forzado
    if cantidad <= 0:
        return 0
    if caras < 2:
        caras = 2

    total = 0
    for _ in range(cantidad):
        total += random.randint(1, caras)
    return total

