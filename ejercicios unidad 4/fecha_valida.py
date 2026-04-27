try:
    dia=int(input("Ingrese el dia: "))
    mes=int(input("Ingrese el mes (1-12): "))
    año=int(input("Ingrese el año: "))
except ValueError:
    print("Ingresar solo numeros enteros")
else:
    if (dia == 29 and mes == 2):
        if (año % 4 == 0) and (año % 100 != 0) or (año % 400 == 0):
            print("la fecha es valida")
        else:
            print("la fecha no es valida")
    elif (dia == 28 and mes == 2):
        print("la fecha es valida")
    elif (dia == 31 and mes == 1) or (dia == 31 and mes == 3) or (dia == 31 and mes == 5) or (dia == 31 and mes == 7) or (dia == 31 and mes == 8) or (dia == 31 and mes == 10) or (dia == 31 and mes == 12):
        print("la fecha es valida")
    elif (dia == 30 and mes == 4) or (dia == 30 and mes == 6) or (dia == 30 and mes == 9) or (dia == 30 and mes == 11):
        print("la fecha es valida")
    else:
        print("la fecha no es valida")