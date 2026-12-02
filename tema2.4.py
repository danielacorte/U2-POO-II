# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Formulario de registro de personas")
ventana.resize(800, 600)
contenedor = QWidget()
columna = QVBoxLayout()
fila = QHBoxLayout()
formulario = QFormLayout()
botones = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

"""columna.addWidget(QLabel("Hola Hola"))
fila.addWidget(QLabel("POO II"))
fila.addWidget(QLabel("Estadistica"))
fila.addWidget(QLabel("BDD II"))
fila.addWidget(QLabel("Expresion oral"))
fila.addWidget(QLabel("Aplicaciones web"))
formulario.addRow(QLabel("Nombre"), QLineEdit())
formulario.addRow(QLabel("Apellido"), QLineEdit())"""

lbl_titulo = QLabel("Sistema de registro de personas")
columna.addWidget(lbl_titulo)
formulario = QFormLayout()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_celular = QLineEdit()
txt_cedula = QLineEdit()
txt_direccion = QTextEdit()
cmb_estadocivil = QComboBox()
botones = QHBoxLayout()
fila_generos = QHBoxLayout()
txt_direccion.setPlaceholderText("Ingrese su direccion")
txt_direccion.setMaximumHeight(60)
btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
cmb_estadocivil.addItems(["Seleccionar opcion","Soltero", "Casado", "Divorciado", "Viudo", "Union libre"])
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chbx_terminos = QCheckBox("Acepta terminos y condiciones")
tabla = QTableWidget(0, 8)
tabla.setHorizontalHeaderLabels(["Nombres", "Apellidos", "Cedula", "Celular", "Direccion", "Estado Civil", "Genero", "Acepta terminos"])

def guardar():  
    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    celular = txt_celular.text()
    cedula = txt_cedula.text()
    direccion = txt_direccion.toPlainText()
    estado_civil = cmb_estadocivil.currentText()
    filatabla = tabla.rowCount()
    tabla.insertRow(filatabla)
    tabla.setItem(filatabla, 0, QTableWidgetItem(nombre))
    tabla.setItem(filatabla, 1, QTableWidgetItem(apellido))
    tabla.setItem(filatabla, 2, QTableWidgetItem(celular))
    tabla.setItem(filatabla, 3, QTableWidgetItem(cedula))
    tabla.setItem(filatabla, 4, QTableWidgetItem(direccion))
    tabla.setItem(filatabla, 5, QTableWidgetItem(estado_civil))
    genero=""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No escogio"
    acepto=""
    if chbx_terminos.isChecked():
        acepto="Si acepto los terminos"
    else: 
        acepto="No acepto los terminos"
    tabla.setItem(filatabla, 6, QTableWidgetItem(genero))
    tabla.setItem(filatabla, 7, QTableWidgetItem(acepto))
    QMessageBox.information(ventana, "Informacion", "Datos guardados correctamente")    
    limpiar()

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_celular.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    cmb_estadocivil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chbx_terminos.setChecked(False)
    QMessageBox.warning(ventana, "Informacion", "Se limpiaron los campos")

    
btn_guardar.clicked.connect(guardar)    
btn_limpiar.clicked.connect(limpiar)
formulario.addRow(QLabel("Nombre"), txt_nombre)
formulario.addRow(QLabel("Apellido"), txt_apellido)
formulario.addRow(QLabel("Cedula"), txt_cedula)
formulario.addRow(QLabel("Celular"), txt_celular)
formulario.addRow(QLabel("Direccion"), txt_direccion)
formulario.addRow(QLabel("Estado Civil"), cmb_estadocivil)
formulario.addRow(QLabel("Genero"), fila_generos)

columna.addLayout(formulario)
botones.addWidget(btn_guardar)
botones.addWidget(btn_limpiar)
fila_generos.addWidget(rb_femenino)
fila_generos.addWidget(rb_masculino)
columna.addWidget(chbx_terminos)
columna.addLayout(botones)
columna.addWidget(tabla)

# ================================================

contenedor.setLayout(columna)
columna.addLayout(fila)
columna.addLayout(formulario)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())