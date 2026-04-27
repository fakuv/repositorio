try:
    usuario=input("Ingrese Piedra, Papel o Tijera: ")
    computadora=input("Ingrese Piedra, Papel o Tijera: ")
except ValueError:
    print("Error en el ingreso de datos")
if (usuario == "papel") or (usuario == "piedra") or (usuario == "tijera") or (computadora == "papel") or (computadora == "piedra") or (computadora == "tijera"):
    print("Error: Ingrese los datos on inicial mayuscula")
else:
    if (usuario == "Piedra" and computadora ==  "Papel"):
        print("gana computadora")
    elif (usuario == "Papel" and computadora ==  "Piedra"):
        print("gana usuario")
    elif (usuario == "Papel" and computadora ==  "Tijera"):
        print("gana computadora")
    elif (usuario == "Tijera" and computadora ==  "Papel"):
        print("gana usuario")
    elif (usuario == "Tijera" and computadora ==  "Piedra"):
        print("gana computadora")
    elif (usuario == "Piedra" and computadora ==  "Tijera"):
        print("gana usuario")
    else:
        print("empate")
