n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
soma = n1 + n2

if soma > 10:
    print(f"O resultado da soma é {soma}, maior que 10. O quadrado é {soma ** 2}")
else:
    print(f"O resultado da soma é {soma}, menor ou igual a 10. A metade é {soma / 2}")