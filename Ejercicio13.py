precio_hora = float(input("Ingrese el precio por hora: "))
total = 0

for dia in range(1, 7):
    horas = float(input("Horas trabajadas el dia " + str(dia) + ": "))
    total += horas

sueldo = total * precio_hora
print("Total de horas:", total)
print("Sueldo:", sueldo)