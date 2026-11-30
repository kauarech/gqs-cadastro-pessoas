# Diario de desenvolvimento

## Contexto e recuperacao

Em 30/11/2026 foi criado o backup
`backup/pre-final-20261130` antes das alteracoes adicionais. Os repositorios
`C:\GQS\cadastro`, `C:\Users\Usuário\Downloads\atividade_refatoracao` e
`C:\Users\Usuário\Downloads\atividade_refatoracao_kaua` foram comparados.
O repositorio atual ja continha a versao mais recente; os repositorios antigos
foram usados para identificar a origem das atividades e nao substituidos.

As branches existentes foram preservadas: `master`,
`analise-estatica`, `refactor/orientacao-objetos` e
`integracao/projeto-final`.

## Evolucao implementada nesta fase

1. Foram restaurados os modulos ativos de cadastro, pessoa e analise.
2. A classe `Pessoa` passou a validar nome, idade e tipo de dados.
3. `CadastroPessoas` passou a aceitar um DAO opcional.
4. Foi criado o contrato `PessoaDAO`.
5. Foram implementados DAOs SQLite e MySQL.
6. Foram criados testes PyTest para cadastro, consulta, alteracao, listagem,
   analise, entradas invalidas e persistencia SQLite.
7. Foram configurados PyLint, RADON, pytest.ini, pre-commit e Docker Compose.
8. Foram complementados README e CONTRIBUTING.

## Como reproduzir

```powershell
cd C:\Users\Usuário\Downloads\atividade_refatoracao_kaua
python -m pip install -r requirements.txt
python -m pytest
python -m pylint src/app.py src/analise.py src/cadastro_pessoas.py src/pessoa.py src/pessoa_dao.py src/sqlite_dao.py src/mysql_dao.py --rcfile=.pylintrc
radon cc src -a -s
pre-commit install
pre-commit run --all-files
```

Para executar o sistema:

```powershell
cd src
python app.py
```

Para preparar MySQL:

```powershell
Copy-Item .env.example .env
# altere as senhas no arquivo local .env
docker compose up -d
docker compose ps
docker compose down
```

## Validacao realizada

- PyTest: 31 aprovados em 0.11 segundos.
- PyLint dos modulos ativos: 10.00/10.
- RADON: complexidade media A (2.303571); o maior bloco ativo indicado foi
  `main`, com complexidade B (6).
- Fluxo de encerramento: executado com entrada `6`, confirmado
  `Programa encerrado.`
- Persistencia SQLite: cadastro e recuperacao comprovados em banco temporario.

## Docker
Docker Desktop 4.100.1 foi instalado em 30/11/2026. Virtual Machine Platform
e WSL foram habilitados e o Windows confirmou o hipervisor presente. O Docker
CLI e o Compose foram instalados, mas o daemon Linux permaneceu indisponivel
com resposta HTTP 500 da pipe `dockerDesktopLinuxEngine`. Por isso o Compose
e o MySQL nao puderam ser iniciados nesta maquina.

O Compose passou em `docker compose config`. O diagnostico do processador
reportou `VMMonitorModeExtensions=False` e
`SecondLevelAddressTranslationExtensions=False`; o proprio Docker Desktop
registrou `supportsVirtualization=false`. Isto indica que a virtualizacao
aninhada nao esta exposta ao Windows convidado. Nao foram alteradas protecoes
do sistema nem removidos dados.

## Historico

Nao foram alteradas datas nem autoria dos commits existentes. Novos commits
deverao ser criados somente depois das alteracoes reais desta fase e registrados
com mensagens convencionais.

## Publicacao GitHub

Em 30/11/2026, depois da auditoria de 69 blobs historicos, o repositorio
`kauarech/gqs-cadastro-pessoas` foi criado como privado. Todas as cinco branches
locais foram enviadas sem force push e `integracao/projeto-final` foi configurada
como branch padrao. O repositorio nao e acessivel anonimamente, preservando o
endereco de e-mail pessoal que permanece nos metadados historicos.
