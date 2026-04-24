Suel1=float(input("ingrese el sueldo numero 1:"))
Suel2=float(input("ingrese el sueldo numero 2:"))
Suel3=float(input("ingrese el sueldo numero 3:"))
Porc1=float(input("ingrese el porcentaje del sueldo numero 1:"))
Porc2=float(input("ingrese el porcentaje del sueldo numero 2:"))
Porc3=float(input("ingrese el porcentaje del sueldo numero 3:"))
descuento1=Suel1/100*Porc1
suel1total=Suel1-descuento1
descuento2=Suel2/100*Porc2
suel2total=Suel2-descuento2
descuento3=Suel3/100*Porc3
suel3total=Suel3-descuento3
print("el sueldo numero 1 es de ",suel1total,"el sueldo numero 2 es de",suel2total,"y el sueldo numero 3 es de",suel3total)