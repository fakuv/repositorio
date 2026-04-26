try:
    cantidad = int(input("Ingresar cantidad de productos: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if cantidad > 0:
        centena_superior = ((cantidad - 1) // 100 + 1) * 100
        print(f"La centena debe ser de {centena_superior}")
    else:
        print("La cantidad debe ser mayor a 0")
finally:
    print("Gracias por usar mi programa :D")