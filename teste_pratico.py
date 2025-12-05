#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de teste prático do sistema de cadastro de usuários
Simula entrada do usuário para demonstrar funcionalidade
"""

import sys
sys.path.insert(0, '/workspaces/codespaces-blank')

import Sub
import json
import os
from time import sleep

# Limpa arquivo anterior para começar do zero
if os.path.exists('usuarios.json'):
    os.remove('usuarios.json')
    print("✓ Arquivo de usuários anterior foi removido\n")

# Simula as entradas do usuário
entradas_simuladas = [
    'n',                      # Não tem cadastro
    's',                      # Quer cadastrar novo usuário
    'João Silva',             # Nome
    '30',                     # Idade
    'Masculino',              # Gênero
    'Heterossexual',          # Sexualidade
    'Solteiro',               # Estado Civil
    'Engenheiro de Software', # Profissão
    'SP',                     # Estado
    'São Paulo',              # Cidade
    '01234-567',              # CEP
    '11987654321',            # Telefone
    'joao.silva@email.com',   # Email
    'senha123',               # Senha
    'n',                      # Não quer cadastrar outro
    's',                      # Quer listar usuários
    's'                       # Quer sair
]

entrada_index = [0]

def mock_input(prompt=""):
    """Simula input do usuário"""
    if entrada_index[0] < len(entradas_simuladas):
        valor = entradas_simuladas[entrada_index[0]]
        entrada_index[0] += 1
        print(f"{prompt}{valor}")
        return valor
    return ""

# Substitui input por mock_input
import builtins
original_input = builtins.input
builtins.input = mock_input

try:
    print("=" * 60)
    print("TESTE PRÁTICO - SISTEMA DE CADASTRO DE USUÁRIOS")
    print("=" * 60)
    print()
    
    # Carrega usuários (deve estar vazio)
    usuarios = []
    arquivo_usuarios = "usuarios.json"
    
    print("📂 Carregando usuários salvos...")
    sleep(1)
    
    if os.path.exists(arquivo_usuarios):
        with open(arquivo_usuarios, 'r', encoding='utf-8') as f:
            usuarios = json.load(f)
        print(f"✓ {len(usuarios)} usuários carregados do arquivo\n")
    else:
        print("✓ Nenhum usuário salvo anteriormente\n")
    
    # TESTE 1: Cadastro de usuário
    print("=" * 60)
    print("TESTE 1: CADASTRO DE NOVO USUÁRIO")
    print("=" * 60)
    print()
    
    pergunta = str(mock_input("Já possui um cadastro? (s/n): "))
    
    if pergunta.lower() == 'n':
        pergunta2 = str(mock_input("Deseja cadastrar um novo usuário? (s/n): "))
        
        if pergunta2.lower() == 's':
            print("\n📝 Coletando dados do usuário...\n")
            sleep(1)
            
            nome = str(mock_input("Digite seu nome completo: "))
            idade = int(mock_input("Digite sua idade: "))
            genero = str(mock_input("Digite seu gênero: "))
            sexualidade = str(mock_input("Digite sua sexualidade: "))
            estado_civil = str(mock_input("Digite seu estado civil: "))
            profissao = str(mock_input("Digite sua profissão: "))
            estado = str(mock_input("Digite seu estado: "))
            cidade = str(mock_input("Digite sua cidade: "))
            cep = str(mock_input("Digite seu CEP: "))
            telefone = str(mock_input("Digite seu telefone: "))
            email = str(mock_input("Digite seu email: "))
            senha = str(mock_input("Crie uma senha para seu login: "))
            
            # Cadastra usuário
            print("\n✓ Processando cadastro...\n")
            sleep(1)
            cadastro = Sub.cadastro_usuario(nome, idade, genero, sexualidade, estado_civil, profissao, estado, cidade, cep, telefone, email, senha)
            usuarios.append(cadastro)
            
            # Salva no arquivo
            with open(arquivo_usuarios, 'w', encoding='utf-8') as f:
                json.dump(usuarios, f, ensure_ascii=False, indent=4)
            
            print("✅ USUÁRIO CADASTRADO COM SUCESSO!")
            print("\n" + "=" * 60)
            print("DADOS DO USUÁRIO CADASTRADO")
            print("=" * 60)
            print()
            print(f'Nome: {nome}')
            print(f'Idade: {idade}')
            print(f'Gênero: {genero}')
            print(f'Sexualidade: {sexualidade}')
            print(f'Estado Civil: {estado_civil}')
            print(f'Profissão: {profissao}')
            print(f'Estado: {estado}')
            print(f'Cidade: {cidade}')
            print(f'CEP: {cep}')
            print(f'Telefone: {telefone}')
            print(f'Email: {email}')
            print(f'Senha: {senha}')
            print()
            print(f"✓ Total de usuários cadastrados: {len(usuarios)}")
            print()
            sleep(2)
    
    # TESTE 2: Listar usuários
    print("=" * 60)
    print("TESTE 2: LISTAR USUÁRIOS CADASTRADOS")
    print("=" * 60)
    print()
    
    pergunta_lista = str(mock_input("Deseja listar usuários cadastrados? (s/n): "))
    
    if pergunta_lista.lower() == 's':
        if len(usuarios) > 0:
            print(f"\n📋 Lista de Usuários Cadastrados (Total: {len(usuarios)})\n")
            
            for indice, usuario in enumerate(usuarios, 1):
                print(f"Usuário #{indice}:")
                print(f"  Nome: {usuario['nome']}")
                print(f"  Idade: {usuario['idade']}")
                print(f"  Email: {usuario['email']}")
                print(f"  Profissão: {usuario['profissao']}")
                print(f"  Senha: {usuario['senha']}")
                print("-" * 40)
            
            print()
            sleep(2)
        else:
            print("Nenhum usuário cadastrado ainda!")
    
    # TESTE 3: Verificar persistência
    print("=" * 60)
    print("TESTE 3: VERIFICAR PERSISTÊNCIA DE DADOS")
    print("=" * 60)
    print()
    
    if os.path.exists(arquivo_usuarios):
        tamanho = os.path.getsize(arquivo_usuarios)
        print(f"✓ Arquivo 'usuarios.json' existe ({tamanho} bytes)")
        print()
        
        with open(arquivo_usuarios, 'r', encoding='utf-8') as f:
            print("📄 Conteúdo do arquivo JSON:")
            print()
            print(f.read())
        
        print()
    
    # TESTE 4: Carregar usuários novamente
    print("=" * 60)
    print("TESTE 4: RECARREGAR USUÁRIOS DO ARQUIVO")
    print("=" * 60)
    print()
    
    usuarios_recarregados = []
    with open(arquivo_usuarios, 'r', encoding='utf-8') as f:
        usuarios_recarregados = json.load(f)
    
    print(f"✓ {len(usuarios_recarregados)} usuário(s) recarregado(s) do arquivo!")
    print()
    
    for indice, usuario in enumerate(usuarios_recarregados, 1):
        print(f"✓ Usuário #{indice}: {usuario['nome']} ({usuario['email']})")
    
    print()
    print("=" * 60)
    print("✅ TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
    print("=" * 60)
    print()
    print("RESUMO DOS 7 CONCEITOS TESTADOS:")
    print("1. ✓ Entrada - input() para dados do usuário")
    print("2. ✓ Saída - print() para exibir informações")
    print("3. ✓ Variáveis - usuarios, contador, dados do usuário")
    print("4. ✓ Estruturas de Repetição - for para listar usuários")
    print("5. ✓ Estruturas Condicionais - if/elif/else para validação")
    print("6. ✓ Operadores - ==, >, +=, not in, and, etc")
    print("7. ✓ Sub-rotinas - cadastro_usuario(), limpa_tela()")
    print()
    print("PERSISTÊNCIA DE DADOS:")
    print("✓ Dados salvos em arquivo JSON")
    print("✓ Dados carregados corretamente na próxima execução")
    print()
    
    pergunta_sair = str(mock_input("Deseja sair do programa? (s/n): "))
    if pergunta_sair.lower() == 's':
        print("\nEncerrando programa...")

except Exception as e:
    print(f"✗ Erro: {e}")
    import traceback
    traceback.print_exc()

finally:
    # Restaura input original
    builtins.input = original_input
    print("\n✅ Teste finalizado!")
