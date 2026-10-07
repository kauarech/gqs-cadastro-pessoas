from cadastro_pessoas import CadastroPessoas

def main():
    cadastro = CadastroPessoas()

    while True:
        print("\n=== CADASTRO DE PESSOAS ===")
        print("1 - Cadastrar pessoa")
        print("2 - Listar pessoas")
        print("3 - Sair")
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            nome = input("Nome: ")
            idade = int(input("Idade: "))
            email = input("Email: ")
            cadastro.cadastrar(nome, idade, email)
            print("Pessoa cadastrada com sucesso!")
        elif opcao == "2":
            print("\nPESSOAS CADASTRADAS")
            for pessoa in cadastro.listar():
                print(pessoa)
        elif opcao == "3":
            print("Programa encerrado.")
            break
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
