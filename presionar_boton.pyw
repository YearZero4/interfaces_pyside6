import sys
from PySide6.QtWidgets import QWidget, QLabel, QApplication, QPushButton

def cambiar():
 etiqueta.setText("Mensaje cambiado con exito")
 button.setStyleSheet("background:red; color:white; font-bold;")


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Presionar Boton")
window.resize(300, 200)
etiqueta = QLabel("Hola, este mensaje cambiara\nCuando Presiones el Boton", window)
etiqueta.move(10, 10)
button = QPushButton("Presione Aqui", window)
button.setStyleSheet("padding:10px; background:blue; color:white; border-radius:4px;")
button.move(110, 70)

button.clicked.connect(cambiar)


window.show()

sys.exit(app.exec())
