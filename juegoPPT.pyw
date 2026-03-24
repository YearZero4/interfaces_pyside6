import random
import sys
from PySide6.QtWidgets import QApplication, QLabel, QPushButton, QWidget
from PySide6.QtCore import Qt, QTimer

optArray = ["PIEDRA", "PAPEL", "TIJERA"]
cantidad = len(optArray) - 1
initial_points = 0
increment_point = 5
temporizadorStart = True
segundos_restantes = 180


def evalGame(user, pc):
 global initial_points
 if (user == "PIEDRA" and pc == "TIJERA") or (user == "PAPEL" and pc == "PIEDRA") or (user == "TIJERA" and pc == "PAPEL"):
  initial_points += increment_point
  points.setText(f"Total de Puntos: <span style='color: #39F500; font-weight:bold;'>{initial_points}</span>")
  return "Ganastes"
 elif user == pc:
  return "Empate"
 else:
  if initial_points > 0:
   initial_points -= increment_point
  points.setText(f"Total de Puntos: <span style='font-weight:bold;'>{initial_points}</span>")
  return "Perdistes"


def game(optUser):
 global temporizadorStart
 if temporizadorStart:
  temporizadorStart = False
  timer.start(1000)
 nrandom = random.randint(0, cantidad)
 optPC = optArray[nrandom]
 result = evalGame(optUser, optPC)
 result0.setText(f"{optUser} vs {optPC}<br><span style='color: #000; font-size: 28px; font-weight: bold;'>{result}</span>")


def actualizar_temporizador():
 global segundos_restantes
 segundos_restantes -= 1
 minutos = segundos_restantes // 60
 segundos = segundos_restantes % 60
 time0.setText(f"Tiempo: <span style='font-weight:bold;'>{minutos:02d}min {segundos:02d}seg</span>")
 if segundos_restantes <= 0:
  timer.stop()
  tiempo_agotado()


def tiempo_agotado():
 btn1_piedra.setEnabled(False)
 btn2_papel.setEnabled(False)
 btn3_tijera.setEnabled(False)
 result0.setText(
     "<span style='color:yellow; font-size:28px; font-weight:bold;'>¡TIEMPO AGOTADO!</span>")
 btn_reintentar.show()


def reiniciar():
 global initial_points, segundos_restantes, temporizadorStart
 initial_points = 0
 segundos_restantes = 180
 temporizadorStart = True
 points.setText(f"Total de Puntos: <span style='font-weight:bold;'>{initial_points}</span>")
 time0.setText("Tiempo: <span style='font-weight:bold;'>03min 00seg</span>")
 result0.setText("SELECCIONE SU OPCION")
 btn1_piedra.setEnabled(True)
 btn2_papel.setEnabled(True)
 btn3_tijera.setEnabled(True)
 btn_reintentar.hide()


app = QApplication(sys.argv)
app.setStyleSheet("""
QWidget{ background:#941800; }
QPushButton{ color:#fff; background:#5C1000; border:1px solid #fff; border-radius:4px; }
QPushButton:hover{ background:#6B1300; }
#points, #time{ color: #fff; }
""")

window = QWidget()
window.setWindowTitle("Piedra, Papel o Tijera")
window.resize(500, 350)

btn1_piedra = QPushButton("PIEDRA", window)
btn1_piedra.setGeometry(20, 40, 140, 70)
btn2_papel = QPushButton("PAPEL", window)
btn2_papel.setGeometry(180, 40, 140, 70)
btn3_tijera = QPushButton("TIJERA", window)
btn3_tijera.setGeometry(340, 40, 140, 70)

btn1_piedra.clicked.connect(lambda: game("PIEDRA"))
btn2_papel.clicked.connect(lambda: game("PAPEL"))
btn3_tijera.clicked.connect(lambda: game("TIJERA"))

result0 = QLabel("SELECCIONE SU OPCION", window)
result0.setGeometry(20, 170, 460, 70)
result0.setStyleSheet("color:#fff; font-size:24px; font-style:italic;")
result0.setAlignment(Qt.AlignCenter)

points = QLabel(f"Total de Puntos: <span style='font-weight:bold;'>{initial_points}</span>", window)
points.setGeometry(5, 300, 200, 20)
points.setObjectName("points")

time0 = QLabel(
    "Tiempo: <span style='font-weight:bold;'>03min 00seg</span>", window)
time0.setGeometry(5, 320, 200, 20)
time0.setObjectName("time")

btn_reintentar = QPushButton("REINTENTAR", window)
btn_reintentar.setGeometry(180, 250, 140, 40)
btn_reintentar.clicked.connect(reiniciar)
btn_reintentar.hide()

timer = QTimer()
timer.timeout.connect(actualizar_temporizador)

window.show()
sys.exit(app.exec())
