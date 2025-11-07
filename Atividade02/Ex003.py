catalogo = {
    "P001": {"nome": "Teclado Mecânico", "estoque": 25, "preco": 350.00},
    "P002": {"nome": "Monitor LED 27", "estoque": 18, "preco": 1200.00},
    "P003": {"nome": "Mouse Gamer", "estoque": 40, "preco": 150.00}
}

print("\n3. Catálogo de Produtos com Busca Rápida")
print("-" * 40)

novo_produto_id = "P004"

catalogo[novo_produto_id] = {"nome": "Webcam HD", "estoque": 50, "preco": 250.00}
print(f"Produto {catalogo[novo_produto_id]['nome']} adicionado ao catálogo.")

id_busca = "P002"

if id_busca in catalogo:
    produto_detalhes = catalogo[id_busca]
    print(f"\nDetalhes do Produto {id_busca}:")
    print(f"Nome: {produto_detalhes['nome']}, Preço: R$ {produto_detalhes['preco']:.2f}")
else:
    print(f"\nProduto com ID {id_busca} não encontrado.")

id_update = "P001"

catalogo[id_update]["estoque"] = 5
print(f"\nEstoque do {catalogo[id_update]['nome']} atualizado. Novo estoque: {catalogo[id_update]['estoque']}")

print("-" * 40)