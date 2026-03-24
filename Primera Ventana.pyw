import sys
from PySide6.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)
ventana = QWidget()
ventana.setWindowTitle("Mi Primera Ventana con PySide6")
ventana.resize(400, 300) 

ventana.show()

sys.exit(app.exec())
