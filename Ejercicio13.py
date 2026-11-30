#Ejercicio 13
#Una empresa tiene el registro de las horas que trabaja diariamente un empleado durante la semana (seis días) y requiere determinar el total de éstas, así como el sueldo que recibirá por las horas trabajadas.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez.

precio_hora = float(input("Ingrese el precio por hora: "))
total = 0

for dia in range(1, 7):
    horas = float(input("Horas trabajadas el dia " + str(dia) + ": "))
    total += horas

sueldo = total * precio_hora
print("Total de horas:", total)
print("Sueldo:", sueldo)