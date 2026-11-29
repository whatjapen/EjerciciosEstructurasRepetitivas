#Ejercicio 7
#Realizar un algoritmo que muestre la tabla de multiplicar de un número introducido por teclado.
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez
mult=[1,2,3,4,5,6,7,8,9,10]
resp=(int(input("Introduce un numero: ")))
for num in mult:
    sol=resp*num
    print (num, "X",resp, "=", sol)