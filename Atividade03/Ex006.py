inventario = {
    "Espada": (1, "raro"),
    "Poção": (5, "comum"),
    "Armadura": (2, "épico")
}
raros = [item for item, (_, raridade) in inventario.items() if raridade in ["raro", "épico"]]
assert "Espada" in raros and "Armadura" in raros
print("Itens raros:", raros)