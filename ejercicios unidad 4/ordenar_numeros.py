try:
    numero1=int(input("Ingresar el primer numero: "))
    numero2=int(input("Ingresar el segundo numero: "))
    numero3=int(input("Ingresar el tercer numero: "))
except ValueError:
    print("Error en el ingreso de datos")
else:
    if(numero1 > numero2) and (numero2 > numero3):
        print(numero1)
        print(numero2)
        print(numero3)
    elif(numero2 > numero1) and (numero1 > numero3):
        print(numero2)
        print(numero1)
        print(numero3)
    elif(numero3 > numero1) and (numero1 > numero2):
        print(numero3)
        print(numero1)
        print(numero2)
    elif(numero3 > numero2) and (numero2 > numero1):
        print(numero3)
        print(numero2)
        print(numero1)
    elif(numero2 > numero3) and (numero3 > numero1):
        print(numero2)
        print(numero3)
        print(numero1)
    else:
        print(numero1)
        print(numero2)
        print(numero3)
finally:
    print("Gracias por usar mi programa :D")    