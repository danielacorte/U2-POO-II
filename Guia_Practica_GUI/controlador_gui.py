class ControladorGUI:
    """Controlador: recibe los clics, usa el modelo y le dice a la vista qué mostrar."""

    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        vista.controlador = self
        vista.btn_registrar.clicked.connect(self.guardar_equipo)
        vista.btn_limpiar_equipo.clicked.connect(vista.limpiar_equipo)
        vista.btn_prestar.clicked.connect(self.prestar)
        vista.btn_limpiar_prestamo.clicked.connect(vista.limpiar_prestamo)
        vista.btn_devolver.clicked.connect(self.devolver)
        vista.btn_buscar.clicked.connect(self.buscar)
        vista.txt_buscar.returnPressed.connect(self.buscar)
        vista.btn_ver_todos.clicked.connect(self.ver_todos)
        vista.tabs.currentChanged.connect(lambda _: self.actualizar_reporte())
        self.refrescar()
        self.vista.mostrar_estado(self._total())

    def _total(self):
        return f"Total: {len(self.modelo.listaEquipos)} equipos · {len(self.modelo.listaPrestamos)} préstamos"

    def refrescar(self):
        self.vista.mostrar_equipos(self.modelo.listaEquipos)
        self.vista.mostrar_combo(self.modelo.listaEquipos)
        self.vista.mostrar_prestamos(self.modelo.listaPrestamos)
        self.actualizar_reporte()

    def actualizar_reporte(self):
        self.vista.mostrar_reporte(self.modelo.reporte())

    def guardar_equipo(self):
        tipo, valor, disponibles = self.vista.datos_equipo()
        errores = self.modelo.validar_equipo(tipo, valor, disponibles)  # el modelo valida
        self.vista.marcar_errores([c for c, _ in errores])
        if errores:
            self.vista.mostrar_estado(errores[0][1], True)
            return
        equipo = self.modelo.registrar(tipo, valor, disponibles)  # el modelo registra
        self.modelo.guardar()
        self.vista.limpiar_equipo()
        self.refrescar()
        self.vista.mostrar_estado(f"Guardado: {equipo.tipo} (código {equipo.codigo}) · {self._total()}")

    def prestar(self):
        codigo, cantidad, estudiante = self.vista.datos_prestamo()
        errores = self.modelo.validar_prestamo(codigo, cantidad, estudiante)
        self.vista.marcar_errores([c for c, _ in errores])
        if errores:
            self.vista.mostrar_estado(errores[0][1], True)
            return
        prestamo = self.modelo.prestar(codigo, cantidad, estudiante)
        equipo = self.modelo.buscar_codigo(codigo)
        self.modelo.guardar()
        self.vista.limpiar_prestamo()
        self.refrescar()
        self.vista.mostrar_estado(
            f"Préstamo N.º {prestamo.numero} registrado. Quedan {equipo.disponibles} equipos · {self._total()}")

    def devolver(self):
        numero = self.vista.numero_prestamo_seleccionado()
        if numero is None:
            return
        if not self.vista.confirmar(f"¿Devolver/anular el préstamo N.º {numero}?"):
            return
        try:
            texto = self.modelo.anular(numero)
        except ValueError as error:
            self.vista.mostrar_aviso("No se pudo anular", str(error))
            return
        self.modelo.guardar()
        self.refrescar()
        self.vista.mostrar_estado(f"{texto} · {self._total()}")

    def buscar(self):
        try:
            self.vista.mostrar_equipos(self.modelo.buscar_nombre(self.vista.texto_busqueda()))
        except ValueError as error:
            self.vista.mostrar_estado(str(error), True)

    def ver_todos(self):
        self.vista.txt_buscar.clear()
        self.vista.mostrar_equipos(self.modelo.listaEquipos)

    def cerrar(self):
        self.modelo.guardar()
