quantidade_registros = int(input("Quantas pessoas você irá registrar? "))

soma_idade_m = 0
contador_m = 0
soma_idade_f = 0
contador_f = 0
contador_registros = 1

if quantidade_registros > 0:
    while contador_registros <= quantidade_registros:
        print(f"\n--- Inserindo dados da {contador_registros}ª pessoa ---")

        sexo = input("Digite o sexo (M/F): ").upper()
        idade = int(input("Digite a idade: "))

        if sexo == 'M':
            soma_idade_m += idade
            contador_m += 1
        elif sexo == 'F':
            soma_idade_f += idade
            contador_f += 1
        else:
            print("Sexo inválido. Este registro será ignorado.")

        contador_registros += 1

    if contador_m > 0:
        media_idade_m = soma_idade_m / contador_m
        print(f"Média de idade dos homens: {media_idade_m:.2f} anos.")
    else:
        print("Nenhum homem foi registrado.")

    if contador_f > 0:
        media_idade_f = soma_idade_f / contador_f
        print(f"Média de idade das mulheres: {media_idade_f:.2f} anos.")
    else:
        print("Nenhuma mulher foi registrada.")

else:
    print("Nenhum registro foi solicitado.")