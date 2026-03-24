import requests, sys, threading, time
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QWidget
from PySide6.QtCore import Qt

value = True
number_failed = 0
number_success = 0
initial_number = 0
verificaciones_restantes = 0
default_info = "Presione el Boton..."


def iniciar_verificacion():
 info.setStyleSheet("color:#fff;")
 btn.setEnabled(False)
 info.setText("Verificando Conexion...")
 info.setStyleSheet("color:#999;")

 threading.Thread(target=proceso_segundo_plano, daemon=True).start()


def proceso_segundo_plano():
 global number_success, number_failed, value
 if value == False:
  verificar_conexion()
 else:
  number_success = 0
  number_failed = 0
  etiqueta_success.setText(f"<span style='color:#fff;'>Success: </span> {number_success}")
  etiqueta_error.setText(f"<span style='color:#fff;'>Error: </span> {number_failed}")
  for _ in range(5):
   verificar_conexion_con_contador()
   time.sleep(0.5)

 btn.setEnabled(True)


def verificar_conexion():
 link = "https://www.google.com"
 try:
  req = requests.get(link, timeout=5).status_code
  if req == 200:
   info.setText("Conexion Estable")
   info.setStyleSheet("color:#1EFF00;")
  else:
   info.setText(f"Status {req}")
 except:
  info.setText("Error de conexion")
  info.setStyleSheet("color: #FF0000;")


def verificar_conexion_con_contador():
 global number_success, number_failed
 link = "https://www.google.com"
 try:
  req = requests.get(link, timeout=5).status_code
  if req == 200:
   number_success += 1
   etiqueta_success.setText(f"<span style='color:#fff;'>Success: </span> {number_success}")
   info.setText("Conexion Estable")
   info.setStyleSheet("color:#1EFF00;")
  else:
   number_failed += 1
   etiqueta_error.setText(f"<span style='color:#fff;'>Error: </span> {number_failed}")
   info.setText(f"Status {req}")
 except:
  number_failed += 1
  etiqueta_error.setText(f"<span style='color:#fff;'>Error: </span> {number_failed}")
  info.setText("Error de conexion")
  info.setStyleSheet("color: #FF0000;")


def toggle_auto():
 info.setText(f"{default_info}")
 info.setStyleSheet("color:#fff;")
 global value
 if btn_auto.isChecked():
  value = True
  btn_auto.setText("ON")
  etiqueta_success.show()
  etiqueta_error.show()
 else:
  value = False
  btn_auto.setText("OFF")
  etiqueta_success.hide()
  etiqueta_error.hide()


app = QApplication(sys.argv)
app.setStyleSheet("""
#info{ font-weight:bold; }
QWidget{ background:#000; color:#fff; }
#btn{ border-radius:50px; border:1px solid #fff; color:#00FF44; }
#btn_auto{ background:red; border-radius:4px; border:1px solid #999; font-weight:bold; }
#btn_auto:checked{ background:green; }
#etiqueta{ font-weight:bold; font-size:14px; font-style:italic; }
#etiqueta_success, #etiqueta_error{ font-weight:bold; }
#etiqueta_success{ color:#1EFF00; }
#etiqueta_error{ color:#FF2200; }
""")

window = QWidget()
window.setWindowTitle("Verificar Conexion")
window.setFixedSize(300, 200)

etiqueta = QLabel("LOOP 5", window)
etiqueta.setGeometry(180, 10, 55, 25)
etiqueta.setObjectName("etiqueta")

btn_auto = QPushButton("ON", window)
btn_auto.setGeometry(235, 10, 45, 25)
btn_auto.setObjectName("btn_auto")
btn_auto.setCheckable(True)
btn_auto.setChecked(True)
btn_auto.toggled.connect(toggle_auto)

btn = QPushButton("Verificar", window)
btn.setGeometry(100, 50, 100, 100)
btn.setObjectName("btn")
btn.clicked.connect(iniciar_verificacion)

etiqueta_success = QLabel(f"<span style='color:#fff;'>Success: </span> {initial_number}", window)
etiqueta_success.setGeometry(5, 2, 80, 40)
etiqueta_success.setObjectName("etiqueta_success")

etiqueta_error = QLabel(f"<span style='color:#fff;'>Error: </span>{initial_number}", window)
etiqueta_error.setGeometry(5, 35, 80, 20)
etiqueta_error.setObjectName("etiqueta_error")

info = QLabel(f"{default_info}", window)
info.setGeometry(75, 140, 150, 50)
info.setAlignment(Qt.AlignCenter)
info.setObjectName("info")

author = QLabel(
    "By: <span style='color:#008506; font-weight:bold;'>PGX</span>", window)
author.setGeometry(5, 170, 80, 30)
author.setStyleSheet("color:#fff; font-size:10px; font-style:italic;")

window.show()
sys.exit(app.exec())
