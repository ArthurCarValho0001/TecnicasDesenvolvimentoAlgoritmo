p1 = float(input("Digite a nota da 1ª prova: "))
p2 = float(input("Digite a nota da 2ª prova: "))
p3 = float(input("Digite a nota da 3ª prova: "))

media = (p1*2 + p2*3 + p3*5) / (2+3+5)

if media >= 6.0:
    print(f"Média final: {media:.2f} -> Aluno APROVADO")
else:
    print(f"Média final: {media:.2f} -> Aluno REPROVADO")