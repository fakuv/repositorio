
nombre=(input("Ingrese su nombre: "))
edad=int(input("Ingrese su edad: "))
sueldo=float(input("Ingrese su sueldo: "))
descu=float(input("Ingrese el descuento: "))

if edad < 18:
    print("El usuario es menor de edad")
else:
    print("El usuario es mayor de edad")

descuento=sueldo/100*descu
total= sueldo-descuento



print("el total de su sueldo con el descuento aplicado es:", total)