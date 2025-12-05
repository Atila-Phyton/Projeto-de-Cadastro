def cadastro_usuario(nome, idade, genero, sexualidade, estado_civil, profissao, estado, cidade, cep, telefone, email, senha):
    """Função para cadastrar um usuário com nome, idade e senha."""
    usuario = {
        'nome': nome,
        'idade': idade,
        'genero': genero,
        'sexualidade': sexualidade,
        'estado_civil': estado_civil,
        'profissao': profissao,
        'estado': estado,
        'cidade': cidade,
        'cep': cep,
        'telefone': telefone,
        'email': email,
        'senha': senha  # Variável: Armazena a senha do usuário
    }
    return usuario

def limpa_tela():
    """Função para limpar a tela do console."""
    print("\n" * 100)

def exibir_usuarios(usuarios):
    """Função para exibir a lista de usuários cadastrados."""
    for usuario in usuarios:
        print(f"Nome: {usuario['nome']}, Idade: {usuario['idade']}")