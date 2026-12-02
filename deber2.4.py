#1-3 Sys, import, app y ventana
import sys 
from PyQt6.QtWidgets import (QApplication,QMainWindow,QWidget, QLabel,
                            QLineEdit, QTextEdit,QComboBox,QCheckBox,
                            QRadioButton, QPushButton, QTableWidget,
                            QTableWidgetItem, QMessageBox, 
                            QVBoxLayout,QHBoxLayout,QFormLayout)

app=QApplication(sys.argv) 
ventana=QMainWindow()
ventana.setWindowTitle("Sistema de Registro de Socios de la cooperativa ")
ventana.resize(800,600) 
#4Contenedor y columna
contenedor=QWidget()
columna=QVBoxLayout()
#5 QLabel titulo
lbl_titulo=QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)
#6 QLineEdit cédula y nombre
txt_cedula=QLineEdit()
txt_cedula.setPlaceholderText("Ingrese su Cédula ")
txt_nombre=QLineEdit()
txt_nombre.setPlaceholderText("Ingrese su Nombre ")
txt_celular=QLineEdit()
txt_celular.setPlaceholderText("Ingrese su Celular")
#7 QTextEdit direccion
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su Dirección ")
txt_direccion.setMaximumHeight(60)
#8 QComboBox tipo de cuenta
cmb_tipo_cuenta=QComboBox()
cmb_tipo_cuenta.addItems(["Seleccione una opcion","Ahorros","Plazo Fijo", "Corriente"])
#9-10 QCheckBox y QRadioButton 
chk_terminos=QCheckBox("Acepto términos y condiciones")
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
fila_genero=QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
#11 QFormLayput dentro de la columna
formulario=QFormLayout()
formulario.addRow("Cédula: ", txt_cedula)
formulario.addRow("Nombre: ", txt_nombre)
formulario.addRow("Dirección: ", txt_direccion)
formulario.addRow("Celular: ",txt_celular)
formulario.addRow("Tipo de Cuenta: ", cmb_tipo_cuenta)
formulario.addRow("Género: ", fila_genero)
columna.addLayout(formulario)
columna.addWidget(chk_terminos)
#12 QPushButton Guardar y Limpiar
btn_guardar=QPushButton("Guardar socio")
btn_limpiar=QPushButton("Limpiar formulario")
fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
columna.addLayout(fila_botones)
#13 QTableWidget en 7 columnas
tabla = QTableWidget(0, 7)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Tipo de cuenta",
                                 "Género","Celular", "Dirección", "Acepta términos"])
columna.addWidget(tabla)
# 15 · limpiar_formulario()
def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    txt_celular.clear()
    cmb_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)   # para poder desmarcar ambos
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    chk_terminos.setChecked(False)
# 14 · guardar_socio(): leer, validar, guardar, confirmar, limpiar
def guardar_socio():
    # 1 · Leer
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    direccion = txt_direccion.toPlainText()
    celular= txt_celular.text()
    tipo = cmb_tipo_cuenta.currentText()
    genero = ""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    if chk_terminos.isChecked():
        terminos="Si"
    else:
        terminos="No"

    # 2 · Validar (si falla: warning y return)
    if (cedula == "" or nombre == "") or celular == "":
        QMessageBox.warning(ventana, "Advertencia",
                            "Ingrese la cédula, el nombre y su numero de celular")
        return
    if genero == "":
        QMessageBox.warning(ventana, "Advertencia", "Escoja el género")
        return
    
    # 3 · Guardar
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(celular))
    tabla.setItem(fila, 6, QTableWidgetItem(terminos))
    # 4 · Confirmar y 5 · Limpiar
    QMessageBox.information(ventana, "Correcto",
                            "Socio guardado correctamente")
    limpiar_formulario()
# 16 · clicked.connect
btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
# 17 · setLayout, setCentralWidget, show, exec
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())