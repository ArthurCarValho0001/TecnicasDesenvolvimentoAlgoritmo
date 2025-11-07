musicas = [("Música A", 2.5), ("Música B", 3.2), ("Música C", 4.0)]
total = sum([dur for _, dur in musicas])
media = total / len(musicas)
assert round(media, 2) == round(total / 3, 2)
print(f"Total: {total:.2f} min | Média: {media:.2f} min")