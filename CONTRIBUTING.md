# Contribuindo

## Ambiente

- Utilize Python 3.14 ou uma versao compativel.
- Instale as dependencias com `python -m pip install -r requirements.txt`.
- Instale os hooks com `pre-commit install`.
- Nao versione `.env`, `.venv`, bancos locais, caches ou credenciais.

## Padroes

- Separe interface, modelo, regras de negocio e persistencia.
- Use nomes claros e mantenha metodos com responsabilidades unicas.
- Use consultas parametrizadas em todos os DAOs.
- Preserve o modulo legado como evidencia historica, salvo refatoracao explicita.
- Formate o codigo conforme o `.pylintrc` e resolva apontamentos relevantes.

## Qualidade antes da integracao

Execute antes de enviar alteracoes:

```powershell
python -m pytest
python -m pylint src/app.py src/analise.py src/cadastro_pessoas.py src/pessoa.py src/pessoa_dao.py src/sqlite_dao.py src/mysql_dao.py --rcfile=.pylintrc
radon cc src -a -s
pre-commit run --all-files
```

## Branches e commits

- Crie branches partindo da branch atual de integracao.
- Use nomes como `feat/cadastro-dao`, `fix/validacao-idade` ou `test/analise-email`.
- Faca commits pequenos e reais.
- Prefixos padrao: `feat`, `fix`, `refactor`, `test`, `chore` e `docs`.
- Exemplo: `feat: adiciona persistencia sqlite ao cadastro`.

## Pull Request e revisao

- Abra o PR a partir de um fork ou da branch definida pela atividade.
- Descreva a alteracao, os testes e os impactos.
- Solicite revisao de outro estudante.
- O revisor deve conferir o diff, executar os testes e registrar comentarios.
- So integre a alteracao quando ela tiver sido aprovada.
- A colaboracao real nao pode ser simulada por uma unica pessoa.
