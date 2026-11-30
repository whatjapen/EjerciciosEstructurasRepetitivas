#Ejercicio 12
#Realizar un algoritmo para determinar cuánto ahorrará una persona en un año, si al final de cada mes deposita cantidades variables de dinero; además, se quiere saber cuánto lleva ahorrado cada mes.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez
NOMBRE=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
meses=0
lista=[]
while meses != 12:
    meses=meses+1
    numero=int(input("Ingrese ahorro para" + " " + NOMBRE[meses-1] + " " + ": "))
    lista.append([NOMBRE[meses-1], numero])
print(lista)