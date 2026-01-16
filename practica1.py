a=int(input("Ingresar el valor de a: "))
b=int(input("Ingresar el valor de b: "))

i = 0
suma = ""
total = 0

while i < b:
    suma = suma + str(a)
    total = total + a
    if i < b - 1:
        suma = suma + "+"
    i = i + 1

print ("salida =", suma, "=", total )

