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
   # TODO: Recebe a lista de cadastros brutos como parâmetro, processa cada cadastro e exibe o resultado formatado na tela.
   total_processado = 0
   for cadastro in lista_dados:
       partes = cadastro.split(";")
       if len(partes) == 3:
           nome = limpar_e_formatar_texto(partes[0])
           cargo = limpar_e_formatar_texto(partes[1])
           ddd = extrair_codigo_ou_ddd(partes[2])
           print(f"Nome: {nome}, Cargo: {cargo}, DDD: {ddd}")
           total_processado += 1
   return total_processado

# ------------------------------------------------------------------------------
# 2. PROGRAMA PRINCIPAL (FLUXO DE EXECUÇÃO)
# ------------------------------------------------------------------------------

def main():
   print("===============================================================")
   print("            SISTEMA DE GESTÃO MODULARIZADO - AV2        ")
   print("===============================================================\n")

   print("Iniciando o processamento dos dados...\n")

   # TODO: Faz a chamada da Função 3 passando a lista 'dados_brutos'
   # e armazena o retorno em uma variável 'total_processado'.
   total_processado = processar_e_exibir_cadastros(dados_brutos)

   # TODO: Exibe uma mensagem final mostrando a quantidade total de registros processados.
   print(f"\nTotal de registros processados: {total_processado}")
   print("\n=============================================================== ")
   print("                 PROCESSAMENTO CONCLUÍDO              ")
   print("=============================================================== ")


# Execução do programa
if __name__ == "__main__":
   main()