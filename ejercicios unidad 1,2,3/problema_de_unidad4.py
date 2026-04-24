try:
    gastoTotalComida = float(input("Ingrese el gasto total de la comida: "))
    cantidadInvidatos = int(input("Ingrese la cantidad de invitados: "))
    gastoBebidasSinAlcohol = float(input("Ingrese el gasto total de bebidas sin alcohol: "))
    gastoBebidasConAlcohol = float(input("Ingrese el gasto total de bebidas con alcohol: "))
    invitadosAlcohol = int(input("Ingrese la cant. de personas que consumieron de bebidas con alcohol: "))
    try:
        gastoAlcohol = gastoBebidasConAlcohol / invitadosAlcohol
    except ZeroDivisionError:
        print("Error division por cero")


except ValueError:
    print("Error en el ingreso de datos")
else:
    gastoBase = (gastoTotalComida + gastoBebidasSinAlcohol) / cantidadInvidatos
    gastoExtraAlcohol = int(gastoBase + gastoBebidasConAlcohol / invitadosAlcohol)
    print("El gasto base es: ", gastoBase)
    print("Si consumiste alcohol deberás pagar $", gastoExtraAlcohol, " extras")
finally:
    print("Gracias por usar mi programa :D")