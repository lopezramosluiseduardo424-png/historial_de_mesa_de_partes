"""Mesa de Partes Digital (todo en un solo archivo).

Ejecutar:  python mesa_partes_completo.py
"""
import json
import os


# ============================================================
# CLASE EXPEDIENTE: representa un trámite
# ============================================================

class Expediente:
    """Representa un expediente (un trámite) de la mesa de partes."""

    def __init__(self, codigo, dni, nombre, asunto, fecha):
        self.codigo = codigo
        self.dni = dni
        self.nombre = nombre
        self.asunto = asunto
        self.fecha = fecha

    def mostrar(self):
        """Imprime la ficha del expediente."""
        print("\n---------------------------")
        print(f"Código : {self.codigo}")
        print(f"DNI    : {self.dni}")
        print(f"Nombre : {self.nombre}")
        print(f"Asunto : {self.asunto}")
        print(f"Fecha  : {self.fecha}")
        print("---------------------------")

    def to_dict(self):
        """Convierte el expediente en un diccionario (para guardarlo en JSON)."""
        return {
            "codigo": self.codigo,
            "dni": self.dni,
            "nombre": self.nombre,
            "asunto": self.asunto,
            "fecha": self.fecha
        }


# ============================================================
# VALIDACIONES: revisan los datos que ingresa el ciudadano (cadenas)
# ============================================================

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


# ============================================================
# ALGORITMOS: búsqueda y ordenamiento hechos a mano
# ============================================================

def buscar_lineal(expedientes, codigo):
    """Recorre la lista de principio a fin.
    Devuelve la posición del expediente o -1 si no existe."""
    for i in range(len(expedientes)):
        if expedientes[i].codigo == codigo:
            return i
    return -1


# ----- Claves de ordenamiento: qué dato se compara -----

def clave_codigo(expediente):
    return expediente.codigo.lower()


def clave_nombre(expediente):
    return expediente.nombre.lower()


def clave_fecha(expediente):
    """Convierte dd/mm/aaaa en aaaa/mm/dd para que el orden sea cronológico."""
    f = expediente.fecha
    return f[6:10] + f[3:5] + f[0:2]


def _va_despues(a, b, ascendente):
    """True si el valor 'a' debe quedar después del valor 'b'."""
    if ascendente:
        return a > b
    return a < b


def ordenar_insercion(expedientes, clave, ascendente=True):
    """Ordenamiento por INSERCIÓN (estable). Modifica la lista original.
    'clave' es la función que indica por qué dato se ordena."""
    for i in range(1, len(expedientes)):
        actual = expedientes[i]
        valor = clave(actual)
        j = i - 1
        while j >= 0 and _va_despues(clave(expedientes[j]), valor, ascendente):
            expedientes[j + 1] = expedientes[j]
            j -= 1
        expedientes[j + 1] = actual


# ============================================================
# ALMACENAMIENTO: guardar y cargar el archivo JSON
# ============================================================

try:
    CARPETA = os.path.dirname(os.path.abspath(__file__))
except NameError:
    CARPETA = os.getcwd()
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


# ============================================================
# CLASE MESAPARTES: registrar, buscar, listar, ordenar y eliminar
# ============================================================

class MesaPartes:
    """Administra los expedientes: registrar, buscar, listar, ordenar y eliminar."""

    def __init__(self, ruta=ARCHIVO):
        self.ruta = ruta
        self.expedientes, omitidos = cargar_archivo(ruta)
        if omitidos > 0:
            print(f"Aviso: se omitieron {omitidos} registros dañados del archivo.")

    def guardar(self):
        guardar_archivo(self.expedientes, self.ruta)

    def registrar(self):

        print("\n=== REGISTRO DE EXPEDIENTE ===")

        codigo = limpiar_texto(input("Código: ")).upper()

        if not validar_codigo(codigo, self.expedientes):
            print("Código inválido o ya registrado (use 3 a 20 letras, números o guion).")
            return

        dni = limpiar_texto(input("DNI: "))

        if not validar_dni(dni):
            print("DNI inválido (deben ser 8 dígitos).")
            return

        nombre = limpiar_texto(input("Nombre del ciudadano: "))

        if not validar_nombre(nombre):
            print("Nombre inválido (solo letras y espacios, mínimo 3 caracteres).")
            return
        nombre = nombre.title()

        asunto = limpiar_texto(input("Asunto: ").replace("|", "/"))

        if not validar_asunto(asunto):
            print("Asunto inválido (mínimo 5 caracteres).")
            return

        fecha = input("Fecha (dd/mm/aaaa): ").strip()

        if not validar_fecha(fecha):
            print("Fecha inválida (use el formato dd/mm/aaaa).")
            return

        expediente = Expediente(
            codigo,
            dni,
            nombre,
            asunto,
            fecha
        )

        self.expedientes.append(expediente)

        self.guardar()

        print("✅ Expediente registrado correctamente.")

    def buscar(self):

        codigo = input("Ingrese código: ").strip().upper()

        posicion = buscar_lineal(self.expedientes, codigo)

        if posicion == -1:
            print("No existe el expediente.")
        else:
            self.expedientes[posicion].mostrar()

    def listar(self):

        if len(self.expedientes) == 0:
            print("No existen expedientes registrados.")
            return

        print("\n=== LISTA DE EXPEDIENTES ===")

        for expediente in self.expedientes:
            expediente.mostrar()

    def ordenar(self):

        if len(self.expedientes) == 0:
            print("No existen expedientes para ordenar.")
            return

        print("\nOrdenar por:")
        print("1. Código")
        print("2. Nombre")
        print("3. Fecha")
        criterio = input("Seleccione criterio: ").strip()

        if criterio == "2":
            clave = clave_nombre
        elif criterio == "3":
            clave = clave_fecha
        else:
            clave = clave_codigo

        sentido = input("1. Ascendente  2. Descendente: ").strip()
        ascendente = sentido != "2"

        ordenar_insercion(self.expedientes, clave, ascendente)

        self.guardar()

        print("✅ Expedientes ordenados correctamente.")

    def eliminar(self):

        codigo = input("Código a eliminar: ").strip().upper()

        posicion = buscar_lineal(self.expedientes, codigo)

        if posicion == -1:
            print("Expediente no encontrado.")
            return

        self.expedientes.pop(posicion)

        self.guardar()

        print("✅ Expediente eliminado.")


# ============================================================
# MENÚ PRINCIPAL
# ============================================================

def menu(sistema):

    opcion = ""

    while opcion != "6":

        print("\n")
        print("=" * 40)
        print(" MESA DE PARTES DIGITAL")
        print("=" * 40)
        print("1. Registrar expediente")
        print("2. Buscar expediente")
        print("3. Listar expedientes")
        print("4. Ordenar expedientes")
        print("5. Eliminar expediente")
        print("6. Salir")
        print("=" * 40)

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            sistema.registrar()

        elif opcion == "2":
            sistema.buscar()

        elif opcion == "3":
            sistema.listar()

        elif opcion == "4":
            sistema.ordenar()

        elif opcion == "5":
            sistema.eliminar()

        elif opcion == "6":
            print("Sistema finalizado.")

        else:
            print("Opción inválida.")


# Programa principal
if __name__ == "__main__":
    sistema = MesaPartes()
    menu(sistema)
