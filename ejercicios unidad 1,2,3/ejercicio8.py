n=int(input("ingresar un numero de 5 digitos:"))
d5=n%10
d4=(n//10)%10
d3=(n//100)%10
d2=(n//1000)%10
d1=(n//10000)%10
total=d1+d2+d3+d4+d5/5
print(total)
#explicar esto despues
