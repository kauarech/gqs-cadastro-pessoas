"""Gera o relatorio tecnico final em PDF."""

from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Relatorio_Tecnico_GQS.pdf"


def gerar():
    """Cria o PDF com base nos resultados reais da implementacao."""
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="Relatorio Tecnico - Projeto Integrador GQS",
        author="Kaua Gabriel Rech",
    )
    styles = getSampleStyleSheet()
    story = [
        Paragraph("Relatorio Tecnico - Projeto Integrador GQS", styles["Title"]),
        Spacer(1, 0.5 * cm),
        Paragraph("Estudante: Kaua Gabriel Rech", styles["Normal"]),
        Paragraph("Data: 30/11/2026", styles["Normal"]),
        Paragraph("Projeto: Cadastro de Pessoas", styles["Normal"]),
        PageBreak(),
        Paragraph("1. Evolucao do projeto", styles["Heading1"]),
        Paragraph(
            "O projeto foi recuperado e consolidado a partir da versao orientada "
            "a objetos. Foram preservados os historicos originais e a branch "
            "integracao/projeto-final.",
            styles["Normal"],
        ),
        Paragraph("2. Arquitetura", styles["Heading1"]),
        Paragraph(
            "A interface esta separada do modelo Pessoa, das regras de cadastro "
            "e da persistencia. O contrato PessoaDAO e implementado pelos DAOs "
            "SQLite e MySQL.",
            styles["Normal"],
        ),
        Paragraph("3. Resultados de qualidade", styles["Heading1"]),
        Paragraph("PyTest: 33 testes aprovados.", styles["Normal"]),
        Paragraph("PyLint dos modulos ativos: 10.00/10.", styles["Normal"]),
        Paragraph(
            "RADON: complexidade media A (2.303571); o bloco main permanece B "
            "por concentrar o controle do menu.",
            styles["Normal"],
        ),
        Paragraph("pre-commit: todos os hooks aplicaveis passaram.", styles["Normal"]),
        Paragraph("4. Persistencia", styles["Heading1"]),
        Paragraph(
            "SQLite foi validado por testes de cadastro, alteracao e recuperacao "
            "em banco temporario. O MySQL foi implementado por DAO parametrizado "
            "e Compose.",
            styles["Normal"],
        ),
        Paragraph("5. Docker", styles["Heading1"]),
        Paragraph(
            "Docker Desktop 4.100.1, Docker CLI 29.9.3 e Compose v5.7.1 foram "
            "instalados. VMP e WSL foram habilitados e o hipervisor foi detectado.",
            styles["Normal"],
        ),
        Paragraph(
            "docker compose config passou. O processador exposto ao Windows "
            "reporta VMMonitorModeExtensions e SecondLevelAddressTranslation "
            "indisponiveis; o Docker registra supportsVirtualization=false e a "
            "pipe dockerDesktopLinuxEngine retorna HTTP 500. O container MySQL "
            "e a persistencia apos reinicio nao possuem evidencia real.",
            styles["Normal"],
        ),
        Paragraph("6. Historico e limites", styles["Heading1"]),
        Paragraph(
            "Nao foram criados commits retroativos. O historico contem evidencias "
            "proprias nas semanas ISO 38, 39, 40, 41 e 49. Sem o calendario oficial "
            "das 17 semanas, nao e possivel confirmar o mapeamento completo.",
            styles["Normal"],
        ),
        Paragraph("7. Colaboracao", styles["Heading1"]),
        Paragraph(
            "Nao existe evidencias reais de fork, branch, commit, Pull Request "
            "e revisao com outro estudante neste historico. O fluxo foi preparado "
            "e deve ser executado por participantes reais.",
            styles["Normal"],
        ),
        Paragraph("8. Publicacao", styles["Heading1"]),
        Paragraph(
            "O usuario autorizou a publicacao. A auditoria nao encontrou "
            "credenciais em 59 blobs historicos, mas os metadados preservados "
            "incluem o e-mail pessoal do autor. Para evitar exposicao publica, "
            "o repositorio https://github.com/kauarech/gqs-cadastro-pessoas foi "
            "criado como privado. Todas as cinco branches locais foram enviadas "
            "e integracao/projeto-final foi definida como padrao.",
            styles["Normal"],
        ),
        Paragraph("9. Reproducao", styles["Heading1"]),
        Paragraph(
            "Instale dependencias, execute PyTest, PyLint, RADON e pre-commit "
            "conforme README.md. Execute python app.py a partir do diretorio src.",
            styles["Normal"],
        ),
    ]
    doc.build(story)
    print(OUTPUT)


if __name__ == "__main__":
    gerar()
