import sys 
from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt # necesario para centrar

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Mensaje de Bienvenida")
window.resize(500,300) # ancho y alto
etiqueta = QLabel("Hola, este es un mensaje\n de Bienvenida", window)
etiqueta.resize(500, 300) # Mismo tamaño que la ventana
etiqueta.setAlignment(Qt.AlignCenter) # centrar 

estilos = QFont("Arial", 16, QFont.Bold)
etiqueta.setFont(estilos)


window.show()
sys.exit(app.exec())
