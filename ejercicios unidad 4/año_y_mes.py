try:
    mes=int(input("Ingrese el mes (1-12): "))
    año=int(input("Ingrese el año: "))
except ValueError:
    print("Ingresar solo numeros enteros")
else:
    if mes == 2:
        if (año % 4 == 0) and (año % 100 != 0) or (año % 400 == 0):
            print("El", año, "es bisiesto, el mes es", mes, "y tiene 29 dias")
        else:
            print("El año es", año, "el mes es", mes, "y tiene 28 dias")
    elif (mes == 1) or (mes == 3) or (mes == 5) or (mes == 7) or (mes == 8) or (mes == 10) or (mes == 12):
        print("El año es", año, "el mes es", mes, "y tiene 31 dias")
    elif (mes == 4) or (mes == 6) or (mes == 9) or (mes == 11):
        print("El año es", año, "el mes es", mes, "y tiene 30 dias")