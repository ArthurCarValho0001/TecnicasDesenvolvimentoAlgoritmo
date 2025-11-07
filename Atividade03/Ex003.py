precos = [1500, 200, 3500]
precos_com_desconto = [p * 0.9 for p in precos]
total = sum(precos_com_desconto)
assert round(total, 2) == round(1500*0.9 + 200*0.9 + 3500*0.9, 2)
print(f"Total com desconto: R$ {total:.2f}")