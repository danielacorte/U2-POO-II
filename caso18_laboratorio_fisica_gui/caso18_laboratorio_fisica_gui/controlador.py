# controlador.py - conecta cada botón con un método (señal -> slot)


class Controlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.vista.btn_registrar.clicked.connect(self.registrar)   # antes: opción 1
        self.vista.btn_prestar.clicked.connect(self.prestar)       # antes: opción 3
        self.vista.btn_grafico.clicked.connect(self.ver_grafico)
        self.vista.mostrar(self.modelo.equipos)                    # antes: opción 2

    def registrar(self):
        try:
            nombre, marca, unidades = self.vista.pedir_registro()
            nuevo = self.modelo.registrar(nombre, marca, unidades)
            self.vista.mostrar(self.modelo.equipos)
            self.vista.limpiar_registro()
            self.vista.mensaje(f"Registrado con el código {nuevo.codigo}.")
        except ValueError as e:
            self.vista.error(str(e))

    def prestar(self):
        try:
            codigo, cantidad = self.vista.pedir_operacion()
            objeto = self.modelo.buscar(codigo)
            if not self.vista.confirmar(
                    f"«{objeto.nombre}» · cantidad: {cantidad}\n¿Confirma la operación «Prestar»?"):
                return
            objeto = self.modelo.prestar(codigo, cantidad)
            self.vista.mostrar(self.modelo.equipos)
            self.vista.mensaje(f"Listo. Quedan {objeto.unidades} unidades.")
        except ValueError as e:
            self.vista.error(str(e))

    def ver_grafico(self):
        self.vista.mostrar_grafico(self.modelo.equipos)
