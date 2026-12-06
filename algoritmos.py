"""Algoritmos de búsqueda y ordenamiento hechos a mano
(sin usar sort() ni sorted() de Python)."""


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
