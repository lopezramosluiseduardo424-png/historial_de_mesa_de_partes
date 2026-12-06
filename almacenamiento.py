"""Guardado y carga de los expedientes en un archivo JSON."""
import json
import os

from expediente import Expediente

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO = os.path.join(CARPETA, "expedientes.json")
CAMPOS = ["codigo", "dni", "nombre", "asunto", "fecha"]


def guardar_archivo(expedientes, ruta=ARCHIVO):
    """Escribe todos los expedientes en el archivo."""
    datos = []

    for expediente in expedientes:
        datos.append(expediente.to_dict())

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def _item_valido(item):
    """True si el elemento leído tiene todos los campos como texto."""
    if not isinstance(item, dict):
        return False
    for campo in CAMPOS:
        if campo not in item or not isinstance(item[campo], str):
            return False
    return True


def cargar_archivo(ruta=ARCHIVO):
    """Lee el archivo y devuelve (lista_de_expedientes, cantidad_omitida).

    - Si el archivo no existe, devuelve una lista vacía.
    - Si el archivo está dañado, lo renombra a '.danado' (para no perder
      los datos) y devuelve una lista vacía.
    - Los elementos incompletos se omiten y se cuentan."""
    expedientes = []
    omitidos = 0

    if not os.path.exists(ruta):
        return expedientes, omitidos

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except (json.JSONDecodeError, UnicodeDecodeError):
        os.replace(ruta, ruta + ".danado")
        return expedientes, 1

    if not isinstance(datos, list):
        os.replace(ruta, ruta + ".danado")
        return expedientes, 1

    for item in datos:
        if _item_valido(item):
            expedientes.append(Expediente(
                item["codigo"],
                item["dni"],
                item["nombre"],
                item["asunto"],
                item["fecha"]
            ))
        else:
            omitidos += 1

    return expedientes, omitidos
