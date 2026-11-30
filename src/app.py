
"""Interface do sistema de cadastro de pessoas."""

from cadastro_pessoas import CadastroPessoas
from analise import analisar_pessoa


def exibir_menu():
    print("\n=== CADASTRO DE PESSOAS ===")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Analisar pessoa")
    print("6 - Sair")
    return input("Escolha uma opcao: ")


def cadastrar(cadastro):
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    email = input("Email: ")
    cadastro.cadastrar(nome, idade, email)
    print("Pessoa cadastrada com sucesso!")


def consultar(cadastro):
    nome = input("Nome para consultar: ")
    pessoa = cadastro.consultar(nome)

    if pessoa is None:
        print("Pessoa nao encontrada.")
    else:
        print(pessoa)


def alterar(cadastro):
    nome = input("Nome para alterar: ")

    if cadastro.consultar(nome) is None:
        print("Pessoa nao encontrada.")
        return

    novo_nome = input("Novo nome: ")
    idade = int(input("Nova idade: "))
    email = input("Novo email: ")

    cadastro.alterar(nome, novo_nome, idade, email)
    print("Pessoa alterada com sucesso!")


def listar(cadastro):
    pessoas = cadastro.listar()

    if not pessoas:
        print("Nenhuma pessoa cadastrada.")
        return

    for pessoa in pessoas:
        print(pessoa)

    print(f"Total: {len(pessoas)}")


def analisar(cadastro):
    nome = input("Nome para analisar: ")
    pessoa = cadastro.consultar(nome)

    if pessoa is None:
        print("Pessoa nao encontrada.")
        return

    resultado = analisar_pessoa(pessoa)

    for campo, valor in resultado.items():
        print(f"{campo}: {valor}")


def main(cadastro=None):
    if cadastro is None:
        cadastro = CadastroPessoas()

    operacoes = {
        "1": cadastrar,
        "2": consultar,
        "3": alterar,
        "4": listar,
        "5": analisar,
    }

    while True:
        opcao = exibir_menu()

        if opcao == "6":
            print("Programa encerrado.")
            break

        operacao = operacoes.get(opcao)

        if operacao is None:
            print("Opcao invalida.")
            continue

        try:
            operacao(cadastro)
        except ValueError:
            print("Valor invalido. Verifique os dados.")


if __name__ == "__main__":
    main()
