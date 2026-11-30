"""Implementacao MySQL do DAO."""

import os

import mysql.connector

from pessoa import Pessoa
from pessoa_dao import PessoaDAO


class MySQLPessoaDAO(PessoaDAO):
    """Persiste pessoas em MySQL usando consultas parametrizadas."""

    def __init__(self, config=None):
        self.config = config or {
            "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
            "port": int(os.getenv("MYSQL_PORT", "3306")),
            "user": os.getenv("MYSQL_USER", "cadastro"),
            "password": os.getenv("MYSQL_PASSWORD", ""),
            "database": os.getenv("MYSQL_DATABASE", "cadastro"),
        }

    def _conexao(self):
        return mysql.connector.connect(**self.config)

    def cadastrar(self, pessoa):
        with self._conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "INSERT INTO pessoas (nome, idade, email) VALUES (%s, %s, %s)",
                (pessoa.nome, pessoa.idade, pessoa.email),
            )
            pessoa.id = cursor.lastrowid
            conexao.commit()
        return pessoa

    def consultar(self, nome):
        with self._conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT id, nome, idade, email FROM pessoas "
                "WHERE LOWER(nome) = LOWER(%s) LIMIT 1",
                (nome,),
            )
            registro = cursor.fetchone()
        return self._para_pessoa(registro)

    def alterar(self, pessoa_id, pessoa):
        with self._conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "UPDATE pessoas SET nome = %s, idade = %s, email = %s "
                "WHERE id = %s",
                (pessoa.nome, pessoa.idade, pessoa.email, pessoa_id),
            )
            alterados = cursor.rowcount
            conexao.commit()
        return alterados == 1

    def listar(self):
        with self._conexao() as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT id, nome, idade, email FROM pessoas ORDER BY id"
            )
            registros = cursor.fetchall()
        return [self._para_pessoa(registro) for registro in registros]

    @staticmethod
    def _para_pessoa(registro):
        return Pessoa.from_row(registro)
