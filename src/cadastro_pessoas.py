"""Gerenciamento do cadastro de pessoas."""

from pessoa import Pessoa


class CadastroPessoas:
    """Gerencia as operações de cadastro."""

    def __init__(self, dao=None):
        self.dao = dao
        self.pessoas = [] if dao is None else None

    def cadastrar(self, nome, idade, email):
        pessoa = Pessoa(nome, idade, email)
        if self.dao is None:
            self.pessoas.append(pessoa)
        else:
            pessoa = self.dao.cadastrar(pessoa)
        return pessoa

    def listar(self):
        if self.dao is not None:
            return self.dao.listar()
        return self.pessoas.copy()

    def consultar(self, nome):
        if self.dao is not None:
            return self.dao.consultar(nome)
        for pessoa in self.pessoas:
            if pessoa.nome.lower() == nome.lower():
                return pessoa
        return None

    def alterar(self, nome, novo_nome, idade, email):
        pessoa = self.consultar(nome)

        if pessoa is None:
            return False

        dados_atualizados = Pessoa(novo_nome, idade, email)
        if self.dao is None:
            pessoa.atualizar(
                dados_atualizados.nome,
                dados_atualizados.idade,
                dados_atualizados.email,
            )
            return True
        return self.dao.alterar(pessoa.id, dados_atualizados)
