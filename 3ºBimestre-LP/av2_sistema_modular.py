# ==============================================================================
# PROVA PRÁTICA AV2 - 3º BIMESTRE
# ARQUIVO: av2_sistema_modular.py
# Nome do Aluno: Aline de Souza Maes
# Data: 17/09/2026
# Link do Repositório: 
# ==============================================================================

# Lista inicial de dados brutos (Exemplo: Sistema de RH / Atendimento)
# Os dados estão no formato: "nome_completo;cargo_ou_setor;telefone_ou_cpf"
dados_brutos = [
   "  Juliana da silva;monitora de dados;16122223333 ",
   "  carolina ribeiro;desenvolvedora de sites;13244446666 ",
   "  marcos roberto dias;analista de sistemas;11988887777 ",
]

# ------------------------------------------------------------------------------
# 1. FUNÇÕES DO SISTEMA (Mínimo de 3 funções)
# ------------------------------------------------------------------------------

def limpar_e_formatar_texto(texto):
   # TODO: Recebe uma string, remove espaços das pontas, converte para maiúsculas e retorna o resultado.
   return texto.strip().upper()


def extrair_codigo_ou_ddd(dado):
   # TODO: Recebe o dado, remove espaços, extrai os dois primeiros dígitos e retorna o resultado. 
    telefone = dado.strip()
    ddd = telefone[:2]
    return ddd


def processar_e_exibir_cadastros(lista_dados):
   """
   FUNÇÃO 3:
   - Deve receber a lista de cadastros brutos como parâmetro.
   - Deve utilizar um laço FOR para percorrer cada item da lista.
   - Em cada iteração do for:
       1. Separar as partes usando .split(";")
       2. Chamar a Função 1 para formatar o Nome e o Cargo.
       3. Chamar a Função 2 para extrair o DDD/Código do telefone.
       4. Exibir o resultado final formatado na tela com f-string.
   - Retorna a quantidade total de registros processados.
   """
   # TODO: Implemente a lógica da Função 3 aqui
   pass


# ------------------------------------------------------------------------------
# 2. PROGRAMA PRINCIPAL (FLUXO DE EXECUÇÃO)
# ------------------------------------------------------------------------------

def main():
   print("==================================================")
   print("     SISTEMA DE GESTÃO MODULARIZADO - AV2        ")
   print("==================================================\n")

   print("Iniciando o processamento dos dados...\n")

   # TODO: Faça a chamada da Função 3 passando a lista 'dados_brutos'
   # e armazene o retorno em uma variável 'total_processado'.
   
   # TODO: Exiba uma mensagem final mostrando a quantidade total de registros processados.

   print("\n==================================================")
   print("             PROCESSAMENTO CONCLUÍDO              ")
   print("==================================================")


# Execução do programa
if __name__ == "__main__":
   main()