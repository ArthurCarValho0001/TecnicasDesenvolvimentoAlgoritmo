estoque = {
    "Eletrônicos": ["Smartphone", "Notebook", "Fone de ouvido"],
    "Moda": ["Tênis", "Camisa"],
    "Educação": ["Livro"]
}
categoria_maior = max(estoque, key=lambda c: len(estoque[c]))
assert categoria_maior == "Eletrônicos"
print("Categoria com mais produtos:", categoria_maior)