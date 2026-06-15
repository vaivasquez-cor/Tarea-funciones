#mayor y menor
acumulador=0

lista=[]

def ingresar_numeros(acumulador):
    for x in range (8):
        while True:
            try:
                num = int(input("Ingrese numero"))
                lista.append(num)
                if num > acumulador:
                    acumulador=num
                    break
                else:
                    break
            except:
                print("Error! Ingrese numero")
    lista.sort()
#print(lista)

def imprimir():
    print("Numero menor es", lista[0])
    print("Numero mayor es", lista[-1])


ingresar_numeros(acumulador)
imprimir()