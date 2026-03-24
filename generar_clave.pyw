import random, string, sys, pyperclip
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QLineEdit, QWidget
from PySide6.QtCore import QTimer

def genToken():
 letras = string.ascii_letters
 numeros = string.digits
 all0 = letras + numeros
 token = ''
 for i in range(0, 10):
  token += random.choice(all0)
 etiqueta_token.setText(token)

def copyToken():
 info.setText("Token copiado...")
 pyperclip.copy(etiqueta_token.text())
 QTimer.singleShot(2000, lambda: info.setText(""))


app = QApplication(sys.argv)

app.setStyleSheet("""
QWidget{
 background:#000;
}

#etiqueta{
 color:#fff;
}
#etiqueta_token{
 font-weight: bold;
 font-size:25px;
 color:white;
}

#info{
 color:#fff;
 font-weight:bold;
}

QPushButton{
border-radius:4px;
background:green;
color:white;
 border: 1px solid #888;
 font-weight:bold;
}
""")
window = QWidget()
window.setWindowTitle("Generador de Token")
window.resize(350, 200)


etiqueta = QLabel(f"Token Generado", window)
etiqueta.setGeometry(130, 20, 200, 40)
etiqueta.setObjectName("etiqueta")

etiqueta_token = QLabel(f"", window)
etiqueta_token.setGeometry(100, 50, 200, 40)
etiqueta_token.setObjectName("etiqueta_token")

info = QLabel("", window)
info.setGeometry(250, 160, 200, 40)
info.setObjectName("info")


btn_copy = QPushButton("Copiar", window)
btn_copy.setGeometry(20, 100, 140, 40)


btn_genToken = QPushButton("Generar nuevo token", window)
btn_genToken.setGeometry(180, 100, 140, 40)

btn_genToken.clicked.connect(genToken)
btn_copy.clicked.connect(copyToken)

genToken()
window.show()


sys.exit(app.exec())
