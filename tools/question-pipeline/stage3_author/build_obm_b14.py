"""Gera o lote obm_b14 (12 dissertativas + 13 múltipla escolha da OBM + 2 SVGs formais)."""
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

BATCH_ID = "obm_b14"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_quadrado_circulo_cantos() -> str:
    """Diagrama formal: quadrado ABCD de lado 12 cm com círculo inscrito e cantos externos sombreados."""
    svg = EditorialSvg(
        340,
        310,
        aria_label="Quadrado ABCD de lado 12 cm contendo um círculo inscrito de raio 6 cm, com os quatro cantos externos ao círculo sombreados",
        bg=T["bg"],
    )
    # Quadrado: 192 x 192 px (1 cm = 16 px), topo-esquerda em (74, 48)
    x0, y0, side = 74.0, 48.0, 192.0
    cx, cy, r = x0 + side / 2, y0 + side / 2, side / 2

    # Quadrado preenchido com cor suave (os cantos ficam sombreados) e círculo interno branco
    svg.polygon(
        [(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)],
        fill=T["accent_soft"],
        stroke=T["ink"],
        stroke_width=2.2,
    )
    svg.circle(cx, cy, r, fill=T["bg"], stroke=T["primary"], stroke_width=2.2)

    # Raio horizontal tracejado do centro O até o ponto de tangência T na direita
    svg.line(cx, cy, x0 + side, cy, stroke=T["primary"], stroke_width=1.6, dash="5,4")

    # Pontos
    for x, y in [(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side), (cx, cy)]:
        svg.circle(x, y, 3.5, fill=T["ink"], stroke="none")

    # Rótulos dos vértices
    svg.text(x0 - 12, y0 + 4, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(x0 + side + 12, y0 + 4, "B", size=14, weight=700, fill=T["ink"])
    svg.text(x0 + side + 12, y0 + side + 6, "C", size=14, weight=700, fill=T["ink"])
    svg.text(x0 - 12, y0 + side + 6, "D", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(cx - 10, cy + 4, "O", size=13, weight=700, fill=T["primary"], anchor="end")

    # Cotas
    svg.text((cx + x0 + side) / 2, cy - 10, "r = 6 cm", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text(cx, y0 + side + 28, "12 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 - 16, cy + 4, "12 cm", size=12, weight=700, fill=T["ink"], anchor="end")

    fname = "obm-b14-10-quadrado-circulo-cantos.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_quadrado_canto_recortado() -> str:
    """Diagrama formal: quadrado PQRS (10 x 10) com canto triangular retângulo PTU (6 x 8) recortado."""
    svg = EditorialSvg(
        360,
        310,
        aria_label="Quadrado PQRS de lado 10 cm com um triângulo retângulo PTU de catetos PT = 6 cm e PU = 8 cm recortado no canto superior esquerdo",
        bg=T["bg"],
    )
    # Escala: 1 cm = 20 px -> quadrado 200 x 200 px em (85, 50)
    x0, y0, side = 85.0, 50.0, 200.0
    pP = (x0, y0)
    pQ = (x0 + side, y0)
    pR = (x0 + side, y0 + side)
    pS = (x0, y0 + side)
    pT = (x0 + 6 * 20.0, y0)      # (205, 50)
    pU = (x0, y0 + 8 * 20.0)      # (85, 210)

    # Canto recortado tracejado
    svg.line(pP[0], pP[1], pT[0], pT[1], stroke=T["muted"], stroke_width=1.4, dash="5,4")
    svg.line(pP[0], pP[1], pU[0], pU[1], stroke=T["muted"], stroke_width=1.4, dash="5,4")

    # Pentágono restante T Q R S U
    svg.polygon(
        [pT, pQ, pR, pS, pU],
        fill=T["primary_soft"],
        fill_opacity=0.75,
        stroke=T["ink"],
        stroke_width=2.2,
    )
    svg.line(pT[0], pT[1], pU[0], pU[1], stroke=T["primary"], stroke_width=2.4)

    # Pontos
    for p in [pP, pQ, pR, pS, pT, pU]:
        svg.circle(p[0], p[1], 3.5, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(pP[0] - 12, pP[1] + 4, "P", size=13, weight=700, fill=T["muted"], anchor="end")
    svg.text(pQ[0] + 12, pQ[1] + 4, "Q", size=14, weight=700, fill=T["ink"])
    svg.text(pR[0] + 12, pR[1] + 6, "R", size=14, weight=700, fill=T["ink"])
    svg.text(pS[0] - 12, pS[1] + 6, "S", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pT[0], pT[1] - 12, "T", size=14, weight=700, fill=T["primary"], anchor="middle")
    svg.text(pU[0] - 14, pU[1] + 4, "U", size=14, weight=700, fill=T["primary"], anchor="end")

    # Cotas
    svg.text((pP[0] + pT[0]) / 2, pP[1] - 10, "6 cm", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text((pT[0] + pQ[0]) / 2, pP[1] - 10, "4 cm", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pP[0] - 16, (pP[1] + pU[1]) / 2 + 4, "8 cm", size=12, weight=700, fill=T["muted"], anchor="end")
    svg.text(pP[0] - 16, (pU[1] + pS[1]) / 2 + 4, "2 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text(pQ[0] + 16, (pQ[1] + pR[1]) / 2 + 4, "10 cm", size=12, weight=700, fill=T["ink"])
    svg.text((pS[0] + pR[0]) / 2, pS[1] + 24, "10 cm", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b14-22-quadrado-canto-recortado.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_10 = build_svg_quadrado_circulo_cantos()
    fig_22 = build_svg_quadrado_canto_recortado()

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

    # 01 — 2001 2ª Fase Universitário Q01 — geometria — medio
    add_item(
        1,
        "obm:2001:2ª Fase:Universitário:Q01",
        "geometria",
        "Universitário",
        "dissertativa",
        "medio",
        "produto_misto_volume_tetraedro_r3",
        "Cálculo do produto misto [a, b, c] e dos volumes do paralelepípedo e do tetraedro determinados por três arestas em R³",
        "det([2,1,0; 1,3,-1; 0,2,4]) = 2(12+2) - 1(4) = 24 => volume do paralelepípedo = 24 e volume do tetraedro = 24/6 = 4.",
        "Três arestas partindo da origem dadas pelos vetores a = (2, 1, 0), b = (1, 3, -1) e c = (0, 2, 4).",
        "Valor do produto misto (determinante 3×3) e volumes do paralelepípedo e do tetraedro gerados.",
        "Relacionar orientação tridimensional, determinante 3×3 e fator 1/6 entre paralelepípedo e tetraedro.",
        "Produto misto e volume de tetraedro tridimensional",
        (
            "Partindo da origem do sistema tridimensional, três arestas seguem as direções dos vetores "
            "$a = (2, 1, 0)$, $b = (1, 3, -1)$ e $c = (0, 2, 4)$.\n\n"
            "a) Avalie o determinante formado pelas coordenadas desses três vetores (produto misto $[a, b, c]$) "
            "para justificar que eles não são coplanares.\n"
            "b) A partir do resultado anterior, obtenha o volume do paralelepípedo e o volume do tetraedro "
            "que possuem $a$, $b$ e $c$ como arestas concorrentes na origem."
        ),
        "Expanda o determinante $3 \\times 3$ pela primeira linha; o volume do paralelepípedo é $|\\det|$ e o do tetraedro é $\\dfrac{1}{6}|\\det|$.",
        (
            "**a)** Montando e expandindo o determinante pela primeira linha:\n"
            "$$[a, b, c] = \\det\\begin{pmatrix} 2 & 1 & 0 \\\\ 1 & 3 & -1 \\\\ 0 & 2 & 4 \\end{pmatrix} "
            "= 2(3 \\cdot 4 - (-1) \\cdot 2) - 1(1 \\cdot 4 - (-1) \\cdot 0) = 2(14) - 4 = 24.$$\n"
            "Como o determinante é diferente de zero, os três vetores são linearmente independentes (não coplanares).\n\n"
            "**b)** O volume do paralelepípedo mede $V_{\\text{par}} = |[a, b, c]| = 24$ unidades cúbicas, "
            "e o volume do tetraedro corresponde a um sexto desse valor:\n"
            "$$V_{\\text{tet}} = \\frac{24}{6} = 4\\text{ unidades cúbicas.}$$\n\n"
            "**Resposta:** a) $[a, b, c] = 24 \\ne 0$; b) $V_{\\text{par}} = 24$ e $V_{\\text{tet}} = 4$."
        ),
        "import sympy as sp\nM = sp.Matrix([[2, 1, 0], [1, 3, -1], [0, 2, 4]])\nd = abs(int(M.det()))\nRESULT = (d, d // 6)",
        "(24, 4)",
    )

    # 02 — 2001 2ª Fase Universitário Q02 — geometria — medio
    add_item(
        2,
        "obm:2001:2ª Fase:Universitário:Q02",
        "geometria",
        "Universitário",
        "dissertativa",
        "medio",
        "distancia_planos_paralelos_r3",
        "Afastamento perpendicular entre os planos paralelos 2x - 2y + z = 3 e 2x - 2y + z = 15 em R³",
        "Vetor normal comum n = (2, -2, 1) com ||n|| = 3 => d = |15 - 3| / 3 = 4; projeção da origem em π_1: t = 3/9 = 1/3 => (2/3, -2/3, 1/3).",
        "Dois planos no espaço: π₁: 2x - 2y + z = 3 e π₂: 2x - 2y + z = 15.",
        "Distância perpendicular entre π₁ e π₂ e coordenadas do ponto de π₁ mais próximo da origem.",
        "Explorar o vetor normal unitário (2/3, -2/3, 1/3) para ambas as etapas.",
        "Distância entre planos paralelos e projeção da origem",
        (
            "No espaço $\\mathbb{R}^3$, considere os dois planos paralelos:\n"
            "$$\\pi_1: 2x - 2y + z = 3 \\qquad \\text{e} \\qquad \\pi_2: 2x - 2y + z = 15.$$\n\n"
            "a) Calcule o afastamento perpendicular $d(\\pi_1, \\pi_2)$ entre esses dois planos.\n"
            "b) Encontre as coordenadas do ponto $Q \\in \\pi_1$ situado à menor distância possível da origem $O(0, 0, 0)$."
        ),
        "A distância entre $ax + by + cz = d_1$ e $ax + by + cz = d_2$ vale $\\dfrac{|d_2 - d_1|}{\\sqrt{a^2 + b^2 + c^2}}$; em (b), $Q$ pertence à reta normal $(2t, -2t, t)$ que sai da origem.",
        (
            "**a)** Ambos os planos possuem o mesmo vetor normal $\\mathbf{n} = (2, -2, 1)$, de norma "
            "$\\|\\mathbf{n}\\| = \\sqrt{2^2 + (-2)^2 + 1^2} = \\sqrt{9} = 3$. Logo, a distância entre eles é:\n"
            "$$d(\\pi_1, \\pi_2) = \\frac{|15 - 3|}{3} = \\frac{12}{3} = 4.$$\n\n"
            "**b)** O ponto $Q \\in \\pi_1$ mais próximo da origem está sobre a reta normal por $O$, "
            "$Q = t(2, -2, 1) = (2t, -2t, t)$. Substituindo na equação de $\\pi_1$:\n"
            "$$2(2t) - 2(-2t) + t = 3 \\implies 9t = 3 \\implies t = \\frac{1}{3}.$$\n"
            "Logo, $Q = \\left(\\dfrac{2}{3},\\; -\\dfrac{2}{3},\\; \\dfrac{1}{3}\\right)$.\n\n"
            "**Resposta:** a) $d = 4$; b) $Q\\!\\left(\\dfrac{2}{3},\\; -\\dfrac{2}{3},\\; \\dfrac{1}{3}\\right)$."
        ),
        "from fractions import Fraction\nd = abs(15 - 3) // 3\nt = Fraction(3, 9)\nQ = (2*t, -2*t, t)\nRESULT = (d, Q)",
        "(4, (Fraction(2, 3), Fraction(-2, 3), Fraction(1, 3)))",
    )

    # 03 — 2001 2ª Fase Universitário Q03 — algebra — dificil
    add_item(
        3,
        "obm:2001:2ª Fase:Universitário:Q03",
        "algebra",
        "Universitário",
        "dissertativa",
        "dificil",
        "teorema_valor_intermediario_bissecao_cubica",
        "Existência de raiz real de g(x) = x³ + x - 3 em (1, 2) pelo TVI e refinamento por duas iterações de bisseção",
        "g(1) = -1 < 0, g(2) = 7 > 0 => raiz em (1, 2); g(1,5) = 1,875 > 0 => (1, 1,5); g(1,25) = 13/64 > 0 => raiz em (1, 1,25).",
        "Função polinomial g(x) = x³ + x - 3 no intervalo [1, 2].",
        "Prova de existência de raiz em (1, 2) pelo TVI e intervalo final após duas etapas do método da bisseção.",
        "Combinar continuidade/TVI com análise numérica exata de bisseção.",
        "Teorema do Valor Intermediário e método da bisseção",
        (
            "Considere a função polinomial $g(x) = x^3 + x - 3$ sobre o intervalo $[1, 2]$.\n\n"
            "a) Avaliando $g(1)$ e $g(2)$, justifique pelo Teorema do Valor Intermediário que $g$ possui "
            "ao menos uma raiz real em $(1, 2)$.\n"
            "b) Execute duas etapas do método da bisseção (avaliando primeiro no ponto médio $1{,}5$ e "
            "depois no ponto médio do subintervalo escolhido) para restringir a raiz a um intervalo de comprimento $0{,}25$."
        ),
        "Como $g$ é contínua e muda de sinal entre os extremos, sempre mantenha o subintervalo cujos extremos possuem sinais opostos.",
        (
            "**a)** Sendo polinomial, $g$ é contínua em $[1, 2]$. Como $g(1) = 1 + 1 - 3 = -1 < 0$ e "
            "$g(2) = 8 + 2 - 3 = 7 > 0$, o Teorema do Valor Intermediário garante a existência de $c \\in (1, 2)$ "
            "tal que $g(c) = 0$.\n\n"
            "**b)** Aplicando a bisseção em duas etapas:\n"
            "- **1ª iteração ($x = 1{,}5 = \\frac{3}{2}$):** $g\\!\\left(\\frac{3}{2}\\right) = \\frac{27}{8} + \\frac{3}{2} - 3 = \\frac{15}{8} = 1{,}875 > 0$. "
            "Como $g(1) < 0$ e $g(1{,}5) > 0$, a raiz está em $(1,\\; 1{,}5)$.\n"
            "- **2ª iteração ($x = 1{,}25 = \\frac{5}{4}$):** $g\\!\\left(\\frac{5}{4}\\right) = \\frac{125}{64} + \\frac{5}{4} - 3 = \\frac{125 + 80 - 192}{64} = \\frac{13}{64} > 0$. "
            "Como $g(1) < 0$ e $g(1{,}25) > 0$, a raiz está em $(1,\\; 1{,}25)$.\n\n"
            "**Resposta:** a) Demonstrado; b) Intervalo $(1,\\; 1{,}25)$."
        ),
        "from fractions import Fraction\ng = lambda x: x**3 + x - 3\nRESULT = (g(1) < 0, g(2) > 0, g(Fraction(3,2)) > 0, g(Fraction(5,4)) > 0)",
        "(True, True, True, True)",
    )

    # 04 — 2001 2ª Fase Universitário Q04 — geometria — dificil
    add_item(
        4,
        "obm:2001:2ª Fase:Universitário:Q04",
        "geometria",
        "Universitário",
        "dissertativa",
        "dificil",
        "comprimento_arco_parabola_semicubica",
        "Cálculo exato do comprimento de arco da curva y = x^{3/2} sobre o intervalo [0, 4]",
        "y' = (3/2)x^{1/2} => 1 + (y')² = 1 + (9/4)x; com u = 1 + (9/4)x (u de 1 a 10), L = (4/9)·(2/3)[u^{3/2}]_1^{10} = (8/27)(10√10 - 1).",
        "Arco da curva diferenciável y = x^{3/2} para 0 <= x <= 4.",
        "Integral do comprimento de arco e seu valor exato em forma radical.",
        "Explorar a substituição linear exata u = 1 + (9/4)x.",
        "Comprimento de arco da parábola semicúbica $y = x^{3/2}$",
        (
            "Considere o arco da parábola semicúbica $y = x^{3/2}$ para $x \\in [0, 4]$.\n\n"
            "a) Calcule $y'(x)$ e monte a integral definida do comprimento de arco "
            "$L = \\displaystyle\\int_{0}^{4} \\sqrt{1 + [y'(x)]^2}\\,dx$.\n"
            "b) Efetuando a substituição $u = 1 + \\dfrac{9}{4}x$, encontre o valor exato de $L$."
        ),
        "Como $y' = \\dfrac{3}{2}x^{1/2}$, temos $[y']^2 = \\dfrac{9}{4}x$, de modo que $du = \\dfrac{9}{4}\\,dx$ e os novos limites são $u = 1$ e $u = 10$.",
        (
            "**a)** Derivando, $y'(x) = \\dfrac{3}{2}x^{1/2}$, logo $[y'(x)]^2 = \\dfrac{9}{4}x$, e a integral é:\n"
            "$$L = \\int_{0}^{4} \\sqrt{1 + \\frac{9}{4}x}\\,dx.$$\n\n"
            "**b)** Fazendo $u = 1 + \\dfrac{9}{4}x$, temos $dx = \\dfrac{4}{9}\\,du$; para $x = 0$, $u = 1$; "
            "para $x = 4$, $u = 1 + 9 = 10$. Assim:\n"
            "$$L = \\frac{4}{9}\\int_{1}^{10} u^{1/2}\\,du = \\frac{4}{9} \\cdot \\frac{2}{3}\\Bigl[u^{3/2}\\Bigr]_{1}^{10} = \\frac{8}{27}\\bigl(10\\sqrt{10} - 1\\bigr).$$\n\n"
            "**Resposta:** a) $\\int_0^4 \\sqrt{1 + \\frac{9}{4}x}\\,dx$; b) $L = \\dfrac{8}{27}(10\\sqrt{10} - 1)$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', positive=True)\nL = sp.integrate(sp.sqrt(1 + sp.Rational(9, 4)*x), (x, 0, 4))\nRESULT = sp.simplify(L - sp.Rational(8, 27)*(10*sp.sqrt(10) - 1)) == 0",
        "True",
    )

    # 05 — 2001 2ª Fase Universitário Q05 — logica — dificil
    add_item(
        5,
        "obm:2001:2ª Fase:Universitário:Q05",
        "logica",
        "Universitário",
        "dissertativa",
        "dificil",
        "relacao_equivalencia_classes_residuais_mod5",
        "Verificação formal dos três axiomas de relação de equivalência para a ~ b <=> 5 | (a - b) e partição de Z",
        "Reflexiva (5|0), simétrica (5|(a-b) => 5|(b-a)), transitiva (soma das diferenças); 5 classes disjuntas; -7 = 5(-2) + 3 => classe [3].",
        "Relação binária ~ em Z definida por a ~ b <=> 5 divide (a - b).",
        "Prova de reflexividade, simetria e transitividade, número de classes de equivalência e representante canônico de -7.",
        "Exigir demonstração axioma por axioma e cuidado com resto euclidiano de inteiro negativo.",
        "Relação de equivalência e classes residuais módulo 5",
        (
            "Sobre o conjunto $\\mathbb{Z}$, defina a relação binária $a \\sim b$ se, e somente se, "
            "$5$ divide $a - b$.\n\n"
            "a) Demonstre formalmente que $\\sim$ é uma *relação de equivalência* (verificando reflexividade, "
            "simetria e transitividade).\n"
            "b) Quantas classes de equivalência distintas particionam $\\mathbb{Z}$ sob $\\sim$, e qual "
            "representante em $\\{0, 1, 2, 3, 4\\}$ pertence à mesma classe que $-7$?"
        ),
        "Em (a), escreva $a - b = 5k$ com $k \\in \\mathbb{Z}$ para cada propriedade. Em (b), escreva $-7 = 5(-2) + r$ com $0 \\le r \\le 4$.",
        (
            "**a)** Verificando os três axiomas para quaisquer $a, b, c \\in \\mathbb{Z}$:\n"
            "- **Reflexividade:** $a - a = 0 = 5 \\cdot 0$, logo $5 \\mid (a - a)$ e $a \\sim a$.\n"
            "- **Simetria:** se $a \\sim b$, existe $k \\in \\mathbb{Z}$ com $a - b = 5k$; então $b - a = 5(-k)$, logo $b \\sim a$.\n"
            "- **Transitividade:** se $a - b = 5k$ e $b - c = 5m$, somando obtemos $a - c = 5(k + m)$, logo $a \\sim c$.\n\n"
            "**b)** Pelo algoritmo da divisão por $5$, todo inteiro pertence a uma única das **$5$ classes** "
            "$[0], [1], [2], [3], [4]$. Como $-7 = 5(-2) + 3$, temos $-7 - 3 = -10 = 5(-2)$, logo $-7 \\sim 3$ "
            "(representante canônico $3$).\n\n"
            "**Resposta:** a) Demonstrado; b) $5$ classes; representante de $-7$ é $3$."
        ),
        "RESULT = (5, (-7) % 5)",
        "(5, 3)",
    )

    # 06 — 2001 2ª Fase Universitário Q06 — algebra — dificil
    add_item(
        6,
        "obm:2001:2ª Fase:Universitário:Q06",
        "algebra",
        "Universitário",
        "dissertativa",
        "dificil",
        "polinomio_maclaurin_seno_erro_lagrange",
        "Aproximação racional de sen(0,1) pelo polinômio de Maclaurin de grau 3 e cota de erro de Lagrange",
        "P_3(x) = x - x³/6 => P_3(1/10) = 1/10 - 1/6000 = 599/6000; como f^(4)(0)=0, erro limitado por |f^(5)(c)|·(0,1)^5 / 5! <= 10^{-5}/120 = 1/12000000.",
        "Função f(x) = sen(x) aproximada em torno de x = 0 até ordem 3 em x = 0,1.",
        "Polinômio de Maclaurin P_3(x), fração irredutível P_3(0,1) e cota superior de erro pelo resto de Lagrange.",
        "Usar a simetria ímpar de sen(x) para obter erro de ordem 5 já com polinômio de grau 3.",
        "Expansão cúbica de $\\operatorname{sen} x$ na origem e erro de Lagrange",
        (
            "Considere a função trigonométrica $f(x) = \\operatorname{sen} x$ analisada nas vizinhanças de $x = 0$.\n\n"
            "a) Calcule as derivadas sucessivas até quarta ordem em $x = 0$ para escrever a aproximação cúbica "
            "de Taylor $P_3(x)$ centrada na origem, e expresse $P_3(0{,}1)$ como razão simplificada entre inteiros coprimos.\n"
            "b) Como $P_3(x) = P_4(x)$ e $|f^{(5)}(c)| = |\\cos c| \\le 1$, aplique a fórmula do resto de "
            "Lagrange para provar que $|\\operatorname{sen}(0{,}1) - P_3(0{,}1)| \\le \\dfrac{1}{12\\,000\\,000}$."
        ),
        "As derivadas em $0$ são $0, 1, 0, -1, 0$, dando $P_3(x) = x - \\dfrac{x^3}{6}$; o termo de resto de ordem $5$ tem denominador $5! = 120$ e numerador $(0{,}1)^5 = 10^{-5}$.",
        (
            "**a)** Avaliando em $x = 0$: $f(0) = 0$, $f'(0) = 1$, $f''(0) = 0$, $f'''(0) = -1$ e $f^{(4)}(0) = 0$. "
            "Portanto:\n"
            "$$P_3(x) = x - \\frac{x^3}{3!} = x - \\frac{x^3}{6}.$$\n"
            "Em $x = \\dfrac{1}{10}$:\n"
            "$$P_3\\!\\left(\\frac{1}{10}\\right) = \\frac{1}{10} - \\frac{1}{6\\,000} = \\frac{600 - 1}{6\\,000} = \\frac{599}{6\\,000}.$$\n\n"
            "**b)** Como o termo de grau $4$ é nulo ($P_4(x) = P_3(x)$), o resto de Lagrange de ordem $5$ garante "
            "a existência de $c \\in (0,\\; 0{,}1)$ tal que:\n"
            "$$\\left|\\operatorname{sen}(0{,}1) - P_3(0{,}1)\\right| = \\frac{|\\cos c|}{5!}(0{,}1)^5 \\le \\frac{1}{120} \\cdot \\frac{1}{100\\,000} = \\frac{1}{12\\,000\\,000}.$$\n\n"
            "**Resposta:** a) $P_3(x) = x - \\dfrac{x^3}{6}$ e $\\dfrac{599}{6\\,000}$; b) Demonstrado."
        ),
        "from fractions import Fraction\nimport math\np3 = Fraction(1, 10) - Fraction(1, 6000)\nbound = Fraction(1, 120 * 10**5)\nassert abs(math.sin(0.1) - float(p3)) <= float(bound)\nRESULT = (p3, bound)",
        "(Fraction(599, 6000), Fraction(1, 12000000))",
    )

    # 07 — 2001 3ª Fase Geral Q01 — N1 — dissertativa — algebra — medio
    add_item(
        7,
        "obm:2001:3ª Fase:Geral:Q01",
        "algebra",
        "Nível 1",
        "dissertativa",
        "medio",
        "regra_tres_composta_produtividade_impressoras",
        "Produtividade unitária e tempo de produção de folhetos por impressoras idênticas em regime constante",
        "4 impressoras × 5 horas = 20 máquinas-hora produzem 1200 folhetos => 60 folhetos/(máquina·hora); 6 impressoras fazem 360 folhetos/h => 2880/360 = 8 horas.",
        "4 impressoras idênticas produzem 1200 folhetos em 5 horas; nova meta: 2880 folhetos com 6 impressoras.",
        "Taxa individual por impressora-hora e tempo total necessário para o novo lote.",
        "Substituir regra de três mecânica pela taxa invariante de produção por máquina-hora.",
        "Produtividade por máquina-hora em gráfica",
        (
            "Em uma gráfica escolar, $4$ impressoras idênticas funcionando simultaneamente no mesmo ritmo "
            "produzem $1\\,200$ folhetos em $5$ horas.\n\n"
            "a) Calcule quantos folhetos uma única impressora produz em $1$ hora.\n"
            "b) Mantendo o mesmo ritmo, em quantas horas $6$ dessas impressoras produzirão $2\\,880$ folhetos?"
        ),
        "Divida $1\\,200$ por $4 \\times 5 = 20$ para obter a produção de $1$ impressora em $1$ hora; depois multiplique por $6$ para obter a taxa horária do novo grupo.",
        (
            "**a)** Em $5$ horas, $4$ impressoras acumulam $4 \\times 5 = 20$ impressoras-hora. "
            "Logo, a produtividade individual é:\n"
            "$$\\frac{1\\,200}{20} = 60\\text{ folhetos por hora por impressora.}$$\n\n"
            "**b)** Com $6$ impressoras operando juntas, a produção horária sobe para $6 \\times 60 = 360$ folhetos/hora. "
            "Para imprimir $2\\,880$ folhetos:\n"
            "$$t = \\frac{2\\,880}{360} = 8\\text{ horas.}$$\n\n"
            "**Resposta:** a) $60$ folhetos/hora; b) $8$ horas."
        ),
        "rate = 1200 // (4 * 5)\nhours = 2880 // (6 * rate)\nRESULT = (rate, hours)",
        "(60, 8)",
    )

    # 08 — 2001 3ª Fase Geral Q02 — N2 — dissertativa — teoria-dos-numeros — medio
    add_item(
        8,
        "obm:2001:3ª Fase:Geral:Q02",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "medio",
        "ciclo_dois_digitos_finais_potencia_7",
        "Determinação dos dois dígitos finais de 7²⁰ e 7²² usando a congruência 7⁴ = 2401 ≡ 1 (mod 100)",
        "7⁴ = 2401 ≡ 1 (mod 100) => 7²⁰ = (7⁴)⁵ ≡ 1 (mod 100) (termina em 01) e 7²² ≡ 49 (mod 100) (termina em 49).",
        "Potências 7²⁰ e 7²² analisadas módulo 100.",
        "Dois algarismos finais (dezenas e unidades) de 7²⁰ e de 7²².",
        "Explorar 7⁴ = 2401 ≡ 1 (mod 100) sem necessidade de Teorema de Euler completo.",
        "Ciclo de ordem 4 das potências de $7$ módulo 100",
        (
            "a) Calcule $7^4$ e verifique que $7^4 \\equiv 1 \\pmod{100}$.\n"
            "b) Utilizando essa congruência curta, informe o par de algarismos das dezenas e unidades "
            "na escrita decimal de $7^{20}$ e de $7^{22}$."
        ),
        "Como $7^4 = 49^2 = 2401$ termina em `01`, qualquer potência $(7^4)^k$ também termina em `01`.",
        (
            "**a)** Como $7^2 = 49$, temos $7^4 = 49^2 = (50 - 1)^2 = 2500 - 100 + 1 = 2401 \\equiv 1 \\pmod{100}$.\n\n"
            "**b)** Elevando à quinta potência módulo $100$:\n"
            "- $7^{20} = (7^4)^5 \\equiv 1^5 = 1 \\pmod{100}$ $\\implies$ termina em `01`;\n"
            "- $7^{22} = 7^{20} \\cdot 7^2 \\equiv 1 \\cdot 49 = 49 \\pmod{100}$ $\\implies$ termina em `49`.\n\n"
            "**Resposta:** a) $7^4 = 2401 \\equiv 1 \\pmod{100}$; b) `01` para $7^{20}$ e `49` para $7^{22}$."
        ),
        "RESULT = (7**4, pow(7, 20, 100), pow(7, 22, 100))",
        "(2401, 1, 49)",
    )

    # 09 — 2001 3ª Fase Geral Q03 — N3 — dissertativa — geometria — dificil
    add_item(
        9,
        "obm:2001:3ª Fase:Geral:Q03",
        "geometria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "mediatriz_analitica_lugar_geometrico",
        "Dedução da equação geral da mediatriz do segmento ligando A(-1, 2) e B(5, 6) como lugar geométrico",
        "PA² = PB² => (x+1)² + (y-2)² = (x-5)² + (y-6)² => 12x + 8y = 56 => 3x + 2y - 14 = 0; interseção com Oy em (0, 7).",
        "Dois pontos fixos A(-1, 2) e B(5, 6) no plano cartesiano.",
        "Equação geral da mediatriz de AB pela condição de equidistância PA = PB e ponto onde ela cruza o eixo Oy.",
        "Derivar a mediatriz diretamente de PA² = PB² e conferir que passa pelo ponto médio (2, 4).",
        "Lugar geométrico da mediatriz no plano cartesiano",
        (
            "Considere os pontos fixos $A(-1, 2)$ e $B(5, 6)$ no plano cartesiano.\n\n"
            "a) Impondo a condição de equidistância $PA^2 = PB^2$ para um ponto genérico $P(x, y)$, "
            "deduza a equação geral (com coeficientes inteiros coprimos) da reta mediatriz do segmento $AB$.\n"
            "b) Indique o ponto em que essa mediatriz cruza o eixo vertical das ordenadas ($Oy$)."
        ),
        "Expanda $(x + 1)^2 + (y - 2)^2 = (x - 5)^2 + (y - 6)^2$, cancele $x^2$ e $y^2$ e simplifique os coeficientes dividindo pelo seu MDC.",
        (
            "**a)** Pela igualdade das distâncias ao quadrado:\n"
            "$$(x + 1)^2 + (y - 2)^2 = (x - 5)^2 + (y - 6)^2$$\n"
            "$$x^2 + 2x + 1 + y^2 - 4y + 4 = x^2 - 10x + 25 + y^2 - 12y + 36$$\n"
            "$$12x + 8y - 56 = 0 \\implies 3x + 2y - 14 = 0$$\n"
            "(dividindo por $4$; conferência no ponto médio $M(2, 4)$: $3(2) + 2(4) - 14 = 0$).\n\n"
            "**b)** Sobre o eixo $Oy$, temos $x = 0$: $2y - 14 = 0 \\implies y = 7$, logo o ponto de interseção é $(0, 7)$.\n\n"
            "**Resposta:** a) $3x + 2y - 14 = 0$; b) $(0, 7)$."
        ),
        "import sympy as sp\nx, y = sp.symbols('x y')\neq = sp.expand((x + 1)**2 + (y - 2)**2 - ((x - 5)**2 + (y - 6)**2)) / 4\ny_int = int(sp.solve(eq.subs(x, 0), y)[0])\nRESULT = (str(eq), (0, y_int))",
        "('3*x + 2*y - 14', (0, 7))",
    )

    # 10 — 2001 3ª Fase Geral Q04 — N1 — dissertativa — geometria — dificil (SVG)
    add_item(
        10,
        "obm:2001:3ª Fase:Geral:Q04",
        "geometria",
        "Nível 1",
        "dissertativa",
        "dificil",
        "cantos_externos_circulo_inscrito_quadrado",
        "Área dos quatro cantos externos e perímetro de um canto entre um quadrado de lado 12 cm e seu círculo inscrito",
        "Área sombreada = 12² - π·6² = 144 - 36π cm²; cada canto é delimitado por dois segmentos de 6 cm e um arco de 90° (2π·6/4 = 3π) => perímetro = 12 + 3π cm.",
        "Quadrado ABCD de lado 12 cm com círculo inscrito de raio 6 cm e quatro cantos externos sombreados.",
        "Área total sombreada dos quatro cantos e perímetro do contorno de um único canto sombreado.",
        "Combinar subtração de áreas com comprimento de arco de quadrante no perímetro de um canto.",
        "Regiões de canto entre quadrado e círculo inscrito",
        (
            "Uma chapa metálica quadrada $ABCD$, medindo $12\\,\\text{cm}$ em cada lado, tem recortado em seu "
            "interior o maior disco circular possível, de raio $r = 6\\,\\text{cm}$, tangente aos quatro lados "
            "nos respectivos pontos médios. As quatro aparas de canto remanescentes aparecem sombreadas no esquema.\n\n"
            "a) Expresse, em termos de $\\pi$, a medida da superfície sombreada reunindo os quatro cantos.\n"
            "b) Calcule o comprimento do contorno (perímetro) de **apenas uma** dessas quatro peças de canto."
        ),
        "Em (a), subtraia a área do disco ($\\pi r^2$) da área do quadrado ($12^2$). Em (b), o contorno de um canto é formado por duas metades de lados ($6 + 6$) mais um quarto do perímetro da circunferência.",
        (
            "**a)** A área do quadrado é $12^2 = 144\\,\\text{cm}^2$ e a área do disco inscrito é "
            "$\\pi \\cdot 6^2 = 36\\pi\\,\\text{cm}^2$. Subtraindo, a superfície sombreada total vale:\n"
            "$$S = (144 - 36\\pi)\\,\\text{cm}^2.$$\n\n"
            "**b)** Cada canto sombreado é limitado por dois segmentos retos de comprimento $6\\,\\text{cm}$ "
            "(metades dos lados adjacentes) e por um arco circular de $90^\\circ$ ($\\frac{1}{4}$ da circunferência "
            "de comprimento $2\\pi \\cdot 6 = 12\\pi$, isto é, $3\\pi\\,\\text{cm}$). Logo, seu perímetro mede:\n"
            "$$P = 6 + 6 + 3\\pi = (12 + 3\\pi)\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $(144 - 36\\pi)\\,\\text{cm}^2$; b) $(12 + 3\\pi)\\,\\text{cm}$."
        ),
        "import sympy as sp\nS = 12**2 - sp.pi * 6**2\nP = 6 + 6 + 2*sp.pi*6 / 4\nRESULT = (str(S), str(P))",
        "('144 - 36*pi', '3*pi + 12')",
        figure=QuestionFigure(
            url=fig_10,
            alt="Quadrado ABCD de lado 12 cm com círculo inscrito de raio 6 cm e quatro cantos sombreados",
            caption="Quadrado ABCD (lado 12 cm) com círculo inscrito de raio 6 cm e cantos sombreados.",
        ),
        figure_archetype="quadrado_circulo_inscrito_cantos",
    )

    # 11 — 2001 3ª Fase Geral Q05 — N2 — dissertativa — geometria — dificil
    add_item(
        11,
        "obm:2001:3ª Fase:Geral:Q05",
        "geometria",
        "Nível 2",
        "dissertativa",
        "dificil",
        "particao_areas_triangulo_ceviana_mediana",
        "Partição de área em ΔXYZ (64 cm²) por uma ceviana dividindo a base na razão 3:5 e mediana interna",
        "YW/WZ = 3/5 => [XYW] = (3/8)·64 = 24 cm² e [XWZ] = 40 cm²; M ponto médio de XW => [MYW] = (1/2)[XYW] = 12 cm².",
        "Triângulo XYZ de área 64 cm² com ponto W sobre YZ tal que YW/WZ = 3/5 e ponto M bissectando XW.",
        "Áreas de ΔXYW, ΔXWZ e ΔMYW usando proporcionalidade de bases com mesma altura.",
        "Encadear duas divisões sucessivas de área por cevianas sem precisar de ângulos ou comprimentos.",
        "Proporcionalidade de áreas por cevianas sucessivas",
        (
            "Um triângulo $XYZ$ possui superfície total igual a $64\\,\\text{cm}^2$. Sobre o lado $YZ$, "
            "marca-se um ponto $W$ de modo que $\\dfrac{YW}{WZ} = \\dfrac{3}{5}$, e sobre o segmento $XW$ "
            "marca-se o ponto $M$ que o divide em duas metades congruentes ($XM = MW$).\n\n"
            "a) Utilizando a mesma altura relativa à reta $YZ$, calcule as superfícies de $\\triangle XYW$ e $\\triangle XWZ$.\n"
            "b) Obtenha a medida da região triangular $MYW$."
        ),
        "Triângulos que compartilham o mesmo vértice e têm bases colineares possuem áreas proporcionais às suas bases; no item (b), $YM$ é mediana de $\\triangle XYW$.",
        (
            "**a)** Como $\\triangle XYW$ e $\\triangle XWZ$ compartilham a mesma altura relativa à base $YZ$, "
            "suas áreas obedecem à razão $3 : 5$ ($3 + 5 = 8$ partes iguais):\n"
            "- $[XYW] = \\dfrac{3}{8} \\cdot 64 = 24\\,\\text{cm}^2$;\n"
            "- $[XWZ] = \\dfrac{5}{8} \\cdot 64 = 40\\,\\text{cm}^2$.\n\n"
            "**b)** Como $M$ divide $XW$ ao meio, $YM$ é mediana de $\\triangle XYW$, dividindo sua área "
            "em duas partes iguais:\n"
            "$$[MYW] = \\frac{1}{2}[XYW] = \\frac{24}{2} = 12\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $[XYW] = 24\\,\\text{cm}^2$ e $[XWZ] = 40\\,\\text{cm}^2$; b) $[MYW] = 12\\,\\text{cm}^2$."
        ),
        "xyw = 64 * 3 // 8\nxwz = 64 * 5 // 8\nmyw = xyw // 2\nRESULT = (xyw, xwz, myw)",
        "(24, 40, 12)",
    )

    # 12 — 2001 3ª Fase Geral Q06 — N3 — dissertativa — combinatoria — dificil
    add_item(
        12,
        "obm:2001:3ª Fase:Geral:Q06",
        "combinatoria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "contagem_funcoes_injetoras_estritamente_crescentes",
        "Contagem de funções totais, injetoras e estritamente crescentes de {1, 2, 3} em {1, 2, 3, 4, 5}",
        "Totais = 5³ = 125; injetoras = 5·4·3 = 60; estritamente crescentes = C(5, 3) = 10 (cada subconjunto de 3 imagens determina uma única ordem crescente).",
        "Conjuntos finitos A = {1, 2, 3} e B = {1, 2, 3, 4, 5}.",
        "Quantidades de funções totais, funções injetoras e funções estritamente crescentes f: A → B.",
        "Contrastando arranjo com repetição (n^k), arranjo simples (n!/(n-k)!) e combinação (C(n,k)) no mesmo par de conjuntos.",
        "Contagem de funções entre conjuntos finitos",
        (
            "Considere os conjuntos finitos $A = \\{1, 2, 3\\}$ e $B = \\{1, 2, 3, 4, 5\\}$.\n\n"
            "a) Calcule quantas funções $f: A \\to B$ existem no total e quantas delas são **injetoras**.\n"
            "b) Quantas funções $f: A \\to B$ são **estritamente crescentes** (isto é, $f(1) < f(2) < f(3)$)? Justifique."
        ),
        "Em (a), cada um dos $3$ elementos de $A$ escolhe uma imagem em $B$ ($5$ opções livres, ou $5, 4, 3$ sem repetição). Em (b), escolher uma função estritamente crescente equivale a escolher apenas o conjunto imagem de $3$ elementos distintos em $B$.",
        (
            "**a)** Para cada elemento de $A$, escolhemos sua imagem em $B$:\n"
            "- **Funções totais:** $5 \\times 5 \\times 5 = 5^3 = 125$;\n"
            "- **Funções injetoras:** sem repetir imagens, $5 \\times 4 \\times 3 = 60$.\n\n"
            "**b)** Toda função estritamente crescente é injetora e fica unicamente determinada pelo seu "
            "conjunto imagem $\\{f(1), f(2), f(3)\\} \\subset B$ (pois os $3$ valores escolhidos admitem uma "
            "única ordenação crescente). Logo, há exatamente:\n"
            "$$\\binom{5}{3} = \\frac{5 \\times 4}{2} = 10\\text{ funções estritamente crescentes.}$$\n\n"
            "**Resposta:** a) $125$ totais e $60$ injetoras; b) $10$ estritamente crescentes."
        ),
        "import math\nRESULT = (5**3, 5*4*3, math.comb(5, 3))",
        "(125, 60, 10)",
    )

    # 13 — 2000 1ª Fase Geral Q01 — N1 — ME — teoria-dos-numeros — facil (Key E)
    add_item(
        13,
        "obm:2000:1ª Fase:Geral:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "mmc_embalagens_12_e_18",
        "Menor quantidade positiva de itens que pode ser embalada exatamente em caixas de 12 ou de 18 unidades",
        "mmc(12, 18) = 36.",
        "Caixas de 12 unidades e caixas de 18 unidades sem sobras.",
        "Menor quantidade positiva comum de peças.",
        "Aplicar MMC de 12 e 18.",
        "Embalagem exata em lotes de $12$ ou $18$",
        "Uma metalúrgica embala parafusos exclusivamente em pacotes de $12$ peças ou em caixas de $18$ peças, sempre cheios. Qual é o menor estoque positivo de parafusos que pode ser distribuído sem sobras usando apenas pacotes de $12$ ou apenas caixas de $18$?",
        "Calcule o mínimo múltiplo comum $\\operatorname{mmc}(12, 18)$ listando os primeiros múltiplos de $18$: $18, 36, 54, \\dots$",
        (
            "Como $12 = 2^2 \\cdot 3$ e $18 = 2 \\cdot 3^2$, temos $\\operatorname{mmc}(12, 18) = 2^2 \\cdot 3^2 = 36$ parafusos.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.lcm(12, 18)",
        "36",
        options=[("A", "$6$"), ("B", "$24$"), ("C", "$30$"), ("D", "$72$"), ("E", "$36$")],
        correct_option="E",
    )

    # 14 — 2000 1ª Fase Geral Q02 — N2 — ME — algebra — facil (Key A)
    add_item(
        14,
        "obm:2000:1ª Fase:Geral:Q02",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "equacao_linear_fracionaria_denominadores_3_4",
        "Resolução da equação linear fracionária (x + 2)/3 - (x - 1)/4 = 2 eliminando denominadores",
        "Multiplicando por 12: 4(x + 2) - 3(x - 1) = 24 => x + 11 = 24 => x = 13.",
        "Equação do primeiro grau com frações (x + 2)/3 - (x - 1)/4 = 2.",
        "Valor da raiz real x.",
        "Atenção à distribuição do sinal negativo em -3(x - 1) = -3x + 3.",
        "Equação linear com denominadores $3$ e $4$",
        "Ao eliminar os denominadores da equação linear $\\dfrac{x + 2}{3} - \\dfrac{x - 1}{4} = 2$ multiplicando ambos os membros por $12$, obtém-se como solução única:",
        "Multiplique toda a equação por $12$ para obter $4(x + 2) - 3(x - 1) = 24$, cuidando do sinal de $-3(-1) = +3$.",
        (
            "Multiplicando ambos os lados por $12$:\n"
            "$$4(x + 2) - 3(x - 1) = 24 \\implies 4x + 8 - 3x + 3 = 24 \\implies x + 11 = 24 \\implies x = 13.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nCORRECT_LABEL = 'A'\nRESULT = int(sp.solve((x+2)/3 - (x-1)/4 - 2, x)[0])",
        "13",
        options=[("A", "$13$"), ("B", "$19$"), ("C", "$11$"), ("D", "$7$"), ("E", "$15$")],
        correct_option="A",
    )

    # 15 — 2000 1ª Fase Geral Q03 — N3 — ME — teoria-dos-numeros — facil (Key B)
    add_item(
        15,
        "obm:2000:1ª Fase:Geral:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "divisores_impares_fatoracao_72",
        "Contagem exclusiva dos divisores positivos ímpares de 72 = 2³ · 3²",
        "Divisores ímpares não podem conter o fator 2 => são apenas os divisores de 3² = 9: {1, 3, 9} => 3 divisores.",
        "Inteiro composto 72 = 2³ · 3².",
        "Quantidade de divisores positivos ímpares de 72.",
        "Descartar a potência de 2 na fórmula de contagem de divisores.",
        "Divisores positivos ímpares de $72$",
        "A decomposição prima de $72$ é $2^3 \\cdot 3^2$. Selecionando exclusivamente os divisores positivos **ímpares** de $72$ (ou seja, sem nenhum fator $2$), quantos divisores existem?",
        "Um divisor de $2^3 \\cdot 3^2$ é ímpar se, e somente se, o expoente do fator $2$ for $0$, restando apenas potências de $3$.",
        (
            "Descartando o fator $2^3$, os divisores positivos ímpares de $72$ são exatamente os divisores "
            "de $3^2 = 9$, isto é, $1$, $3$ e $9$ — exatamente $2 + 1 = 3$ divisores.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = sum(1 for d in range(1, 73) if 72 % d == 0 and d % 2 == 1)",
        "3",
        options=[("A", "$2$"), ("B", "$3$"), ("C", "$4$"), ("D", "$6$"), ("E", "$9$")],
        correct_option="B",
    )

    # 16 — 2000 1ª Fase Geral Q04 — N1 — ME — algebra — facil (Key C)
    add_item(
        16,
        "obm:2000:1ª Fase:Geral:Q04",
        "algebra",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "proporcionalidade_direta_cadernos_papelaria",
        "Custo proporcional de 8 cadernos sabendo que 5 cadernos idênticos custam R$ 42,50",
        "Preço unitário = 42,50 / 5 = 8,50 => 8 cadernos custam 8 · 8,50 = R$ 68,00.",
        "5 cadernos idênticos vendidos por R$ 42,50 sem desconto progressivo.",
        "Valor pago por 8 desses cadernos.",
        "Obter o preço unitário e multiplicar por 8.",
        "Proporcionalidade direta em compras escolares",
        "Em uma papelaria de bairro, um pacote com $5$ cadernos iguais sai por $\\text{R\\$}\\,42{,}50$, mantendo-se o mesmo valor unitário para qualquer quantidade. Quanto custará a compra de $8$ desses cadernos?",
        "Divida $42{,}50$ por $5$ para descobrir o preço de $1$ caderno ($\\text{R\\$}\\,8{,}50$) e multiplique por $8$.",
        (
            "Cada caderno custa $\\dfrac{42{,}50}{5} = \\text{R\\$}\\,8{,}50$. "
            "Logo, $8$ cadernos custam $8 \\times 8{,}50 = \\text{R\\$}\\,68{,}00$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = round((42.50 / 5) * 8)",
        "68",
        options=[
            ("A", "$\\text{R\\$}\\,64{,}00$"),
            ("B", "$\\text{R\\$}\\,66{,}50$"),
            ("C", "$\\text{R\\$}\\,68{,}00$"),
            ("D", "$\\text{R\\$}\\,70{,}00$"),
            ("E", "$\\text{R\\$}\\,72{,}00$"),
        ],
        correct_option="C",
    )

    # 17 — 2000 1ª Fase Geral Q05 — N2 — ME — logica — facil (Key D)
    add_item(
        17,
        "obm:2000:1ª Fase:Geral:Q05",
        "logica",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "ordenacao_linear_cinco_corredores",
        "Dedução do 2º colocado em uma prova com cinco corredores (Sofia, Maria, João, Pedro, Lucas)",
        "Sofia < Maria < João < Pedro e Lucas em 5º => ordem única: Sofia (1ª), Maria (2ª), João (3º), Pedro (4º), Lucas (5º).",
        "Cinco corredores sem empates: Sofia antes de Maria, Maria antes de João, Pedro depois de João e Lucas em último.",
        "Quem cruzou a linha em 2º lugar.",
        "Encadear a ordem total a partir da cadeia de desigualdades estritas.",
        "Ordenação estrita de cinco competidores",
        "Em um seminário escolar, cinco palestrantes — Sofia, Maria, João, Pedro e Lucas — apresentaram seus trabalhos em sequência, sem sobreposições. Sofia falou antes de Maria, Maria precedeu João, Pedro entrou após João e Lucas encerrou a programação. Qual palestrante ocupou a segunda apresentação?",
        "Encadeie as quatro relações de precedência em uma linha do $1^\\circ$ ao $5^\\circ$: Sofia $\\to$ Maria $\\to$ João $\\to$ Pedro $\\to$ Lucas.",
        (
            "Encadeando as informações, a única ordem compatível do $1^\\circ$ ao $5^\\circ$ lugar é: "
            "1º Sofia, 2º **Maria**, 3º João, 4º Pedro e 5º Lucas.\n\n"
            "**Alternativa correta:** D."
        ),
        "order = ['Sofia', 'Maria', 'João', 'Pedro', 'Lucas']\nCORRECT_LABEL = 'D'\nRESULT = order[1]",
        "Maria",
        options=[("A", "Sofia"), ("B", "João"), ("C", "Pedro"), ("D", "Maria"), ("E", "Lucas")],
        correct_option="D",
    )

    # 18 — 2000 1ª Fase Geral Q06 — N3 — ME — geometria — facil (Key E)
    add_item(
        18,
        "obm:2000:1ª Fase:Geral:Q06",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "valores_trigonometricos_notaveis_soma",
        "Avaliação exata da expressão trigonométrica cos 60° + sen 30° + tg 45°",
        "cos 60° = 1/2, sen 30° = 1/2, tg 45° = 1 => 1/2 + 1/2 + 1 = 2.",
        "Expressão trigonométrica com ângulos notáveis 30°, 45° e 60°.",
        "Valor exato da soma.",
        "Usar ângulos complementares cos 60° = sen 30° = 1/2 e tg 45° = 1.",
        "Soma de razões trigonométricas de ângulos notáveis",
        "Empregando os valores exatos das razões trigonométricas dos ângulos notáveis, a soma $\\cos 60^\\circ + \\operatorname{sen} 30^\\circ + \\operatorname{tg} 45^\\circ$ resulta em:",
        "Lembre que $\\cos 60^\\circ = \\operatorname{sen} 30^\\circ = \\dfrac{1}{2}$ e $\\operatorname{tg} 45^\\circ = 1$.",
        (
            "Substituindo cada valor notável:\n"
            "$$\\cos 60^\\circ + \\operatorname{sen} 30^\\circ + \\operatorname{tg} 45^\\circ = \\frac{1}{2} + \\frac{1}{2} + 1 = 2.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "import sympy as sp\nval = sp.cos(sp.pi/3) + sp.sin(sp.pi/6) + sp.tan(sp.pi/4)\nCORRECT_LABEL = 'E'\nRESULT = int(val)",
        "2",
        options=[("A", "$1$"), ("B", "$\\sqrt{2}$"), ("C", "$\\dfrac{3}{2}$"), ("D", "$\\sqrt{3}$"), ("E", "$2$")],
        correct_option="E",
    )

    # 19 — 2000 1ª Fase Geral Q07 — N1 — ME — teoria-dos-numeros — facil (Key A)
    add_item(
        19,
        "obm:2000:1ª Fase:Geral:Q07",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "produto_999_soma_algarismos",
        "Cálculo mental de 999 × 7 = 6993 e soma de seus algarismos",
        "999 × 7 = (1000 - 1) × 7 = 7000 - 7 = 6993 => soma dos algarismos = 6 + 9 + 9 + 3 = 27.",
        "Produto 999 × 7.",
        "Soma dos quatro algarismos do resultado.",
        "Aplicar distributiva 7(1000 - 1) para cálculo mental instantâneo.",
        "Cálculo mental de $999 \\times 7$ e seus dígitos",
        "Para multiplicar $999$ por $7$ sem armar a conta tradicional, um estudante substitui $999$ por $1\\,000 - 1$ e aplica a propriedade distributiva. Somando todos os dígitos do produto resultante, que total ele encontra?",
        "Calcule $7 \\times 1\\,000 - 7 = 6\\,993$ e some os quatro dígitos.",
        (
            "Pela propriedade distributiva, $999 \\times 7 = (1\\,000 - 1) \\times 7 = 7\\,000 - 7 = 6\\,993$. "
            "A soma de seus algarismos vale $6 + 9 + 9 + 3 = 27$.\n\n"
            "**Alternativa correta:** A."
        ),
        "s = sum(int(c) for c in str(999 * 7))\nCORRECT_LABEL = 'A'\nRESULT = s",
        "27",
        options=[("A", "$27$"), ("B", "$18$"), ("C", "$24$"), ("D", "$30$"), ("E", "$21$")],
        correct_option="A",
    )

    # 20 — 2000 1ª Fase Geral Q09 — N2 — ME — teoria-dos-numeros — medio (Key B)
    add_item(
        20,
        "obm:2000:1ª Fase:Geral:Q09",
        "teoria-dos-numeros",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "menor_potencia_de_2_acima_de_500",
        "Menor expoente natural k tal que 2^k supere 500",
        "2^8 = 256 <= 500 < 512 = 2^9 => menor expoente k = 9.",
        "Inequação exponencial 2^k > 500 sobre os naturais.",
        "Menor inteiro k que satisfaz 2^k > 500.",
        "Comparar potências consecutivas de base 2 em torno de 500.",
        "Menor potência de $2$ superior a $500$",
        "Em um experimento de duplicação celular, uma colônia dobra de tamanho a cada hora, multiplicando-se por $2^k$ após $k$ horas. Após quantas horas inteiras, no mínimo, o fator multiplicativo $2^k$ supera a marca de $500$?",
        "Teste as potências de $2$: $2^6 = 64$, $2^7 = 128$, $2^8 = 256$, $2^9 = 512$.",
        (
            "Como $2^8 = 256 < 500$ e $2^9 = 512 > 500$, o menor expoente inteiro que supera $500$ é $k = 9$.\n\n"
            "**Alternativa correta:** B."
        ),
        "k = next(i for i in range(20) if 2**i > 500)\nCORRECT_LABEL = 'B'\nRESULT = k",
        "9",
        options=[("A", "$8$"), ("B", "$9$"), ("C", "$10$"), ("D", "$7$"), ("E", "$11$")],
        correct_option="B",
    )

    # 21 — 2000 1ª Fase Geral Q10 — N3 — ME — geometria — medio (Key C)
    add_item(
        21,
        "obm:2000:1ª Fase:Geral:Q10",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "distancia_euclidiana_pontos_plano_cartesiano",
        "Distância euclidiana entre duas torres localizadas em A(-2, 1) e B(4, 9) no plano cartesiano",
        "Δx = 4 - (-2) = 6, Δy = 9 - 1 = 8 => d = sqrt(6² + 8²) = 10.",
        "Dois pontos A(-2, 1) e B(4, 9) em coordenadas cartesianas (em quilômetros).",
        "Distância em linha reta entre A e B.",
        "Reconhecer o triângulo retângulo 6-8-10 nas diferenças de coordenadas.",
        "Distância em linha reta entre coordenadas cartesianas",
        "Em um mapa cartesiano (com eixos graduados em quilômetros), duas antenas de rádio estão instaladas nas coordenadas $A(-2, 1)$ e $B(4, 9)$. Qual é o afastamento em linha reta entre essas duas antenas?",
        "Calcule $\\Delta x = 4 - (-2) = 6$ e $\\Delta y = 9 - 1 = 8$, depois aplique $\\sqrt{(\\Delta x)^2 + (\\Delta y)^2}$.",
        (
            "As diferenças de coordenadas são $\\Delta x = 4 - (-2) = 6$ e $\\Delta y = 9 - 1 = 8$. "
            "Logo, a distância euclidiana vale:\n"
            "$$d = \\sqrt{6^2 + 8^2} = \\sqrt{36 + 64} = \\sqrt{100} = 10\\,\\text{km}.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "import math\nCORRECT_LABEL = 'C'\nRESULT = math.isqrt((4 - (-2))**2 + (9 - 1)**2)",
        "10",
        options=[
            ("A", "$8\\,\\text{km}$"),
            ("B", "$12\\,\\text{km}$"),
            ("C", "$10\\,\\text{km}$"),
            ("D", "$14\\,\\text{km}$"),
            ("E", "$2\\sqrt{29}\\,\\text{km}$"),
        ],
        correct_option="C",
    )

    # 22 — 2000 1ª Fase Geral Q11 — N1 — ME — geometria — medio (Key D, SVG)
    add_item(
        22,
        "obm:2000:1ª Fase:Geral:Q11",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "perimetro_pentagono_quadrado_canto_cortado",
        "Perímetro do pentágono restante após recortar um canto retângulo 6-8-10 de um quadrado de lado 10 cm",
        "Hipotenusa TU = sqrt(6² + 8²) = 10; bordas restantes: TQ=4, QR=10, RS=10, SU=2 => perímetro = 4+10+10+2+10 = 36 cm.",
        "Quadrado PQRS (lado 10 cm) do qual se recorta o triângulo retângulo PTU com PT = 6 cm e PU = 8 cm.",
        "Perímetro do pentágono sombreado TQRSU.",
        "Comparar a hipotenusa 10 com a soma 6 + 8 = 14 dos dois catetos removidos (redução de 4 cm no perímetro).",
        "Perímetro após recorte triangular em um quadrado",
        (
            "De uma folha quadrada $PQRS$ de aresta $10\\,\\text{cm}$, recorta-se no canto superior esquerdo "
            "o triângulo retângulo $PTU$ de catetos $PT = 6\\,\\text{cm}$ e $PU = 8\\,\\text{cm}$, "
            "restando o pentágono sombreado $TQRSU$. Quanto mede o contorno total (perímetro) da peça pentagonal remanescente?"
        ),
        "Aplique Pitágoras para achar a borda inclinada $TU = \\sqrt{6^2 + 8^2} = 10\\,\\text{cm}$ e some as cinco arestas do pentágono: $TQ + QR + RS + SU + TU$.",
        (
            "A borda inclinada mede $TU = \\sqrt{6^2 + 8^2} = 10\\,\\text{cm}$. As cinco arestas do pentágono "
            "$TQRSU$ medem $TQ = 4$, $QR = 10$, $RS = 10$, $SU = 2$ e $TU = 10$ (em cm). "
            "Logo, o perímetro vale $4 + 10 + 10 + 2 + 10 = 36\\,\\text{cm}$.\n\n"
            "**Alternativa correta:** D."
        ),
        "import math\ntu = math.isqrt(6**2 + 8**2)\nCORRECT_LABEL = 'D'\nRESULT = (10 - 6) + 10 + 10 + (10 - 8) + tu",
        "36",
        options=[
            ("A", "$30\\,\\text{cm}$"),
            ("B", "$32\\,\\text{cm}$"),
            ("C", "$34\\,\\text{cm}$"),
            ("D", "$36\\,\\text{cm}$"),
            ("E", "$40\\,\\text{cm}$"),
        ],
        correct_option="D",
        figure=QuestionFigure(
            url=fig_22,
            alt="Quadrado PQRS de lado 10 cm com canto triangular PTU (6 cm por 8 cm) recortado",
            caption="Pentágono TQRSU obtido após o corte do triângulo retângulo PTU (catetos 6 cm e 8 cm).",
        ),
        figure_archetype="quadrado_canto_triangular_recortado",
    )

    # 23 — 2000 1ª Fase Geral Q12 — N2 — ME — algebra — medio (Key E)
    add_item(
        23,
        "obm:2000:1ª Fase:Geral:Q12",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "tangencia_parabola_eixo_abscissas",
        "Valor do parâmetro m para que a parábola y = x² - 6x + m tangencie o eixo das abscissas",
        "Tangência ao eixo Ox equivale a raiz real dupla (Δ = 0): (-6)² - 4(1)(m) = 0 => 36 = 4m => m = 9.",
        "Parábola quadrática y = x² - 6x + m com parâmetro real m.",
        "Valor de m que torna o vértice da parábola pertencente ao eixo Ox.",
        "Associar tangência geométrica ao anulamento do discriminante Δ = 0.",
        "Parábola tangente ao eixo das abscissas",
        "Para que o gráfico parabólico da função $f(x) = x^2 - 6x + m$ tangencie o eixo horizontal $Ox$ em um único ponto (raiz real dupla), o parâmetro real $m$ deve valer:",
        "Uma parábola tangencia o eixo $Ox$ quando o discriminante $\\Delta = b^2 - 4ac$ é igual a zero (ou complete o quadrado $(x - 3)^2$).",
        (
            "Impondo $\\Delta = 0$ na equação $x^2 - 6x + m = 0$:\n"
            "$$(-6)^2 - 4(1)(m) = 0 \\implies 36 - 4m = 0 \\implies m = 9$$\n"
            "(caso em que $f(x) = (x - 3)^2$, tangenciando $Ox$ em $x = 3$).\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 36 // 4",
        "9",
        options=[("A", "$3$"), ("B", "$6$"), ("C", "$12$"), ("D", "$-9$"), ("E", "$9$")],
        correct_option="E",
    )

    # 24 — 2000 1ª Fase Geral Q13 — N3 — ME — teoria-dos-numeros — medio (Key A)
    add_item(
        24,
        "obm:2000:1ª Fase:Geral:Q13",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "multiplos_comuns_4_e_6_ate_100",
        "Contagem de inteiros de 1 a 100 divisíveis simultaneamente por 4 e por 6 via MMC(4, 6) = 12",
        "Ser múltiplo de 4 e de 6 equivale a ser múltiplo de mmc(4, 6) = 12 => floor(100/12) = 8 números.",
        "Intervalo discreto {1, 2, ..., 100} e divisores 4 e 6.",
        "Quantidade de elementos múltiplos simultâneos de 4 e 6.",
        "Evitar o erro de multiplicar 4 × 6 = 24 em vez de usar mmc(4, 6) = 12.",
        "Múltiplos simultâneos de $4$ e $6$ até $100$",
        "Um sistema dispara alertas em todos os números de $1$ até $100$ que são simultaneamente divisíveis por $4$ e por $6$. Quantos alertas são disparados nesse intervalo?",
        "Ser divisível por $4$ e por $6$ ao mesmo tempo equivale a ser múltiplo de $\\operatorname{mmc}(4, 6) = 12$ (e não de $24$).",
        (
            "Como $\\operatorname{mmc}(4, 6) = 12$, buscamos os múltiplos positivos de $12$ até $100$: "
            "$12, 24, 36, 48, 60, 72, 84$ e $96$. Logo, há $\\left\\lfloor \\dfrac{100}{12} \\right\\rfloor = 8$ alertas.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = sum(1 for n in range(1, 101) if n % 4 == 0 and n % 6 == 0)",
        "8",
        options=[("A", "$8$"), ("B", "$4$"), ("C", "$10$"), ("D", "$12$"), ("E", "$6$")],
        correct_option="A",
    )

    # 25 — 2000 1ª Fase Geral Q14 — N1 — ME — algebra — medio (Key B)
    add_item(
        25,
        "obm:2000:1ª Fase:Geral:Q14",
        "algebra",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "inversao_percentual_desconto_15_porcento",
        "Cálculo do preço original de tabela de uma mochila vendida por R$ 136,00 após desconto de 15%",
        "0,85 · P = 136 => P = 136 / 0,85 = 160 reais (não somar 15% a 136).",
        "Preço promocional de R$ 136,00 já com redução de 15% sobre o valor original.",
        "Preço original antes do desconto.",
        "Combater o erro clássico de acrescentar 15% sobre o preço já descontado.",
        "Recuperação do preço original após desconto de $15\\%$",
        "Durante uma liquidação, uma mochila foi vendida por $\\text{R\\$}\\,136{,}00$, valor que já incorpora um desconto de $15\\%$ sobre o preço original de etiqueta. Qual era o preço original dessa mochila?",
        "Um desconto de $15\\%$ significa que o cliente pagou $85\\%$ do preço original $P$, isto é, $0{,}85 P = 136$.",
        (
            "Chamando de $P$ o preço de etiqueta, temos:\n"
            "$$0{,}85\\,P = 136 \\implies P = \\frac{136}{0{,}85} = \\frac{13\\,600}{85} = \\text{R\\$}\\,160{,}00.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'B'\nRESULT = int(136 / Fraction(85, 100))",
        "160",
        options=[
            ("A", "$\\text{R\\$}\\,156{,}40$"),
            ("B", "$\\text{R\\$}\\,160{,}00$"),
            ("C", "$\\text{R\\$}\\,151{,}00$"),
            ("D", "$\\text{R\\$}\\,165{,}00$"),
            ("E", "$\\text{R\\$}\\,170{,}00$"),
        ],
        correct_option="B",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (12 dissertativas + 13 objetivas).")


if __name__ == "__main__":
    main()
