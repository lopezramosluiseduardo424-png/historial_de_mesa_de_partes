"""Pruebas del prototipo. Ejecutar:  python pruebas.py

Cada caso compara el resultado ESPERADO con el OBTENIDO.
Los datos son de ejemplo: agregue casos con los datos reales de su observación."""
import builtins
import contextlib
import io
import os
import tempfile

import algoritmos
import almacenamiento
import validaciones
from expediente import Expediente
from mesa_partes import MesaPartes


def ruta_temporal(nombre="expedientes.json"):
    return os.path.join(tempfile.mkdtemp(), nombre)


def mesa_con_datos():
    mesa = MesaPartes(ruta_temporal())
    mesa.expedientes = [
        Expediente("EXP-003", "45871236", "Carmen Rojas", "Certificado de numeracion", "15/01/2027"),
        Expediente("EXP-001", "70234518", "Ana Perez", "Licencia de funcionamiento", "05/03/2026"),
        Expediente("EXP-002", "09876543", "Luis Carranza", "Recojo de residuos", "20/12/2026"),
    ]
    return mesa


def con_entradas(entradas, funcion):
    """Ejecuta 'funcion' simulando que el usuario escribe las 'entradas'."""
    cola = list(entradas)
    original = builtins.input
    builtins.input = lambda mensaje="": cola.pop(0)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            funcion()
    finally:
        builtins.input = original


def v(esperado, funcion, *args):
    obtenido = funcion(*args)
    return str(esperado), str(obtenido), obtenido == esperado


def codigos(mesa):
    return [e.codigo for e in mesa.expedientes]


def caso_ordenar(clave, ascendente, esperado):
    mesa = mesa_con_datos()
    algoritmos.ordenar_insercion(mesa.expedientes, clave, ascendente)
    return str(esperado), str(codigos(mesa)), codigos(mesa) == esperado


def caso_ordenar_vacio():
    lista = []
    algoritmos.ordenar_insercion(lista, algoritmos.clave_codigo)
    return "[]", str(lista), lista == []


def caso_buscar(codigo, esperado):
    posicion = algoritmos.buscar_lineal(mesa_con_datos().expedientes, codigo)
    return str(esperado), str(posicion), posicion == esperado


def registrar_con(entradas, mesa=None):
    mesa = mesa if mesa is not None else MesaPartes(ruta_temporal())
    con_entradas(entradas, mesa.registrar)
    return mesa


def caso_registro_valido():
    mesa = registrar_con(["exp-010", "45871236", "  ana   perez ", "Licencia de funcionamiento", "05/03/2026"])
    e = mesa.expedientes[0]
    obtenido = e.codigo + " / " + e.nombre
    return "EXP-010 / Ana Perez", obtenido, obtenido == "EXP-010 / Ana Perez"


def caso_registro_rechazado(entradas, motivo):
    mesa = registrar_con(entradas)
    return "0 registrados (" + motivo + ")", str(len(mesa.expedientes)) + " registrados", len(mesa.expedientes) == 0


def caso_codigo_repetido():
    mesa = mesa_con_datos()
    registrar_con(["exp-001", "45871236", "Ana Perez", "Asunto de prueba", "05/03/2026"], mesa)
    return "3 expedientes", str(len(mesa.expedientes)) + " expedientes", len(mesa.expedientes) == 3


def caso_eliminar(codigo, esperado_cantidad):
    mesa = mesa_con_datos()
    con_entradas([codigo], mesa.eliminar)
    return str(esperado_cantidad) + " expedientes", str(len(mesa.expedientes)) + " expedientes", len(mesa.expedientes) == esperado_cantidad


def caso_ordenar_menu_guarda():
    mesa = mesa_con_datos()
    con_entradas(["2", "1"], mesa.ordenar)       # por nombre, ascendente
    guardados, _ = almacenamiento.cargar_archivo(mesa.ruta)
    nombres = [e.nombre for e in guardados]
    esperado = ["Ana Perez", "Carmen Rojas", "Luis Carranza"]
    return str(esperado), str(nombres), nombres == esperado


def caso_guardar_cargar():
    mesa = mesa_con_datos()
    almacenamiento.guardar_archivo(mesa.expedientes, mesa.ruta)
    leidos, omitidos = almacenamiento.cargar_archivo(mesa.ruta)
    igual = [e.to_dict() for e in leidos] == [e.to_dict() for e in mesa.expedientes]
    return "3 iguales, 0 omitidos", str(len(leidos)) + " leidos, " + str(omitidos) + " omitidos", igual and omitidos == 0


def caso_archivo_inexistente():
    leidos, omitidos = almacenamiento.cargar_archivo(ruta_temporal("no_existe.json"))
    return "lista vacía", str(len(leidos)) + " leidos", leidos == [] and omitidos == 0


def caso_json_danado():
    ruta = ruta_temporal()
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("{ esto no es json")
    leidos, omitidos = almacenamiento.cargar_archivo(ruta)
    respaldo = os.path.exists(ruta + ".danado")
    return "lista vacía y respaldo creado", str(len(leidos)) + " leidos, respaldo=" + str(respaldo), leidos == [] and omitidos == 1 and respaldo


