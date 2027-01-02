"""Gera o lote obm_b13 (19 múltipla escolha + 6 dissertativas da OBM + 2 SVGs formais)."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import (
    AbstractCard,
    AuthorQuestionPayload,
    QuestionFigure,
    QuestionOption,
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b13"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_retangulo_quadrante() -> str:
    """Diagrama formal: retângulo OPQR inscrito em quarto de círculo de raio 10 cm, com diagonal PR."""
    svg = EditorialSvg(
        380,
        310,
        aria_label="Quarto de círculo de centro O e raio 10 cm contendo o retângulo inscrito OPQR com vértice Q sobre o arco e diagonal PR destacada",
        bg=T["bg"],
    )
    # O=(75, 255), R = 190 px (1 cm = 19 px)
    ox, oy, r = 75.0, 255.0, 190.0
    # Arco de (ox, oy - r) até (ox + r, oy)
    top_x, top_y = ox, oy - r
    bot_x, bot_y = ox + r, oy

    svg.path(
        f"M {ox:.1f} {oy:.1f} L {bot_x:.1f} {bot_y:.1f} A {r:.1f} {r:.1f} 0 0 0 {top_x:.1f} {top_y:.1f} Z",
        fill=T["surface"],
        stroke=T["ink"],
        stroke_width=2.0,
    )

    # Ponto Q no arco a 35° (cos 35° = 0.819, sin 35° = 0.574) -> bem assimétrico para não parecer quadrado
    ang = math.radians(36.0)
    qx = ox + r * math.cos(ang)
    qy = oy - r * math.sin(ang)
    px, py = qx, oy
    rx, ry = ox, qy

    # Retângulo OPQR sombreado
    svg.polygon(
        [(ox, oy), (px, py), (qx, qy), (rx, ry)],
        fill=T["primary_soft"],
        fill_opacity=0.75,
        stroke=T["primary"],
        stroke_width=2.0,
    )
    # Diagonal PR em destaque
    svg.line(px, py, rx, ry, stroke=T["accent"], stroke_width=2.5)
    # Diagonal OQ tracejada
    svg.line(ox, oy, qx, qy, stroke=T["muted"], stroke_width=1.4, dash="5,4")

    # Marca de ângulo reto em O
    s = 11.0
    svg.line(ox + s, oy, ox + s, oy - s, stroke=T["ink"], stroke_width=1.3)
    svg.line(ox + s, oy - s, ox, oy - s, stroke=T["ink"], stroke_width=1.3)

    # Pontos
    for x, y in [(ox, oy), (px, py), (qx, qy), (rx, ry), (top_x, top_y), (bot_x, bot_y)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ox - 12, oy + 16, "O", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(px, py + 20, "P", size=14, weight=700, fill=T["primary"], anchor="middle")
    svg.text(qx + 12, qy - 6, "Q", size=14, weight=700, fill=T["primary"])
    svg.text(rx - 14, ry + 4, "R", size=14, weight=700, fill=T["primary"], anchor="end")

    # Cotas
    svg.text(ox - 16, (ry + top_y) / 2 + 4, "10 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((px + bot_x) / 2 + 4, oy + 20, "A", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text((px + rx) / 2 + 12, (py + ry) / 2 - 12, "PR = ?", size=13, weight=700, fill=T["accent"])

    fname = "obm-b13-03-retangulo-quarto-circulo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_semelhanca_paralela() -> str:
    """Diagrama formal: triângulo DEF com segmento MN paralelo à base EF (DM=6, ME=9, EF=20)."""
    svg = EditorialSvg(
        460,
        270,
        aria_label="Triângulo DEF com base EF = 20 cm e segmento MN paralelo à base EF, dividindo o lado DE em DM = 6 cm e ME = 9 cm",
        bg=T["bg"],
    )
    # D=(195, 42), E=(70, 222), F=(390, 222)
    dx, dy = 195.0, 42.0
    ex, ey = 70.0, 222.0
    fx, fy = 390.0, 222.0
    t = 6.0 / 15.0  # 0.4
    mx, my = dx + t * (ex - dx), dy + t * (ey - dy)
    nx, ny = dx + t * (fx - dx), dy + t * (fy - dy)

    svg.polygon([(dx, dy), (ex, ey), (fx, fy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon(
        [(dx, dy), (mx, my), (nx, ny)],
        fill=T["primary_soft"],
        fill_opacity=0.8,
        stroke="none",
    )
    svg.line(mx, my, nx, ny, stroke=T["primary"], stroke_width=2.3)
    svg.polygon([(dx, dy), (ex, ey), (fx, fy)], fill="none", stroke=T["ink"], stroke_width=2.2)

    # Pontos
    for x, y in [(dx, dy), (ex, ey), (fx, fy), (mx, my), (nx, ny)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(dx, dy - 12, "D", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(ex - 12, ey + 6, "E", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(fx + 12, fy + 6, "F", size=14, weight=700, fill=T["ink"])
    svg.text(mx - 14, my + 4, "M", size=13, weight=700, fill=T["primary"], anchor="end")
    svg.text(nx + 14, ny + 4, "N", size=13, weight=700, fill=T["primary"])

    # Cotas
    svg.text((dx + mx) / 2 - 14, (dy + my) / 2, "6", size=13, weight=700, fill=T["primary"], anchor="end")
    svg.text((mx + ex) / 2 - 14, (my + ey) / 2 + 4, "9", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text((mx + nx) / 2, my - 10, "MN", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text((ex + fx) / 2, ey + 24, "EF = 20 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b13-21-semelhanca-paralela-def.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_03 = build_svg_retangulo_quadrante()
    fig_21 = build_svg_semelhanca_paralela()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        topic: str,
        level: str,
        qtype: str,
        difficulty: str,
        domain: str,
        scenario: str,
        mechanism: str,
        given: str,
        asked: str,
        inversion: str,
        title: str,
        statement: str,
        hint: str,
        solution: str,
        proof_code: str,
        expected_answer: str,
        options: list[tuple[str, str]] | None = None,
        correct_option: str = "",
        figure: QuestionFigure | None = None,
        figure_archetype: str = "",
    ) -> None:
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = figure is not None
        phase = ref_id.split(":")[2]
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="obm",
                area="matematica",
                targetPhase=phase,
                targetLevel=level,
                targetType=qtype,
                topic=topic,
                subtopic="",
                difficulty=difficulty,
                coreSkill=scenario,
                mathematicalOrScientificMechanism=mechanism,
                givenStructure=given,
                askedStructure=asked,
                inversionDirective=inversion,
                requiresFigure=has_fig,
                figureArchetype=figure_archetype,
                visualStyle="esquema_tecnico_formal" if has_fig else "texto_puro",
                abstractionProfile="formal_olimpico",
                sourceKind="metadata_only",
            )
        )
        opt_objs = [QuestionOption(label=lbl, text=txt) for lbl, txt in (options or [])]
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="obm",
            level=level,
            topic=topic,
            subtopic="",
            difficulty=difficulty,
            type=qtype,
            options=opt_objs,
            correctOption=correct_option,
            hint=hint,
            authorSolution=solution,
            figure=figure,
            isOriginal=True,
            sourceNote="Questão autoral PreparOlímpia.",
            published=False,
        )
        candidates.append(
            StagedCandidate(
                candidateId=cid,
                officialRefId=ref_id,
                batchId=BATCH_ID,
                contextDomain=domain,
                contextScenario=scenario,
                question=q,
                proofCode=proof_code,
                proofExpectedAnswer=expected_answer,
                figureSpec={"url": figure.url} if figure else None,
                visualQaStatus="pending" if has_fig else "not_applicable",
            )
        )

    # 01 — 2001 1ª Fase Geral Q07 — N3 — ME — teoria-dos-numeros — facil (Key A)
    add_item(
        1,
        "obm:2001:1ª Fase:Geral:Q07",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "zeros_finais_fatorial_25",
        "Contagem de zeros terminais no produto 25! via expoente do primo 5",
        "v_5(25!) = floor(25/5) + floor(25/25) = 5 + 1 = 6 zeros finais.",
        "Fatorial 25! escrito na base decimal.",
        "Quantidade de algarismos zero consecutivos no final de 25!.",
        "Lembrar de contabilizar o fator duplo de 5 presente em 25 = 5².",
        "Algarismos zero no final de $25!$",
        "Ao escrever o produto fatorial $25! = 1 \\times 2 \\times 3 \\times \\dots \\times 25$ na base decimal, cada fator $10 = 2 \\times 5$ gera um zero à direita. Quantos zeros consecutivos aparecem no final de $25!$?",
        "Conte quantos fatores primos $5$ existem de $1$ até $25$: os múltiplos de $5$ ($5, 10, 15, 20, 25$) dão $5$ fatores, e $25 = 5^2$ contribui com um fator extra.",
        (
            "Como há muito mais fatores $2$ do que fatores $5$ em $25!$, o número de zeros terminais coincide com:\n"
            "$$v_5(25!) = \\left\\lfloor \\frac{25}{5} \\right\\rfloor + \\left\\lfloor \\frac{25}{25} \\right\\rfloor = 5 + 1 = 6.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "import math\nf = math.factorial(25)\nz = 0\nwhile f % 10 == 0:\n    f //= 10\n    z += 1\nCORRECT_LABEL = 'A'\nRESULT = z",
        "6",
        options=[("A", "$6$"), ("B", "$5$"), ("C", "$4$"), ("D", "$7$"), ("E", "$8$")],
        correct_option="A",
    )

    # 02 — 2001 1ª Fase Geral Q08 — N1 — ME — geometria — facil (Key B)
    add_item(
        2,
        "obm:2001:1ª Fase:Geral:Q08",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "hipotenusa_triangulo_retangulo_isosceles",
        "Comprimento da hipotenusa de um esquadro triangular retângulo isósceles de catetos 8 cm",
        "c = sqrt(8² + 8²) = sqrt(128) = 8√2 cm.",
        "Esquadro retângulo isósceles com dois catetos iguais a 8 cm.",
        "Comprimento da hipotenusa em forma radical simplificada.",
        "Aplicar Pitágoras simplificando √128 = 8√2.",
        "Hipotenusa de um esquadro retângulo isósceles",
        "Um esquadro de desenho tem formato de triângulo retângulo isósceles cujos dois catetos perpendiculares medem $8\\,\\text{cm}$ cada um. Qual é o comprimento exato da hipotenusa desse esquadro?",
        "Aplique Pitágoras: $c = \\sqrt{8^2 + 8^2} = \\sqrt{2 \\cdot 8^2} = 8\\sqrt{2}$.",
        (
            "Pelo Teorema de Pitágoras:\n"
            "$$c = \\sqrt{8^2 + 8^2} = \\sqrt{64 + 64} = \\sqrt{128} = 8\\sqrt{2}\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'B'\nRESULT = str(sp.sqrt(8**2 + 8**2))",
        "8*sqrt(2)",
        options=[
            ("A", "$8\\,\\text{cm}$"),
            ("B", "$8\\sqrt{2}\\,\\text{cm}$"),
            ("C", "$16\\,\\text{cm}$"),
            ("D", "$4\\sqrt{2}\\,\\text{cm}$"),
            ("E", "$8\\sqrt{3}\\,\\text{cm}$"),
        ],
        correct_option="B",
    )

    # 03 — 2001 1ª Fase Geral Q09 — N2 — ME — geometria — medio (Key C, SVG)
    add_item(
        3,
        "obm:2001:1ª Fase:Geral:Q09",
        "geometria",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "diagonal_retangulo_inscrito_quadrante",
        "Igualdade entre as diagonais do retângulo OPQR inscrito em um quarto de círculo de raio 10 cm",
        "As diagonais de qualquer retângulo são congruentes: PR = OQ = raio do quadrante = 10 cm.",
        "Quarto de círculo de centro O e raio 10 cm com retângulo inscrito OPQR (Q sobre o arco).",
        "Comprimento da diagonal PR.",
        "Reconhecer que PR = OQ = R sem precisar conhecer os lados OP e OR separadamente.",
        "Diagonal de retângulo inscrito em quarto de círculo",
        (
            "No esquema, o retângulo $OPQR$ está inscrito em um quarto de círculo centrado em $O$ de "
            "raio $10\\,\\text{cm}$, com o vértice $Q$ apoiado sobre o arco circular. "
            "Qual comprimento possui a diagonal $PR$?"
        ),
        "Em todo retângulo, as duas diagonais têm exatamente o mesmo comprimento; quanto mede a outra diagonal $OQ$?",
        (
            "Como $OPQR$ é um retângulo, suas duas diagonais são congruentes: $PR = OQ$. "
            "Como o ponto $Q$ repousa sobre o arco da circunferência de centro $O$ e raio $10\\,\\text{cm}$, "
            "o segmento $OQ$ é exatamente um raio: $PR = OQ = 10\\,\\text{cm}$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 10",
        "10",
        options=[
            ("A", "$5\\sqrt{2}\\,\\text{cm}$"),
            ("B", "$8\\,\\text{cm}$"),
            ("C", "$10\\,\\text{cm}$"),
            ("D", "$10\\sqrt{2}\\,\\text{cm}$"),
            ("E", "$12\\,\\text{cm}$"),
        ],
        correct_option="C",
        figure=QuestionFigure(
            url=fig_03,
            alt="Retângulo OPQR inscrito em quarto de círculo de centro O e raio 10 cm com diagonal PR",
            caption="Retângulo OPQR inscrito no quarto de círculo de centro O e raio 10 cm.",
        ),
        figure_archetype="retangulo_inscrito_quadrante",
    )

    # 04 — 2001 1ª Fase Geral Q10 — N3 — ME — geometria — medio (Key D)
    add_item(
        4,
        "obm:2001:1ª Fase:Geral:Q10",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "coeficiente_angular_reta_perpendicular",
        "Inclinação da reta perpendicular a 2x + 5y - 7 = 0 no plano cartesiano",
        "m_r = -2/5; condição de perpendicularidade m_r · m_s = -1 => m_s = 5/2.",
        "Reta r dada por 2x + 5y - 7 = 0.",
        "Coeficiente angular de qualquer reta perpendicular a r.",
        "Isolar y para obter m_r e tomar o oposto do inverso.",
        "Inclinação de reta perpendicular no plano cartesiano",
        "Uma avenida reta é modelada no plano cartesiano pela equação $2x + 5y - 7 = 0$. Para traçar uma travessa estritamente perpendicular a essa avenida, qual deve ser o coeficiente angular (inclinação) da travessa?",
        "Isole $y$ para encontrar a inclinação $m_r = -\\frac{2}{5}$ e use a condição de perpendicularidade $m_r \\cdot m_s = -1$.",
        (
            "Isolando $y$ na equação dada: $y = -\\dfrac{2}{5}x + \\dfrac{7}{5}$, logo $m_r = -\\dfrac{2}{5}$. "
            "Para uma reta perpendicular, $m_s = -\\dfrac{1}{m_r} = \\dfrac{5}{2}$.\n\n"
            "**Alternativa correta:** D."
        ),
        "from fractions import Fraction\nmr = Fraction(-2, 5)\nCORRECT_LABEL = 'D'\nRESULT = str(-1 / mr)",
        "5/2",
        options=[
            ("A", "$-\\dfrac{5}{2}$"),
            ("B", "$-\\dfrac{2}{5}$"),
            ("C", "$\\dfrac{2}{5}$"),
            ("D", "$\\dfrac{5}{2}$"),
            ("E", "$\\dfrac{7}{5}$"),
        ],
        correct_option="D",
    )

    # 05 — 2001 1ª Fase Geral Q11 — N1 — ME — probabilidade-estatistica — medio (Key E)
    add_item(
        5,
        "obm:2001:1ª Fase:Geral:Q11",
        "probabilidade-estatistica",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "probabilidade_percentual_inspecao_lote",
        "Probabilidade percentual de selecionar uma lâmpada funcional em um lote de 40 unidades com 6 defeituosas",
        "Funcionais = 40 - 6 = 34 => P = 34/40 = 17/20 = 85%.",
        "Lote de 40 lâmpadas contendo 6 unidades defeituosas e 34 em perfeito estado.",
        "Probabilidade percentual de retirar uma lâmpada funcional ao acaso.",
        "Converter fração de casos favoráveis em taxa percentual.",
        "Inspeção de qualidade e probabilidade percentual",
        "Em uma caixa de inspeção há $40$ lâmpadas idênticas, das quais $6$ apresentam defeito de fabricação e as demais funcionam perfeitamente. Retirando uma lâmpada ao acaso, qual é a chance percentual de escolher uma unidade em perfeito funcionamento?",
        "Desconte as $6$ defeituosas de $40$ para obter $34$ funcionais e converta $\\dfrac{34}{40}$ em porcentagem.",
        (
            "Há $40 - 6 = 34$ lâmpadas funcionais. A probabilidade de escolher uma delas é:\n"
            "$$\\frac{34}{40} = \\frac{17}{20} = 0{,}85 = 85\\%.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (40 - 6) * 100 // 40",
        "85",
        options=[("A", "$15\\%$"), ("B", "$60\\%$"), ("C", "$75\\%$"), ("D", "$80\\%$"), ("E", "$85\\%$")],
        correct_option="E",
    )

    # 06 — 2001 1ª Fase Geral Q12 — N2 — ME — algebra — medio (Key A)
    add_item(
        6,
        "obm:2001:1ª Fase:Geral:Q12",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "discriminante_equacao_quadratica",
        "Cálculo do discriminante Δ da equação quadrática 3x² - 7x + 2 = 0",
        "Δ = (-7)² - 4·3·2 = 49 - 24 = 25 (quadrado perfeito => raízes racionais).",
        "Equação do segundo grau 3x² - 7x + 2 = 0.",
        "Valor do discriminante Δ = b² - 4ac.",
        "Identificar coeficientes com sinal correto no cálculo de Δ.",
        "Discriminante de uma equação do segundo grau",
        "Na análise das raízes reais da equação quadrática $3x^2 - 7x + 2 = 0$, o discriminante $\\Delta = b^2 - 4ac$ assume o valor:",
        "Identifique $a = 3$, $b = -7$ e $c = 2$, lembrando que $(-7)^2 = +49$.",
        (
            "Com $a = 3$, $b = -7$ e $c = 2$:\n"
            "$$\\Delta = (-7)^2 - 4(3)(2) = 49 - 24 = 25.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (-7)**2 - 4*3*2",
        "25",
        options=[("A", "$25$"), ("B", "$73$"), ("C", "$13$"), ("D", "$37$"), ("E", "$49$")],
        correct_option="A",
    )

    # 07 — 2001 1ª Fase Geral Q13 — N3 — ME — probabilidade-estatistica — medio (Key B)
    add_item(
        7,
        "obm:2001:1ª Fase:Geral:Q13",
        "probabilidade-estatistica",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "probabilidade_soma_9_dois_dados",
        "Probabilidade de obter soma 9 no lançamento simultâneo de dois dados cúbicos honestos",
        "Espaço 6×6 = 36 pares; soma 9 ocorre em (3,6), (4,5), (5,4), (6,3) => 4/36 = 1/9.",
        "Lançamento simultâneo de dois dados cúbicos honestos (1 a 6).",
        "Probabilidade irredutível de a soma das faces superiores ser exatamente 9.",
        "Contar pares ordenados (distinguindo (3,6) de (6,3)) no espaço equiprovável de 36 resultados.",
        "Probabilidade de soma $9$ em dois dados cúbicos",
        "Ao arremessar simultaneamente um par de cubos numerados equilibrados (faces de $1$ até $6$), qual é a chance fracionária de que as duas faces superiores totalizem exatamente $9$?",
        "Liste os pares ordenados $(x, y)$ com $1 \\le x, y \\le 6$ cuja soma vale $9$ e divida pelo total de $36$ resultados.",
        (
            "Os pares ordenados que somam $9$ são $(3, 6), (4, 5), (5, 4)$ e $(6, 3)$ — exatamente $4$ "
            "casos favoráveis em $36$ possíveis:\n"
            "$$P(S = 9) = \\frac{4}{36} = \\frac{1}{9}.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "from fractions import Fraction\nfav = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 9)\nCORRECT_LABEL = 'B'\nRESULT = str(Fraction(fav, 36))",
        "1/9",
        options=[
            ("A", "$\\dfrac{1}{12}$"),
            ("B", "$\\dfrac{1}{9}$"),
            ("C", "$\\dfrac{1}{6}$"),
            ("D", "$\\dfrac{5}{36}$"),
            ("E", "$\\dfrac{2}{9}$"),
        ],
        correct_option="B",
    )

    # 08 — 2001 1ª Fase Geral Q14 — N1 — ME — algebra — medio (Key C)
    add_item(
        8,
        "obm:2001:1ª Fase:Geral:Q14",
        "algebra",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "sistema_linear_adicao_produto_ab",
        "Resolução por adição do sistema 3a - 2b = 14 e a + 2b = 10 para calcular o produto ab",
        "Somando as equações: 4a = 24 => a = 6; substituindo na 2ª: 6 + 2b = 10 => b = 2 => ab = 12.",
        "Sistema linear 3a - 2b = 14 e a + 2b = 10.",
        "Produto a · b das duas incógnitas.",
        "Eliminar 2b diretamente somando as duas equações.",
        "Produto das soluções de um sistema linear $2 \\times 2$",
        "Um par de incógnitas reais $(u, v)$ obedece simultaneamente às equações $3u - 2v = 14$ e $u + 2v = 10$. Somando ambas as igualdades para cancelar a segunda variável, obtém-se para o produto $u \\cdot v$ o valor:",
        "Some as duas equações membro a membro para cancelar $-2b$ com $+2b$ e isolar $a$.",
        (
            "Somando as duas equações: $(3a - 2b) + (a + 2b) = 14 + 10 \\implies 4a = 24 \\implies a = 6$. "
            "Substituindo em $a + 2b = 10$: $6 + 2b = 10 \\implies b = 2$. Logo, $a \\cdot b = 6 \\times 2 = 12$.\n\n"
            "**Alternativa correta:** C."
        ),
        "a = (14 + 10) // 4\nb = (10 - a) // 2\nCORRECT_LABEL = 'C'\nRESULT = a * b",
        "12",
        options=[("A", "$8$"), ("B", "$10$"), ("C", "$12$"), ("D", "$16$"), ("E", "$18$")],
        correct_option="C",
    )

    # 09 — 2001 1ª Fase Geral Q15 — N2 — ME — teoria-dos-numeros — medio (Key D)
    add_item(
        9,
        "obm:2001:1ª Fase:Geral:Q15",
        "teoria-dos-numeros",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "numero_perfeito_soma_divisores_28",
        "Soma de todos os divisores positivos do número perfeito 28",
        "Divisores positivos de 28 são 1, 2, 4, 7, 14 e 28; soma = 28 + 28 = 56.",
        "Número perfeito 28 (igual à soma de seus divisores próprios).",
        "Soma de todos os divisores positivos de 28, incluindo o próprio 28.",
        "Distinguir soma de divisores próprios (28) da soma completa σ(28) = 2·28 = 56.",
        "Número perfeito $28$ e soma completa de divisores",
        "Os divisores próprios de $28$ — isto é, os fatores menores que $28$ — somam exatamente $1 + 2 + 4 + 7 + 14 = 28$. Acrescentando o próprio $28$ a essa lista para obter a função aritmética $\\sigma(28)$, quanto vale essa soma integral?",
        "Se os divisores menores que $28$ já somam $28$, basta acrescentar o próprio $28$ a essa soma.",
        (
            "Os divisores positivos de $28$ são $1, 2, 4, 7, 14$ e $28$. Como os divisores próprios somam $28$, "
            "a soma completa vale $\\sigma(28) = 28 + 28 = 56$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = sum(d for d in range(1, 29) if 28 % d == 0)",
        "56",
        options=[("A", "$28$"), ("B", "$42$"), ("C", "$48$"), ("D", "$56$"), ("E", "$64$")],
        correct_option="D",
    )

    # 10 — 2001 1ª Fase Geral Q16 — N3 — ME — geometria — medio (Key E)
    add_item(
        10,
        "obm:2001:1ª Fase:Geral:Q16",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "hexagono_regular_inscrito_circulo_raio_4",
        "Área de um hexágono regular inscrito em uma circunferência de raio 4 cm",
        "Lado do hexágono regular inscrito = R = 4 cm => área = 6 · (4²√3/4) = 24√3 cm².",
        "Hexágono regular com todos os seis vértices sobre uma circunferência de raio 4 cm.",
        "Área exata do hexágono regular em função de √3.",
        "Decompor o hexágono regular inscrito em 6 triângulos equiláteros de lado igual ao raio.",
        "Hexágono regular inscrito em círculo de raio $4\\,\\text{cm}$",
        "Um hexágono regular tem seus seis vértices situados sobre uma circunferência de raio $R = 4\\,\\text{cm}$. Dividindo esse polígono em seis triângulos equiláteros a partir do centro, sua superfície exata vale:",
        "Em um hexágono regular inscrito em uma circunferência de raio $R$, cada lado mede exatamente $R = 4\\,\\text{cm}$, formando $6$ triângulos equiláteros de lado $4\\,\\text{cm}$.",
        (
            "Ligando o centro aos seis vértices, o hexágono decompõe-se em $6$ triângulos equiláteros "
            "de lado $R = 4\\,\\text{cm}$. Logo, sua área vale:\n"
            "$$A = 6 \\cdot \\frac{4^2\\sqrt{3}}{4} = 6 \\cdot 4\\sqrt{3} = 24\\sqrt{3}\\,\\text{cm}^2.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'E'\nRESULT = str(6 * (4**2 * sp.sqrt(3) / 4))",
        "24*sqrt(3)",
        options=[
            ("A", "$12\\sqrt{3}\\,\\text{cm}^2$"),
            ("B", "$16\\sqrt{3}\\,\\text{cm}^2$"),
            ("C", "$18\\sqrt{3}\\,\\text{cm}^2$"),
            ("D", "$32\\sqrt{3}\\,\\text{cm}^2$"),
            ("E", "$24\\sqrt{3}\\,\\text{cm}^2$"),
        ],
        correct_option="E",
    )

    # 11 — 2001 1ª Fase Geral Q17 — N1 — ME — geometria — medio (Key A)
    add_item(
        11,
        "obm:2001:1ª Fase:Geral:Q17",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "area_superficial_cubo_pintado_5cm",
        "Superfície externa total pintada em um bloco cúbico de aresta 5 cm",
        "6 faces quadradas de área 5² = 25 cm² => 6 · 25 = 150 cm².",
        "Bloco cúbico sólido de aresta 5 cm com todas as seis faces pintadas.",
        "Superfície total pintada em cm².",
        "Distinguir superfície total (6a² = 150) do volume (a³ = 125).",
        "Superfície externa pintada de um bloco cúbico",
        "Um artesão enverniza integralmente as seis faces externas de um dado maciço em formato de cubo cuja aresta mede $5\\,\\text{cm}$. Qual é a superfície total envernizada desse dado?",
        "Cada face é um quadrado de $5\\,\\text{cm} \\times 5\\,\\text{cm}$ ($25\\,\\text{cm}^2$); multiplique pela quantidade de faces do cubo ($6$).",
        (
            "Um cubo possui $6$ faces quadradas congruentes, cada qual com área $5^2 = 25\\,\\text{cm}^2$. "
            "Logo, a superfície externa total é $6 \\times 25 = 150\\,\\text{cm}^2$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 6 * 5**2",
        "150",
        options=[
            ("A", "$150\\,\\text{cm}^2$"),
            ("B", "$125\\,\\text{cm}^2$"),
            ("C", "$100\\,\\text{cm}^2$"),
            ("D", "$120\\,\\text{cm}^2$"),
            ("E", "$180\\,\\text{cm}^2$"),
        ],
        correct_option="A",
    )

    # 12 — 2001 1ª Fase Geral Q18 — N2 — ME — algebra — dificil (Key B)
    add_item(
        12,
        "obm:2001:1ª Fase:Geral:Q18",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "fatoracao_potencias_base_3",
        "Simplificação da fração exponencial (3^{n+2} + 3^{n+1}) / 3^n colocando 3^n em evidência",
        "(3^{n+2} + 3^{n+1}) / 3^n = 3^n(3² + 3¹) / 3^n = 9 + 3 = 12 (independente de n).",
        "Expressão exponencial (3^{n+2} + 3^{n+1}) / 3^n para n inteiro arbitrário.",
        "Valor constante assumido pela fração.",
        "Colocar 3^n em evidência para cancelar a dependência em n.",
        "Simplificação de razão exponencial de base $3$",
        "Para qualquer expoente inteiro $n$, a fração exponencial $\\dfrac{3^{n+2} + 3^{n+1}}{3^n}$ assume sempre um valor constante independente de $n$. Esse valor é:",
        "Reescreva $3^{n+2} = 3^n \\cdot 3^2$ e $3^{n+1} = 3^n \\cdot 3^1$, coloque $3^n$ em evidência no numerador e cancele com o denominador.",
        (
            "Colocando $3^n$ em evidência no numerador:\n"
            "$$\\frac{3^{n+2} + 3^{n+1}}{3^n} = \\frac{3^n(3^2 + 3^1)}{3^n} = 9 + 3 = 12.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (3**7 + 3**6) // 3**5",
        "12",
        options=[("A", "$6$"), ("B", "$12$"), ("C", "$9$"), ("D", "$27$"), ("E", "$15$")],
        correct_option="B",
    )

    # 13 — 2001 1ª Fase Geral Q19 — N3 — ME — teoria-dos-numeros — dificil (Key C)
    add_item(
        13,
        "obm:2001:1ª Fase:Geral:Q19",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "soma_fatoriais_modulo_15",
        "Resto da soma de fatoriais 1! + 2! + 3! + ... + 50! na divisão por 15",
        "Para k >= 5, k! contém os fatores 3 e 5 => 15 | k! => basta somar 1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33 ≡ 3 (mod 15).",
        "Somatório S = 1! + 2! + 3! + ... + 50!.",
        "Resto de S módulo 15.",
        "Perceber o truncamento modular exato em k = 5.",
        "Resto de uma soma de fatoriais módulo 15",
        "Considere o somatório $S = 1! + 2! + 3! + 4! + \\dots + 50!$. Notando que a partir de certo termo todos os fatoriais passam a ser múltiplos exatos de $15$, qual resto $S$ deixa na divisão por $15$?",
        "Como $5! = 120 = 15 \\times 8$, todo $k!$ com $k \\ge 5$ é divisível por $15$; some apenas $1! + 2! + 3! + 4!$ e reduza módulo $15$.",
        (
            "Para todo $k \\ge 5$, o produto $k!$ contém os fatores $3$ e $5$, sendo portanto divisível por $15$. "
            "Resta avaliar os quatro primeiros termos módulo $15$:\n"
            "$$1! + 2! + 3! + 4! = 1 + 2 + 6 + 24 = 33 = 2 \\times 15 + 3 \\equiv 3 \\pmod{15}.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "import math\nCORRECT_LABEL = 'C'\nRESULT = sum(math.factorial(k) for k in range(1, 51)) % 15",
        "3",
        options=[("A", "$1$"), ("B", "$2$"), ("C", "$3$"), ("D", "$6$"), ("E", "$9$")],
        correct_option="C",
    )

    # 14 — 2001 1ª Fase Geral Q20 — N1 — ME — geometria — dificil (Key D)
    add_item(
        14,
        "obm:2001:1ª Fase:Geral:Q20",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "perimetro_losango_diagonais_12_16",
        "Cálculo do perímetro de um losango cujas diagonais perpendiculares medem 12 cm e 16 cm",
        "As diagonais cortam-se perpendicularmente ao meio (6 cm e 8 cm) => lado = sqrt(6² + 8²) = 10 cm => perímetro = 40 cm.",
        "Losango com diagonais de 12 cm e 16 cm.",
        "Perímetro do losango em centímetros.",
        "Aplicar Pitágoras sobre as metades das diagonais.",
        "Perímetro de um losango a partir das diagonais",
        "Uma pipa em forma de losango é sustentada por duas varetas diagonais perpendiculares que medem $12\\,\\text{cm}$ e $16\\,\\text{cm}$ e se cruzam exatamente em seus pontos médios. Qual é o perímetro externo dessa pipa?",
        "As metades das varetas ($6\\,\\text{cm}$ e $8\\,\\text{cm}$) formam os catetos de quatro triângulos retângulos cuja hipotenusa é o lado do losango.",
        (
            "As semidiagonais medem $6\\,\\text{cm}$ e $8\\,\\text{cm}$. Como são perpendiculares, cada lado do losango vale:\n"
            "$$\\ell = \\sqrt{6^2 + 8^2} = \\sqrt{36 + 64} = 10\\,\\text{cm}.$$\n"
            "Logo, o perímetro do losango é $4 \\times 10 = 40\\,\\text{cm}$.\n\n"
            "**Alternativa correta:** D."
        ),
        "import math\nCORRECT_LABEL = 'D'\nRESULT = 4 * math.isqrt(6**2 + 8**2)",
        "40",
        options=[
            ("A", "$28\\,\\text{cm}$"),
            ("B", "$32\\,\\text{cm}$"),
            ("C", "$36\\,\\text{cm}$"),
            ("D", "$40\\,\\text{cm}$"),
            ("E", "$48\\,\\text{cm}$"),
        ],
        correct_option="D",
    )

    # 15 — 2001 1ª Fase Geral Q21 — N2 — ME — algebra — dificil (Key E)
    add_item(
        15,
        "obm:2001:1ª Fase:Geral:Q21",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "soma_reciprocos_produto_xy",
        "Determinação do produto xy sabendo que x + y = 30 e 1/x + 1/y = 1/6",
        "1/x + 1/y = (x + y)/(xy) = 1/6 => 30 / (xy) = 1/6 => xy = 180.",
        "Reais não nulos x e y satisfazendo x + y = 30 e 1/x + 1/y = 1/6.",
        "Produto xy.",
        "Reduzir 1/x + 1/y ao denominador comum xy sem resolver x e y individualmente.",
        "Produto obtido pela soma e pela soma dos recíprocos",
        "Dois números reais não nulos $x$ e $y$ somam $30$, e a soma de seus inversos vale $\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{1}{6}$. Reduzindo os inversos ao mesmo denominador, obtém-se para o produto $xy$ o valor:",
        "Escreva $\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{x + y}{xy}$ e substitua $x + y = 30$.",
        (
            "Reduzindo ao denominador comum $xy$:\n"
            "$$\\frac{1}{x} + \\frac{1}{y} = \\frac{x + y}{xy} = \\frac{1}{6} \\implies \\frac{30}{xy} = \\frac{1}{6} \\implies xy = 180.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 30 * 6",
        "180",
        options=[("A", "$36$"), ("B", "$90$"), ("C", "$120$"), ("D", "$150$"), ("E", "$180$")],
        correct_option="E",
    )

    # 16 — 2001 1ª Fase Geral Q22 — N3 — ME — geometria — dificil (Key A)
    add_item(
        16,
        "obm:2001:1ª Fase:Geral:Q22",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "tangente_circunferencia_analitica_origem",
        "Comprimento do segmento tangente traçado de P(7, 0) à circunferência x² + y² = 25",
        "Centro O(0, 0), raio R = 5, OP = 7 => t = sqrt(OP² - R²) = sqrt(49 - 25) = sqrt(24) = 2√6.",
        "Circunferência x² + y² = 25 e ponto externo P(7, 0) no plano cartesiano.",
        "Comprimento do segmento tangente PT.",
        "Aplicar Pitágoras no triângulo retângulo OTP com hipotenusa OP = 7 e cateto OT = 5.",
        "Segmento tangente a partir de $P(7, 0)$ em $x^2 + y^2 = 25$",
        "Dada a curva circular $x^2 + y^2 = 25$ no plano cartesiano, um feixe tangente emitido de $P(7, 0)$ encosta nessa curva em $T$. Aplicando a perpendicularidade entre raio e tangente, a distância exata $PT$ mede:",
        "A circunferência tem centro na origem $O(0, 0)$ e raio $R = 5$; como $OT \\perp PT$, aplique Pitágoras em $\\triangle OTP$.",
        (
            "O centro é $O(0, 0)$ e o raio vale $R = 5$. A distância do ponto externo ao centro é $OP = 7$. "
            "Como $OT \\perp PT$, o Teorema de Pitágoras fornece:\n"
            "$$PT = \\sqrt{OP^2 - R^2} = \\sqrt{7^2 - 5^2} = \\sqrt{49 - 25} = \\sqrt{24} = 2\\sqrt{6}.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'A'\nRESULT = str(sp.sqrt(7**2 - 5**2))",
        "2*sqrt(6)",
        options=[
            ("A", "$2\\sqrt{6}$"),
            ("B", "$4\\sqrt{3}$"),
            ("C", "$2\\sqrt{5}$"),
            ("D", "$\\sqrt{74}$"),
            ("E", "$6$"),
        ],
        correct_option="A",
    )

    # 17 — 2001 1ª Fase Geral Q23 — N1 — ME — algebra — dificil (Key B)
    add_item(
        17,
        "obm:2001:1ª Fase:Geral:Q23",
        "algebra",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "descarga_linear_bateria_drone",
        "Tempo de voo necessário para a carga de uma bateria cair de 480 para 84 unidades sob consumo constante de 18 unidades/min",
        "480 - 18t = 84 => 18t = 396 => t = 22 minutos.",
        "Bateria de drone com 480 unidades de carga e consumo constante de 18 unidades por minuto.",
        "Tempo decorrido em minutos até restarem exatamente 84 unidades.",
        "Modelar por decaimento linear E(t) = 480 - 18t.",
        "Autonomia de bateria sob consumo linear",
        "A bateria de um drone de mapeamento inicia um voo com $480$ unidades de carga e consome exatamente $18$ unidades a cada minuto em operação. Após quantos minutos de voo restarão exatamente $84$ unidades de carga na bateria?",
        "Calcule quantas unidades de carga foram consumidas ($480 - 84 = 396$) e divida pelo consumo por minuto ($18$).",
        (
            "O consumo total até atingir $84$ unidades é $480 - 84 = 396$ unidades. Dividindo pela taxa de "
            "$18$ unidades por minuto:\n"
            "$$t = \\frac{396}{18} = 22\\text{ minutos.}$$\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (480 - 84) // 18",
        "22",
        options=[
            ("A", "$20\\,\\text{min}$"),
            ("B", "$22\\,\\text{min}$"),
            ("C", "$24\\,\\text{min}$"),
            ("D", "$25\\,\\text{min}$"),
            ("E", "$26\\,\\text{min}$"),
        ],
        correct_option="B",
    )

    # 18 — 2001 1ª Fase Geral Q24 — N2 — ME — geometria — dificil (Key C)
    add_item(
        18,
        "obm:2001:1ª Fase:Geral:Q24",
        "geometria",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "angulo_central_setor_circular_area",
        "Abertura em graus de um setor circular de raio 12 cm cuja área mede 24π cm²",
        "(θ/360°) · π·12² = 24π => (θ/360°) · 144 = 24 => θ/360° = 1/6 => θ = 60°.",
        "Setor circular de raio 12 cm e área 24π cm².",
        "Ângulo central do setor em graus.",
        "Comparar a área do setor com a área do disco completo 144π.",
        "Abertura angular de um setor circular pela área",
        "Uma fatia em formato de setor circular foi recortada de um disco de raio $12\\,\\text{cm}$ e apresenta superfície igual a $24\\pi\\,\\text{cm}^2$. Qual é a abertura em graus do ângulo central dessa fatia?",
        "A área do disco inteiro é $\\pi \\cdot 12^2 = 144\\pi\\,\\text{cm}^2$; verifique que fração de $144\\pi$ corresponde a $24\\pi$ e multiplique por $360^\\circ$.",
        (
            "O disco completo tem área $\\pi \\cdot 12^2 = 144\\pi\\,\\text{cm}^2$. A fração ocupada pelo setor é "
            "$\\dfrac{24\\pi}{144\\pi} = \\dfrac{1}{6}$, correspondendo ao ângulo central:\n"
            "$$\\theta = \\frac{1}{6} \\times 360^\\circ = 60^\\circ.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 360 * 24 // (12**2)",
        "60",
        options=[
            ("A", "$30^\\circ$"),
            ("B", "$45^\\circ$"),
            ("C", "$60^\\circ$"),
            ("D", "$72^\\circ$"),
            ("E", "$90^\\circ$"),
        ],
        correct_option="C",
    )

    # 19 — 2001 1ª Fase Geral Q25 — N3 — ME — teoria-dos-numeros — dificil (Key D)
    add_item(
        19,
        "obm:2001:1ª Fase:Geral:Q25",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "resto_comum_mmc_3_5_7",
        "Menor natural maior que 2 que deixa resto 2 ao ser dividido por 3, por 5 e por 7",
        "N - 2 é múltiplo comum de 3, 5 e 7 => menor N - 2 > 0 é mmc(3, 5, 7) = 105 => N = 107.",
        "Resto comum igual a 2 nas divisões por 3, 5 e 7, com N > 2.",
        "Menor valor de N que cumpre as três condições.",
        "Subtrair o resto comum 2 para reduzir ao mínimo múltiplo comum.",
        "Resto comum simultâneo por 3, 5 e 7",
        "Ao repartir um estoque de $N$ peças ($N > 2$) em grupos de $3$, de $5$ ou de $7$, sobram sempre exatamente $2$ peças avulsas. Qual é o número mínimo de peças $N$ que cumpre essas três condições?",
        "Como sempre sobram $2$ peças, o número $N - 2$ é múltiplo simultâneo de $3$, $5$ e $7$.",
        (
            "Como $N - 2 > 0$ é divisível simultaneamente por $3$, $5$ e $7$ (primos entre si), "
            "o menor valor positivo de $N - 2$ é $\\operatorname{mmc}(3, 5, 7) = 3 \\times 5 \\times 7 = 105$. "
            "Portanto, $N = 105 + 2 = 107$.\n\n"
            "**Alternativa correta:** D."
        ),
        "import math\nCORRECT_LABEL = 'D'\nRESULT = math.lcm(3, 5, 7) + 2",
        "107",
        options=[("A", "$37$"), ("B", "$72$"), ("C", "$103$"), ("D", "$107$"), ("E", "$212$")],
        correct_option="D",
    )

    # 20 — 2001 2ª Fase Geral Q01 — N1 — dissertativa — geometria — medio
    add_item(
        20,
        "obm:2001:2ª Fase:Geral:Q01",
        "geometria",
        "Nível 1",
        "dissertativa",
        "medio",
        "capacidade_aquario_retangular_litros",
        "Volume de água em litros em um aquário retangular 50 cm × 30 cm × 40 cm preenchido até 75% da altura",
        "Altura da água = 0,75·40 = 30 cm => V_água = 50·30·30 = 45000 cm³ = 45 L; falta 25% = 15 L (total 60 L).",
        "Aquário paralelepipédico de 50 cm × 30 cm × 40 cm cheio até 75% da altura.",
        "Volume atual de água em litros (usando 1 L = 1000 cm³) e litros restantes para encher até a borda.",
        "Integrar conversão métrica cm³ ↔ litros com proporção de preenchimento.",
        "Capacidade em litros de um aquário parcialmente cheio",
        (
            "Um reservatório prismático transparente apresenta dimensões internas de $50\\,\\text{cm}$ de frente, "
            "$30\\,\\text{cm}$ de profundidade e $40\\,\\text{cm}$ de altura, estando preenchido com água até "
            "três quartos de sua altura.\n\n"
            "a) Convertendo $1\\,000\\,\\text{cm}^3 = 1\\,\\text{L}$, calcule o volume atual de água em litros.\n"
            "b) Quantos litros extras completam o reservatório até o topo?"
        ),
        "Calcule $75\\%$ da altura ($30\\,\\text{cm}$), multiplique as três dimensões em centímetros e divida por $1\\,000$ para converter em litros.",
        (
            "**a)** A lâmina de água atinge altura $0{,}75 \\times 40 = 30\\,\\text{cm}$. O volume ocupado é:\n"
            "$$V_{\\text{água}} = 50 \\times 30 \\times 30 = 45\\,000\\,\\text{cm}^3 = 45\\,\\text{litros}.$$\n\n"
            "**b)** A capacidade total do aquário é $50 \\times 30 \\times 40 = 60\\,000\\,\\text{cm}^3 = 60\\,\\text{litros}$. "
            "Portanto, ainda cabem $60 - 45 = 15\\,\\text{litros}$.\n\n"
            "**Resposta:** a) $45$ litros; b) $15$ litros."
        ),
        "v_tot = 50 * 30 * 40 // 1000\nv_agua = 50 * 30 * 30 // 1000\nRESULT = (v_agua, v_tot - v_agua)",
        "(45, 15)",
    )

    # 21 — 2001 2ª Fase Geral Q02 — N2 — dissertativa — geometria — medio (SVG)
    add_item(
        21,
        "obm:2001:2ª Fase:Geral:Q02",
        "geometria",
        "Nível 2",
        "dissertativa",
        "medio",
        "semelhanca_triangulos_razao_areas_trapezio",
        "Comprimento do segmento paralelo MN e repartição de áreas em um triângulo DEF de área 75 cm²",
        "DM/DE = 6/15 = 2/5 => MN = (2/5)·20 = 8 cm; razão de áreas = (2/5)² = 4/25 => [DMN] = 12 cm² e [MNFE] = 63 cm².",
        "Triângulo DEF com EF = 20 cm, área 75 cm² e segmento paralelo MN com DM = 6 cm e ME = 9 cm.",
        "Comprimento de MN e áreas do triângulo superior DMN e do trapézio inferior MNFE.",
        "Contrastando razão linear k = 2/5 com razão quadrática de áreas k² = 4/25.",
        "Semelhança por reta paralela e partição de áreas",
        (
            "No triângulo $DEF$ ilustrado, o segmento $MN$ é paralelo à base $EF = 20\\,\\text{cm}$, "
            "dividindo o lado $DE$ em $DM = 6\\,\\text{cm}$ e $ME = 9\\,\\text{cm}$. Sabe-se que a "
            "superfície total de $\\triangle DEF$ mede $75\\,\\text{cm}^2$.\n\n"
            "a) Utilizando a semelhança entre $\\triangle DMN$ e $\\triangle DEF$, calcule a medida de $MN$.\n"
            "b) Determine a superfície do triângulo $DMN$ e a superfície do trapézio inferior $MNFE$."
        ),
        "A razão de semelhança linear entre $\\triangle DMN$ e $\\triangle DEF$ é $k = \\dfrac{DM}{DE} = \\dfrac{6}{6 + 9} = \\dfrac{2}{5}$; a razão entre suas áreas é $k^2$.",
        (
            "**a)** Como $MN \\parallel EF$, temos $\\triangle DMN \\sim \\triangle DEF$ com razão de semelhança:\n"
            "$$k = \\frac{DM}{DE} = \\frac{6}{6 + 9} = \\frac{6}{15} = \\frac{2}{5}.$$\n"
            "Logo, $MN = \\dfrac{2}{5} \\cdot EF = \\dfrac{2}{5} \\cdot 20 = 8\\,\\text{cm}$.\n\n"
            "**b)** As áreas de figuras semelhantes obedecem ao quadrado da razão linear ($k^2 = \\frac{4}{25}$):\n"
            "$$[DMN] = \\frac{4}{25} \\cdot 75 = 12\\,\\text{cm}^2.$$\n"
            "Subtraindo da área total, o trapézio inferior mede $[MNFE] = 75 - 12 = 63\\,\\text{cm}^2$.\n\n"
            "**Resposta:** a) $MN = 8\\,\\text{cm}$; b) $[DMN] = 12\\,\\text{cm}^2$ e $[MNFE] = 63\\,\\text{cm}^2$."
        ),
        "from fractions import Fraction\nk = Fraction(6, 15)\nmn = int(k * 20)\na_dmn = int((k**2) * 75)\nRESULT = (mn, a_dmn, 75 - a_dmn)",
        "(8, 12, 63)",
        figure=QuestionFigure(
            url=fig_21,
            alt="Triângulo DEF com base EF = 20 cm e segmento paralelo MN dividindo DE em 6 cm e 9 cm",
            caption="Triângulo DEF com MN paralelo à base EF (DM = 6 cm, ME = 9 cm, EF = 20 cm).",
        ),
        figure_archetype="triangulo_reta_paralela_semelhanca",
    )

    # 22 — 2001 2ª Fase Geral Q03 — N3 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        22,
        "obm:2001:2ª Fase:Geral:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "divisibilidade_341_potencia_2_elevado_20",
        "Demonstração de que 341 (= 11 · 31) divide 2²⁰ - 1 via fatoração de diferenças de potências",
        "2²⁰ - 1 = (2⁵)⁴ - 1 múltiplo de 2⁵ - 1 = 31; e (2¹⁰)² - 1 múltiplo de 2¹⁰ - 1 = 1023 = 93·11 => como mdc(11, 31) = 1, 341 | (2²⁰ - 1).",
        "Inteiro 2²⁰ - 1 e divisor composto 341 = 11 × 31 (menor pseudoprimo de Fermat na base 2).",
        "Prova sem expansão decimal de que 31 e 11 dividem 2²⁰ - 1, concluindo 341 | (2²⁰ - 1).",
        "Explorar fatorações (2⁵)⁴ - 1 e (2¹⁰)² - 1 sobre o célebre número 341.",
        "Divisibilidade de $2^{20} - 1$ por $341$",
        (
            "O número composto $341 = 11 \\times 31$ é famoso em teoria dos números. Sem expandir $2^{20}$:\n\n"
            "a) Agrupando $2^{20} - 1 = (2^5)^4 - 1$, demonstre que $31$ divide $2^{20} - 1$.\n"
            "b) Agrupando $2^{20} - 1 = (2^{10})^2 - 1$ (e notando que $2^{10} - 1 = 1023$), demonstre "
            "que $11$ também divide $2^{20} - 1$ e conclua que $341 \\mid (2^{20} - 1)$."
        ),
        "Use a identidade $x^k - 1 = (x - 1)(x^{k-1} + \\dots + 1)$ com $x = 2^5 = 32$ no item (a) e com $x = 2^{10} = 1024$ no item (b), verificando $11 \\mid 1023$.",
        (
            "**a)** Usando a fatoração $x^4 - 1 = (x - 1)(x^3 + x^2 + x + 1)$ para $x = 2^5 = 32$:\n"
            "$$2^{20} - 1 = (2^5)^4 - 1 = (32 - 1)(32^3 + 32^2 + 32 + 1) = 31(32^3 + 32^2 + 32 + 1).$$\n"
            "Logo, $31 \\mid (2^{20} - 1)$.\n\n"
            "**b)** Pela diferença de quadrados $2^{20} - 1 = (2^{10} - 1)(2^{10} + 1) = 1023 \\cdot 1025$. "
            "Como $1023 = 11 \\times 93$, segue que $11 \\mid (2^{20} - 1)$. "
            "Sendo $11$ e $31$ primos distintos ($\\operatorname{mdc}(11, 31) = 1$), seu produto "
            "$11 \\times 31 = 341$ divide $2^{20} - 1$.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "N = 2**20 - 1\nRESULT = (N % 31 == 0, N % 11 == 0, N % 341 == 0)",
        "(True, True, True)",
    )

    # 23 — 2001 2ª Fase Geral Q04 — N1 — dissertativa — geometria — dificil
    add_item(
        23,
        "obm:2001:2ª Fase:Geral:Q04",
        "geometria",
        "Nível 1",
        "dissertativa",
        "dificil",
        "ladrilhamento_piso_retangular_mdc",
        "Revestimento exato de um piso retangular 420 cm × 300 cm com lajotas quadradas de maior lado possível via MDC",
        "Maior lado = mdc(420, 300) = 60 cm; quantidade mínima = (420/60) × (300/60) = 7 × 5 = 35 lajotas.",
        "Piso retangular de 420 cm por 300 cm a revestir com lajotas quadradas inteiras e idênticas.",
        "Maior lado possível de cada lajota quadrada e número mínimo de lajotas necessárias.",
        "Conectar geometria de pavimentação sem cortes ao cálculo de MDC.",
        "Pavimentação retangular com lajotas quadradas máximas",
        (
            "Uma sala retangular de $420\\,\\text{cm} \\times 300\\,\\text{cm}$ receberá placas quadradas "
            "idênticas assentadas sem recortes e sem folgas, adotando-se a maior aresta inteira admissível.\n\n"
            "a) Empregando o máximo divisor comum, determine a aresta máxima de cada placa.\n"
            "b) Calcule quantas placas são necessárias no mínimo para revestir toda a sala."
        ),
        "Para encaixar exatamente sem cortes nas duas direções, o lado $L$ da lajota deve dividir simultaneamente $420$ e $300$; o maior $L$ é $\\operatorname{mdc}(420, 300)$.",
        (
            "**a)** Para que um número inteiro de lajotas quadradas de lado $L$ preencha exatamente "
            "tanto o comprimento quanto a largura, $L$ deve ser divisor comum de $420$ e $300$. "
            "O maior lado possível é $L = \\operatorname{mdc}(420, 300) = 60\\,\\text{cm}$ "
            "(pois $420 = 60 \\times 7$ e $300 = 60 \\times 5$, com $\\operatorname{mdc}(7, 5) = 1$).\n\n"
            "**b)** Com lajotas de $60\\,\\text{cm} \\times 60\\,\\text{cm}$, cabem $\\dfrac{420}{60} = 7$ "
            "lajotas no comprimento e $\\dfrac{300}{60} = 5$ na largura, totalizando:\n"
            "$$7 \\times 5 = 35\\text{ lajotas.}$$\n\n"
            "**Resposta:** a) Lado $60\\,\\text{cm}$; b) $35$ lajotas."
        ),
        "import math\nL = math.gcd(420, 300)\nqty = (420 // L) * (300 // L)\nRESULT = (L, qty)",
        "(60, 35)",
    )

    # 24 — 2001 2ª Fase Geral Q05 — N2 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        24,
        "obm:2001:2ª Fase:Geral:Q05",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "dificil",
        "soma_cinco_inteiros_consecutivos",
        "Demonstração de que a soma de cinco inteiros consecutivos é sempre múltipla de 5 e determinação dos termos para soma 135",
        "Escrevendo (m-2)+(m-1)+m+(m+1)+(m+2) = 5m, a soma é sempre 5m; 5m = 135 => m = 27 => {25, 26, 27, 28, 29}.",
        "Cinco números inteiros consecutivos cuja soma totaliza 135.",
        "Prova geral de divisibilidade por 5 e lista exata dos cinco inteiros para soma 135.",
        "Usar parametrização centrada no termo médio m para cancelar os desvios ±1 e ±2.",
        "Simetria na soma de cinco inteiros consecutivos",
        (
            "a) Representando cinco inteiros consecutivos de forma simétrica em torno do termo central $m$, "
            "prove que sua soma é sempre divisível por $5$ e coincide com $5m$.\n"
            "b) Encontre os cinco inteiros consecutivos cuja soma vale exatamente $135$."
        ),
        "Chame os cinco números de $m - 2,\\; m - 1,\\; m,\\; m + 1,\\; m + 2$ e some-os.",
        (
            "**a)** Escrevendo os cinco inteiros consecutivos em torno do elemento central $m$:\n"
            "$$(m - 2) + (m - 1) + m + (m + 1) + (m + 2) = 5m,$$\n"
            "pois $-2 + 2 = 0$ e $-1 + 1 = 0$. Portanto, a soma é sempre um múltiplo exato de $5$.\n\n"
            "**b)** Igualando $5m = 135$, obtemos o termo central $m = \\dfrac{135}{5} = 27$. "
            "Logo, os cinco inteiros consecutivos são $25, 26, 27, 28$ e $29$.\n\n"
            "**Resposta:** a) Demonstrado; b) $25, 26, 27, 28, 29$."
        ),
        "m = 135 // 5\nseq = [m-2, m-1, m, m+1, m+2]\nassert sum(seq) == 135\nRESULT = seq",
        "[25, 26, 27, 28, 29]",
    )

    # 25 — 2001 2ª Fase Geral Q06 — N3 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        25,
        "obm:2001:2ª Fase:Geral:Q06",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "mersenne_composto_expoente_composto",
        "Prova de que 2^n - 1 é composto sempre que o expoente n é composto, com fatoração de 2¹⁵ - 1",
        "Se n = ab (a, b >= 2), 2^{ab} - 1 = (2^a - 1)(2^{a(b-1)} + ... + 1) com ambos fatores > 1; para n = 15, fatores 2³ - 1 = 7 e 2⁵ - 1 = 31 => 32767 = 7 · 31 · 151.",
        "Número de Mersenne M_n = 2^n - 1 para expoente composto n = ab (a, b >= 2).",
        "Prova de que M_n é composto quando n é composto e fatoração prima completa de 2¹⁵ - 1 = 32767.",
        "Conectar a condição necessária de primalidade do expoente nos números de Mersenne à fatoração explícita de M_15.",
        "Números de Mersenne com expoente composto",
        (
            "Os números da forma $M_n = 2^n - 1$ são conhecidos como *números de Mersenne*.\n\n"
            "a) Prove que, se $n = a \\cdot b$ é um inteiro composto (com $a \\ge 2$ e $b \\ge 2$), então "
            "$2^n - 1$ é obrigatoriamente um número composto (fatorando $(2^a)^b - 1$).\n"
            "b) Aplicando essa fatoração a $M_{15} = 2^{15} - 1 = 32\\,767$, exiba dois divisores primos "
            "imediatos de $M_{15}$ e complete sua decomposição em fatores primos."
        ),
        "Escreva $2^{ab} - 1 = (2^a - 1)\\bigl((2^a)^{b-1} + (2^a)^{b-2} + \\dots + 1\\bigr)$ e mostre que ambos os fatores são maiores que $1$; em $n = 15 = 3 \\times 5$, obtenha $2^3 - 1 = 7$ e $2^5 - 1 = 31$.",
        (
            "**a)** Sendo $n = ab$ com $a \\ge 2$ e $b \\ge 2$, fazemos $x = 2^a \\ge 4$:\n"
            "$$2^{ab} - 1 = x^b - 1 = (x - 1)(x^{b-1} + x^{b-2} + \\dots + x + 1).$$\n"
            "Como $x - 1 = 2^a - 1 \\ge 3 > 1$ e o segundo fator é pelo menos $x + 1 \\ge 5 > 1$, "
            "$2^n - 1$ é produto de dois inteiros maiores que $1$, sendo portanto composto.\n\n"
            "**b)** Como $15 = 3 \\times 5$, tanto $2^3 - 1 = 7$ quanto $2^5 - 1 = 31$ dividem $M_{15} = 32\\,767$. "
            "Como $7 \\times 31 = 217$, dividindo $32\\,767 \\div 217 = 151$ (que é primo, pois não é divisível "
            "por $2, 3, 5, 7, 11$ e $13^2 > 151$). Logo, $2^{15} - 1 = 7 \\times 31 \\times 151$.\n\n"
            "**Resposta:** a) Demonstrado; b) $32\\,767 = 7 \\times 31 \\times 151$."
        ),
        "import sympy as sp\nRESULT = sorted(sp.factorint(2**15 - 1).keys())",
        "[7, 31, 151]",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (19 objetivas + 6 dissertativas).")


if __name__ == "__main__":
    main()
