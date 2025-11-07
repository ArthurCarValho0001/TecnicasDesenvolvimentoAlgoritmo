ranking = [("Ana", 120), ("Bruno", 280), ("Carlos", 180)]
ranking.sort(key=lambda x: x[1], reverse=True)
assert ranking[0][0] == "Bruno"
print("Top 3 jogadores:", ranking[:3])