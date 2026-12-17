import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from modelo import Laboratorio
from vista_gui import VistaGUI
from controlador_gui import ControladorGUI

CARPETA = Path(__file__).resolve().parent

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setStyleSheet((CARPETA / "estilo.qss").read_text(encoding="utf-8"))

modelo = Laboratorio()          # M
vista = VistaGUI()              # V
controlador = ControladorGUI(modelo, vista)  # C
vista.show()
sys.exit(app.exec())
