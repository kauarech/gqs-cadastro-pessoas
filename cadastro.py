"""Sistema de cadastro de pessoas com análise de dados cadastrais."""


def exibir_menu():
    """Exibe o menu principal e retorna a opção escolhida."""
    print("=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Analisar pessoa")
    print("6 - Sair")
    return int(input("Escolha uma opcao: "))


def cadastrar_pessoa(nomes, idades, emails):
    """Cadastra uma pessoa nas listas informadas."""
    nome = input("Informe o nome: ")
    nomes.append(nome)

    idade = int(input("Informe a idade: "))
    idades.append(idade)

    email = input("Informe o email: ")
    emails.append(email)

    if idade >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")


def exibir_pessoa(nomes, idades, emails, pos):
    """Exibe os dados da pessoa localizada na posição informada."""
    print("Nome: " + nomes[pos])
    print("Idade: " + str(idades[pos]))
    print("E-mail: " + emails[pos])

    if idades[pos] >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")


def buscar_pessoa(nomes, nome_procurado):
    """Busca uma pessoa pelo nome e retorna sua posição ou -1."""
    pos = 0

    while pos < len(nomes):
        if nomes[pos] == nome_procurado:
            return pos
        pos = pos + 1

    return -1


def classificar_faixa_etaria(idade):
    """Classifica a faixa etária de acordo com a idade."""
    if idade < 12:
        return "Crianca"
    if idade < 18:
        return "Adolescente"
    if idade < 30:
        return "Adulto jovem"
    if idade < 60:
        return "Adulto"
    return "Idoso"


def avaliar_email(email):
    """Avalia se o e-mail está ausente, inválido ou utilizável."""
    if email == "":
        return "ausente"
    if "@" not in email:
        return "invalido"
    return "utilizavel"


def identificar_provedor(email):
    """Identifica o provedor do endereço de e-mail."""
    if email.endswith("@gmail.com"):
        return "Gmail"
    if email.endswith("@outlook.com"):
        return "Outlook"
    if email.endswith("@hotmail.com"):
        return "Hotmail"
    if email.endswith("@utfpr.edu.br"):
        return "UTFPR"
    return "Outro"


def definir_condicao_contato(idade, email):
    """Define a condição de contato com base na idade e no e-mail."""
    if idade >= 18 and email != "":
        return "Cadastro apto para contato"
    if idade >= 18 and email == "":
        return "Maior de idade sem contato"
    if idade < 18 and email != "":
        return "Menor de idade com contato"
    return "Menor de idade sem contato"


def analisar_pessoa(nomes, idades, emails):
    """Analisa faixa etária, e-mail e condição de contato de uma pessoa."""
    procurado = input("Nome para analisar: ")
    pos = buscar_pessoa(nomes, procurado)

    if pos == -1:
        print("Pessoa nao encontrada")
        return

    idade = idades[pos]
    email = emails[pos]

    faixa_etaria = classificar_faixa_etaria(idade)
    situacao_email = avaliar_email(email)
    condicao_contato = definir_condicao_contato(idade, email)

    print("Faixa etaria: " + faixa_etaria)

    if situacao_email == "ausente":
        print("Cadastro incompleto: sem e-mail")
    elif situacao_email == "invalido":
        print("E-mail invalido")
    else:
        provedor = identificar_provedor(email)
        print("Provedor: " + provedor)

    print(condicao_contato)


def consultar_pessoa(nomes, idades, emails):
    """Consulta uma pessoa cadastrada pelo nome."""
    procurado = input("Nome para consultar: ")
    pos = buscar_pessoa(nomes, procurado)

    if pos == -1:
        print("Nao encontrado")
    else:
        exibir_pessoa(nomes, idades, emails, pos)


def alterar_pessoa(nomes, idades, emails):
    """Altera os dados de uma pessoa cadastrada."""
    procurado = input("Nome para alterar: ")
    pos = buscar_pessoa(nomes, procurado)

    if pos == -1:
        print("Nao encontrado")
    else:
        nomes[pos] = input("Novo nome: ")
        idades[pos] = int(input("Nova idade: "))
        emails[pos] = input("Novo e-mail: ")

        print("Pessoa alterada!")
        exibir_pessoa(nomes, idades, emails, pos)


def listar_pessoas(nomes, idades, emails):
    """Lista todas as pessoas cadastradas."""
    if len(nomes) == 0:
        print("Nenhuma pessoa cadastrada")
    else:
        pos = 0

        while pos < len(nomes):
            exibir_pessoa(nomes, idades, emails, pos)
            print("-------------------------")
            pos = pos + 1

        print("Total: " + str(len(nomes)))


def main():
    """Executa o menu principal do sistema."""
    nomes = []
    idades = []
    emails = []

    op = 0

    while op != 6:
        op = exibir_menu()

        if op == 1:
            cadastrar_pessoa(nomes, idades, emails)
        elif op == 2:
            consultar_pessoa(nomes, idades, emails)
        elif op == 3:
            alterar_pessoa(nomes, idades, emails)
        elif op == 4:
            listar_pessoas(nomes, idades, emails)
        elif op == 5:
            analisar_pessoa(nomes, idades, emails)
        elif op == 6:
            print("Saindo...")
        else:
            print("Opcao invalida")

    print("Fim do programa")


if __name__ == "__main__":
    main()
