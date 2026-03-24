import sys
from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QApplication, QVBoxLayout


def informar(response):
 global ventana2
 ventana2 = QWidget()
 ventana2.resize(250, 150)
 if response == "yes":
  ventana2.setWindowTitle("Afirmacion")
  info = QLabel("Tu respuesta fue Si", ventana2)
 else:
  ventana2.setWindowTitle("Negacion")
  info = QLabel("Tu respuesta fue No", ventana2)
 info.setGeometry(70, 50, 130, 40)
 ventana2.show()
 window.close()


def crear_funcion(param):
 def funcion_interna():
  informar(param)
 return funcion_interna


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Layout Vertical")
window.resize(250, 150)

layout_vertical = QVBoxLayout()
etiqueta = QLabel("Eres el usuario admin?")
btn_yes = QPushButton("Si")
btn_no = QPushButton("No")
layout_vertical.addWidget(etiqueta)
layout_vertical.addWidget(btn_yes)
layout_vertical.addWidget(btn_no)
window.setLayout(layout_vertical)
window.show()

btn_yes.clicked.connect(crear_funcion("yes"))
btn_no.clicked.connect(crear_funcion("no"))

sys.exit(app.exec())
