# ==============================================================================
# PROVA PRÁTICA AV1 - 3º BIMESTRE
# ARQUIVO: av1_saneamento_dados.py
# Nome do Aluno: Aline de Souza Maes
# Data:28/08/2026
# ==============================================================================

# Lista de cadastros brutos recebidos do sistema
cadastros_brutos = [
   "  joao da silva;11988887777  ",
   "  maria sousa;21977776666  ",
   "  carlos edgardo oliveira;31966665555  ",
   "  ana paula lima;41955554444  "
]

print("=====================================================================")
print("               SISTEMA DE SANEAMENTO DE DADOS - AV1         ")
print("=====================================================================\n")

# TODO: Escreva o laco de repeticao usando for e range() para percorrer a lista
for i in range(len(cadastros_brutos)):
   
   # 1. Remova os espacos extras do inicio e fim do cadastro atual
   cadastro_limpo = cadastros_brutos[i].strip()
   
   # 2. Separe o nome e o telefone (Dica: use o metodo .split(";"))
   partes = cadastro_limpo.split(";")
   nome_bruto = partes[0]
   telefone = partes[1]

   
   # 3. Converta o nome para letras MAIUSCULAS
   nome_maiusculo = nome_bruto.upper()
   
   # 4. Extraia o DDD (2 primeiros digitos do telefone) usando fatiamento [0:2]
   ddd = telefone[0:2]
   telefone_sem_ddd = telefone[2:]
   
   # 5. Exiba o resultado padronizado no terminal
   # Exemplo de print formatado desejado:
   # Funcionario: NOME MAIUSCULO | DDD: 11 | Telefone: 11988887777
   print(f"Funcionario: {nome_maiusculo} | DDD: {ddd} | Telefone: {telefone_sem_ddd}")
   pass

print("\n=====================================================================")
print("                     PROCESSAMENTO CONCLUÍDO              ")
print("=====================================================================")
