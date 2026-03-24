import sys
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QLineEdit, QWidget


def verificar():
 user_value = user.text()
 password_value = password.text()
 if user_value == "PGX" and password_value == "0000":
  global ventana2
  ventana2 = QWidget()
  ventana2.setWindowTitle("Inicio")
  ventana2.resize(400, 300)
  ventana2.setStyleSheet("background:#820101;")

  texto = QLabel("Bienvenido PGX, te logueastes con exito", ventana2)
  texto.setGeometry(100, 130, 200, 50)
  texto.setStyleSheet("color:#fff; font-size:18px; font-weight:bold;")
  texto.setAlignment(Qt.AlignCenter)
  texto.setWordWrap(True)

  ventana2.show()
  window.close()
 else:
  info.setText("Datos ingresados incorrectos")
  QTimer.singleShot(2000, lambda: info.setText(""))


app = QApplication(sys.argv)

app.setStyleSheet("""
QWidget{
 background:#820101;
}

#user, #password{
border:1px solid #fff;
color:#fff;
 border-radius:4px;
  qproperty-alignment: 'AlignCenter';
}

#btn{
border-radius:4px;
 background:#fff;
 color:#000;
border:1px solid #999;
}

#btn:hover{
 background: #C4C4C4;
}

#info{
 color:#fff;
 font-weight:bold;
}
 """)

window = QWidget()
window.setFocus()
window.setWindowTitle("Inicio de Sesion Basico")
window.resize(400, 300)

user = QLineEdit(window)
user.setObjectName("user")
user.setPlaceholderText("Usuario")
user.setGeometry(120, 70, 160, 40)

password = QLineEdit(window)
password.setObjectName("password")
password.setEchoMode(QLineEdit.Password)
password.setPlaceholderText("Password")
password.setGeometry(120, 120, 160, 40)

btn = QPushButton("Ingresar", window)
btn.setGeometry(120, 180, 160, 40)
btn.setObjectName("btn")
btn.setCursor(Qt.PointingHandCursor)

btn.clicked.connect(verificar)

info = QLabel("", window)
info.setGeometry(120, 240, 200, 40)
info.setObjectName("info")

window.show()

sys.exit(app.exec())
