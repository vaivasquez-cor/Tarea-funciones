#promedio de numeros
numeros=[]
acumulador=0

def promedio(acumulador):
    for x in range (5):
        while True:
            try:
                num = int(input("Ingrese un numero"))
                break
            except:
                print("Error! Necesita ingresar un numero")
        numeros.append(num)
        acumulador+=num
    

    print("Suma:",acumulador)
    print("Promedio:",acumulador/5)

#lista
promedio(acumulador)
print("lista: ")
for x in numeros:

    print(x)