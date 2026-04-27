try:
    precio=float(input("Ingrese el precio: "))
    cuotas=int(input("Ingrese la cantidad de cuotas (1,3,6,12): "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if cuotas == 1:
        print("Precio final:", precio)
    elif cuotas == 3:
        interes= (precio/100)*10
        total= precio + interes
        print("Precio final:", total,"el valor por cuota es de:", total / 3)
    elif cuotas == 6:
        interes= (precio/100)*20
        total= precio + interes
        print("Precio final:", total,"el valor por cuota es de:", total / 6)
    elif cuotas == 12:
        interes= (precio/100)*40
        total= precio + interes
        print("Precio final:", total,"el valor por cuota es de:", total / 12)
    else:
        print("Error en el ingreso de cuotas")
