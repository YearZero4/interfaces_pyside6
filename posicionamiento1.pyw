import sys
from PySide6.QtWidgets import QApplication, QLabel, QWidget

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Posicionamiento")
window.resize(600, 400)

etiqueta1 = QLabel("Arriba, Izquierda", window)
etiqueta1.move(10, 10)

etiqueta2 = QLabel("Centro", window)
etiqueta2.move(10, 150)

etiqueta3 = QLabel("Este es el final", window)
etiqueta3.move(10, 350)


etiqueta2.setStyleSheet("color:red; font:bold; font-size:24px; font-family:Arial;")
window.show()


sys.exit(app.exec())
