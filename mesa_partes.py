from expediente import Expediente
import validaciones
import algoritmos
import almacenamiento


class MesaPartes:
    """Administra los expedientes: registrar, buscar, listar, ordenar y eliminar."""

    def __init__(self, ruta=almacenamiento.ARCHIVO):
        self.ruta = ruta
        self.expedientes, omitidos = almacenamiento.cargar_archivo(ruta)
        if omitidos > 0:
            print(f"Aviso: se omitieron {omitidos} registros dañados del archivo.")

    def guardar(self):
        almacenamiento.guardar_archivo(self.expedientes, self.ruta)

    def registrar(self):

        print("\n=== REGISTRO DE EXPEDIENTE ===")

        codigo = validaciones.limpiar_texto(input("Código: ")).upper()

        if not validaciones.validar_codigo(codigo, self.expedientes):
            print("Código inválido o ya registrado (use 3 a 20 letras, números o guion).")
            return

        dni = validaciones.limpiar_texto(input("DNI: "))

        if not validaciones.validar_dni(dni):
            print("DNI inválido (deben ser 8 dígitos).")
            return

        nombre = validaciones.limpiar_texto(input("Nombre del ciudadano: "))

        if not validaciones.validar_nombre(nombre):
            print("Nombre inválido (solo letras y espacios, mínimo 3 caracteres).")
            return
        nombre = nombre.title()

        asunto = validaciones.limpiar_texto(input("Asunto: ").replace("|", "/"))

        if not validaciones.validar_asunto(asunto):
            print("Asunto inválido (mínimo 5 caracteres).")
            return

        fecha = input("Fecha (dd/mm/aaaa): ").strip()

        if not validaciones.validar_fecha(fecha):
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

        posicion = algoritmos.buscar_lineal(self.expedientes, codigo)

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
            clave = algoritmos.clave_nombre
        elif criterio == "3":
            clave = algoritmos.clave_fecha
        else:
            clave = algoritmos.clave_codigo

        sentido = input("1. Ascendente  2. Descendente: ").strip()
        ascendente = sentido != "2"

        algoritmos.ordenar_insercion(self.expedientes, clave, ascendente)

        self.guardar()

        print("✅ Expedientes ordenados correctamente.")

    def eliminar(self):

        codigo = input("Código a eliminar: ").strip().upper()

        posicion = algoritmos.buscar_lineal(self.expedientes, codigo)

        if posicion == -1:
            print("Expediente no encontrado.")
            return

        self.expedientes.pop(posicion)

        self.guardar()

        print("✅ Expediente eliminado.")
