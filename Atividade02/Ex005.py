permissoes = {

    "ADMIN": ("CREATE_USER", "READ_ALL", "UPDATE_ANY", "DELETE_ALL"),

    "MANAGER": ("READ_ALL", "UPDATE_OWN"),

    "VIEWER": ("READ_ALL",)
}

print("\n5. Mapeamento de Níveis de Acesso e Permissões")
print("-" * 40)

nivel_acesso = "ADMIN"
perms_admin = permissoes.get(nivel_acesso)

if perms_admin:
    print(f"Permissões do nível {nivel_acesso}:")

    for perm in perms_admin:
        print(f"- {perm}")
else:
    print(f"Nível de acesso '{nivel_acesso}' não definido.")

perm_verificar = "DELETE_ALL"

if perm_verificar in permissoes["ADMIN"]:
    print(f"\nADMIN possui a permissão: {perm_verificar}")
else:
    print(f"\nADMIN NÃO possui a permissão: {perm_verificar}")

print("\nA Integridade do conjunto de permissões é garantida pela Tupla (Imutabilidade).")
print("-" * 40)