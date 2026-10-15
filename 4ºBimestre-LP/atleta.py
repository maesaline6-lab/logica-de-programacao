informacoes_atleta = ["Lucas", 16, 1.75, "Basquete"]

print("=" * 42)
print("                 ATLETA")
print("=" * 42)

print("\nNome do atleta:", informacoes_atleta[0])
print("Idade do atleta:", informacoes_atleta[1])
print("Altura do atleta:", informacoes_atleta[2])

informacoes_contidas = len(informacoes_atleta)
modalidade_atleta = informacoes_contidas - 1
print("Modalidade esportriva do atleta:", informacoes_atleta[modalidade_atleta])

print("-" * 42)
print("Total de informações contidas:", informacoes_contidas)
print("=" * 42)