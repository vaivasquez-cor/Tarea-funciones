estudiantes = {}
notas = []

#notas = {
#"Pedro": [5.0, 6.0, 4.5],
#}
def menu():
    menu="""
    1. Agregar estudiante
    2. Agregar nota
    3. Mostrar estudiantes
    4. Mostrar promedio de un estudiante
    5. Mostrar todos los promedios
    6. Salir
    """
    print(menu)

def opciones():
    opc = input("Elija una opcion")
    return opc

def agregar_estudiante(nom):
    print("Agregar estudiante")
    nom = input("Agregue un estudiante")
    return nom
    


def agregar_nota():
    buscar = input("Indique el estudiante que desea para ponerle la nota")
    if buscar == estudiantes:
        while True:
            try:
                nota=float(input("Agregue nota"))
                estudiantes[buscar]=nota
                    #y=estudiantes.index(buscar)
                    #notas.insert(y,nota)
            except:
                print("Error! Ingrese numeros")
    else:
        print("Estudiante no encontrado")
    return nota

estudiantes= {
    nom:agregar_nota
}

while True:
    menu()
    opc = opciones()
    if opc == "1":
        agregar_estudiante()

    elif opc == "2":
        agregar_nota()
        
    elif opc == "3":
        for x in estudiantes:
            print(x)

    elif opc == "4":
        search = input("Indique el estudiante que desea mostrar su promedio")
        if search in estudiantes:
            pass
        else:
            pass

        pass
    elif opc == "5":
        pass
    elif opc == "6":
        print("Salir")
        exit()
    else:
        print("Numero no existe, seleccione del 1-5")