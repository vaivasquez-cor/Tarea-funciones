#control de notas



notas = {

    "Pedro": 5.5,
    "María": 6.2,
    "Juan": 4.8,
    "Ana": 7.0

    }

def ingresar_estudiante():
    nom=input("Ingrese nombre de estudiante")
    if nom in notas:
        x=notas.get(nom)
        print(f"La nota de {nom} es {x}")
        if x>=4.0:
            print("Aprobado")
        else:
            print("Reprobado")
    else:
        print("Alumno no encontrado")

ingresar_estudiante()