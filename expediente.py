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
