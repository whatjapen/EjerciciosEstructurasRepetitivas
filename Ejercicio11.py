#Ejercicio 11
#Escribe un programa que diga si un número introducido por teclado es o no primo. Un número primo es aquel que sólo es divisible entre él mismo y la unidad. Nota: Es suficiente probar hasta la raíz cuadrada del número para ver si es d.ivisible por algún otro número.
#Fecha: 29/11/2026
#Por: Juan Agea Rodríguez
numero=int(input("Ingrese un numero: "))
if numero<=1:
    primo=False
else:
    primo=True
    d = 2
    while d *d <= numero and primo:
        if numero%d == 0:
            primo=False
        else:
            d += 1
if primo:
    print(numero, "es primo")
else:
    print(numero, "no es primo")