palavra = input("Digite uma palavra: ")

quantidade = int(input(f"Quantas vezes você quer imprimir a palavra '{palavra}'? "))

contador = 1

while contador <= quantidade:
    print(palavra)

    contador += 1

print("\nImpressão concluída!")