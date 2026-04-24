cantidad=int(input("ingresar cantidad de remeras que va a comprar:"))
valor=cantidad*8000
if cantidad >5:
    descuento=cantidad/100*25
    total1=valor-descuento
    print("su compra es de un total de",total1)
else: 
    total2=valor
    print("su compra es de",total2)