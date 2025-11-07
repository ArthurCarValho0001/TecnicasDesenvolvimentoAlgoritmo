quantidade_total = int(input("Quantos números você irá digitar? "))

soma = 0
contador = 1

if quantidade_total > 0:
    while contador <= quantidade_total:
        numero_lido = float(input(f"Digite o {contador}º número: "))

        soma += numero_lido

        contador += 1

    media = soma / quantidade_total

    print(f"A soma de todos os números é: {soma}")
    print(f"A média aritmética dos números é: {media}")

else:
    print("Nenhum número foi solicitado para cálculo.")