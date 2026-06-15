estudiantes=[]

def menu_imprimir():
    menu= """
    1. Agregar estudiante
    2. Buscar estudiante
    3. Eliminar estudiante
    4. Mostrar estudiantes
    5. Salir
    """
    print(menu)

def verificar():
    opc = input("Seleccione opcion")
    return opc

def opcion1():
    print("Agregar estudiante")

    nombre=input("Agregue estudiante")
    estudiantes.append(nombre)


def opcion2():
    print("Buscar estudiante")
    buscar = input("Ingrese nombre de estudiante a buscar")
    if buscar in estudiantes:
        y=estudiantes.index(buscar)
        print("Estudiante encontrado, su numero de lista es:", y )
    else:
        print("Estudiante no encontrado")

def opcion3():
    print("Eliminar estudiante")
    eliminar = input("Ingrese nombre de estudiante a buscar")
    if eliminar in estudiantes:
        estudiantes.remove(eliminar)
    else:
        print("Estudiante no encontrado")

def opcion4():
    for x in estudiantes:
            print(x)

def opcion5():
    print("Salir")
    exit()

while True:
    menu_imprimir()
    opc = verificar()
    if opc =="1":
        opcion1()

    elif opc == "2":
        opcion2()
        
    elif opc == "3":
        opcion3()
    elif opc == "4":
        opcion4()

    elif opc == "5":
        opcion5()
    else:
        print("Numero no encontrado, seleccione uno del 1-5")