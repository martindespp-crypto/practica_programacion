numero = int(input("ingrese un numero: "))
while numero != 0:
    frase = input("ingrese una palabra o frase: ")
    cantidad = len(frase)
    print("la frase tiene", cantidad, "caracteres")
    factorial = 1
    contador = 1
    while contador <= cantidad:
        factorial = factorial * contador
        contador += 1

    print("el factorial es", factorial)
    if factorial % 2 == 0:
        print("el resultado es par")
    else:
        print("el resultado es impar")
    numero = int(input("ingrese un numero: "))
