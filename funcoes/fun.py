from datetime import timedelta
from datetime import datetime
#
def printSeparador():
    '''
    faz o print de um separador p  dar espaço/organizar
    '''
    print(60 * '-*')

def verficaSeEint(termo: str):
    '''
    verifica se o q foi digitado é um numero, converte para int se for
    se n retorna nulo
    :param termo:
    :return:
    '''
    if termo.isdigit():
        termo = int(termo)
        return termo
    return None

def listarLivros():
    '''
    salva os dados do livro em uma lista e mostra
    formato: ID, titulo, autor, ano
    :return: lista de livros
    '''

    livros = []
    vazio = True
    with open('dados/livros.txt', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            if linha.strip(): #ignora linhas vazias
                vazio = False
                item = linha.strip().split(';')
                print(f"ID: {item[0]}, titulo: {item[1]}, autor: {item[2]}, ano de publicação: {item[3]}")
                livros.append(item)
        if vazio:
            print("Nenhum livro encontrado!")
        return livros

def listarUsuarios():
    '''
    salva os usuários em uma lista e printa
    formato: ID, nome, email
    :return: a lista de usuarios
    '''
    usuarios = []
    vazio = True
    with open('dados/usuarios.txt', 'r', encoding='utf-8') as arq:
        for linha in arq:
             if linha.strip():
                vazio = False
                item = linha.strip().split(';')
                print(f"ID: {item[0]}, nome: {item[1]}, email: {item[2]}")
                usuarios.append(item)
        if vazio:
            print("Nenhum usuario encontrado!")
        return usuarios

def buscaLivro(termo: str):
    """
    Recebe um termo, faz a busca desse termo em livros
    retorna a lista com os livros que tenham essse termo
    :param termo: str
    :return: lista de livros encontrados
    """
    livros_encontrados = []
    with open('dados/livros.txt', 'r', encoding='utf-8') as arq:
        for livro in arq:
            #remove espaços em branco do arquivo
            if livro.strip():
                #separa as strings a partir do ';'
                colunas = livro.split(';')
                #deixa em minusculo o titulo e o autor
                titulo = colunas[1].lower()
                autor = colunas[2].lower()
                #faz a verificacao se o termo em minusculo esta em titulo ou autor
                if termo.lower() in titulo or termo.lower() in autor:
                    print(f"ID: {colunas[0]} | Título: {colunas[1]} | Autor: {colunas[2]} | Ano: {colunas[3]}")
                    livros_encontrados.append(colunas)
        if not livros_encontrados:
            print("Nenhum livro encontrado!")
        return livros_encontrados

def livroExite(id: int):
    '''
    verifica se o id está em livros.txt
    se encontar, retorna o id e os dados do livro
    :param id: int
    :return: id, dados do livro
    '''
    with open('dados/livros.txt', 'r', encoding='utf-8') as arq:
        for livro in arq:
            if livro.strip():
                colunas = livro.split(';')  # cria uma lista
                if id == int(colunas[0]): #se o id estiver na lista
                    return colunas #retorna o livro
    return False

def usuarioExiste(id_usuario: int):
    '''
    verifica se o id está em usuarios.txt
    se encontar, retorna o id e os dados do usuario
    :param id_usuario:
    :return: id,dados do usuario
    '''
    with open('dados/usuarios.txt', 'r', encoding='utf-8') as arq:
        for usuario in arq:
            if usuario.strip():
                colunas = usuario.split(';')
                if id_usuario == int(colunas[0]):
                    return colunas
    return False


def gerarID():
    ''''
        Entra em livros.txt, se estiver vazio retorna o id = 1
        Se não soma +1 , é sequencial começa em 1
        :return: id do livro
    '''
    id = 0
    with open('dados/livros.txt', 'r', encoding='utf-8') as arq:
        for linha in arq:
            if linha.strip():
                id += 1
    return id + 1

def gerarIdUsuario():
        '''
        Entra em usuarios.txt, se estiver vazio retorna o id = 1
        Se não soma +1 , é sequencial começa em 1
        :return: id do usuario
        '''
        id = 0
        with open('dados/usuarios.txt', 'r', encoding='utf-8') as arq:
            for linha in arq:
                if linha.strip():
                    id += 1
        return id + 1

def cadastrarLivro():
    '''
    Cadastra o livro usando uma lista que contem: id, titulo ,autor, ano de publicação
    O id é gerado por meio da função gerarId, os outros valores são
    informados pelo usuário
    :return: a execução da gravação do livro em livros.txt
    '''

    id = gerarID()
    titulo = input("Digite o titulo do livro: ").strip()
    autor = input("Digite o autor do livro: ").strip()
    ano_publicacao = input("Digite o ano de publicacao: ").strip()
    ano_publicacao_int = verficaSeEint(ano_publicacao)
    if ano_publicacao_int and autor and titulo:
        livro = [id, titulo, autor, ano_publicacao]
        with open('dados/livros.txt', 'a', encoding='utf-8') as arq:
            for item in livro:
                arq.write(f"{item};")
            arq.write('\n') #essa quebra de linha separa os dados
            print("Cadastrado com sucesso!")
    elif not ano_publicacao_int:
        print("O ano de pubicação deve ser no formato (YYYY)")
    elif not autor:
        print("O autor não pode estar vazio!")
    elif not titulo:
        print("O titulo não pode estar vazio!")



def cadastrarUsuario():
    '''
    Cadastra o usuario usando uma lista que contem: id, nome, email
    O id é gerado por meio da função gerarIdUsuario, os outros valores são
    informados pelo usuário
    :return: a execução da gravação do usuario em usuario.txt
    :return:
    '''

    nome = input("Digite o nome do usuario: ").strip()
    email = input("Digite o email do usuario: ").strip()
    id = gerarIdUsuario()
    usuario = [id, nome, email]
    with open('dados/usuarios.txt', 'a', encoding='utf-8') as arq:
        for item in usuario:
            arq.write(f"{item};")
        arq.write('\n') #essa quebra de linha separa os dados

#calcula a data da devolucao e mostra
def formataDataBr(data: str):
    '''
    Recebe a data em str, econverte para formato date,
    converte essa data para o padrão br
    :param data: recebe a data em str
    :return:
    '''
    data_original = datetime.strptime(data, '%Y-%m-%d')
    data_formatada = data_original.strftime('%d/%m/%Y')
    return data_formatada

def mostraDataEmprestimo(cod_livro):
    '''
    Pega os dados de um livro da lista de emprestimos,
    busca a data do emprestimo e formata
    para o padrão brasileiro, retorna a data formatada
    :param cod_livro:
    :return: str(data_formatada)
    '''

    dados_emprestimos = salvaEmLista('dados/emprestimos.txt')
    for i in range(len(dados_emprestimos)):
        #transforma tudo p str p n dar erro e tira os espaços
        if str(dados_emprestimos[i][0]).strip() == str(cod_livro).strip():
            data_emprestimo = dados_emprestimos[i][2].strip()
            return data_emprestimo
    return None

def mostraDataDevolucao(cod_livro):
    '''
    pega a data de emprestimo em str, tranforma para date e
    soma 30 dias , devolvendo a data de devolucao
    :param cod_livro:
    :return: date(data_devolucao)
    '''
    data_emprestimo = mostraDataEmprestimo(cod_livro)
    if not data_emprestimo:
        return None
    data_emprestimo_formatada = datetime.strptime(data_emprestimo, '%Y-%m-%d').date()
    data_devolucao = data_emprestimo_formatada + timedelta(days=30)
    return data_devolucao

#empréstimo e devolução
def livroEstaEmprestado(cod_livro):
    '''

    :param cod_livro:
    :return: False, se o livro n estiver emprestadoo
    '''
    with open('dados/emprestimos.txt', 'r', encoding='utf-8') as arq:
        for linha in arq:
            if linha.strip():
                colunas = linha.split(';')
                if cod_livro == int(colunas[0]) and colunas[3].strip() == 'ativo':
                    return True
    return False

def registarEmprestimo(cod_livro, id_usuario):
    '''
    Recebe o id do livro e id do usuario se estiverem cadastrados e sem emprestimos,
    registra o emprestimo em emprestimo.txt
    :param cod_livro: int
    :param id_usuario: in
    :return: registra o emprestimo
    '''
    livro_existe = livroExite(cod_livro)
    usuario_existe = usuarioExiste(id_usuario)
    livro_emprestado = livroEstaEmprestado(cod_livro)
    data_atual = datetime.now().date() #pega a data atual do pc
    data_devolucao = data_atual + timedelta(days=30)
    if livro_existe and usuario_existe and livro_emprestado == False:
        dados_emprestimo = [cod_livro, id_usuario, data_atual, livro_emprestado, data_devolucao]
        dados_emprestimo[3] = 'ativo'
        with open('dados/emprestimos.txt', 'a', encoding='utf-8') as arq:
            for item in dados_emprestimo:
                arq.write(f"{item};") #salva em cada dado
            arq.write('\n') #essa quebra de linha separa os dados
        print('Emprestimo registrado com sucesso!')
        data_atual = formataDataBr(str(data_atual))
        data_devolucao_formatada = formataDataBr(str(data_devolucao))
        print(f"Data de Emprestimo: {data_atual}")
        print(f"Data de Devolução: {data_devolucao_formatada}")
    elif livro_emprestado:
        print('Emprestimo ativo!')
    elif not livro_existe:
        print(f"Livro não encontrado!")
    elif not usuario_existe:
        print(f"Usuário não cadastrado! ")



def registrarDevolucao(cod_livro):
    '''
       Recebe o id do livro se estiver cadastrados e emprestado,
       apaga o registro do empréstimo em emprestimos.txt
       :param cod_livro: int
       :param id_usuario: in
       :return: registra o emprestimo
       '''
    dados_devolucao = []
    devolvido = False
    with open('dados/emprestimos.txt', 'r', encoding='utf-8') as arq:
        #salva os arquivos em uma lista p poder remover depois
        for dado in arq:
            if dado.strip(): #remove espaços em branco
                dados = dado.split(';')
                # vai salvar se for diferente do cod do livro
                if cod_livro != int(dados[0]):
                    dados_devolucao.append(dado)
                else:
                    devolvido = True
    if devolvido: #se devolvido for true ele regrava os arquivos
        with open('dados/emprestimos.txt', 'w', encoding='utf-8') as arq:
            for item in dados_devolucao:
                arq.write(f"{item}")
        print('Livro devolvido com sucesso!')
    else:
        print(f"Livro não encontrado nos empréstimos!")

#Relatório

def buscarNomeUsuario(id: int):
    '''
    recebe o id, e devolve o id e nome do usuario
    :param id: int
    :return: uma lista com [id, nome]
    '''
    dados_buscar = []
    with open('dados/usuarios.txt', 'r', encoding='utf-8') as arq:
        for linha in arq:
            if linha.strip():
                linha_sem_espacos = linha.strip()
                colunas = linha_sem_espacos.split(';')
                dados_buscar.append( [colunas[0], colunas[1]] )
    for i in range(len(dados_buscar)):
        if dados_buscar[i][0] == str(id):
            return dados_buscar[i]
    return None

def buscarNomeLivro(id: int):
    '''
        recebe o id, e devolve o id e titulo do livro
        :param id: int
        :return: uma lista com [id, titulo]
        '''
    dados_buscar_livro = []
    with open('dados/livros.txt', 'r', encoding='utf-8') as arq:
        for linha in arq:
            if linha.strip():
                linha_sem_espacos = linha.strip()
                colunas = linha_sem_espacos.split(';')
                dados_buscar_livro.append([colunas[0], colunas[1]])
    for i in range(len(dados_buscar_livro)):
        if dados_buscar_livro[i][0] == str(id):
            return dados_buscar_livro[i]
    return None


def salvaEmLista(arq: str):
    '''
    transforma o arquivo txt em uma lista
    :retorna: lista com os dados do arquivo
    '''
    dados_arq = []
    with open(arq, 'r', encoding='utf-8') as arq:
        for linha in arq:
            if linha.strip():
                #r.strip(';') retira o ultimo ponto e virgula
                linha_sem_espacos = linha.strip().rstrip(';')
                colunas = linha_sem_espacos.split(';')
                dados_arq.append(colunas)
    return dados_arq


def gerarRelatorio():
    """
    Salva o relatorio em relatorio.txt, usa os dados transformados em uma lista para
    poder manipular
    :return: salva em arquivos.txt
    """
    dados_livros = salvaEmLista('dados/livros.txt')
    dados_usuarios = salvaEmLista('dados/usuarios.txt')
    dados_emprestimos = salvaEmLista('dados/emprestimos.txt')
    total_livros = len(dados_livros)
    total_usuarios = len(dados_usuarios)
    total_emprestados = len(dados_emprestimos)
    livros_disponiveis = total_livros - total_emprestados

    lista_livros_emprestados = []
    for i in range(len(dados_emprestimos)):
        id_usuario = dados_emprestimos[i][1]
        id_livro = dados_emprestimos[i][0]
        data_devolucao = dados_emprestimos[i][4]

        #usa as funções para pegar o nome, e titulo do livro
        livro = buscarNomeLivro(id_livro)
        usuario = buscarNomeUsuario(id_usuario)

        #verifica se o usuario não é nulo, se n for adiciona a lista de empréstimos
        if usuario is not None and livro is not None:
            lista_livros_emprestados.append( [livro[1], usuario[1], data_devolucao ])

    with open('dados/relatorio.txt', 'w', encoding='utf-8') as arq:
        arq.write(120 * '-*' + '\n')
        arq.write(65 * ' ' + f"RELATÓRIO")
        arq.write( '\n' + 120 * '-*' + '\n')
        arq.write(f'\nTotal de livros cadastrados: {total_livros}\n')
        arq.write(f'Total de usuarios cadastrados: {total_usuarios}' )
        arq.write(f'\nTotal de livros emprestados: {total_emprestados}\n')
        arq.write(f"Quantidade de livros disponíveis: {livros_disponiveis}\n")
        arq.write('\n' + 120 * '-*' + '\n')

        if total_emprestados > 0:
            arq.write(35 * ' ' + f"Empréstimos Ativos\n")
            for item in lista_livros_emprestados:
                arq.write(f"Livro: {item[0]:<25} | Usuário: {item[1]:<12} | Data de devolução: {formataDataBr(item[2])}\n")
        else:
            arq.write('Nenhum empréstimo registrado!')
        print(f"Relatorio gerado com sucesso! Arquivo salvo em: '{arq.name}'")





