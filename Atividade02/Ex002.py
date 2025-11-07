locais = [
    (-23.55052, -46.63330, "São Paulo"),
    (-15.7801, -47.9292, "Brasília"),
    (40.7128, -74.0060, "Nova York")
]

print("\n2. Gerenciamento de Coordenadas Geográficas")
print("-" * 40)
print("-> Adicionando nova coordenada (Tupla)...")

novo_local = (34.0522, -118.2437, "Los Angeles")
locais.append(novo_local)

print(f"Local {novo_local[2]} adicionado.")
print("\n-> Desempacotando a última coordenada...")

lat, lon, nome = locais[-1]

print(f"Latitude: {lat}, Longitude: {lon}, Local: {nome}")
print("\n-> Coordenadas registradas:")

for coordenada in locais:
    print(f"Local: {coordenada[2]} | Lat/Lon: ({coordenada[0]}, {coordenada[1]})")

print("-" * 40)