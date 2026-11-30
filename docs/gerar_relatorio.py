"""Gera o relatorio tecnico do Projeto Integrador em PDF."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Relatorio_Tecnico_GQS.pdf"
NAVY = colors.HexColor("#172A41")
TEAL = colors.HexColor("#2B7377")
GOLD = colors.HexColor("#CDAE67")
PALE = colors.HexColor("#EDF3F5")
MID = colors.HexColor("#D4DEE2")
TEXT = colors.HexColor("#253443")
MUTED = colors.HexColor("#5F6F7D")
WHITE = colors.white
PAGE_WIDTH, PAGE_HEIGHT = A4
CONTENT_WIDTH = 17 * cm


def criar_estilos():
    """Define tipografia e espacamentos inspirados no modelo visual aprovado."""
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            "BodyGQS",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=13.2,
            textColor=TEXT,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            "SmallGQS",
            parent=styles["BodyGQS"],
            fontSize=7.6,
            leading=10.2,
            textColor=MUTED,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            "TableGQS",
            parent=styles["BodyGQS"],
            fontSize=7.7,
            leading=10.1,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            "TableHeadGQS",
            parent=styles["TableGQS"],
            fontName="Helvetica-Bold",
            textColor=WHITE,
        )
    )
    styles.add(
        ParagraphStyle(
            "FileGQS",
            parent=styles["TableGQS"],
            fontName="Courier",
            fontSize=6.7,
            leading=8.3,
            splitLongWords=0,
        )
    )
    styles.add(
        ParagraphStyle(
            "EyebrowGQS",
            parent=styles["BodyGQS"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=TEAL,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            "TitleGQS",
            parent=styles["BodyGQS"],
            fontName="Helvetica-Bold",
            fontSize=23,
            leading=26,
            textColor=NAVY,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            "H2GQS",
            parent=styles["BodyGQS"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=NAVY,
            spaceBefore=5,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            "MetricLabelGQS",
            parent=styles["BodyGQS"],
            fontName="Helvetica-Bold",
            fontSize=7.4,
            leading=9,
            textColor=TEAL,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            "MetricValueGQS",
            parent=styles["BodyGQS"],
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=20,
            textColor=NAVY,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            "MetricNoteGQS",
            parent=styles["BodyGQS"],
            fontSize=7.4,
            leading=9,
            textColor=MUTED,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            "CodeGQS",
            parent=styles["BodyGQS"],
            fontName="Courier",
            fontSize=7.3,
            leading=10.1,
            textColor=WHITE,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            "CalloutGQS",
            parent=styles["BodyGQS"],
            fontSize=8.2,
            leading=11.4,
            textColor=NAVY,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            "CenterSmallGQS",
            parent=styles["SmallGQS"],
            alignment=TA_CENTER,
        )
    )
    return styles


STYLES = criar_estilos()


def paragrafo(texto, estilo="BodyGQS"):
    """Cria um paragrafo com um estilo do relatorio."""
    return Paragraph(texto, STYLES[estilo])


def cabecalho_secao(numero, categoria, titulo, introducao):
    """Monta o titulo padronizado de uma secao principal."""
    return [
        paragrafo(f"{numero} / {categoria.upper()}", "EyebrowGQS"),
        paragrafo(titulo, "TitleGQS"),
        Table(
            [[""]],
            colWidths=[CONTENT_WIDTH],
            rowHeights=[1],
            style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), MID)]),
        ),
        Spacer(1, 0.18 * cm),
        paragrafo(introducao),
        Spacer(1, 0.05 * cm),
    ]


def tabela(cabecalhos, linhas, larguras, repetir_cabecalho=True):
    """Cria uma tabela legivel com cabecalho escuro e linhas alternadas."""
    conteudo = [
        [paragrafo(texto, "TableHeadGQS") for texto in cabecalhos]
    ]
    for linha in linhas:
        conteudo.append([
            item if isinstance(item, (Paragraph, Table)) else paragrafo(str(item), "TableGQS")
            for item in linha
        ])
    estilos = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, TEAL),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, MID),
    ]
    for indice in range(1, len(conteudo)):
        if indice % 2:
            estilos.append(("BACKGROUND", (0, indice), (-1, indice), PALE))
    return Table(
        conteudo,
        colWidths=larguras,
        repeatRows=1 if repetir_cabecalho else 0,
        hAlign="LEFT",
        style=TableStyle(estilos),
    )


def metricas_cartoes(cartoes):
    """Cria cartoes de indicadores no estilo azul-acinzentado do modelo."""
    celulas = []
    for rotulo, valor, nota in cartoes:
        celulas.append(
            [
                paragrafo(rotulo.upper(), "MetricLabelGQS"),
                paragrafo(valor, "MetricValueGQS"),
                paragrafo(nota, "MetricNoteGQS"),
            ]
        )
    largura = CONTENT_WIDTH / len(celulas)
    return Table(
        [celulas],
        colWidths=[largura] * len(celulas),
        style=TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                ("LINEBEFORE", (1, 0), (-1, -1), 4, WHITE),
            ]
        ),
    )


def bloco_codigo(conteudo):
    """Apresenta comandos em bloco escuro, sem incluir valores secretos."""
    texto = Preformatted(conteudo, STYLES["CodeGQS"])
    return Table(
        [[texto]],
        colWidths=[CONTENT_WIDTH],
        style=TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), NAVY),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ]
        ),
    )


def chamada(texto, titulo="LEITURA DOS RESULTADOS"):
    """Destaca interpretacoes e limitacoes sem simular evidencias."""
    celula = paragrafo(f"<b>{titulo}</b><br/>{texto}", "CalloutGQS")
    return Table(
        [[celula]],
        colWidths=[CONTENT_WIDTH],
        style=TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PALE),
                ("LINEBEFORE", (0, 0), (0, -1), 4, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        ),
    )


def desenhar_capa(canvas, documento):
    """Desenha a capa com a paleta e a hierarquia do modelo aprovado."""
    del documento
    canvas.saveState()
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_HEIGHT - 0.42 * cm, PAGE_WIDTH, 0.42 * cm, fill=1, stroke=0)

    x = 2 * cm
    canvas.setFillColor(GOLD)
    canvas.rect(x, PAGE_HEIGHT - 3.15 * cm, 0.16 * cm, 1.05 * cm, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(x + 0.38 * cm, PAGE_HEIGHT - 2.45 * cm, "UNIVERSIDADE TECNOLÓGICA FEDERAL DO PARANÁ")
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 9.5)
    canvas.drawString(x + 0.38 * cm, PAGE_HEIGHT - 2.85 * cm, "Campus Medianeira")

    canvas.setFillColor(TEAL)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(x, PAGE_HEIGHT - 9.2 * cm, "GESTÃO DA QUALIDADE DE SOFTWARE")
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 28)
    canvas.drawString(x, PAGE_HEIGHT - 10.55 * cm, "Projeto Integrador")
    canvas.drawString(x, PAGE_HEIGHT - 11.65 * cm, "Cadastro de Pessoas")
    canvas.setFillColor(GOLD)
    canvas.rect(x, PAGE_HEIGHT - 12.35 * cm, 2.25 * cm, 0.12 * cm, fill=1, stroke=0)
    canvas.setFillColor(TEXT)
    canvas.setFont("Helvetica", 15)
    canvas.drawString(x, PAGE_HEIGHT - 13.45 * cm, "Relatório técnico")
    canvas.setFont("Helvetica", 11.5)
    canvas.drawString(x, PAGE_HEIGHT - 14.15 * cm, "Evolução, qualidade, persistência e evidências")

    panel_y = 5.65 * cm
    canvas.setFillColor(PALE)
    canvas.roundRect(x, panel_y, CONTENT_WIDTH, 2.45 * cm, 4, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(x, panel_y, 0.13 * cm, 2.45 * cm, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(x + 0.45 * cm, panel_y + 1.65 * cm, "ESTUDANTE")
    canvas.setFont("Helvetica", 10)
    canvas.drawString(x + 0.45 * cm, panel_y + 1.15 * cm, "Kauã Gabriel Rech")
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(x + 8.3 * cm, panel_y + 1.65 * cm, "VERSÃO E DATA")
    canvas.setFont("Helvetica", 10)
    canvas.drawString(x + 8.3 * cm, panel_y + 1.15 * cm, "30 de novembro de 2026")
    canvas.setFillColor(TEAL)
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(
        x + 0.45 * cm,
        panel_y + 0.52 * cm,
        "4º PERÍODO — 2º SEMESTRE DE 2026",
    )
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 8.5)
    canvas.drawString(x, 2.7 * cm, "Medianeira, Paraná")
    canvas.restoreState()


def desenhar_cabecalho_rodape(canvas, documento):
    """Aplica faixa, identificacao corrente e numeracao nas paginas internas."""
    canvas.saveState()
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_HEIGHT - 0.3 * cm, PAGE_WIDTH, 0.3 * cm, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(2 * cm, PAGE_HEIGHT - 1.05 * cm, "GQS  /  PROJETO INTEGRADOR")
    canvas.setStrokeColor(MID)
    canvas.setLineWidth(0.7)
    canvas.line(2 * cm, 1.32 * cm, PAGE_WIDTH - 2 * cm, 1.32 * cm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica-Bold", 7.5)
    canvas.drawString(2 * cm, 0.92 * cm, "RELATÓRIO TÉCNICO  •  UTFPR — MEDIANEIRA")
    canvas.drawRightString(PAGE_WIDTH - 2 * cm, 0.92 * cm, f"{canvas.getPageNumber():02d}")
    canvas.restoreState()


def montar_conteudo():
    """Monta o relatorio por paginas, priorizando a leitura e a rastreabilidade."""
    story = [PageBreak()]

    story += cabecalho_secao(
        "01",
        "Apresentação",
        "Objetivo e escopo",
        "Este documento apresenta a evolução verificável do Cadastro de Pessoas, as decisões de organização do código, os resultados de qualidade e a validação da persistência relacional.",
    )
    story += [
        paragrafo("Resumo", "H2GQS"),
        paragrafo(
            "O trabalho consolidou uma aplicação de terminal em Python com orientação a objetos, análise de dados de pessoas e persistência substituível. A implementação integra armazenamento em memória, SQLite e MySQL por meio de um contrato DAO. O relatório separa as atividades recuperadas do histórico e a etapa de integração realizada em 30/11/2026; não atribui datas antigas a mudanças atuais."
        ),
        tabela(
            ["Identificação", "Descrição"],
            [
                ["Projeto", "Cadastro de Pessoas — Projeto Integrador de Gestão da Qualidade de Software"],
                ["Autor", "Kauã Gabriel Rech"],
                ["Branch de integração", "integracao/projeto-final"],
                ["Repositório", "github.com/kauarech/gqs-cadastro-pessoas (privado)"],
                ["Ambiente registrado", "Windows; Python 3.14.7; Docker Engine 29.9.3; Compose 5.7.1"],
            ],
            [4.1 * cm, 12.9 * cm],
        ),
        Spacer(1, 0.25 * cm),
        paragrafo("Objetivos técnicos", "H2GQS"),
        paragrafo(
            "1. Manter as operações de cadastro, consulta, alteração, listagem e análise acessíveis pela interface textual.<br/>"
            "2. Separar modelo, regras, interface e armazenamento para facilitar evolução e testes.<br/>"
            "3. Comprovar qualidade estática, testes automatizados e persistência real após reinício do serviço.<br/>"
            "4. Documentar limites de evidência sem inventar commits, participação de terceiros ou requisitos não testados."
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "02",
        "Desenvolvimento",
        "Evolução do projeto",
        "Os repositórios anteriores foram consultados como fontes de proveniência. A branch de integração preserva a implementação mais recente; não houve substituição por uma versão antiga nem reescrita das datas.",
    )
    story += [
        tabela(
            ["Data", "Marco rastreável", "Commits representativos"],
            [
                ["07/09/2026", "Histórico modular inicial no repositório C:\\GQS\\cadastro; cadastro procedural e primeiras operações.", "399143a · 4256eb7 · e3e7407 · b7c3593 · 640636c · 3a84924 · 34742a5*"],
                ["14/09/2026", "Refatoração da análise de pessoas para reduzir complexidade.", "d26f8bf"],
                ["22/09/2026", "Checklist da análise estática e correções de apontamentos do PyLint.", "052233e · dcb8c28"],
                ["29/09/2026", "Padrões de contribuição e configuração do PyLint.", "4121d4a"],
                ["06/10/2026", "Reorganização, modelo Pessoa, classe de cadastro, separação da interface e integração OO.", "68aef3c · d80a2b8 · 71ec527 · 67d1f7c · 31ab92e"],
                ["30/11/2026", "Recuperação/consolidação, DAOs, testes, Compose, documentação, publicação privada e verificação de persistência.", "d8c9fd3 · aff491d · 05fd1cd · 96a4565"],
            ],
            [2.4 * cm, 8.0 * cm, 6.6 * cm],
        ),
        Spacer(1, 0.28 * cm),
        paragrafo("Estratégia de integração", "H2GQS"),
        paragrafo(
            "Foram comparados os diretórios locais <font name='Courier'>C:\\GQS\\cadastro</font>, <font name='Courier'>atividade_refatoracao</font> e <font name='Courier'>atividade_refatoracao_kaua</font>. O repositório atual continha a linha de trabalho consolidada; os outros foram usados para reconhecer origens e duplicações, sem copiar por cima do estado atual. Foi preservada a branch de backup <font name='Courier'>backup/pre-final-20261130</font>."
        ),
        paragrafo("Leitura do histórico", "H2GQS"),
        paragrafo(
            "Os sete commits de 07/09/2026 pertencem ao repositório externo C:\\GQS\\cadastro e têm autor registrado como kaua. Foram documentados com seus horários e identificadores originais, sem serem incorporados ao grafo atual. O asterisco identifica a versão alternativa na branch backup-antes-correcao. Os demais marcos são commits do histórico atual; nenhum foi retrodatado."
        ),
        chamada(
            "Fonte do quadro: histórico Git local em formato ISO e arquivo docs/evidencias/historico_repositorios.txt. A linha do tempo destaca marcos, não substitui a inspeção integral do log.",
            "RASTREABILIDADE",
        ),
        paragrafo(
            "Colaboração integrada em 30/11/2026: Sofia Emanuelli Perotti Schweigert (GitHub <font name='Courier'>SofiaSchweigert</font>) contribuiu com o commit <font name='Courier'>f396451</font>, posteriormente integrado pelo merge <font name='Courier'>2b6dd0c93854ba927f6f8b0f1cd3da488838294b</font> após revisão aprovada no <link href='https://github.com/kauarech/gqs-cadastro-pessoas/pull/1' color='#2B7377'>Pull Request #1</link>. As datas e autorias são as registradas pelo GitHub.",
            "SmallGQS",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "03",
        "Arquitetura",
        "Responsabilidades e funcionalidades",
        "A organização separa o fluxo de interação da lógica do cadastro e do armazenamento. O mesmo serviço pode ser exercitado sem banco, com SQLite temporário ou com MySQL.",
    )
    story += [
        tabela(
            ["Módulo / componente", "Responsabilidade observada"],
            [
                ["src/app.py", "Exibe menu, recebe entradas, trata ValueError e escolhe o backend pela variável CADASTRO_PERSISTENCIA."],
                ["src/pessoa.py", "Modelo Pessoa; valida nome e idade, mantém e atualiza os dados e reconstrói objetos a partir de linhas."],
                ["src/cadastro_pessoas.py", "Serviço de cadastro; delega operações ao DAO ou usa coleção local quando não há DAO."],
                ["src/analise.py", "Classifica faixa etária, situação do e-mail, provedor conhecido e condição de contato."],
                ["src/pessoa_dao.py", "Contrato comum de cadastro, consulta, alteração e listagem."],
                ["src/sqlite_dao.py / src/mysql_dao.py", "Implementações persistentes com consultas parametrizadas."],
                ["src/cadastro_legado.py", "Versão histórica baseada em listas; fora do fluxo ativo e fora da lista de módulos PyLint ativos."],
            ],
            [4.4 * cm, 12.6 * cm],
        ),
        Spacer(1, 0.2 * cm),
        paragrafo("Rastreabilidade funcional", "H2GQS"),
        tabela(
            ["Requisito", "Comportamento", "Verificação registrada"],
            [
                ["Cadastrar / consultar", "Cria Pessoa e permite busca por nome sem distinção entre maiúsculas/minúsculas no serviço de persistência.", "test_cadastro_pessoas; teste DAO MySQL"],
                ["Alterar / listar", "Atualiza atributos e devolve conjunto ordenado pelo DAO; pessoa inexistente retorna resultado negativo.", "test_cadastro_pessoas; test_sqlite_dao; teste DAO MySQL"],
                ["Analisar", "Produz faixa, situação de e-mail, provedor e condição de contato.", "test_analise.py; fluxo interativo MySQL"],
                ["Entradas inválidas", "Menu rejeita opção não mapeada; modelo rejeita nome vazio e idade fora de 0–150 ou não inteira.", "test_app.py; test_pessoa.py"],
                ["Encerrar", "Opção 6 encerra o laço e imprime confirmação.", "test_app.py e execução documentada"],
            ],
            [3.0 * cm, 8.9 * cm, 5.1 * cm],
        ),
        Spacer(1, 0.18 * cm),
        chamada(
            "A idade é validada pelo modelo. A análise de e-mail é deliberadamente simples: presença de @ é tratada como utilizável, não como validação sintática completa segundo um padrão de correio eletrônico.",
            "LIMITE FUNCIONAL",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "04",
        "Verificação",
        "Testes automatizados",
        "A suíte contém testes unitários, de interface, de persistência SQLite e testes de integração MySQL explicitamente opt-in para evitar dependência obrigatória de serviço externo no uso cotidiano.",
    )
    story += [
        metricas_cartoes(
            [
                ("PyTest padrão", "36", "aprovados"),
                ("Integração MySQL", "3", "ignorados por padrão"),
                ("Total coletado", "39", "casos identificados"),
            ]
        ),
        Spacer(1, 0.25 * cm),
        tabela(
            ["Arquivo", "Casos", "Escopo exercitado"],
            [
                [paragrafo("tests/test_analise.py", "FileGQS"), "18", "5 limites de faixa etária; e-mail ausente/inválido/utilizável; provedores; quatro condições de contato; resultado integrado."],
                [paragrafo("tests/test_app.py", "FileGQS"), "2", "Cadastro/listagem/saída e tratamento de opção e idade inválidas."],
                [paragrafo("tests/test_cadastro_pessoas.py", "FileGQS"), "6", "Cadastro, busca, alteração, inexistência, cópia ao listar e dado inválido."],
                [paragrafo("tests/test_pessoa.py", "FileGQS"), "8", "Construção válida, quatro dados inválidos, idades limite 0 e 150 e nome apenas com espaços; inclui três casos da colaboração."],
                [paragrafo("tests/test_sqlite_dao.py", "FileGQS"), "2", "Recuperação após nova instância e alteração persistente."],
                [paragrafo("tests/test_mysql_dao_integration.py", "FileGQS"), "3", "CRUD/consulta sem distinção de caixa; recuperação após reinício; limpeza do registro sintético."],
            ],
            [5.8 * cm, 1.4 * cm, 9.8 * cm],
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Interpretação do resultado padrão", "H2GQS"),
        paragrafo(
            "A execução local após a integração do PR #1 coletou 39 casos: 36 passaram e 3 foram ignorados pelo marcador opt-in da integração MySQL. Portanto, os ignorados não são falhas nem aprovações de banco; a comprovação do MySQL vem da execução separada contra o serviço real."
        ),
        chamada(
            "Saída local observada em 30/11/2026: 36 passed, 3 skipped em 0,16 s (39 coletados). Comando: python -m pytest.",
            "EVIDÊNCIA DE EXECUÇÃO",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "05",
        "Qualidade",
        "Análise estática e complexidade",
        "As ferramentas foram executadas sobre os módulos ativos e sobre a árvore indicada pelo comando RADON. Os resultados são apresentados com o escopo correspondente para não misturar o código legado com a aplicação ativa.",
    )
    story += [
        metricas_cartoes(
            [
                ("PyLint final", "10,00/10", "módulos ativos"),
                ("RADON médio", "A (2,32)", "2,315789"),
                ("Pré-commit", "6/6", "hooks aprovados"),
            ]
        ),
        Spacer(1, 0.25 * cm),
        tabela(
            ["Verificação", "Comando / escopo", "Resultado observado"],
            [
                ["PyLint inicial — src inteiro", "Baseline histórica incluindo cadastro_legado.py.", "8.44/10; resultado inicial registrado, distinto da análise restrita aos módulos ativos."],
                ["PyLint inicial — ativos", "Seleção ativa; antes das correções.", "9.77/10; apontamentos C0304 de newline final em três módulos."],
                ["PyLint final", "app, análise, cadastro, modelo e DAOs; .pylintrc preservado.", "10,00/10."],
                ["PyLint atual — src inteiro", "Reexecução com --ignore-patterns=^$ para incluir o legado.", "9.35/10; valor histórico de 8.44/10 não reproduzido na árvore atual."],
                ["RADON CC", "radon cc src -a -s", "57 blocos; média 2,315789; classe média A."],
                ["RADON MI", "radon mi src -s", "Executado; evidência textual anterior não preserva os valores por módulo."],
                ["pre-commit", "pre-commit run --all-files", "trailing whitespace, EOF, YAML, tamanho, PyLint e PyTest passaram."],
            ],
            [3.2 * cm, 6.4 * cm, 7.4 * cm],
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Leitura crítica", "H2GQS"),
        paragrafo(
            "Os resultados não são comparáveis sem considerar o escopo. A nota histórica 8.44/10 corresponde ao escaneamento inicial de <font name='Courier'>src</font> com o legado; a saída original não está preservada. As notas 9.77/10 e 10,00/10 referem-se aos módulos ativos, pois <font name='Courier'>.pylintrc</font> exclui <font name='Courier'>cadastro_legado.py</font>. Na reexecução atual incluindo esse arquivo, o resultado foi 9.35/10, com apontamentos no legado e duplicação. RADON cobre <font name='Courier'>src</font>: 57 blocos, média A; <font name='Courier'>main</font> marcou B (6), e houve pontos B (7) no legado e em <font name='Courier'>Pessoa.__init__</font>."
        ),
        bloco_codigo(
            "python -m pylint `\n"
            "  src/app.py `\n"
            "  src/analise.py `\n"
            "  src/cadastro_pessoas.py `\n"
            "  src/pessoa.py `\n"
            "  src/pessoa_dao.py `\n"
            "  src/sqlite_dao.py `\n"
            "  src/mysql_dao.py `\n"
            "  --rcfile=.pylintrc\n"
            "radon cc src -a -s\n"
            "radon mi src -s\n"
            "pre-commit run --all-files"
        ),
        Spacer(1, 0.18 * cm),
        paragrafo(
            "A evidência arquivada contém o valor numérico do RADON CC e a aprovação dos hooks. O resultado detalhado do Maintainability Index por arquivo não foi preservado; por isso não é quantificado aqui.",
            "SmallGQS",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "06",
        "Persistência",
        "DAO, SQL e dados",
        "A interface PessoaDAO permite alternar a implementação de persistência sem reescrever as operações de negócio. O MySQL e o SQLite usam valores parametrizados, e a conversão de registros relacionais é centralizada no modelo.",
    )
    story += [
        tabela(
            ["Camada", "Decisão de implementação"],
            [
                ["Contrato", "PessoaDAO define cadastrar, consultar, alterar e listar."],
                ["SQLite", "Banco local, tabela criada se ausente e parâmetros ?; utilizado em testes isolados com arquivo temporário."],
                ["MySQL", "MySQL Connector/Python, parâmetros %s, transações explícitas em cadastro/alteração e leitura por id/nome."],
                ["Modelo relacional", "Tabela pessoas: id autoincremental, nome, idade e e-mail obrigatórios; InnoDB e UTF-8."],
                ["Seleção", "CADASTRO_PERSISTENCIA escolhe memória (padrão), sqlite ou mysql."],
            ],
            [3.4 * cm, 13.6 * cm],
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Exemplo do padrão parametrizado", "H2GQS"),
        bloco_codigo(
            "cursor.execute(\n"
            '    "UPDATE pessoas SET nome = %s, idade = %s, email = %s "\n'
            '    "WHERE id = %s",\n'
            "    (pessoa.nome, pessoa.idade, pessoa.email, pessoa_id),\n"
            ")"
        ),
        Spacer(1, 0.2 * cm),
        paragrafo("Configuração e segurança operacional", "H2GQS"),
        paragrafo(
            "O Compose exige <font name='Courier'>MYSQL_PASSWORD</font> e <font name='Courier'>MYSQL_ROOT_PASSWORD</font>; o arquivo <font name='Courier'>.env.example</font> contém marcadores, não credenciais reais. O <font name='Courier'>.env</font> local está ignorado pelo Git. As credenciais de desenvolvimento foram geradas localmente e rotacionadas; este relatório deliberadamente não registra valores."
        ),
        chamada(
            "A persistência é demonstrada por consulta do registro depois de reiniciar somente o container. O volume nomeado continuou montado; não foi executado down -v nem removido qualquer volume.",
            "PRESERVAÇÃO DOS DADOS",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "07",
        "Infraestrutura",
        "Docker Compose e MySQL real",
        "A validação completa do serviço tornou-se possível após a atualização manual do WSL 3.0.5.0 e o reinício do computador realizados pelo estudante. Nenhuma proteção do Windows foi desativada nesta etapa.",
    )
    story += [
        metricas_cartoes(
            [
                ("Docker Engine", "29.9.3", "ativo"),
                ("Compose", "5.7.1", "configuração válida"),
                ("MySQL", "8.4.13", "porta 3306"),
            ]
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Sequência validada", "H2GQS"),
        tabela(
            ["Etapa", "Observação registrada"],
            [
                ["Inventário anterior", "Antes do primeiro compose up, o diagnóstico não encontrou containers nem volumes Docker preexistentes."],
                ["Inicialização", "docker compose up -d criou o serviço MySQL, rede do projeto e volume nomeado."],
                ["Esquema", "infra/init.sql criou a tabela pessoas; logs registraram banco e serviço prontos para conexões."],
                ["Conexão da aplicação", "MySQLPessoaDAO conectou pela configuração local e completou operações no banco real."],
                ["Reinício", "docker compose restart mysql reiniciou o container sem excluir o volume."],
                ["Estado atual observado", "Container atividade_refatoracao_kaua-mysql-1 em execução; volume mantido."],
            ],
            [3.3 * cm, 13.7 * cm],
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Comandos reproduzíveis", "H2GQS"),
        bloco_codigo(
            "Copy-Item .env.example .env\n"
            "# Preencha localmente as duas senhas obrigatórias.\n"
            "docker compose config --quiet\n"
            "docker compose up -d\n"
            "docker compose ps\n"
            "docker compose logs --tail 30 mysql"
        ),
        Spacer(1, 0.18 * cm),
        chamada(
            "Para não expor segredos, a evidência registra apenas nomes dos serviços, versões, porta, estado, montagem do volume e resultado. Não execute docker compose config sem --quiet em uma sessão compartilhada: o comando pode imprimir variáveis interpoladas.",
            "CUIDADO COM SEGREDOS",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "08",
        "Resultados",
        "Integração e persistência",
        "A integração foi exercitada pelo DAO real e pela interface de terminal apontando para MySQL. Os registros usados nos testes eram sintéticos e foram removidos por identificador após a verificação.",
    )
    story += [
        tabela(
            ["Operação", "Resultado observado"],
            [
                ["Cadastrar", "Inserção de pessoa e retorno de identificador persistente."],
                ["Consultar", "Busca pelo DAO; a consulta case-insensitive encontrou o nome com caixa diferente."],
                ["Alterar", "Nome, idade e e-mail atualizados; consulta subsequente encontrou os novos valores."],
                ["Listar", "Registro incluído na lista ordenada."],
                ["Inexistente", "Busca de pessoa ausente retornou None."],
                ["Analisar e sair", "Execução interativa exibiu faixa etária, e-mail, provedor, condição de contato e encerrou pela opção 6."],
                ["Persistência", "Após reiniciar o serviço, a pessoa alterada foi consultada novamente no banco."],
            ],
            [3.2 * cm, 13.8 * cm],
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Revalidação durante a revisão do relatório", "H2GQS"),
        paragrafo(
            "A execução independente repetiu o teste de CRUD MySQL (1 passou). Uma tentativa imediatamente após reiniciar o container encontrou uma falha transitória de conexão (erro 2013) enquanto o servidor ainda inicializava. Depois de confirmar o estado pronto, a recuperação do registro e a limpeza passaram (2 passaram). O container permaneceu running. Esse resultado recomenda aguardar a prontidão do MySQL antes de iniciar testes pós-reinício."
        ),
        chamada(
            "A falha transitória não foi ocultada nem contada como aprovação. O ciclo comprovado é: CRUD aprovado; container reiniciado; prontidão observada; recuperação e limpeza aprovadas. Não houve alteração funcional no código nesta revisão.",
            "TRANSPARÊNCIA DO TESTE",
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Fontes de evidência", "H2GQS"),
        tabela(
            ["Legenda", "Arquivo / conteúdo real"],
            [
                ["E-01", "docs/evidencias/mysql_integracao.txt — CRUD, restart, consulta e limpeza de dados sintéticos."],
                ["E-02", "docs/evidencias/docker_diagnostico.txt — versões, estado do Engine, serviço, porta e volume."],
                ["E-03", "docs/evidencias/resultados_validacao.txt — PyTest, PyLint, RADON e hooks."],
                ["E-04", "docs/evidencias/colaboracao_github.txt — autoria, revisão, aprovação, PR e merge."],
            ],
            [2.0 * cm, 15.0 * cm],
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "09",
        "Histórico",
        "Evidência semanal e limites",
        "O histórico foi auditado sem alterar autorias ou datas. A tabela abaixo mostra semanas ISO comprovadas por commits próprios no histórico consultado, não a numeração oficial das semanas letivas.",
    )
    story += [
        tabela(
            ["Semana ISO", "Data observada", "Commits próprios representativos"],
            [
                ["37", "07/09/2026", "Externo: C:\\GQS\\cadastro; 399143a, 4256eb7, e3e7407, b7c3593, 640636c, 3a84924; backup: 34742a5"],
                ["38", "14/09/2026", "d26f8bf"],
                ["39", "22/09/2026", "052233e · dcb8c28"],
                ["40", "29/09/2026", "4121d4a"],
                ["41", "06/10/2026", "68aef3c · d80a2b8 · 71ec527 · 67d1f7c · a670ed3 · 31ab92e"],
                ["49", "30/11/2026", "1ff3e14 · 9752eca · 2735376 · df590d8 · 1ade895 · d8c9fd3 · 96a4565"],
            ],
            [2.5 * cm, 3.1 * cm, 11.4 * cm],
        ),
        Spacer(1, 0.24 * cm),
        paragrafo("Como interpretar as lacunas", "H2GQS"),
        paragrafo(
            "O requisito acadêmico informado exige um commit próprio em cada uma das 17 semanas letivas. A consulta ao repositório externo C:\\GQS\\cadastro acrescenta evidência na semana ISO 37 (autor registrado: kaua), mas esses hashes não pertencem ao histórico alcançável da branch atual. O calendário oficial e a correspondência entre semana letiva e semana ISO não foram localizados; portanto, não é possível nomear a lista oficial de semanas faltantes."
        ),
        paragrafo(
            "O histórico analisado não mostra commits do projeto nas semanas ISO 42 a 48 (13/10 a 24/11/2026). Essa é uma lacuna observável no calendário, não uma afirmação de que cada uma corresponda a uma semana letiva específica. Alterações atuais foram registradas em 30/11/2026, sem retrodatação."
        ),
        chamada(
            "A quantidade de commits não substitui a distribuição semanal exigida. O estudante relatou que algumas atividades não foram realizadas; os registros não tentam preencher artificialmente essas semanas.",
            "LIMITAÇÃO ACADÊMICA",
        ),
        Spacer(1, 0.18 * cm),
        paragrafo(
            "Fonte: docs/evidencias/historico_17_semanas.txt e log Git preservado. A tabela apresenta apenas datas verificadas.",
            "SmallGQS",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "10",
        "Colaboração e publicação",
        "GitHub, segurança e participação",
        "O projeto foi publicado no GitHub com a autorização concedida anteriormente. A visibilidade foi mantida privada para não tornar público o endereço de e-mail pessoal preservado nos metadados históricos.",
    )
    story += [
        tabela(
            ["Item", "Estado comprovado"],
            [
                ["Repositório", "kauarech/gqs-cadastro-pessoas, privado."],
                ["Branch padrão", "integracao/projeto-final."],
                ["Branches enviadas", "analise-estatica; backup/pre-final-20261130; colaboracao/testes-adicionais; integracao/projeto-final; master; refactor/orientacao-objetos."],
                ["Histórico", "Preservado; sem force push ou reescrita de datas/autoria."],
                ["Auditoria", "Verificação registrada de blobs alcançáveis e padrões de credenciais; .env ignorado e não versionado."],
                ["Acesso público", "Não configurado; URL exige autenticação enquanto o repositório permanecer privado."],
            ],
            [3.5 * cm, 13.5 * cm],
        ),
        Spacer(1, 0.24 * cm),
        paragrafo("Colaboração realizada e integrada", "H2GQS"),
        paragrafo(
            "O repositório permaneceu privado e a colaboração ocorreu por branch compartilhada, sem fork. Sofia Emanuelli Perotti Schweigert (GitHub <font name='Courier'>SofiaSchweigert</font>) contribuiu com três novos casos automatizados em <font name='Courier'>tests/test_pessoa.py</font>: aceitação das idades limite 0 e 150 e rejeição de nome composto apenas por espaços. O commit <font name='Courier'>f3964511d921727db14a6537d746198a08dde991</font> aparece com a autoria GitHub da colaboradora."
        ),
        tabela(
            ["Etapa", "Evidência verificada"],
            [
                ["Fluxo e branch", "Branch compartilhada colaboracao/testes-adicionais; nenhum fork."],
                ["Autoria", "SofiaSchweigert; commit f396451."],
                ["Pull Request e revisão", "PR #1 aprovado por kauarech (proprietário) às 21:03:12Z."],
                ["Integração", "Merge 2b6dd0c às 21:03:24Z em integracao/projeto-final."],
            ],
            [5.0 * cm, 12.0 * cm],
        ),
        Spacer(1, 0.2 * cm),
        chamada(
            "A autoria e as datas foram conferidas no GitHub. O revisor registrado é o proprietário do repositório; nenhum check automatizado foi reportado pelo GitHub. A aprovação de revisão e a validação local são evidências distintas.",
            "RASTREABILIDADE DA REVISÃO",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "11",
        "Limitações e próximos passos",
        "Pendências e avaliação final",
        "Os resultados de implementação e teste são concretos. Permanecem itens acadêmicos e operacionais que dependem do calendário oficial e da confirmação de requisitos adicionais.",
    )
    story += [
        tabela(
            ["Requisito / aspecto", "Situação", "Ação restante"],
            [
                ["Cadastro, consulta, alteração, listagem, análise e saída", "Validado", "Nenhuma pendência técnica identificada na execução documentada."],
                ["Testes, PyLint, RADON e pre-commit", "Validado; 36 aprovados e 3 ignorados (39 coletados)", "Manter execuções em futuras alterações."],
                ["MySQL/Compose e persistência após restart", "Validado com espera de prontidão", "Aguardar o servidor responder antes de executar a suíte pós-reinício."],
                ["17 semanas letivas", "Parcial / evidência limitada", "Comparar as semanas ISO documentadas com o calendário oficial e conversar com o professor sobre lacunas."],
                ["Colaboração com estudante", "Concluída via branch compartilhada; PR #1 aprovado e integrado", "Nenhuma pendência de colaboração identificada."],
                ["Replicação MySQL", "Não configurada nem comprovada", "Confirmar se é requisito do enunciado final; se aplicável, implementar em ambiente apropriado."],
                ["Enunciado oficial em arquivo", "Não localizado no projeto", "Anexar/consultar o documento oficial para confrontar a matriz de requisitos."],
            ],
            [4.3 * cm, 3.3 * cm, 9.4 * cm],
        ),
        Spacer(1, 0.24 * cm),
        paragrafo("Conclusão", "H2GQS"),
        paragrafo(
            "O sistema foi consolidado com responsabilidades separadas, persistência substituível, colaboração real aprovada e verificações reproduzíveis. Foram observados 36 testes padrão aprovados e 3 testes de integração ignorados, 10,00/10 no PyLint dos módulos ativos, complexidade média A no RADON e aprovação dos hooks pre-commit. A integração MySQL real cobriu operações CRUD, análise pela interface e recuperação do registro após reinício do serviço."
        ),
        chamada(
            "A colaboração foi concluída e integrada. Permanecem sem resolução documental a comprovação das 17 semanas letivas, a aplicabilidade da replicação e o confronto integral com o enunciado oficial.",
            "DECLARAÇÃO DE CONCLUSÃO",
        ),
        PageBreak(),
    ]

    story += cabecalho_secao(
        "12",
        "Reprodução",
        "Procedimentos e fontes",
        "Os comandos abaixo reproduzem a configuração, os testes locais e as verificações de qualidade. O PowerShell define as variáveis sem imprimir seus valores; a senha é lida do arquivo local e nunca deve ser copiada para o relatório, Git ou capturas compartilhadas.",
    )
    story += [
        paragrafo("Preparar e iniciar a aplicação", "H2GQS"),
        bloco_codigo(
            "python -m pip install -r requirements.txt\n"
            "Copy-Item .env.example .env\n"
            "# Configure MYSQL_PASSWORD e MYSQL_ROOT_PASSWORD localmente.\n"
            "docker compose config --quiet\n"
            "docker compose up -d\n"
            "python -m pytest -q"
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Executar a interface com MySQL", "H2GQS"),
        bloco_codigo(
            "Get-Content .env | ForEach-Object {\n"
            "    if ($_ -match '^([^#=]+)=(.*)$') {\n"
            "        $name = $matches[1].Trim()\n"
            "        $value = $matches[2].Trim()\n"
            "        Set-Item -Path ('Env:' + $name) -Value $value\n"
            "    }\n"
            "}\n"
            "$env:CADASTRO_PERSISTENCIA = 'mysql'\n"
            "Set-Location src\n"
            "python app.py"
        ),
        Spacer(1, 0.22 * cm),
        paragrafo("Arquivos-fonte das evidências", "H2GQS"),
        tabela(
            ["Fonte", "Conteúdo"],
            [
                ["README.md / CONTRIBUTING.md", "Instalação, execução, ferramentas, convenções e fluxo de contribuição."],
                ["docs/diario_desenvolvimento.md", "Registro de atividades recuperadas e implementação atual, com roteiro de reprodução."],
                ["docs/evidencias/resultados_validacao.txt", "Resultados registrados de PyTest, PyLint, RADON, aplicação e hooks."],
                ["docs/evidencias/mysql_integracao.txt", "Operações DAO, reinício, recuperação e limpeza de dados de teste."],
                ["docs/evidencias/historico_17_semanas.txt", "Semanas ISO com commits comprovados e limite do calendário disponível."],
                ["docs/evidencias/historico_repositorios.txt", "Hashes, datas, autorias e branches dos históricos locais consultados."],
                ["docs/evidencias/publicacao_github.txt", "Visibilidade, branch padrão, branches publicadas e auditoria registrada."],
                ["docs/evidencias/colaboracao_github.txt", "Autoria, aprovação, Pull Request, merge e validação local da colaboração."],
            ],
            [6.2 * cm, 10.8 * cm],
        ),
        Spacer(1, 0.2 * cm),
        paragrafo(
            "Não foram localizadas capturas visuais reais nos arquivos de evidência. O relatório não inclui imagens fabricadas; os resultados são sustentados pelos registros textuais citados.",
            "SmallGQS",
        ),
    ]
    return story


def gerar():
    """Gera o PDF final com capa, cabecalhos e rodapes padronizados."""
    documento = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=1.72 * cm,
        bottomMargin=1.72 * cm,
        title="Relatório Técnico — Projeto Integrador GQS",
        author="Kauã Gabriel Rech",
        subject="Cadastro de Pessoas: evolução, qualidade e persistência",
        pageCompression=1,
    )
    documento.build(
        montar_conteudo(),
        onFirstPage=desenhar_capa,
        onLaterPages=desenhar_cabecalho_rodape,
    )
    print(OUTPUT)


if __name__ == "__main__":
    gerar()
