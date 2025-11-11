#Escribir un programa que pregunte al usuario los números ganadores de la lotería primitiva, 
#los almacene en una lista y los muestre por pantalla ordenados de menor a mayor.

numeros = []

for i in range(6):
    numeros.append(int(input("Introduce un número ganador: ")))

# Ordenar los números
numeros.sort()

# Mostrar el resultado
print("Los números ganadores ordenados son:", numeros)

