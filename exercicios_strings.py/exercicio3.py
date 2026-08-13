email = input("Digite seu e-mail (nome.sobrenome@escola.com): ")

primeiro_nome = email[0:5]
domínio = email[13:]

print(f"Primeiro nome estraído: {primeiro_nome}")
print(f"Domínio extraído: {domínio}")