
import funcoes.fun
from funcoes.fun import printSeparador as Separador, gerarRelatorio, verficaSeEint
Separador()
print(20 * ' ' + "Sistema de Controle de Biblioteca")
Separador()

while True:
    print(f"1 - Cadastrar livro")
    print(f"2 - Cadastrar Usuário")
    print(f"3 - Listar livros")
    print(f"4 - Listar usuários")
    print(f"5 - Buscar livro por titulo")
    print(f"6 - Registar empréstimo")
    print(f"7 - Registar devolução")
    print(f"8 - Gerar relatório")
    print(f"9 - Sair")
    op = input("Escolha uma opção: ")
    #verifica se o usuario digitou letras
    if op.isdigit():
        op = int(op)
        if op == 1: #cadastrar livro
            funcoes.fun.cadastrarLivro()
            print("Livro Cadastrado com sucesso!")
            Separador()

        elif op == 2: #cadastrar usuário
            funcoes.fun.cadastrarUsuario()
            Separador()
            print("Cadastrado com sucesso!")
            Separador()

        elif op == 3: #listar livros
            funcoes.fun.listarLivros()
            Separador()

        elif op == 4: # # listar usuarios
            Separador()
            funcoes.fun.listarUsuarios()
            Separador()

        elif op == 5: #buscar livro por titulo
            termo = input("Digite o titulo do livro:  ")
            Separador()
            funcoes.fun.buscaLivro(termo)
            Separador()

        elif op == 6: #empréstimo
            cod_livro = input("Digite o código do livro:  ")
            id_usuario = input("Digite o id do usuário: ")
            cod_livro_int = verficaSeEint(cod_livro)
            cod_usuario_int = verficaSeEint(id_usuario)
            if cod_usuario_int is not None and cod_livro_int is not None:
                Separador()
                funcoes.fun.registarEmprestimo(cod_livro_int, cod_usuario_int)
                Separador()
            else:
                if not cod_usuario_int:
                    print(f"O código de usuário é inválido!")
                    Separador()
                if not cod_livro_int:
                    print(f"O código do livro é inválido!")
                    Separador()

        elif op == 7: #devolução
            id_livro = input("Digite o código do livro:  ")
            id_livro_int = verficaSeEint(id_livro)
            if id_livro_int:
                Separador()
                funcoes.fun.registrarDevolucao(id_livro_int)
                Separador()
            else:
                print("Digite um código válido!")
                Separador()

        elif op == 8: #relatório
            sep = Separador()
            gerarRelatorio()
            Separador()

        elif op == 9: #sair
            sep = Separador()
            print("Encerrando...")
            break
        else:
            Separador()
            print(f"Opção Inválida, escolha uma das opções!")
            Separador()

    else:
        Separador()
        print(f"Opção Inválida, digite um número!")
        Separador()
