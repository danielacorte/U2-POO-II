# vista.py - carga ventana.ui (hecha en Qt Designer), pide y muestra datos
import os
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QDialog, QVBoxLayout

CARPETA = os.path.dirname(os.path.abspath(__file__))


class Vista(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(CARPETA, "ventana.ui"), self)  # crea los widgets del .ui

    # ----- pedir datos (antes eran input) -----
    def pedir_registro(self):
        return self.txt_nombre.text(), self.txt_marca.text(), self.spn_unidades.value()

    def pedir_operacion(self):
        return self.spn_codigo.value(), self.spn_cantidad.value()

    # ----- mostrar (antes eran print) -----
    def mostrar(self, lista):
        self.tabla.setRowCount(len(lista))
        for fila, e in enumerate(lista):
            valores = [e.codigo, e.nombre, e.marca, e.unidades]
            for col, valor in enumerate(valores):
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

    def limpiar_registro(self):
        self.txt_nombre.clear()
        self.txt_marca.clear()
        self.spn_unidades.setValue(0)

    def mensaje(self, texto):
        QMessageBox.information(self, "Laboratorio de Física", texto)

    def error(self, texto):
        QMessageBox.warning(self, "Error", f"Error: {texto}")

    def confirmar(self, texto):
        r = QMessageBox.question(self, "Confirmar", texto)
        return r == QMessageBox.StandardButton.Yes

    # ----- gráfico (tema 2.5) -----
    def mostrar_grafico(self, lista):
        try:
            import plotly.graph_objects as go
            from grafico_plotly import GraficoPlotly
        except ImportError:
            self.error("instale plotly y PyQt6-WebEngine: pip install plotly PyQt6-WebEngine")
            return
        dialogo = QDialog(self)
        dialogo.setWindowTitle("Unidades por equipo")
        dialogo.resize(640, 420)
        grafico = GraficoPlotly(dialogo)
        QVBoxLayout(dialogo).addWidget(grafico)
        fig = go.Figure(go.Bar(x=[e.nombre for e in lista], y=[e.unidades for e in lista],
                               text=[e.unidades for e in lista], marker_color="#3B4CB0"))
        fig.update_layout(title="Unidades disponibles por equipo", template="plotly_white")
        grafico.mostrar(fig)
        dialogo.exec()
