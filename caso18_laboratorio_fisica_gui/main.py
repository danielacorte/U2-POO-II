# main.py - crea el modelo, la vista y el controlador, y abre la ventana
import sys
try:
    # QtWebEngine debe importarse ANTES de crear QApplication (lo usa el gráfico)
    from PyQt6 import QtWebEngineWidgets  # noqa: F401
except ImportError:
    pass  # sin PyQt6-WebEngine el botón de gráfico solo muestra un aviso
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
