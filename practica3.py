"""
pedir el numero al usuario y mostrar tabla de multiplicar del numero
"""

num1 = int(input("Ingresa un numero: "))

print("Tabla del multiplicar del numero: ", num1 )

for i in range(1, 11):
    re = num1 * i
    print(num1, "x", i, "=", re)

