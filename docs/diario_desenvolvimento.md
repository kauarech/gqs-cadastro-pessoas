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

## Validacao MySQL real apos atualizacao do WSL

Em 30/11/2026, o usuario atualizou manualmente o WSL para 3.0.5.0 e reiniciou
o computador. O Docker Engine passou a responder. A verificacao inicial nao
encontrou containers ou volumes preexistentes; em seguida, `docker compose up -d`
baixou MySQL 8.4 e criou o container e o volume nomeado do projeto.

Um `.env` local foi gerado com senhas aleatorias e permanece ignorado pelo Git.
O log do container confirmou a criacao do banco `cadastro`, do usuario da
aplicacao e a execucao de `infra/init.sql`.

Os testes reais do `CadastroPessoas(MySQLPessoaDAO())` cobriram insercao,
consulta case-insensitive, alteracao, leitura dos dados alterados, listagem e
pessoa inexistente. O container foi reiniciado sem remover seu volume; um teste
separado recuperou o registro alterado apos o restart. Apenas registros
sinteticos de teste foram removidos por consultas SQL parametrizadas.

Tambem foi executado `src/app.py` com `CADASTRO_PERSISTENCIA=mysql`, percorrendo
cadastrar, consultar, alterar, listar, analisar e encerrar. As respostas foram
confirmadas no terminal, e o registro sintetico foi removido.

Resultados desta rodada:

- PyTest padrao: 33 aprovados e 3 testes de integracao ignorados por padrao.
- Testes MySQL reais: CRUD, recuperacao apos restart e limpeza, todos aprovados.
- Interface interativa ligada ao MySQL: seis operacoes verificadas.
- PyLint final: 10.00/10.
- RADON: complexidade media A (2.315789).

O container e o volume permanecem em execucao/armazenamento para uso posterior.

## Revisao do relatorio tecnico

Em 30/11/2026, o relatorio foi reestruturado para seguir a referencia visual
aprovada: capa com faixa teal e detalhe dourado, titulos azul-marinho, paineis
azul-acinzentados, tabelas, blocos de comando e rodape numerado. O conteudo foi
ampliado com arquitetura, rastreabilidade funcional, resultados, linha do tempo,
limites do historico semanal, publicacao, colaboracao pendente e roteiro de
reproducao. O PDF final tem 13 paginas e foi revisado visualmente pagina a pagina.

Durante a repeticao da integracao, a conexao tentada imediatamente depois do
restart falhou transitoriamente enquanto o MySQL iniciava. A consulta foi
repetida apos a confirmacao de conectividade; a recuperacao e a limpeza do
registro sintetico passaram. As instrucoes README agora aguardam a conexao do
banco antes da etapa de persistencia. A falha observada e registrada em
`docs/evidencias/mysql_integracao.txt`; nao houve mudanca de codigo funcional.

## Revisao solicitada do relatorio

Em 30/11/2026, foi mantida a identidade visual aprovada e aplicada uma rodada
restrita ao PDF e aos documentos de evidencia: adicao do periodo na capa,
remocao do quadro Base Documental, ajuste das colunas dos testes, explicitacao
dos quatro resultados PyLint e dos respectivos escopos, comandos PowerShell
para as variaveis locais do `.env`, e retirada da mencao ao modelo visual.

Os sete commits de 07/09/2026 do repositorio externo `C:\GQS\cadastro` foram
registrados com hashes, autoria e horarios originais. Eles servem como
evidencia documental da semana ISO 37; nao foram copiados para o grafo Git
atual. O calendario das 17 semanas letivas continua sem confirmacao. Nenhuma
captura visual real foi encontrada nos arquivos de evidencias, portanto nao
foram adicionadas imagens.

O PDF foi regenerado com 13 paginas e revisto no visualizador, incluindo capa,
paginas de testes e PyLint, historico e instrucoes finais. A sintaxe do gerador,
`git diff --check` e os hooks pre-commit aplicaveis passaram; o hook de PyTest
tambem passou. Nenhum arquivo de codigo funcional foi alterado.

A revisao foi registrada no commit
`7d0e80de1b80708b0036330a1584ef78f57435a1` e sincronizada sem force push com
`origin/integracao/projeto-final`; o ref remoto foi confirmado no mesmo hash.

## Colaboracao entre estudantes integrada

Em 30/11/2026, foi concluida a colaboracao de Sofia Emanuelli Perotti
Schweigert (`SofiaSchweigert`) pelo fluxo de branch compartilhada, mantendo o
repositorio privado e sem criar fork. Na branch `colaboracao/testes-adicionais`,
a colaboradora adicionou tres novos casos em `tests/test_pessoa.py`: aceitação
das idades limite 0 e 150 e rejeicao de nome composto apenas por espacos.

O commit `f3964511d921727db14a6537d746198a08dde991` registra o nome e o e-mail
Git da colaboradora; o GitHub associa o commit a conta `SofiaSchweigert`. O
Pull Request
[#1 - Adiciona testes de validacao de pessoa](https://github.com/kauarech/gqs-cadastro-pessoas/pull/1)
foi aprovado por `kauarech` (proprietario do repositorio) em
2026-11-30T21:03:12Z e integrado em 2026-11-30T21:03:24Z pelo merge
`2b6dd0c93854ba927f6f8b0f1cd3da488838294b`. As datas e autorias originais foram
preservadas. O GitHub nao reportou checks automatizados para o PR/commit.

A execucao local de PyTest apos o merge coletou 39 casos: 36 aprovados e 3
testes MySQL ignorados por padrao. O pre-commit foi executado e aprovado. A
evidencia consultavel do GitHub e os resultados estao em
`docs/evidencias/colaboracao_github.txt` e
`docs/evidencias/resultados_validacao.txt`.

O README, o checklist, este diario, a evidencia de colaboracao e o relatorio
tecnico foram atualizados. O PDF foi regenerado com a identidade visual
aprovada e a identificacao do 4º periodo. A ressalva permanece: nao foi
localizado o calendario oficial das 17 semanas letivas, e as lacunas semanais
nao foram retrodatadas ou preenchidas artificialmente.

## Revisao editorial e acesso publico - 30/11/2026

O repositorio foi tornado publico para avaliacao. O relatorio foi revisado
para apresentar as atividades realizadas, datas, commits e resultados, com
a pagina 12 dedicada a consolidacao de 30/11/2026. Foram retirados comentarios
editoriais sobre atividades nao realizadas e a nota sobre capturas visuais.
O gerador e o README foram alinhados a nova versao e a visibilidade publica.
As evidencias historicas, autorias, datas, codigo e testes foram preservados.
