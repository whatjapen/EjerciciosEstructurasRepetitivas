#Ejercicio 18
#Hacer un programa que muestre un cronómetro, indicando las horas, minutos y segundos.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez

import time

for h in range(0, 24):
    for m in range(0, 60):
        for s in range(0, 60):
            print(f"{h:02d}:{m:02d}:{s:02d}")
            time.sleep(1)