def caso_item_incompleto():
    ruta = ruta_temporal()
    with open(ruta, "w", encoding="utf-8") as f:
        f.write('[{"codigo": "A-1", "dni": "12345678", "nombre": "Ana", "asunto": "Prueba", "fecha": "01/01/2026"}, {"codigo": "A-2"}]')
    leidos, omitidos = almacenamiento.cargar_archivo(ruta)
    return "1 leído, 1 omitido", str(len(leidos)) + " leído, " + str(omitidos) + " omitido", len(leidos) == 1 and omitidos == 1


CASOS = [
    ("V1", "Código válido", lambda: v(True, validaciones.validar_codigo, "EXP-010", mesa_con_datos().expedientes)),
    ("V2", "Código vacío", lambda: v(False, validaciones.validar_codigo, "", [])),
    ("V3", "Código con espacio o símbolo", lambda: v(False, validaciones.validar_codigo, "EXP 01#", [])),
    ("V4", "Código repetido", lambda: v(False, validaciones.validar_codigo, "EXP-001", mesa_con_datos().expedientes)),
    ("V5", "DNI válido", lambda: v(True, validaciones.validar_dni, "45871236")),
    ("V6", "DNI con 7 dígitos", lambda: v(False, validaciones.validar_dni, "4587123")),
    ("V7", "DNI con letras", lambda: v(False, validaciones.validar_dni, "4587123A")),
    ("V8", "Nombre con tilde y ñ", lambda: v(True, validaciones.validar_nombre, "Ñusta Peña")),
    ("V9", "Nombre con número", lambda: v(False, validaciones.validar_nombre, "Ana 2")),
    ("V10", "Fecha válida", lambda: v(True, validaciones.validar_fecha, "05/03/2026")),
    ("V11", "29/02 en año bisiesto", lambda: v(True, validaciones.validar_fecha, "29/02/2028")),
    ("V12", "29/02 en año no bisiesto", lambda: v(False, validaciones.validar_fecha, "29/02/2026")),
    ("V13", "Mes 13", lambda: v(False, validaciones.validar_fecha, "10/13/2026")),
    ("V14", "Formato aaaa-mm-dd", lambda: v(False, validaciones.validar_fecha, "2026-03-05")),
    ("V15", "Asunto muy corto", lambda: v(False, validaciones.validar_asunto, "hola")),
    ("V16", "Limpiar espacios", lambda: v("Ana Perez", validaciones.limpiar_texto, "  Ana    Perez ")),
    ("O1", "Ordenar por código ascendente", lambda: caso_ordenar(algoritmos.clave_codigo, True, ["EXP-001", "EXP-002", "EXP-003"])),
    ("O2", "Ordenar por código descendente", lambda: caso_ordenar(algoritmos.clave_codigo, False, ["EXP-003", "EXP-002", "EXP-001"])),
    ("O3", "Ordenar por nombre", lambda: caso_ordenar(algoritmos.clave_nombre, True, ["EXP-001", "EXP-003", "EXP-002"])),
    ("O4", "Ordenar por fecha (cronológico)", lambda: caso_ordenar(algoritmos.clave_fecha, True, ["EXP-001", "EXP-002", "EXP-003"])),
    ("O5", "Ordenar lista vacía", caso_ordenar_vacio),
    ("O6", "Ordenar desde el menú y guardar", caso_ordenar_menu_guarda),
    ("B1", "Buscar código existente", lambda: caso_buscar("EXP-002", 2)),
    ("B2", "Buscar código inexistente", lambda: caso_buscar("EXP-099", -1)),
    ("R1", "Registro válido (limpia y capitaliza)", caso_registro_valido),
    ("R2", "Registro con DNI inválido", lambda: caso_registro_rechazado(["exp-010", "123", "Ana Perez", "Asunto de prueba", "05/03/2026"], "DNI")),
    ("R3", "Registro con fecha inválida", lambda: caso_registro_rechazado(["exp-010", "45871236", "Ana Perez", "Asunto de prueba", "31/04/2026"], "fecha")),
    ("R4", "Registro con nombre inválido", lambda: caso_registro_rechazado(["exp-010", "45871236", "123", "Asunto de prueba", "05/03/2026"], "nombre")),
    ("R5", "Registro con código repetido", caso_codigo_repetido),
    ("E1", "Eliminar expediente existente", lambda: caso_eliminar("exp-001", 2)),
    ("E2", "Eliminar expediente inexistente", lambda: caso_eliminar("EXP-099", 3)),
    ("A1", "Guardar y volver a cargar", caso_guardar_cargar),
    ("A2", "Archivo inexistente", caso_archivo_inexistente),
    ("A3", "Archivo JSON dañado", caso_json_danado),
    ("A4", "Registro incompleto se omite", caso_item_incompleto),
]


def main():
    aprobados = 0
    print("ID   Descripción".ljust(48) + "Esperado".ljust(36) + "Obtenido".ljust(36) + "Resultado")
    print("-" * 130)
    for id_caso, descripcion, funcion in CASOS:
        esperado, obtenido, paso = funcion()
        if paso:
            aprobados += 1
        print((id_caso.ljust(5) + descripcion).ljust(48) + esperado[:34].ljust(36) + obtenido[:34].ljust(36) + ("OK" if paso else "FALLA"))
    print("-" * 130)
    print("Casos aprobados: " + str(aprobados) + " de " + str(len(CASOS)))


if __name__ == "__main__":
    main()
