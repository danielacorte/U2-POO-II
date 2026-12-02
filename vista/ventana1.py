import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_principal.ui"), self)
        self.btn_guardar.clicked.connect(self.guardar_socio)
        self.btn_eliminar.clicked.connect(self.eliminar_socio)

    def guardar_socio(self):
        if not self.chk_terminos.isChecked():
            QMessageBox.warning(self, "Aviso", "Debe aceptar los términos y condiciones.")
            return
        QMessageBox.information(self, "Mensaje", "Socio guardado correctamente.")

    

app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())