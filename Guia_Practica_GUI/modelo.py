import os
from datetime import date

CARPETA=os.path.dirname(os.path.abspath(__file__))
Archivo_Equipos=os.path.join(CARPETA, "equipos.txt")
Archivo_Prestamos=os.path.join(CARPETA, "prestamos.txt")

class Equipo: 
    def __init__(self, codigo, tipo, valor_reposion, diponibles):
        self.codigo=codigo
        self.tipo=tipo
        self.valor_reposicion=valor_reposion
        self.disponibles=diponibles
    def prestar(self, cantidad):
        if cantidad <=0:
            raise ValueError("La cantidad debe ser mayor a 0")
        if cantidad >self.disponibles:
            raise ValueError(f"No hay equipos suficientes, solo hay: {self.disponibles}")
        self.disponibles-=cantidad
    def devolver(self, cantidad):
        self.disponibles+=cantidad
    def __str__(self):
        return f"codigo: {self.codigo:<8} tipo: {self.tipo:<18} valor reposicion: {self.valor_reposicion:<12.2f} disponibles: {self.disponibles:<8}"
    

class Prestamo:
    def __init__(self, numero, codigo_equipo, estudiante, cantidad, fecha, estado ):
        self.numero=numero
        self.codigo_equipo=codigo_equipo
        self.estudiante=estudiante
        self.cantidad=cantidad
        self.fecha=fecha
        self.estado=estado
    def __str__(self):
        return f"numero: {self.numero:<6} codigo de equipo: {self.codigo_equipo:<8} estudiante: {self.estudiante:<20} cantidad: {self.cantidad:<7} fecha: {str(self.fecha):<18} estado: {self.estado:<10}"

class Laboratorio:
    def __init__(self):
        self.listaEquipos=[]
        self.listaPrestamos=[]
        self.cargar()

    def cargar_datos(self):
        listaE=[
            Equipo(1, "Laptop", 650,8),
            Equipo(2,"Proyector",420,3),
            Equipo(3, "Kit Arduino", 35, 12)
        ]
        for e in listaE:
            self.listaEquipos.append(e)
        listaP=[
            Prestamo(1,2,"Daniela",2, date(2026,11,26),"activo")
        ]
        for p in listaP:
            self.listaPrestamos.append(p)
            
    def validar_equipo(self, tipo, valor_reposicion, disponibles):
        errores=[]
        if tipo.strip()=="":
            errores.append(("tipo","El nombre es obligatorio"))
        elif "," in tipo:
            errores.append(("tipo","El nombre no puede tener comas"))
        if valor_reposicion <=0:
            errores.append(("valor","El valor de reposicion debe ser mayor a 0"))
        if disponibles <=0:
            errores.append(("disponibles","La cantidad debe ser mayor a cero"))
        return errores

    def registrar(self, tipo, valor_reposicion, disponibles):
        errores=self.validar_equipo(tipo, valor_reposicion, disponibles)
        if errores:
            raise ValueError(errores[0][1])
        codigo=len(self.listaEquipos)+1
        equipo=Equipo(codigo, tipo.strip(), valor_reposicion, disponibles)
        self.listaEquipos.append(equipo)
        return equipo
    def buscar_codigo(self, codigo):
        for c in self.listaEquipos:
            if c.codigo==codigo:
                return c
        raise ValueError("No existe ese codigo")
    def buscar_nombre(self, nombre):
        if nombre.strip()=="":
            raise ValueError("Ingrese un nombre para buscar")
        nombre=nombre.strip().lower()
        return [e for e in self.listaEquipos if nombre in e.tipo.lower()]

    def validar_prestamo(self, codigo, cantidad, estudiante):
        errores=[]
        equipo=None
        try:
            equipo=self.buscar_codigo(codigo)
        except ValueError:
            errores.append(("codigo","No existe ese codigo"))
        estudiante=estudiante.strip()
        if estudiante=="":
            errores.append(("estudiante","El nombre del estudiante es obligatorio"))
        elif "," in estudiante:
            errores.append(("estudiante","El nombre del estudiante no puede tener comas"))
        else:
            activos=0
            for p in self.listaPrestamos:
                if p.estado=="activo" and p.estudiante.lower()==estudiante.lower():
                    activos+=1
            if activos>=2:
                errores.append(("estudiante","Maximo 2 prestamos activos por estudiante"))
        if cantidad<=0:
            errores.append(("cantidad","La cantidad debe ser mayor a cero"))
        elif equipo is not None and cantidad>equipo.disponibles:
            errores.append(("cantidad",f"No hay equipos suficientes, disponibles: {equipo.disponibles}"))
        return errores

    def prestar(self, codigo, cantidad, estudiante):
        errores=self.validar_prestamo(codigo, cantidad, estudiante)
        if errores:
            raise ValueError(errores[0][1])
        equipo=self.buscar_codigo(codigo)
        numero=len(self.listaPrestamos)+1
        prestamo=Prestamo(numero, codigo, estudiante.strip(), cantidad, date.today(), "activo")
        equipo.prestar(cantidad)
        self.listaPrestamos.append(prestamo)
        return prestamo

    def anular(self, numero):
        for p in self.listaPrestamos:
            if p.numero==numero:
                if p.estado!="activo":
                    raise ValueError("El prestamo ya esta anulado")
                equipo= self.buscar_codigo(p.codigo_equipo)
                equipo.devolver(p.cantidad)
                p.estado="devuelto"
                return f"Se anula y devuelve(n) {p.cantidad} equipos al codigo {p.codigo_equipo}"
        raise ValueError("No existe ese numero de préstamo")
    def mostrar_equipos(self):
        if len(self.listaEquipos) ==0:
            raise ValueError("Lista vacia")
        return self.listaEquipos
    def mostrar_prestamos(self):
        if len(self.listaPrestamos)==0:
            raise ValueError("No hay prestamos registrados")
        return self.listaPrestamos
    def reporte(self):
            activos=0
            devueltos=0
            valor_prestado=0
            for p in self.listaPrestamos:
                if p.estado=="activo":
                    activos +=1
                    valor_prestado+=self.buscar_codigo(p.codigo_equipo).valor_reposicion*p.cantidad
                else:
                    devueltos+=1
            disponibles=sum(e.disponibles for e in self.listaEquipos)
            agotados=[e.tipo for e in self.listaEquipos if e.disponibles==0]
            return len(self.listaEquipos),disponibles, activos, devueltos, valor_prestado, agotados

    def guardar(self):
        with open(Archivo_Equipos, "w", encoding="utf-8") as f:
            for e in self.listaEquipos:
                f.write(f"{e.codigo},{e.tipo},{e.valor_reposicion},{e.disponibles}\n")
        with open(Archivo_Prestamos, "w", encoding="utf-8") as f:
            for p in self.listaPrestamos:
                f.write(f"{p.numero},{p.codigo_equipo},{p.estudiante},{p.cantidad},{p.fecha},{p.estado}\n")
    def cargar(self):
        if os.path.exists(Archivo_Equipos):
            with open(Archivo_Equipos, "r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip()=="":
                        continue
                    codigo, tipo, valor, disp=linea.strip().split(",")
                    self.listaEquipos.append(Equipo(int(codigo), tipo, float(valor), int(disp)))
        else:
            self.cargar_datos()
        if os.path.exists(Archivo_Prestamos):
            with open(Archivo_Prestamos, "r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip()=="":
                        continue
                    numero, codigo, estudiante, cantidad, fecha, estado=linea.strip().split(",")
                    self.listaPrestamos.append(Prestamo(int(numero), int(codigo), estudiante, int(cantidad), date.fromisoformat(fecha), estado))