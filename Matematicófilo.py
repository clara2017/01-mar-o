lado1 = float(input("digite o primeiro lado: "))
lado2 = float(input("digite o segundo lado: "))
lado3 = float(input("digite o terceiro lado: "))
# Verificação Se Forma Triangulo
if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    if lado1 == lado2 == lado3:
        tipo = "equilátero"
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        tipo = "isósceles"
    else: 
        tipo = "equaleno"
        print("formar um triangulo do tipo:", tipo)

    print("não formar triangulo.")
