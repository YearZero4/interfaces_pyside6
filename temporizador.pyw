import time, threading


def temporizador(minutos_iniciales=3):
 segundos_totales = minutos_iniciales * 60
 for segundos_restantes in range(segundos_totales, -1, -1):
  minutos = segundos_restantes // 60
  segundos = segundos_restantes % 60
  print(f"{minutos:02d}m:{segundos:02d}s")
  time.sleep(1)
 print("¡TIEMPO TERMINADO! ")

hilo = threading.Thread(target=temporizador)
hilo.start()

print("xd")
