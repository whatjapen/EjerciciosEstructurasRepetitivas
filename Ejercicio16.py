#Ejercicio 16
#Una empresa les paga a sus empleados con base en las horas trabajadas en la semana. Realice un algoritmo para determinar el sueldo semanal de N trabajadores y, además, calcule cuánto pagó la empresa por los N empleados.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez

n = int(input("Numero de trabajadores: "))
tarifa = float(input("Precio por hora: "))
total_empresa = 0

for i in range(1, n + 1):
    horas = float(input("Horas semanales del trabajador " + str(i) + ": "))
    sueldo = horas * tarifa
    print("Sueldo del trabajador", i, ":", sueldo)
    total_empresa += sueldo

print("Total pagado por la empresa:", total_empresa)