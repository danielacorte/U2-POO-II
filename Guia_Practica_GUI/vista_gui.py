import os
from pathlib import Path
from PyQt6.uic import loadUi
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QPixmap
from PyQt6.QtWidgets import (QMainWindow, QMessageBox, QTableWidgetItem,
                             QAbstractItemView, QHeaderView)

CARPETA = Path(__file__).resolve().parent


class VistaGUI(QMainWindow):
    """Vista: carga el .ui, lee los formularios y muestra resultados. No decide nada."""

    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_equipos.ui"), self)
        self.controlador = None
        logo = CARPETA / "logo.png"
        if logo.exists():  # si la docente entrega logo.png, se usa en la cabecera
            self.lbl_logo.setPixmap(QPixmap(str(logo)).scaledToHeight(48, Qt.TransformationMode.SmoothTransformation))
        # cajas que se pueden marcar en rojo (clave = campo que devuelve el modelo)
        self.cajas = {
            "tipo": self.txt_tipo, "valor": self.spn_valor, "disponibles": self.spn_disponibles,
            "codigo": self.cmb_equipo, "cantidad": self.spn_cantidad, "estudiante": self.txt_estudiante,
        }
        self._config_tabla(self.tabla_equipos, ["Código", "Tipo", "Valor reposición", "Disponibles"])
        self._config_tabla(self.tabla_prestamos, ["N.º", "Equipo", "Estudiante", "Cant.", "Fecha", "Estado"])
        self.tabla_prestamos.itemSelectionChanged.connect(self._actualizar_boton_devolver)

    def _config_tabla(self, tabla, columnas):
        tabla.setColumnCount(len(columnas))
        tabla.setHorizontalHeaderLabels(columnas)
        tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        tabla.setAlternatingRowColors(True)
        tabla.verticalHeader().setVisible(False)
        tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def _celda(self, texto, centrado=True):
        item = QTableWidgetItem(str(texto))
        if centrado:
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        return item

    # ---- leer formularios ----
    def datos_equipo(self):
        return self.txt_tipo.text(), self.spn_valor.value(), self.spn_disponibles.value()

    def datos_prestamo(self):
        codigo = self.cmb_equipo.currentData()
        return (codigo if codigo is not None else -1), self.spn_cantidad.value(), self.txt_estudiante.text()

    def texto_busqueda(self):
        return self.txt_buscar.text()

    def numero_prestamo_seleccionado(self):
        fila = self.tabla_prestamos.currentRow()
        if fila < 0:
            return None
        return int(self.tabla_prestamos.item(fila, 0).text())

    # ---- errores en rojo ----
    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            caja.setProperty("error", nombre in campos)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    # ---- limpiar ----
    def limpiar_equipo(self):
        self.txt_tipo.clear()
        self.spn_valor.setValue(0)
        self.spn_disponibles.setValue(0)
        self.marcar_errores([])
        self.txt_tipo.setFocus()

    def limpiar_prestamo(self):
        self.spn_cantidad.setValue(1)
        self.txt_estudiante.clear()
        self.marcar_errores([])

    # ---- mostrar datos ----
    def mostrar_equipos(self, equipos):
        self.tabla_equipos.setRowCount(0)
        for e in equipos:
            fila = self.tabla_equipos.rowCount()
            self.tabla_equipos.insertRow(fila)
            self.tabla_equipos.setItem(fila, 0, self._celda(e.codigo))
            self.tabla_equipos.setItem(fila, 1, self._celda(e.tipo, False))
            self.tabla_equipos.setItem(fila, 2, self._celda(f"$ {e.valor_reposicion:.2f}"))
            item = self._celda(e.disponibles)
            if e.disponibles == 0:
                item.setForeground(QColor("#d32f2f"))
            self.tabla_equipos.setItem(fila, 3, item)

    def mostrar_combo(self, equipos):
        actual = self.cmb_equipo.currentData()
        self.cmb_equipo.clear()
        for e in equipos:
            self.cmb_equipo.addItem(f"{e.codigo} - {e.tipo} ({e.disponibles} disp.)", e.codigo)
        indice = self.cmb_equipo.findData(actual)
        if indice >= 0:
            self.cmb_equipo.setCurrentIndex(indice)

    def mostrar_prestamos(self, prestamos):
        self.tabla_prestamos.setRowCount(0)
        for p in prestamos:
            fila = self.tabla_prestamos.rowCount()
            self.tabla_prestamos.insertRow(fila)
            self.tabla_prestamos.setItem(fila, 0, self._celda(p.numero))
            self.tabla_prestamos.setItem(fila, 1, self._celda(p.codigo_equipo))
            self.tabla_prestamos.setItem(fila, 2, self._celda(p.estudiante, False))
            self.tabla_prestamos.setItem(fila, 3, self._celda(p.cantidad))
            self.tabla_prestamos.setItem(fila, 4, self._celda(p.fecha))
            estado = self._celda(p.estado)
            estado.setForeground(QColor("#2e7d32" if p.estado == "activo" else "#6b7280"))
            self.tabla_prestamos.setItem(fila, 5, estado)
        self._actualizar_boton_devolver()

    def _actualizar_boton_devolver(self):
        fila = self.tabla_prestamos.currentRow()
        activo = fila >= 0 and self.tabla_prestamos.item(fila, 5) is not None \
            and self.tabla_prestamos.item(fila, 5).text() == "activo" \
            and self.tabla_prestamos.item(fila, 0).isSelected()
        self.btn_devolver.setEnabled(bool(activo))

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
            f"Tipos agotados:             {agotados}\n")

    # ---- mensajes ----
    def mostrar_estado(self, texto, error=False):
        self.statusBar().setStyleSheet("color: #d32f2f; font-weight: bold;" if error else "color: #1f2937;")
        self.statusBar().showMessage(texto)

    def mostrar_aviso(self, titulo, texto):
        QMessageBox.warning(self, titulo, texto)

    def confirmar(self, pregunta):
        r = QMessageBox.question(self, "Confirmar", pregunta,
                                 QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                                 QMessageBox.StandardButton.No)
        return r == QMessageBox.StandardButton.Yes

    def closeEvent(self, evento):
        if self.controlador:
            self.controlador.cerrar()
        evento.accept()
