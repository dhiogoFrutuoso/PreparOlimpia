"""Gera o lote obm_b8 (25 questões dissertativas da OBM + 2 SVGs formais)."""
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
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b8"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_retangulo_triangulo() -> str:
    """Diagrama formal: retângulo PQRS (16 x 9) com triângulo sombreado QTR e T sobre PS."""
    svg = EditorialSvg(
        480,
        280,
        aria_label="Retângulo PQRS de largura 16 cm e altura 9 cm, com ponto T sobre o lado superior PS (PT = 5 cm, TS = 11 cm) e triângulo QTR sombreado",
        bg=T["bg"],
    )
    # Retângulo: P=(75, 55), S=(395, 55), R=(395, 235), Q=(75, 235) -> largura 320 (20px/cm), altura 180 (20px/cm)
    px, py = 75.0, 55.0
    sx, sy = 395.0, 55.0
    rx, ry = 395.0, 235.0
    qx, qy = 75.0, 235.0
    tx, ty = px + 5.0 * 20.0, py  # (175, 55)

    svg.polygon([(px, py), (sx, sy), (rx, ry), (qx, qy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon(
        [(qx, qy), (tx, ty), (rx, ry)],
        fill=T["primary_soft"],
        fill_opacity=0.85,
        stroke=T["primary"],
        stroke_width=2.2,
    )
    # Altura tracejada de T até a base QR
    hx, hy = tx, qy
    svg.line(tx, ty, hx, hy, stroke=T["accent"], stroke_width=1.5, dash="5,4")

    # Marca de ângulo reto no pé H da altura
    s = 10.0
    svg.line(hx + s, hy, hx + s, hy - s, stroke=T["accent"], stroke_width=1.3)
    svg.line(hx + s, hy - s, hx, hy - s, stroke=T["accent"], stroke_width=1.3)

    # Pontos
    for x, y in [(px, py), (qx, qy), (rx, ry), (sx, sy), (tx, ty)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos dos vértices
    svg.text(px - 14, py + 4, "P", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(sx + 12, sy + 4, "S", size=14, weight=700, fill=T["ink"])
    svg.text(qx - 14, qy + 6, "Q", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(rx + 12, ry + 6, "R", size=14, weight=700, fill=T["ink"])
    svg.text(tx, ty - 14, "T", size=14, weight=700, fill=T["primary"], anchor="middle")

    # Cotas
    svg.text((px + tx) / 2, py - 12, "5 cm", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text((tx + sx) / 2, py - 12, "11 cm", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(px - 18, (py + qy) / 2 + 4, "9 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text(hx + 16, (ty + hy) / 2 + 6, "h = 9", size=12, weight=700, fill=T["accent"])
    svg.text((qx + rx) / 2, qy + 24, "16 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b8-07-retangulo-triangulo-sombreado.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_coroa_tangente() -> str:
    """Diagrama formal: coroa circular centrada em O com corda AB tangente ao círculo interno em T."""
    svg = EditorialSvg(
        420,
        320,
        aria_label="Duas circunferências concêntricas de centro O formando uma coroa circular sombreada, com corda AB da circunferência maior tangente à menor em T e medindo 24 cm",
        bg=T["bg"],
    )
    ox, oy = 210.0, 160.0
    r_out = 115.0
    r_in = 69.0

    # Círculo externo preenchido (coroa) e círculo interno branco
    svg.circle(ox, oy, r_out, fill=T["accent_soft"], stroke=T["ink"], stroke_width=2.2)
    svg.circle(ox, oy, r_in, fill=T["bg"], stroke=T["ink"], stroke_width=2.0)

    # Corda horizontal tangente ao círculo interno no topo: y = oy - r_in
    yt = oy - r_in
    dx = math.sqrt(r_out * r_out - r_in * r_in)
    ax, ay = ox - dx, yt
    bx, by = ox + dx, yt
    tx, ty = ox, yt

    # Corda AB, raio OT e raio OB
    svg.line(ax, ay, bx, by, stroke=T["primary"], stroke_width=2.4)
    svg.line(ox, oy, tx, ty, stroke=T["accent"], stroke_width=1.8, dash="5,4")
    svg.line(ox, oy, bx, by, stroke=T["ink"], stroke_width=1.8, dash="4,4")

    # Marca de ângulo reto em T
    s = 10.0
    svg.line(tx + s, ty, tx + s, ty + s, stroke=T["accent"], stroke_width=1.3)
    svg.line(tx + s, ty + s, tx, ty + s, stroke=T["accent"], stroke_width=1.3)

    # Pontos
    for x, y in [(ox, oy), (ax, ay), (bx, by), (tx, ty)]:
        svg.circle(x, y, 3.7, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ox - 12, oy + 16, "O", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(ax - 12, ay - 6, "A", size=14, weight=700, fill=T["primary"], anchor="end")
    svg.text(bx + 12, by - 6, "B", size=14, weight=700, fill=T["primary"])
    svg.text(tx, ty - 14, "T", size=14, weight=700, fill=T["accent"], anchor="middle")

    # Cotas
    svg.text(ox - 12, (oy + ty) / 2 + 4, "r", size=13, weight=700, fill=T["accent"], anchor="end")
    svg.text((ox + bx) / 2 + 12, (oy + by) / 2 + 14, "R", size=13, weight=700, fill=T["ink"])
    svg.text((ax + tx) / 2, ty - 12, "12 cm", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text((tx + bx) / 2, ty - 12, "12 cm", size=12, weight=700, fill=T["primary"], anchor="middle")

    fname = "obm-b8-23-coroa-circular-tangente.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_07 = build_svg_retangulo_triangulo()
    fig_23 = build_svg_coroa_tangente()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        topic: str,
        level: str,
        difficulty: str,
        domain: str,
        scenario: str,
        core_skill: str,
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
        figure: QuestionFigure | None = None,
        figure_archetype: str = "",
    ) -> None:
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = figure is not None
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="obm",
                area="matematica",
                targetPhase="Fase Única",
                targetLevel=level,
                targetType="dissertativa",
                topic=topic,
                subtopic="",
                difficulty=difficulty,
                coreSkill=core_skill,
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
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="obm",
            level=level,
            topic=topic,
            subtopic="",
            difficulty=difficulty,
            type="dissertativa",
            options=[],
            correctOption="",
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

    # 01 — 2019 Universitário Q01 — algebra — medio
    add_item(
        1,
        "obm:2019:Fase Única:Universitário:Q01",
        "algebra",
        "Universitário",
        "medio",
        "grupo_rotacoes_so2_potencia",
        "Propriedade de homomorfismo das matrizes de rotação em R² e cálculo da terceira potência em θ = π/6",
        "Verificar R_α R_β = R_{α+β} pelas fórmulas de adição trigonométrica e avaliar R_{π/6}³ = R_{π/2}.",
        "Produto matricial gera cos(α+β) e sen(α+β); logo R_{π/6}³ = R_{π/2} = [[0, -1], [1, 0]].",
        "Família de matrizes ortogonais de rotação R_θ em R².",
        "Prova de R_α R_β = R_{α+β} e matriz resultante de (R_{π/6})³.",
        "Evitar três multiplicações matriciais usando estrutura de grupo de SO(2).",
        "Composição de matrizes de rotação em $\\mathbb{R}^2$",
        (
            "Para qualquer ângulo real $\\theta$, considere a matriz de rotação plana "
            "$R(\\theta) = \\begin{pmatrix} \\cos\\theta & -\\operatorname{sen}\\theta \\\\ \\operatorname{sen}\\theta & \\cos\\theta \\end{pmatrix}$.\n\n"
            "a) Efetuando o produto matricial $R(\\alpha)\\,R(\\beta)$, demonstre que $R(\\alpha)\\,R(\\beta) = R(\\alpha + \\beta)$.\n"
            "b) Utilizando o item anterior, obtenha explicitamente as entradas da matriz $\\bigl(R(\\pi/6)\\bigr)^3$."
        ),
        "Ao multiplicar $R(\\alpha)$ por $R(\\beta)$, reconheça as identidades de adição $\\cos(\\alpha+\\beta) = \\cos\\alpha\\cos\\beta - \\operatorname{sen}\\alpha\\operatorname{sen}\\beta$ e $\\operatorname{sen}(\\alpha+\\beta) = \\operatorname{sen}\\alpha\\cos\\beta + \\cos\\alpha\\operatorname{sen}\\beta$.",
        (
            "**a)** Multiplicando as duas matrizes:\n"
            "$$R(\\alpha)\\,R(\\beta) = \\begin{pmatrix} \\cos\\alpha\\cos\\beta - \\operatorname{sen}\\alpha\\operatorname{sen}\\beta & -(\\cos\\alpha\\operatorname{sen}\\beta + \\operatorname{sen}\\alpha\\cos\\beta) \\\\ \\operatorname{sen}\\alpha\\cos\\beta + \\cos\\alpha\\operatorname{sen}\\beta & -\\operatorname{sen}\\alpha\\operatorname{sen}\\beta + \\cos\\alpha\\cos\\beta \\end{pmatrix}$$\n"
            "Pelas identidades de soma de arcos, isso coincide exatamente com $R(\\alpha + \\beta)$.\n\n"
            "**b)** Aplicando o resultado duas vezes:\n"
            "$$\\bigl(R(\\pi/6)\\bigr)^3 = R\\!\\left(3 \\cdot \\frac{\\pi}{6}\\right) = R\\!\\left(\\frac{\\pi}{2}\\right) = \\begin{pmatrix} 0 & -1 \\\\ 1 & 0 \\end{pmatrix}.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $\\begin{pmatrix} 0 & -1 \\\\ 1 & 0 \\end{pmatrix}$."
        ),
        "import sympy as sp\nt = sp.pi / 6\nR = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])\nR3 = sp.simplify(R**3)\nRESULT = [[int(R3[0,0]), int(R3[0,1])], [int(R3[1,0]), int(R3[1,1])]]",
        "[[0, -1], [1, 0]]",
    )

    # 02 — 2019 Universitário Q02 — algebra — medio
    add_item(
        2,
        "obm:2019:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "limite_indeterminacao_lhopital_taylor",
        "Cálculo do limite fundamental de segunda ordem lim_{x→0} (e^{2x} - 1 - 2x)/x² por L'Hôpital e série de Maclaurin",
        "Resolver a indeterminação 0/0 aplicando a regra de L'Hôpital duas vezes e conferir pela expansão de Taylor.",
        "1ª L'Hôpital: (2e^{2x} - 2)/(2x) = (e^{2x} - 1)/x; 2ª L'Hôpital: 2e^{2x}/1 -> 2. Taylor: e^{2x} = 1 + 2x + 2x² + O(x³) => limite 2.",
        "Quociente (e^{2x} - 1 - 2x) / x² na vizinhança de x = 0.",
        "Valor exato do limite quando x tende a 0 por L'Hôpital e confirmação via polinômio de Taylor.",
        "Contrastando derivação iterada com expansão assintótica local.",
        "Limite de indeterminação $0/0$ por L'Hôpital e Taylor",
        (
            "Considere a função $q(x) = \\dfrac{e^{2x} - 1 - 2x}{x^2}$ nas vizinhanças da origem.\n\n"
            "a) Calcule $\\displaystyle\\lim_{x \\to 0} q(x)$ aplicando a Regra de L'Hôpital (justificando as hipóteses em cada etapa).\n"
            "b) Confirme o resultado usando o polinômio de Maclaurin de grau $2$ da função $e^{2x}$."
        ),
        "Tanto o numerador quanto o denominador anulam-se em $x = 0$; após a primeira derivação, surge nova indeterminação $0/0$, exigindo uma segunda aplicação de L'Hôpital.",
        (
            "**a)** Em $x = 0$, $e^0 - 1 - 0 = 0$ e $0^2 = 0$ (indeterminação $0/0$, com funções deriváveis). "
            "Aplicando L'Hôpital pela primeira vez:\n"
            "$$L = \\lim_{x \\to 0} \\frac{2e^{2x} - 2}{2x} = \\lim_{x \\to 0} \\frac{e^{2x} - 1}{x}.$$\n"
            "Como persiste a indeterminação $0/0$, aplicamos L'Hôpital novamente:\n"
            "$$L = \\lim_{x \\to 0} \\frac{2e^{2x}}{1} = 2e^0 = 2.$$\n\n"
            "**b)** Pela série de Maclaurin, $e^{2x} = 1 + 2x + \\dfrac{(2x)^2}{2!} + O(x^3) = 1 + 2x + 2x^2 + O(x^3)$. "
            "Subtraindo $1 + 2x$ e dividindo por $x^2$, obtemos $2 + O(x) \\to 2$ quando $x \\to 0$.\n\n"
            "**Resposta:** $L = 2$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nRESULT = int(sp.limit((sp.exp(2*x) - 1 - 2*x)/x**2, x, 0))",
        "2",
    )

    # 03 — 2019 Universitário Q03 — algebra — dificil
    add_item(
        3,
        "obm:2019:Fase Única:Universitário:Q03",
        "algebra",
        "Universitário",
        "dificil",
        "teorema_fundamental_calculo_regra_cadeia",
        "Derivação de função definida por integral com limite superior variável x² via Teorema Fundamental do Cálculo",
        "Combinar TFC e regra da cadeia para calcular F'(x) sem integrar explicitamente 1/(1 + t³).",
        "F(x) = ∫_1^{x²} dt/(1+t³) => F'(x) = (2x)/(1 + x⁶); F'(1) = 2/2 = 1.",
        "Função F(x) = ∫_1^{x²} dt / (1 + t³) definida para x > 0.",
        "Expressão analítica da derivada F'(x) e coeficiente angular da reta tangente ao gráfico de F em x = 1.",
        "Aplicar TFC com composição u(x) = x² sem buscar primitiva fechada.",
        "Derivada de integral com limite superior variável",
        (
            "Para $x > 0$, defina a função $F$ pela integral definida:\n"
            "$$F(x) = \\int_{1}^{x^2} \\frac{dt}{1 + t^3}.$$\n\n"
            "a) Sem tentar encontrar uma primitiva elementar do integrando, obtenha $F'(x)$ pelo "
            "Teorema Fundamental do Cálculo e pela Regra da Cadeia.\n"
            "b) Escreva a equação da reta tangente ao gráfico de $y = F(x)$ no ponto de abscissa $x = 1$."
        ),
        "Escreva $F(x) = G(x^2)$ onde $G(u) = \\int_1^u \\frac{dt}{1+t^3}$, de modo que $F'(x) = G'(x^2) \\cdot 2x$; lembre-se ainda de quanto vale $F(1) = \\int_1^1 \\dots$.",
        (
            "**a)** Sendo $g(t) = \\dfrac{1}{1 + t^3}$ contínua em $(0, +\\infty)$, definimos "
            "$G(u) = \\int_1^u g(t)\\,dt$. Pelo Teorema Fundamental do Cálculo, $G'(u) = g(u)$. "
            "Como $F(x) = G(x^2)$, a Regra da Cadeia fornece:\n"
            "$$F'(x) = G'(x^2) \\cdot \\frac{d}{dx}(x^2) = \\frac{1}{1 + (x^2)^3} \\cdot 2x = \\frac{2x}{1 + x^6}.$$\n\n"
            "**b)** Em $x = 1$, temos $F(1) = \\int_1^1 \\dfrac{dt}{1 + t^3} = 0$ e inclinação "
            "$F'(1) = \\dfrac{2 \\cdot 1}{1 + 1^6} = 1$. Portanto, a reta tangente em $(1, 0)$ é:\n"
            "$$y - 0 = 1 \\cdot (x - 1) \\implies y = x - 1.$$\n\n"
            "**Resposta:** a) $F'(x) = \\dfrac{2x}{1 + x^6}$; b) $y = x - 1$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', positive=True)\ndF = 2*x / (1 + x**6)\nRESULT = (0, int(dF.subs(x, 1)))",
        "(0, 1)",
    )

    # 04 — 2019 Universitário Q04 — algebra — dificil
    add_item(
        4,
        "obm:2019:Fase Única:Universitário:Q04",
        "algebra",
        "Universitário",
        "dificil",
        "determinante_matriz_simetrica_constante",
        "Cálculo estrutural do determinante de matrizes 3×3 com diagonal a e demais entradas iguais a b",
        "Usar operações elementares de soma de colunas e subtração de linhas para fatorar det(M) = (a + 2b)(a - b)².",
        "Somando colunas 2 e 3 na coluna 1, fatora-se (a + 2b); subtraindo linha 1 das linhas 2 e 3 obtém-se matriz triangular com diagonal (1, a-b, a-b). Para a=5, b=2: 9·3² = 81.",
        "Matriz 3×3 simétrica M(a, b) com entradas diagonais iguais a a e fora da diagonal iguais a b.",
        "Fatoração exata de det M(a, b) por operações elementares e avaliação numérica para a = 5, b = 2.",
        "Evitar expansão bruta de Sarrus explorando invariância do determinante sob operações de linha/coluna.",
        "Fatoração do determinante de matriz simétrica $3 \\times 3$",
        (
            "Para escalares reais $a$ e $b$, defina a matriz circulante simétrica:\n"
            "$$M(a, b) = \\begin{pmatrix} a & b & b \\\\ b & a & b \\\\ b & b & a \\end{pmatrix}.$$\n\n"
            "a) Combinando somas de colunas e subtrações de linhas (sem aplicar Sarrus), estabeleça "
            "$\\det M(a, b) = (a + 2b)(a - b)^2$.\n"
            "b) Avalie $\\det M(5, 2)$ e identifique os valores de $a$ que tornam $M(a, 2)$ singular."
        ),
        "Substitua a 1ª coluna pela soma das três colunas para colocar $(a + 2b)$ em evidência; depois subtraia a 1ª linha da 2ª e da 3ª linhas.",
        (
            "**a)** Somando as colunas $2$ e $3$ à coluna $1$ (operação que preserva o determinante) "
            "e colocando $(a + 2b)$ em evidência na primeira coluna:\n"
            "$$\\det M(a, b) = \\det \\begin{pmatrix} a+2b & b & b \\\\ a+2b & a & b \\\\ a+2b & b & a \\end{pmatrix} "
            "= (a + 2b)\\det \\begin{pmatrix} 1 & b & b \\\\ 1 & a & b \\\\ 1 & b & a \\end{pmatrix}.$$\n"
            "Subtraindo a $1^\\text{a}$ linha da $2^\\text{a}$ e da $3^\\text{a}$ linhas:\n"
            "$$\\det M(a, b) = (a + 2b)\\det \\begin{pmatrix} 1 & b & b \\\\ 0 & a-b & 0 \\\\ 0 & 0 & a-b \\end{pmatrix} = (a + 2b)(a - b)^2.$$\n\n"
            "**b)** Para $a = 5$ e $b = 2$: $\\det M(5, 2) = (5 + 4)(5 - 2)^2 = 9 \\cdot 9 = 81$. "
            "Com $b = 2$, a matriz é singular ($\\det = 0$) exatamente quando $a + 4 = 0$ ou $a - 2 = 0$, "
            "isto é, $a \\in \\{-4, 2\\}$.\n\n"
            "**Resposta:** a) Demonstrado; b) $\\det M(5, 2) = 81$; singular para $a \\in \\{-4, 2\\}$."
        ),
        "import sympy as sp\na, b = sp.symbols('a b')\nM = sp.Matrix([[a, b, b], [b, a, b], [b, b, a]])\nassert sp.factor(M.det()) == (a + 2*b)*(a - b)**2\nRESULT = (int(M.det().subs({a: 5, b: 2})), sorted(int(v) for v in sp.solve(M.det().subs(b, 2), a)))",
        "(81, [-4, 2])",
    )

    # 05 — 2019 Universitário Q05 — teoria-dos-numeros — dificil
    add_item(
        5,
        "obm:2019:Fase Única:Universitário:Q05",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "divisibilidade_p2_menos_1_por_24",
        "Prova de que p² - 1 é sempre múltiplo de 24 para qualquer número primo p >= 5",
        "Fatorar p² - 1 = (p - 1)(p + 1) e mostrar divisibilidade simultânea por 8 e por 3.",
        "p >= 5 primo é ímpar => p-1 e p+1 são dois pares consecutivos (um deles múltiplo de 4) => 8 | (p²-1); como 3 ∤ p, um entre p-1 e p+1 é múltiplo de 3 => 24 | (p²-1); (29²-1)/24 = 35.",
        "Número primo p >= 5 e expressão p² - 1.",
        "Demonstração de que 24 divide p² - 1 e quociente exato para p = 29.",
        "Combinar produto de pares consecutivos com exclusão de resto 0 módulo 3.",
        "Divisibilidade de $p^2 - 1$ por $24$ para primos $p \\ge 5$",
        (
            "Todo número primo $p \\ge 5$ obedece a uma propriedade aritmética forte para o inteiro $p^2 - 1$.\n\n"
            "a) Fatorando $p^2 - 1$, mostre que ele admite simultaneamente os fatores $8$ e $3$, "
            "concluindo que $24 \\mid (p^2 - 1)$.\n"
            "b) Confirme a propriedade para $p = 29$, indicando o quociente exato $(29^2 - 1)/24$."
        ),
        "Fatore $p^2 - 1 = (p - 1)(p + 1)$ e analise separadamente os fatores coprimos $8$ (dois pares consecutivos) e $3$ (três inteiros consecutivos $p-1, p, p+1$).",
        (
            "**a)** Fatorando $p^2 - 1 = (p - 1)(p + 1)$:\n"
            "- **Divisibilidade por $8$:** Como $p \\ge 5$ é primo, $p$ é ímpar; logo $p - 1$ e $p + 1$ são "
            "dois inteiros pares consecutivos. Dentre dois pares consecutivos, um é múltiplo de $4$ e o outro "
            "é ao menos múltiplo de $2$, portanto $8 \\mid (p - 1)(p + 1)$.\n"
            "- **Divisibilidade por $3$:** Dos três inteiros consecutivos $p - 1, p, p + 1$, exatamente um é "
            "múltiplo de $3$. Sendo $p \\ge 5$ primo, $3 \\nmid p$; assim $3 \\mid (p - 1)(p + 1)$.\n\n"
            "Como $\\operatorname{mdc}(8, 3) = 1$, concluímos que $24 \\mid (p^2 - 1)$.\n\n"
            "**b)** Para $p = 29$: $\\dfrac{29^2 - 1}{24} = \\dfrac{28 \\times 30}{24} = \\dfrac{840}{24} = 35$.\n\n"
            "**Resposta:** a) Demonstrado; b) $35$."
        ),
        "import sympy as sp\nprimes = list(sp.primerange(5, 200))\nok = all((p*p - 1) % 24 == 0 for p in primes)\nRESULT = (ok, (29*29 - 1) // 24)",
        "(True, 35)",
    )

    # 06 — 2019 Universitário Q06 — algebra — dificil
    add_item(
        6,
        "obm:2019:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dificil",
        "serie_mercator_logaritmo_leibniz",
        "Derivação da série de Mercator para ln(1 + x) por integração termo a termo e estimativa de erro de Leibniz",
        "Integrar 1/(1 + t) = Σ (-1)^n t^n em [0, x] e aproximar ln(3/2) com os quatro primeiros termos.",
        "ln(1+x) = x - x²/2 + x³/3 - x⁴/4 + ...; em x = 1/2: S_4 = 1/2 - 1/8 + 1/24 - 1/64 = 77/192; erro <= (1/2)^5 / 5 = 1/160.",
        "Série geométrica 1/(1 + t) = Σ_{n=0}^∞ (-1)^n t^n válida em |t| < 1.",
        "Série de potências de ln(1 + x), soma parcial S_4 em x = 1/2 e cota superior de erro pelo critério de Leibniz.",
        "Combinar integração de série geométrica com estimativa de erro alternada.",
        "Série de Mercator para $\\ln(1 + x)$ e cota de Leibniz",
        (
            "Partindo da expansão geométrica $\\dfrac{1}{1 + t} = \\displaystyle\\sum_{n=0}^{\\infty} (-1)^n t^n$, "
            "válida para $|t| < 1$:\n\n"
            "a) Integrando termo a termo de $0$ até $x$ ($|x| < 1$), deduza a série de Mercator para $\\ln(1 + x)$.\n"
            "b) Usando os quatro primeiros termos dessa série em $x = \\dfrac{1}{2}$, obtenha uma aproximação "
            "racional irredutível para $\\ln\\!\\left(\\dfrac{3}{2}\\right)$ e informe a cota superior de erro "
            "fornecida pelo Critério das Séries Alternadas (Leibniz)."
        ),
        "A integral de $(-1)^n t^n$ de $0$ a $x$ vale $(-1)^n \\dfrac{x^{n+1}}{n+1}$; pelo critério de Leibniz, o erro ao truncar no $4^\\circ$ termo não ultrapassa o módulo do $5^\\circ$ termo.",
        (
            "**a)** Integrando termo a termo no intervalo $[0, x]$ (com $|x| < 1$):\n"
            "$$\\ln(1 + x) = \\int_{0}^{x} \\frac{dt}{1 + t} = \\sum_{n=0}^{\\infty} (-1)^n \\frac{x^{n+1}}{n + 1} = x - \\frac{x^2}{2} + \\frac{x^3}{3} - \\frac{x^4}{4} + \\dots$$\n\n"
            "**b)** Para $x = \\dfrac{1}{2}$, a soma dos quatro primeiros termos vale:\n"
            "$$S_4 = \\frac{1}{2} - \\frac{1}{8} + \\frac{1}{24} - \\frac{1}{64} = \\frac{96 - 24 + 8 - 3}{192} = \\frac{77}{192}.$$\n"
            "Como a série é alternada com termos decrescentes em módulo tendendo a zero, o Critério de Leibniz "
            "garante que o erro absoluto não supera o módulo do primeiro termo desprezado ($5^\\circ$ termo):\n"
            "$$\\left|\\ln\\!\\left(\\frac{3}{2}\\right) - \\frac{77}{192}\\right| \\le \\frac{(1/2)^5}{5} = \\frac{1}{160}.$$\n\n"
            "**Resposta:** a) $\\sum_{k=1}^{\\infty} (-1)^{k-1}\\frac{x^k}{k}$; b) $\\dfrac{77}{192}$ com erro $\\le \\dfrac{1}{160}$."
        ),
        "from fractions import Fraction\nimport math\ns4 = sum(Fraction((-1)**(k-1), k * (2**k)) for k in range(1, 5))\nerr = Fraction(1, 5 * 32)\nassert abs(math.log(1.5) - float(s4)) <= float(err)\nRESULT = (s4, err)",
        "(Fraction(77, 192), Fraction(1, 160))",
    )

    # 07 — 2018 Geral Q01 — Nível 1 — geometria — facil (SVG)
    add_item(
        7,
        "obm:2018:Fase Única:Geral:Q01",
        "geometria",
        "Nível 1",
        "facil",
        "invariancia_area_triangulo_retangulo",
        "Invariância da área do triângulo inscrito QTR em um retângulo PQRS de dimensões 16 cm por 9 cm",
        "Mostrar que base e altura do triângulo coincidem com as dimensões do retângulo e calcular as regiões complementares.",
        "[QTR] = 16·9/2 = 72 cm² (metade do retângulo, independente de T); [PQT] = 5·9/2 = 22,5 cm² e [STR] = 11·9/2 = 49,5 cm².",
        "Retângulo PQRS (16 cm × 9 cm) com ponto T no lado PS tal que PT = 5 cm e TS = 11 cm.",
        "Justificativa de que [QTR] equivale à metade do retângulo independentemente da posição de T e áreas dos dois triângulos brancos.",
        "Destacar a invariância de área sob deslizamento de vértice paralelo à base.",
        "Triângulo inscrito em retângulo e invariância de área",
        (
            "A placa retangular $PQRS$ mostrada no diagrama tem base $QR = 16\\,\\text{cm}$ e altura $PQ = 9\\,\\text{cm}$, "
            "com um vértice $T$ localizado na borda superior $PS$ ($PT = 5\\,\\text{cm}$ e $TS = 11\\,\\text{cm}$).\n\n"
            "a) Mostre que a superfície sombreada de $\\triangle QTR$ equivale sempre a $50\\%$ da superfície "
            "total de $PQRS$, independentemente do ponto $T$ escolhido sobre $PS$, e calcule esse valor.\n"
            "b) Determine separadamente as áreas dos dois triângulos retângulos brancos $PQT$ e $STR$."
        ),
        "A altura do triângulo $QTR$ em relação à base $QR$ é sempre a distância entre os lados paralelos $PS$ e $QR$, isto é, $9\\,\\text{cm}$.",
        (
            "**a)** Para qualquer posição de $T$ sobre o lado $PS$ (paralelo a $QR$), o triângulo $QTR$ "
            "possui base $QR = 16\\,\\text{cm}$ e altura $h = PQ = 9\\,\\text{cm}$. Portanto:\n"
            "$$[QTR] = \\frac{QR \\cdot PQ}{2} = \\frac{1}{2}[PQRS] = \\frac{16 \\times 9}{2} = 72\\,\\text{cm}^2.$$\n\n"
            "**b)** Os dois triângulos brancos são retângulos em $P$ e em $S$:\n"
            "- $[PQT] = \\dfrac{5 \\times 9}{2} = 22{,}5\\,\\text{cm}^2$;\n"
            "- $[STR] = \\dfrac{11 \\times 9}{2} = 49{,}5\\,\\text{cm}^2$.\n"
            "(Conferência: $22{,}5 + 49{,}5 = 72\\,\\text{cm}^2 = [QTR]$.)\n\n"
            "**Resposta:** a) $72\\,\\text{cm}^2$; b) $[PQT] = 22{,}5\\,\\text{cm}^2$ e $[STR] = 49{,}5\\,\\text{cm}^2$."
        ),
        "from fractions import Fraction\nqtr = 16 * 9 // 2\npqt = Fraction(5 * 9, 2)\nstr_a = Fraction(11 * 9, 2)\nassert pqt + str_a == qtr\nRESULT = (qtr, float(pqt), float(str_a))",
        "(72, 22.5, 49.5)",
        figure=QuestionFigure(
            url=fig_07,
            alt="Retângulo PQRS de 16 cm por 9 cm com ponto T sobre PS e triângulo sombreado QTR",
            caption="Retângulo PQRS (16 cm × 9 cm) dividido em triângulo central QTR e dois triângulos laterais.",
        ),
        figure_archetype="retangulo_triangulo_invariante",
    )

    # 08 — 2018 Geral Q02 — Nível 2 — algebra — facil
    add_item(
        8,
        "obm:2018:Fase Única:Geral:Q02",
        "algebra",
        "Nível 2",
        "facil",
        "divisao_proporcional_sociedade_oficina",
        "Repartição diretamente proporcional de lucro trimestral entre três sócios de uma marcenaria",
        "Calcular a constante de proporcionalidade k = lucro total / capital total e multiplicar por cada aporte.",
        "Capital total = 3000 + 5000 + 7000 = 15000 => k = 18000 / 15000 = 1,2 => partes: 3600, 6000, 8400.",
        "Aportes de R$ 3.000, R$ 5.000 e R$ 7.000 para repartição proporcional de R$ 18.000.",
        "Valor recebido por cada um dos três sócios e fração correspondente do lucro total.",
        "Destacar a constante de proporcionalidade k (rendimento por real investido).",
        "Divisão proporcional de lucro em uma sociedade",
        (
            "Três sócios abriram uma marcenaria com aportes iniciais de $\\text{R\\$}\\,3\\,000$, "
            "$\\text{R\\$}\\,5\\,000$ e $\\text{R\\$}\\,7\\,000$. Ao fim do primeiro semestre, decidiram "
            "repartir um lucro líquido de $\\text{R\\$}\\,18\\,000$ em parcelas diretamente proporcionais "
            "aos aportes realizados.\n\n"
            "Calcule quanto cada sócio receberá e qual é a razão (rendimento) obtida por real investido."
        ),
        "Some os três aportes para achar o capital total ($\\text{R\\$}\\,15\\,000$) e divida o lucro por esse total para encontrar o fator $k$.",
        (
            "O capital total investido é $3\\,000 + 5\\,000 + 7\\,000 = 15\\,000$ reais. "
            "A constante de proporcionalidade (rendimento por real aportado) vale:\n"
            "$$k = \\frac{18\\,000}{15\\,000} = \\frac{6}{5} = 1{,}2.$$\n\n"
            "Multiplicando cada aporte por $k = 1{,}2$:\n"
            "- $1^\\circ$ sócio: $3\\,000 \\times 1{,}2 = \\text{R\\$}\\,3\\,600$;\n"
            "- $2^\\circ$ sócio: $5\\,000 \\times 1{,}2 = \\text{R\\$}\\,6\\,000$;\n"
            "- $3^\\circ$ sócio: $7\\,000 \\times 1{,}2 = \\text{R\\$}\\,8\\,400$.\n"
            "Conferência: $3\\,600 + 6\\,000 + 8\\,400 = 18\\,000$.\n\n"
            "**Resposta:** $\\text{R\\$}\\,3\\,600$, $\\text{R\\$}\\,6\\,000$ e $\\text{R\\$}\\,8\\,400$ (rendimento de $1{,}2$ por real)."
        ),
        "cap = [3000, 5000, 7000]\nk = 18000 / sum(cap)\nRESULT = tuple(int(c * k) for c in cap)",
        "(3600, 6000, 8400)",
    )

    # 09 — 2018 Geral Q03 — Nível 3 — logica — facil
    add_item(
        9,
        "obm:2018:Fase Única:Geral:Q03",
        "logica",
        "Nível 3",
        "facil",
        "logica_verazes_mentirosos_trio",
        "Dedução lógica em um trio de habitantes (Alba, Beto e Caio) que sempre falam a verdade ou sempre mentem",
        "Testar as duas hipóteses para Beto (veraz ou mentiroso) e eliminar a que produz contradição lógica.",
        "Se Beto mente => Caio diz a verdade => Alba e Beto mentem => declaração de Alba ('Beto mente') seria verdadeira (contradição). Logo Beto diz a verdade, Caio mente e Alba mente.",
        "Três declarações encadeadas entre Alba, Beto e Caio em uma ilha de verazes e mentirosos.",
        "Classificação exata (veraz ou mentiroso) de cada um dos três habitantes com prova de unicidade.",
        "Exigir prova por redução ao absurdo do caso impossível.",
        "Verazes e mentirosos em três declarações encadeadas",
        (
            "Em uma ilha fictícia, cada habitante é **veraz** (sempre diz a verdade) ou **mentiroso** "
            "(sempre mente). Três moradores — Alba, Beto e Caio — fazem as seguintes afirmações:\n"
            "- **Alba:** \"Beto é mentiroso.\"\n"
            "- **Beto:** \"Caio é mentiroso.\"\n"
            "- **Caio:** \"Alba e Beto são ambos mentirosos.\"\n\n"
            "Determine, justificando por análise de casos, quem é veraz e quem é mentiroso."
        ),
        "Analise separadamente os dois casos possíveis para Beto (Beto é mentiroso vs. Beto é veraz) e verifique se a fala de Caio e a de Alba permanecem consistentes.",
        (
            "**Caso 1: Suponha que Beto seja mentiroso.**\n"
            "Então a fala de Alba (\"Beto é mentiroso\") é verdadeira, logo **Alba é veraz**. "
            "Por outro lado, como Beto mente ao dizer que Caio é mentiroso, **Caio é veraz**. "
            "Porém Caio afirma que Alba e Beto são ambos mentirosos, o que é falso (pois Alba é veraz) — **contradição**.\n\n"
            "**Caso 2: Beto é veraz.**\n"
            "Como Beto diz a verdade, **Caio é mentiroso**. Como Beto não é mentiroso, a afirmação de Alba "
            "(\"Beto é mentiroso\") é falsa, logo **Alba é mentirosa**. "
            "Por fim, a frase de Caio (\"Alba e Beto são ambos mentirosos\") é de fato falsa (pois Beto é veraz), "
            "o que é totalmente compatível com Caio ser mentiroso.\n\n"
            "**Resposta:** Beto é veraz; Alba e Caio são mentirosos."
        ),
        "sols = []\nfor A in (True, False):\n    for B in (True, False):\n        for C in (True, False):\n            if (A == (not B)) and (B == (not C)) and (C == ((not A) and (not B))):\n                sols.append((A, B, C))\nassert len(sols) == 1\nRESULT = sols[0]",
        "(False, True, False)",
    )

    # 10 — 2018 Geral Q04 — Nível 1 — logica — facil
    add_item(
        10,
        "obm:2018:Fase Única:Geral:Q04",
        "logica",
        "Nível 1",
        "facil",
        "pesagem_balanca_pratos_9_medalhas",
        "Identificação de uma medalha ligeiramente mais pesada dentre 9 idênticas em no máximo duas pesagens",
        "Particionar 9 objetos em 3 grupos ternários (3, 3, 3) e explorar os três desfechos da balança de pratos.",
        "Cada pesagem tem 3 resultados (esq, dir, equilíbrio), distinguindo até 3² = 9 casos em 2 pesagens: 1ª pesa 3 vs 3; 2ª pesa 1 vs 1 do trio mais pesado.",
        "9 medalhas visualmente idênticas (8 de igual massa e 1 ligeiramente mais pesada) e balança de dois pratos sem pesos.",
        "Estratégia garantida de 2 pesagens cobrindo todos os desfechos possíveis e justificativa do limite com 1 pesagem.",
        "Conectar árvores de decisão ternárias ao limite informacional 3^k.",
        "Identificação de medalha mais pesada em duas pesagens",
        (
            "Um ourives recebe $9$ medalhas visualmente idênticas: oito têm exatamente a mesma massa "
            "e uma única é ligeiramente mais pesada. Ele conta apenas com um dispositivo comparador de "
            "pratos em equilíbrio (sem massas calibradas).\n\n"
            "a) Descreva uma estratégia que garante descobrir a medalha mais pesada usando **no máximo $2$ pesagens**, "
            "indicando o que fazer em cada resultado possível.\n"
            "b) Explique brevemente por que $1$ única pesagem nunca é suficiente para garantir a identificação."
        ),
        "Divida as $9$ medalhas em três grupos de $3$ e compare dois desses grupos na primeira pesagem; se equilibrarem, a medalha mais pesada está no terceiro grupo.",
        (
            "**a)** Numere as medalhas e separe-as em três trios: $G_1 = \\{1,2,3\\}$, $G_2 = \\{4,5,6\\}$ e $G_3 = \\{7,8,9\\}$.\n"
            "- **1ª pesagem:** coloque $G_1$ no prato esquerdo e $G_2$ no prato direito.\n"
            "  - Se $G_1$ pender para baixo, a medalha mais pesada está em $G_1$.\n"
            "  - Se $G_2$ pender para baixo, está em $G_2$.\n"
            "  - Se houver equilíbrio, está em $G_3$.\n"
            "- **2ª pesagem:** chame de $\\{x, y, z\\}$ o trio selecionado e compare $x$ contra $y$.\n"
            "  - Se $x$ pender, a mais pesada é $x$; se $y$ pender, é $y$; se equilibrarem, é $z$.\n\n"
            "**b)** Uma única pesagem possui apenas $3$ resultados possíveis (esquerda desce, direita desce "
            "ou equilíbrio), podendo distinguir no máximo $3$ hipóteses — insuficiente para $9$ medalhas.\n\n"
            "**Resposta:** a) Estratégia ternária (3 vs 3, depois 1 vs 1); b) $1$ pesagem distingue no máximo $3 < 9$ casos."
        ),
        "RESULT = (3**2 >= 9, 3**1 >= 9)",
        "(True, False)",
    )

    # 11 — 2018 Geral Q05 — Nível 2 — logica — facil
    add_item(
        11,
        "obm:2018:Fase Única:Geral:Q05",
        "logica",
        "Nível 2",
        "facil",
        "lema_apertos_mao_clube_xadrez",
        "Lema dos apertos de mão em um clube com 7 enxadristas e impossibilidade de todos terem grau 3",
        "Usar Σ deg(v) = 2|E| (sempre par) para refutar 7 × 3 = 21 e construir o máximo de 10 partidas.",
        "Cada partida contribui com 2 para a soma dos jogos individuais; 7·3 = 21 é ímpar => impossível; máximo = floor(21/2) = 10 partidas (seis jogadores com 3 e um com 2).",
        "Clube com 7 jogadores de xadrez onde cada par joga no máximo uma vez.",
        "Prova de impossibilidade de todos terem jogado exatamente 3 partidas e maior número de partidas com cada um jogando no máximo 3.",
        "Aplicar o Lema dos Apertos de Mão (paridade da soma de graus) com construção explícita do extremo.",
        "Paridade de partidas em um clube de enxadristas",
        (
            "Em um clube de xadrez com $7$ participantes, duas pessoas podem se enfrentar no máximo uma vez.\n\n"
            "a) É possível que, em determinado instante, cada um dos $7$ enxadristas tenha disputado "
            "exatamente $3$ partidas? Justifique usando a soma das participações individuais.\n"
            "b) Mantendo o limite de no máximo $3$ partidas por participante, qual é o maior total de "
            "partidas que já podem ter sido realizadas?"
        ),
        "Cada partida envolve $2$ jogadores, logo somar a quantidade de partidas disputadas por cada um dos $7$ participantes resulta sempre no dobro do número total de partidas (um número par).",
        (
            "**a)** Seja $P$ o número total de partidas disputadas. Como cada partida conta $1$ vez para "
            "cada um de seus dois competidores, a soma dos números de partidas individuais vale sempre $2P$ (par). "
            "Se os $7$ jogadores tivessem disputado exatamente $3$ partidas cada, essa soma seria $7 \\times 3 = 21$ (ímpar), "
            "o que é **impossível**.\n\n"
            "**b)** Com no máximo $3$ partidas por jogador, temos $2P \\le 21 \\implies P \\le 10$. "
            "É possível atingir $P = 10$ partidas (por exemplo, seis jogadores com $3$ partidas e um jogador "
            "com $2$ partidas, somando $6 \\cdot 3 + 2 = 20 = 2 \\cdot 10$: basta tomar um ciclo $C_7$ de $7$ "
            "arestas e acrescentar $3$ cordas disjuntas ligando $6$ dos $7$ vértices).\n\n"
            "**Resposta:** a) Não é possível; b) $10$ partidas."
        ),
        "RESULT = ((7 * 3) % 2 == 0, (7 * 3) // 2)",
        "(False, 10)",
    )

    # 12 — 2018 Geral Q06 — Nível 3 — probabilidade-estatistica — facil
    add_item(
        12,
        "obm:2018:Fase Única:Geral:Q06",
        "probabilidade-estatistica",
        "Nível 3",
        "facil",
        "media_variancia_invariancia_translacao",
        "Cálculo de média, variância populacional e efeito de translação aditiva sobre cinco medições",
        "Calcular μ e σ² de {12, 15, 18, 21, 24} e demonstrar que somar +10 preserva σ².",
        "μ = 18; desvios {-6, -3, 0, 3, 6} => σ² = (36+9+0+9+36)/5 = 90/5 = 18; após +10, μ' = 28 e σ'² = 18.",
        "Conjunto de cinco medições {12, 15, 18, 21, 24} e transformação y_i = x_i + 10.",
        "Média e variância populacional originais, e novos valores após somar 10 a cada dado.",
        "Mostrar algebricamente que desvios (x_i + c) - (μ + c) cancelam a constante de translação.",
        "Média, variância e invariância sob translação",
        (
            "Um sensor registrou cinco medições consecutivas de temperatura (em $^\\circ\\text{C}$): "
            "$12,\\; 15,\\; 18,\\; 21,\\; 24$.\n\n"
            "a) Calcule a média aritmética $\\mu$ e a variância populacional $\\sigma^2$ desse conjunto.\n"
            "b) Se uma recalibração acrescentar exatamente $+10^\\circ\\text{C}$ a cada uma das cinco "
            "medições, quais serão a nova média $\\mu'$ e a nova variância $\\sigma'^2$? Justifique sem refazer todas as contas."
        ),
        "Calcule os desvios $x_i - \\mu$ para o item (a); para o item (b), observe o que acontece com o desvio $(x_i + 10) - (\\mu + 10)$.",
        (
            "**a)** A média aritmética vale:\n"
            "$$\\mu = \\frac{12 + 15 + 18 + 21 + 24}{5} = \\frac{90}{5} = 18.$$\n"
            "Os desvios em relação à média são $-6, -3, 0, +3, +6$. Logo, a variância populacional é:\n"
            "$$\\sigma^2 = \\frac{(-6)^2 + (-3)^2 + 0^2 + 3^2 + 6^2}{5} = \\frac{36 + 9 + 0 + 9 + 36}{5} = \\frac{90}{5} = 18.$$\n\n"
            "**b)** Ao somar $c = 10$ a cada dado, a média desloca-se na mesma constante: $\\mu' = \\mu + 10 = 28$. "
            "Porém cada desvio permanece idêntico, pois $(x_i + 10) - (\\mu + 10) = x_i - \\mu$; "
            "logo a variância é invariante: $\\sigma'^2 = \\sigma^2 = 18$.\n\n"
            "**Resposta:** a) $\\mu = 18$ e $\\sigma^2 = 18$; b) $\\mu' = 28$ e $\\sigma'^2 = 18$."
        ),
        "xs = [12, 15, 18, 21, 24]\nmu = sum(xs) // len(xs)\nvar = sum((x - mu)**2 for x in xs) // len(xs)\nRESULT = (mu, var, mu + 10, var)",
        "(18, 18, 28, 18)",
    )

    # 13 — 2018 Geral Q07 — Nível 1 — combinatoria — facil
    add_item(
        13,
        "obm:2018:Fase Única:Geral:Q07",
        "combinatoria",
        "Nível 1",
        "facil",
        "principio_multiplicativo_cardapio_restricao",
        "Contagem de combinações de refeição completa em um refeitório com uma restrição de incompatibilidade",
        "Aplicar princípio multiplicativo (4 × 5 × 3 = 60) e subtrair as 5 combinações que unem entrada e sobremesa proibidas.",
        "Total = 4·5·3 = 60; combinações proibidas (1 sopa fixa × 5 pratos × 1 sobremesa fixa) = 5 => válidas = 55.",
        "Cardápio com 4 entradas, 5 pratos principais e 3 sobremesas; uma entrada específica não pode acompanhar uma sobremesa específica.",
        "Total de cardápios sem restrição e total respeitando a incompatibilidade.",
        "Combinar princípio multiplicativo com subtração complementar simples.",
        "Combinações de cardápio com restrição de pareamento",
        (
            "Um refeitório escolar serve refeições compostas por $1$ entrada, $1$ prato principal e "
            "$1$ sobremesa, oferecendo $4$ opções de entrada, $5$ opções de prato principal e $3$ opções de sobremesa.\n\n"
            "a) Quantas combinações distintas de refeição completa podem ser montadas sem restrições?\n"
            "b) Se a nutricionista proibir que a entrada de *caldo verde* seja combinada com a sobremesa "
            "de *mousse de maracujá*, quantas combinações válidas permanecem disponíveis?"
        ),
        "Em (a), multiplique $4 \\times 5 \\times 3$. Em (b), conte quantas refeições juntam simultaneamente o caldo verde e a mousse de maracujá (variando apenas o prato principal) e subtraia do total.",
        (
            "**a)** Pelo Princípio Fundamental da Contagem:\n"
            "$$4 \\times 5 \\times 3 = 60\\text{ combinações.}$$\n\n"
            "**b)** Fixando a entrada *caldo verde* ($1$ opção) e a sobremesa *mousse de maracujá* ($1$ opção), "
            "restam $5$ escolhas para o prato principal, totalizando $1 \\times 5 \\times 1 = 5$ combinações proibidas. "
            "Subtraindo do total:\n"
            "$$60 - 5 = 55\\text{ combinações válidas.}$$\n\n"
            "**Resposta:** a) $60$; b) $55$."
        ),
        "RESULT = (4*5*3, 4*5*3 - 1*5*1)",
        "(60, 55)",
    )

    # 14 — 2018 Geral Q08 — Nível 2 — probabilidade-estatistica — facil
    add_item(
        14,
        "obm:2018:Fase Única:Geral:Q08",
        "probabilidade-estatistica",
        "Nível 2",
        "facil",
        "probabilidade_complementar_sem_reposicao",
        "Probabilidade de extrair ao menos uma ficha verde em duas retiradas sem reposição de um saco com 12 fichas",
        "Calcular a probabilidade do evento complementar (duas fichas brancas) e subtrair de 1.",
        "P(2 brancas) = (7/12)·(6/11) = 42/132 = 7/22 => P(>= 1 verde) = 1 - 7/22 = 15/22.",
        "Recipiente contendo 5 fichas verdes e 7 fichas brancas; sorteio sucessivo de 2 fichas sem reposição.",
        "Probabilidade de ambas serem brancas e probabilidade de surgir ao menos uma ficha verde.",
        "Mostrar a vantagem da probabilidade complementar sobre a soma de três casos.",
        "Retiradas sem reposição e evento complementar",
        (
            "Um saco opaco contém $5$ fichas verdes e $7$ fichas brancas, idênticas ao tato. "
            "Retiram-se ao acaso $2$ fichas sucessivamente e **sem reposição**.\n\n"
            "a) Encontre a chance de saírem duas fichas brancas.\n"
            "b) Pelo evento complementar, obtenha a chance de surgir ao menos uma ficha verde."
        ),
        "Na primeira retirada há $7$ fichas brancas entre $12$; após sair uma branca, restam $6$ brancas entre $11$. Depois subtraia de $1$.",
        (
            "**a)** Na primeira retirada, a probabilidade de sair branca é $\\dfrac{7}{12}$; na segunda "
            "(sem reposição), restam $6$ brancas em $11$ fichas:\n"
            "$$P(\\text{ambas brancas}) = \\frac{7}{12} \\cdot \\frac{6}{11} = \\frac{42}{132} = \\frac{7}{22}.$$\n\n"
            "**b)** O evento \"ao menos uma verde\" é o complementar exato de \"ambas brancas\":\n"
            "$$P(\\text{ao menos uma verde}) = 1 - \\frac{7}{22} = \\frac{15}{22}.$$\n\n"
            "**Resposta:** a) $\\dfrac{7}{22}$; b) $\\dfrac{15}{22}$."
        ),
        "from fractions import Fraction\np_bb = Fraction(7, 12) * Fraction(6, 11)\nRESULT = (p_bb, 1 - p_bb)",
        "(Fraction(7, 22), Fraction(15, 22))",
    )

    # 15 — 2018 Geral Q09 — Nível 3 — algebra — medio
    add_item(
        15,
        "obm:2018:Fase Única:Geral:Q09",
        "algebra",
        "Nível 3",
        "medio",
        "inequacao_racional_quadro_sinais",
        "Resolução da inequação racional (x² - 5x + 4)/(x - 2) <= 0 por fatoração e quadro de sinais",
        "Fatorar o numerador em (x - 1)(x - 4), excluir o polo x = 2 e montar o quadro de sinais nos quatro intervalos.",
        "Sinais de (x-1)(x-4)/(x-2): negativo em (-∞, 1], positivo em (1, 2), negativo em (2, 4], positivo em (4, +∞); inteiros positivos em S: {1, 3, 4}.",
        "Inequação racional (x² - 5x + 4) / (x - 2) <= 0 em R.",
        "Conjunto solução em notação de intervalos e lista dos inteiros positivos pertencentes a S.",
        "Destacar a proibição de multiplicar ambos os membros por (x - 2) sem analisar o sinal e a exclusão de x = 2.",
        "Inequação racional e estudo de sinais",
        (
            "Considere a inequação racional em $\\mathbb{R}$:\n"
            "$$\\frac{x^2 - 5x + 4}{x - 2} \\le 0.$$\n\n"
            "a) Fatorando o numerador e montando o quadro de sinais (lembrando que $x \\ne 2$), "
            "exiba o conjunto solução $S$ em notação de intervalos.\n"
            "b) Liste todos os inteiros estritamente positivos que pertencem a $S$."
        ),
        "Fatore $x^2 - 5x + 4 = (x - 1)(x - 4)$ e analise o sinal do quociente nos intervalos delimitados por $1$, $2$ e $4$, lembrando que $x = 2$ é ponto aberto.",
        (
            "**a)** Fatorando o numerador, a inequação torna-se $\\dfrac{(x - 1)(x - 4)}{x - 2} \\le 0$, "
            "com domínio $x \\ne 2$. Os pontos críticos $1, 2, 4$ dividem a reta real em quatro regiões:\n"
            "- $x < 1$: três fatores negativos $\\implies$ quociente **negativo**;\n"
            "- $1 < x < 2$: um positivo e dois negativos $\\implies$ quociente **positivo**;\n"
            "- $2 < x < 4$: dois positivos e um negativo $\\implies$ quociente **negativo**;\n"
            "- $x > 4$: três fatores positivos $\\implies$ quociente **positivo**.\n\n"
            "Incluindo os zeros do numerador ($x = 1$ e $x = 4$) e excluindo o polo ($x = 2$), obtemos:\n"
            "$$S = (-\\infty,\\; 1] \\cup (2,\\; 4].$$\n\n"
            "**b)** Os inteiros estritamente positivos em $S$ são $1$, $3$ e $4$.\n\n"
            "**Resposta:** a) $(-\\infty, 1] \\cup (2, 4]$; b) $\\{1, 3, 4\\}$."
        ),
        "pos_ints = [x for x in range(1, 20) if x != 2 and (x*x - 5*x + 4) / (x - 2) <= 0]\nRESULT = pos_ints",
        "[1, 3, 4]",
    )

    # 16 — 2018 Geral Q10 — Nível 1 — teoria-dos-numeros — medio
    add_item(
        16,
        "obm:2018:Fase Única:Geral:Q10",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "resto_potencia_modulo_9_criterio_soma",
        "Cálculo do resto de 2027¹⁵ na divisão por 9 usando soma de dígitos e redução de potências de 2",
        "Substituir 2027 ≡ 2+0+2+7 = 11 ≡ 2 (mod 9) e usar 2³ = 8 ≡ -1 (mod 9).",
        "2027 ≡ 2 (mod 9) => 2027¹⁵ ≡ 2¹⁵ = (2³)⁵ = 8⁵ ≡ (-1)⁵ = -1 ≡ 8 (mod 9).",
        "Potência 2027¹⁵ analisada módulo 9.",
        "Resto de 2027 na divisão por 9 e resto final de 2027¹⁵ na divisão por 9.",
        "Explorar 2³ ≡ -1 (mod 9) para cálculo mental exato sem expandir 2¹⁵.",
        "Resto de $2027^{15}$ módulo 9 via critério dos dígitos",
        (
            "Sem efetuar a expansão decimal de $2027^{15}$:\n\n"
            "a) Utilizando a soma dos algarismos, determine o resto da divisão de $2027$ por $9$.\n"
            "b) A partir do item anterior e notando que $2^3 = 8 \\equiv -1 \\pmod 9$, calcule o resto "
            "da divisão de $2027^{15}$ por $9$."
        ),
        "Como $10 \\equiv 1 \\pmod 9$, todo inteiro deixa o mesmo resto que a soma de seus dígitos na divisão por $9$; depois escreva $2^{15} = (2^3)^5$.",
        (
            "**a)** Pela congruência módulo $9$, o resto de um inteiro coincide com o resto da soma de seus "
            "algarismos: $2 + 0 + 2 + 7 = 11 \\equiv 2 \\pmod 9$. Logo, $2027$ deixa resto $2$ por $9$.\n\n"
            "**b)** Elevando à $15^\\text{a}$ potência módulo $9$ e agrupando em cubos:\n"
            "$$2027^{15} \\equiv 2^{15} = (2^3)^5 = 8^5 \\equiv (-1)^5 = -1 \\equiv 8 \\pmod 9.$$\n"
            "Portanto, $2027^{15}$ deixa resto $8$ na divisão por $9$.\n\n"
            "**Resposta:** a) Resto $2$; b) Resto $8$."
        ),
        "RESULT = (2027 % 9, pow(2027, 15, 9))",
        "(2, 8)",
    )

    # 17 — 2018 Geral Q11 — Nível 2 — algebra — medio
    add_item(
        17,
        "obm:2018:Fase Única:Geral:Q11",
        "algebra",
        "Nível 2",
        "medio",
        "progressao_aritmetica_simetria_termos",
        "Determinação da razão e da soma dos 10 primeiros termos de uma PA usando simetria de termos equidistantes",
        "Usar a_3 + a_7 = 2a_5 para isolar a_5 = 17, depois a_6 = 20, razão r = 3 e S_10 = 185.",
        "a_3 + a_7 = 2a_5 = 34 => a_5 = 17; a_5·a_6 = 340 => a_6 = 20 => r = 3, a_1 = 5, a_10 = 32 => S_10 = (5+32)·10/2 = 185.",
        "Progressão aritmética real satisfazendo a_3 + a_7 = 34 e a_5 · a_6 = 340.",
        "Termo médio a_5, razão r, termo inicial a_1 e somatório S_10 dos dez primeiros termos.",
        "Explorar a propriedade do termo central em PA para evitar sistema quadrático.",
        "Simetria de termos e soma em progressão aritmética",
        (
            "Em uma progressão aritmética real $(a_n)_{n \\ge 1}$, sabe-se que $a_3 + a_7 = 34$ e "
            "$a_5 \\cdot a_6 = 340$.\n\n"
            "a) Usando a propriedade de simetria dos termos equidistantes, obtenha $a_5$, $a_6$, a razão $r$ "
            "e o termo inicial $a_1$.\n"
            "b) Calcule a soma $S_{10} = \\displaystyle\\sum_{k=1}^{10} a_k$."
        ),
        "Como $5$ é a média aritmética dos índices $3$ e $7$, vale $a_3 + a_7 = 2a_5$; descoberto $a_5$, divida $340$ por $a_5$ para achar $a_6$ e $r = a_6 - a_5$.",
        (
            "**a)** Em qualquer progressão aritmética, $a_3 = a_5 - 2r$ e $a_7 = a_5 + 2r$, logo:\n"
            "$$a_3 + a_7 = 2a_5 = 34 \\implies a_5 = 17.$$\n"
            "Substituindo em $a_5 \\cdot a_6 = 340$, resulta $a_6 = \\dfrac{340}{17} = 20$. "
            "Assim, a razão vale $r = a_6 - a_5 = 20 - 17 = 3$, e o primeiro termo é "
            "$a_1 = a_5 - 4r = 17 - 12 = 5$.\n\n"
            "**b)** O décimo termo vale $a_{10} = a_1 + 9r = 5 + 27 = 32$. Logo:\n"
            "$$S_{10} = \\frac{(a_1 + a_{10}) \\cdot 10}{2} = (5 + 32) \\cdot 5 = 37 \\cdot 5 = 185.$$\n\n"
            "**Resposta:** a) $a_5 = 17$, $a_6 = 20$, $r = 3$, $a_1 = 5$; b) $S_{10} = 185$."
        ),
        "a = [5 + 3*k for k in range(10)]\nassert a[2] + a[6] == 34 and a[4] * a[5] == 340\nRESULT = (a[4], a[5], 3, a[0], sum(a))",
        "(17, 20, 3, 5, 185)",
    )

    # 18 — 2018 Geral Q12 — Nível 3 — probabilidade-estatistica — medio
    add_item(
        18,
        "obm:2018:Fase Única:Geral:Q12",
        "probabilidade-estatistica",
        "Nível 3",
        "medio",
        "distribuicao_binomial_arremessos_alvo",
        "Probabilidade binomial em 4 tentativas independentes com chance de sucesso 2/3 por tentativa",
        "Aplicar P(X = k) = C(4, k) p^k (1-p)^{4-k} para k = 3 e k = 4.",
        "P(X=3) = 4·(2/3)³·(1/3) = 32/81; P(X=4) = (2/3)⁴ = 16/81 => P(X >= 3) = 48/81 = 16/27.",
        "Quatro lançamentos independentes ao alvo, cada qual com probabilidade 2/3 de acerto.",
        "Probabilidade de exatamente 3 acertos e probabilidade de ao menos 3 acertos.",
        "Exigir derivação explícita dos coeficientes binomiais e simplificação irredutível.",
        "Distribuição binomial em quatro arremessos independentes",
        (
            "Em uma sessão de tiro com arco, uma atleta acerta o centro do alvo com probabilidade "
            "$p = \\dfrac{2}{3}$ em cada flecha disparada, de modo independente das tentativas anteriores. "
            "Ela realiza uma série de $4$ disparos.\n\n"
            "a) Calcule a probabilidade de acertar o centro **exatamente $3$ vezes**.\n"
            "b) Determine a probabilidade de acertar o centro **ao menos $3$ vezes**."
        ),
        "A probabilidade de errar um disparo é $1 - \\frac{2}{3} = \\frac{1}{3}$; multiplique $\\binom{4}{3}$ por $\\left(\\frac{2}{3}\\right)^3\\left(\\frac{1}{3}\\right)^1$ para (a), e some com o caso de $4$ acertos para (b).",
        (
            "**a)** Há $\\binom{4}{3} = 4$ posições possíveis para o único disparo errado. "
            "Por independência:\n"
            "$$P(X = 3) = \\binom{4}{3}\\left(\\frac{2}{3}\\right)^3\\left(\\frac{1}{3}\\right)^1 = 4 \\cdot \\frac{8}{27} \\cdot \\frac{1}{3} = \\frac{32}{81}.$$\n\n"
            "**b)** O evento \"ao menos $3$ acertos\" reúne os casos disjuntos $X = 3$ e $X = 4$. "
            "Como $P(X = 4) = \\left(\\dfrac{2}{3}\\right)^4 = \\dfrac{16}{81}$, somando:\n"
            "$$P(X \\ge 3) = \\frac{32}{81} + \\frac{16}{81} = \\frac{48}{81} = \\frac{16}{27}.$$\n\n"
            "**Resposta:** a) $\\dfrac{32}{81}$; b) $\\dfrac{16}{27}$."
        ),
        "from fractions import Fraction\nimport math\np3 = math.comb(4, 3) * Fraction(2, 3)**3 * Fraction(1, 3)\np4 = Fraction(2, 3)**4\nRESULT = (p3, p3 + p4)",
        "(Fraction(32, 81), Fraction(16, 27))",
    )

    # 19 — 2018 Geral Q13 — Nível 1 — algebra — medio
    add_item(
        19,
        "obm:2018:Fase Única:Geral:Q13",
        "algebra",
        "Nível 1",
        "medio",
        "vazoes_simultaneas_reservatorio",
        "Tempo de enchimento de um reservatório com duas válvulas de entrada (6 h e 10 h) e um dreno de saída (15 h)",
        "Somar as taxas horárias de enchimento (1/6 + 1/10) e subtrair a taxa de esvaziamento (1/15).",
        "Taxa líquida = 1/6 + 1/10 - 1/15 = (5 + 3 - 2)/30 = 6/30 = 1/5 reservatório/hora => enche em 5 horas.",
        "Reservatório inicialmente vazio; válvula A enche em 6 h, válvula B em 10 h e dreno C esvazia em 15 h.",
        "Fração do reservatório preenchida após 1 hora com os três abertos e tempo total para enchimento completo.",
        "Modelar o problema por fração de volume por hora sem depender da capacidade em litros.",
        "Enchimento de reservatório com vazões combinadas",
        (
            "Um reservatório inicialmente vazio possui duas válvulas de entrada e um dreno inferior. "
            "Funcionando isoladamente, a válvula A enche o reservatório em $6$ horas, a válvula B enche-o "
            "em $10$ horas e o dreno C esvazia o reservatório cheio em $15$ horas.\n\n"
            "a) Abrindo simultaneamente A, B e C, que fração do reservatório é preenchida ao final de $1$ hora?\n"
            "b) Em quantas horas o reservatório ficará completamente cheio?"
        ),
        "Em $1$ hora, A contribui com $+\\frac{1}{6}$, B com $+\\frac{1}{10}$ e C retira $-\\frac{1}{15}$ da capacidade total.",
        (
            "**a)** Em $1$ hora de funcionamento simultâneo, a fração líquida de volume acumulada é:\n"
            "$$\\frac{1}{6} + \\frac{1}{10} - \\frac{1}{15} = \\frac{5 + 3 - 2}{30} = \\frac{6}{30} = \\frac{1}{5}.$$\n\n"
            "**b)** Como $\\dfrac{1}{5}$ do reservatório é preenchido a cada hora a taxa constante, o enchimento "
            "completo leva exatamente $5$ horas.\n\n"
            "**Resposta:** a) $\\dfrac{1}{5}$ do reservatório; b) $5$ horas."
        ),
        "from fractions import Fraction\nrate = Fraction(1, 6) + Fraction(1, 10) - Fraction(1, 15)\nRESULT = (rate, int(1 / rate))",
        "(Fraction(1, 5), 5)",
    )

    # 20 — 2018 Geral Q14 — Nível 2 — algebra — medio
    add_item(
        20,
        "obm:2018:Fase Única:Geral:Q14",
        "algebra",
        "Nível 2",
        "medio",
        "equacao_modular_dois_modulos",
        "Resolução da equação modular |2x - 5| + |x + 1| = 10 por partição da reta real em três intervalos",
        "Identificar os pontos críticos x = -1 e x = 5/2 e resolver a equação linear em cada subintervalo.",
        "x < -1 => -3x + 4 = 10 => x = -2 (válido); -1 <= x < 5/2 => -x + 6 = 10 => x = -4 (fora); x >= 5/2 => 3x - 4 = 10 => x = 14/3 (válido).",
        "Equação modular |2x - 5| + |x + 1| = 10 em R.",
        "Conjunto solução completo via análise dos três intervalos definidos pelos zeros internos.",
        "Exigir validação explícita de pertinência da raiz ao intervalo analisado.",
        "Equação com soma de dois módulos por partição de intervalos",
        (
            "Resolva em $\\mathbb{R}$ a igualdade com dois módulos:\n"
            "$$|2x - 5| + |x + 1| = 10.$$\n"
            "Apresente a análise separada dos três intervalos delimitados pelos pontos críticos $x = -1$ e $x = \\dfrac{5}{2}$."
        ),
        "Em cada intervalo, determine o sinal de $(2x - 5)$ e de $(x + 1)$ para eliminar as barras de módulo e verifique se a raiz linear obtida pertence ao respectivo intervalo.",
        (
            "Os zeros internos são $x = -1$ e $x = \\dfrac{5}{2}$, dividindo $\\mathbb{R}$ em três casos:\n\n"
            "1. **$x < -1$:** ambos os argumentos são negativos, logo $(5 - 2x) + (-x - 1) = 10 \\implies -3x + 4 = 10 \\implies x = -2$. "
            "Como $-2 < -1$, **$x = -2$ é solução**.\n"
            "2. **$-1 \\le x < \\dfrac{5}{2}$:** temos $2x - 5 < 0$ e $x + 1 \\ge 0$, logo $(5 - 2x) + (x + 1) = 10 \\implies -x + 6 = 10 \\implies x = -4$. "
            "Como $-4 \\notin [-1, 5/2)$, não há solução neste intervalo.\n"
            "3. **$x \\ge \\dfrac{5}{2}$:** ambos os argumentos são não negativos, logo $(2x - 5) + (x + 1) = 10 \\implies 3x - 4 = 10 \\implies x = \\dfrac{14}{3}$. "
            "Como $\\dfrac{14}{3} > \\dfrac{5}{2}$, **$x = \\dfrac{14}{3}$ é solução**.\n\n"
            "**Resposta:** $S = \\left\\{-2,\\; \\dfrac{14}{3}\\right\\}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nsols = sorted(sp.solve(sp.Abs(2*x - 5) + sp.Abs(x + 1) - 10, x))\nRESULT = [str(v) for v in sols]",
        "['-2', '14/3']",
    )

    # 21 — 2018 Geral Q15 — Nível 3 — probabilidade-estatistica — medio
    add_item(
        21,
        "obm:2018:Fase Única:Geral:Q15",
        "probabilidade-estatistica",
        "Nível 3",
        "medio",
        "medidas_tendencia_central_tabela_frequencia",
        "Cálculo de média ponderada, mediana e moda de uma distribuição de frequências com 20 observações",
        "Extrair posições centrais (10ª e 11ª) da frequência acumulada e calcular a média ponderada.",
        "Frequências: 1h(4), 2h(6), 3h(7), 4h(3) => N=20; soma=4+12+21+12=49 => média=2,45; 10º valor=2, 11º valor=3 => mediana=2,5; moda=3.",
        "Tabela de horas diárias de estudo de 20 estudantes: 1 h (4), 2 h (6), 3 h (7) e 4 h (3).",
        "Média aritmética, mediana e moda da distribuição.",
        "Destacar o cálculo da mediana para amostra de tamanho par a partir das frequências acumuladas.",
        "Média, mediana e moda em tabela de frequências",
        (
            "Um levantamento com $20$ estudantes registrou o tempo diário de leitura individual:\n"
            "- $1$ hora: $4$ estudantes;\n"
            "- $2$ horas: $6$ estudantes;\n"
            "- $3$ horas: $7$ estudantes;\n"
            "- $4$ horas: $3$ estudantes.\n\n"
            "a) Calcule a média aritmética das horas diárias de leitura.\n"
            "b) Usando frequências acumuladas, determine a mediana e a moda dessa distribuição."
        ),
        "Para $N = 20$ (par), a mediana é a média aritmética entre o $10^\\circ$ e o $11^\\circ$ valores ordenados; a moda é o valor de maior frequência.",
        (
            "**a)** Somando o total de horas e dividindo pelos $20$ estudantes:\n"
            "$$\\bar{x} = \\frac{1\\cdot 4 + 2\\cdot 6 + 3\\cdot 7 + 4\\cdot 3}{20} = \\frac{4 + 12 + 21 + 12}{20} = \\frac{49}{20} = 2{,}45\\text{ horas.}$$\n\n"
            "**b)** As frequências acumuladas são: até $1\\text{ h} \\to 4$; até $2\\text{ h} \\to 10$; "
            "até $3\\text{ h} \\to 17$; até $4\\text{ h} \\to 20$. "
            "Logo, o $10^\\circ$ elemento ordenado vale $2$ e o $11^\\circ$ vale $3$, dando mediana:\n"
            "$$\\text{Mediana} = \\frac{2 + 3}{2} = 2{,}5\\text{ horas.}$$\n"
            "A moda é o valor mais frequente: $3$ horas ($7$ ocorrências).\n\n"
            "**Resposta:** a) $2{,}45$ horas; b) Mediana $2{,}5$ horas e moda $3$ horas."
        ),
        "from fractions import Fraction\ndata = [1]*4 + [2]*6 + [3]*7 + [4]*3\nmean = Fraction(sum(data), len(data))\nmed = Fraction(data[9] + data[10], 2)\nRESULT = (float(mean), float(med), 3)",
        "(2.45, 2.5, 3)",
    )

    # 22 — 2018 Geral Q16 — Nível 1 — teoria-dos-numeros — medio
    add_item(
        22,
        "obm:2018:Fase Única:Geral:Q16",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "reconstrucao_pares_mdc_mmc",
        "Determinação de todos os pares (A, B) com 12 < A < B satisfazendo mdc(A, B) = 12 e mmc(A, B) = 360",
        "Parametrizar A = 12u, B = 12v com mdc(u, v) = 1 e uv = 360/12 = 30.",
        "uv = 30 com mdc(u,v) = 1 e 1 < u < v => (u,v) ∈ {(2,15), (3,10), (5,6)} => (A,B) ∈ {(24,180), (36,120), (60,72)}.",
        "Restrições mdc(A, B) = 12, mmc(A, B) = 360 e 12 < A < B.",
        "Todos os pares inteiros (A, B) compatíveis com as três condições.",
        "Exigir a condição de coprimalidade mdc(u, v) = 1 na fatoração de uv = 30.",
        "Pares de inteiros determinados por MDC e MMC",
        (
            "Liste todos os pares $(A, B)$ de números naturais sujeitos simultaneamente às "
            "restrições $\\operatorname{mdc}(A, B) = 12$, $\\operatorname{mmc}(A, B) = 360$ e $12 \\lt A \\lt B$."
        ),
        "Escreva $A = 12u$ e $B = 12v$ com $\\operatorname{mdc}(u, v) = 1$; então $\\operatorname{mmc}(A, B) = 12uv = 360$, reduzindo o problema a fatorar $uv = 30$ com $1 \\lt u \\lt v$.",
        (
            "Como $\\operatorname{mdc}(A, B) = 12$, existem inteiros positivos coprimos $u$ e $v$ "
            "($\\operatorname{mdc}(u, v) = 1$) tais que $A = 12u$ e $B = 12v$. "
            "A condição $12 \\lt A \\lt B$ equivale a $1 \\lt u \\lt v$, e o mínimo múltiplo comum fornece:\n"
            "$$\\operatorname{mmc}(12u, 12v) = 12uv = 360 \\implies uv = 30.$$\n\n"
            "Listando todas as fatorações $uv = 30$ com $1 \\lt u \\lt v$ e conferindo $\\operatorname{mdc}(u, v) = 1$:\n"
            "- $(u, v) = (2, 15)$ (coprimos) $\\implies (A, B) = (24, 180)$;\n"
            "- $(u, v) = (3, 10)$ (coprimos) $\\implies (A, B) = (36, 120)$;\n"
            "- $(u, v) = (5, 6)$ (coprimos) $\\implies (A, B) = (60, 72)$.\n\n"
            "**Resposta:** $(24, 180)$, $(36, 120)$ e $(60, 72)$."
        ),
        "import math\nsols = [(12*u, 12*(30//u)) for u in range(2, 6) if 30 % u == 0 and u < 30//u and math.gcd(u, 30//u) == 1]\nRESULT = sols",
        "[(24, 180), (36, 120), (60, 72)]",
    )

    # 23 — 2018 Geral Q17 — Nível 2 — geometria — medio (SVG)
    add_item(
        23,
        "obm:2018:Fase Única:Geral:Q17",
        "geometria",
        "Nível 2",
        "medio",
        "coroa_circular_corda_tangente",
        "Invariância da área de uma coroa circular determinada apenas pelo comprimento de uma corda tangente ao círculo interno",
        "Aplicar Pitágoras no triângulo retângulo OTB para expressar R² - r² = (AB/2)².",
        "OT ⊥ AB e T bissecta AB => TB = 12 => R² - r² = 12² = 144 => Área da coroa = π(R² - r²) = 144π cm².",
        "Duas circunferências concêntricas com corda AB = 24 cm da maior tangente à menor em T.",
        "Prova de que a área da coroa independe dos raios individuais R e r, e cálculo de seu valor exato em função de π.",
        "Explorar a eliminação algébrica de R e r pela diferença de quadrados pitagórica.",
        "Área da coroa circular por corda tangente",
        (
            "Na figura, duas circunferências concêntricas centradas em $O$, com raios $R > r$, delimitam uma "
            "coroa circular sombreada. Uma corda $AB$ da circunferência maior, de comprimento $24\\,\\text{cm}$, "
            "tangencia a circunferência menor no ponto $T$.\n\n"
            "a) Mostre que a área da coroa circular depende exclusivamente do comprimento da corda $AB$, "
            "sem necessidade de conhecer os valores isolados de $R$ e $r$.\n"
            "b) Calcule a área exata dessa coroa circular em termos de $\\pi$."
        ),
        "Como $AB$ é tangente ao círculo menor em $T$, temos $OT \\perp AB$ e $T$ é o ponto médio de $AB$ ($TB = 12\\,\\text{cm}$); aplique Pitágoras no triângulo retângulo $OTB$.",
        (
            "**a)** Como o raio $OT = r$ é perpendicular à tangente $AB$ no ponto de contato $T$, "
            "$T$ bissecta a corda $AB$, logo $TB = \\dfrac{AB}{2}$. No triângulo retângulo $OTB$ de "
            "hipotenusa $OB = R$:\n"
            "$$R^2 = r^2 + TB^2 \\implies R^2 - r^2 = \\left(\\frac{AB}{2}\\right)^2.$$\n"
            "Portanto, a área da coroa circular vale $\\pi R^2 - \\pi r^2 = \\pi(R^2 - r^2) = \\pi\\!\\left(\\dfrac{AB}{2}\\right)^2$, "
            "dependendo apenas de $AB$.\n\n"
            "**b)** Substituindo $AB = 24\\,\\text{cm}$ ($TB = 12\\,\\text{cm}$):\n"
            "$$\\text{Área} = \\pi \\cdot 12^2 = 144\\pi\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $144\\pi\\,\\text{cm}^2$."
        ),
        "import sympy as sp\narea = sp.pi * (24 // 2)**2\nRESULT = str(area)",
        "144*pi",
        figure=QuestionFigure(
            url=fig_23,
            alt="Coroa circular sombreada entre duas circunferências concêntricas com corda AB = 24 cm tangente à menor em T",
            caption="Corda AB = 24 cm tangente à circunferência interna no ponto médio T.",
        ),
        figure_archetype="coroa_circular_corda_tangente",
    )

    # 24 — 2018 Geral Q18 — Nível 3 — algebra — dificil
    add_item(
        24,
        "obm:2018:Fase Única:Geral:Q18",
        "algebra",
        "Nível 3",
        "dificil",
        "radicais_duplos_simplificacao_quadratica",
        "Simplificação da diferença de radicais duplos √(11 + 6√2) - √(11 - 6√2) por dois métodos algébricos",
        "Identificar 11 ± 6√2 = (3 ± √2)² e confirmar elevando a diferença positiva ao quadrado.",
        "11 ± 6√2 = (3 ± √2)² (pois 3 > √2) => E = (3 + √2) - (3 - √2) = 2√2; conferência: E² = 22 - 2√49 = 8 => E = 2√2.",
        "Expressão com radicais aninhados E = √(11 + 6√2) - √(11 - 6√2).",
        "Forma simplificada exata de E por fatoração interna e confirmação elevando E ao quadrado.",
        "Exigir verificação de sinal (3 > √2 e E > 0) ao extrair raízes quadradas.",
        "Simplificação de diferença de radicais aninhados",
        (
            "Considere o número real positivo $E = \\sqrt{11 + 6\\sqrt{2}} - \\sqrt{11 - 6\\sqrt{2}}$.\n\n"
            "a) Escrevendo $11 + 6\\sqrt{2}$ e $11 - 6\\sqrt{2}$ como quadrados perfeitos da forma "
            "$(a \\pm b\\sqrt{2})^2$, simplifique $E$.\n"
            "b) Confirme o resultado calculando diretamente $E^2$ pela diferença de quadrados sob o radical."
        ),
        "Compare $6\\sqrt{2} = 2 \\cdot 3 \\cdot \\sqrt{2}$ com $2ab\\sqrt{2}$ e confira se $a^2 + 2b^2 = 11$.",
        (
            "**a)** Como $3^2 + (\\sqrt{2})^2 = 9 + 2 = 11$ e $2 \\cdot 3 \\cdot \\sqrt{2} = 6\\sqrt{2}$, temos:\n"
            "$$11 + 6\\sqrt{2} = (3 + \\sqrt{2})^2, \\qquad 11 - 6\\sqrt{2} = (3 - \\sqrt{2})^2.$$\n"
            "Como $3 > \\sqrt{2} > 0$, ambos $3 + \\sqrt{2}$ e $3 - \\sqrt{2}$ são positivos; logo:\n"
            "$$E = (3 + \\sqrt{2}) - (3 - \\sqrt{2}) = 2\\sqrt{2}.$$\n\n"
            "**b)** Elevando $E$ ao quadrado diretamente:\n"
            "$$E^2 = (11 + 6\\sqrt{2}) + (11 - 6\\sqrt{2}) - 2\\sqrt{11^2 - (6\\sqrt{2})^2} = 22 - 2\\sqrt{121 - 72} = 22 - 14 = 8.$$\n"
            "Como $E > 0$, concluímos $E = \\sqrt{8} = 2\\sqrt{2}$.\n\n"
            "**Resposta:** $E = 2\\sqrt{2}$."
        ),
        "import sympy as sp\nE = sp.sqrtdenest(sp.sqrt(11 + 6*sp.sqrt(2))) - sp.sqrtdenest(sp.sqrt(11 - 6*sp.sqrt(2)))\nRESULT = str(sp.simplify(E))",
        "2*sqrt(2)",
    )

    # 25 — 2018 Geral Q19 — Nível 1 — algebra — dificil
    add_item(
        25,
        "obm:2018:Fase Única:Geral:Q19",
        "algebra",
        "Nível 1",
        "dificil",
        "sistema_ciclico_somas_pares_pesos",
        "Resolução de sistema cíclico x + y = 17, y + z = 23, z + x = 20 e soma dos quadrados",
        "Somar as três equações para obter x + y + z = 30 e isolar cada incógnita por subtração direta.",
        "2(x+y+z) = 60 => x+y+z = 30 => z = 13, x = 7, y = 10; x² + y² + z² = 49 + 100 + 169 = 318.",
        "Três equações cíclicas de somas aos pares: x + y = 17, y + z = 23 e z + x = 20.",
        "Valores individuais de x, y, z via soma global e valor da soma dos quadrados x² + y² + z².",
        "Explorar a simetria cíclica em vez de substituições sequenciais longas.",
        "Sistema cíclico de somas aos pares",
        (
            "Três caixas de equipamentos têm massas $x$, $y$ e $z$ (em quilogramas). Pesadas duas a duas, "
            "fornecem os seguintes registros:\n"
            "$$x + y = 17, \\qquad y + z = 23, \\qquad z + x = 20.$$\n\n"
            "a) Somando as três equações de uma só vez, obtenha a massa conjunta $x + y + z$ e, "
            "em seguida, a massa individual de cada caixa.\n"
            "b) Calcule $x^2 + y^2 + z^2$."
        ),
        "Ao somar as três equações, cada variável aparece exatamente duas vezes: $2(x + y + z) = 17 + 23 + 20$.",
        (
            "**a)** Somando as três equações membro a membro:\n"
            "$$2(x + y + z) = 17 + 23 + 20 = 60 \\implies x + y + z = 30\\,\\text{kg}.$$\n"
            "Subtraindo cada equação inicial dessa soma total:\n"
            "- $z = 30 - 17 = 13\\,\\text{kg}$;\n"
            "- $x = 30 - 23 = 7\\,\\text{kg}$;\n"
            "- $y = 30 - 20 = 10\\,\\text{kg}$.\n\n"
            "**b)** Calculando a soma dos quadrados:\n"
            "$$x^2 + y^2 + z^2 = 7^2 + 10^2 + 13^2 = 49 + 100 + 169 = 318.$$\n\n"
            "**Resposta:** a) $x = 7$, $y = 10$, $z = 13$; b) $318$."
        ),
        "x, y, z = 7, 10, 13\nassert x + y == 17 and y + z == 23 and z + x == 20\nRESULT = ((x, y, z), x*x + y*y + z*z)",
        "((7, 10, 13), 318)",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões dissertativas geradas.")


if __name__ == "__main__":
    main()
