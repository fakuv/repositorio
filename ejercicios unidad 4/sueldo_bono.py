try:
    sueldo=float(input("Ingrese su sueldo: "))
    antiguedad=int(input("Ingrese sus años de antiguedad: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if (antiguedad > 10):
        bono= (sueldo/100)*10
        total_sueldo= (sueldo + bono)
    elif (antiguedad > 5):
        bono= (sueldo/100)*7
        total_sueldo= (sueldo + bono)
    else:
        bono= (sueldo/100)*5
        total_sueldo= (sueldo + bono)
    if sueldo < 500000:
        extra= (sueldo/100)*3
        total= extra + total_sueldo
        print("El sueldo es de:",total)
    else:
        print("El sueldo es de:",total_sueldo)
finally:
    print("Gracias por usar mi programa :D")