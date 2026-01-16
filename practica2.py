'''realizar un programa que nos permita realizar las operaciones básicas +, -, *,/
utilizando una función  para cada operación y pedir los dos parámetros, lo primero que se 
visualizara será el menú
1. Suma,
2. Resta,
3. Multiplicar
4. Dividir,
5. Salir

Opcion:
Luego de realizar la operación se debe mostrar el resultado y regresar al menú

'''

import os

def suma(a, b):
    resultado = a + b
    return resultado

def resta(a, b):
    resultado = a - b
    return resultado

def multiplicar(a,b):
    resultado = a * b
    return resultado

def dividir(a, b):
    resultado = a / b
    return resultado

def menu():
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

def main():
    opcion = ""

    while opcion != "5":
        os.system("cls")
        menu()

        opcion = input("Opcion: ")

        if opcion != "5":
            num1 = input("Ingresa el primer numero: ")
            num2 = input("Ingresa el segundo numero: ")

            num1 = int(num1)
            num2 = int(num2)

            if opcion == "1":
                resultado = suma(num1, num2)
                print("La suma es:", resultado)
            elif opcion == "2":
                resultado = resta(num1, num2)
                print("La resta es:", resultado)
            elif opcion == "3":
                resultado = multiplicar(num1, num2)
                print("La multiplicación es:", resultado)
            elif opcion == "4":
                resultado = dividir(num1,num2)
                print("La división es:", resultado)
        elif opcion == "5":
            print("Saliendo del programa. Hasta luegooo")
            
        os.system("pause")
        
if __name__=="__main__":
    main()