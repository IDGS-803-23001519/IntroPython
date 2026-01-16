"""
Pedir al usuario que ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuantas veces se repitieron 
separarlos entre pareales e impares

CUANTO SE REPITE Y CUANTAS VECES SE REPITIO
LISTA CON NUMERO PARES Y OTRA CON NUMEROS IMPARES

"""

numeros = []

for i in range(20):
    num = int(input("Ingresa un número: "))
    numeros.append(num)

numeros.sort()
pares = []
impares = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Lista ordenada:")
print(numeros)

print("Números pares:")
print(pares)

print("Números impares:")
print(impares)

print("Números repetidos:")
ya_mostrados = []

for n in numeros:
    if numeros.count(n) > 1 and n not in ya_mostrados:
        print(n, "-", numeros.count(n))
        ya_mostrados.append(n)
