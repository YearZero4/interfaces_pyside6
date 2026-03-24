import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PySide6.QtCore import Qt

contador = 0


def incrementar_funcion():
 global contador
 contador += 1
 etiqueta.setText(str(contador))


def decrementar_funcion():
 global contador
 if contador != 0:
  contador -= 1
  etiqueta.setText(str(contador))


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Incremento y Decremento de Contador")
window.resize(300, 200)

etiqueta = QLabel(str(contador), window)
etiqueta.setStyleSheet("""
 font-family: Arial;
 font-weight: bold;
 font-size: 48px;
 color: blue;
""")
etiqueta.setAlignment(Qt.AlignCenter)
etiqueta.setGeometry(100, 50, 100, 60)

incrementar = QPushButton("Sumar", window)
incrementar.move(60, 130)

decrementar = QPushButton("Restar", window)
decrementar.move(160, 130)

incrementar.clicked.connect(incrementar_funcion)
decrementar.clicked.connect(decrementar_funcion)
window.show()


sys.exit(app.exec())
