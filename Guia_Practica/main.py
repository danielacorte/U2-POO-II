from modelo import *
from vista import VistaEquipo
from controlador import Controlador

modelo = Laboratorio()
vista = VistaEquipo()
controlador = Controlador(modelo, vista)
controlador.ejecutar()