try:
    edad=int(input("Ingrese su edad: "))
    dosis=int(input("Ingrese la cantidad de vacunas que tiene: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if (edad >= 18):
        print("Mayor de edad")
    else:
        print("Menor de edad")
    if (edad >= 18) and (dosis == 2):
        print("Estado: Completo")
        print("Pase sanitario habilitado")
    elif (edad < 18) and (dosis == 2):
        print("Estado: Completo")
        print("Apto para actividades escolares")
    elif (dosis == 1):
        print("Estado: Parcial")
        print("Debe completar el esquema")
    else:
        print("Estado: Sin vacunar")
        print("Debe completar el esquema")
finally:
    print("Gracias por usar mi programa :D")