"""Gera o lote final da OBM: obm_b16 (19 dissertativas + 2 SVGs formais -> OBM 100%)."""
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

BATCH_ID = "obm_b16"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_losango_diagonais_inraio() -> str:
    """Diagrama formal: losango ABCD com diagonais AC = 24 cm, BD = 10 cm e perpendicular OH ao lado AB."""
    svg = EditorialSvg(
        380,
        240,
        aria_label="Losango ABCD com diagonais perpendiculares AC = 24 cm e BD = 10 cm se cruzando em O, com a altura OH traçada perpendicularmente ao lado AB",
        bg=T["bg"],
    )
    # Centro O em (190, 118); meia-diagonal horizontal = 132 px (12 cm * 11), vertical = 55 px (5 cm * 11)
    cx, cy = 190.0, 118.0
    dx, dy = 132.0, 55.0
    pA = (cx - dx, cy)  # esquerda
    pB = (cx, cy - dy)  # topo
    pC = (cx + dx, cy)  # direita
    pD = (cx, cy + dy)  # base
    pO = (cx, cy)

    # Projeção H de O sobre o segmento AB
    # AB vetor = (dx, -dy); t = ((O-A)·(B-A)) / |B-A|^2 = dx^2 / (dx^2 + dy^2)
    t = (dx * dx) / (dx * dx + dy * dy)
    pH = (pA[0] + t * dx, pA[1] - t * dy)

    svg.polygon(
        [pA, pB, pC, pD],
        fill=T["primary_soft"],
        fill_opacity=0.55,
        stroke=T["ink"],
        stroke_width=2.2,
    )
    # Diagonais
    svg.line(pA[0], pA[1], pC[0], pC[1], stroke=T["muted"], stroke_width=1.5, dash="5,4")
    svg.line(pB[0], pB[1], pD[0], pD[1], stroke=T["muted"], stroke_width=1.5, dash="5,4")
    # Altura OH
    svg.line(pO[0], pO[1], pH[0], pH[1], stroke=T["accent"], stroke_width=2.2)

    # Ângulo reto em O (quadrante superior direito)
    ra = 10.0
    svg.line(cx + ra, cy, cx + ra, cy - ra, stroke=T["muted"], stroke_width=1.3)
    svg.line(cx, cy - ra, cx + ra, cy - ra, stroke=T["muted"], stroke_width=1.3)

    for p in [pA, pB, pC, pD, pO, pH]:
        svg.circle(p[0], p[1], 3.4, fill=T["ink"], stroke="none")

    svg.text(pA[0] - 12, pA[1] + 5, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pB[0], pB[1] - 12, "B", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pC[0] + 12, pC[1] + 5, "C", size=14, weight=700, fill=T["ink"])
    svg.text(pD[0], pD[1] + 20, "D", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(cx + 12, cy + 16, "O", size=13, weight=700, fill=T["ink"])
    svg.text(pH[0] - 8, pH[1] - 10, "H", size=13, weight=700, fill=T["accent"], anchor="end")

    # Cotas das meias-diagonais
    svg.text(cx + dx / 2, cy - 8, "12 cm", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text(cx + 14, cy + dy / 2 + 4, "5 cm", size=12, weight=700, fill=T["primary"])
    svg.text((cx + pH[0]) / 2 + 10, (cy + pH[1]) / 2 + 8, "h", size=13, weight=700, fill=T["accent"])

    fname = "obm-b16-06-losango-diagonais-altura.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_semicirculo_triangulo_inscrito() -> str:
    """Diagrama formal: semicírculo de diâmetro AB = 10 cm com triângulo retângulo ABC (AC = 6, BC = 8) e altura CH."""
    svg = EditorialSvg(
        380,
        240,
        aria_label="Semicírculo de diâmetro AB = 10 cm contendo o triângulo retângulo inscrito ABC com AC = 6 cm, BC = 8 cm e altura CH sobre o diâmetro",
        bg=T["bg"],
    )
    # Diâmetro AB: 240 px (1 cm = 24 px), de A(70, 184) até B(310, 184), centro O(190, 184), R = 120 px
    xA, y0 = 70.0, 184.0
    R = 120.0
    cx, cy = xA + R, y0
    xB = xA + 2 * R
    # AH = 3.6 cm = 86.4 px; CH = 4.8 cm = 115.2 px
    xC = xA + 3.6 * 24.0
    yC = y0 - 4.8 * 24.0
    pA, pB, pC, pH, pO = (xA, y0), (xB, y0), (xC, yC), (xC, y0), (cx, cy)

    # Semicírculo preenchido suavemente (mostrando região externa ao triângulo)
    arc_d = f"M {xA:.1f} {y0:.1f} A {R:.1f} {R:.1f} 0 0 1 {xB:.1f} {y0:.1f} Z"
    svg.path(arc_d, fill=T["accent_soft"], fill_opacity=0.8, stroke=T["primary"], stroke_width=2.0)

    # Triângulo ABC por cima (fundo limpo)
    svg.polygon([pA, pB, pC], fill=T["bg"], stroke=T["ink"], stroke_width=2.2)

    # Altura CH tracejada
    svg.line(pC[0], pC[1], pH[0], pH[1], stroke=T["primary"], stroke_width=1.7, dash="5,4")

    # Símbolo de ângulo reto em H
    ra = 10.0
    svg.line(pH[0] + ra, pH[1], pH[0] + ra, pH[1] - ra, stroke=T["primary"], stroke_width=1.3)
    svg.line(pH[0], pH[1] - ra, pH[0] + ra, pH[1] - ra, stroke=T["primary"], stroke_width=1.3)

    for p in [pA, pB, pC, pH, pO]:
        svg.circle(p[0], p[1], 3.4, fill=T["ink"], stroke="none")

    svg.text(pA[0] - 12, pA[1] + 5, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pB[0] + 12, pB[1] + 5, "B", size=14, weight=700, fill=T["ink"])
    svg.text(pC[0] - 6, pC[1] - 12, "C", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pH[0], pH[1] + 18, "H", size=13, weight=700, fill=T["primary"], anchor="middle")
    svg.text(pO[0], pO[1] + 18, "O", size=13, weight=700, fill=T["ink"], anchor="middle")

    # Cotas
    svg.text((pA[0] + pC[0]) / 2 - 14, (pA[1] + pC[1]) / 2 - 4, "6 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((pB[0] + pC[0]) / 2 + 12, (pB[1] + pC[1]) / 2 - 6, "8 cm", size=12, weight=700, fill=T["ink"])
    svg.text(pH[0] + 12, (pC[1] + pH[1]) / 2 + 4, "h", size=13, weight=700, fill=T["primary"])
    svg.text(cx, y0 + 38, "diâmetro AB = 10 cm", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b16-10-semicirculo-triangulo-inscrito.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_06 = build_svg_losango_diagonais_inraio()
    fig_10 = build_svg_semicirculo_triangulo_inscrito()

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

    # 01 — 1999 2ª Fase Nível 3 Q02 — geometria — medio
    add_item(
        1,
        "obm:1999:2ª Fase:Nível 3:Q02",
        "geometria",
        "Nível 3",
        "dissertativa",
        "medio",
        "equacao_circunferencia_extremos_diametro",
        "Construção da equação reduzida da circunferência de diâmetro A(1, -2) a B(7, 6) e teste de pertinência de P(7, -2)",
        "Centro C = ((1+7)/2, (-2+6)/2) = (4, 2); raio R = sqrt((7-4)² + (6-2)²) = 5 => (x-4)² + (y-2)² = 25; em P(7,-2): 3² + (-4)² = 25 (pertence).",
        "Extremidades de um diâmetro em coordenadas cartesianas: A(1, -2) e B(7, 6).",
        "Centro, raio, equação reduzida da circunferência e verificação analítica se P(7, -2) está sobre a curva.",
        "Integrar ponto médio, distância euclidiana e equação reduzida no plano cartesiano.",
        "Circunferência definida pelas extremidades de um diâmetro",
        (
            "No plano cartesiano, os pontos $A(1, -2)$ e $B(7, 6)$ são as extremidades opostas de um diâmetro "
            "de certa circunferência $\\lambda$.\n\n"
            "a) Obtenha o centro $C$, o raio $R$ e a equação reduzida $(x - x_0)^2 + (y - y_0)^2 = R^2$ de $\\lambda$.\n"
            "b) Verifique algebricamente se o ponto $P(7, -2)$ pertence à curva $\\lambda$."
        ),
        "O centro $C$ é o ponto médio de $AB$, e o raio $R$ é metade da distância $AB$ (ou diretamente a distância $CB$).",
        (
            "**a)** O centro é o ponto médio de $AB$:\n"
            "$$C = \\left(\\frac{1 + 7}{2},\\; \\frac{-2 + 6}{2}\\right) = (4, 2).$$\n"
            "O raio é a distância de $C(4, 2)$ a $B(7, 6)$:\n"
            "$$R = \\sqrt{(7 - 4)^2 + (6 - 2)^2} = \\sqrt{9 + 16} = 5.$$\n"
            "Assim, a equação reduzida de $\\lambda$ é $(x - 4)^2 + (y - 2)^2 = 25$.\n\n"
            "**b)** Substituindo $P(7, -2)$ na equação: $(7 - 4)^2 + (-2 - 2)^2 = 3^2 + (-4)^2 = 9 + 16 = 25$. "
            "Como a igualdade é satisfeita, **$P(7, -2)$ pertence a $\\lambda$**.\n\n"
            "**Resposta:** a) $C(4, 2)$, $R = 5$ e $(x - 4)^2 + (y - 2)^2 = 25$; b) Sim, pertence."
        ),
        "cx, cy = (1 + 7) // 2, (-2 + 6) // 2\nr2 = (7 - cx)**2 + (6 - cy)**2\npert = ((7 - cx)**2 + (-2 - cy)**2 == r2)\nRESULT = ((cx, cy), r2, pert)",
        "((4, 2), 25, True)",
    )

    # 02 — 1999 2ª Fase Nível 3 Q03 — teoria-dos-numeros — dificil
    add_item(
        2,
        "obm:1999:2ª Fase:Nível 3:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "identidade_bezout_algoritmo_estendido_17_11",
        "Obtenção de coeficientes de Bézout para 17x + 11y = 1 pelo algoritmo estendido de Euclides e parametrização geral",
        "17 = 1·11 + 6, 11 = 1·6 + 5, 6 = 1·5 + 1 => 1 = 2·17 - 3·11; geral: x = 2 + 11t, y = -3 - 17t; menor x > 20 ocorre em t = 2: (24, -37).",
        "Equação diofantina linear 17x + 11y = 1 com coeficientes coprimos 17 e 11.",
        "Solução particular (x₀, y₀) via retrosubstituição de Euclides e menor par com x > 20.",
        "Construir explicitamente a combinação linear de Bézout e parametrizar toda a família de soluções.",
        "Identidade de Bézout e parametrização de $17x + 11y = 1$",
        (
            "Considere a equação linear sobre os inteiros $17x + 11y = 1$.\n\n"
            "a) Execute as divisões sucessivas entre $17$ e $11$ e faça a retrosubstituição para exibir um "
            "par particular de inteiros $(x_0, y_0)$ que satisfaça $17x_0 + 11y_0 = 1$.\n"
            "b) Escreva a fórmula geral das soluções $(x, y)$ em função do parâmetro $t \\in \\mathbb{Z}$ e "
            "indique o menor par com $x > 20$."
        ),
        "As divisões são $17 = 1 \\cdot 11 + 6$, $11 = 1 \\cdot 6 + 5$ e $6 = 1 \\cdot 5 + 1$; isole os restos de baixo para cima e some múltiplos de $(11, -17)$.",
        (
            "**a)** Pelas divisões sucessivas: $6 = 17 - 11$, $5 = 11 - 6$ e $1 = 6 - 5$. Retrosubstituindo:\n"
            "$$1 = 6 - (11 - 6) = 2(6) - 11 = 2(17 - 11) - 11 = 2(17) - 3(11).$$\n"
            "Assim, um par particular é $(x_0, y_0) = (2, -3)$.\n\n"
            "**b)** A família completa é dada por $x = 2 + 11t$ e $y = -3 - 17t$ ($t \\in \\mathbb{Z}$). "
            "Impondo $2 + 11t > 20 \\implies 11t > 18$, o menor inteiro é $t = 2$, fornecendo $x = 24$ e "
            "$y = -3 - 34 = -37$ (verificação: $17 \\cdot 24 + 11(-37) = 408 - 407 = 1$).\n\n"
            "**Resposta:** a) $(2, -3)$; b) $(2 + 11t, -3 - 17t)$ e par $(24, -37)$."
        ),
        "assert 17*2 + 11*(-3) == 1\nt = next(k for k in range(10) if 2 + 11*k > 20)\nRESULT = ((2, -3), (2 + 11*t, -3 - 17*t))",
        "((2, -3), (24, -37))",
    )

    # 03 — 1999 2ª Fase Nível 3 Q04 — teoria-dos-numeros — dificil
    add_item(
        3,
        "obm:1999:2ª Fase:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "residuos_quadraticos_modulo_4_soma_dois_quadrados",
        "Demonstração modular (mod 4) de que x² + y² = 2027 não possui solução em inteiros",
        "x ≡ 0, 2 (mod 4) => x² ≡ 0; x ≡ 1, 3 (mod 4) => x² ≡ 1 => x² + y² ∈ {0, 1, 2} (mod 4), jamais 3; como 2027 = 4·506 + 3 ≡ 3 (mod 4), não há solução.",
        "Equação diofantina x² + y² = 2027 sobre os inteiros.",
        "Restos possíveis de um quadrado perfeito módulo 4 e prova de impossibilidade para x² + y² = 2027.",
        "Usar obstrução local módulo 4 para descartar infinitos candidatos em duas linhas.",
        "Obstrução módulo $4$ na soma de dois quadrados",
        (
            "Deseja-se investigar se existem inteiros $x$ e $y$ satisfazendo a equação $x^2 + y^2 = 2027$.\n\n"
            "a) Mostre que o quadrado de qualquer inteiro é congruente a $0$ ou a $1$ módulo $4$ "
            "(separando os casos par $2k$ e ímpar $2k + 1$).\n"
            "b) Com base em (a), liste os restos possíveis de $x^2 + y^2$ módulo $4$ e demonstre que a equação "
            "$x^2 + y^2 = 2027$ não admite solução inteira."
        ),
        "Expanda $(2k)^2 = 4k^2$ e $(2k + 1)^2 = 4(k^2 + k) + 1$; depois verifique qual resto $2027$ deixa ao ser dividido por $4$.",
        (
            "**a)** Todo inteiro é par ($2k$) ou ímpar ($2k + 1$):\n"
            "- $(2k)^2 = 4k^2 \\equiv 0 \\pmod{4}$;\n"
            "- $(2k + 1)^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1 \\equiv 1 \\pmod{4}$.\n"
            "Logo, todo quadrado perfeito é congruente a $0$ ou $1$ módulo $4$.\n\n"
            "**b)** Somando dois restos de $\\{0, 1\\}$, temos $x^2 + y^2 \\equiv 0, 1 \\text{ ou } 2 \\pmod{4}$, "
            "jamais $3 \\pmod{4}$. Entretanto, $2027 = 4 \\times 506 + 3 \\equiv 3 \\pmod{4}$. "
            "Portanto, a equação **não possui solução inteira**.\n\n"
            "**Resposta:** a) Restos $0$ ou $1$; b) Sem solução inteira, pois $2027 \\equiv 3 \\pmod{4}$."
        ),
        "sq_mod4 = sorted({(x*x) % 4 for x in range(4)})\nsum_mod4 = sorted({(a + b) % 4 for a in sq_mod4 for b in sq_mod4})\nRESULT = (sq_mod4, sum_mod4, 2027 % 4 not in sum_mod4)",
        "([0, 1], [0, 1, 2], True)",
    )

    # 04 — 1999 2ª Fase Nível 3 Q05 — probabilidade-estatistica — dificil
    add_item(
        4,
        "obm:1999:2ª Fase:Nível 3:Q05",
        "probabilidade-estatistica",
        "Nível 3",
        "dissertativa",
        "dificil",
        "esperanca_maximo_dois_dados_tetraedricos",
        "Distribuição de probabilidade e valor esperado do máximo M = max(X, Y) no lançamento de dois dados tetraédricos (1 a 4)",
        "16 pares equiprováveis: P(M=1)=1/16, P(M=2)=3/16, P(M=3)=5/16, P(M=4)=7/16; E[M] = (1+6+15+28)/16 = 50/16 = 25/8 = 3,125.",
        "Dois dados honestos de 4 faces numeradas de 1 a 4 lançados simultaneamente; variável M = maior valor obtido.",
        "Probabilidade de cada valor de M em {1, 2, 3, 4} e valor esperado E[M].",
        "Explorar a progressão dos números ímpares (1, 3, 5, 7) nas camadas L da grade 4×4.",
        "Esperança matemática do máximo em dados tetraédricos",
        (
            "Dois dados piramidais (tetraedros regulares) equilibrados trazem os números $1$, $2$, $3$ e $4$ "
            "gravados em suas quatro faces e são lançados juntos. Define-se a variável aleatória $M$ como o "
            "**maior** dos dois números sorteados (ou o valor comum, quando ambos coincidem).\n\n"
            "a) Contando os $16$ pares ordenados equiprováveis, determine a probabilidade $P(M = k)$ para cada "
            "$k \\in \\{1, 2, 3, 4\\}$.\n"
            "b) Calcule o valor esperado (esperança matemática) $E[M] = \\sum_{k=1}^{4} k \\cdot P(M = k)$."
        ),
        "Na grade $4 \\times 4$, o número de pares com máximo $k$ é $k^2 - (k - 1)^2 = 2k - 1$: $1, 3, 5$ e $7$ casos.",
        (
            "**a)** Entre os $4 \\times 4 = 16$ resultados equiprováveis, a quantidade de pares com máximo $k$ é "
            "$2k - 1$:\n"
            "- $P(M = 1) = \\dfrac{1}{16}$; $P(M = 2) = \\dfrac{3}{16}$; $P(M = 3) = \\dfrac{5}{16}$; "
            "$P(M = 4) = \\dfrac{7}{16}$.\n\n"
            "**b)** Calculando a esperança matemática:\n"
            "$$E[M] = \\frac{1(1) + 2(3) + 3(5) + 4(7)}{16} = \\frac{1 + 6 + 15 + 28}{16} = \\frac{50}{16} = \\frac{25}{8} = 3{,}125.$$\n\n"
            "**Resposta:** a) $\\frac{1}{16}, \\frac{3}{16}, \\frac{5}{16}, \\frac{7}{16}$; b) $E[M] = \\dfrac{25}{8} = 3{,}125$."
        ),
        "from fractions import Fraction\ncounts = [sum(1 for i in range(1,5) for j in range(1,5) if max(i,j)==k) for k in range(1,5)]\nE = Fraction(sum((k+1)*c for k, c in enumerate(counts)), 16)\nRESULT = (counts, E)",
        "([1, 3, 5, 7], Fraction(25, 8))",
    )

    # 05 — 1999 2ª Fase Nível 3 Q06 — probabilidade-estatistica — dificil
    add_item(
        5,
        "obm:1999:2ª Fase:Nível 3:Q06",
        "probabilidade-estatistica",
        "Nível 3",
        "dissertativa",
        "dificil",
        "teorema_de_bayes_controle_qualidade_sensores",
        "Aplicação do Teorema de Bayes em inspeção de lote de 10.000 microchips com 1% de defeituosos e 95% de acurácia do sensor",
        "Em 10.000 chips: 100 defeituosos (95 alarmes) e 9.900 bons (495 falsos alarmes) => 590 alarmes totais => P(defeituoso | alarme) = 95/590 = 19/118.",
        "Lote de 10.000 microchips com taxa real de 1% de falhas; sensor acerta 95% dos defeituosos e dá 5% de falso positivo nos bons.",
        "Número esperado de alarmes verdadeiros, falsos e totais no lote, e probabilidade condicional P(defeituoso | alarme).",
        "Ilustrar o paradoxo da taxa-base usando frequências naturais em 10.000 unidades.",
        "Teorema de Bayes e taxa-base em inspeção industrial",
        (
            "Em uma linha de microchips, $1\\%$ das peças produzidas apresenta defeito interno. Um equipamento "
            "automático de triagem aciona o alarme para $95\\%$ das peças realmente defeituosas, mas também gera "
            "falso alarme em $5\\%$ das peças perfeitas.\n\n"
            "a) Considerando um lote representativo de $10\\,000$ microchips, calcule quantos acionam o alarme "
            "sendo defeituosos, quantos acionam o alarme sendo perfeitos e o total de alarmes disparados.\n"
            "b) Se um microchip sorteado ao acaso disparou o alarme, calcule em forma fracionária reduzida "
            "a chance condicional de ele realmente ser defeituoso."
        ),
        "Em $10\\,000$ peças, há $100$ defeituosas e $9\\,900$ perfeitas; aplique $95\\%$ sobre $100$ e $5\\%$ sobre $9\\,900$.",
        (
            "**a)** No lote de $10\\,000$ microchips, há $100$ defeituosos e $9\\,900$ perfeitos:\n"
            "- Alarmes verdadeiros (defeituosos): $95\\%$ de $100 = 95$;\n"
            "- Alarmes falsos (perfeitos): $5\\%$ de $9\\,900 = 495$;\n"
            "- Total de alarmes disparados: $95 + 495 = 590$.\n\n"
            "**b)** Pelo Teorema de Bayes (restringindo o espaço amostral aos $590$ alarmes):\n"
            "$$P(\\text{defeituoso} \\mid \\text{alarme}) = \\frac{95}{590} = \\frac{19}{118} \\approx 16{,}1\\%.$$\n\n"
            "**Resposta:** a) $95$ verdadeiros, $495$ falsos e $590$ no total; b) $\\dfrac{19}{118}$."
        ),
        "from fractions import Fraction\ntp = 95\nfp = 9900 * 5 // 100\ntot = tp + fp\nRESULT = (tp, fp, tot, Fraction(tp, tot))",
        "(95, 495, 590, Fraction(19, 118))",
    )

    # 06 — 1999 3ª Fase Nível 1 Q01 — geometria — medio (SVG)
    add_item(
        6,
        "obm:1999:3ª Fase:Nível 1:Q01",
        "geometria",
        "Nível 1",
        "dissertativa",
        "medio",
        "losango_diagonais_10_24_altura_inraio",
        "Cálculo do lado, da área e da distância perpendicular OH do centro ao lado AB em um losango de diagonais 24 cm e 10 cm",
        "Meias-diagonais 12 e 5 => lado AB = sqrt(12² + 5²) = 13 cm; área = (24·10)/2 = 120 cm²; em ΔAOB (área 30): 13·h/2 = 30 => h = 60/13 cm.",
        "Losango ABCD com diagonais perpendiculares AC = 24 cm e BD = 10 cm se cruzando em O.",
        "Comprimento do lado AB, superfície total do losango e distância perpendicular h = OH do centro O ao lado AB.",
        "Usar dupla contagem da área do triângulo retângulo AOB (catetos 5 e 12 vs hipotenusa 13 e altura h).",
        "Lado, superfície e altura interna de um losango",
        (
            "Uma placa em formato de losango $ABCD$ tem diagonais ortogonais $AC = 24\\,\\text{cm}$ e "
            "$BD = 10\\,\\text{cm}$, que se interceptam no ponto central $O$. A altura $OH$ liga "
            "perpendicularmente o centro $O$ ao lado $AB$.\n\n"
            "a) Determine a medida de cada aresta lateral do losango e sua superfície total.\n"
            "b) Comparando duas expressões equivalentes para a área do triângulo retângulo $AOB$, obtenha "
            "o valor fracionário de $h = OH$ (que coincide com o raio do círculo inscrito no losango)."
        ),
        "As meias-diagonais medem $12\\,\\text{cm}$ e $5\\,\\text{cm}$, formando o triângulo pitagórico $5$-$12$-$13$; iguale $\\dfrac{12 \\times 5}{2} = \\dfrac{13 \\cdot h}{2}$.",
        (
            "**a)** As meias-diagonais medem $OA = 12\\,\\text{cm}$ e $OB = 5\\,\\text{cm}$. No triângulo retângulo $AOB$:\n"
            "$$AB = \\sqrt{12^2 + 5^2} = \\sqrt{144 + 25} = 13\\,\\text{cm}.$$\n"
            "A superfície do losango vale $\\dfrac{24 \\times 10}{2} = 120\\,\\text{cm}^2$.\n\n"
            "**b)** A área de $\\triangle AOB$ vale tanto $\\dfrac{12 \\times 5}{2} = 30\\,\\text{cm}^2$ quanto "
            "$\\dfrac{AB \\cdot h}{2} = \\dfrac{13h}{2}$. Igualando:\n"
            "$$\\frac{13h}{2} = 30 \\implies h = \\frac{60}{13}\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $AB = 13\\,\\text{cm}$ e $120\\,\\text{cm}^2$; b) $h = \\dfrac{60}{13}\\,\\text{cm}$."
        ),
        "import math\nfrom fractions import Fraction\nab = math.isqrt(12**2 + 5**2)\narea = 24 * 10 // 2\nh = Fraction(12 * 5, ab)\nRESULT = (ab, area, h)",
        "(13, 120, Fraction(60, 13))",
        figure=QuestionFigure(
            url=fig_06,
            alt="Losango ABCD de diagonais 24 cm e 10 cm com centro O e altura OH perpendicular ao lado AB",
            caption="Losango ABCD com meias-diagonais 12 cm e 5 cm e segmento perpendicular OH.",
        ),
        figure_archetype="losango_diagonais_inraio",
    )

    # 07 — 1999 3ª Fase Nível 1 Q02 — teoria-dos-numeros — medio
    add_item(
        7,
        "obm:1999:3ª Fase:Nível 1:Q02",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "medio",
        "prova_dos_noves_deteccao_erro_produto",
        "Uso da congruência módulo 9 (prova dos noves) para detectar erro de cálculo na multiplicação 1234 × 5678",
        "1234 ≡ 1+2+3+4 = 10 ≡ 1 (mod 9); 5678 ≡ 26 ≡ 8 (mod 9) => produto ≡ 1·8 = 8 (mod 9); 7006642 tem soma 25 ≡ 7 != 8 (errado); correto = 7006652.",
        "Multiplicação 1234 × 5678 e resultado candidato 7.006.642.",
        "Resto módulo 9 previsto para o produto e justificativa sem efetuar a conta de por que 7.006.642 está errado.",
        "Aplicar congruência módulo 9 como detector instantâneo de erro aritmético.",
        "Detecção de erro aritmético pela prova dos noves",
        (
            "Um aluno efetuou manualmente a multiplicação $1\\,234 \\times 5\\,678$ e obteve o resultado "
            "$7\\,006\\,642$, suspeitando de que cometeu um deslize em algum algarismo.\n\n"
            "a) Somando os algarismos de cada fator, encontre os restos de $1\\,234$ e de $5\\,678$ na divisão "
            "por $9$ e preveja qual deve ser o resto do produto exato módulo $9$.\n"
            "b) Sem armar a multiplicação completa, prove pela congruência módulo $9$ que $7\\,006\\,642$ está "
            "incorreto e determine qual algarismo deveria substituir o $4$ na casa das dezenas (sabendo que "
            "apenas essa casa foi errada)."
        ),
        "Todo número é congruente à soma de seus dígitos módulo $9$; compare o resto do produto esperado com o resto de $7\\,006\\,642$.",
        (
            "**a)** Pelas somas dos algarismos módulo $9$:\n"
            "- $1\\,234 \\equiv 1 + 2 + 3 + 4 = 10 \\equiv 1 \\pmod{9}$;\n"
            "- $5\\,678 \\equiv 5 + 6 + 7 + 8 = 26 \\equiv 8 \\pmod{9}$.\n"
            "Portanto, o produto exato deve satisfazer $1\\,234 \\times 5\\,678 \\equiv 1 \\times 8 = 8 \\pmod{9}$.\n\n"
            "**b)** Para o candidato $7\\,006\\,642$, a soma dos dígitos é $7 + 0 + 0 + 6 + 6 + 4 + 2 = 25 \\equiv 7 \\pmod{9} \\ne 8$, "
            "o que comprova o erro. Para subir o resto de $7$ para $8$ módulo $9$ alterando apenas a dezena, "
            "basta aumentar o dígito $4$ em $1$ unidade, trocando-o por **$5$** (produto real: $7\\,006\\,652$).\n\n"
            "**Resposta:** a) Restos $1$, $8$ e produto $\\equiv 8 \\pmod{9}$; b) Incorreto; trocar $4$ por $5$."
        ),
        "p = 1234 * 5678\nRESULT = (1234 % 9, 5678 % 9, p % 9, 7006642 % 9, p)",
        "(1, 8, 8, 7, 7006652)",
    )

    # 08 — 1999 3ª Fase Nível 1 Q03 — algebra — dificil
    add_item(
        8,
        "obm:1999:3ª Fase:Nível 1:Q03",
        "algebra",
        "Nível 1",
        "dissertativa",
        "dificil",
        "sistema_ciclico_pesos_tres_malas",
        "Resolução de sistema linear cíclico (a + b = 17, b + c = 21, c + a = 24) somando todas as equações",
        "2(a + b + c) = 17 + 21 + 24 = 62 => a + b + c = 31 => c = 14, a = 10, b = 7.",
        "Três malas pesadas aos pares: A+B = 17 kg, B+C = 21 kg e C+A = 24 kg.",
        "Massa conjunta das três malas (A + B + C) e massa individual de cada uma.",
        "Explorar simetria cíclica evitando substituições longas.",
        "Pesagem aos pares e sistema linear cíclico",
        (
            "Em um aeroporto, três malas etiquetadas por $A$, $B$ e $C$ foram colocadas sobre uma balança "
            "sempre duas de cada vez, registrando os seguintes totais:\n"
            "- $A$ e $B$ juntas pesam $17\\,\\text{kg}$;\n"
            "- $B$ e $C$ juntas pesam $21\\,\\text{kg}$;\n"
            "- $C$ e $A$ juntas pesam $24\\,\\text{kg}$.\n\n"
            "a) Somando os três registros de pesagem, descubra quanto pesam as três malas juntas ($A + B + C$).\n"
            "b) Subtraindo cada registro original do total obtido em (a), encontre a massa exata de cada mala."
        ),
        "Ao somar $(A + B) + (B + C) + (C + A)$, cada mala aparece exatamente duas vezes ($2A + 2B + 2C$).",
        (
            "**a)** Somando as três equações:\n"
            "$$2(A + B + C) = 17 + 21 + 24 = 62 \\implies A + B + C = 31\\,\\text{kg}.$$\n\n"
            "**b)** Subtraindo cada par do total $31\\,\\text{kg}$:\n"
            "- $C = 31 - (A + B) = 31 - 17 = 14\\,\\text{kg}$;\n"
            "- $A = 31 - (B + C) = 31 - 21 = 10\\,\\text{kg}$;\n"
            "- $B = 31 - (C + A) = 31 - 24 = 7\\,\\text{kg}$.\n\n"
            "**Resposta:** a) $31\\,\\text{kg}$; b) $A = 10\\,\\text{kg}$, $B = 7\\,\\text{kg}$ e $C = 14\\,\\text{kg}$."
        ),
        "tot = (17 + 21 + 24) // 2\nRESULT = (tot, tot - 21, tot - 24, tot - 17)",
        "(31, 10, 7, 14)",
    )

    # 09 — 1999 3ª Fase Nível 1 Q04 — teoria-dos-numeros — dificil
    add_item(
        9,
        "obm:1999:3ª Fase:Nível 1:Q04",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "dificil",
        "fracoes_egipcias_decomposicao_um_sexto",
        "Decomposição de 1/6 = 1/x + 1/y em duas frações unitárias distintas via fatoração (x - 6)(y - 6) = 36",
        "6(x + y) = xy => xy - 6x - 6y + 36 = 36 => (x - 6)(y - 6) = 36; para x < y, divisores de 36 menores que 6 são 1, 2, 3, 4 => 4 pares: (7,42), (8,24), (9,18), (10,15).",
        "Equação diofantina 1/x + 1/y = 1/6 com naturais 0 < x < y.",
        "Transformação em (x - 6)(y - 6) = 36 e listagem completa de todos os pares (x, y) com x < y.",
        "Aplicar o truque de fatoração de Simon para enumerar todas as decomposições egípcias de 1/6.",
        "Decomposições egípcias de $\\dfrac{1}{6}$ em frações unitárias",
        (
            "Deseja-se escrever a fração $\\dfrac{1}{6}$ como soma de duas frações unitárias distintas: "
            "$\\dfrac{1}{x} + \\dfrac{1}{y} = \\dfrac{1}{6}$, com naturais $x \\lt y$.\n\n"
            "a) Eliminando denominadores e somando $36$ a ambos os lados, prove que a equação equivale a "
            "$(x - 6)(y - 6) = 36$.\n"
            "b) Usando os divisores positivos de $36$, liste todos os pares $(x, y)$ com $x \\lt y$ que "
            "resolvem a equação."
        ),
        "Multiplique por $6xy$ para obter $xy - 6x - 6y = 0$; some $36$ para fatorar $(x - 6)(y - 6) = 36$ e escolha $x - 6 \\in \\{1, 2, 3, 4\\}$.",
        (
            "**a)** Multiplicando por $6xy$, temos $6y + 6x = xy \\implies xy - 6x - 6y = 0$. Somando $36$ aos "
            "dois membros:\n"
            "$$xy - 6x - 6y + 36 = 36 \\implies (x - 6)(y - 6) = 36.$$\n\n"
            "**b)** Como $x \\lt y$ implica $0 \\lt x - 6 \\lt y - 6$, os divisores de $36$ estritamente menores "
            "que $\\sqrt{36} = 6$ são $1, 2, 3$ e $4$, gerando exatamente **$4$ pares**:\n"
            "- $(1, 36) \\implies (x, y) = (7, 42)$;\n"
            "- $(2, 18) \\implies (x, y) = (8, 24)$;\n"
            "- $(3, 12) \\implies (x, y) = (9, 18)$;\n"
            "- $(4, 9) \\implies (x, y) = (10, 15)$.\n\n"
            "**Resposta:** a) Demonstrado; b) $(7, 42)$, $(8, 24)$, $(9, 18)$ e $(10, 15)$."
        ),
        "sols = [(x, y) for x in range(7, 12) for y in range(x+1, 50) if 6*(x + y) == x*y]\nRESULT = sols",
        "[(7, 42), (8, 24), (9, 18), (10, 15)]",
    )

    # 10 — 1999 3ª Fase Nível 2 Q01 — geometria — medio (SVG)
    add_item(
        10,
        "obm:1999:3ª Fase:Nível 2:Q01",
        "geometria",
        "Nível 2",
        "dissertativa",
        "medio",
        "semicirculo_triangulo_retangulo_inscrito_regiao_sombreada",
        "Cálculo do cateto BC, da altura CH e da região sombreada em um semicírculo de diâmetro AB = 10 cm contendo ΔABC com AC = 6 cm",
        "∠ACB = 90° (inscrito no semicírculo) => BC = sqrt(10² - 6²) = 8 cm; área ΔABC = 24 cm² => CH = 48/10 = 24/5 = 4,8 cm; região sombreada = (25π/2) - 24 cm².",
        "Semicírculo de diâmetro AB = 10 cm com ponto C sobre o arco tal que AC = 6 cm e altura CH perpendicular a AB.",
        "Medida de BC, altura CH e área da porção do semicírculo exterior ao triângulo ABC.",
        "Reunir ângulo inscrito em semicírculo, relações métricas e subtração de áreas em um só diagrama.",
        "Triângulo inscrito em semicírculo e região complementar",
        (
            "No esquema, o diâmetro $AB = 10\\,\\text{cm}$ delimita um disco semicircular centrado em $O$, e "
            "o vértice $C$ repousa sobre a borda curva de modo que $AC = 6\\,\\text{cm}$. Traça-se ainda o "
            "segmento $CH$ formando ângulo reto com $AB$.\n\n"
            "a) Mostre que o ângulo inscrito no vértice $C$ mede $90^\\circ$, determine $BC$ e calcule $h = CH$.\n"
            "b) Subtraindo a região triangular da área semicircular, apresente (mantendo $\\pi$ indicado) "
            "a porção pintada exterior a $\\triangle ABC$."
        ),
        "Todo ângulo inscrito que enxerga um diâmetro mede $90^\\circ$; use $AB \\cdot CH = AC \\cdot BC$ e subtraia $[ABC]$ da área do semicírculo $\\dfrac{\\pi R^2}{2}$.",
        (
            "**a)** Como $AB$ é diâmetro, o arco oposto mede $180^\\circ$ e o ângulo inscrito vale "
            "$\\angle ACB = \\dfrac{180^\\circ}{2} = 90^\\circ$. Por Pitágoras, $BC = \\sqrt{10^2 - 6^2} = 8\\,\\text{cm}$. "
            "Igualando a área de $\\triangle ABC$ ($\\frac{6 \\cdot 8}{2} = 24\\,\\text{cm}^2$) a $\\frac{10 \\cdot h}{2}$, "
            "obtemos $h = CH = \\dfrac{24}{5} = 4{,}8\\,\\text{cm}$.\n\n"
            "**b)** O semicírculo tem raio $R = 5\\,\\text{cm}$ e área $\\dfrac{\\pi \\cdot 5^2}{2} = \\dfrac{25\\pi}{2}\\,\\text{cm}^2$. "
            "Subtraindo a área do triângulo ($24\\,\\text{cm}^2$), a superfície sombreada vale:\n"
            "$$S = \\left(\\frac{25\\pi}{2} - 24\\right)\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $BC = 8\\,\\text{cm}$ e $CH = 4{,}8\\,\\text{cm}$; b) $\\left(\\dfrac{25\\pi}{2} - 24\\right)\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nfrom fractions import Fraction\nbc = 8\nh = Fraction(6 * bc, 10)\nS = sp.Rational(25, 2) * sp.pi - 24\nRESULT = (bc, h, str(S))",
        "(8, Fraction(24, 5), '-24 + 25*pi/2')",
        figure=QuestionFigure(
            url=fig_10,
            alt="Semicírculo de diâmetro AB = 10 cm com triângulo retângulo inscrito ABC (AC = 6 cm, BC = 8 cm) e região externa sombreada",
            caption="Semicírculo de diâmetro AB = 10 cm com triângulo inscrito ABC e altura CH.",
        ),
        figure_archetype="semicirculo_triangulo_retangulo_inscrito",
    )

    # 11 — 1999 3ª Fase Nível 2 Q02 — algebra — medio
    add_item(
        11,
        "obm:1999:3ª Fase:Nível 2:Q02",
        "algebra",
        "Nível 2",
        "dissertativa",
        "medio",
        "progressao_geometrica_quiques_esfera_elastica",
        "Trajetória vertical total percorrida por uma esfera solta de 32 m que quica sempre à metade da altura anterior até o 5º impacto",
        "Alturas: 32, 16, 8, 4, 2 (soma = 62 m); trajetória total até o 5º toque = 32 + 2·(16 + 8 + 4 + 2) = 32 + 60 = 92 m.",
        "Esfera abandonada de 32 m de altura; após cada impacto no solo, sobe exatamente metade da altura da queda anterior.",
        "Alturas dos 5 primeiros picos (incluindo o inicial) e distância vertical acumulada até tocar o solo pela 5ª vez.",
        "Distinguir a primeira descida (percorrida uma vez) dos quatro ciclos subsequentes de subida e descida.",
        "Progressão geométrica em quiques sucessivos de esfera",
        (
            "Uma esfera elástica é abandonada do repouso a $32\\,\\text{m}$ de altura sobre um piso plano. "
            "Após cada impacto no solo, ela rebate verticalmente alcançando exatamente metade da altura de "
            "onde havia caído naquela etapa.\n\n"
            "a) Liste a altura inicial e as alturas máximas atingidas após os $4$ primeiros impactos, calculando "
            "a soma dessas cinco alturas.\n"
            "b) Determine o percurso vertical total (somando descidas e subidas) realizado pela esfera desde o "
            "instante em que é solta até tocar o piso pela **$5^\\text{a}$ vez**."
        ),
        "A primeira queda de $32\\,\\text{m}$ ocorre uma única vez; já cada rebote ($16, 8, 4$ e $2\\,\\text{m}$) é percorrido duas vezes (uma na subida e outra na descida seguinte).",
        (
            "**a)** As cinco alturas formam uma progressão geométrica de razão $\\dfrac{1}{2}$: "
            "$32\\,\\text{m}$, $16\\,\\text{m}$, $8\\,\\text{m}$, $4\\,\\text{m}$ e $2\\,\\text{m}$. "
            "Sua soma vale $32 + 16 + 8 + 4 + 2 = 62\\,\\text{m}$.\n\n"
            "**b)** Até o $5^\\text{o}$ impacto, a esfera cai $32\\,\\text{m}$ e executa quatro pares completos de "
            "subida e descida ($16, 8, 4$ e $2\\,\\text{m}$):\n"
            "$$D = 32 + 2(16 + 8 + 4 + 2) = 32 + 2(30) = 92\\,\\text{m}.$$\n\n"
            "**Resposta:** a) $32, 16, 8, 4, 2\\,\\text{m}$ (soma $62\\,\\text{m}$); b) $92\\,\\text{m}$."
        ),
        "hs = [32, 16, 8, 4, 2]\nD = hs[0] + 2 * sum(hs[1:])\nRESULT = (sum(hs), D)",
        "(62, 92)",
    )

    # 12 — 1999 3ª Fase Nível 2 Q03 — logica — dificil
    add_item(
        12,
        "obm:1999:3ª Fase:Nível 2:Q03",
        "logica",
        "Nível 2",
        "dissertativa",
        "dificil",
        "estrategia_vencedora_jogo_subtracao_25_fichas",
        "Análise retroativa de posições vencedoras e perdedoras no jogo de retirada de 1, 2 ou 3 fichas a partir de 25 fichas",
        "Posições perdedoras são os múltiplos de 4 (0, 4, 8, ..., 24); como 25 = 6·4 + 1, a primeira jogadora retira 1 ficha (deixando 24) e responde sempre com 4 - k.",
        "Pilha única de 25 fichas; dois jogadores alternam retirando 1, 2 ou 3 fichas por turno; ganha quem retirar a última ficha.",
        "Posições perdedoras (múltiplos de 4), lance inicial vencedor de Ana e regra de emparelhamento 4 - k.",
        "Usar indução retroativa a partir de 0 fichas para revelar a invariância módulo 4.",
        "Estratégia vencedora em jogo de retirada de fichas",
        (
            "Em um duelo estratégico de turnos alternados entre Ana e Beto, há inicialmente uma pilha com $25$ fichas. "
            "Alternando turnos, cada participante deve remover $1$, $2$ ou $3$ fichas da pilha; vence quem "
            "retirar a última ficha. Ana realiza o primeiro movimento.\n\n"
            "a) Analisando o jogo de trás para frente a partir de $0$ fichas, identifique quais quantidades são "
            "posições perdedoras e diga quantas fichas Ana deve remover logo no primeiro turno.\n"
            "b) Descreva a regra determinística que garante a vitória de Ana: se Beto remover $k \\in \\{1, 2, 3\\}$ "
            "fichas em sua vez, quantas fichas Ana deve remover na jogada seguinte?"
        ),
        "Deixar $4$ fichas para o adversário garante a vitória no turno seguinte; repita o raciocínio para $8, 12, 16, 20$ e $24$ fichas.",
        (
            "**a)** Quem recebe $0$ fichas já perdeu. Quem recebe $1, 2$ ou $3$ fichas vence imediatamente. "
            "Logo, **$4$** é posição perdedora (qualquer retirada deixa $1, 2$ ou $3$ ao oponente). Por indução, "
            "as posições perdedoras são exatamente os **múltiplos de $4$** ($0, 4, 8, 12, 16, 20, 24$). "
            "Como $25 = 6 \\times 4 + 1$, Ana deve retirar **$1$ ficha** na jogada inicial, deixando $24$ para Beto.\n\n"
            "**b)** Sempre que Beto retirar $k \\in \\{1, 2, 3\\}$ fichas, Ana retira exatamente **$4 - k$ fichas**, "
            "reduzindo a pilha em $4$ a cada rodada completa ($24 \\to 20 \\to 16 \\to 12 \\to 8 \\to 4 \\to 0$) "
            "e garantindo que ela retire a última ficha.\n\n"
            "**Resposta:** a) Múltiplos de $4$; Ana retira $1$ ficha; b) Retirar sempre $4 - k$ fichas."
        ),
        "lose = [n for n in range(26) if n % 4 == 0]\nRESULT = (25 % 4, lose[-1], [4 - k for k in (1, 2, 3)])",
        "(1, 24, [3, 2, 1])",
    )

    # 13 — 1999 3ª Fase Nível 2 Q04 — teoria-dos-numeros — dificil
    add_item(
        13,
        "obm:1999:3ª Fase:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "dificil",
        "criterio_divisibilidade_7_truncamento_iterativo",
        "Demonstração e aplicação iterativa do critério de divisibilidade por 7 via 10a + b |-> a - 2b em N = 3829",
        "2(10a + b) = 21a - (a - 2b); como mdc(2,7)=1 e 7|21a, 7|(10a+b) <=> 7|(a-2b); 3829 -> 382-18=364 -> 36-8=28 (múltiplo de 7, quociente 547).",
        "Inteiro positivo N = 10a + b (com b sendo o último dígito) e caso concreto N = 3829.",
        "Prova de equivalência 7 | (10a + b) <=> 7 | (a - 2b) e aplicação passo a passo para 3829.",
        "Explorar a identidade 2N = 21a - (a - 2b) para deduzir o algoritmo de truncamento por 7.",
        "Demonstração do critério iterativo para múltiplos de $7$",
        (
            "Escreva qualquer inteiro positivo na forma $N = 10a + b$, onde $b$ (de $0$ a $9$) é "
            "o dígito das unidades e $a$ é o inteiro formado pelos demais algarismos.\n\n"
            "a) Utilizando a identidade $2N = 21a - (a - 2b)$ e o fato de $\\operatorname{mdc}(2, 7) = 1$, "
            "prove que $N$ é múltiplo de $7$ se, e somente se, $a - 2b$ também é múltiplo de $7$.\n"
            "b) Aplique essa redução iterativamente ao número $3\\,829$ até atingir um valor abaixo de $100$ e "
            "conclua se $3\\,829$ é divisível por $7$."
        ),
        "Como $21a$ já é múltiplo de $7$, a divisibilidade de $2N$ por $7$ equivale exatamente à divisibilidade de $a - 2b$ por $7$.",
        (
            "**a)** Multiplicando $N = 10a + b$ por $2$, temos $2N = 20a + 2b = 21a - (a - 2b)$. Como $7 \\mid 21a$, "
            "concluímos que $7 \\mid 2N \\iff 7 \\mid (a - 2b)$. Como $\\operatorname{mdc}(2, 7) = 1$, vale "
            "$7 \\mid 2N \\iff 7 \\mid N$, provando a equivalência.\n\n"
            "**b)** Aplicando a regra a $3\\,829$:\n"
            "- $382 - 2(9) = 382 - 18 = 364$;\n"
            "- $36 - 2(4) = 36 - 8 = 28 = 4 \\times 7$.\n"
            "Como $28$ é múltiplo de $7$, **$3\\,829$ é divisível por $7$** ($3\\,829 = 7 \\times 547$).\n\n"
            "**Resposta:** a) Demonstrado via $2N = 21a - (a - 2b)$; b) Sim ($3829 \\to 364 \\to 28$, múltiplo de $7$)."
        ),
        "n1 = 382 - 2*9\nn2 = (n1 // 10) - 2*(n1 % 10)\nRESULT = (n1, n2, 3829 % 7 == 0, 3829 // 7)",
        "(364, 28, True, 547)",
    )

    # 14 — 1999 3ª Fase Nível 3 Q01 — geometria — medio
    add_item(
        14,
        "obm:1999:3ª Fase:Nível 3:Q01",
        "geometria",
        "Nível 3",
        "dissertativa",
        "medio",
        "teorema_apolonio_mediana_baricentro_triangulo",
        "Cálculo do comprimento da mediana JM pelo Teorema de Apolônio em ΔJKL (lados 10, 14, 12 cm) e partição pelo baricentro G",
        "4m² = 2(10²) + 2(14²) - 12² = 200 + 392 - 144 = 448 => m² = 112 => m = 4√7 cm; baricentro divide 2:1 => JG = (8√7)/3 cm e GM = (4√7)/3 cm.",
        "Triângulo JKL com JK = 10 cm, JL = 14 cm, KL = 12 cm, mediana JM e baricentro G.",
        "Comprimento exato da mediana JM via Apolônio e segmentos JG e GM determinados pelo baricentro.",
        "Combinar a relação métrica de Apolônio (lei dos cossenos somada) com a razão 2:1 do baricentro.",
        "Teorema de Apolônio para mediana e baricentro",
        (
            "No triângulo $JKL$, os lados medem $JK = 10\\,\\text{cm}$, $JL = 14\\,\\text{cm}$ e $KL = 12\\,\\text{cm}$. "
            "Seja $M$ o ponto que divide $KL$ ao meio e $G$ o baricentro do triângulo.\n\n"
            "a) Empregando a relação de Apolônio $4\\,JM^2 = 2\\,JK^2 + 2\\,JL^2 - KL^2$, determine o comprimento "
            "exato da mediana $JM$.\n"
            "b) Utilizando a propriedade de que o baricentro $G$ divide cada mediana na razão $2 : 1$ a partir "
            "do vértice, calcule $JG$ e $GM$."
        ),
        "Substitua $10^2 = 100$, $14^2 = 196$ e $12^2 = 144$ para obter $JM^2 = 112 = 16 \\times 7$; depois tome $\\dfrac{2}{3}$ e $\\dfrac{1}{3}$ de $JM$.",
        (
            "**a)** Aplicando o Teorema de Apolônio:\n"
            "$$4\\,JM^2 = 2(10^2) + 2(14^2) - 12^2 = 200 + 392 - 144 = 448 \\implies JM^2 = 112 \\implies JM = 4\\sqrt{7}\\,\\text{cm}.$$\n\n"
            "**b)** Como $JG = \\dfrac{2}{3}JM$ e $GM = \\dfrac{1}{3}JM$, obtemos:\n"
            "$$JG = \\frac{8\\sqrt{7}}{3}\\,\\text{cm} \\qquad \\text{e} \\qquad GM = \\frac{4\\sqrt{7}}{3}\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $JM = 4\\sqrt{7}\\,\\text{cm}$; b) $JG = \\dfrac{8\\sqrt{7}}{3}\\,\\text{cm}$ e $GM = \\dfrac{4\\sqrt{7}}{3}\\,\\text{cm}$."
        ),
        "import sympy as sp\nm = sp.sqrt((2*10**2 + 2*14**2 - 12**2) // 4)\nRESULT = (str(m), str(sp.Rational(2,3)*m), str(sp.Rational(1,3)*m))",
        "('4*sqrt(7)', '8*sqrt(7)/3', '4*sqrt(7)/3')",
    )

    # 15 — 1999 3ª Fase Nível 3 Q02 — teoria-dos-numeros — medio
    add_item(
        15,
        "obm:1999:3ª Fase:Nível 3:Q02",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "medio",
        "infinitude_primos_forma_4k_mais_3_euclides",
        "Prova euclidiana da existência de infinitos primos congruentes a 3 módulo 4 via construção N = 4(p₁...p_m) - 1",
        "N = 4(p₁...p_m) - 1 é ímpar e N ≡ 3 (mod 4); produto de primos ≡ 1 (mod 4) é sempre ≡ 1 (mod 4), logo N tem divisor primo q ≡ 3 (mod 4) distinto de todos os p_i.",
        "Hipótese finita de primos p₁, ..., p_m congruentes a 3 módulo 4 e inteiro auxiliar N = 4(p₁...p_m) - 1.",
        "Justificativa de que N possui fator primo q ≡ 3 (mod 4) e prova de que q não consta na lista inicial.",
        "Adaptar a construção de Euclides usando 4P - 1 para forçar a presença de um fator primo na classe 3 (mod 4).",
        "Infinitude de primos na forma $4k + 3$",
        (
            "Para demonstrar que existem infinitos números primos da forma $4k + 3$, suponha que houvesse "
            "apenas uma coleção finita $\\{p_1, p_2, \\dots, p_m\\}$ de tais primos e construa o inteiro "
            "$N = 4(p_1 p_2 \\cdots p_m) - 1$.\n\n"
            "a) Justifique por que $N$ é ímpar, satisfaz $N \\equiv 3 \\pmod{4}$ e **não pode** ser escrito "
            "como produto exclusivo de primos da forma $4k + 1$.\n"
            "b) Conclua que $N$ admite ao menos um fator primo $q \\equiv 3 \\pmod{4}$ e prove que $q$ não "
            "pertence à coleção $\\{p_1, p_2, \\dots, p_m\\}$ (ilustrando o cálculo para $\\{3, 7\\}$)."
        ),
        "O produto de dois números congruentes a $1$ módulo $4$ permanece congruente a $1$ módulo $4$; ademais, se algum $p_i$ dividisse $N$, teria de dividir $4(p_1 \\cdots p_m) - N = 1$.",
        (
            "**a)** Sendo $4(p_1 \\cdots p_m)$ múltiplo de $4$, $N = 4(p_1 \\cdots p_m) - 1$ é ímpar e satisfaz "
            "$N \\equiv -1 \\equiv 3 \\pmod{4}$. Todo primo ímpar é congruente a $1$ ou a $3$ módulo $4$. Como "
            "qualquer produto de fatores congruentes a $1$ módulo $4$ continua congruente a $1$ módulo $4$, "
            "$N$ não pode ser fatorado apenas por primos da forma $4k + 1$.\n\n"
            "**b)** Logo, existe ao menos um divisor primo $q \\mid N$ com $q \\equiv 3 \\pmod{4}$. Se $q = p_i$ "
            "para algum $i$, então $p_i$ dividiria $4(p_1 \\cdots p_m) - N = 1$, absurdo. Portanto $q$ é um novo "
            "primo da forma $4k + 3$, provando sua infinitude. Para $\\{3, 7\\}$, temos $N = 4(21) - 1 = 83$, "
            "que já é primo e satisfaz $83 = 4(20) + 3$.\n\n"
            "**Resposta:** a) Demonstrado; b) $q \\notin \\{p_1, \\dots, p_m\\}$; exemplo $\\{3, 7\\} \\to N = 83$."
        ),
        "import sympy as sp\nN = 4 * (3 * 7) - 1\nRESULT = (N, N % 4, sp.isprime(N))",
        "(83, 3, True)",
    )

    # 16 — 1999 3ª Fase Nível 3 Q03 — geometria — dificil
    add_item(
        16,
        "obm:1999:3ª Fase:Nível 3:Q03",
        "geometria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "esfera_inscrita_cubo_razao_empacotamento",
        "Cálculo da razão de empacotamento (π/6) e do volume livre entre uma esfera tangente às seis faces internas de um cubo de aresta 10 cm",
        "Cubo: V_c = 10³ = 1000 cm³; esfera de raio R = 5 cm: V_e = (4/3)π·5³ = 500π/3 cm³; razão V_e/V_c = π/6; espaço livre = 1000 - 500π/3 cm³.",
        "Cubo oco de aresta 10 cm contendo a maior esfera maciça possível (tangente às seis faces internas).",
        "Volumes do cubo e da esfera, fração exata ocupada pela esfera (independente da aresta) e volume vazio restante.",
        "Mostrar que a taxa de ocupação espacial π/6 ≈ 52,4% é invariante sob mudança de escala do cubo.",
        "Taxa de ocupação de esfera inscrita em cubo",
        (
            "Uma esfera maciça de vidro é acomodada perfeitamente no interior de um estojo cúbico de aresta "
            "$a = 10\\,\\text{cm}$, tangenciando simultaneamente as seis faces planas internas.\n\n"
            "a) Determine o raio $R$ da esfera e calcule o volume do cubo e o volume da esfera (mantendo $\\pi$ "
            "indicado).\n"
            "b) Mostre que a fração do volume do cubo preenchida pela esfera vale sempre $\\dfrac{\\pi}{6}$ "
            "(independentemente de $a$) e escreva o volume exato do espaço vazio restante no estojo."
        ),
        "O diâmetro da esfera coincide com a aresta do cubo ($2R = a = 10\\,\\text{cm}$); use $V_{\\text{esf}} = \\dfrac{4}{3}\\pi R^3$ com $R = \\dfrac{a}{2}$.",
        (
            "**a)** Como $2R = 10\\,\\text{cm}$, temos $R = 5\\,\\text{cm}$. Os volumes são:\n"
            "- $V_{\\text{cubo}} = 10^3 = 1\\,000\\,\\text{cm}^3$;\n"
            "- $V_{\\text{esf}} = \\dfrac{4}{3}\\pi \\cdot 5^3 = \\dfrac{500\\pi}{3}\\,\\text{cm}^3$.\n\n"
            "**b)** Em geral, para aresta $a$ e raio $R = a/2$:\n"
            "$$\\frac{V_{\\text{esf}}}{V_{\\text{cubo}}} = \\frac{\\frac{4}{3}\\pi (a/2)^3}{a^3} = \\frac{4\\pi}{24} = \\frac{\\pi}{6}.$$\n"
            "No estojo de aresta $10\\,\\text{cm}$, o espaço livre mede $\\left(1\\,000 - \\dfrac{500\\pi}{3}\\right)\\,\\text{cm}^3$.\n\n"
            "**Resposta:** a) $R = 5\\,\\text{cm}$, $1\\,000\\,\\text{cm}^3$ e $\\dfrac{500\\pi}{3}\\,\\text{cm}^3$; b) Razão $\\dfrac{\\pi}{6}$ e livre $1\\,000 - \\dfrac{500\\pi}{3}\\,\\text{cm}^3$."
        ),
        "import sympy as sp\nVc = 10**3\nVe = sp.Rational(4, 3) * sp.pi * 5**3\nRESULT = (Vc, str(Ve), str(Ve / Vc))",
        "(1000, '500*pi/3', 'pi/6')",
    )

    # 17 — 1999 3ª Fase Nível 3 Q04 — probabilidade-estatistica — dificil
    add_item(
        17,
        "obm:1999:3ª Fase:Nível 3:Q04",
        "probabilidade-estatistica",
        "Nível 3",
        "dissertativa",
        "dificil",
        "desarranjo_quatro_envelopes_inclusao_exclusao",
        "Contagem de permutações caóticas (desarranjos) de 4 cartas em 4 envelopes pelo Princípio da Inclusão-Exclusão e probabilidade associada",
        "D_4 = 4! - C(4,1)3! + C(4,2)2! - C(4,3)1! + C(4,4)0! = 24 - 24 + 12 - 4 + 1 = 9; P = 9/24 = 3/8.",
        "4 cartas distintas inseridas aleatoriamente em 4 envelopes endereçados (1 carta por envelope).",
        "Quantidade de distribuições sem nenhum acerto (desarranjos D_4) e probabilidade exata desse evento.",
        "Aplicar Inclusão-Exclusão para derivar D_4 = 9 e sua razão 3/8 = 0,375 (próxima de 1/e).",
        "Permutações caóticas em quatro envelopes",
        (
            "Quatro convites nominais distintos são colocados aleatoriamente em quatro envelopes já endereçados, "
            "inserindo exatamente um convite em cada envelope.\n\n"
            "a) Aplicando contagem alternada sobre conjuntos (inclusão e exclusão), calcule quantas das $4! = 24$ "
            "distribuições possíveis não colocam **nenhum** convite no envelope correto (desarranjo $D_4$).\n"
            "b) Determine a probabilidade exata (fração simplificada) de todos os quatro convites irem parar em "
            "envelopes errados."
        ),
        "Subtraia do total $4!$ as distribuições com ao menos $1$ acerto: $D_4 = 4! - \\binom{4}{1}3! + \\binom{4}{2}2! - \\binom{4}{3}1! + \\binom{4}{4}0!$.",
        (
            "**a)** Pelo Princípio da Inclusão-Exclusão:\n"
            "$$D_4 = 4! - \\binom{4}{1}3! + \\binom{4}{2}2! - \\binom{4}{3}1! + \\binom{4}{4}0! "
            "= 24 - 4(6) + 6(2) - 4(1) + 1 = 24 - 24 + 12 - 4 + 1 = 9.$$\n\n"
            "**b)** Dividindo os $9$ desarranjos pelo total de $24$ permutações equiprováveis:\n"
            "$$P = \\frac{9}{24} = \\frac{3}{8}.$$\n\n"
            "**Resposta:** a) $D_4 = 9$; b) $\\dfrac{3}{8}$."
        ),
        "import itertools\nfrom fractions import Fraction\nd4 = sum(1 for p in itertools.permutations(range(4)) if all(p[i] != i for i in range(4)))\nRESULT = (d4, Fraction(d4, 24))",
        "(9, Fraction(3, 8))",
    )

    # 18 — 1999 3ª Fase Nível 3 Q05 — teoria-dos-numeros — dificil
    add_item(
        18,
        "obm:1999:3ª Fase:Nível 3:Q05",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "valoracao_2_adica_fatoracao_iterada_7_elevado_8_menos_1",
        "Determinação da maior potência de 2 que divide 7⁸ - 1 por fatorações sucessivas de diferença de quadrados",
        "7⁸ - 1 = (7-1)(7+1)(7²+1)(7⁴+1) = 6·8·50·2402; v₂(6)=1, v₂(8)=3, v₂(50)=1, v₂(2402)=1 => v₂(7⁸ - 1) = 6 => 2⁶ = 64.",
        "Inteiro 7⁸ - 1 decomposto por diferenças de quadrados encadeadas.",
        "Fatoração completa em quatro fatores e maior expoente inteiro k tal que 2^k divide 7⁸ - 1.",
        "Mostrar por congruência mod 4 que 7²+1 e 7⁴+1 contribuem com exatamente um fator 2 cada.",
        "Valoração $2$-ádica de $7^8 - 1$",
        (
            "Deseja-se descobrir o maior expoente inteiro $k$ para o qual $2^k$ divide exatamente $7^8 - 1$, "
            "sem precisar calcular $7^8 = 5\\,764\\,801$ por extenso.\n\n"
            "a) Aplicando sucessivamente a diferença de quadrados, fatore $7^8 - 1$ como o produto de quatro "
            "fatores: $(7 - 1)(7 + 1)(7^2 + 1)(7^4 + 1)$.\n"
            "b) Analisando quantos fatores $2$ há em cada um dos quatro parênteses (notando que $7^{2m} + 1 \\equiv 1 + 1 = 2 \\pmod{4}$), "
            "determine o valor exato de $k$ e de $2^k$."
        ),
        "Calcule $7 - 1 = 6$ (um fator $2$), $7 + 1 = 8$ (três fatores $2$), e observe que todo quadrado ímpar somado a $1$ deixa resto $2$ módulo $4$ (exatamente um fator $2$).",
        (
            "**a)** Aplicando a diferença de quadrados três vezes seguidas:\n"
            "$$7^8 - 1 = (7^4 - 1)(7^4 + 1) = (7^2 - 1)(7^2 + 1)(7^4 + 1) = (7 - 1)(7 + 1)(7^2 + 1)(7^4 + 1).$$\n\n"
            "**b)** Contando a valoração $2$-ádica ($v_2$) de cada fator:\n"
            "- $7 - 1 = 6 = 2^1 \\cdot 3 \\implies v_2 = 1$;\n"
            "- $7 + 1 = 8 = 2^3 \\implies v_2 = 3$;\n"
            "- $7^2 + 1 = 50 = 2^1 \\cdot 25 \\implies v_2 = 1$;\n"
            "- $7^4 + 1 \\equiv 1 + 1 = 2 \\pmod{4}$ (ou $2402 = 2^1 \\cdot 1201$) $\\implies v_2 = 1$.\n"
            "Somando os expoentes: $k = 1 + 3 + 1 + 1 = 6$, logo a maior potência é $2^6 = 64$.\n\n"
            "**Resposta:** a) $(7 - 1)(7 + 1)(7^2 + 1)(7^4 + 1)$; b) $k = 6$ ($2^6 = 64$)."
        ),
        "n = 7**8 - 1\nk = 0\nwhile n % 2 == 0:\n    n //= 2\n    k += 1\nRESULT = (k, 2**k)",
        "(6, 64)",
    )

    # 19 — 1999 3ª Fase Nível 3 Q06 — geometria — dificil
    add_item(
        19,
        "obm:1999:3ª Fase:Nível 3:Q06",
        "geometria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "teorema_de_menelaus_reta_transversal_triangulo",
        "Determinação da posição do ponto colinear W no prolongamento de XZ em ΔXYZ via Teorema de Menelaus",
        "(XU/UY)(YV/VZ)(ZW/WX) = 1 => (3/2)(4/3)(ZW/WX) = 1 => 2·(ZW/WX) = 1 => ZW/WX = 1/2 => WX = 2·ZW => XZ = ZW = 15 cm e XW = 30 cm.",
        "Triângulo XYZ cortado por reta transversal em U ∈ XY (XU/UY = 3/2), V ∈ YZ (YV/VZ = 4/3) e W no prolongamento de XZ além de Z.",
        "Razão ZW/WX pelo Teorema de Menelaus e comprimentos ZW e XW sabendo que XZ = 15 cm.",
        "Aplicar o Teorema de Menelaus para colinearidade de três pontos em retas suportes de um triângulo.",
        "Colinearidade e razões pelo Teorema de Menelaus",
        (
            "Uma reta secante atravessa um triângulo $XYZ$, interceptando o lado $XY$ no ponto interior $U$, "
            "o lado $YZ$ no ponto interior $V$ e o prolongamento do lado $XZ$ (além de $Z$) no ponto $W$. "
            "Sabe-se que $\\dfrac{XU}{UY} = \\dfrac{3}{2}$ e $\\dfrac{YV}{VZ} = \\dfrac{4}{3}$.\n\n"
            "a) Aplicando o Teorema de Menelaus à reta $UVW$, encontre a razão $\\dfrac{ZW}{WX}$ e conclua "
            "qual é a posição de $Z$ sobre o segmento $XW$.\n"
            "b) Sabendo que o lado $XZ$ mede $15\\,\\text{cm}$, calcule os comprimentos de $ZW$ e de $XW$."
        ),
        "Pelo Teorema de Menelaus, $\\dfrac{XU}{UY} \\cdot \\dfrac{YV}{VZ} \\cdot \\dfrac{ZW}{WX} = 1$; lembre que, estando $Z$ entre $X$ e $W$, vale $WX = XZ + ZW$.",
        (
            "**a)** Aplicando o Teorema de Menelaus ao triângulo $XYZ$ com a transversal $UVW$:\n"
            "$$\\frac{XU}{UY} \\cdot \\frac{YV}{VZ} \\cdot \\frac{ZW}{WX} = 1 \\implies \\frac{3}{2} \\cdot \\frac{4}{3} \\cdot \\frac{ZW}{WX} = 1 "
            "\\implies 2 \\cdot \\frac{ZW}{WX} = 1 \\implies \\frac{ZW}{WX} = \\frac{1}{2}.$$\n"
            "Logo $WX = 2\\,ZW$, o que significa que **$Z$ é exatamente o ponto médio do segmento $XW$** ($XZ = ZW$).\n\n"
            "**b)** Como $XZ = 15\\,\\text{cm}$, temos $ZW = 15\\,\\text{cm}$ e $XW = 15 + 15 = 30\\,\\text{cm}$.\n\n"
            "**Resposta:** a) $\\dfrac{ZW}{WX} = \\dfrac{1}{2}$ ($Z$ bissecta $XW$); b) $ZW = 15\\,\\text{cm}$ e $XW = 30\\,\\text{cm}$."
        ),
        "from fractions import Fraction\nr = Fraction(1, 1) / (Fraction(3, 2) * Fraction(4, 3))\nzw = 15\nxw = 2 * zw\nRESULT = (r, zw, xw)",
        "(Fraction(1, 2), 15, 30)",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (19 dissertativas — fechamento OBM).")


if __name__ == "__main__":
    main()
