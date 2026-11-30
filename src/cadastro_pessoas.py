"""Gerenciamento do cadastro de pessoas."""

from pessoa import Pessoa


class CadastroPessoas:
    """Gerencia as operações de cadastro."""

    def __init__(self):
        self.pessoas = []

    def cadastrar(self, nome, idade, email):
        pessoa = Pessoa(nome, idade, email)
        self.pessoas.append(pessoa)
        return pessoa

    def listar(self):
        return self.pessoas.copy()

    def consultar(self, nome):
        for pessoa in self.pessoas:
            if pessoa.nome.lower() == nome.lower():
                return pessoa
        return None

    def alterar(self, nome, novo_nome, idade, email):
        pessoa = self.consultar(nome)

        if pessoa is None:
            return False

        pessoa.atualizar(novo_nome, idade, email)
        return True
