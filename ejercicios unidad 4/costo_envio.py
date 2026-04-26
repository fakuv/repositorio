try:
    peso=float(input("Ingresar el total del peso: "))
    destino=input("El destino es interior?: ")
    cliente=input("Usted es cliente premium?: ")
except ValueError:
    print("Error en el ingreso de datos")
else:
    if(peso <= 5) and (destino == "Si" or destino == "si") and (cliente == "Si" or cliente == "si"):
        recargo=(2000/100)*15
        total=(2000 + recargo)
        descuento=(total/100)*20
        totalP=(total-descuento)
        print("Costo: $2000")
        print("Recargo del 15% que es de:", recargo)
        print("Total con el descuento del 20% por ser cliente Premium:",totalP )
    elif(peso <= 5) and (destino == "Si" or destino == "si") and (cliente == "No" or cliente == "no"):
        recargo=(2000/100)*15
        total=(2000 + recargo)
        print("Costo: $2000")
        print("Recargo del 15% que es de:", recargo)
        print("Total:",total )
    elif(peso <= 5) and (destino == "No" or destino == "no") and (cliente == "Si" or cliente == "si"):
        descuento=(2000/100)*20
        total=(2000 - descuento)
        print("Costo: $2000")
        print("Total con el descuento del 20% por ser cliente Premium:",total )
    elif(peso <= 5) and (destino == "No" or destino == "no") and (cliente == "No" or cliente == "no"):
        print("Costo: 2000")
    elif(peso <= 20) and (destino == "Si" or destino == "si") and (cliente == "Si" or cliente == "si"):
        recargo=(5000/100)*15
        total=(5000 + recargo)
        descuento=(total/100)*20
        totalP=(total-descuento)
        print("Costo: $5000")
        print("Recargo del 15% que es de:", recargo)
        print("Total con el descuento del 20% por ser cliente Premium:",totalP )
    elif(peso <= 20) and (destino == "Si" or destino == "si") and (cliente == "No" or cliente == "no"):
        recargo=(5000/100)*15
        total=(5000 + recargo)
        print("Costo: $5000")
        print("Recargo del 15% que es de:", recargo)
        print("Total:",total )
    elif(peso <= 20) and (destino == "No" or destino == "no") and (cliente == "Si" or cliente == "si"):
        descuento=(5000/100)*20
        total=(5000 - descuento)
        print("Costo: $5000")
        print("Total con el descuento del 20% por ser cliente Premium:",total )
    elif(peso <= 20) and (destino == "No" or destino == "no") and (cliente == "No" or cliente == "no"):
        print("Costo: 5000")
    elif(peso > 20) and (destino == "Si" or destino == "si") and (cliente == "Si" or cliente == "si"):
        recargo=(10000/100)*15
        total=(10000 + recargo)
        descuento=(total/100)*20
        totalP=(total-descuento)
        print("Costo: $10000")
        print("Recargo del 15% que es de:", recargo)
        print("Total con el descuento del 20% por ser cliente Premium:",totalP )
    elif(peso > 20) and (destino == "Si" or destino == "si") and (cliente == "No" or cliente == "no"):
        recargo=(10000/100)*15
        total=(10000 + recargo)
        print("Costo: $10000")
        print("Recargo del 15% que es de:", recargo)
        print("Total:",total )
    elif(peso > 20) and (destino == "No" or destino == "no") and (cliente == "Si" or destino == "si"):
        descuento=(10000/100)*20
        total=(10000 - descuento)
        print("Costo: $10000")
        print("Total con el descuento del 20% por ser cliente Premium:",total )
    elif(peso > 20) and (destino == "No" or destino == "no") and (cliente == "No" or destino == "no"):
        print("Costo: 10000")
finally:
    print("Gracias por usar mi programa :D")