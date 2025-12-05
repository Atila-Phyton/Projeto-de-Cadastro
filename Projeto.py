"""Criar um projeto que envolva os 7 conceitos da programação comentando cada espaço que simbolizando os conceitos abeixo:

Entrada x
Saida x
Todas as Variaveis
Estruturas de Repetição
Estruturas Condições
Operadores 
Sub-rotinas x
"""
"""Projeto de Cadastro de Usuários
Este projeto permite cadastrar usuários, armazenar suas informações e exibir uma lista de usuários cadastrados.
Ele utiliza os 7 conceitos fundamentais da programação.
"""
# Importa as bibliotecas para utilizar sub-rotinas

import Sub
from time import sleep
import json  # Variável: Importação do módulo json para persistência de dados
import os  # Variável: Importação do módulo os para verificação de arquivos

# Variável: Nome do arquivo onde os usuários serão salvos
arquivo_usuarios = "usuarios.json"  # Variável: Arquivo de armazenamento persistente

# Variável para armazenar a lista de usuários cadastrados
usuarios = []  # Variável: Lista que armazena todos os usuários cadastrados
usuario_autenticado = False  # Variável: Controla se o usuário está autenticado
contador_usuarios = 0  # Variável: Contador de usuários cadastrados (Operador: atribuição)

# Sub-rotina: Função para carregar usuários do arquivo JSON
def carregar_usuarios():  # Sub-rotina: Carrega usuários salvos
    global usuarios, contador_usuarios  # Variável: Acesso às variáveis globais
    
    # Estrutura Condicional: Verifica se o arquivo existe
    if os.path.exists(arquivo_usuarios):  # Operador: Comparação (exists)
        try:
            # Entrada: Lê o arquivo JSON
            with open(arquivo_usuarios, 'r', encoding='utf-8') as arquivo:  # Sub-rotina: Abre arquivo
                usuarios = json.load(arquivo)  # Variável: Carrega dados do JSON
                contador_usuarios = len(usuarios)  # Operador: Cálculo de comprimento (len)
                print(f"✓ {contador_usuarios} usuários carregados com sucesso!")  # Saída: Mensagem de confirmação
        except Exception as e:
            print(f"✗ Erro ao carregar usuários: {e}")  # Saída: Mensagem de erro
    else:
        print("✓ Nenhum usuário salvo anteriormente.")  # Saída: Mensagem informativa
        usuarios = []  # Variável: Inicializa lista vazia
        contador_usuarios = 0  # Variável: Inicializa contador

# Sub-rotina: Função para salvar usuários no arquivo JSON
def salvar_usuarios():  # Sub-rotina: Salva usuários no arquivo
    try:
        # Saída: Escreve no arquivo JSON
        with open(arquivo_usuarios, 'w', encoding='utf-8') as arquivo:  # Sub-rotina: Abre/cria arquivo
            json.dump(usuarios, arquivo, ensure_ascii=False, indent=4)  # Variável: Salva dados em JSON
            print(f"✓ {len(usuarios)} usuários salvos com sucesso!")  # Saída: Mensagem de confirmação
    except Exception as e:
        print(f"✗ Erro ao salvar usuários: {e}")  # Saída: Mensagem de erro

# Sub-rotina: Chama função para carregar usuários ao iniciar
carregar_usuarios()  # Sub-rotina: Carrega usuários salvos
sleep(1)  # Variável: Aguarda 1 segundo

