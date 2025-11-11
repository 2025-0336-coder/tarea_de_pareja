#Escribir un programa que almacene en una lista los números del 1 al 10 y
#los muestre por pantalla en orden inverso separados por comas.

numeros = [int(x) for x in input("Escribe los números ganadores separados por espacios: ").split()]
numeros.sort()
print(numeros)

