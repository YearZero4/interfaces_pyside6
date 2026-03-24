import sys
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QLineEdit, QWidget

def saludar():
 name = input0.text()
 if len(name) > 0:
  etiqueta.setText(f"Hola amigo {name.capitalize()}, que pases un buen dia")
 else:
  etiqueta.setText(f"Por favor escriba un nombre...")

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Saludo Personalizado")
window.resize(400, 200)

input0 = QLineEdit(window)
input0.setPlaceholderText("Escriba su nombre")
input0.setGeometry(40, 50, 160, 40)

button = QPushButton("Saludar",window)
button.setGeometry(205, 50, 100, 40)
app.setStyleSheet("""

 QLineEdit{
border:1px solid #999;
 
  }

 QPushButton{
 font-size:14px;
background:green;
color:#fff;
border-radius:4px;
 }

 QPushButton:hover{
 background: rgba(0, 128, 0, 0.8);
 }

 """)

etiqueta = QLabel("Esperando un nombre...", window)
etiqueta.setGeometry(40, 130, 250, 40)

button.clicked.connect(saludar)

window.show()


sys.exit(app.exec())
