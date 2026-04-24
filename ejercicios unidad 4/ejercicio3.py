try:
    edad = int(input("Ingrese su edad: "))
    porcentaje = float(input("Ingrese su porcentaje de asistencias: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if (edad >= 18):
        print("Mayor Edad")
    else:
        print("Menor de edad")
    
    if (edad < 18 and porcentaje >= 75):
        print("Asistencia: Buena")
        print("Regulariza la materia")
    elif (edad >= 18 and porcentaje >= 90):
        print("Asistencia: Excelente")
        print("Promocion directa")
    elif porcentaje >= 60:
        print("Asistencia: Regular")
        print("Regulariza la materia")
    else:
        print("Asistencia: Baja")
        print("Libre por inasistencias")
finally:
    print("Gracias por usar mi programa :D")