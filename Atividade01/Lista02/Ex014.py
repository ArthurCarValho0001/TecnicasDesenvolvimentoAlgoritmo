media_aprov = float(input("Digite a média necessária para aprovação: "))

nome = input("Digite o nome do aluno(a): ")
sexo = input("Digite o sexo (M/F): ").strip().upper()

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = (n1 + n2 + n3) / 3

if media >= media_aprov:
    if sexo == "M":
        print(f"O aluno {nome} foi aprovado com média {media:.2f}")
    else:
        print(f"A aluna {nome} foi aprovada com média {media:.2f}")
else:
    if sexo == "M":
        print(f"O aluno {nome} foi reprovado com média {media:.2f}")
    else:
        print(f"A aluna {nome} foi reprovada com média {media:.2f}")