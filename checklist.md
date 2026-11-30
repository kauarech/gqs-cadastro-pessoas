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
- [x] RADON executado com complexidade media A (2.303571)
- [x] PyTest implementado com 31 testes aprovados
- [x] SQLite DAO implementado e comprovado por testes
- [x] MySQL DAO implementado com consultas parametrizadas
- [ ] Conexao real com Docker/MySQL comprovada (Docker instalado, engine indisponivel)
- [ ] Replicacao MySQL comprovada
- [x] Docker Compose configurado
- [x] `.env.example` criado sem credenciais reais
- [x] pre-commit instalado
- [x] Pre-commit final em todos os arquivos executado
- [x] README completo
- [x] CONTRIBUTING completo
- [x] Evidencias de testes e qualidade documentadas
- [ ] Colaboracao com outro estudante realizada
- [ ] Publicacao no GitHub autorizada
