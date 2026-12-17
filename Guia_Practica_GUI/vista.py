class VistaEquipo:
    def menu(self):
        print("\n" + "-" * 10, "MENÚ DE USUARIO", "-" * 10)
        print("1. Registrar equipo")
        print("2. Mostrar equipos")
        print("3. Prestar equipo")
        print("4. Buscar por nombre")
        print("5. Devolver")
        print("6. Mostrar prestamos")
        print("7. Reporte General")
        print("8. Salir (guarda los archivos)")
        opcion = int(input("Ingrese una opción: "))
        return opcion
    def pedir_entero(self, texto):
        while True:
            try:
                return int(input(texto))
            except ValueError:
                self.error("Ingrese un numero entero valido")
    def pedir_decimal(self, texto):
        while True:
            try:
                return float(input(texto))
            except ValueError:
                self.error("Ingrese un numero valido")
    def solicitar_equipo(self):
        tipo=input("Nombre del equipo: ")
        valor=self.pedir_decimal("Valor de reposicion: ")
        disponibles= self.pedir_entero("Cantidad disponible: ")
        return tipo, valor, disponibles
    def solicitar_prestamo(self):
        codigo=self.pedir_entero("Codigo del equipo: ")
        cantidad=self.pedir_entero("Cantidad: ")
        estudiante=input("Nombre del estudiante: ")
        return codigo, cantidad, estudiante
    def solicitar_numero_prestamo(self):
        return self.pedir_entero("Numero del prestamo: ")
    def solicitar_nombre(self):
        return input("Nombre a buscar: ")
    def mensaje(self, mensaje):
        print(f"Ok {mensaje}")
    def error(self, error):
        print(f"ERROR {error}")
    def mostrar_equipos(self, equipos):
        if not equipos:
            print("No hay equipos para mostrar")
            return 
        print(f"\n{'Código':<8}{'Tipo':<20}{'Valor de reposicion':>18}{'Disponibles':>13}")
        print("-"*59)
        for e in equipos:
            print(f"{e.codigo:<8}{e.tipo:<20}{e.valor_reposicion:>18.2f}{e.disponibles:>13}")
    def mostrar_prestamos(sef, prestamos):
        if not prestamos:
            print("No hay prestamos registrados")
            return
        print(f"\n{'N.°':<5}{'Equipo':<8}{'Estudiante':>22}{'Cant.':<7}{'Fecha':<18}{'Estado'}")
        print("-"*60)
        for p in prestamos:
            print(f"{p.numero:<5}{p.codigo_equipo:<8}{p.estudiante:<22}"
                  f"{p.cantidad:<7}{p.fecha:<18}{p.estado}")
    def mostrar_reporte(self, r):
        tipos, disponibles, activos, devueltos, valor_prestado, agotados = r
        print("\n----- REPORTE GENERAL -----")
        print(f"Tipos de equipo:            {tipos}")
        print(f"Equipos disponibles:        {disponibles}")
        print(f"Préstamos activos:          {activos}")
        print(f"Préstamos devueltos:        {devueltos}")
        print(f"Valor de equipos prestados: ${valor_prestado:.2f}")
        agotados = ", ".join (agotados) if agotados else "ninguno"
        print(f"Tipos agotados:             {agotados}")