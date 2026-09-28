def criar_usuario():
   nome_usuario = "Dev_Python"
   nivel_acesso = "Admin"
   print("--- DENTRO DA FUNÇÃO ---")
   print(f"Usuário criado: {nome_usuario} ({nivel_acesso})")
   return nome_usuario
# Chamada da função 
nome_usuario = criar_usuario()

# Tentativa de acesso fora da função
print("--- FORA DA FUNÇÃO ---")
print(nome_usuario)

