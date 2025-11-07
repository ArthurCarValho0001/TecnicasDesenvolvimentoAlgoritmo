dados_vendas = {
    "SUDESTE": {
        "total_anual": 150000.00,
        "vendas_detalhe": [
            ("V001", 5000.00),
            ("V002", 12000.00),
            ("V003", 8000.00)
        ]
    },
    "SUL": {
        "total_anual": 95000.00,
        "vendas_detalhe": [
            ("V004", 5500.00),
            ("V005", 10000.00)
        ]
    }
}

print("\n4. Agrupamento de Vendas por Região")
print("-" * 40)

regiao = "SUDESTE"
nova_venda = ("V006", 9500.00)

dados_vendas[regiao]["vendas_detalhe"].append(nova_venda)
print(f"Nova venda {nova_venda[0]} adicionada na região {regiao}.")

vendas_sudeste = dados_vendas["SUDESTE"]["vendas_detalhe"]

soma_detalhes = sum(venda[1] for venda in vendas_sudeste)

print(f"\nSoma dos detalhes de vendas SUDESTE: R$ {soma_detalhes:.2f}")
print(f"Total anual registrado: R$ {dados_vendas[regiao]['total_anual']:.2f}")

print("\nRegiões em análise:")

for reg in dados_vendas.keys():
    print(f"- {reg}")

print("-" * 40)