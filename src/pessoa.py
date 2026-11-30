"""Modelo de pessoa do sistema de cadastro."""


class Pessoa:
    """Representa uma pessoa cadastrada."""

    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email

    def atualizar(self, nome, idade, email):
        """Atualiza os dados da pessoa."""
        self.nome = nome
        self.idade = idade
        self.email = email

    def __str__(self):
        return f"{self.nome} | {self.idade} anos | {self.email}"
