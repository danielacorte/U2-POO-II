import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from controlador import ControladorLaboratorio
from modelo import Laboratorio
from vista import VentanaLaboratorio

CARPETA = Path(__file__).resolve().parent
app = QApplication(sys.argv)
app.setStyle("Fusion")
estilos = (CARPETA / "estilo.qss").read_text(encoding="utf-8")
extra = CARPETA / "estilo_extra.qss"        # reglas para los widgets nuevos
if extra.exists():
    estilos += "\n" + extra.read_text(encoding="utf-8")
app.setStyleSheet(estilos)
modelo = Laboratorio()                                  
vista = VentanaLaboratorio()                            
controlador = ControladorLaboratorio(vista, modelo)     
vista.show()
sys.exit(app.exec())
