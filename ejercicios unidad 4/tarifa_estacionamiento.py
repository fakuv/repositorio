try:          #ingreso de datos
    horas=float(input("Ingrese el total de horas: "))
    vehiculo=input("Ingrese su vehiculo con inicial mayuscula porfavor: ")
    horario=float(input("Ingrese el horario: "))
except (vehiculo == "moto") and ValueError:
    print("Error en el ingreso de datos")
    print("Los vehiculos van con inical en mayuscula")
else:                                                                                         #calculo de horas por precio
    if (horas <= 2):
        total_horas= (horas * 1500)
    elif (horas > 2 and horas < 5):
        total_horas= horas * 1200
    else:
        total_horas= horas * 1000
    if (vehiculo == "Moto") and (horario > 22):        #esta parte hace que la maquina decida segun las condiciones, ejemplo: si moto si y horario no, viceversa o iguales, y tambien segun que, decide que resultado mostrar
        descuento= (total_horas/100)*30
        extra= total_horas/100*10
        total= (total_horas - descuento) - extra                                             
        print("Total a pagar:",total)
    elif (vehiculo == "Moto") and (horario < 22):
        descuento= (total_horas/100)*30
        total= (total_horas - descuento)
        print("Total a pagar:",total)
    elif (vehiculo != "Moto") and (horario > 22):
        extra= total_horas/100*10
        total= (total_horas - extra)
        print("Total a pagar:",total)
    else:
        print("Total a pagar:",total_horas)
finally:
    print("Gracias por usar mi programa :D")



