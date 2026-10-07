from pessoa import Pessoa

class CadastroPessoas:
    def __init__(self):
        self.pessoas = []

    def cadastrar(self, nome, idade, email):
        self.pessoas.append(Pessoa(nome, idade, email))

    def listar(self):
        return self.pessoas
