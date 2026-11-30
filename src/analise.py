"""Funções de análise do cadastro de pessoas."""


def classificar_faixa_etaria(idade):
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
    if not email:
        return "ausente"
    if "@" not in email:
        return "invalido"
    return "utilizavel"


def identificar_provedor(email):
    provedores = {
        "gmail.com": "Gmail",
        "outlook.com": "Outlook",
        "hotmail.com": "Hotmail",
        "utfpr.edu.br": "UTFPR",
    }
    dominio = email.split("@")[-1].lower()
    return provedores.get(dominio, "Outro")


def definir_condicao_contato(idade, email):
    if idade >= 18:
        if email:
            return "Cadastro apto para contato"
        return "Maior de idade sem contato"

    if email:
        return "Menor de idade com contato"
    return "Menor de idade sem contato"


def analisar_pessoa(pessoa):
    return {
        "faixa_etaria": classificar_faixa_etaria(pessoa.idade),
        "situacao_email": avaliar_email(pessoa.email),
        "provedor": identificar_provedor(pessoa.email),
        "condicao_contato": definir_condicao_contato(
            pessoa.idade, pessoa.email
        ),
    }
