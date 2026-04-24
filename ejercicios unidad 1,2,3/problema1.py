producto_n1= int(input("ingrese el valor de su prodcuto ")) 
producto_n2= int(input("ingrese el valor de su prodcuto ")) 
producto_n3= int(input("ingrese el valor de su prodcuto ")) 
suma_de_productos= producto_n1+producto_n2+producto_n3
descuento= suma_de_productos/100*10
total= suma_de_productos-descuento
print("el total de su compra con el descuento aplicado",descuento,"es de",total,)