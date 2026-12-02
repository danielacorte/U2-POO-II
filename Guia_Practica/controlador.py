class Controlador:
    def __init__(self, modelo, vista):
        self.modelo=modelo
        self.vista=vista
    def ejecutar(self):
        opcion=" "
        while opcion!=8:
            opcion=self.vista.menu()
            if opcion == 1:
                try:
                    tipo, valor, disponibles = self.vista.solicitar_equipo()
                    equipo = self.modelo.registrar(tipo, valor, disponibles)
                    self.vista.mensaje(f"Equipo registrado correctamente, en el código: {equipo.codigo}")
                except ValueError as e:
                    self.vista.error(str(e))
            elif opcion == 2:
                try:
                    self.vista.mostrar_equipos(self.modelo.mostrar_equipos())
                except ValueError as e:
                    self.vista.error(str(e))

            elif opcion==3:
                try:
                    codigo, cantidad, estudiante=self.vista.solicitar_prestamo()
                    prestamo = self.modelo.prestar(codigo, cantidad, estudiante)
                    equipo=self.modelo.buscar_codigo(codigo)
                    self.vista.mensaje(f"Préstamo N.º {prestamo.numero} registrado. Quedan {equipo.disponibles} equipos.")
                except ValueError as e:
                    self.vista.error(str(e))

            elif opcion == 4:
                try:
                    nombre = self.vista.solicitar_nombre()
                    self.vista.mostrar_equipos(self.modelo.buscar_nombre(nombre))
                except ValueError as e:
                    self.vista.error(str(e))

            elif opcion == 5:
                try:
                    numero = self.vista.solicitar_numero_prestamo()
                    self.vista.mensaje(self.modelo.anular(numero))
                except ValueError as e:
                    self.vista.error(str(e))

            elif opcion == 6:
                try:
                    self.vista.mostrar_prestamos(self.modelo.mostrar_prestamos())
                except ValueError as e:
                    self.vista.error(str(e))

            elif opcion == 7:
                self.vista.mostrar_reporte(self.modelo.reporte())

            elif opcion == 8:
                self.modelo.guardar()
                self.vista.mensaje("Datos guardados. Hasta pronto.")

            else:
                self.vista.error("Opción no válida, elija del 1 al 8")