carrinho = {}
carrinho["Notebook"] = 1
carrinho["Fone de ouvido"] = 2
del carrinho["Notebook"]
assert "Notebook" not in carrinho
assert carrinho["Fone de ouvido"] == 2
print("Carrinho:", carrinho)