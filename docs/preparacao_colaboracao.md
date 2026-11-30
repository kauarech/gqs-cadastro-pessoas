# Preparacao da colaboracao

## Fluxo confirmado

O repositorio `kauarech/gqs-cadastro-pessoas` e privado. A tentativa de
disponibilizar um fork privado foi recusada pelo GitHub neste plano: forks
privados exigem upgrade ou tornar o repositorio publico. A privacidade foi
mantida e foi usado o fluxo alternativo por branch compartilhada.

Em 30/11/2026, o proprietario convidou `SofiaSchweigert` com permissao `write`.
O acesso foi confirmado pela API do GitHub como `write`. A branch
`colaboracao/testes-adicionais` foi criada a partir de
`integracao/projeto-final` e publicada em `origin`. No momento desta preparacao,
a branch aponta para `358fcd79a7773eea336dc18a5f3d308352ae8a6c`, igual ao tip
da branch de integracao.

## Orientacao para a colaboradora

1. Na sua propria conta GitHub, clone ou atualize o repositorio e confira a
   branch remota:

   ```powershell
   git clone https://github.com/kauarech/gqs-cadastro-pessoas.git
   cd gqs-cadastro-pessoas
   git fetch origin
   git switch --track origin/colaboracao/testes-adicionais
   ```

   Se ja houver um clone, use `git fetch origin` e troque para a branch remota.
2. Execute os testes atuais antes de editar. Sao 36 casos coletados: 33 passam
   e 3 testes de integracao MySQL ficam ignorados por padrao.
3. Acrescente testes apenas em `tests/`, sem mudar o codigo funcional e sem
   repetir os casos atuais. Casos ainda nao cobertos incluem os limites de
   faixa etaria em 12, 17, 18, 29, 30, 59 e 60 anos, dominios de provedor com
   maiusculas/minusculas e `Pessoa.from_row(None)`. Escolha casos que considere
   relevantes e mantenha as assercoes alinhadas ao comportamento implementado.
4. Rode PyTest, PyLint e pre-commit conforme `CONTRIBUTING.md`. Confirme que
   somente os testes intencionais foram alterados.
5. Configure `user.name` e `user.email` apenas neste clone, usando seu nome
   real e um e-mail verificado na sua conta GitHub. Faca o commit com sua
   propria conta e autoria; nao use credenciais ou identidade de outra pessoa.
6. Envie a branch compartilhada com `git push origin colaboracao/testes-adicionais`
   e abra um Pull Request de `colaboracao/testes-adicionais` para
   `integracao/projeto-final`.
7. Aguarde a revisao efetiva do proprietario. Nao integre o PR ate que a
   revisao e a aprovacao tenham sido registradas.

## Evidencias a registrar apos a contribuicao

- commit(s) e autoria apresentados pelo GitHub;
- link e estado do Pull Request;
- diff e comentarios da revisao;
- aprovacao do proprietario;
- execucoes finais de PyTest, PyLint e pre-commit;
- hash de integracao e registro de sincronizacao com GitHub.

## Estado nesta preparacao

A colaboradora tem permissao confirmada e a branch compartilhada esta
disponivel. Ainda nao ha commit de testes da colaboradora, Pull Request,
revisao, aprovacao ou integracao. Esses eventos devem ser registrados apenas
depois de ocorrerem; nao devem ser simulados ou atribuidos antecipadamente.
