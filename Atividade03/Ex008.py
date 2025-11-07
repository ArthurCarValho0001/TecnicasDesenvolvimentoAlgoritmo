config = {
    "volume": 70,
    "dificuldade": "médio",
    "idioma": "português"
}
config["volume"] = 50
config["idioma"] = "inglês"
assert config["volume"] == 50
print("Configurações:", config)