num5 = float(input("Digite o primeiro número real: "))
num6 = float(input("Digite o segundo número real: "))

soma = num5 + num6
subtracao = num5 - num6
multiplicacao = num5 * num6
divisao = num5 / num6 if num6 != 0 else "Não é possível dividir por zero"

print(f"A soma de {num5} e {num6} é {soma}")
print(f"A subtração de {num5} e {num6} é {subtracao}")
print(f"A multiplicação de {num5} e {num6} é {multiplicacao}")
print(f"A divisão de {num5} por {num6} é {divisao}")