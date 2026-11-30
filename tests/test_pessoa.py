import pytest

from pessoa import Pessoa


def test_cria_pessoa_com_dados_validos():
    pessoa = Pessoa("Ana", 25, "ana@gmail.com")

    assert pessoa.nome == "Ana"
    assert pessoa.idade == 25
    assert pessoa.email == "ana@gmail.com"


@pytest.mark.parametrize(
    ("nome", "idade", "email"),
    [
        ("", 25, "ana@gmail.com"),
        ("Ana", -1, "ana@gmail.com"),
        ("Ana", 151, "ana@gmail.com"),
        ("Ana", "25", "ana@gmail.com"),
    ],
)
def test_rejeita_dados_invalidos(nome, idade, email):
    with pytest.raises(ValueError):
        Pessoa(nome, idade, email)
