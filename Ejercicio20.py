#Ejercicio 20
#Mostrar en pantalla los N primeros números primos. Se pide por teclado la cantidad de números primos que queremos mostrar.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez

n = int(input("Cuantos primos quiere ver: "))
encontrados = 0
c = 2

while encontrados < n:
    primo = True
    d = 2
    while d * d <= c and primo:
        if c % d == 0:
            primo = False
        else:
            d += 1

    if primo:
        print(c)
        encontrados += 1
    c += 1         # siempre suma, sea primo o no