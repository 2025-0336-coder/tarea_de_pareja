#Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y
# Lengua) en una lista, pregunte al usuario la nota que ha sacado en cada asignatura y eliminación de la lista las
# asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas que el usuario tiene que repetir.
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]

repetir = []

print('Evaluemos si aprobaste en vace a 100')
for asignatura in asignaturas:
    nota = float(input(f"¿Qué nota has sacado en {asignatura}? "))
    if nota < 50:
        repetir.append(asignatura)

if repetir:
    print("Tienes que repetir las siguientes asignaturas:")
    for asignatura in repetir:
        print(asignatura)
else:
    print("¡Felicidades! Has aprobado todas las asignaturas 🎉")
