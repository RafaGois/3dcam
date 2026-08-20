#!/usr/bin/env python3
"""Gera o relatório de aula prática em formato próximo à ABNT NBR 14724."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


def set_run_font(run, name="Times New Roman", size=12, bold=False, italic=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)


def add_paragraph(
    doc,
    text,
    *,
    size=12,
    bold=False,
    italic=False,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before=0,
    space_after=0,
    first_line=0,
    line_spacing=1.5,
    uppercase=False,
):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if first_line:
        pf.first_line_indent = Cm(first_line)
    content = text.upper() if uppercase else text
    run = p.add_run(content)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def add_mixed_paragraph(doc, parts, *, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line=1.25, space_after=0, space_before=0):
    """parts: list of (text, bold, italic) tuples."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.5
    if first_line:
        pf.first_line_indent = Cm(first_line)
    for text, bold, italic in parts:
        run = p.add_run(text)
        set_run_font(run, bold=bold, italic=italic)
    return p


def add_page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break()  # page break via lastRun
    # Use proper page break
    p._element.getparent().remove(p._element)
    doc.add_page_break()


def set_run_page_break(paragraph):
    run = paragraph.add_run()
    br = OxmlElement("w:br")
    br.set(qn("w:type"), "page")
    run._element.append(br)


def prevent_widow(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    widow = OxmlElement("w:widowControl")
    widow.set(qn("w:val"), "true")
    pPr.append(widow)


def add_toc_line(doc, title, page):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.5
    tab_stops = pf.tab_stops
    tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    run = p.add_run(f"{title}\t{page}")
    set_run_font(run, size=12, bold=False)
    return p


def add_code_line(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0
    pf.left_indent = Cm(1.25)
    run = p.add_run(text)
    set_run_font(run, name="Courier New", size=11)
    return p


def main():
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(3.0)
    section.bottom_margin = Cm(2.0)

    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    style.paragraph_format.line_spacing = 1.5

    # ---------- CAPA ----------
    add_paragraph(
        doc,
        "UNOPAR – UNIVERSIDADE NORTE DO PARANÁ",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=0,
    )
    add_paragraph(
        doc,
        "ENGENHARIA DE SOFTWARE",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=0,
    )

    for _ in range(8):
        add_paragraph(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0)

    add_paragraph(
        doc,
        "Rafael Fontana Becker Gois",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=24,
    )
    add_paragraph(
        doc,
        "RELATÓRIO DE AULA PRÁTICA DE INFRAESTRUTURA ÁGIL",
        bold=True,
        size=14,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=12,
    )
    add_paragraph(
        doc,
        "Monitoramento de processo de pipeline de entrega utilizando o GIT",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=0,
    )

    for _ in range(10):
        add_paragraph(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0)

    add_paragraph(doc, "Fraiburgo – SC", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "2026", align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.add_page_break()

    # ---------- FOLHA DE ROSTO ----------
    add_paragraph(
        doc,
        "Rafael Fontana Becker Gois",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=36,
    )
    add_paragraph(
        doc,
        "RELATÓRIO DE AULA PRÁTICA DE INFRAESTRUTURA ÁGIL",
        bold=True,
        size=14,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=12,
    )
    add_paragraph(
        doc,
        "Monitoramento de processo de pipeline de entrega utilizando o GIT",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=48,
    )

    nota = (
        "Relatório de aula prática apresentado à disciplina de Infraestrutura Ágil, "
        "do curso de Engenharia de Software da Universidade Norte do Paraná (UNOPAR), "
        "como requisito parcial para a obtenção de nota avaliativa."
    )
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.left_indent = Cm(8.0)
    pf.line_spacing = 1.5
    pf.space_after = Pt(0)
    run = p.add_run(nota)
    set_run_font(run, size=12)

    for _ in range(10):
        add_paragraph(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0)

    add_paragraph(doc, "Fraiburgo – SC", align=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "2026", align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.add_page_break()

    # ---------- SUMÁRIO ----------
    add_paragraph(
        doc,
        "SUMÁRIO",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=24,
    )
    add_toc_line(doc, "1 INTRODUÇÃO", "3")
    add_toc_line(doc, "2 DESENVOLVIMENTO", "3")
    add_toc_line(doc, "2.1 Instalação e configuração do ambiente", "3")
    add_toc_line(doc, "2.2 Estrutura do arquivo .gitlab-ci.yml", "4")
    add_toc_line(doc, "2.3 Execução e monitoramento do pipeline", "5")
    add_toc_line(doc, "3 RESULTADOS", "5")
    add_toc_line(doc, "4 CONCLUSÃO", "5")
    add_toc_line(doc, "REFERÊNCIAS", "6")

    doc.add_page_break()

    # ---------- 1 INTRODUÇÃO ----------
    add_paragraph(
        doc,
        "1 INTRODUÇÃO",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=0,
        space_after=12,
    )

    add_paragraph(
        doc,
        "Nesta aula prática da disciplina de Infraestrutura Ágil, a atividade consistiu em simular o monitoramento de um pipeline de entrega utilizando o GIT. O exercício teve como foco a Integração Contínua (CI), que automatiza a construção, os testes e a validação da aplicação sempre que uma alteração é enviada ao repositório.",
        first_line=1.25,
        space_after=12,
    )
    add_paragraph(
        doc,
        "O GIT é o sistema de controle de versão usado na atividade. É um software distribuído, usado principalmente no desenvolvimento de software, embora também sirva para registrar o histórico de outros tipos de arquivo. Como a licença é freeware, a instalação e o uso na prática não exigiram custo.",
        first_line=1.25,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Na Infraestrutura Ágil, a Integração Contínua começa no envio do código. Depois do ", False, False),
            ("push", False, True),
            (", o pipeline inicia sozinho e executa as etapas configuradas para checar se a aplicação continua funcionando. Assim, a validação deixa de depender apenas de conferência manual e passa a ocorrer a cada ", False, False),
            ("commit", False, True),
            (".", False, False),
        ],
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Este relatório descreve a configuração do ambiente, a montagem do arquivo ", False, False),
            (".gitlab-ci.yml", False, True),
            (", o acompanhamento do pipeline no GitLab CI/CD e os resultados observados na simulação.", False, False),
        ],
        space_after=18,
    )

    # ---------- 2 DESENVOLVIMENTO ----------
    add_paragraph(
        doc,
        "2 DESENVOLVIMENTO",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_paragraph(
        doc,
        "Os procedimentos seguiram o roteiro da disciplina. A seguir, apresento os recursos utilizados, a configuração do ambiente e as etapas de execução do pipeline.",
        first_line=1.25,
        space_after=12,
    )

    add_paragraph(
        doc,
        "2.1 Instalação e configuração do ambiente",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_paragraph(
        doc,
        "Para a atividade, utilizei um computador com o GIT instalado a partir do site oficial (git-scm.com), uma conta no GitLab, onde o repositório ficou hospedado e o pipeline foi executado, e uma conta no Docker Hub, usada para buscar e registrar as imagens de contêiner da aplicação.",
        first_line=1.25,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("O material de apoio veio no pacote ", False, False),
            ("devops-master", False, True),
            (", que descompactei em uma pasta local. O projeto corresponde a uma Loja Virtual fictícia e reúne os arquivos necessários à prática: o ", False, False),
            (".gitlab-ci.yml", False, True),
            (", que define o pipeline; o ", False, False),
            ("Dockerfile", False, True),
            (", que descreve a montagem da imagem da aplicação; os scripts ", False, False),
            ("notificacaoSucesso.sh", False, True),
            (" e ", False, False),
            ("notificacaoFalha.sh", False, True),
            (", que simulam os avisos conforme o resultado da execução; e os scripts em Python ", False, False),
            ("plot_simples_grafico.py", False, True),
            (" e ", False, False),
            ("relogio.py", False, True),
            (", usados como arquivos de exemplo da aplicação.", False, False),
        ],
        space_after=12,
    )
    add_paragraph(
        doc,
        "Com os arquivos organizados, inicializei o repositório local e o conectei ao GitLab no projeto UNOPAR_CI_CD, conforme os comandos do Quadro 1.",
        first_line=1.25,
        space_after=12,
    )

    add_paragraph(
        doc,
        "Quadro 1 – Comandos utilizados para inicialização do repositório GIT",
        size=10,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=12,
        space_after=6,
        line_spacing=1.0,
    )
    for line in [
        "cd existing_folder",
        "git init --initial-branch=main",
        "git remote add origin https://gitlab.com/my-project1/unopar_ci_cd.git",
        "git add .",
        'git commit -m "Initial commit"',
        "git push -u origin main",
    ]:
        add_code_line(doc, line)

    add_paragraph(
        doc,
        "Fonte: elaborado pelo autor (2026), com base no roteiro da disciplina.",
        size=10,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=6,
        space_after=12,
        line_spacing=1.0,
    )

    add_paragraph(
        doc,
        "2.2 Estrutura do arquivo .gitlab-ci.yml",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("No GitLab CI/CD, o pipeline é definido no arquivo ", False, False),
            (".gitlab-ci.yml", False, True),
            (", escrito em YAML. Esse arquivo estabelece a ordem das etapas e é formado, em essência, por ", False, False),
            ("jobs", False, True),
            (", que são as unidades básicas da configuração.", False, False),
        ],
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Cada ", False, False),
            ("job", False, True),
            (" recebe um nome, precisa ter ao menos a cláusula ", False, False),
            ("script", False, True),
            (" e pode trazer restrições que indicam em quais condições deve rodar. No mesmo arquivo, é possível declarar quantos ", False, False),
            ("jobs", False, True),
            (" forem necessários.", False, False),
        ],
        space_after=12,
    )
    add_paragraph(
        doc,
        "No projeto da prática, o script de Integração Contínua usa uma imagem de contêiner para construir a aplicação. Por padrão, essas imagens vêm do Docker Hub. É possível apontar para outro registro, mas nesta atividade mantive a configuração padrão, tanto para busca quanto para registro das imagens.",
        first_line=1.25,
        space_after=12,
    )

    add_paragraph(
        doc,
        "2.3 Execução e monitoramento do pipeline",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Depois do ", False, False),
            ("push", False, True),
            (" para o GitLab, o pipeline dispara automaticamente e o ", False, False),
            ("job", False, True),
            (" definido no ", False, False),
            (".gitlab-ci.yml", False, True),
            (" entra em execução. Se o ", False, False),
            ("job", False, True),
            (" termina sem erro, o pipeline aprova o último ", False, False),
            ("commit", False, True),
            (" e a aplicação segue no fluxo de entrega. Se o script falha, o ", False, False),
            ("job", False, True),
            (" é reprovado, o pipeline registra a falha e o processo fica interrompido até a correção.", False, False),
        ],
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Para conferir esse comportamento, simulei os dois casos — sucesso e falha — e acompanhei o status de cada execução na interface do GitLab. O resultado aparece de forma distinta em cada situação, o que facilita identificar se o ", False, False),
            ("commit", False, True),
            (" foi aprovado ou recusado.", False, False),
        ],
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Os itens do ", False, False),
            ("checklist", False, True),
            (" da atividade — instalação do GIT e simulação de sucesso e falha na execução do ", False, False),
            ("job", False, True),
            (" — foram atendidos ao longo do procedimento.", False, False),
        ],
        space_after=18,
    )

    # ---------- 3 RESULTADOS ----------
    add_paragraph(
        doc,
        "3 RESULTADOS",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Com o repositório configurado e os arquivos enviados ao GitLab, o pipeline passou a iniciar a cada novo ", False, False),
            ("commit", False, True),
            (". Nas execuções em que o script estava correto, o ", False, False),
            ("job", False, True),
            (" foi concluído com status de sucesso e o pipeline aprovou o ", False, False),
            ("commit", False, True),
            (", indicando que a aplicação estava apta a avançar no fluxo de entrega.", False, False),
        ],
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("Quando inseri, de propósito, uma condição de erro no script, o ", False, False),
            ("job", False, True),
            (" encerrou com status de falha e o ", False, False),
            ("commit", False, True),
            (" foi reprovado. Esse retorno mostra a utilidade da Integração Contínua: o problema aparece ainda na integração, e não só em etapas posteriores, como a publicação em produção.", False, False),
        ],
        space_after=12,
    )
    add_paragraph(
        doc,
        "A configuração montada se comportou como o roteiro previa. O GIT, associado ao GitLab CI/CD, automatizou a construção e a validação da aplicação, o que reduziu a necessidade de conferência manual e tornou o processo de entrega mais previsível.",
        first_line=1.25,
        space_after=18,
    )

    # ---------- 4 CONCLUSÃO ----------
    add_paragraph(
        doc,
        "4 CONCLUSÃO",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=12,
        space_after=12,
    )
    add_mixed_paragraph(
        doc,
        [
            ("A aula prática permitiu acompanhar o funcionamento de um pipeline de Integração Contínua com GIT e GitLab CI/CD. Ao criar o arquivo ", False, False),
            (".gitlab-ci.yml", False, True),
            (" e configurar os ", False, False),
            ("jobs", False, True),
            (", foi possível simular o fluxo de construção automática da aplicação, do envio do código até a validação do resultado, tanto em caso de sucesso quanto de falha.", False, False),
        ],
        space_after=12,
    )
    add_paragraph(
        doc,
        "A atividade também mostrou que o GIT não se limita ao controle de versão. Na Infraestrutura Ágil, ele é o ponto de partida da integração e da entrega contínua. Na prática, isso ajuda a identificar falhas mais cedo e a manter o ritmo das entregas sem abrir mão da qualidade do código.",
        first_line=1.25,
        space_after=18,
    )

    # ---------- REFERÊNCIAS ----------
    add_paragraph(
        doc,
        "REFERÊNCIAS",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=12,
        space_after=18,
    )
    add_paragraph(
        doc,
        "GIT. Git - Downloads. [S. l.], 2024. Disponível em: https://git-scm.com/downloads. Acesso em: 20 ago. 2026.",
        first_line=0,
        space_after=12,
    )
    add_paragraph(
        doc,
        "GITLAB. GitLab CI/CD. [S. l.], 2024. Disponível em: https://gitlab.com/users/. Acesso em: 20 ago. 2026.",
        first_line=0,
        space_after=12,
    )
    add_paragraph(
        doc,
        "DOCKER. Docker Hub. [S. l.], 2024. Disponível em: https://hub.docker.com/. Acesso em: 20 ago. 2026.",
        first_line=0,
        space_after=12,
    )

    out = "/workspace/Relatorio_Infraestrutura_Agil.docx"
    doc.save(out)
    print(out)


if __name__ == "__main__":
    main()
