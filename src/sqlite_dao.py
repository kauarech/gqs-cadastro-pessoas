"""Implementacao SQLite do DAO, adequada a testes e ao modo local."""

import sqlite3

from pessoa import Pessoa
from pessoa_dao import PessoaDAO


class SQLitePessoaDAO(PessoaDAO):
    """Persiste pessoas em um banco SQLite."""

    def __init__(self, database="cadastro.db"):
        self.database = database
        self._conectar()

    def _conectar(self):
        with sqlite3.connect(self.database) as conexao:
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS pessoas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    idade INTEGER NOT NULL,
                    email TEXT NOT NULL
                )
                """
            )

    def cadastrar(self, pessoa):
        with sqlite3.connect(self.database) as conexao:
            cursor = conexao.execute(
                "INSERT INTO pessoas (nome, idade, email) VALUES (?, ?, ?)",
                (pessoa.nome, pessoa.idade, pessoa.email),
            )
            pessoa.id = cursor.lastrowid
        return pessoa

    def consultar(self, nome):
        with sqlite3.connect(self.database) as conexao:
            registro = conexao.execute(
                "SELECT id, nome, idade, email FROM pessoas "
                "WHERE LOWER(nome) = LOWER(?) LIMIT 1",
                (nome,),
            ).fetchone()
        return self._para_pessoa(registro)

    def alterar(self, pessoa_id, pessoa):
        with sqlite3.connect(self.database) as conexao:
            cursor = conexao.execute(
                "UPDATE pessoas SET nome = ?, idade = ?, email = ? "
                "WHERE id = ?",
                (pessoa.nome, pessoa.idade, pessoa.email, pessoa_id),
            )
        return cursor.rowcount == 1

    def listar(self):
        with sqlite3.connect(self.database) as conexao:
            registros = conexao.execute(
                "SELECT id, nome, idade, email FROM pessoas ORDER BY id"
            ).fetchall()
        return [self._para_pessoa(registro) for registro in registros]

    @staticmethod
    def _para_pessoa(registro):
        return Pessoa.from_row(registro)
