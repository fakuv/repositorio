try:
    edad = int(input("Ingrese su edad: "))
    monto = float(input("Ingrese el monto total de compra: "))
except ValueError:
    print("Erorr en el ingreso de datos")
else:
    if (edad >= 18):
        print("Mayor de edad")
    else:
        print("Menor de edad")
    
    if edad >= 18 and monto >= 10000:
        print("Compra: Alta")
        print("Descuento del 15%")
    elif edad < 18 and monto >= 5000:
        print("Compra: Media")
        print("Descuento del 10%")
    else:
        print("Compra: Baja")
        print("Sin descuento")
finally:
    print("Gracias por usar mi programa :D")