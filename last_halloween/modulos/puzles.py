def calcular_hora_reloj





def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    return ((hora_actual - 1 + horas_a_sumar) % 12) + 1


def evaluar_codigo_caja_fuerte(intento: str, codigo_secreto: str) -> tuple:
    if len(intento) != len(codigo_secreto):
        return (0, 0)

    aciertos_posicion = 0
    restantes_intento = []
    restantes_secreto = []

   
    for dig_i, dig_s in zip(intento, codigo_secreto):
        if dig_i == dig_s:
            aciertos_posicion += 1
        else:
            restantes_intento.append(dig_i)
            restantes_secreto.append(dig_s)

    
    aciertos_fuera_posicion = 0
    for dig in restantes_intento:
        if dig in restantes_secreto:
            aciertos_fuera_posicion += 1
            restantes_secreto.remove(dig)

    return (aciertos_posicion, aciertos_fuera_posicion)


def evaluar_proximidad_ritual(codigo_secreto: int, intento: int) -> str:
    if codigo_secreto == intento:
        return "EXACTO"

    diferencia = abs(codigo_secreto - intento)
    proximidad = "ARDIENDO" if diferencia <= 15 else "FRIO"
    direccion = "MAYOR" if codigo_secreto > intento else "MENOR"

    return f"{proximidad}_{direccion}"


def verificar_palabra_clave(intento: str, solucion: str) -> bool:
    return intento.strip().lower() == solucion.strip().lower()


def desactivar_mecanismo(opcion_elegida: str, opciones_seguras: list) -> bool:
    opciones_normalizadas = [op.lower() for op in opciones_seguras]
    return opcion_elegida.strip().lower() in opciones_normalizadas
