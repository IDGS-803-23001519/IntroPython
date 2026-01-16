texto='desarroyo web profecional utl'   # Guarda un texto en una variable

print(texto)              # Muestra el texto original
print(texto.lower())      # Convierte todo el texto a minúsculas
print(texto.upper())      # Convierte todo el texto a mayúsculas
print(texto.title())      # Pone la primera letra de cada palabra en mayúscula
print(texto.find("al"))   # Busca la posición donde aparece "al" 
print(texto.count("e"))   # Cuenta cuántas veces aparece la letra "e"

print(texto.replace("e","a"))   # Reemplaza todas las letras "e" por "a"

cadenaSeparada=texto.split(" ")  # ❌ Intenta separar el texto, pero esto provoca error porque "" no es un separador válido
print(cadenaSeparada)           # Muestra la cadena separada (no se ejecuta por el error)
