from mesa_partes import MesaPartes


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
