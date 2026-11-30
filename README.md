# Cadastro de Pessoas - Projeto Integrador GQS

## Identificacao

- Projeto: Cadastro de Pessoas
- Disciplina: Gestao da Qualidade de Software
- Estudante: Kaua Gabriel Rech
- Branch principal de integracao: `integracao/projeto-final`
- Repositorio GitHub privado: https://github.com/kauarech/gqs-cadastro-pessoas

## Objetivo

O sistema evoluiu de uma implementacao baseada em listas para uma aplicacao modular
orientada a objetos, com separacao entre interface, modelo, regras de cadastro,
analise e persistencia. O projeto demonstra rastreabilidade Git, qualidade estatica,
testes automatizados e preparacao para Docker/MySQL.

## Funcionalidades

- cadastrar, consultar, alterar e listar pessoas;
- analisar faixa etaria, situacao de e-mail, provedor e condicao de contato;
- encerrar o programa;
- rejeitar nome, idade e outros dados invalidos;
- persistir pessoas em memoria, SQLite ou MySQL por meio de DAO.

## Estrutura

```text
src/                 codigo da aplicacao e DAOs
tests/               testes PyTest
infra/               scripts de inicializacao do banco
docs/evidencias/     evidencias reais dos resultados
docs/               diario e documentacao tecnica
compose.yaml         infraestrutura MySQL
.pylintrc            configuracao PyLint
.pre-commit-config.yaml
pytest.ini
requirements.txt
.env.example
```

`src/cadastro_legado.py` e um artefato historico da versao anterior baseada em
listas. Ele nao pertence ao fluxo ativo da aplicacao e esta documentado e excluido
da analise Pylint dos modulos ativos.

## Tecnologias

Python 3.14, PyTest, PyLint, RADON, pre-commit, SQLite, MySQL Connector/Python,
MySQL 8.4 e Docker Compose.

## Preparacao do ambiente

Execute no Windows PowerShell:

```powershell
cd C:\Users\Usuário\Downloads\atividade_refatoracao_kaua
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
pre-commit install
```

## Executar o sistema

```powershell
cd src
python app.py
```

O modo padrao usa armazenamento em memoria. Os testes usam SQLite para comprovar
cadastro, alteracao e recuperacao persistente. Para selecionar persistencia:

```powershell
$env:CADASTRO_PERSISTENCIA = "sqlite"
$env:CADASTRO_SQLITE = "cadastro.db"
python app.py
```

Para MySQL:

```powershell
$env:CADASTRO_PERSISTENCIA = "mysql"
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_PORT = "3306"
$env:MYSQL_DATABASE = "cadastro"
$env:MYSQL_USER = "cadastro"
$env:MYSQL_PASSWORD = "cadastro"
python app.py
```

## Executar o MySQL com Docker Compose

1. Instale e inicie o Docker Desktop.
2. Copie `.env.example` para `.env` e altere as senhas locais.
3. Execute:

```powershell
docker compose up -d
docker compose ps
```

O Compose cria o banco `cadastro`, a tabela `pessoas` e um volume persistente
`cadastro_mysql_data`. O script `infra/init.sql` cria a tabela na inicializacao.

Para executar a aplicacao com MySQL, utilize `MySQLPessoaDAO` ao instanciar
`CadastroPessoas` em um ponto de entrada configurado com as variaveis de ambiente.
As consultas usam parametros `%s`, evitando interpolacao direta de SQL.

## Testes

```powers
python -m pytest
```

Resultado validado nesta entrega: 31 testes aprovados.

## Qualidade

```powershell
python -m pylint src/app.py src/analise.py src/cadastro_pessoas.py src/pessoa.py src/pessoa_dao.py src/sqlite_dao.py src/mysql_dao.py --rcfile=.pylintrc
radon cc src -a -s
radon mi src -s
pre-commit run --all-files
```

Nota PyLint validada: 10.00/10. RADON validado: complexidade media A (2.303571).

## Docker e limite desta maquina

O Compose foi validado com `docker compose config`. O daemon Docker Desktop foi
instalado, mas permanece parado e responde HTTP 500 pela pipe
`dockerDesktopLinuxEngine`. O diagnostico local reporta `VMMonitorModeExtensions`
e `SecondLevelAddressTranslationExtensions` como indisponiveis no processador
exposto ao Windows, impedindo virtualizacao aninhada para o engine Linux.
Nao foi possivel iniciar ou validar o container MySQL neste ambiente. Nenhum
container, volume ou banco existente foi removido.
Nao foram alterados ou removidos containers, volumes ou bancos existentes.
