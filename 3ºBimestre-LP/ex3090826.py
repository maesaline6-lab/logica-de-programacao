print("=================================================")
print("         MONITOR DE CONSUMO DE ENERGIA ")
print("=================================================")
total_consumo = 0.0

for i in range(1, 8):
    consumo_dia = float(input(f"Digite o consumo de energia do {i}º dia em kWh: "))
    total_consumo += consumo_dia

print(f"\nSeu consumo de energia total é de {total_consumo:.2f} kWh")
print("=================================================")