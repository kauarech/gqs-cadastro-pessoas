from app import main


def test_interface_cadastrar_listar_e_encerrar(monkeypatch, capsys):
    respostas = iter([
        "1", "Ana", "25", "ana@gmail.com",
        "4",
        "6",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(respostas))

    main()

    saida = capsys.readouterr().out
    assert "Pessoa cadastrada com sucesso!" in saida
    assert "Ana | 25 anos | ana@gmail.com" in saida
    assert "Total: 1" in saida
    assert "Programa encerrado." in saida


def test_interface_trata_opcao_e_idade_invalidas(monkeypatch, capsys):
    respostas = iter(["9", "1", "Ana", "texto", "6"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(respostas))

    main()

    saida = capsys.readouterr().out
    assert "Opcao invalida." in saida
    assert "Valor invalido. Verifique os dados." in saida
