#Ejercicio 9
#Escribe un programa que dados dos números, uno real (base) y un entero positivo (exponente), saque por pantalla el resultado de la potencia. No se puede utilizar el operador de potencia.
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez
#Se pide la base
base=int(input("Ingrese la base: "))
#Se da un valor predeterminado al entero y ka solucion
entero=1
solucion=1
#Mientras que entero sea mayor que 0 (osea positivo)
while entero>0:
    #pedir el entero
    entero=int(input("Ingrese el exponente: "))
    #Repetir las veces que indique el exponente con el for
    for numero in range(entero):
        solucion=solucion*base
        print(solucion)