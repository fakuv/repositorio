try:
    print("Este es el menu: \n 1. Hamburgesa = 13000 \n 2. Pizza = 20000 \n 3 .Ensalada = 10000 \n 4. Empanada = 25000  \n 1. Agua = 3000 \n 2. Gaseosa = 5000")
    comida=int(input("Escriba el numero de la comida: "))
    bebida=int(input("Escriba el numero de la bebida: "))
except ValueError:
    print("Error, ingrese el precio de la comida")
else:
    if (comida == 1):
        precio_comida=13000
    elif (comida == 2):
        precio_comida=20000
    elif (comida == 3):
        precio_comida=10000
    else:
        precio_comida=25000
    if (bebida == 1):
        precio_bebida=3000
    else:
        precio_bebida=5000
    
    total= precio_comida + precio_bebida
    
    if (comida == 3) and (bebida == 1):
        descuento=total*0.20
        total_descuento= total - descuento
        print("precio:", total_descuento)
    elif (comida == 2) and (bebida == 2):
        recargo=total*0.10
        total_recargo= total + recargo
        print("precio:", total_recargo)
    else:
        print("precio:",total)