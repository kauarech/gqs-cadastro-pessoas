"""Modelo de pessoa do sistema de cadastro."""


class Pessoa:
    """Representa uma pessoa cadastrada."""

    def __init__(self, nome, idade, email, pessoa_id=None):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("Nome obrigatorio")
        if not isinstance(idade, int) or idade < 0 or idade > 150:
            raise ValueError("Idade invalida")
        if not isinstance(email, str):
            raise ValueError("Email invalido")

        self.id = pessoa_id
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

    @staticmethod
    def from_row(registro):
        """Cria uma pessoa a partir de uma linha relacional."""
        if registro is None:
            return None
        return Pessoa(
            registro[1],
            registro[2],
            registro[3],
            pessoa_id=registro[0],
        )
