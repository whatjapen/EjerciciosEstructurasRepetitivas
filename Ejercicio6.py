#Ejercicio 6
#Escribir un programa que imprima todos los números pares entre dos números que se le pidan al usuario.
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez

#Pide el inicio y el fin de la secuencia
inicio=int(input("Ingrese el primer numero: "))
fin=int(input("Ingrese el segundo numero: "))
#Si la secuencia tiene un numero al final en el inicio, invierte variables
if inicio>fin:
    inicio, fin = fin, inicio
#Pone el inicio y el fin de la secuencia insertada.
print (f"Numeros pares {inicio} y {fin}")
#Revisa cada numero, le da la variable "numero" y verifica si es par, si lo es lo imprime.
for numero in range(inicio, fin+1):
    if numero % 2 == 0:
        print(numero)
