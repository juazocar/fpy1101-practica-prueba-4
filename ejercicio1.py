def mostrar_estudiantes(lista_estudiantes):
    for est in lista_estudiantes:
        print(est)

def registrar_estudiante():
    rut     = input("Ingrese el rut: ")
    nombre  = input("Ingrese el nombre: ")
    edad    = int(input("Ingrese la edad: "))
    carrera = input("Ingrese la carrera: ")

    estudiante = {
        "rut": rut,
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera
    }

    return estudiante


estudiantes = []

for indice in range(3):
    diccionario_estudiante = registrar_estudiante()
    estudiantes.append(diccionario_estudiante)

mostrar_estudiantes(estudiantes)

