# modelo.py - Caso 18: Laboratorio de Física
# El modelo NO usa print ni input: cuando algo falla lanza raise ValueError
# y la vista decide cómo mostrar el mensaje.


class Equipo:
    def __init__(self, codigo, nombre, marca, unidades):
        self.codigo = codigo
        self.nombre = nombre
        self.marca = marca
        self.unidades = unidades

    def prestar(self, cantidad):
        """Descuenta unidades del equipo. Lanza ValueError si no se puede."""
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que cero.")
        if cantidad > self.unidades:
            raise ValueError(f"solo hay {self.unidades} unidades.")
        self.unidades -= cantidad


class GestorEquipo:
    """Guarda la lista de equipos y tiene un método por cada opción del menú."""

    def __init__(self):
        # Mismos datos iniciales de la Unidad 1
        self.equipos = [
            Equipo(1, "Multímetro", "Fluke", 10),
            Equipo(2, "Osciloscopio", "Rigol", 4),
        ]

    def registrar(self, nombre, marca, unidades):
        if nombre.strip() == "":
            raise ValueError("escriba el campo «Nombre».")
        if marca.strip() == "":
            raise ValueError("escriba el campo «Marca».")
        if unidades <= 0:
            raise ValueError("las unidades deben ser mayores que cero.")
        nuevo = Equipo(len(self.equipos) + 1, nombre.strip(), marca.strip(), unidades)
        self.equipos.append(nuevo)
        return nuevo

    def buscar(self, codigo):
        for objeto in self.equipos:
            if objeto.codigo == codigo:
                return objeto
        raise ValueError("no existe ese código.")

    def prestar(self, codigo, cantidad):
        objeto = self.buscar(codigo)
        objeto.prestar(cantidad)
        return objeto
