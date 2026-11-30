#Ejercicio 15
#Una persona adquirió un producto para pagar en 20 meses. El primer mes pagó 10 €, el segundo 20 €, el tercero 40 € y así sucesivamente. Realizar un algoritmo para determinar cuánto debe pagar mensualmente y el total de lo que pagó después de los 20 meses.
#Fecha: 30/11/2026
#Por: Juan Agea Rodríguez

pago = 10
total = 0

for mes in range(1, 21):
    print("Mes", mes, "- Pago:", pago, "€")
    total += pago
    pago = pago * 2        # el siguiente mes paga el doble

print("Total pagado:", total, "€")