catalogo = [
    ("Smartphone", 1500, "Eletrônicos"),
    ("Tênis", 259, "Moda"),
    ("Notebook", 3500, "Eletrônicos"),
    ("Livro", 48, "Educação"),
    ("Fone de ouvido", 209, "Eletrônicos")
]
eletronicos = [produto for produto in catalogo if produto[2] == "Eletrônicos"]
assert len(eletronicos) == 3
print("Produtos eletrônicos:", eletronicos)