por_artista = {
    "Artista 1": ["Música A", "Música C"],
    "Artista 2": ["Música B"]
}
artista_top = max(por_artista, key=lambda a: len(por_artista[a]))
assert artista_top == "Artista 1"
print("Artista com mais músicas:", artista_top)