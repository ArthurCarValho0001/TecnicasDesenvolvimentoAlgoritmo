quantidade_registros = int(input("Quantas pessoas você irá registrar? "))

nome_mais_velho = ""
maior_idade = -1

contador = 1

if quantidade_registros > 0:
    while contador <= quantidade_registros:
        print(f"\n--- Inserindo dados da {contador}ª pessoa ---")

        nome_atual = input("Digite o nome: ")
        idade_atual = int(input(f"Digite a idade de {nome_atual}: "))

        if idade_atual > maior_idade:
            maior_idade = idade_atual
            nome_mais_velho = nome_atual

        contador += 1


    print(f"A pessoa mais velha é: {nome_mais_velho}, com {maior_idade} anos.")

else:
    print("Nenhum registro foi solicitado.")