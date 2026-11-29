#Ejercicio 8
#Escribe un programa que pida el límite inferior y superior de un intervalo. Si el límite inferior es mayor que el superior lo tiene que volver a pedir. A continuación, se van introduciendo números hasta que introduzcamos el 0. Cuando termine el programa dará las siguientes informaciones:
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez

#Se pide el limite superior e inferior  y si el inferior es superior al superior se piden de nuevo
linferior=int(input("Ingrese el limite inferior: "))
lsuperior=int(input("Ingrese el limite superior: "))
while linferior>lsuperior:
    linferior = int(input("Ingrese el limite inferior: "))
    lsuperior = int(input("Ingrese el limite superior: "))
#Variables por defecto
suma = 0
exterior = 0
igual=0
num = 1
#Mientras que el imput no sea 0 se evalua si el numero esta en el rango, si esta afuera o si es un de los extremos del rango.
while num != 0:
    num = int(input("Ingrese un numero: "))
    if linferior < num < lsuperior:   # intervalo abierto
        suma += num
    elif num < linferior+1 or num > lsuperior:
        exterior = exterior + 1
    elif num == linferior or num == lsuperior:
        if num==linferior:
            igual=linferior
        elif num==lsuperior:
            igual=lsuperior
#parche para que no cuente como exterior el 0 que pones para salir del bucle.
if num==0:
    exterior=exterior-1
#Soluciones.
print("La suma de los numeros dentro del intervalo es:", suma)
print("números están fuera del intervalo:", exterior)
print("introducido algún número igual a los límites del intervalo y es:", igual)