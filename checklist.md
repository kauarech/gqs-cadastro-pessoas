# Checklist - Análise Estática

- [x] Criar e utilizar a branch analise-estatica
- [x] Criar o arquivo checklist.md
- [x] Executar o PyLint antes das correções
- [x] Analisar os apontamentos do PyLint
- [x] Realizar correções no código
- [x] Executar novamente o PyLint
- [x] Comparar os resultados
- [x] Verificar o histórico de commits

## Evidências da análise

- Primeira execução nos módulos ativos: nota **9.77/10**.
- Foram encontrados apenas apontamentos `C0304` por falta de newline final nos módulos
  `analise.py`, `cadastro_pessoas.py` e `pessoa.py`.
- Após a correção, os módulos ativos obtiveram nota **10.00/10**.

# Checklist - Projeto Integrador

- [x] Backup Git criado em `backup/pre-final-20261130`
- [x] Repositórios locais analisados
- [x] Branches master, analise-estatica, refactor/orientacao-objetos e integracao/projeto-final analisadas
- [x] Cadastro orientado a objetos mantido
- [x] Separacao entre interface, modelo, regras e persistencia
- [x] Cadastrar, consultar, alterar, listar e analisar implementados
- [x] Entradas invalidas com validacao implementadas
- [x] PyLint executado e modulos ativos em 10.00/10
- [x] RADON executado com complexidade media A (2.315789)
- [x] PyTest implementado: 36 aprovados e 3 testes MySQL ignorados por padrao (39 coletados)
- [x] SQLite DAO implementado e comprovado por testes
- [x] MySQL DAO implementado com consultas parametrizadas
- [x] Conexao real com Docker/MySQL comprovada
- [x] Cadastro, consulta, alteracao, listagem, analise e encerramento validados com MySQL
- [x] Persistencia MySQL confirmada apos reinicio do container
- [ ] Replicacao MySQL comprovada
- [x] Docker Compose configurado
- [x] `.env.example` criado sem credenciais reais
- [x] pre-commit instalado
- [x] Pre-commit final em todos os arquivos executado
- [x] README completo
- [x] CONTRIBUTING completo
- [x] Evidencias de testes e qualidade documentadas
- [x] Colaboracao por branch compartilhada revisada, aprovada e integrada (PR #1)
- [x] Publicacao no GitHub realizada; acesso publico disponibilizado para avaliacao

## Validacao MySQL - 30/11/2026

- [x] Docker Engine iniciado apos atualizacao manual do WSL pelo estudante
- [x] `docker compose up -d` executado sem remover recursos preexistentes
- [x] Banco e tabela criados pelo `infra/init.sql`
- [x] Testes de integracao real executados
- [x] Container reiniciado sem remover o volume
- [x] Registro recuperado apos o restart e registros sinteticos removidos
- [ ] Replicacao MySQL comprovada (nao faz parte da configuracao atual)

## Evidencias da colaboracao - 30/11/2026

- [x] Acesso ao repositorio privado por branch compartilhada; nenhum fork foi utilizado
- [x] Sofia Emanuelli Perotti Schweigert (`SofiaSchweigert`) contribuiu com tres casos novos em `tests/test_pessoa.py`
- [x] Commit da colaboradora: `f3964511d921727db14a6537d746198a08dde991`
- [x] Pull Request #1 revisado e aprovado por `kauarech` antes do merge
- [x] Integracao: `2b6dd0c93854ba927f6f8b0f1cd3da488838294b`
- [x] PyTest apos integracao: 36 aprovados, 3 ignorados (39 coletados)
- [x] Pre-commit aprovado
- [x] Evidencias registradas em `docs/evidencias/colaboracao_github.txt`
