#inventario de tienda

inventario = {
"Laptop": 10,
"Mouse": 25,
"Teclado":15
}

#1.Mostrar los productos disponibles.
#2. Solicitar un producto.
#3.Solicitar una cantidad a vender.
#4. Verificar si existe suficiente stock.
#5. Actualizar el inventario.
#6.Mostrar el inventario actualizado.
def solicitar_inventario():
    for x in inventario:

        print( x,"-",inventario [x])

    solicitud = input("Que producto desea solicitar?")
    if solicitud in inventario:
        y=inventario.get(solicitud)
        while True:
            try:
                vender=int(input("Que cantidad desea vender"))
                if vender > y:
                    print("Stock insuficiente")
                    continue
                else:
                    inventario[solicitud]=y-vender
                    break
            except:
                print("Error! Ingrese numeros")
    else:
        print("Producto no encontrado")
    print(solicitud)
    return solicitud


solicitud =solicitar_inventario()
print( solicitud,":", inventario.get(solicitud),"unidades")