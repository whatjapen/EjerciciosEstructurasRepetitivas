#Ejercicio 5
#Algoritmo que pida caracteres e imprima ‘VOCAL’ si son vocales y ‘NO VOCAL’ en caso contrario, el programa termina cuando se introduce un espacio.
#Fecha: 26/11/2026
#Por: Juan Agea Rodríguez

#Tiene una cadena con las vocales en mayuscula y minuscula
vocales="aeiouAEIOU"
#Se pide
caracter=str(input("Ingrese un caracter: "))
#Si pones espacio se rompe el while.
while caracter != " ":
    caracter = str(input("Ingrese un caracter: "))
    #Analiza letra por letra y valora si esta en la cadena.
    for letra in caracter:
        if letra in vocales:
            print(letra, "-> VOCAL")
        else:
            print("NO VOCAL")