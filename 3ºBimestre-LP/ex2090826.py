print("==========================================")
print("TABELA DE PARCELAMENTO - COMPRA R$ 1200.00")
print("==========================================")
valor_produto = 1200

for i in range(1, 11):
    valor_parcela = valor_produto / i

print(f"      {i}x de R$ {valor_parcela:.2f}")
print("==========================================")