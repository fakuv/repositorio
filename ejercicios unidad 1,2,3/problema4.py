entradas= int(input("ingresar cuantas entradas quiere comprar "))
costo=entradas*3500
if entradas >2:
    descuento=costo/100*20
    total1=costo-descuento
    print("el costo total de sus entradas es de",total1,"pesos con un descuento del 20% que seria de",descuento,"pesos")
else:
    total2=costo
    print("el costo total de sus entradas es de",total2)


