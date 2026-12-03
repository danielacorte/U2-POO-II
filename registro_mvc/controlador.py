class ControladorLaboratorio:
    def __init__(self, vista, modelo):
        self.vista = vista
        self.modelo = modelo
        self.vista.btn_guardar.clicked.connect(self.registrar_equipo)
        self.vista.btn_limpiar_equipo.clicked.connect(self.vista.limpiar_equipo)
        self.vista.btn_prestar.clicked.connect(self.prestar)
        self.vista.btn_limpiar_prestamo.clicked.connect(self.vista.limpiar_prestamo)
        self.vista.btn_anular.clicked.connect(self.anular)
        self.vista.btn_buscar.clicked.connect(self.buscar)
        self.vista.txt_buscar.returnPressed.connect(self.buscar)
        self.vista.btn_ver_todos.clicked.connect(self.ver_todos)
        self.refrescar()
        self.vista.mostrar_estado(self._totales())
    def refrescar(self):
        self.vista.mostrar_equipos(self.modelo.listaEquipos)
        self.vista.llenar_combo(self.modelo.listaEquipos)
        self.vista.mostrar_prestamos(self.modelo.listaPrestamos)
        self.vista.mostrar_reporte(self.modelo.reporte())
    def _totales(self, mensaje=""):
        totales = (f"Total: {len(self.modelo.listaEquipos)} equipos · "
                   f"{len(self.modelo.listaPrestamos)} préstamos")
        return f"{mensaje}  ·  {totales}" if mensaje else totales
    
    def registrar_equipo(self):
        tipo, valor, disponibles = self.vista.datos_equipo()
        try:
            equipo = self.modelo.registrar(tipo, valor, disponibles)  # el modelo valida
            self.modelo.guardar()
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return
        self.vista.limpiar_busqueda()
        self.refrescar()
        self.vista.limpiar_equipo()
        self.vista.mostrar_estado(
            self._totales(f"Equipo registrado con el código {equipo.codigo}"))
    def prestar(self):
        codigo, cantidad, estudiante = self.vista.datos_prestamo()
        if codigo is None:
            self.vista.mostrar_error("No hay equipos para prestar")
            return
        try:
            prestamo = self.modelo.prestar(codigo, cantidad, estudiante)
            equipo = self.modelo.buscar_codigo(codigo)
            self.modelo.guardar()
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return
        self.vista.limpiar_busqueda()
        self.refrescar()
        self.vista.limpiar_prestamo()
        self.vista.mostrar_estado(self._totales(
            f"Préstamo N.º {prestamo.numero} registrado. "
            f"Quedan {equipo.disponibles} equipos"))
    def anular(self):
        numero = self.vista.numero_prestamo_seleccionado()
        if numero is None:
            return
        if not self.vista.confirmar(f"¿Anular el préstamo N.º {numero}?"):
            return
        try:
            mensaje = self.modelo.anular(numero)   # el modelo devuelve el equipo
            self.modelo.guardar()
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return
        self.vista.limpiar_busqueda()
        self.refrescar()
        self.vista.mostrar_estado(self._totales(mensaje))
    def buscar(self):
        try:
            resultados = self.modelo.buscar_nombre(self.vista.texto_busqueda())
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return
        self.vista.mostrar_equipos(resultados)
        self.vista.mostrar_estado(
            self._totales(f"{len(resultados)} equipo(s) encontrado(s)"))
    def ver_todos(self):
        self.vista.limpiar_busqueda()
        self.vista.mostrar_equipos(self.modelo.listaEquipos)
        self.vista.mostrar_estado(self._totales())
