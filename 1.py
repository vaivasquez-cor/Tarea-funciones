#agenda telefonica

dic={}
lista_nombres=[]
lista_numeros=[]

def solicitar_usuario():
    for x in range(3):
        nom = input("Ingrese el nombre")
        while True:
            try:
                numero = int(input("Ingrese numero telefonico"))
                break

            except:
                print("Error! Ingrese numeros enteros")
        lista_nombres.append(nom)
        lista_numeros.append(numero)


def diccionario():
    dic={ 
        "nombres":lista_nombres,
        "telefonos":lista_numeros

        }
    return dic
imprimir = diccionario()


def mostrar_agenda():
    print(imprimir)
    

solicitar_usuario()

mostrar_agenda()
