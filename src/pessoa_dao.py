"""Interfaces de persistencia para pessoas."""

from abc import ABC, abstractmethod


class PessoaDAO(ABC):
    """Contrato das operacoes persistentes de pessoas."""

    @abstractmethod
    def cadastrar(self, pessoa):
        """Insere uma pessoa e retorna o registro persistido."""

    @abstractmethod
    def consultar(self, nome):
        """Consulta uma pessoa pelo nome."""

    @abstractmethod
    def alterar(self, pessoa_id, pessoa):
        """Altera uma pessoa pelo identificador."""

    @abstractmethod
    def listar(self):
        """Lista todas as pessoas."""
