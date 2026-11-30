"""Testes de integracao real com o servico MySQL do Compose."""

import os

import mysql.connector
import pytest

from cadastro_pessoas import CadastroPessoas
from mysql_dao import MySQLPessoaDAO


pytestmark = pytest.mark.skipif(
    os.getenv("RUN_MYSQL_INTEGRATION") != "1",
    reason="Defina RUN_MYSQL_INTEGRATION=1 com MySQL ativo para executar.",
)
pytestmark = [pytestmark, pytest.mark.integration]


def test_mysql_crud_and_case_insensitive_lookup():
    identificador = os.getenv("MYSQL_INTEGRATION_PROBE")
    assert identificador, "MYSQL_INTEGRATION_PROBE deve identificar o registro temporario."

    cadastro = CadastroPessoas(MySQLPessoaDAO())
    nome = f"GQS-Test-{identificador}"
    nome_alterado = f"GQS-Test-Edited-{identificador}"

    pessoa = cadastro.cadastrar(nome, 27, f"{identificador}@example.test")

    assert pessoa.id is not None
    encontrada = cadastro.consultar(nome.lower())
    assert encontrada is not None
    assert encontrada.id == pessoa.id

    assert cadastro.alterar(
        nome,
        nome_alterado,
        28,
        f"edited-{identificador}@example.test",
    )
    atualizada = cadastro.consultar(nome_alterado)
    assert atualizada is not None
    assert atualizada.id == pessoa.id
    assert atualizada.idade == 28
    assert atualizada.email == f"edited-{identificador}@example.test"
    assert cadastro.consultar("GQS-Definitely-Missing") is None
    assert any(item.id == pessoa.id for item in cadastro.listar())

    print(f"MYSQL_INTEGRATION_RECORD={nome_alterado}")


def test_mysql_record_survives_container_restart():
    identificador = os.getenv("MYSQL_INTEGRATION_PROBE")
    assert identificador, "MYSQL_INTEGRATION_PROBE deve identificar o registro temporario."

    pessoa = CadastroPessoas(MySQLPessoaDAO()).consultar(
        f"GQS-Test-Edited-{identificador}"
    )

    assert pessoa is not None
    assert pessoa.idade == 28
    assert pessoa.email == f"edited-{identificador}@example.test"


def test_mysql_cleanup_integration_probe():
    identificador = os.getenv("MYSQL_INTEGRATION_PROBE")
    assert identificador, "MYSQL_INTEGRATION_PROBE deve identificar o registro temporario."

    assert remover_registro_de_teste(identificador) == 1


def remover_registro_de_teste(identificador):
    """Remove somente o registro sintetico criado pelo teste de integracao."""
    nome = f"GQS-Test-Edited-{identificador}"
    config = MySQLPessoaDAO().config
    conexao = mysql.connector.connect(**config)
    try:
        cursor = conexao.cursor()
        cursor.execute("DELETE FROM pessoas WHERE nome = %s", (nome,))
        conexao.commit()
        return cursor.rowcount
    finally:
        conexao.close()
