import sys
try:
    from PyQt6 import QtWebEngineWidgets 
except ImportError:
    pass  
from PyQt6.QtWidgets import QApplication
from modelo import GestorEquipo
from vista import Vista
from controlador import Controlador

if __name__ == "__main__":
    app = QApplication(sys.argv)
    modelo = GestorEquipo()
    vista = Vista()
    controlador = Controlador(modelo, vista)
    vista.show()
    sys.exit(app.exec())
