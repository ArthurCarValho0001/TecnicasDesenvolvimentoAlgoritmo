favoritas = {
    "Música A": False,
    "Música B": True,
    "Música C": True
}
favoritas_listadas = [nome for nome, fav in favoritas.items() if fav]
assert len(favoritas_listadas) == 2
print("Favoritas:", favoritas_listadas)