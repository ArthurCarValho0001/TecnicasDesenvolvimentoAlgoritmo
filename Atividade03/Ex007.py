partidas = [
    ("Ana", "Bruno", "Ana"),
    ("Carlos", "Ana", "Carlos"),
    ("Bruno", "Carlos", "Carlos")
]
vitorias = {}
for _, _, vencedor in partidas:
    vitorias[vencedor] = vitorias.get(vencedor, 0) + 1
assert vitorias["Carlos"] == 2
print("Vitórias:", vitorias)