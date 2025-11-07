playlist = [
    {"nome": "Música A", "artista": "Artista 1", "duracao": 2.5},
    {"nome": "Música B", "artista": "Artista 2", "duracao": 3.2},
    {"nome": "Música C", "artista": "Artista 1", "duracao": 4.0}
]
longas = [m["nome"] for m in playlist if m["duracao"] > 3]
assert "Música B" in longas and "Música C" in longas
print("Músicas com mais de 3 minutos:", longas)