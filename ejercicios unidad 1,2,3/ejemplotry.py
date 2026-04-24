try:
    invitadosCA=int(input("Ingrese la cantidad de invitados: "))
    bebidaCA=float(input("Ingrese el total de la bebida con alcohol: "))
    if (invitadosCA > 0):
        extra= bebidaCA/invitadosCA
        print("El importe extra por el consumo de alcohol es: ",extra)
    else:
        print("No hay personas que consuman alcohol")
    
except ValueError:
    print("Los datos son erroneos")

    