# Estrutura de Repetição: Loop principal do programa
while True:  # Estrutura de Repetição: While - mantém o programa rodando até o usuário sair
    # Entrada:
    pergunta_cadastro1 = str(input("\nJa possui um cadastro? (s/n): "))  # Entrada: Pergunta ao usuário se já possui um cadastro
    
    # Estrutura Condicional: Valida entrada (Operador: comparação com or)
    if pergunta_cadastro1.lower() not in ['s', 'n']:  # Operador: Comparação lógica (not in)
        print("✗ Opção inválida! Por favor, digite 's' ou 'n'.")  # Saída: Mensagem de erro
        continue  # Continua o loop sem processar
    
    # Estrutura Condicional: Verifica resposta
    if pergunta_cadastro1.lower() == 's':
        limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
        email_login = str(input("Digite seu email de login: "))  # Entrada: Solicita ao usuário que insira seu email de login
        senha_login = str(input("Digite sua senha de login: "))  # Entrada: Solicita ao usuário que insira sua senha de login
        limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
        
        # Variável: Controla se o login foi bem-sucedido
        login_encontrado = False  # Variável: Flag para validar login
        
        # Estrutura de Repetição: For - busca o usuário na lista
        for usuario in usuarios:  # Estrutura de Repetição: For - itera sobre usuários
            # Operador: Comparação de igualdade usando operadores relacionais (== e and)
            if usuario['email'] == email_login:  # Operador: Comparação (==)
                print("✓ Email encontrado!")  # Saída: Usuário encontrado
                login_encontrado = True  # Operador: Atribuição
                print("Login realizado com sucesso!")  # Saída: Informa ao usuário que o login foi bem-sucedido
                usuario_autenticado = True  # Operador: Atribuição
                sleep(2)
                limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
                print("Sem atualizações ainda! Volte mais tarde!")  # Saída: Mensagem para usuário autenticado
                sleep(2)
                limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
                print("Encerrando programa...")  # Saída: Mensagem de encerramento
                sleep(1)
                exit()  # Encerra o programa
                break  # Sai do loop ao encontrar o usuário
        
        # Estrutura Condicional: Se não encontrou o usuário
        if not login_encontrado:  # Operador: Comparação lógica (not)
            print("✗ Email não encontrado. Tente novamente.")  # Saída: Informa ao usuário que o email não existe
            sleep(2)
    else:
        pergunta_cadastro2 = str(input("Deseja cadastrar um novo usuário? (s/n): "))  # Entrada: Pergunta ao usuário se deseja cadastrar um novo usuário
        
        # Estrutura Condicional: Valida entrada (Operador: comparação com not in)
        if pergunta_cadastro2.lower() not in ['s', 'n']:  # Operador: Comparação lógica (not in)
            print("✗ Opção inválida! Por favor, digite 's' ou 'n'.")  # Saída: Mensagem de erro
            continue  # Continua o loop sem processar
        
        # Estrutura Condicional: Verifica se deseja cadastrar
        if pergunta_cadastro2.lower() == 's':
            limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
            nome = str(input("Digite seu nome completo: "))  # Entrada: Solicita ao usuário que insira seu nome
            idade = int(input("Digite sua idade: "))  # Entrada: Solicita ao usuário que insira sua idade
            genero = str(input("Digite seu gênero: "))  # Entrada: Solicita ao usuário que insira seu gênero
            sexualidade = str(input("Digite sua sexualidade: "))  # Entrada: Solicita ao usuário que insira sua sexualidade
            estado_civil = str(input("Digite seu estado civil:"))  # Entrada: Solicita ao usuário que insira seu estado civil
            profissao = str(input("Digite sua profissão: "))  # Entrada: Solicita ao usuário que insira sua profissão
            estado = str(input("Digite seu estado: "))  # Entrada: Solicita ao usuário que insira seu estado
            cidade = str(input("Digite sua cidade: "))  # Entrada: Solicita ao usuário que insira sua cidade
            cep = str(input("Digite seu CEP: "))  # Entrada: Solicita ao usuário que insira seu CEP
            telefone = str(input("Digite seu telefone: "))  # Entrada: Solicita ao usuário que insira seu telefone
            email = str(input("Digite seu email: "))  # Entrada: Solicita ao usuário que insira seu email
            
            limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
            senha = str(input("Crie uma senha para seu login: "))  # Entrada: Solicita ao usuário que crie uma senha para o login
            
            # Sub-rotina: Chama a função de cadastro do usuário com os dados coletados
            cadastro = Sub.cadastro_usuario(nome, idade, genero, sexualidade, estado_civil, profissao, estado, cidade, cep, telefone, email, senha)  # Sub-rotina: Cadastra usuário com senha
            
            # Operador: Atribuição composta (+=) para incrementar contador
            contador_usuarios += 1  # Operador: Incremento do contador de usuários
            
            # Sub-rotina: Adiciona o usuário à lista
            usuarios.append(cadastro)  # Variável: Adiciona o usuário à lista
            
            # Sub-rotina: Salva usuários no arquivo
            salvar_usuarios()  # Sub-rotina: Persiste dados no arquivo JSON
            
            # Saída: Exibe as informações do usuário cadastrado
            limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
            print("Usuário cadastrado com sucesso! Aqui estão as informações fornecidas:")  # Saída: Mensagem de confirmação
            sleep(2)
            
            limpa_tela = Sub.limpa_tela()  # Sub-rotina: Chama a função para limpar a tela
            print(f'Nome: {nome}\n')  # Saída: Exibe nome do usuário
            print(f'Idade: {idade}\n')  # Saída: Exibe idade do usuário
            print(f'Gênero: {genero}\n')  # Saída: Exibe gênero do usuário
            print(f'Sexualidade: {sexualidade}\n')  # Saída: Exibe sexualidade do usuário
            print(f'Estado Civil: {estado_civil}\n')  # Saída: Exibe estado civil do usuário
            print(f'Profissão: {profissao}\n')  # Saída: Exibe profissão do usuário
            print(f'Estado: {estado}\n')  # Saída: Exibe estado do usuário
            print(f'Cidade: {cidade}\n')  # Saída: Exibe cidade do usuário
            print(f'CEP: {cep}\n')  # Saída: Exibe CEP do usuário
            print(f'Telefone: {telefone}\n')  # Saída: Exibe telefone do usuário
            print(f'Email: {email}\n')  # Saída: Exibe email do usuário
            print(f'Senha: {senha}\n')  # Saída: Exibe senha do usuário
            
            # Operador: Comparação para verificar validação de dados
            if idade > 0 and len(nome) > 0:  # Operador: Comparação (> e and) e Estrutura Condicional
                print(f"✓ Dados válidos! Total de usuários cadastrados: {contador_usuarios}")  # Saída: Mensagem de validação
            else:
                print("✗ Dados inválidos!")  # Saída: Mensagem de erro
            
            sleep(2)
        
        elif pergunta_cadastro2.lower() == 'n':
            # Estrutura Condicional: Menu de opções
            limpa_tela = Sub.limpa_tela()
            opcao_menu = str(input("\nDeseja listar usuários cadastrados? (s/n): "))  # Entrada: Pergunta ao usuário
            
            # Estrutura Condicional: Valida entrada (Operador: comparação com not in)
            if opcao_menu.lower() not in ['s', 'n']:  # Operador: Comparação lógica (not in)
                print("✗ Opção inválida! Por favor, digite 's' ou 'n'.")  # Saída: Mensagem de erro
                continue  # Continua o loop sem processar
            
            # Estrutura Condicional: Verifica opção
            if opcao_menu.lower() == 's':
                limpa_tela = Sub.limpa_tela()
                
                # Operador: Comparação para verificar se há usuários
                if contador_usuarios > 0:  # Operador: Comparação (>)
                    print(f"\n=== Lista de Usuários Cadastrados (Total: {contador_usuarios}) ===\n")  # Saída: Título da lista
                    
                    # Estrutura de Repetição: For - itera sobre a lista de usuários
                    for indice, usuario in enumerate(usuarios):  # Estrutura de Repetição: For
                        print(f"Usuário #{indice + 1}:")  # Saída: Número do usuário (Operador: +)
                        print(f"  Nome: {usuario['nome']}")  # Saída: Nome do usuário
                        print(f"  Idade: {usuario['idade']}")  # Saída: Idade do usuário
                        print(f"  Email: {usuario['email']}")  # Saída: Email do usuário
                        print(f"  Profissão: {usuario['profissao']}")  # Saída: Profissão do usuário
                        print(f"  Senha: {usuario['senha']}")  # Saída: Senha do usuário
                        print("-" * 40)  # Saída: Separador
                    
                    sleep(3)
                else:
                    print("Nenhum usuário cadastrado ainda!")  # Saída: Mensagem informativa
                    sleep(2)
            
            pergunta_sair = str(input("\nDeseja sair do programa? (s/n): "))  # Entrada: Pergunta ao usuário
            
            # Estrutura Condicional: Valida entrada (Operador: comparação com not in)
            if pergunta_sair.lower() not in ['s', 'n']:  # Operador: Comparação lógica (not in)
                print("✗ Opção inválida! Por favor, digite 's' ou 'n'.")  # Saída: Mensagem de erro
                sleep(1)
                continue  # Continua o loop sem processar
            
            # Operador: Comparação lógica (not)
            if pergunta_sair.lower() == 's':  # Estrutura Condicional
                print("Encerrando programa...")  # Saída: Mensagem de encerramento
                sleep(1)
                limpa_tela = Sub.limpa_tela()
                break  # Sai do loop while
            # Se não quer sair, continua o loop (volta ao início)
        else:
            print("✗ Opção inválida! Por favor, digite 's' ou 'n'.")  # Saída: Mensagem de erro
            sleep(1)

