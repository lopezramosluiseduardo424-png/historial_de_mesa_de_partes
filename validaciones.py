"""Validaciones de los datos que ingresa el ciudadano.

Todas las funciones trabajan con cadenas de caracteres y devuelven
True si el dato es válido o False si no lo es.
"""


def limpiar_texto(texto):
    """Quita espacios al inicio, al final y los repetidos entre palabras."""
    return " ".join(texto.split())


def solo_digitos(texto):
    """True si la cadena no está vacía y solo tiene números (0-9)."""
    if len(texto) == 0:
        return False
    for caracter in texto:
        if caracter < "0" or caracter > "9":
            return False
    return True


def validar_codigo(codigo, expedientes):
    """El código debe tener de 3 a 20 caracteres (letras, números o guion)
    y no estar repetido."""
    if len(codigo) < 3 or len(codigo) > 20:
        return False

    for caracter in codigo:
        if not (caracter.isalnum() or caracter == "-"):
            return False

    for expediente in expedientes:
        if expediente.codigo == codigo:
            return False

    return True


def validar_dni(dni):
    """El DNI debe tener exactamente 8 dígitos."""
    return len(dni) == 8 and solo_digitos(dni)


def validar_nombre(nombre):
    """El nombre debe tener de 3 a 60 caracteres, solo letras y espacios."""
    if len(nombre) < 3 or len(nombre) > 60:
        return False
    for caracter in nombre:
        if not (caracter.isalpha() or caracter == " "):
            return False
    return True


def validar_asunto(asunto):
    """El asunto debe tener de 5 a 200 caracteres."""
    return 5 <= len(asunto) <= 200


def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0


def validar_fecha(fecha):
    """Fecha en formato dd/mm/aaaa con día y mes coherentes
    (considera los años bisiestos)."""
    if len(fecha) != 10 or fecha[2] != "/" or fecha[5] != "/":
        return False

    dia_txt = fecha[0:2]
    mes_txt = fecha[3:5]
    anio_txt = fecha[6:10]

    if not (solo_digitos(dia_txt) and solo_digitos(mes_txt) and solo_digitos(anio_txt)):
        return False

    dia = int(dia_txt)
    mes = int(mes_txt)
    anio = int(anio_txt)

    if anio < 1900 or mes < 1 or mes > 12:
        return False

    if es_bisiesto(anio):
        febrero = 29
    else:
        febrero = 28
    dias_por_mes = [31, febrero, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    return 1 <= dia <= dias_por_mes[mes - 1]
