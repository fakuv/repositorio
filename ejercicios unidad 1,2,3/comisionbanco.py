chequen1= int(input("ingrese el monto del cheque"))
chequen2= int(input("ingrese el monto del cheque"))
chequen3= int(input("ingrese el monto del cheque"))


suma= (chequen1)+(chequen2)+(chequen3)
comision= suma/100*3
total= suma-comision

print("se le restara un impuesto total del 3%, seria un total de" ,comision)
print("aca esta su dinero con la comision del banco aplicada", total)
