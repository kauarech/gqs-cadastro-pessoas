import pytest

from analise import (
    analisar_pessoa,
    avaliar_email,
    classificar_faixa_etaria,
    definir_condicao_contato,
    identificar_provedor,
)
from pessoa import Pessoa


@pytest.mark.parametrize(
    ("idade", "faixa"),
    [
        (11, "Crianca"),
        (15, "Adolescente"),
        (25, "Adulto jovem"),
        (45, "Adulto"),
        (65, "Idoso"),
    ],
)
def test_classificar_faixa_etaria(idade, faixa):
    assert classificar_faixa_etaria(idade) == faixa


@pytest.mark.parametrize(
    ("email", "situacao"),
    [
        ("", "ausente"),
        ("sem-arroba", "invalido"),
        ("ana@gmail.com", "utilizavel"),
    ],
)
def test_avaliar_email(email, situacao):
    assert avaliar_email(email) == situacao


@pytest.mark.parametrize(
    ("email", "provedor"),
    [
        ("ana@gmail.com", "Gmail"),
        ("ana@outlook.com", "Outlook"),
        ("ana@hotmail.com", "Hotmail"),
        ("ana@utfpr.edu.br", "UTFPR"),
        ("ana@empresa.com.br", "Outro"),
    ],
)
def test_identificar_provedor(email, provedor):
    assert identificar_provedor(email) == provedor


@pytest.mark.parametrize(
    ("idade", "email", "condicao"),
    [
        (25, "ana@gmail.com", "Cadastro apto para contato"),
        (25, "", "Maior de idade sem contato"),
        (15, "ana@gmail.com", "Menor de idade com contato"),
        (15, "", "Menor de idade sem contato"),
    ],
)
def test_definir_condicao_contato(idade, email, condicao):
    assert definir_condicao_contato(idade, email) == condicao


def test_analisar_pessoa():
    pessoa = Pessoa("Ana", 25, "ana@gmail.com")

    resultado = analisar_pessoa(pessoa)

    assert resultado["faixa_etaria"] == "Adulto jovem"
    assert resultado["situacao_email"] == "utilizavel"
    assert resultado["provedor"] == "Gmail"
    assert resultado["condicao_contato"] == "Cadastro apto para contato"
