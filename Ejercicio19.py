#Ejercicio 19
#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que seleccionamos la opción de "Salir".
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez

opcion = 0

while opcion != 3:
    print("--------- MENU ---------")
    print("1. Saludar")
    print("2. Sumar dos numeros")
    print("3. Salir")
    opcion = int(input("Elija una opcion: "))

    if opcion == 1:
        print("Hola!")
    elif opcion == 2:
        a = float(input("Primer numero: "))
        b = float(input("Segundo numero: "))
        print("Resultado:", a + b)
    elif opcion == 3:
        print("Adios")
    else:
        print("Opcion no valida")