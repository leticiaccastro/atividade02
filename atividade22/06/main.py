
ladoA = float(input("Informe o valor do lado A: "))
ladoB = float(input("Informe o valor do lado B: "))
ladoC = float(input("Informe o valor do lado C: "))

# Verificação da existência do triângulo.
if ladoA < ladoB + ladoC and ladoB < ladoA + ladoC and ladoC < ladoA + ladoB:

    print("\nOs valores formam um triângulo válido.")

    # Classificação do triângulo
    if ladoA == ladoB and ladoB == ladoC:
        print("Classificação: Triângulo Equilátero")

    elif ladoA == ladoB or ladoA == ladoC or ladoB == ladoC:
        print("Classificação: Triângulo Isósceles")

    else:
        print("Classificação: Triângulo Escaleno")

else:
    print("\nOs valores informados NÃO formam um triângulo válido.")