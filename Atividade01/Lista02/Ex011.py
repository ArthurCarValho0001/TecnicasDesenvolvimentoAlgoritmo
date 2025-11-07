nome1 = input("Digite o nome da primeira pessoa: ")
peso1 = float(input("Digite o peso da primeira pessoa: "))

nome2 = input("Digite o nome da segunda pessoa: ")
peso2 = float(input("Digite o peso da segunda pessoa: "))

if peso1 > peso2:
    print(f"A pessoa mais pesada é {nome1} com {peso1}kg")
elif peso2 > peso1:
    print(f"A pessoa mais pesada é {nome2} com {peso2}kg")
else:
    print(f"As duas pessoas ({nome1} e {nome2}) têm o mesmo peso de {peso1}kg")