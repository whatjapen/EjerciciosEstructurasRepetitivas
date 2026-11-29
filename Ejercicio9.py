#Ejercicio 8
#Escribe un programa que dados dos números, uno real (base) y un entero positivo (exponente), saque por pantalla el resultado de la potencia. No se puede utilizar el operador de potencia.
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez
base=int(input("Ingrese la base: "))
entero=1
solucion=1
while entero>0:
    entero=int(input("Ingrese el exponente: "))
    for numero in range(entero):
        solucion=solucion*base
        print(solucion)