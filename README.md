# Cadastro de Pessoas - Projeto Integrador GQS

## Identificacao

- Projeto: Cadastro de Pessoas
- Disciplina: Gestao da Qualidade de Software
- Estudante: Kaua Gabriel Rech
- Branch principal de integracao: `integracao/projeto-final`
- Repositorio GitHub publico: https://github.com/kauarech/gqs-cadastro-pessoas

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
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^#=]+)=(.*)$') {
        Set-Item -Path ("Env:" + $matches[1]) -Value $matches[2]
    }
}
$env:CADASTRO_PERSISTENCIA = "mysql"
Set-Location src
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
O Compose exige `MYSQL_PASSWORD` e `MYSQL_ROOT_PASSWORD` no `.env`; os valores
do `.env.example` sao apenas marcadores e devem ser substituidos por senhas locais.

Para executar a aplicacao com MySQL, carregue o `.env` no ambiente do processo
PowerShell e selecione o backend:

```powershell
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^#=]+)=(.*)$') {
        Set-Item -Path ("Env:" + $matches[1]) -Value $matches[2]
    }
}
$env:CADASTRO_PERSISTENCIA = "mysql"
Set-Location src
python app.py
```

As consultas do DAO usam parametros `%s`, evitando interpolacao direta de SQL.
O segredo local fica no `.env`, ignorado pelo Git, e nao deve ser compartilhado.

## Testes

```powershell
python -m pytest
```

Resultado validado sem servicos externos: 36 aprovados e 3 testes de integracao
MySQL ignorados (39 casos coletados). Para habilitar os testes de integracao, carregue o `.env`,
defina `RUN_MYSQL_INTEGRATION=1` e `MYSQL_INTEGRATION_PROBE` para um identificador
unico. Execute em PowerShell:

```powershell
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^#=]+)=(.*)$') {
        Set-Item -Path ("Env:" + $matches[1]) -Value $matches[2]
    }
}
$env:RUN_MYSQL_INTEGRATION = "1"
$env:MYSQL_INTEGRATION_PROBE = [guid]::NewGuid().ToString("N")
python -m pytest -k mysql_crud_and_case_insensitive_lookup
docker compose restart mysql
$mysqlReady = $false
for ($attempt = 0; $attempt -lt 30; $attempt++) {
    python -c "import os, mysql.connector; c = mysql.connector.connect(host=os.getenv('MYSQL_HOST', '127.0.0.1'), port=int(os.getenv('MYSQL_PORT', '3306')), user=os.getenv('MYSQL_USER', 'cadastro'), password=os.getenv('MYSQL_PASSWORD'), database=os.getenv('MYSQL_DATABASE', 'cadastro')); c.close()" 2>$null
    if ($LASTEXITCODE -eq 0) {
        $mysqlReady = $true
        break
    }
    Start-Sleep -Seconds 2
}
if (-not $mysqlReady) {
    throw "MySQL nao ficou pronto para conexoes dentro de 60 segundos."
}
python -m pytest -k "mysql_record_survives_container_restart or mysql_cleanup_integration_probe"
```

## Qualidade

```powershell
python -m pylint src/app.py src/analise.py src/cadastro_pessoas.py src/pessoa.py src/pessoa_dao.py src/sqlite_dao.py src/mysql_dao.py --rcfile=.pylintrc
radon cc src -a -s
radon mi src -s
pre-commit run --all-files
```

Nota PyLint validada: 10.00/10. RADON validado: complexidade media A (2.315789).

## Docker/MySQL validado

Em 30/11/2026, apos o usuario instalar manualmente WSL 3.0.5.0 e reiniciar,
Docker Engine 29.9.3 e MySQL 8.4.13 foram iniciados e testados. As operacoes do
Cadastro foram exercitadas no MySQL e o registro de teste foi recuperado depois
de reiniciar o container. O volume persistente
`atividade_refatoracao_kaua_cadastro_mysql_data` permanece ativo. Antes da
inicializacao nao havia containers nem volumes Docker existentes; nenhum dado
ou volume foi removido.

## Colaboracao entre estudantes

A colaboracao foi realizada pela branch compartilhada
`colaboracao/testes-adicionais` (sem fork; o repositorio era privado naquela etapa).
Sofia Emanuelli Perotti Schweigert (`SofiaSchweigert`) adicionou tres novos
casos automatizados em `tests/test_pessoa.py`: aceita as idades limite 0 e 150
e rejeita nome composto apenas por espacos.

- Pull Request: [#1 - Adiciona testes de validacao de pessoa](https://github.com/kauarech/gqs-cadastro-pessoas/pull/1)
- Commit da contribuicao: `f3964511d921727db14a6537d746198a08dde991`
- Revisao: aprovado por `kauarech` em 30/11/2026, antes da integracao.
- Commit de integracao: `2b6dd0c93854ba927f6f8b0f1cd3da488838294b`
- PyTest apos integracao: 36 aprovados e 3 ignorados por padrao (39 coletados).
- Pre-commit: aprovado.

Os commits mantem a autoria e as datas registradas pelo GitHub. Consulte
`docs/evidencias/colaboracao_github.txt` para os registros verificados.
