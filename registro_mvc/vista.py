from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFontDatabase, QPixmap
from PyQt6.QtWidgets import (QAbstractItemView, QHeaderView, QMainWindow,
                             QMessageBox, QTableWidgetItem)
from PyQt6.uic import loadUi

CARPETA = Path(__file__).resolve().parent
class VentanaLaboratorio(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_laboratorio.ui"), self)

        
        logo = QPixmap(str(CARPETA / "logo.png"))
        if not logo.isNull():
            self.label_5.setPixmap(logo.scaledToHeight(
                56, Qt.TransformationMode.SmoothTransformation))

        self.txt_nombre.setPlaceholderText("Ej.: Router")
        self.txt_estudiante.setPlaceholderText("Ej.: Ana Pérez")
        self.txt_buscar.setPlaceholderText("Buscar equipo por nombre…")

        for tabla in (self.tabla, self.tabla_prestamos):
            tabla.verticalHeader().setVisible(False)
            tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            tabla.setSelectionBehavior(
                QAbstractItemView.SelectionBehavior.SelectRows)
            tabla.setSelectionMode(
                QAbstractItemView.SelectionMode.SingleSelection)
            tabla.setAlternatingRowColors(True)
            tabla.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch)

        self.txt_reporte.setFont(
            QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont))

        self.btn_anular.setEnabled(False)
        self.tabla_prestamos.itemSelectionChanged.connect(
            self._al_elegir_prestamo)

    def datos_equipo(self):
        return (self.txt_nombre.text(), self.spn_valor.value(),
                self.spn_disponibles.value())

    def datos_prestamo(self):
        return (self.cmb_equipo.currentData(), self.spn_cantidad.value(),
                self.txt_estudiante.text())

    def texto_busqueda(self):
        return self.txt_buscar.text()

    def numero_prestamo_seleccionado(self):
        fila = self.tabla_prestamos.currentRow()
        if not self.tabla_prestamos.selectedItems() or fila < 0:
            return None
        return int(self.tabla_prestamos.item(fila, 0).text())

    def _item(self, valor, centrar=False):
        item = QTableWidgetItem(str(valor))
        if centrar:
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item

    def mostrar_equipos(self, equipos):
        self.tabla.setRowCount(0)
        for e in equipos:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            self.tabla.setItem(fila, 0, self._item(e.codigo, True))
            self.tabla.setItem(fila, 1, self._item(e.tipo))
            self.tabla.setItem(
                fila, 2, self._item(f"$ {e.valor_reposicion:.2f}", True))
            self.tabla.setItem(fila, 3, self._item(e.disponibles, True))

    def llenar_combo(self, equipos):
        actual = self.cmb_equipo.currentData()
        self.cmb_equipo.clear()
        for e in equipos:
            self.cmb_equipo.addItem(
                f"{e.codigo} - {e.tipo} ({e.disponibles} disp.)", e.codigo)
        posicion = self.cmb_equipo.findData(actual)
        if posicion >= 0:
            self.cmb_equipo.setCurrentIndex(posicion)

    def mostrar_prestamos(self, prestamos):
        self.tabla_prestamos.setRowCount(0)
        for p in prestamos:
            fila = self.tabla_prestamos.rowCount()
            self.tabla_prestamos.insertRow(fila)
            valores = [p.numero, p.codigo_equipo, p.estudiante,
                       p.cantidad, str(p.fecha), p.estado]
            for col, valor in enumerate(valores):
                self.tabla_prestamos.setItem(
                    fila, col, self._item(valor, col != 2))

    def mostrar_reporte(self, r):
        tipos, disponibles, activos, devueltos, valor_prestado, agotados = r
        agotados = ", ".join(agotados) if agotados else "ninguno"
        self.txt_reporte.setPlainText(
            "----- REPORTE GENERAL -----\n\n"
            f"Tipos de equipo:            {tipos}\n"
            f"Equipos disponibles:        {disponibles}\n"
            f"Préstamos activos:          {activos}\n"
            f"Préstamos devueltos:        {devueltos}\n"
            f"Valor de equipos prestados: ${valor_prestado:.2f}\n"
            f"Tipos agotados:             {agotados}")

    def mostrar_estado(self, mensaje):
        self.statusBar().setStyleSheet("")  
        self.statusBar().showMessage(mensaje)

    def mostrar_error(self, mensaje):
        self.statusBar().setStyleSheet("color: #b91c1c; font-weight: bold;")
        self.statusBar().showMessage(mensaje)
        QMessageBox.warning(self, "No se pudo completar", mensaje)

    def confirmar(self, texto):
        r = QMessageBox.question(
            self, "Confirmar", texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No)  # «No» por defecto
        return r == QMessageBox.StandardButton.Yes

    def limpiar_equipo(self):
        self.txt_nombre.clear()
        self.spn_valor.setValue(0)
        self.spn_disponibles.setValue(0)
        self.txt_nombre.setFocus()

    def limpiar_prestamo(self):
        self.spn_cantidad.setValue(1)
        self.txt_estudiante.clear()

    def limpiar_busqueda(self):
        self.txt_buscar.clear()

    def _al_elegir_prestamo(self):
        self.btn_anular.setEnabled(bool(self.tabla_prestamos.selectedItems()))
