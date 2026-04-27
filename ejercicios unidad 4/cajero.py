try:
    saldo=float(input("Ingrese el saldo actual: "))
    monto=float(input("Ingrese un monto: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if (monto % 1000 == 0) and (monto < saldo) and (monto <= 1000000):
        operacion= saldo - monto
        print("extraccion aprobada, su saldo ahora es de:", operacion)
    else:
        print("Su operacion fu rechazada por las siguentes causas: \nMonto mayor al saldo\nEl monto no es divisible por 1000\nEl monto es mayor a un millon")