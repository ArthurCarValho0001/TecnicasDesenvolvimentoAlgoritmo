salario_fixo = float(input("Digite o salário fixo do vendedor: "))
total_vendas = float(input("Digite o total vendido no mês: "))
percentual_comissao = float(input("Digite o percentual de comissão (%): "))

comissao = total_vendas * (percentual_comissao / 100)
salario_bruto = salario_fixo + comissao

print(f"O salário bruto do vendedor é: R$ {salario_bruto:.2f}")