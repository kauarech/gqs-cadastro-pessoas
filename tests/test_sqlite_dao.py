from cadastro_pessoas import CadastroPessoas
from sqlite_dao import SQLitePessoaDAO


def test_persistencia_e_recuperacao_com_sqlite(tmp_path):
    banco = tmp_path / "cadastro.db"
    dao = SQLitePessoaDAO(str(banco))
    cadastro = CadastroPessoas(dao)

    cadastro.cadastrar("Ana", 25, "ana@gmail.com")

    novo_dao = SQLitePessoaDAO(str(banco))
    novo_cadastro = CadastroPessoas(novo_dao)
    pessoa = novo_cadastro.consultar("ana")

    assert pessoa is not None
    assert pessoa.nome == "Ana"
    assert pessoa.idade == 25
    assert pessoa.email == "ana@gmail.com"


def test_alteracao_persistente_com_sqlite(tmp_path):
    banco = tmp_path / "cadastro.db"
    cadastro = CadastroPessoas(SQLitePessoaDAO(str(banco)))
    cadastro.cadastrar("Ana", 25, "ana@gmail.com")

    assert cadastro.alterar("Ana", "Ana Silva", 26, "ana@outlook.com")
    assert cadastro.consultar("Ana Silva").email == "ana@outlook.com"
