"""Gera o lote obm_b12 (19 dissertativas + 6 múltipla escolha da OBM + 2 SVGs formais)."""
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

BATCH_ID = "obm_b12"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_altura_hipotenusa() -> str:
    """Diagrama formal: triângulo retângulo ABC (9-12-15) apoiado na hipotenusa BC com altura AH."""
    svg = EditorialSvg(
        480,
        260,
        aria_label="Triângulo retângulo ABC apoiado na hipotenusa BC = 15 cm, com catetos AB = 9 cm e AC = 12 cm, e altura AH perpendicular à hipotenusa",
        bg=T["bg"],
    )
    # Escala: 1 cm = 22 px; B=(75, 205), C=(405, 205) [15*22=330]
    # BH = 5.4*22 = 118.8 => H=(193.8, 205), AH = 7.2*22 = 158.4 => A=(193.8, 46.6)
    bx, by = 75.0, 205.0
    cx, cy = 405.0, 205.0
    hx, hy = 193.8, 205.0
    ax, ay = 193.8, 46.6

    svg.polygon([(bx, by), (cx, cy), (ax, ay)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.line(ax, ay, hx, hy, stroke=T["primary"], stroke_width=2.0, dash="5,4")

    # Marca de ângulo reto em H
    s = 11.0
    svg.line(hx + s, hy, hx + s, hy - s, stroke=T["primary"], stroke_width=1.4)
    svg.line(hx + s, hy - s, hx, hy - s, stroke=T["primary"], stroke_width=1.4)

    # Marca de ângulo reto em A
    u_ab = ((bx - ax) / math.hypot(bx - ax, by - ay), (by - ay) / math.hypot(bx - ax, by - ay))
    u_ac = ((cx - ax) / math.hypot(cx - ax, cy - ay), (cy - ay) / math.hypot(cx - ax, cy - ay))
    p1 = (ax + s * u_ab[0], ay + s * u_ab[1])
    p2 = (ax + s * u_ac[0], ay + s * u_ac[1])
    pc = (p1[0] + s * u_ac[0], p1[1] + s * u_ac[1])
    svg.line(p1[0], p1[1], pc[0], pc[1], stroke=T["ink"], stroke_width=1.3)
    svg.line(pc[0], pc[1], p2[0], p2[1], stroke=T["ink"], stroke_width=1.3)

    # Pontos
    for x, y in [(ax, ay), (bx, by), (cx, cy), (hx, hy)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ax, ay - 12, "A", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(bx - 12, by + 6, "B", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(cx + 12, cy + 6, "C", size=14, weight=700, fill=T["ink"])
    svg.text(hx, hy + 20, "H", size=13, weight=700, fill=T["primary"], anchor="middle")

    # Cotas
    svg.text((ax + bx) / 2 - 16, (ay + by) / 2 - 6, "9 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((ax + cx) / 2 + 16, (ay + cy) / 2 - 6, "12 cm", size=12, weight=700, fill=T["ink"])
    svg.text(hx + 14, (ay + hy) / 2 + 4, "h", size=13, weight=700, fill=T["primary"])
    svg.text((bx + hx) / 2, by + 20, "m", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text((hx + cx) / 2, by + 20, "n", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text((bx + cx) / 2, by + 40, "BC = 15 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b12-01-altura-hipotenusa-9-12-15.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_losango_retangulo() -> str:
    """Diagrama formal: losango EFGH formado pelos pontos médios de um retângulo PQRS (24 x 10)."""
    svg = EditorialSvg(
        480,
        240,
        aria_label="Retângulo PQRS de dimensões 24 cm por 10 cm com o losango interno EFGH cujos vértices são os pontos médios dos quatro lados do retângulo",
        bg=T["bg"],
    )
    # Escala: 1 cm = 14 px -> 24*14 = 336, 10*14 = 140
    # P=(72, 48), Q=(408, 48), R=(408, 188), S=(72, 188)
    px, py = 72.0, 48.0
    qx, qy = 408.0, 48.0
    rx, ry = 408.0, 188.0
    sx, sy = 72.0, 188.0

    ex, ey = (px + qx) / 2, py      # topo
    fx, fy = qx, (qy + ry) / 2      # direita
    gx, gy = (rx + sx) / 2, ry      # baixo
    hx, hy = px, (py + sy) / 2      # esquerda

    svg.polygon([(px, py), (qx, qy), (rx, ry), (sx, sy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.1)
    svg.polygon(
        [(ex, ey), (fx, fy), (gx, gy), (hx, hy)],
        fill=T["accent_soft"],
        fill_opacity=0.75,
        stroke=T["accent"],
        stroke_width=2.3,
    )
    # Diagonais do losango tracejadas
    svg.line(ex, ey, gx, gy, stroke=T["muted"], stroke_width=1.2, dash="4,4")
    svg.line(hx, hy, fx, fy, stroke=T["muted"], stroke_width=1.2, dash="4,4")

    # Pontos
    for x, y in [(px, py), (qx, qy), (rx, ry), (sx, sy), (ex, ey), (fx, fy), (gx, gy), (hx, hy)]:
        svg.circle(x, y, 3.5, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(px - 12, py + 4, "P", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(qx + 12, qy + 4, "Q", size=13, weight=700, fill=T["ink"])
    svg.text(rx + 12, ry + 6, "R", size=13, weight=700, fill=T["ink"])
    svg.text(sx - 12, sy + 6, "S", size=13, weight=700, fill=T["ink"], anchor="end")

    svg.text(ex, ey - 10, "E", size=13, weight=700, fill=T["accent"], anchor="middle")
    svg.text(fx + 14, fy + 4, "F", size=13, weight=700, fill=T["accent"])
    svg.text(gx, gy + 18, "G", size=13, weight=700, fill=T["accent"], anchor="middle")
    svg.text(hx - 14, hy + 4, "H", size=13, weight=700, fill=T["accent"], anchor="end")

    # Cotas
    svg.text((px + ex) / 2, py - 10, "12 cm", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(px - 18, (py + hy) / 2 + 4, "5 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text(px - 18, (hy + sy) / 2 + 4, "5 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((sx + rx) / 2, ry + 36, "SR = 24 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b12-12-losango-inscrito-retangulo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_01 = build_svg_altura_hipotenusa()
    fig_12 = build_svg_losango_retangulo()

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

    # 01 — 2002 2ª Fase Geral Q05 — N2 — dissertativa — geometria — dificil (SVG)
    add_item(
        1,
        "obm:2002:2ª Fase:Geral:Q05",
        "geometria",
        "Nível 2",
        "dissertativa",
        "dificil",
        "relacoes_metricas_triangulo_retangulo_9_12_15",
        "Altura relativa à hipotenusa e projeções ortogonais dos catetos no triângulo retângulo 9-12-15",
        "a·h = b·c => 15h = 108 => h = 7,2; m = 9²/15 = 5,4; n = 12²/15 = 9,6; conferência: h² = m·n = 51,84.",
        "Triângulo retângulo ABC (reto em A) com catetos AB = 9 cm, AC = 12 cm e altura AH sobre a hipotenusa BC.",
        "Hipotenusa BC, altura h = AH e projeções m = BH e n = CH dos catetos.",
        "Integrar área dupla e relações métricas euclidianas no triângulo retângulo.",
        "Relações métricas no triângulo retângulo 9-12-15",
        (
            "O diagrama apresenta um esquadro triangular $ABC$ com ângulo reto no vértice $A$, lados "
            "perpendiculares $AB = 9\\,\\text{cm}$ e $AC = 12\\,\\text{cm}$, e segmento perpendicular $AH$ "
            "apoiado sobre a hipotenusa $BC$, definindo as projeções $m = BH$ e $n = CH$.\n\n"
            "a) Calcule a hipotenusa $BC$ e a altura $h = AH$ (igualando duas expressões da área).\n"
            "b) Obtenha as projeções ortogonais $m$ e $n$ e verifique diretamente a identidade $h^2 = m \\cdot n$."
        ),
        "A área vale $\\dfrac{9 \\cdot 12}{2} = \\dfrac{15 \\cdot h}{2}$; em seguida use $AB^2 = BC \\cdot m$ e $AC^2 = BC \\cdot n$.",
        (
            "**a)** Pelo Teorema de Pitágoras, $BC = \\sqrt{9^2 + 12^2} = \\sqrt{225} = 15\\,\\text{cm}$. "
            "Igualando as duas formas de expressar a área de $\\triangle ABC$:\n"
            "$$\\frac{9 \\cdot 12}{2} = \\frac{15 \\cdot h}{2} \\implies h = \\frac{108}{15} = 7{,}2\\,\\text{cm}.$$\n\n"
            "**b)** Pelas relações métricas no triângulo retângulo:\n"
            "- $m = \\dfrac{AB^2}{BC} = \\dfrac{81}{15} = 5{,}4\\,\\text{cm}$;\n"
            "- $n = \\dfrac{AC^2}{BC} = \\dfrac{144}{15} = 9{,}6\\,\\text{cm}$ (soma $5{,}4 + 9{,}6 = 15$).\n"
            "Verificação: $h^2 = 7{,}2^2 = 51{,}84$ e $m \\cdot n = 5{,}4 \\cdot 9{,}6 = 51{,}84$.\n\n"
            "**Resposta:** a) $BC = 15\\,\\text{cm}$ e $h = 7{,}2\\,\\text{cm}$; b) $m = 5{,}4\\,\\text{cm}$ e $n = 9{,}6\\,\\text{cm}$."
        ),
        "from fractions import Fraction\nh = Fraction(9*12, 15)\nm = Fraction(9*9, 15)\nn = Fraction(12*12, 15)\nassert h*h == m*n and m + n == 15\nRESULT = (float(h), float(m), float(n))",
        "(7.2, 5.4, 9.6)",
        figure=QuestionFigure(
            url=fig_01,
            alt="Triângulo retângulo ABC de catetos 9 cm e 12 cm apoiado na hipotenusa BC = 15 cm com altura AH",
            caption="Triângulo retângulo ABC (9-12-15) com altura h = AH e projeções m e n.",
        ),
        figure_archetype="triangulo_retangulo_altura_projecoes",
    )

    # 02 — 2002 2ª Fase Geral Q06 — N3 — dissertativa — geometria — dificil
    add_item(
        2,
        "obm:2002:2ª Fase:Geral:Q06",
        "geometria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "teorema_ptolomeu_triangulo_equilatero_inscrito",
        "Aplicação do Teorema de Ptolomeu a um ponto P sobre o arco menor de um triângulo equilátero inscrito",
        "Em ABPC cíclico com AB = BC = CA = L, Ptolomeu dá PA·L = PB·L + PC·L => PA = PB + PC = 3 + 5 = 8; e Lei dos Cossenos em ∠BPC = 120° dá L = 7.",
        "Triângulo equilátero ABC inscrito em circunferência e ponto P no arco menor BC com PB = 3 e PC = 5.",
        "Prova de PA = PB + PC pelo Teorema de Ptolomeu e lado exato L do triângulo equilátero via ∠BPC = 120°.",
        "Combinar Ptolomeu com ângulo inscrito suplementar (120°) para obter L = 7.",
        "Teorema de Ptolomeu no triângulo equilátero inscrito",
        (
            "Um triângulo equilátero $ABC$ de lado $L$ tem seus três vértices sobre uma curva circular, "
            "e $P$ pertence ao arco menor $\\widehat{BC}$ com $PB = 3$ e $PC = 5$.\n\n"
            "a) Usando o Teorema de Ptolomeu no quadrilátero cíclico $ABPC$, prove que $PA = PB + PC$ "
            "e encontre o comprimento $PA$.\n"
            "b) Determinando a medida do ângulo $\\angle BPC$ e usando a Lei dos Cossenos em $\\triangle BPC$, "
            "calcule o lado $L$ do triângulo equilátero."
        ),
        "Em (a), escreva $PA \\cdot BC = PB \\cdot AC + PC \\cdot AB$ e divida por $L$. Em (b), como $ABPC$ é cíclico e $\\angle BAC = 60^\\circ$, temos $\\angle BPC = 120^\\circ$.",
        (
            "**a)** No quadrilátero inscritível $ABPC$, as diagonais são $PA$ e $BC$, enquanto os pares "
            "de lados opostos são $(AB, PC)$ e $(AC, PB)$. Pelo Teorema de Ptolomeu:\n"
            "$$PA \\cdot BC = PB \\cdot AC + PC \\cdot AB.$$\n"
            "Como $AB = BC = CA = L > 0$, dividindo por $L$ resulta $PA = PB + PC = 3 + 5 = 8$.\n\n"
            "**b)** Como $ABPC$ é cíclico e $\\angle BAC = 60^\\circ$, o ângulo oposto mede "
            "$\\angle BPC = 180^\\circ - 60^\\circ = 120^\\circ$ ($\\cos 120^\\circ = -\\frac{1}{2}$). "
            "Pela Lei dos Cossenos em $\\triangle BPC$:\n"
            "$$L^2 = 3^2 + 5^2 - 2(3)(5)\\left(-\\frac{1}{2}\\right) = 9 + 25 + 15 = 49 \\implies L = 7.$$\n\n"
            "**Resposta:** a) $PA = 8$; b) $L = 7$."
        ),
        "import math\npa = 3 + 5\nL = math.isqrt(3**2 + 5**2 + 3*5)\nRESULT = (pa, L)",
        "(8, 7)",
    )

    # 03 — 2002 2ª Fase Universitário Q01 — algebra — medio
    add_item(
        3,
        "obm:2002:2ª Fase:Universitário:Q01",
        "algebra",
        "Universitário",
        "dissertativa",
        "medio",
        "mudanca_base_espaco_polinomios_p2",
        "Verificação de base deslocada {1, 1+x, (1+x)²} em P₂(R) e cálculo das coordenadas de 3x² + 4x + 5",
        "c_2 = 3; c_1 + 2c_2 = 4 => c_1 = -2; c_0 + c_1 + c_2 = 5 => c_0 = 4 => coordenadas (4, -2, 3).",
        "Espaço vetorial P₂(R) dos polinômios reais de grau <= 2, conjunto B = {1, 1+x, (1+x)²} e polinômio p(x) = 3x² + 4x + 5.",
        "Prova de que B é base de P₂(R) e vetor de coordenadas de p(x) nessa base.",
        "Relacionar mudança de base polinomial à expansão de Taylor em torno de x = -1.",
        "Mudança de base no espaço de polinômios $\\mathcal{P}_2(\\mathbb{R})$",
        (
            "No espaço vetorial $\\mathcal{P}_2(\\mathbb{R})$ dos polinômios reais de grau no máximo $2$, "
            "considere o conjunto ordenado $\\mathcal{B} = \\{1,\\; 1 + x,\\; (1 + x)^2\\}$.\n\n"
            "a) Mostre que $\\mathcal{B}$ é linearmente independente e, portanto, forma uma base de $\\mathcal{P}_2(\\mathbb{R})$.\n"
            "b) Encontre as coordenadas $(c_0, c_1, c_2)$ do polinômio $p(x) = 3x^2 + 4x + 5$ na base $\\mathcal{B}$, "
            "de modo que $p(x) = c_0 + c_1(1 + x) + c_2(1 + x)^2$."
        ),
        "Expanda $c_0 + c_1(1 + x) + c_2(1 + 2x + x^2)$ agrupando em potências de $x$, e compare os coeficientes de $x^2$, $x$ e do termo constante.",
        (
            "**a)** Suponha $a_0 \\cdot 1 + a_1(1 + x) + a_2(1 + x)^2 = 0$ identicamente em $\\mathbb{R}$. "
            "Expandindo, temos $(a_0 + a_1 + a_2) + (a_1 + 2a_2)x + a_2 x^2 = 0$. Igualando os coeficientes a zero:\n"
            "$a_2 = 0 \\implies a_1 = 0 \\implies a_0 = 0$. Assim $\\mathcal{B}$ é linearmente independente e, "
            "como tem $3 = \\dim \\mathcal{P}_2(\\mathbb{R})$ vetores, é uma base.\n\n"
            "**b)** Igualando $(c_0 + c_1 + c_2) + (c_1 + 2c_2)x + c_2 x^2 = 5 + 4x + 3x^2$:\n"
            "- $c_2 = 3$;\n"
            "- $c_1 + 2(3) = 4 \\implies c_1 = -2$;\n"
            "- $c_0 + (-2) + 3 = 5 \\implies c_0 = 4$.\n"
            "Conferência: $4 - 2(1 + x) + 3(1 + 2x + x^2) = 3x^2 + 4x + 5$.\n\n"
            "**Resposta:** a) Demonstrado; b) $(c_0, c_1, c_2) = (4, -2, 3)$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nassert sp.expand(4 - 2*(1+x) + 3*(1+x)**2) == 3*x**2 + 4*x + 5\nRESULT = (4, -2, 3)",
        "(4, -2, 3)",
    )

    # 04 — 2002 2ª Fase Universitário Q02 — algebra — medio
    add_item(
        4,
        "obm:2002:2ª Fase:Universitário:Q02",
        "algebra",
        "Universitário",
        "dissertativa",
        "medio",
        "plano_tangente_derivadas_parciais_superficie",
        "Equação do plano tangente e aproximação linear da superfície z = x² + xy + y² no ponto (1, 2, 7)",
        "f_x = 2x + y => f_x(1,2) = 4; f_y = x + 2y => f_y(1,2) = 5; plano tangente: z = 7 + 4(x-1) + 5(y-2) = 4x + 5y - 7; em (1.1, 1.9) dá 6,9.",
        "Superfície diferenciável z = f(x, y) = x² + xy + y² e ponto P(1, 2, 7).",
        "Gradiente ∇f(1, 2), equação do plano tangente em P e aproximação linear de f(1,1; 1,9).",
        "Conectar derivadas parciais de primeira ordem à linearização local em duas variáveis.",
        "Plano tangente e aproximação linear de $z = x^2 + xy + y^2$",
        (
            "Considere a superfície dada pelo gráfico de $f(x, y) = x^2 + xy + y^2$ e o ponto $P(1, 2, 7)$ pertencente a ela.\n\n"
            "a) Calcule o vetor gradiente $\\nabla f(1, 2)$ e escreva a equação do plano tangente à "
            "superfície no ponto $P$.\n"
            "b) Utilizando esse plano tangente (aproximação linear), estime o valor de $f(1{,}1,\\; 1{,}9)$."
        ),
        "Calcule $f_x = 2x + y$ e $f_y = x + 2y$ em $(1, 2)$, e monte $z = f(1,2) + f_x(1,2)(x - 1) + f_y(1,2)(y - 2)$.",
        (
            "**a)** As derivadas parciais de $f$ são $f_x(x, y) = 2x + y$ e $f_y(x, y) = x + 2y$. "
            "Avaliando em $(1, 2)$:\n"
            "$$\\nabla f(1, 2) = (2(1) + 2,\\; 1 + 2(2)) = (4, 5).$$\n"
            "A equação do plano tangente em $P(1, 2, 7)$ é:\n"
            "$$z = 7 + 4(x - 1) + 5(y - 2) \\implies z = 4x + 5y - 7.$$\n\n"
            "**b)** Aplicando a aproximação linear em $(x, y) = (1{,}1,\\; 1{,}9)$ (com $\\Delta x = +0{,}1$ e $\\Delta y = -0{,}1$):\n"
            "$$f(1{,}1,\\; 1{,}9) \\approx 7 + 4(0{,}1) + 5(-0{,}1) = 7 + 0{,}4 - 0{,}5 = 6{,}9.$$\n\n"
            "**Resposta:** a) $\\nabla f(1,2) = (4, 5)$ e $z = 4x + 5y - 7$; b) $6{,}9$."
        ),
        "from fractions import Fraction\nfx, fy = 4, 5\nlin = Fraction(7) + fx*Fraction(1, 10) + fy*Fraction(-1, 10)\nRESULT = ((fx, fy), float(lin))",
        "((4, 5), 6.9)",
    )

    # 05 — 2002 2ª Fase Universitário Q03 — logica — dificil
    add_item(
        5,
        "obm:2002:2ª Fase:Universitário:Q03",
        "logica",
        "Universitário",
        "dissertativa",
        "dificil",
        "bijecao_enumerabilidade_naturais_inteiros",
        "Construção de bijeção explícita f: Z_{>=0} → Z comprovando a enumerabilidade do conjunto dos inteiros",
        "f(n) = n/2 se n par e -(n+1)/2 se n ímpar; injetora (imagens pares >= 0 e ímpares < 0 disjuntas) e sobrejetora; f(17) = -9 e f⁻¹(12) = 24.",
        "Função f: Z_{>=0} → Z definida por ramos de paridade.",
        "Prova de bijetividade (injetividade + sobrejetividade) e avaliação de f(17) e f⁻¹(12).",
        "Exigir demonstração completa das duas propriedades da bijeção e da função inversa.",
        "Bijeção explícita entre $\\mathbb{Z}_{\\ge 0}$ e $\\mathbb{Z}$",
        (
            "Para demonstrar que $\\mathbb{Z}$ é enumerável, define-se a aplicação $f: \\mathbb{Z}_{\\ge 0} \\to \\mathbb{Z}$ por:\n"
            "$$f(n) = \\begin{cases} \\dfrac{n}{2}, & \\text{se } n \\text{ é par} \\\\[6pt] -\\dfrac{n + 1}{2}, & \\text{se } n \\text{ é ímpar.} \\end{cases}$$\n\n"
            "a) Prove que $f$ é bijetora (mostrando injetividade e sobrejetividade).\n"
            "b) Calcule $f(17)$ e a pré-imagem única $f^{-1}(12)$."
        ),
        "Observe que naturais pares são levados em $\\mathbb{Z}_{\\ge 0}$ e naturais ímpares em $\\mathbb{Z}_{< 0}$ (conjuntos disjuntos); escreva explicitamente a inversa $f^{-1}(k)$ para $k \\ge 0$ e para $k < 0$.",
        (
            "**a)** **Injetividade:** Se $n$ é par, $f(n) = \\frac{n}{2} \\ge 0$; se $n$ é ímpar, "
            "$f(n) = -\\frac{n+1}{2} \\le -1 < 0$. Assim, um par e um ímpar nunca têm a mesma imagem. "
            "Se $m, n$ são ambos pares com $\\frac{m}{2} = \\frac{n}{2}$, então $m = n$; se são ambos "
            "ímpares com $-\\frac{m+1}{2} = -\\frac{n+1}{2}$, então $m = n$. Logo, $f$ é injetora.\n"
            "**Sobrejetividade:** Dado qualquer $k \\in \\mathbb{Z}$:\n"
            "- se $k \\ge 0$, tome $n = 2k \\in \\mathbb{Z}_{\\ge 0}$ (par), obtendo $f(2k) = k$;\n"
            "- se $k < 0$, tome $n = -2k - 1 \\in \\mathbb{Z}_{\\ge 0}$ (ímpar), obtendo $f(-2k - 1) = k$.\n"
            "Logo, $f$ é sobrejetora e, portanto, bijetora.\n\n"
            "**b)** Como $17$ é ímpar, $f(17) = -\\dfrac{17 + 1}{2} = -9$. "
            "Como $12 \\ge 0$, $f^{-1}(12) = 2(12) = 24$.\n\n"
            "**Resposta:** a) Demonstrado; b) $f(17) = -9$ e $f^{-1}(12) = 24$."
        ),
        "f = lambda n: n//2 if n % 2 == 0 else -(n+1)//2\nimgs = [f(n) for n in range(50)]\nassert len(set(imgs)) == 50\nRESULT = (f(17), next(n for n in range(50) if f(n) == 12))",
        "(-9, 24)",
    )

    # 06 — 2002 2ª Fase Universitário Q04 — algebra — dificil
    add_item(
        6,
        "obm:2002:2ª Fase:Universitário:Q04",
        "algebra",
        "Universitário",
        "dissertativa",
        "dificil",
        "multiplicadores_lagrange_retangulo_elipse",
        "Maximização do perímetro de um retângulo inscrito na elipse x²/16 + y²/9 = 1 por multiplicadores de Lagrange",
        "∇P = (4, 4) = λ(x/8, 2y/9) => x/16 = y/9 = t => (16t)²/16 + (9t)²/9 = 25t² = 1 => t = 1/5 => x = 16/5, y = 9/5 => P = 4(25/5) = 20.",
        "Retângulo de lados paralelos aos eixos inscrito na elipse x²/16 + y²/9 = 1, com vértice (x, y) no primeiro quadrante.",
        "Coordenadas ótimas (x, y) pelo método de Lagrange e perímetro máximo do retângulo inscrito.",
        "Conectar otimização com restrição de Lagrange a uma solução racional exata na elipse 4-3-5.",
        "Perímetro máximo de retângulo inscrito em elipse via Lagrange",
        (
            "Um retângulo de lados paralelos aos eixos coordenados está inscrito na elipse "
            "$\\dfrac{x^2}{16} + \\dfrac{y^2}{9} = 1$, tendo um vértice $(x, y)$ no primeiro quadrante "
            "($x > 0, y > 0$) e perímetro $P(x, y) = 4x + 4y$.\n\n"
            "a) Aplicando o método dos multiplicadores de Lagrange ($\\nabla P = \\lambda \\nabla g$), "
            "encontre as coordenadas racionais $(x, y)$ que maximizam o perímetro.\n"
            "b) Calcule o perímetro máximo atingido."
        ),
        "Escreva $g(x, y) = \\frac{x^2}{16} + \\frac{y^2}{9} - 1 = 0$, iguale $(4, 4) = \\lambda\\!\\left(\\frac{x}{8},\\; \\frac{2y}{9}\\right)$ para obter $\\dfrac{x}{16} = \\dfrac{y}{9}$, e substitua na equação da elipse.",
        (
            "**a)** Sendo $g(x, y) = \\dfrac{x^2}{16} + \\dfrac{y^2}{9} - 1$, a condição de Lagrange "
            "$\\nabla P = \\lambda \\nabla g$ fornece:\n"
            "$$4 = \\lambda\\frac{x}{8} \\implies x = \\frac{32}{\\lambda}, \\qquad 4 = \\lambda\\frac{2y}{9} \\implies y = \\frac{18}{\\lambda}.$$\n"
            "Logo, $\\dfrac{x}{16} = \\dfrac{y}{9} = t > 0$, isto é, $x = 16t$ e $y = 9t$. Substituindo na elipse:\n"
            "$$\\frac{(16t)^2}{16} + \\frac{(9t)^2}{9} = 1 \\implies 16t^2 + 9t^2 = 1 \\implies 25t^2 = 1 \\implies t = \\frac{1}{5}.$$\n"
            "Portanto, o ponto ótimo é $(x, y) = \\left(\\dfrac{16}{5},\\; \\dfrac{9}{5}\\right)$.\n\n"
            "**b)** O perímetro máximo vale:\n"
            "$$P_{\\max} = 4\\left(\\frac{16}{5} + \\frac{9}{5}\\right) = 4 \\cdot \\frac{25}{5} = 20.$$\n\n"
            "**Resposta:** a) $\\left(\\dfrac{16}{5},\\; \\dfrac{9}{5}\\right)$; b) $P_{\\max} = 20$."
        ),
        "from fractions import Fraction\nx, y = Fraction(16, 5), Fraction(9, 5)\nassert x*x/16 + y*y/9 == 1\nRESULT = (x, y, int(4*(x + y)))",
        "(Fraction(16, 5), Fraction(9, 5), 20)",
    )

    # 07 — 2002 2ª Fase Universitário Q05 — probabilidade-estatistica — dificil
    add_item(
        7,
        "obm:2002:2ª Fase:Universitário:Q05",
        "probabilidade-estatistica",
        "Universitário",
        "dissertativa",
        "dificil",
        "distribuicao_geometrica_falta_memoria",
        "Distribuição geométrica no lançamento repetido de um dado honesto até sair a face 6",
        "P(X = k) = (5/6)^{k-1}(1/6); P(X > m) = (5/6)^m => P(X > m+n | X > m) = (5/6)^n = P(X > n); P(X <= 3) = 1 - (5/6)³ = 91/216.",
        "Variável aleatória geométrica X com parâmetro p = 1/6 (número de lançamentos até o primeiro 6).",
        "Probabilidade de obter o primeiro 6 até o 3º lançamento e prova da propriedade de falta de memória.",
        "Derivar P(X > m) = (1 - p)^m diretamente da independência de falhas consecutivas.",
        "Distribuição geométrica e propriedade de falta de memória",
        (
            "Um dado cúbico honesto é lançado repetidamente e de modo independente até que a face $6$ "
            "apareça pela primeira vez. Seja $X$ o número total de lançamentos realizados.\n\n"
            "a) Calcule a probabilidade de o experimento encerrar-se em **no máximo $3$ lançamentos**, $P(X \\le 3)$.\n"
            "b) Sabendo que $P(X > m) = \\left(\\dfrac{5}{6}\\right)^m$ para todo $m \\in \\mathbb{Z}_{\\ge 0}$, "
            "prove a *propriedade de falta de memória*: $P(X > m + n \\mid X > m) = P(X > n)$."
        ),
        "Em (a), use o complementar $P(X \\le 3) = 1 - P(X > 3) = 1 - \\left(\\frac{5}{6}\\right)^3$. Em (b), aplique a definição de probabilidade condicional notando que $\\{X > m + n\\} \\subset \\{X > m\\}$.",
        (
            "**a)** O evento $X > 3$ significa falhar (não obter $6$) nos três primeiros lançamentos, "
            "com probabilidade $\\left(\\dfrac{5}{6}\\right)^3 = \\dfrac{125}{216}$. Logo:\n"
            "$$P(X \\le 3) = 1 - \\frac{125}{216} = \\frac{91}{216}.$$\n\n"
            "**b)** Como $m, n \\ge 0$, o evento $\\{X > m + n\\}$ está contido em $\\{X > m\\}$, "
            "logo a interseção é o próprio $\\{X > m + n\\}$. Pela definição de probabilidade condicional:\n"
            "$$P(X > m + n \\mid X > m) = \\frac{P(X > m + n)}{P(X > m)} = \\frac{(5/6)^{m+n}}{(5/6)^m} = \\left(\\frac{5}{6}\\right)^n = P(X > n).$$\n\n"
            "**Resposta:** a) $\\dfrac{91}{216}$; b) Demonstrado."
        ),
        "from fractions import Fraction\np_le3 = 1 - Fraction(5, 6)**3\nRESULT = str(p_le3)",
        "91/216",
    )

    # 08 — 2002 2ª Fase Universitário Q06 — geometria — dificil
    add_item(
        8,
        "obm:2002:2ª Fase:Universitário:Q06",
        "geometria",
        "Universitário",
        "dissertativa",
        "dificil",
        "volume_solido_revolucao_paraboloide",
        "Volume do paraboloide gerado pela rotação de y = √x em [0, 4] em torno do eixo Ox e razão com o cilindro circunscrito",
        "V = π ∫_0^4 (√x)² dx = π [x²/2]_0^4 = 8π; cilindro circunscrito de raio 2 e altura 4 tem V_cil = 16π => razão = 1/2.",
        "Região sob a curva y = √x para 0 <= x <= 4 girada em torno do eixo das abscissas.",
        "Volume exato do paraboloide de revolução e razão entre esse volume e o do cilindro circunscrito.",
        "Evidenciar o teorema clássico de Arquimedes para o paraboloide (metade do cilindro circunscrito).",
        "Volume de paraboloide de revolução e cilindro circunscrito",
        (
            "A região plana limitada pela curva $y = \\sqrt{x}$, pelo eixo $Ox$ e pela reta vertical $x = 4$ "
            "sofre uma rotação completa ($360^\\circ$) em torno do eixo $Ox$, gerando um paraboloide sólido.\n\n"
            "a) Pelo método dos discos ($V = \\pi \\int_a^b [f(x)]^2\\,dx$), encontre a medida volumétrica exata $V$ desse paraboloide.\n"
            "b) Compare $V$ com o volume do cilindro circular reto circunscrito de raio $R = 2$ e altura $H = 4$, "
            "indicando a razão $V / V_{\\text{cilindro}}$."
        ),
        "Substitua $[f(x)]^2 = (\\sqrt{x})^2 = x$ no integrando de $0$ até $4$; o cilindro circunscrito tem volume $\\pi R^2 H = \\pi (2^2)(4)$.",
        (
            "**a)** Aplicando o método dos discos sobre $[0, 4]$:\n"
            "$$V = \\pi \\int_{0}^{4} (\\sqrt{x})^2\\,dx = \\pi \\int_{0}^{4} x\\,dx = \\pi \\left[\\frac{x^2}{2}\\right]_{0}^{4} = \\pi \\cdot \\frac{16}{2} = 8\\pi.$$\n\n"
            "**b)** O cilindro circunscrito tem raio $R = \\sqrt{4} = 2$ e altura $H = 4$, logo "
            "$V_{\\text{cilindro}} = \\pi \\cdot 2^2 \\cdot 4 = 16\\pi$. A razão é:\n"
            "$$\\frac{V}{V_{\\text{cilindro}}} = \\frac{8\\pi}{16\\pi} = \\frac{1}{2}.$$\n\n"
            "**Resposta:** a) $8\\pi$; b) Razão $\\dfrac{1}{2}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nV = sp.pi * sp.integrate(x, (x, 0, 4))\nVcil = sp.pi * 2**2 * 4\nRESULT = (str(V), str(V / Vcil))",
        "('8*pi', '1/2')",
    )

    # 09 — 2002 3ª Fase Geral Q01 — N1 — dissertativa — teoria-dos-numeros — medio
    add_item(
        9,
        "obm:2002:3ª Fase:Geral:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "medio",
        "criterio_divisibilidade_11_digito_faltante",
        "Determinação do algarismo faltante d no número de cinco dígitos 7d482 para que seja divisível por 11",
        "Soma alternada (2 + 4 + 7) - (8 + d) = 13 - 8 - d = 5 - d ≡ 0 (mod 11) => d = 5 => 75482 / 11 = 6862.",
        "Inteiro decimal de cinco algarismos 7d482 com dígito desconhecido d ∈ {0,...,9}.",
        "Valor único de d pelo critério de divisibilidade por 11 e quociente exato da divisão por 11.",
        "Exigir aplicação explícita da soma alternada de dígitos módulo 11.",
        "Critério de divisibilidade por 11 em $\\overline{7d482}$",
        (
            "Uma etiqueta numérica de cinco casas decimais apresenta o formato $\\overline{7d482}$, onde $d$ "
            "designa um dígito de $0$ até $9$.\n\n"
            "a) Pelo critério alternado de divisibilidade por $11$, encontre o único dígito $d$ que torna "
            "$\\overline{7d482}$ divisível por $11$.\n"
            "b) Divida o número encontrado por $11$ e informe o quociente inteiro obtido."
        ),
        "Calcule a diferença entre a soma dos algarismos em posições ímpares ($7 + 4 + 2$) e em posições pares ($d + 8$), impondo que essa diferença seja múltipla de $11$.",
        (
            "**a)** Pelo critério de divisibilidade por $11$, a diferença entre as somas das posições "
            "alternadas deve ser múltipla de $11$:\n"
            "$$(7 + 4 + 2) - (d + 8) = 13 - 8 - d = 5 - d.$$\n"
            "Como $0 \\le d \\le 9$, temos $-4 \\le 5 - d \\le 5$; o único múltiplo de $11$ nesse intervalo "
            "é $0$, logo $5 - d = 0 \\implies d = 5$ (número $75\\,482$).\n\n"
            "**b)** Dividindo $75\\,482$ por $11$:\n"
            "$$75\\,482 \\div 11 = 6\\,862.$$\n\n"
            "**Resposta:** a) $d = 5$; b) Quociente $6\\,862$."
        ),
        "sols = [d for d in range(10) if int(f'7{d}482') % 11 == 0]\nRESULT = (sols, int(f'7{sols[0]}482') // 11)",
        "([5], 6862)",
    )

    # 10 — 2002 3ª Fase Geral Q02 — N2 — dissertativa — geometria — medio
    add_item(
        10,
        "obm:2002:3ª Fase:Geral:Q02",
        "geometria",
        "Nível 2",
        "dissertativa",
        "medio",
        "triangulo_isosceles_perimetro_altura_area",
        "Altura e área de um triângulo isósceles de perímetro 36 cm e base 10 cm",
        "Lados iguais = (36 - 10)/2 = 13 cm; meia base = 5 cm => altura h = sqrt(13² - 5²) = 12 cm => área = 10·12/2 = 60 cm².",
        "Triângulo isósceles de perímetro 36 cm cuja base mede 10 cm.",
        "Comprimento dos lados congruentes, altura relativa à base e área total.",
        "Conectar simetria da mediana/altura no triângulo isósceles à terna pitagórica 5-12-13.",
        "Métrica de um triângulo isósceles de perímetro 36 cm",
        (
            "Uma flâmula triangular isósceles exibe contorno total de $36\\,\\text{cm}$, sendo sua base "
            "(o lado distinto) igual a $10\\,\\text{cm}$.\n\n"
            "a) Encontre o comprimento dos dois lados laterais iguais e a distância perpendicular $h$ do ápice até a base.\n"
            "b) Calcule a superfície interna dessa flâmula."
        ),
        "Subtraia a base $10$ de $36$ e divida por $2$ para obter cada lado congruente ($13\\,\\text{cm}$); a altura divide a base ao meio ($5\\,\\text{cm}$), formando um triângulo retângulo.",
        (
            "**a)** Sendo $\\ell$ a medida de cada lado congruente, $2\\ell + 10 = 36 \\implies \\ell = 13\\,\\text{cm}$. "
            "No triângulo isósceles, a altura $h$ baixada sobre a base divide-a em dois segmentos iguais de "
            "$5\\,\\text{cm}$. Pelo Teorema de Pitágoras:\n"
            "$$h = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\,\\text{cm}.$$\n\n"
            "**b)** A área do triângulo vale:\n"
            "$$\\text{Área} = \\frac{10 \\times 12}{2} = 60\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) Lados $13\\,\\text{cm}$ e altura $12\\,\\text{cm}$; b) $60\\,\\text{cm}^2$."
        ),
        "import math\nleg = (36 - 10) // 2\nh = math.isqrt(leg**2 - 5**2)\nRESULT = (leg, h, 10 * h // 2)",
        "(13, 12, 60)",
    )

    # 11 — 2002 3ª Fase Geral Q03 — N3 — dissertativa — combinatoria — dificil
    add_item(
        11,
        "obm:2002:3ª Fase:Geral:Q03",
        "combinatoria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "permutacoes_nao_adjacencia_metodo_lacunas",
        "Ordenação em prateleira de 4 livros distintos de Álgebra e 3 de Geometria sem livros de Geometria adjacentes",
        "Permutar os 4 de Álgebra (4! = 24) criando 5 lacunas; alocar os 3 de Geometria em 3 lacunas distintas (5·4·3 = 60) => 24·60 = 1440.",
        "4 livros distintos de Álgebra e 3 livros distintos de Geometria para enfileirar em uma estante.",
        "Número de ordenações em que nenhum par de livros de Geometria fica lado a lado.",
        "Aplicar o método das lacunas (separadores) em vez de inclusão-exclusão trabalhosa.",
        "Ordenação sem adjacência pelo método das lacunas",
        (
            "Em uma prateleira reta, um bibliotecário vai enfileirar $4$ livros distintos de Álgebra e "
            "$3$ livros distintos de Geometria ($7$ volumes ao todo).\n\n"
            "a) Alinhando primeiro os $4$ livros de Álgebra e contando as lacunas disponíveis (antes, entre "
            "e após eles), determine de quantos modos os $7$ volumes podem ser organizados sem que dois "
            "livros de Geometria fiquem lado a lado.\n"
            "b) Expresse, na forma de fração irredutível, que proporção do total $7!$ de ordenações "
            "possíveis atende a essa restrição."
        ),
        "Os $4$ livros de Álgebra podem ser ordenados de $4!$ maneiras e delimitam $5$ posições (lacunas) onde podem entrar, no máximo, um livro de Geometria por lacuna ($5 \\times 4 \\times 3$).",
        (
            "**a)** Organizamos inicialmente os $4$ livros de Álgebra de $4! = 24$ maneiras: `_ A _ A _ A _ A _`. "
            "Surgem exatamente $5$ lacunas nas quais podemos inserir os $3$ livros distintos de Geometria "
            "(no máximo um por lacuna para impedir adjacência), o que pode ser feito de $5 \\times 4 \\times 3 = 60$ modos. "
            "Pelo princípio multiplicativo:\n"
            "$$24 \\times 60 = 1\\,440\\text{ ordenações.}$$\n\n"
            "**b)** Como $7! = 5\\,040$, a proporção procurada é:\n"
            "$$\\frac{1\\,440}{5\\,040} = \\frac{144}{504} = \\frac{2}{7}.$$\n\n"
            "**Resposta:** a) $1\\,440$; b) $\\dfrac{2}{7}$."
        ),
        "import math\nfrom fractions import Fraction\nvalid = math.factorial(4) * 5 * 4 * 3\nRESULT = (valid, Fraction(valid, math.factorial(7)))",
        "(1440, Fraction(2, 7))",
    )

    # 12 — 2002 3ª Fase Geral Q04 — N1 — dissertativa — geometria — dificil (SVG)
    add_item(
        12,
        "obm:2002:3ª Fase:Geral:Q04",
        "geometria",
        "Nível 1",
        "dissertativa",
        "dificil",
        "losango_pontos_medios_retangulo",
        "Lado, perímetro e área do losango EFGH formado pelos pontos médios de um retângulo 24 cm × 10 cm",
        "Os quatro cantos são triângulos retângulos 5-12-13 => cada lado do losango mede 13 cm => perímetro = 52 cm; área = (24·10)/2 = 120 cm².",
        "Retângulo PQRS de dimensões 24 cm × 10 cm com losango inscrito EFGH cujos vértices bissectam os quatro lados.",
        "Comprimento de cada lado e perímetro do losango EFGH, mais sua área exata.",
        "Conectar a terna pitagórica 5-12-13 nos quatro cantos à fórmula da área do losango.",
        "Losango inscrito pelos pontos médios de um retângulo",
        (
            "O diagrama exibe um painel retangular $PQRS$ ($PQ = 24\\,\\text{cm}$ e $QR = 10\\,\\text{cm}$) "
            "dentro do qual o quadrilátero $EFGH$ conecta os pontos que dividem ao meio as quatro bordas do painel.\n\n"
            "a) Mostre que o quadrilátero $EFGH$ é um losango e calcule seu lado e seu perímetro.\n"
            "b) Determine a superfície interna do losango $EFGH$ (confirmando que equivale à metade do retângulo)."
        ),
        "Os quatro triângulos nos cantos do retângulo são retângulos congruentes com catetos $5\\,\\text{cm}$ e $12\\,\\text{cm}$; já as diagonais do losango coincidem com as dimensões $24\\,\\text{cm}$ e $10\\,\\text{cm}$ do retângulo.",
        (
            "**a)** Como $E, F, G, H$ são pontos médios, os quatro triângulos retângulos dos cantos "
            "($\\triangle PEH, \\triangle QEF, \\triangle RGF, \\triangle SGH$) têm catetos iguais a "
            "$\\dfrac{24}{2} = 12\\,\\text{cm}$ e $\\dfrac{10}{2} = 5\\,\\text{cm}$, sendo congruentes (caso LAL). "
            "Logo, suas quatro hipotenusas são iguais:\n"
            "$$EF = FG = GH = HE = \\sqrt{12^2 + 5^2} = \\sqrt{169} = 13\\,\\text{cm}.$$\n"
            "Portanto, $EFGH$ é um losango de lado $13\\,\\text{cm}$ e perímetro $4 \\times 13 = 52\\,\\text{cm}$.\n\n"
            "**b)** As diagonais do losango medem $HF = 24\\,\\text{cm}$ e $EG = 10\\,\\text{cm}$, logo:\n"
            "$$[EFGH] = \\frac{24 \\times 10}{2} = 120\\,\\text{cm}^2 = \\frac{1}{2}(24 \\times 10).$$\n\n"
            "**Resposta:** a) Lado $13\\,\\text{cm}$ e perímetro $52\\,\\text{cm}$; b) $120\\,\\text{cm}^2$."
        ),
        "import math\nside = math.isqrt(12**2 + 5**2)\nRESULT = (side, 4*side, 24*10 // 2)",
        "(13, 52, 120)",
        figure=QuestionFigure(
            url=fig_12,
            alt="Retângulo PQRS de 24 cm por 10 cm com losango EFGH formado pelos pontos médios de seus lados",
            caption="Losango EFGH formado pelos pontos médios dos lados do retângulo PQRS (24 cm × 10 cm).",
        ),
        figure_archetype="losango_pontos_medios_retangulo",
    )

    # 13 — 2002 3ª Fase Geral Q05 — N2 — dissertativa — combinatoria — dificil
    add_item(
        13,
        "obm:2002:3ª Fase:Geral:Q05",
        "combinatoria",
        "Nível 2",
        "dissertativa",
        "dificil",
        "contagem_cumprimentos_casais_grafo",
        "Contagem de cumprimentos em uma confraternização com 5 casais onde cônjuges não se cumprimentam",
        "Total de pares entre 10 pessoas = C(10, 2) = 45; descontando os 5 pares de cônjuges, restam 40 cumprimentos (ou 10·8/2 = 40).",
        "5 casais (10 pessoas); cada pessoa cumprimenta todas as outras exceto o próprio cônjuge.",
        "Total de cumprimentos realizados por dois métodos distintos (combinação complementar e soma de graus).",
        "Contrastando contagem complementar C(10,2) - 5 com o Lema dos Apertos de Mão (10·8)/2.",
        "Cumprimentos em reunião com cinco casais",
        (
            "Em uma recepção com $5$ casais ($10$ pessoas ao todo), cada convidado cumprimenta com um "
            "aperto de mão exatamente uma vez todas as demais pessoas presentes, exceto seu próprio cônjuge.\n\n"
            "a) Calcule o número total de apertos de mão trocados descontando de $\\binom{10}{2}$ os pares de cônjuges.\n"
            "b) Confirme o resultado somando quantos cumprimentos cada uma das $10$ pessoas realiza e "
            "dividindo por $2$."
        ),
        "Há $\\binom{10}{2} = 45$ pares de pessoas no salão, dos quais $5$ são casais; pelo segundo método, cada uma das $10$ pessoas cumprimenta exatamente $8$ pessoas.",
        (
            "**a)** O número total de pares distintos formados entre as $10$ pessoas é "
            "$\\binom{10}{2} = \\dfrac{10 \\times 9}{2} = 45$. Descontando os $5$ pares correspondentes "
            "aos casais que não se cumprimentam:\n"
            "$$45 - 5 = 40\\text{ apertos de mão.}$$\n\n"
            "**b)** Cada uma das $10$ pessoas exclui a si mesma e seu cônjuge, realizando exatamente "
            "$10 - 2 = 8$ cumprimentos. Como cada aperto de mão envolve duas pessoas:\n"
            "$$\\frac{10 \\times 8}{2} = 40\\text{ apertos de mão.}$$\n\n"
            "**Resposta:** $40$ apertos de mão (confirmado pelos dois métodos)."
        ),
        "import math\nRESULT = (math.comb(10, 2) - 5, 10 * 8 // 2)",
        "(40, 40)",
    )

    # 14 — 2002 Fase Única Universitário Q01 — algebra — medio
    add_item(
        14,
        "obm:2002:Fase Única:Universitário:Q01",
        "algebra",
        "Universitário",
        "dissertativa",
        "medio",
        "determinante_matriz_antissimetrica_ordem_impar",
        "Demonstração de que toda matriz real antissimétrica de ordem ímpar é singular (det A = 0)",
        "A^T = -A => det(A) = det(A^T) = det(-A) = (-1)^n det(A); se n é ímpar, det(A) = -det(A) => det(A) = 0.",
        "Matriz quadrada real antissimétrica A de ordem ímpar n (A^T = -A) e exemplo explícito 3×3.",
        "Prova geral de det(A) = 0 para n ímpar e verificação direta em uma matriz 3×3 antissimétrica.",
        "Usar propriedades estruturais do determinante sem recorrer a expansão em cofatores.",
        "Singularidade de matrizes antissimétricas de ordem ímpar",
        (
            "Uma matriz quadrada real $A$ de ordem $n$ chama-se *antissimétrica* quando $A^{\\mathsf{T}} = -A$.\n\n"
            "a) Empregando as identidades $\\det(A^{\\mathsf{T}}) = \\det(A)$ e $\\det(cA) = c^n \\det(A)$, "
            "prove que $\\det(A) = 0$ sempre que a ordem $n$ for ímpar.\n"
            "b) Verifique diretamente o resultado calculando $\\det(B)$ para a matriz antissimétrica "
            "$B = \\begin{pmatrix} 0 & 2 & -5 \\\\ -2 & 0 & 3 \\\\ 5 & -3 & 0 \\end{pmatrix}$."
        ),
        "Aplique $\\det$ em ambos os lados de $A^{\\mathsf{T}} = -A$ e observe que $(-1)^n = -1$ quando $n$ é ímpar.",
        (
            "**a)** Tomando o determinante em $A^{\\mathsf{T}} = (-1)A$:\n"
            "$$\\det(A) = \\det(A^{\\mathsf{T}}) = \\det(-A) = (-1)^n \\det(A).$$\n"
            "Sendo $n$ ímpar, $(-1)^n = -1$, logo $\\det(A) = -\\det(A) \\implies 2\\det(A) = 0 \\implies \\det(A) = 0$.\n\n"
            "**b)** Expandindo $\\det(B)$ pela primeira linha:\n"
            "$$\\det(B) = 0 - 2\\det\\begin{pmatrix} -2 & 3 \\\\ 5 & 0 \\end{pmatrix} + (-5)\\det\\begin{pmatrix} -2 & 0 \\\\ 5 & -3 \\end{pmatrix} "
            "= -2(0 - 15) - 5(6 - 0) = 30 - 30 = 0.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $\\det(B) = 0$."
        ),
        "import sympy as sp\nB = sp.Matrix([[0, 2, -5], [-2, 0, 3], [5, -3, 0]])\nassert B.T == -B\nRESULT = int(B.det())",
        "0",
    )

    # 15 — 2002 Fase Única Universitário Q02 — algebra — medio
    add_item(
        15,
        "obm:2002:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "dissertativa",
        "medio",
        "criterio_integral_p_serie_cota_superior",
        "Prova de convergência da p-série Σ 1/n² pelo Critério da Integral e cota superior S <= 2",
        "f(x) = 1/x² é contínua, positiva e decrescente em [1, +∞); ∫_1^∞ dx/x² = 1 < ∞ => série converge e Σ_{n=1}^∞ 1/n² <= 1 + ∫_1^∞ dx/x² = 2.",
        "Série harmônica quadrática Σ_{n=1}^∞ 1/n².",
        "Avaliação de ∫_1^{+∞} dx/x² e dedução da cota superior 2 para a soma da série.",
        "Relacionar retângulos inscritos sob a curva decrescente y = 1/x² à limitação das somas parciais.",
        "Critério da Integral e cota superior de $\\sum \\frac{1}{n^2}$",
        (
            "Considere a $p$-série $\\displaystyle\\sum_{n=1}^{\\infty} \\frac{1}{n^2}$ e a função auxiliar "
            "$f(x) = \\dfrac{1}{x^2}$ definida em $[1, +\\infty)$.\n\n"
            "a) Calcule a integral imprópria $\\displaystyle\\int_{1}^{+\\infty} \\frac{dx}{x^2}$ e justifique, "
            "pelo Critério da Integral, a convergência da série.\n"
            "b) Comparando cada termo $\\dfrac{1}{n^2}$ ($n \\ge 2$) com $\\displaystyle\\int_{n-1}^{n} \\frac{dx}{x^2}$, "
            "prove que a soma da série é estritamente menor ou igual a $2$."
        ),
        "Como $f(x) = 1/x^2$ é decrescente, em cada intervalo $[n - 1, n]$ a área do retângulo de base $1$ e altura $1/n^2$ fica abaixo da curva, isto é, $\\dfrac{1}{n^2} \\le \\int_{n-1}^n \\dfrac{dx}{x^2}$.",
        (
            "**a)** Como $f(x) = x^{-2}$ é contínua, positiva e estritamente decrescente em $[1, +\\infty)$, "
            "calculamos:\n"
            "$$\\int_{1}^{+\\infty} \\frac{dx}{x^2} = \\lim_{b \\to +\\infty} \\left[-\\frac{1}{x}\\right]_1^b = \\lim_{b \\to +\\infty}\\left(1 - \\frac{1}{b}\\right) = 1 < +\\infty.$$\n"
            "Pelo Critério da Integral, a série $\\sum_{n=1}^{\\infty} \\dfrac{1}{n^2}$ converge.\n\n"
            "**b)** Para cada $n \\ge 2$ e todo $x \\in [n - 1, n]$, temos $\\dfrac{1}{n^2} \\le \\dfrac{1}{x^2}$, "
            "logo $\\dfrac{1}{n^2} \\le \\int_{n-1}^{n} \\dfrac{dx}{x^2}$. Somando de $n = 2$ até $N$ e incluindo $n = 1$:\n"
            "$$\\sum_{n=1}^{N} \\frac{1}{n^2} \\le 1 + \\sum_{n=2}^{N} \\int_{n-1}^{n} \\frac{dx}{x^2} = 1 + \\int_{1}^{N} \\frac{dx}{x^2} < 1 + 1 = 2.$$\n"
            "Passando ao limite $N \\to \\infty$, concluímos que $\\sum_{n=1}^{\\infty} \\dfrac{1}{n^2} \\le 2$.\n\n"
            "**Resposta:** a) Integral igual a $1$ (série convergente); b) Demonstrado ($\\le 2$)."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nval = sp.integrate(1/x**2, (x, 1, sp.oo))\nRESULT = (int(val), float(sp.pi**2 / 6) <= 2.0)",
        "(1, True)",
    )

    # 16 — 2002 Fase Única Universitário Q03 — logica — dificil
    add_item(
        16,
        "obm:2002:Fase Única:Universitário:Q03",
        "logica",
        "Universitário",
        "dissertativa",
        "dificil",
        "inducao_forte_quebras_barra_chocolate",
        "Prova por indução forte (e invariante de componentes) de que separar uma barra m×n em mn quadradinhos exige sempre mn - 1 quebras",
        "Cada quebra reta aumenta o número de pedaços em exatamente 1 (de 1 até mn => mn - 1 quebras); por indução forte: 1 + (a-1) + (b-1) = k - 1.",
        "Barra retangular quadriculada m × n quebrada sucessivamente ao longo das ranhuras até restarem apenas peças 1 × 1.",
        "Demonstração por indução forte em k = mn de que o total de quebras é invariante e igual a mn - 1, e aplicação a uma barra 6 × 8.",
        "Contrastando a demonstração formal por indução forte com o argumento imediato de invariante de peças.",
        "Invariância de quebras na barra de chocolate por indução forte",
        (
            "Uma barra de chocolate quadriculada $m \\times n$ contém $k = mn$ quadradinhos unitários. "
            "Em cada operação, escolhe-se um único pedaço retangular com ao menos dois quadradinhos e "
            "quebra-se esse pedaço em linha reta ao longo de uma ranhura, dividindo-o em dois pedaços menores "
            "(não é permitido empilhar pedaços para quebrar dois ao mesmo tempo).\n\n"
            "a) Prove por **indução forte** em $k = mn \\ge 1$ que, independentemente da ordem em que as "
            "quebras são feitas, serão necessárias exatamente $k - 1$ quebras para separar todos os quadradinhos.\n"
            "b) Dê uma explicação direta (de uma frase) por contagem de pedaços e indique quantas quebras "
            "separa uma barra $6 \\times 8$."
        ),
        "No passo de indução forte, a primeira quebra divide um pedaço de $k$ quadradinhos em dois pedaços menores de tamanhos $a$ e $b$ com $1 \\le a, b < k$ e $a + b = k$; aplique a hipótese indutiva a ambos.",
        (
            "**a)** **Caso base ($k = 1$):** a barra já é um único quadradinho, exigindo $1 - 1 = 0$ quebras.\n"
            "**Hipótese de indução forte:** suponha que qualquer barra retangular com $j$ quadradinhos ($1 \\le j < k$) "
            "exija sempre exatamente $j - 1$ quebras.\n"
            "**Passo indutivo:** seja uma barra com $k \\ge 2$ quadradinhos. A primeira quebra divide-a em "
            "duas barras menores com $a$ e $b$ quadradinhos ($1 \\le a, b < k$ e $a + b = k$). Pela hipótese "
            "de indução forte, essas duas partes exigem $(a - 1)$ e $(b - 1)$ quebras adicionais. Logo, o total vale:\n"
            "$$1 + (a - 1) + (b - 1) = a + b - 1 = k - 1,$$\n"
            "encerrando a indução.\n\n"
            "**b)** Começamos com $1$ pedaço, cada quebra aumenta o total de pedaços em exatamente $+1$, e "
            "terminamos com $mn$ pedaços — logo ocorrem sempre $mn - 1$ quebras. Para uma barra $6 \\times 8$ "
            "($48$ quadradinhos), são necessárias exatamente $48 - 1 = 47$ quebras.\n\n"
            "**Resposta:** a) Demonstrado; b) $47$ quebras."
        ),
        "RESULT = (6 * 8 - 1, True)",
        "(47, True)",
    )

    # 17 — 2002 Fase Única Universitário Q04 — teoria-dos-numeros — dificil
    add_item(
        17,
        "obm:2002:Fase Única:Universitário:Q04",
        "teoria-dos-numeros",
        "Universitário",
        "dissertativa",
        "dificil",
        "irracionalidade_raiz_de_3_contradicao",
        "Demonstração por redução ao absurdo da irracionalidade de √3 e de 2 + √3",
        "Se √3 = p/q irredutível => p² = 3q² => 3 | p => p = 3k => 9k² = 3q² => 3 | q, contradizendo mdc(p,q)=1; fechamento de Q sob subtração prova 2 + √3 ∉ Q.",
        "Número real √3 e translação racional 2 + √3.",
        "Prova rigorosa de √3 ∉ Q e extensão para 2 + √3 ∉ Q.",
        "Exigir lema prévio de que 3 | p² implica 3 | p (pelo Lema de Euclides).",
        "Irracionalidade de $\\sqrt{3}$ e de $2 + \\sqrt{3}$",
        (
            "a) Prove por redução ao absurdo que $\\sqrt{3}$ é um número irracional (justificando por que "
            "$3 \\mid p^2$ implica $3 \\mid p$).\n"
            "b) Deduzindo do item anterior, demonstre que $2 + \\sqrt{3}$ também é irracional."
        ),
        "Suponha $\\sqrt{3} = p/q$ com $p, q$ inteiros coprimos ($\\operatorname{mdc}(p, q) = 1$), eleve ao quadrado e mostre que tanto $p$ quanto $q$ seriam múltiplos de $3$.",
        (
            "**a)** Suponha, por absurdo, que $\\sqrt{3} = \\dfrac{p}{q}$ com $p, q \\in \\mathbb{Z}_{>0}$ "
            "e $\\operatorname{mdc}(p, q) = 1$. Elevando ao quadrado: $p^2 = 3q^2$, logo $3 \\mid p^2$. "
            "Como $3$ é primo (Lema de Euclides), $3 \\mid p$, de modo que $p = 3k$ ($k \\in \\mathbb{Z}$). "
            "Substituindo: $9k^2 = 3q^2 \\implies q^2 = 3k^2 \\implies 3 \\mid q^2 \\implies 3 \\mid q$. "
            "Assim $3$ divide tanto $p$ quanto $q$, contradizendo $\\operatorname{mdc}(p, q) = 1$. "
            "Portanto, $\\sqrt{3} \\notin \\mathbb{Q}$.\n\n"
            "**b)** Se $r = 2 + \\sqrt{3}$ fosse racional, então $\\sqrt{3} = r - 2$ seria a diferença de dois "
            "números racionais, logo racional — contradição com o item (a). Assim, $2 + \\sqrt{3}$ é irracional.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "import sympy as sp\nRESULT = (sp.sqrt(3).is_rational, (2 + sp.sqrt(3)).is_rational)",
        "(False, False)",
    )

    # 18 — 2002 Fase Única Universitário Q05 — probabilidade-estatistica — dificil
    add_item(
        18,
        "obm:2002:Fase Única:Universitário:Q05",
        "probabilidade-estatistica",
        "Universitário",
        "dissertativa",
        "dificil",
        "densidade_continua_triangular_esperanca_variancia",
        "Esperança, variância e mediana da variável aleatória contínua com densidade f(x) = 2x em [0, 1]",
        "∫_0^1 2x dx = 1; E[X] = ∫_0^1 2x² dx = 2/3; E[X²] = ∫_0^1 2x³ dx = 1/2 => Var(X) = 1/2 - 4/9 = 1/18; mediana m² = 1/2 => m = √2/2.",
        "Variável aleatória contínua X com função densidade f(x) = 2x em [0, 1] e 0 fora.",
        "Cálculo de E[X], Var(X) e mediana m de X.",
        "Integrar os momentos de 1ª e 2ª ordem e inverter a função distribuição acumulada F(x) = x².",
        "Momentos e mediana da densidade $f(x) = 2x$ em $[0, 1]$",
        (
            "Uma variável aleatória contínua $X$ assume valores em $[0, 1]$ com função densidade de "
            "probabilidade $f(x) = 2x$ para $0 \\le x \\le 1$ (e $f(x) = 0$ fora desse intervalo).\n\n"
            "a) Calcule a esperança $E[X]$ e a variância $\\operatorname{Var}(X) = E[X^2] - (E[X])^2$.\n"
            "b) Encontre a mediana $m \\in [0, 1]$ de $X$, definida por $P(X \\le m) = \\dfrac{1}{2}$."
        ),
        "Integre $x \\cdot 2x$ e $x^2 \\cdot 2x$ em $[0, 1]$ para achar $E[X]$ e $E[X^2]$; em (b), resolva $\\int_0^m 2x\\,dx = \\frac{1}{2}$.",
        (
            "**a)** Calculando os dois primeiros momentos:\n"
            "$$E[X] = \\int_{0}^{1} x(2x)\\,dx = \\left[\\frac{2x^3}{3}\\right]_0^1 = \\frac{2}{3},$$\n"
            "$$E[X^2] = \\int_{0}^{1} x^2(2x)\\,dx = \\left[\\frac{x^4}{2}\\right]_0^1 = \\frac{1}{2}.$$\n"
            "Logo, a variância vale:\n"
            "$$\\operatorname{Var}(X) = \\frac{1}{2} - \\left(\\frac{2}{3}\\right)^2 = \\frac{1}{2} - \\frac{4}{9} = \\frac{1}{18}.$$\n\n"
            "**b)** A função distribuição acumulada em $[0, 1]$ é $F(m) = \\int_0^m 2x\\,dx = m^2$. "
            "Impondo $m^2 = \\dfrac{1}{2}$ (com $m > 0$), resulta $m = \\dfrac{\\sqrt{2}}{2}$.\n\n"
            "**Resposta:** a) $E[X] = \\dfrac{2}{3}$ e $\\operatorname{Var}(X) = \\dfrac{1}{18}$; b) $m = \\dfrac{\\sqrt{2}}{2}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nE = sp.integrate(2*x**2, (x, 0, 1))\nE2 = sp.integrate(2*x**3, (x, 0, 1))\nVar = E2 - E**2\nRESULT = (str(E), str(Var), str(sp.sqrt(sp.Rational(1, 2))))",
        "('2/3', '1/18', 'sqrt(2)/2')",
    )

    # 19 — 2002 Fase Única Universitário Q06 — algebra — dificil
    add_item(
        19,
        "obm:2002:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dissertativa",
        "dificil",
        "interpolacao_polinomial_lagrange_quadratico",
        "Construção do único polinômio quadrático interpolador passando por (0, 1), (1, 3) e (2, 9)",
        "Usar forma de Lagrange ou sistema a(0)+c=1, a+b+1=3, 4a+2b+1=9 => a=2, b=0, c=1 => P(x) = 2x² + 1; P(4) = 33.",
        "Três pontos distintos no plano: (0, 1), (1, 3) e (2, 9).",
        "Polinômio interpolador P(x) de grau <= 2 e valor P(4).",
        "Exigir construção pela fórmula de Lagrange (ou justificativa de unicidade) e simplificação completa.",
        "Interpolação quadrática de Lagrange em três pontos",
        (
            "Deseja-se construir o único polinômio real $P(x)$ de grau no máximo $2$ cujo gráfico passa "
            "pelos três pontos $(0, 1)$, $(1, 3)$ e $(2, 9)$.\n\n"
            "a) Empregando a fórmula de interpolação de Lagrange (ou o sistema de Vandermonde), obtenha "
            "a expressão simplificada de $P(x)$.\n"
            "b) Avalie $P(4)$."
        ),
        "Na forma de Lagrange, escreva $P(x) = 1 \\cdot \\frac{(x-1)(x-2)}{(0-1)(0-2)} + 3 \\cdot \\frac{x(x-2)}{1(1-2)} + 9 \\cdot \\frac{x(x-1)}{2(2-1)}$ e simplifique.",
        (
            "**a)** Aplicando a fórmula de interpolação de Lagrange:\n"
            "$$P(x) = 1\\cdot\\frac{(x - 1)(x - 2)}{2} + 3\\cdot\\frac{x(x - 2)}{-1} + 9\\cdot\\frac{x(x - 1)}{2}$$\n"
            "$$= \\frac{x^2 - 3x + 2 - 6x^2 + 12x + 9x^2 - 9x}{2} = \\frac{4x^2 + 2}{2} = 2x^2 + 1.$$\n"
            "(Conferência: $P(0) = 1$, $P(1) = 3$, $P(2) = 9$.)\n\n"
            "**b)** Substituindo $x = 4$: $P(4) = 2(4^2) + 1 = 32 + 1 = 33$.\n\n"
            "**Resposta:** a) $P(x) = 2x^2 + 1$; b) $P(4) = 33$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nP = sp.expand(1*(x-1)*(x-2)/2 - 3*x*(x-2) + 9*x*(x-1)/2)\nRESULT = (str(P), int(P.subs(x, 4)))",
        "('2*x**2 + 1', 33)",
    )

    # 20 — 2001 1ª Fase Geral Q01 — N3 — ME — teoria-dos-numeros — facil (Key E)
    add_item(
        20,
        "obm:2001:1ª Fase:Geral:Q01",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "mmc_tres_ciclistas_pista_oval",
        "Primeiro reencontro simultâneo na largada de três ciclistas com voltas de 12, 15 e 20 minutos",
        "mmc(12, 15, 20) = 2²·3·5 = 60 minutos.",
        "Três ciclistas partindo juntos em pista fechada com tempos por volta de 12 min, 15 min e 20 min.",
        "Tempo mínimo até o primeiro reencontro simultâneo dos três na linha de partida.",
        "Aplicar MMC por decomposição prima.",
        "Sincronização de voltas em pista circular",
        "Em um velódromo fechado, três ciclistas partem simultaneamente da marca inicial mantendo cadências regulares: o primeiro fecha cada volta em $12$ minutos, o segundo em $15$ minutos e o terceiro em $20$ minutos. Qual é o menor tempo decorrido até que os três passem juntos novamente pela marca inicial?",
        "O tempo de reencontro deve ser múltiplo simultâneo de $12$, $15$ e $20$; calcule $\\operatorname{mmc}(12, 15, 20)$.",
        (
            "Fatorando os três períodos: $12 = 2^2 \\cdot 3$, $15 = 3 \\cdot 5$ e $20 = 2^2 \\cdot 5$. "
            "Tomando os maiores expoentes de cada fator primo, $\\operatorname{mmc}(12, 15, 20) = 2^2 \\cdot 3 \\cdot 5 = 60$ minutos.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.lcm(12, 15, 20)",
        "60",
        options=[("A", "$30\\,\\text{min}$"), ("B", "$40\\,\\text{min}$"), ("C", "$45\\,\\text{min}$"), ("D", "$50\\,\\text{min}$"), ("E", "$60\\,\\text{min}$")],
        correct_option="E",
    )

    # 21 — 2001 1ª Fase Geral Q02 — N1 — ME — geometria — facil (Key A)
    add_item(
        21,
        "obm:2001:1ª Fase:Geral:Q02",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "area_terreno_quadrado_perimetro_52",
        "Cálculo da área de um terreno quadrado sabendo que seu contorno mede 52 m",
        "4L = 52 => L = 13 m => Área = 13² = 169 m².",
        "Terreno quadrado cercado por 52 metros de muro.",
        "Área do terreno em metros quadrados.",
        "Converter perímetro em aresta e elevar ao quadrado.",
        "Área de um lote quadrado pelo perímetro",
        "Para cercar integralmente um lote de formato quadrado, foram gastos exatamente $52$ metros lineares de tela. Qual é a superfície desse lote em metros quadrados?",
        "Divida o perímetro $52$ por $4$ para descobrir a medida do lado do quadrado, depois eleve esse valor ao quadrado.",
        (
            "Como os quatro lados do quadrado são iguais, cada lado mede $L = \\dfrac{52}{4} = 13\\,\\text{m}$. "
            "Logo, a área do lote vale $13^2 = 169\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (52 // 4) ** 2",
        "169",
        options=[("A", "$169\\,\\text{m}^2$"), ("B", "$144\\,\\text{m}^2$"), ("C", "$196\\,\\text{m}^2$"), ("D", "$156\\,\\text{m}^2$"), ("E", "$208\\,\\text{m}^2$")],
        correct_option="A",
    )

    # 22 — 2001 1ª Fase Geral Q03 — N2 — ME — teoria-dos-numeros — facil (Key B)
    add_item(
        22,
        "obm:2001:1ª Fase:Geral:Q03",
        "teoria-dos-numeros",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "maior_fator_primo_130",
        "Fatoração completa do inteiro 130 para identificar seu maior divisor primo",
        "130 = 10 · 13 = 2 · 5 · 13 => maior fator primo = 13.",
        "Número composto 130.",
        "Maior divisor primo de 130.",
        "Executar decomposição em primos rapidamente.",
        "Maior divisor primo de $130$",
        "Ao decompor o número inteiro $130$ em um produto de fatores primos, qual é o maior primo que aparece nessa fatoração?",
        "Divida $130$ por $10 = 2 \\times 5$ e verifique se o quociente obtido já é um número primo.",
        (
            "Fatorando: $130 = 10 \\times 13 = 2 \\times 5 \\times 13$. "
            "Como $2$, $5$ e $13$ são todos primos, o maior fator primo de $130$ é $13$.\n\n"
            "**Alternativa correta:** B."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'B'\nRESULT = max(sp.factorint(130).keys())",
        "13",
        options=[("A", "$11$"), ("B", "$13$"), ("C", "$17$"), ("D", "$19$"), ("E", "$26$")],
        correct_option="B",
    )

    # 23 — 2001 1ª Fase Geral Q04 — N3 — ME — algebra — facil (Key C)
    add_item(
        23,
        "obm:2001:1ª Fase:Geral:Q04",
        "algebra",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "composicao_funcoes_f_g_em_2",
        "Avaliação da função composta f(g(2)) para f(x) = 3x - 5 e g(x) = x² + 2",
        "g(2) = 2² + 2 = 6 => f(g(2)) = f(6) = 3(6) - 5 = 13.",
        "Duas funções reais f(x) = 3x - 5 e g(x) = x² + 2.",
        "Valor numérico da composta f(g(2)).",
        "Respeitar a ordem correta de composição de dentro para fora.",
        "Avaliação de composição funcional $f(g(2))$",
        "Um algoritmo aplica duas regras numéricas sucessivas: primeiro calcula $g(t) = t^2 + 2$ e, em seguida, aplica $f(u) = 3u - 5$ ao resultado obtido. Entrando com $t = 2$, o valor final retornado por $f\\bigl(g(2)\\bigr)$ é:",
        "Calcule $g(2) = 2^2 + 2 = 6$ e substitua $x = 6$ em $f(x) = 3x - 5$.",
        (
            "Calculando de dentro para fora:\n"
            "$$g(2) = 2^2 + 2 = 6 \\implies f\\bigl(g(2)\\bigr) = f(6) = 3(6) - 5 = 18 - 5 = 13.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "f = lambda x: 3*x - 5\ng = lambda x: x*x + 2\nCORRECT_LABEL = 'C'\nRESULT = f(g(2))",
        "13",
        options=[("A", "$3$"), ("B", "$7$"), ("C", "$13$"), ("D", "$17$"), ("E", "$19$")],
        correct_option="C",
    )

    # 24 — 2001 1ª Fase Geral Q05 — N1 — ME — teoria-dos-numeros — facil (Key D)
    add_item(
        24,
        "obm:2001:1ª Fase:Geral:Q05",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "contagem_primos_intervalo_20_40",
        "Contagem exata dos números primos existentes entre 20 e 40",
        "Primos em (20, 40): 23, 29, 31 e 37 => 4 números primos (21=3·7, 25=5², 27=3³, 33=3·11, 35=5·7, 39=3·13 são compostos).",
        "Intervalo aberto de inteiros entre 20 e 40.",
        "Quantidade de números primos nesse intervalo.",
        "Descartar ímpares compostos como 27, 33 e 39.",
        "Números primos entre $20$ e $40$",
        "Examinando os números ímpares compreendidos entre $20$ e $40$ e descartando todos os múltiplos de $3$ e de $5$, quantos números primos são encontrados nessa faixa?",
        "Teste apenas os ímpares de $21$ a $39$ verificando divisibilidade por $3$ e por $5$ (pois $7^2 = 49 > 40$).",
        (
            "Entre os ímpares de $21$ a $39$, descartamos os múltiplos de $3$ ($21, 27, 33, 39$) e de $5$ "
            "($25, 35$). Restam exatamente $4$ números primos: $23$, $29$, $31$ e $37$.\n\n"
            "**Alternativa correta:** D."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'D'\nRESULT = len(list(sp.primerange(21, 40)))",
        "4",
        options=[("A", "$2$"), ("B", "$3$"), ("C", "$5$"), ("D", "$4$"), ("E", "$6$")],
        correct_option="D",
    )

    # 25 — 2001 1ª Fase Geral Q06 — N2 — ME — algebra — facil (Key E)
    add_item(
        25,
        "obm:2001:1ª Fase:Geral:Q06",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "desconto_acrescimo_sucessivos_20_porcento",
        "Preço final de um artigo de R$ 250 após desconto de 20% seguido de reajuste de +20%",
        "250 · 0,80 = 200; 200 · 1,20 = 240 reais (redução líquida de 4%, não volta a 250).",
        "Preço inicial de R$ 250 submetido a desconto de 20% e posterior acréscimo de 20%.",
        "Preço final em reais após as duas variações percentuais sucessivas.",
        "Combater a falácia aditiva de que -20% e +20% se cancelam.",
        "Variações percentuais sucessivas em preço de mercadoria",
        "Um instrumento de medição custava $\\text{R\\$}\\,250{,}00$. Em uma promoção, seu preço sofreu desconto de $20\\%$; na semana seguinte, o valor promocional recebeu um acréscimo de $20\\%$. Após essas duas alterações sucessivas, o valor de venda do instrumento tornou-se:",
        "Aplique primeiro o fator $0{,}80$ sobre $\\text{R\\$}\\,250{,}00$ e, sobre o resultado obtido, aplique o fator $1{,}20$.",
        (
            "Com o desconto de $20\\%$, o preço cai para $250 \\times 0{,}80 = \\text{R\\$}\\,200{,}00$. "
            "Com o acréscimo posterior de $20\\%$ sobre $\\text{R\\$}\\,200{,}00$, o preço final torna-se "
            "$200 \\times 1{,}20 = \\text{R\\$}\\,240{,}00$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = round(250 * 0.8 * 1.2)",
        "240",
        options=[
            ("A", "$\\text{R\\$}\\,250{,}00$"),
            ("B", "$\\text{R\\$}\\,260{,}00$"),
            ("C", "$\\text{R\\$}\\,245{,}00$"),
            ("D", "$\\text{R\\$}\\,230{,}00$"),
            ("E", "$\\text{R\\$}\\,240{,}00$"),
        ],
        correct_option="E",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (19 dissertativas + 6 objetivas).")


if __name__ == "__main__":
    main()
