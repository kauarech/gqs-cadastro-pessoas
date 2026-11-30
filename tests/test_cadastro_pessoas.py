"""Testes do cadastro em memoria."""

# Pytest injeta fixtures pelo nome do parametro.
# pylint: disable=redefined-outer-name

import pytest

from cadastro_pessoas import CadastroPessoas


@pytest.fixture
def cadastro_fixture():
    return CadastroPessoas()


def test_cadastrar_e_consultar(cadastro_fixture):
    pessoa = cadastro_fixture.cadastrar("Ana", 25, "ana@gmail.com")

    assert cadastro_fixture.consultar("ana") is pessoa


def test_consultar_pessoa_inexistente(cadastro_fixture):
    assert cadastro_fixture.consultar("Inexistente") is None


def test_alterar_pessoa(cadastro_fixture):
    cadastro_fixture.cadastrar("Ana", 25, "ana@gmail.com")

    alterada = cadastro_fixture.alterar(
        "Ana", "Ana Silva", 26, "ana@outlook.com"
    )

    assert alterada is True
    pessoa = cadastro_fixture.consultar("Ana Silva")
    assert pessoa.idade == 26
    assert pessoa.email == "ana@outlook.com"


def test_alterar_pessoa_inexistente(cadastro_fixture):
    alterada = cadastro_fixture.alterar(
        "Inexistente", "Novo", 30, "novo@gmail.com"
    )
    assert alterada is False


def test_listar_pessoas(cadastro_fixture):
    cadastro_fixture.cadastrar("Ana", 25, "ana@gmail.com")
    cadastro_fixture.cadastrar("Bia", 40, "bia@utfpr.edu.br")

    pessoas = cadastro_fixture.listar()

    assert [pessoa.nome for pessoa in pessoas] == ["Ana", "Bia"]
    assert pessoas is not cadastro_fixture.pessoas


def test_entrada_invalida_no_cadastro(cadastro_fixture):
    with pytest.raises(ValueError):
        cadastro_fixture.cadastrar("", 25, "ana@gmail.com")
