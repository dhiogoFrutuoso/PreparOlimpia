"""Gera o lote obm_b7 (25 questões dissertativas da OBM + 2 SVGs formais)."""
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

BATCH_ID = "obm_b7"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_trapezio_retangulo() -> str:
    """Diagrama formal: trapézio retângulo PQRS com PS=6, QR=12, PQ=8 e diagonal QS."""
    svg = EditorialSvg(
        480,
        280,
        aria_label="Trapézio retângulo PQRS com ângulos retos em P e Q, base menor PS = 6, base maior QR = 12, altura PQ = 8 e diagonal QS",
        bg=T["bg"],
    )
    # Escala: 1 unidade = 22 px; Q=(90, 225), R=(354, 225), P=(90, 49), S=(222, 49)
    qx, qy = 90.0, 225.0
    rx, ry = 354.0, 225.0
    px, py = 90.0, 49.0
    sx, sy = 222.0, 49.0

    # Preenchimento do trapézio e destaque suave em ΔQRS
    svg.polygon([(px, py), (sx, sy), (rx, ry), (qx, qy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon([(qx, qy), (rx, ry), (sx, sy)], fill=T["accent_soft"], fill_opacity=0.55, stroke="none")

    # Altura tracejada baixada de S até T=(222, 225)
    tx, ty = sx, qy
    svg.line(sx, sy, tx, ty, stroke=T["muted"], stroke_width=1.4, dash="5,4")

    # Diagonal QS destacada
    svg.line(qx, qy, sx, sy, stroke=T["primary"], stroke_width=2.2)
    # Contorno externo reforçado
    svg.polygon([(px, py), (sx, sy), (rx, ry), (qx, qy)], fill="none", stroke=T["ink"], stroke_width=2.2)

    # Marcas de ângulo reto em P, Q e T
    s = 11.0
    # P
    svg.line(px + s, py, px + s, py + s, stroke=T["ink"], stroke_width=1.3)
    svg.line(px + s, py + s, px, py + s, stroke=T["ink"], stroke_width=1.3)
    # Q
    svg.line(qx + s, qy, qx + s, qy - s, stroke=T["ink"], stroke_width=1.3)
    svg.line(qx + s, qy - s, qx, qy - s, stroke=T["ink"], stroke_width=1.3)
    # T
    svg.line(tx - s, ty, tx - s, ty - s, stroke=T["muted"], stroke_width=1.2)
    svg.line(tx - s, ty - s, tx, ty - s, stroke=T["muted"], stroke_width=1.2)

    # Vértices
    for x, y in [(px, py), (qx, qy), (rx, ry), (sx, sy), (tx, ty)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos dos vértices
    svg.text(px - 14, py + 4, "P", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(sx + 4, sy - 10, "S", size=14, weight=700, fill=T["ink"])
    svg.text(qx - 14, qy + 6, "Q", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(rx + 12, ry + 6, "R", size=14, weight=700, fill=T["ink"])
    svg.text(tx, ty + 20, "T", size=12, weight=700, fill=T["muted"], anchor="middle")

    # Cotas
    svg.text((px + sx) / 2, py - 12, "6", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(px - 18, (py + qy) / 2 + 4, "8", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text((qx + rx) / 2, qy + 38, "QR = 12", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((qx + sx) / 2 - 14, (qy + sy) / 2 - 4, "QS", size=13, weight=700, fill=T["primary"], anchor="end")
    svg.text((sx + rx) / 2 + 16, (sy + ry) / 2 - 4, "RS", size=13, weight=700, fill=T["ink"])

    fname = "obm-b7-11-trapezio-retangulo-isosceles.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_cordas_perpendiculares() -> str:
    """Diagrama formal: duas cordas perpendiculares MN e KL intersectando-se em H dentro de um círculo."""
    svg = EditorialSvg(
        440,
        320,
        aria_label="Circunferência de centro O com duas cordas perpendiculares MN e KL intersectando-se em H, com MH = 2, HN = 12, KH = 4 e HL = 6",
        bg=T["bg"],
    )
    # Sistema de coordenadas matemáticas: O=(0,0), R = sqrt(50) ~ 7.071
    # Corda horizontal MN em y = -1: M=(-7, -1), N=(7, -1), H=(-5, -1) => MH=2, HN=12
    # Corda vertical KL em x = -5: K=(-5, -5), L=(-5, 5) => KH=4 (abaixo), HL=6 (acima)
    # Vamos mapear para SVG com escala 16 px por unidade, centro O=(230, 160), y invertido
    ox, oy = 230.0, 160.0
    sc = 16.5
    r_px = math.sqrt(50.0) * sc

    def pt(mx: float, my: float) -> tuple[float, float]:
        return (ox + mx * sc, oy - my * sc)

    m_pt = pt(-7, -1)
    n_pt = pt(7, -1)
    k_pt = pt(-5, -5)
    l_pt = pt(-5, 5)
    h_pt = pt(-5, -1)
    o_pt = pt(0, 0)

    svg.circle(ox, oy, r_px, fill=T["surface"], stroke=T["ink"], stroke_width=2.0)

    # Segmento auxiliar OH
    svg.line(o_pt[0], o_pt[1], h_pt[0], h_pt[1], stroke=T["muted"], stroke_width=1.4, dash="4,4")

    # Cordas perpendiculares
    svg.line(m_pt[0], m_pt[1], n_pt[0], n_pt[1], stroke=T["primary"], stroke_width=2.2)
    svg.line(k_pt[0], k_pt[1], l_pt[0], l_pt[1], stroke=T["accent"], stroke_width=2.2)

    # Marca de ângulo reto em H (quadrante superior direito)
    s = 10.0
    svg.line(h_pt[0] + s, h_pt[1], h_pt[0] + s, h_pt[1] - s, stroke=T["ink"], stroke_width=1.3)
    svg.line(h_pt[0] + s, h_pt[1] - s, h_pt[0], h_pt[1] - s, stroke=T["ink"], stroke_width=1.3)

    # Pontos
    for p in [m_pt, n_pt, k_pt, l_pt, h_pt, o_pt]:
        svg.circle(p[0], p[1], 3.7, fill=T["ink"], stroke="none")

    # Rótulos externos/bem espaçados
    svg.text(m_pt[0] - 12, m_pt[1] + 5, "M", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(n_pt[0] + 12, n_pt[1] + 5, "N", size=14, weight=700, fill=T["ink"])
    svg.text(k_pt[0] - 12, k_pt[1] + 14, "K", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(l_pt[0] - 12, l_pt[1] - 8, "L", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(h_pt[0] + 13, h_pt[1] + 17, "H", size=13, weight=700, fill=T["ink"])
    svg.text(o_pt[0] + 10, o_pt[1] - 6, "O", size=14, weight=700, fill=T["muted"])

    # Cotas dos 4 segmentos
    svg.text((m_pt[0] + h_pt[0]) / 2, h_pt[1] - 8, "2", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text((h_pt[0] + n_pt[0]) / 2 + 12, h_pt[1] + 18, "12", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text(h_pt[0] - 12, (h_pt[1] + k_pt[1]) / 2 + 4, "4", size=12, weight=700, fill=T["accent"], anchor="end")
    svg.text(h_pt[0] - 12, (h_pt[1] + l_pt[1]) / 2 + 4, "6", size=12, weight=700, fill=T["accent"], anchor="end")

    fname = "obm-b7-18-cordas-perpendiculares.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_11 = build_svg_trapezio_retangulo()
    fig_18 = build_svg_cordas_perpendiculares()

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

    # 01 — 2019 Geral Q18 — Nível 2 — algebra — dificil
    add_item(
        1,
        "obm:2019:Fase Única:Geral:Q18",
        "algebra",
        "Nível 2",
        "dificil",
        "expressoes_racionais_simetricas_raizes",
        "Avaliação de razões simétricas entre raízes de uma equação quadrática sem extração de radicais",
        "Reduzir frações simétricas u/v + v/u e 1/u² + 1/v² à soma e ao produto das raízes.",
        "u+v=5, uv=2 => u²+v²=21 => u/v+v/u = 21/2 e 1/u²+1/v² = 21/4.",
        "Equação quadrática x² - 5x + 2 = 0 com raízes u e v.",
        "Valores exatos de u/v + v/u e 1/u² + 1/v² sem calcular u e v individualmente.",
        "Exigir manipulação algébrica simétrica sobre denominadores comuns.",
        "Expressões racionais simétricas de raízes quadráticas",
        (
            "As raízes reais $u$ e $v$ do polinômio quadrático $Q(x) = x^2 - 5x + 2$ permitem avaliar "
            "expressões simétricas por meio das relações de Girard. Sem explicitar os radicais de $u$ e $v$, "
            "expresse em forma irredutível:\n\n"
            "a) $\\dfrac{u}{v} + \\dfrac{v}{u}$;\n"
            "b) $\\dfrac{1}{u^2} + \\dfrac{1}{v^2}$."
        ),
        "Coloque cada expressão no mesmo denominador ($uv$ no item (a) e $(uv)^2$ no item (b)) e use $u^2 + v^2 = (u + v)^2 - 2uv$.",
        (
            "Das relações entre coeficientes e raízes de $x^2 - 5x + 2 = 0$, temos $u + v = 5$ e $uv = 2$. "
            "Logo:\n"
            "$$u^2 + v^2 = (u + v)^2 - 2uv = 5^2 - 2(2) = 21.$$\n\n"
            "**a)** Reduzindo ao denominador comum $uv$:\n"
            "$$\\frac{u}{v} + \\frac{v}{u} = \\frac{u^2 + v^2}{uv} = \\frac{21}{2}.$$\n\n"
            "**b)** Reduzindo ao denominador comum $(uv)^2$:\n"
            "$$\\frac{1}{u^2} + \\frac{1}{v^2} = \\frac{u^2 + v^2}{(uv)^2} = \\frac{21}{2^2} = \\frac{21}{4}.$$\n\n"
            "**Resposta:** a) $\\dfrac{21}{2}$; b) $\\dfrac{21}{4}$."
        ),
        "import sympy as sp\nfrom fractions import Fraction\nx = sp.Symbol('x')\nu, v = sp.solve(x**2 - 5*x + 2, x)\na = sp.simplify(u/v + v/u)\nb = sp.simplify(1/u**2 + 1/v**2)\nRESULT = (Fraction(str(a)), Fraction(str(b)))",
        "(Fraction(21, 2), Fraction(21, 4))",
    )

    # 02 — 2019 Geral Q19 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        2,
        "obm:2019:Fase Única:Geral:Q19",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "obstrucao_cubos_modulo_9",
        "Obstrução módulo 9 para representação de 2029 como soma de três cubos inteiros",
        "Classificar os restos de k³ módulo 9 em {-1, 0, 1} e verificar que a soma de três cubos nunca é ±4 (mod 9).",
        "k³ ≡ -1, 0, 1 (mod 9) => soma de 3 cubos ∈ {-3,-2,-1,0,1,2,3} (mod 9), nunca 4 ou 5 (mod 9); 2029 = 9·225 + 4 => impossível.",
        "Equação diofantina x³ + y³ + z³ = 2029 com x, y, z ∈ Z.",
        "Prova de inexistência de solução inteira via congruência módulo 9 e próximo ano posterior a 2029 com a mesma obstrução (resto 4 mod 9).",
        "Demonstrar obstrução aritmética modular sem busca exaustiva.",
        "Obstrução módulo 9 na soma de três cubos",
        (
            "Considere a equação diofantina cúbica $x^3 + y^3 + z^3 = 2029$, com $x, y, z \\in \\mathbb{Z}$.\n\n"
            "a) Mostre que, para qualquer inteiro $k$, o cubo $k^3$ deixa resto $0$, $1$ ou $8$ na divisão por $9$.\n"
            "b) Deduzindo os restos possíveis de $x^3 + y^3 + z^3$ módulo $9$, prove que a equação acima "
            "não admite nenhuma solução inteira e aponte o primeiro inteiro acima de $2029$ com esse "
            "mesmo resto módulo $9$."
        ),
        "Escreva $k = 3q + r$ com $r \\in \\{-1, 0, 1\\}$ e expanda $(3q + r)^3$ para mostrar que $k^3 \\equiv r^3 \\pmod 9$; em seguida, calcule $2029 \\pmod 9$.",
        (
            "**a)** Todo inteiro $k$ pode ser escrito como $k = 3q + r$ com $r \\in \\{-1, 0, 1\\}$. "
            "Expandindo pelo binômio de Newton:\n"
            "$$k^3 = 27q^3 + 27q^2 r + 9q r^2 + r^3 \\equiv r^3 \\pmod 9.$$\n"
            "Como $(-1)^3 = -1 \\equiv 8$, $0^3 = 0$ e $1^3 = 1$, todo cubo inteiro satisfaz "
            "$k^3 \\in \\{-1, 0, 1\\} \\pmod 9$ (isto é, restos $0$, $1$ ou $8$).\n\n"
            "**b)** Somando três valores escolhidos em $\\{-1, 0, 1\\}$, o resultado situa-se entre $-3$ e $3$, "
            "de modo que $x^3 + y^3 + z^3 \\not\\equiv 4, 5 \\pmod 9$. "
            "Como $2029 = 9 \\cdot 225 + 4 \\equiv 4 \\pmod 9$, não existe nenhuma terna inteira $(x, y, z)$ "
            "que resolva $x^3 + y^3 + z^3 = 2029$. O próximo inteiro com resto $4$ módulo $9$ é $2029 + 9 = 2038$.\n\n"
            "**Resposta:** a) Demonstrado; b) Sem solução inteira; próximo inteiro: $2038$."
        ),
        "cubes_mod9 = {(k**3) % 9 for k in range(9)}\nsums3 = {(a + b + c) % 9 for a in cubes_mod9 for b in cubes_mod9 for c in cubes_mod9}\nRESULT = (2029 % 9 in sums3, 2029 + 9)",
        "(False, 2038)",
    )

    # 03 — 2019 Geral Q20 — Nível 1 — teoria-dos-numeros — dificil
    add_item(
        3,
        "obm:2019:Fase Única:Geral:Q20",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "criterios_divisibilidade_72_digitos",
        "Determinação de todos os números de cinco algarismos da forma 4a72b múltiplos de 72",
        "Decompor 72 = 8 × 9 com mdc(8, 9) = 1 e combinar os critérios de divisibilidade por 8 e por 9.",
        "8 | 72b => b ∈ {0, 8}; 9 | (4+a+7+2+b) = 13+a+b => (b=0 => a=5: 45720) e (b=8 => a=6: 46728).",
        "Número decimal de cinco dígitos 4a72b com algarismos desconhecidos a, b ∈ {0,...,9}.",
        "Todos os valores possíveis de 4a72b que são divisíveis por 72.",
        "Exigir justificativa da coprimalidade entre 8 e 9 para separar o critério de 72.",
        "Critérios combinados de divisibilidade por 72",
        (
            "Um identificador decimal composto por cinco posições tem o formato $\\overline{4a72b}$, "
            "em que $a$ e $b$ denotam dígitos de $0$ a $9$.\n\n"
            "a) Explique por que um inteiro é múltiplo de $72$ se, e somente se, for simultaneamente "
            "múltiplo de $8$ e de $9$.\n"
            "b) Encontre todos os códigos $\\overline{4a72b}$ que são divisíveis por $72$."
        ),
        "Pelo critério de divisibilidade por $8$, analise apenas o bloco final $\\overline{72b}$ para restringir $b$; em seguida, imponha que a soma dos cinco dígitos seja múltipla de $9$.",
        (
            "**a)** Como $72 = 8 \\times 9$ e $\\operatorname{mdc}(8, 9) = 1$, o Teorema Fundamental da Aritmética "
            "assegura que ser divisível por $72$ equivale a ser divisível por $8$ e por $9$ simultaneamente.\n\n"
            "**b)** Para divisibilidade por $8$, o bloco dos três últimos dígitos $\\overline{72b} = 720 + b$ "
            "deve ser múltiplo de $8$. Como $720 = 8 \\times 90$, basta que $8 \\mid b$, logo $b \\in \\{0, 8\\}$.\n\n"
            "Para divisibilidade por $9$, a soma dos algarismos $4 + a + 7 + 2 + b = 13 + a + b$ deve ser múltipla de $9$:\n"
            "- Se $b = 0$: $13 + a$ múltiplo de $9$ (com $0 \\le a \\le 9$) fornece $a = 5 \\implies 45720$.\n"
            "- Se $b = 8$: $21 + a$ múltiplo de $9$ (com $0 \\le a \\le 9$) fornece $a = 6 \\implies 46728$.\n\n"
            "**Resposta:** a) Pois $72 = 8 \\cdot 9$ com $\\operatorname{mdc}(8,9) = 1$; b) $45720$ e $46728$."
        ),
        "sols = [int(f'4{a}72{b}') for a in range(10) for b in range(10) if int(f'4{a}72{b}') % 72 == 0]\nRESULT = sols",
        "[45720, 46728]",
    )

    # 04 — 2019 Geral Q21 — Nível 2 — algebra — dificil
    add_item(
        4,
        "obm:2019:Fase Única:Geral:Q21",
        "algebra",
        "Nível 2",
        "dificil",
        "produto_telescopico_diferenca_quadrados",
        "Simplificação exata do produtório telescópico Π_{k=2}^{49} (1 - 1/k²) via diferença de quadrados",
        "Fatorar 1 - 1/k² = [(k-1)/k]·[(k+1)/k] e cancelar fatores adjacentes.",
        "Π_{k=2}^{n} (1 - 1/k²) = [(n+1)/(2n)]; para n = 49, resulta 50/98 = 25/49.",
        "Produtório finito P = (1 - 1/2²)(1 - 1/3²)...(1 - 1/49²).",
        "Fórmula fechada em função de n e valor racional irredutível para n = 49.",
        "Destacar o cancelamento telescópico de dois produtórios paralelos.",
        "Produtório telescópico por diferença de quadrados",
        (
            "Considere o produtório finito dependente do inteiro $n \\ge 2$:\n"
            "$$P_n = \\left(1 - \\frac{1}{2^2}\\right)\\left(1 - \\frac{1}{3^2}\\right)\\cdots\\left(1 - \\frac{1}{n^2}\\right).$$\n\n"
            "a) Fatorando cada parêntese como diferença de quadrados, deduza uma fórmula fechada para $P_n$.\n"
            "b) Avalie $P_{49}$ como fração irredutível."
        ),
        "Reescreva $1 - \\dfrac{1}{k^2} = \\dfrac{(k - 1)(k + 1)}{k \\cdot k} = \\dfrac{k - 1}{k} \\cdot \\dfrac{k + 1}{k}$ e separe o produto em dois produtos telescópicos.",
        (
            "**a)** Como $1 - \\dfrac{1}{k^2} = \\dfrac{k - 1}{k} \\cdot \\dfrac{k + 1}{k}$, agrupamos os "
            "fatores em dois produtórios telescópicos:\n"
            "$$P_n = \\left(\\frac{1}{2} \\cdot \\frac{2}{3} \\cdot \\frac{3}{4} \\cdots \\frac{n - 1}{n}\\right)"
            "\\left(\\frac{3}{2} \\cdot \\frac{4}{3} \\cdot \\frac{5}{4} \\cdots \\frac{n + 1}{n}\\right) "
            "= \\frac{1}{n} \\cdot \\frac{n + 1}{2} = \\frac{n + 1}{2n}.$$\n\n"
            "**b)** Substituindo $n = 49$:\n"
            "$$P_{49} = \\frac{49 + 1}{2 \\cdot 49} = \\frac{50}{98} = \\frac{25}{49}.$$\n\n"
            "**Resposta:** a) $P_n = \\dfrac{n + 1}{2n}$; b) $\\dfrac{25}{49}$."
        ),
        "from fractions import Fraction\nimport math\np = Fraction(1, 1)\nfor k in range(2, 50):\n    p *= (1 - Fraction(1, k*k))\nRESULT = p",
        "25/49",
    )

    # 05 — 2019 Geral Q22 — Nível 3 — algebra — dificil
    add_item(
        5,
        "obm:2019:Fase Única:Geral:Q22",
        "algebra",
        "Nível 3",
        "dificil",
        "desigualdade_cauchy_schwarz_minimo",
        "Minimização da expressão 9/a + 16/b sujeita à restrição a + b = 1 via Cauchy-Schwarz",
        "Multiplicar por (a + b) = 1 e aplicar a desigualdade de Cauchy-Schwarz (ou MA-MG).",
        "(a + b)(9/a + 16/b) = 25 + 16a/b + 9b/a >= 25 + 2·12 = 49; igualdade quando 16a/b = 9b/a => 4a = 3b => a = 3/7, b = 4/7.",
        "Reais positivos a e b com soma unitária a + b = 1.",
        "Cota mínima da soma 9/a + 16/b e o único par (a, b) que realiza essa igualdade.",
        "Exigir prova sem cálculo diferencial, determinando explicitamente a condição de igualdade.",
        "Otimização com restrição via Cauchy-Schwarz",
        (
            "Dados dois reais positivos $a$ e $b$ com soma unitária ($a + b = 1$), considere a expressão "
            "$S(a, b) = \\dfrac{9}{a} + \\dfrac{16}{b}$.\n\n"
            "a) Sem recorrer ao cálculo diferencial, estabeleça a cota inferior $S(a, b) \\ge 49$.\n"
            "b) Identifique o único ponto $(a, b)$ no qual essa cota mínima é atingida."
        ),
        "Multiplique $\\dfrac{9}{a} + \\dfrac{16}{b}$ por $(a + b) = 1$, expanda e aplique MA-MG aos termos cruzados $\\dfrac{16a}{b} + \\dfrac{9b}{a}$ (ou aplique Cauchy-Schwarz diretamente).",
        (
            "**a)** Multiplicando a expressão por $a + b = 1$ e expandindo:\n"
            "$$\\frac{9}{a} + \\frac{16}{b} = (a + b)\\left(\\frac{9}{a} + \\frac{16}{b}\\right) = 9 + 16 + \\frac{16a}{b} + \\frac{9b}{a} = 25 + \\frac{16a}{b} + \\frac{9b}{a}.$$\n"
            "Pela desigualdade entre as médias aritmética e geométrica (MA-MG) para termos positivos:\n"
            "$$\\frac{16a}{b} + \\frac{9b}{a} \\ge 2\\sqrt{\\frac{16a}{b} \\cdot \\frac{9b}{a}} = 2\\sqrt{144} = 24.$$\n"
            "Logo, $\\dfrac{9}{a} + \\dfrac{16}{b} \\ge 25 + 24 = 49$.\n\n"
            "**b)** A igualdade na MA-MG ocorre se, e somente se, $\\dfrac{16a}{b} = \\dfrac{9b}{a} \\iff 16a^2 = 9b^2 \\iff 4a = 3b$ "
            "(já que $a, b > 0$). Combinando $b = \\dfrac{4}{3}a$ com $a + b = 1$, resulta "
            "$\\dfrac{7}{3}a = 1 \\implies a = \\dfrac{3}{7}$ e $b = \\dfrac{4}{7}$.\n\n"
            "**Resposta:** a) Demonstrado; b) $\\left(\\dfrac{3}{7},\\; \\dfrac{4}{7}\\right)$."
        ),
        "from fractions import Fraction\na, b = Fraction(3, 7), Fraction(4, 7)\nRESULT = (a + b == 1, Fraction(9, 1)/a + Fraction(16, 1)/b, (a, b))",
        "(True, Fraction(49, 1), (Fraction(3, 7), Fraction(4, 7)))",
    )

    # 06 — 2019 Geral Q23 — Nível 1 — algebra — dificil
    add_item(
        6,
        "obm:2019:Fase Única:Geral:Q23",
        "algebra",
        "Nível 1",
        "dificil",
        "fracao_continua_finita_inversao",
        "Resolução de equação em fração contínua finita por inversões sucessivas",
        "Isolar cada denominador em etapas de cima para baixo via algoritmo de Euclides.",
        "43/30 = 1 + 13/30; 30/13 = 2 + 4/13; 13/4 = 3 + 1/4 => x = 4.",
        "Igualdade envolvendo fração contínua finita de três níveis igual a 43/30.",
        "Valor exato da incógnita x obtido por desdobramento sucessivo.",
        "Conectar a resolução algébrica ao algoritmo de divisões sucessivas de Euclides.",
        "Resolução de fração contínua finita",
        (
            "Determine o número real $x$ que satisfaz a igualdade em fração contínua:\n"
            "$$1 + \\cfrac{1}{2 + \\cfrac{1}{3 + \\cfrac{1}{x}}} = \\frac{43}{30}.$$\n"
            "Registre cada inversão passo a passo."
        ),
        "Subtraia $1$ de ambos os lados para isolar a fração principal, inverta ambos os membros e repita o processo até isolar $x$.",
        (
            "Subtraindo $1$ de ambos os lados:\n"
            "$$\\cfrac{1}{2 + \\cfrac{1}{3 + \\cfrac{1}{x}}} = \\frac{43}{30} - 1 = \\frac{13}{30}.$$\n"
            "Invertendo ambos os membros:\n"
            "$$2 + \\cfrac{1}{3 + \\cfrac{1}{x}} = \\frac{30}{13} = 2 + \\frac{4}{13} \\implies \\cfrac{1}{3 + \\cfrac{1}{x}} = \\frac{4}{13}.$$\n"
            "Invertendo novamente:\n"
            "$$3 + \\frac{1}{x} = \\frac{13}{4} = 3 + \\frac{1}{4} \\implies \\frac{1}{x} = \\frac{1}{4} \\implies x = 4.$$\n\n"
            "**Resposta:** $x = 4$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\neq = 1 + 1/(2 + 1/(3 + 1/x)) - sp.Rational(43, 30)\nRESULT = int(sp.solve(eq, x)[0])",
        "4",
    )

    # 07 — 2019 Geral Q24 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        7,
        "obm:2019:Fase Única:Geral:Q24",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "legendre_zeros_fatorial_potencia12",
        "Contagem de zeros finais em 125! e maior potência de 12 que divide 30! pela fórmula de Legendre",
        "Calcular v_5(125!) para zeros finais e min(floor(v_2(30!)/2), v_3(30!)) para potências de 12.",
        "v_5(125!) = 25 + 5 + 1 = 31 zeros finais; em 30!, v_2 = 15+7+3+1 = 26 e v_3 = 10+3+1 = 14 => floor(26/2) = 13 < 14 => maior k = 13.",
        "Fatoriais 125! e 30! analisados por expoentes primos de Legendre.",
        "Quantidade de zeros consecutivos no fim de 125! e maior expoente inteiro k tal que 12^k divide 30!.",
        "Contrastando fator limitante simples (primo 5 em 10) com fator limitante quadrático (2² em 12).",
        "Zeros finais de $125!$ e expoente de $12$ em $30!$",
        (
            "Recorrendo à decomposição prima de fatoriais (identidade de Legendre):\n\n"
            "a) Determine com quantos zeros consecutivos termina a escrita decimal de $125!$.\n"
            "b) Encontre o maior inteiro $k$ tal que $12^k$ divide exatamente $30!$."
        ),
        "Em (a), cada zero final corresponde a um fator $10 = 2 \\cdot 5$ e o fator limitante é $5$. Em (b), como $12 = 2^2 \\cdot 3$, compare $\\lfloor v_2(30!)/2 \\rfloor$ com $v_3(30!)$.",
        (
            "**a)** Como $v_2(125!) > v_5(125!)$, a quantidade de fatores $10 = 2 \\cdot 5$ em $125!$ "
            "coincide com $v_5(125!)$:\n"
            "$$v_5(125!) = \\left\\lfloor \\frac{125}{5} \\right\\rfloor + \\left\\lfloor \\frac{125}{25} \\right\\rfloor + \\left\\lfloor \\frac{125}{125} \\right\\rfloor = 25 + 5 + 1 = 31.$$\n"
            "Logo, $125!$ termina com $31$ zeros.\n\n"
            "**b)** Como $12^k = 2^{2k} \\cdot 3^k$, exigimos simultaneamente $2k \\le v_2(30!)$ e $k \\le v_3(30!)$. "
            "Calculando pela fórmula de Legendre:\n"
            "$$v_2(30!) = 15 + 7 + 3 + 1 = 26 \\implies k \\le \\left\\lfloor \\frac{26}{2} \\right\\rfloor = 13,$$\n"
            "$$v_3(30!) = 10 + 3 + 1 = 14 \\implies k \\le 14.$$\n"
            "Portanto, o maior expoente possível é $k = \\min(13, 14) = 13$.\n\n"
            "**Resposta:** a) $31$ zeros; b) $k = 13$."
        ),
        "import math\nf125 = math.factorial(125)\nz = 0\nwhile f125 % 10 == 0:\n    f125 //= 10\n    z += 1\nf30 = math.factorial(30)\nk = 0\nwhile f30 % 12 == 0:\n    f30 //= 12\n    k += 1\nRESULT = (z, k)",
        "(31, 13)",
    )

    # 08 — 2019 Geral Q25 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        8,
        "obm:2019:Fase Única:Geral:Q25",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "quadrado_perfeito_completamento_fatoracao",
        "Determinação de todos os inteiros positivos n tais que n² + 5n + 13 é um quadrado perfeito",
        "Multiplicar por 4, completar quadrado e fatorar a diferença de quadrados igual a 27.",
        "4(n²+5n+13) = (2m)² => (2m - 2n - 5)(2m + 2n + 5) = 27; com n >= 1, 2n+5 >= 7 => único par (1, 27) => 2n+5 = 13 => n = 4 (m = 7).",
        "Expressão quadrática n² + 5n + 13 com n inteiro positivo.",
        "Todos os valores de n > 0 para os quais n² + 5n + 13 é quadrado de um inteiro.",
        "Mostrar unicidade da solução por fatoração finita da constante 27.",
        "Quadrado perfeito na expressão $n^2 + 5n + 13$",
        (
            "Para quais valores inteiros $n \\ge 1$ o trinômio $n^2 + 5n + 13$ assume a forma $m^2$ para "
            "algum inteiro $m$? Justifique por fatoração que não existem outras soluções além das exibidas."
        ),
        "Iguale $n^2 + 5n + 13 = m^2$ (com $m > 0$), multiplique ambos os membros por $4$ para evitar frações ao completar o quadrado em $n$, e fatore $(2m)^2 - (2n + 5)^2$.",
        (
            "Escreva $n^2 + 5n + 13 = m^2$ com $m \\in \\mathbb{Z}_{>0}$. Multiplicando por $4$ e "
            "completando o quadrado:\n"
            "$$4n^2 + 20n + 52 = 4m^2 \\implies (2n + 5)^2 + 27 = (2m)^2$$\n"
            "$$\\implies (2m - 2n - 5)(2m + 2n + 5) = 27.$$\n\n"
            "Como $n \\ge 1$ e $m > 0$, o segundo fator é positivo e estritamente maior que o primeiro; "
            "logo ambos são divisores positivos de $27$, deixando apenas dois casos:\n"
            "1. $2m - 2n - 5 = 1$ e $2m + 2n + 5 = 27$: subtraindo as equações, $2(2n + 5) = 26 \\implies 2n + 5 = 13 \\implies n = 4$ "
            "(verificação: $4^2 + 20 + 13 = 49 = 7^2$).\n"
            "2. $2m - 2n - 5 = 3$ e $2m + 2n + 5 = 9$: subtraindo, $2(2n + 5) = 6 \\implies 2n + 5 = 3 \\implies n = -1$ "
            "(descartado pois $n > 0$).\n\n"
            "**Resposta:** Apenas $n = 4$."
        ),
        "import math\nsols = [n for n in range(1, 500) if math.isqrt(n*n + 5*n + 13)**2 == n*n + 5*n + 13]\nRESULT = sols",
        "[4]",
    )

    # 09 — 2019 Nível 1 Q01 — Nível 1 — algebra — medio
    add_item(
        9,
        "obm:2019:Fase Única:Nível 1:Q01",
        "algebra",
        "Nível 1",
        "medio",
        "equacao_linear_tres_prateleiras_acervo",
        "Repartição de 145 mapas cartográficos em três gavetas com relações lineares entre quantidades",
        "Expressar todas as quantidades em função de uma única variável e resolver equação de 1º grau.",
        "A + (A + 15) + (2A - 10) = 145 => 4A + 5 = 145 => A = 35, B = 50, C = 60.",
        "145 mapas em três gavetas A, B e C: B = A + 15 e C = 2A - 10.",
        "Quantidade de mapas armazenada em cada uma das três gavetas.",
        "Exigir modelagem algébrica clara e verificação da soma total.",
        "Distribuição de mapas em três gavetas de acervo",
        (
            "Um acervo cartográfico organiza $145$ mapas históricos em três gavetas identificadas por "
            "A, B e C. A gaveta B contém $15$ mapas a mais do que a gaveta A, enquanto a gaveta C "
            "possui $10$ mapas a menos do que o dobro da quantidade guardada na gaveta A.\n\n"
            "Equacione o problema e determine quantos mapas há em cada gaveta."
        ),
        "Denote por $x$ o número de mapas na gaveta A; então a gaveta B tem $x + 15$ mapas e a gaveta C tem $2x - 10$ mapas.",
        (
            "Seja $x$ a quantidade de mapas na gaveta A. Pelas condições dadas:\n"
            "- Gaveta B: $x + 15$;\n"
            "- Gaveta C: $2x - 10$.\n\n"
            "Igualando o somatório ao total de $145$ mapas:\n"
            "$$x + (x + 15) + (2x - 10) = 145 \\implies 4x + 5 = 145 \\implies 4x = 140 \\implies x = 35.$$\n"
            "Portanto: Gaveta A = $35$, Gaveta B = $35 + 15 = 50$ e Gaveta C = $2(35) - 10 = 60$.\n"
            "Conferência: $35 + 50 + 60 = 145$.\n\n"
            "**Resposta:** A: $35$, B: $50$ e C: $60$ mapas."
        ),
        "a = (145 - 5) // 4\nRESULT = (a, a + 15, 2*a - 10)",
        "(35, 50, 60)",
    )

    # 10 — 2019 Nível 1 Q02 — Nível 1 — combinatoria — medio
    add_item(
        10,
        "obm:2019:Fase Única:Nível 1:Q02",
        "combinatoria",
        "Nível 1",
        "medio",
        "numeros_digitos_estritamente_crescentes",
        "Contagem de números de três algarismos com dígitos em ordem estritamente crescente e subconjunto par",
        "Associar cada subconjunto de 3 dígitos de {1,...,9} a um único número crescente e condicionar no último dígito par.",
        "Total = C(9,3) = 84; pares terminam em 4, 6 ou 8 => C(3,2) + C(5,2) + C(7,2) = 3 + 10 + 21 = 34.",
        "Números de três algarismos abc satisfazendo 1 <= a < b < c <= 9.",
        "Total desses números e quantos dentre eles são pares.",
        "Evidenciar a bijeção entre subconjuntos de tamanho 3 e sequências estritamente crescentes.",
        "Números de três dígitos estritamente crescentes",
        (
            "Chame de *ascendente* um natural de três casas $\\overline{abc}$ cujos algarismos crescem "
            "estritamente das centenas para as unidades ($1 \\le a < b < c \\le 9$, como $258$, excluindo "
            "$255$ e $285$).\n\n"
            "a) Justificando por combinações, calcule quantos naturais ascendentes de três casas existem.\n"
            "b) Dentre esses naturais ascendentes, quantos são divisíveis por $2$?"
        ),
        "Em (a), cada escolha de $3$ dígitos distintos em $\\{1, \\dots, 9\\}$ determina uma única ordenação crescente. Em (b), o dígito final $c$ deve ser par e maior ou igual a $4$ (pois precisa haver dois dígitos menores que $c$).",
        (
            "**a)** Como os três dígitos são distintos e o zero não pode aparecer ($a \\ge 1$), cada "
            "subconjunto de $3$ elementos escolhido em $\\{1, 2, \\dots, 9\\}$ gera exatamente um número "
            "ao ser ordenado de forma crescente:\n"
            "$$\\binom{9}{3} = \\frac{9 \\times 8 \\times 7}{6} = 84.$$\n\n"
            "**b)** Para que $\\overline{abc}$ seja par, $c$ deve ser par. Como $c > b > a \\ge 1$, "
            "$c$ não pode valer $2$, restando $c \\in \\{4, 6, 8\\}$. Fixado $c$, escolhem-se $a < b$ "
            "dentre os $c - 1$ dígitos positivos menores que $c$:\n"
            "- $c = 4$: $\\binom{3}{2} = 3$;\n"
            "- $c = 6$: $\\binom{5}{2} = 10$;\n"
            "- $c = 8$: $\\binom{7}{2} = 21$.\n"
            "Somando os três casos disjuntos: $3 + 10 + 21 = 34$.\n\n"
            "**Resposta:** a) $84$; b) $34$."
        ),
        "nums = [(a, b, c) for a in range(1, 10) for b in range(a+1, 10) for c in range(b+1, 10)]\nRESULT = (len(nums), sum(1 for _, _, c in nums if c % 2 == 0))",
        "(84, 34)",
    )

    # 11 — 2019 Nível 1 Q03 — Nível 1 — geometria — dificil (SVG)
    add_item(
        11,
        "obm:2019:Fase Única:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "dificil",
        "trapezio_retangulo_triangulo_isosceles_altura",
        "Análise métrica de um trapézio retângulo PQRS de bases 6 e 12 e altura 8 com triângulo isósceles interno QRS",
        "Usar Pitágoras para calcular QS e RS e igualar duas expressões da área de ΔQRS para achar a altura relativa a RS.",
        "QS = sqrt(6²+8²) = 10; RS = sqrt(8²+(12-6)²) = 10 => ΔQRS isósceles de área 12·8/2 = 48 => altura relativa a RS = 96/10 = 9,6; área trapézio = 72.",
        "Trapézio retângulo PQRS com PS = 6, QR = 12, PQ = 8 e ângulos retos em P e Q.",
        "Comprimentos de QS e RS (mostrando que ΔQRS é isósceles), área do trapézio e altura de ΔQRS relativa ao lado RS.",
        "Explorar dupla expressão de área para obter altura sem trigonometria.",
        "Trapézio retângulo e altura no triângulo isósceles interno",
        (
            "No trapézio retângulo $PQRS$ ilustrado, os ângulos em $P$ e $Q$ são retos, as bases paralelas "
            "medem $PS = 6\\,\\text{cm}$ e $QR = 12\\,\\text{cm}$, e o lado perpendicular mede $PQ = 8\\,\\text{cm}$.\n\n"
            "a) Calcule os comprimentos da diagonal $QS$ e do lado oblíquo $RS$, verificando que o triângulo $QRS$ é isósceles.\n"
            "b) Determine a área do trapézio $PQRS$ e a altura baixada do vértice $Q$ sobre o lado $RS$ em $\\triangle QRS$."
        ),
        "Em (a), aplique Pitágoras em $\\triangle PQS$ e no triângulo retângulo $STR$ formado pela projeção $T$ de $S$ sobre $QR$. Em (b), calcule a área de $\\triangle QRS$ usando a base $QR = 12$ e iguale a $\\frac{1}{2}\\cdot RS \\cdot h$.",
        (
            "**a)** No triângulo retângulo $PQS$ (reto em $P$), temos $PQ = 8$ e $PS = 6$, logo:\n"
            "$$QS = \\sqrt{8^2 + 6^2} = \\sqrt{64 + 36} = 10\\,\\text{cm}.$$\n"
            "Baixando a perpendicular $ST$ sobre $QR$, formamos o retângulo $PQTS$ ($ST = PQ = 8$ e $QT = PS = 6$), "
            "donde $TR = 12 - 6 = 6$. No triângulo retângulo $STR$:\n"
            "$$RS = \\sqrt{8^2 + 6^2} = 10\\,\\text{cm}.$$\n"
            "Como $QS = RS = 10\\,\\text{cm}$, o triângulo $QRS$ é isósceles de base $QR$.\n\n"
            "**b)** A área do trapézio vale $\\dfrac{(6 + 12)\\cdot 8}{2} = 72\\,\\text{cm}^2$. "
            "Já a área de $\\triangle QRS$ usando base $QR = 12$ e altura $ST = 8$ é $\\dfrac{12 \\cdot 8}{2} = 48\\,\\text{cm}^2$. "
            "Igualando à área com base $RS = 10$ e altura $h$:\n"
            "$$\\frac{10 \\cdot h}{2} = 48 \\implies h = \\frac{96}{10} = 9{,}6\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $QS = RS = 10\\,\\text{cm}$; b) área $72\\,\\text{cm}^2$ e altura $9{,}6\\,\\text{cm}$."
        ),
        "from fractions import Fraction\nimport math\nqs = math.isqrt(8**2 + 6**2)\nrs = math.isqrt(8**2 + (12-6)**2)\narea_trap = (6 + 12) * 8 // 2\narea_qrs = 12 * 8 // 2\nh_rs = Fraction(2 * area_qrs, rs)\nRESULT = (qs, rs, area_trap, h_rs)",
        "(10, 10, 72, Fraction(48, 5))",
        figure=QuestionFigure(
            url=fig_11,
            alt="Trapézio retângulo PQRS com bases 6 e 12, altura 8 e diagonal QS formando triângulo isósceles QRS",
            caption="Trapézio retângulo PQRS (PS = 6, QR = 12, PQ = 8) e projeção ST.",
        ),
        figure_archetype="trapezio_retangulo_altura_interna",
    )

    # 12 — 2019 Nível 1 Q04 — Nível 1 — combinatoria — dificil
    add_item(
        12,
        "obm:2019:Fase Única:Nível 1:Q04",
        "combinatoria",
        "Nível 1",
        "dificil",
        "triangulos_duas_retas_paralelas",
        "Contagem de triângulos com vértices escolhidos entre 5 pontos em uma reta e 4 pontos em uma reta paralela",
        "Contar ternos não colineares via soma de casos (2 em r e 1 em s, ou 1 em r e 2 em s) e conferir por contagem complementar.",
        "C(5,2)·4 + C(4,2)·5 = 40 + 30 = 70; conferência: C(9,3) - C(5,3) - C(4,3) = 84 - 10 - 4 = 70.",
        "Duas retas paralelas r e s contendo, respectivamente, 5 pontos e 4 pontos distintos.",
        "Número total de triângulos não degenerados com vértices nesses 9 pontos, por dois métodos distintos.",
        "Comparar contagem direta por casos disjuntos com contagem complementar removendo ternos colineares.",
        "Triângulos formados por pontos em duas retas paralelas",
        (
            "Sobre duas retas paralelas distintas $r$ e $s$, marcam-se $5$ pontos distintos em $r$ e "
            "$4$ pontos distintos em $s$ ($9$ pontos ao todo).\n\n"
            "a) Quantos triângulos não degenerados podem ser construídos escolhendo três desses $9$ pontos "
            "como vértices? Resolva separando os casos conforme a reta que recebe dois vértices.\n"
            "b) Confirme o resultado por contagem complementar, descontando de $\\binom{9}{3}$ os ternos colineares."
        ),
        "Para formar um triângulo não degenerado, não podemos escolher os três pontos na mesma reta; escolha $2$ em $r$ e $1$ em $s$, ou $1$ em $r$ e $2$ em $s$.",
        (
            "**a)** Um triângulo exige vértices não colineares, logo há dois casos disjuntos:\n"
            "- $2$ vértices em $r$ e $1$ em $s$: $\\binom{5}{2} \\cdot \\binom{4}{1} = 10 \\times 4 = 40$ triângulos;\n"
            "- $1$ vértice em $r$ e $2$ em $s$: $\\binom{5}{1} \\cdot \\binom{4}{2} = 5 \\times 6 = 30$ triângulos.\n"
            "Total: $40 + 30 = 70$ triângulos.\n\n"
            "**b)** Por contagem complementar, há $\\binom{9}{3} = 84$ ternos de pontos no total; "
            "descontando os $\\binom{5}{3} = 10$ ternos colineares em $r$ e os $\\binom{4}{3} = 4$ ternos "
            "colineares em $s$:\n"
            "$$84 - 10 - 4 = 70.$$\n\n"
            "**Resposta:** $70$ triângulos (confirmado por ambos os métodos)."
        ),
        "import math\ndirect = math.comb(5, 2)*4 + 5*math.comb(4, 2)\ncomp = math.comb(9, 3) - math.comb(5, 3) - math.comb(4, 3)\nassert direct == comp\nRESULT = direct",
        "70",
    )

    # 13 — 2019 Nível 1 Q05 — Nível 1 — geometria — dificil
    add_item(
        13,
        "obm:2019:Fase Única:Nível 1:Q05",
        "geometria",
        "Nível 1",
        "dificil",
        "intersecao_dois_quadrantes_quadrado",
        "Área da lente formada pela interseção de dois quartos de círculo traçados a partir de vértices opostos de um quadrado de lado 10 cm",
        "Usar inclusão-exclusão de áreas: dois quartos de círculo cobrem o quadrado inteiro mais a lente sobreposta.",
        "Área(Q1) + Área(Q2) = Área(quadrado) + Área(lente) => 2·(25π) = 100 + L => L = 50π - 100 cm².",
        "Quadrado de lado 10 cm e dois setores circulares de 90° e raio 10 cm centrados em vértices opostos.",
        "Área exata da região lenticular comum aos dois setores e área das duas regiões externas complementares.",
        "Empregar princípio aditivo de sobreposição sem integrações ou segmentos trigonométricos separados.",
        "Área da lente de dois quadrantes em um quadrado",
        (
            "Em uma placa quadrada de aresta $10\\,\\text{cm}$, traçam-se dois setores circulares de $90^\\circ$ "
            "com raio igual à aresta da placa, centrados em vértices opostos. A sobreposição desses setores "
            "delimita uma lente central em formato de folha.\n\n"
            "a) Empregando sobreposição aditiva, calcule a área exata da lente central.\n"
            "b) Obtenha a área combinada dos dois cantos da placa externos à lente."
        ),
        "Observe que, ao somar as áreas dos dois quartos de círculo, todo o quadrado é coberto uma vez, enquanto a região da folha é coberta duas vezes.",
        (
            "**a)** Cada quarto de círculo de raio $10\\,\\text{cm}$ tem área $\\dfrac{\\pi \\cdot 10^2}{4} = 25\\pi\\,\\text{cm}^2$. "
            "A união dos dois quartos de círculo preenche todo o quadrado de área $10^2 = 100\\,\\text{cm}^2$, "
            "enquanto a interseção (a folha de área $L$) é contada duas vezes na soma das áreas dos setores:\n"
            "$$25\\pi + 25\\pi = 100 + L \\implies L = 50\\pi - 100\\,\\text{cm}^2.$$\n\n"
            "**b)** As duas regiões externas à folha completam o quadrado, logo sua área combinada vale:\n"
            "$$100 - L = 100 - (50\\pi - 100) = 200 - 50\\pi\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $(50\\pi - 100)\\,\\text{cm}^2$; b) $(200 - 50\\pi)\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nL = 2 * (sp.pi * 100 / 4) - 100\next_area = 100 - L\nRESULT = (str(sp.simplify(L)), str(sp.simplify(ext_area)))",
        "('-100 + 50*pi', '200 - 50*pi')",
    )

    # 14 — 2019 Nível 2 Q01 — Nível 2 — teoria-dos-numeros — medio
    add_item(
        14,
        "obm:2019:Fase Única:Nível 2:Q01",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "fermat_congruencia_soma_potencias_mod7",
        "Cálculo do resto de 3⁵⁰ + 5⁵⁰ na divisão por 7 via Pequeno Teorema de Fermat",
        "Reduzir o expoente 50 módulo 6 = 7 - 1 usando a⁶ ≡ 1 (mod 7) para bases coprimas com 7.",
        "50 = 6·8 + 2 => 3⁵⁰ ≡ 3² = 9 ≡ 2 (mod 7) e 5⁵⁰ ≡ 5² = 25 ≡ 4 (mod 7) => soma ≡ 6 (mod 7).",
        "Soma de potências 3⁵⁰ + 5⁵⁰ analisada módulo 7.",
        "Resto da divisão de 3⁵⁰ + 5⁵⁰ por 7 e decisão se 3⁵⁰ + 5⁵⁰ + 1 é múltiplo de 7.",
        "Aplicar diretamente o ciclo multiplicativo de comprimento 6 módulo 7.",
        "Redução modular da soma $3^{50} + 5^{50}$ por Fermat",
        (
            "Empregando congruências multiplicativas em $\\mathbb{Z}/7\\mathbb{Z}$ (ciclo de comprimento $6$):\n\n"
            "a) Encontre o resíduo canônico da soma $3^{50} + 5^{50}$ módulo $7$.\n"
            "b) Verifique se $7$ divide exatamente o inteiro $3^{50} + 5^{50} + 1$."
        ),
        "Como $7$ é primo e não divide $3$ nem $5$, temos $3^6 \\equiv 1$ e $5^6 \\equiv 1 \\pmod 7$; divida o expoente $50$ por $6$ para encontrar o resto.",
        (
            "**a)** Como $7$ é primo e $\\operatorname{mdc}(3, 7) = \\operatorname{mdc}(5, 7) = 1$, o Pequeno "
            "Teorema de Fermat garante $3^6 \\equiv 1 \\pmod 7$ e $5^6 \\equiv 1 \\pmod 7$. "
            "Escrevendo $50 = 6 \\cdot 8 + 2$:\n"
            "$$3^{50} = (3^6)^8 \\cdot 3^2 \\equiv 1^8 \\cdot 9 \\equiv 2 \\pmod 7,$$\n"
            "$$5^{50} = (5^6)^8 \\cdot 5^2 \\equiv 1^8 \\cdot 25 \\equiv 4 \\pmod 7.$$\n"
            "Somando as duas congruências:\n"
            "$$3^{50} + 5^{50} \\equiv 2 + 4 = 6 \\pmod 7.$$\n\n"
            "**b)** Somando $1$, resulta $3^{50} + 5^{50} + 1 \\equiv 6 + 1 = 7 \\equiv 0 \\pmod 7$; "
            "portanto, **sim**, é divisível por $7$.\n\n"
            "**Resposta:** a) Resto $6$; b) Sim, é divisível por $7$."
        ),
        "r = (pow(3, 50, 7) + pow(5, 50, 7)) % 7\nRESULT = (r, (r + 1) % 7 == 0)",
        "(6, True)",
    )

    # 15 — 2019 Nível 2 Q02 — Nível 2 — teoria-dos-numeros — medio
    add_item(
        15,
        "obm:2019:Fase Única:Nível 2:Q02",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "algoritmo_euclides_bezout_252_198",
        "Algoritmo de Euclides e Identidade de Bézout para o par (252, 198)",
        "Executar divisões euclidianas sucessivas e retrosubstituir os restos para isolar mdc(252, 198).",
        "252 = 1·198 + 54; 198 = 3·54 + 36; 54 = 1·36 + 18; 36 = 2·18 => mdc = 18; retrosubstituição: 18 = 4·252 - 5·198.",
        "Par de inteiros positivos (252, 198).",
        "Valor de mdc(252, 198) pelo algoritmo de Euclides e um par inteiro (x, y) tal que 252x + 198y = 18.",
        "Exigir o algoritmo de Euclides estendido com conferência aritmética final.",
        "Algoritmo de Euclides estendido e Identidade de Bézout",
        (
            "Considere os números inteiros $252$ e $198$.\n\n"
            "a) Aplicando o algoritmo de divisões sucessivas de Euclides, obtenha $d = \\operatorname{mdc}(252, 198)$.\n"
            "b) Retrosubstituindo os restos obtidos em (a), exiba um par de inteiros $(x, y)$ que satisfaz "
            "a identidade de Bézout $252x + 198y = d$."
        ),
        "Escreva cada resto como combinação dos dois termos anteriores e substitua de baixo para cima até expressar $18$ em termos de $252$ e $198$.",
        (
            "**a)** Executando o algoritmo de Euclides:\n"
            "$$252 = 1 \\cdot 198 + 54$$\n"
            "$$198 = 3 \\cdot 54 + 36$$\n"
            "$$54 = 1 \\cdot 36 + 18$$\n"
            "$$36 = 2 \\cdot 18 + 0.$$\n"
            "O último resto não nulo é $d = \\operatorname{mdc}(252, 198) = 18$.\n\n"
            "**b)** Retrosubstituindo de baixo para cima:\n"
            "$$18 = 54 - 36 = 54 - (198 - 3 \\cdot 54) = 4 \\cdot 54 - 198$$\n"
            "$$= 4(252 - 198) - 198 = 4 \\cdot 252 - 5 \\cdot 198.$$\n"
            "Conferência: $4 \\cdot 252 - 5 \\cdot 198 = 1008 - 990 = 18$.\n\n"
            "**Resposta:** a) $d = 18$; b) $(x, y) = (4, -5)$."
        ),
        "import math\nd = math.gcd(252, 198)\nassert 252*4 + 198*(-5) == d\nRESULT = (d, (4, -5))",
        "(18, (4, -5))",
    )

    # 16 — 2019 Nível 2 Q03 — Nível 2 — geometria — dificil
    add_item(
        16,
        "obm:2019:Fase Única:Nível 2:Q03",
        "geometria",
        "Nível 2",
        "dificil",
        "octogono_regular_cortes_quadrado",
        "Construção de um octógono regular por cortes triangulares nos quatro cantos de um quadrado de lado 4 + 2√2",
        "Impor igualdade entre o segmento restante e a hipotenusa do corte isósceles para achar o cateto c e a área final.",
        "2c + c√2 = 4 + 2√2 => c = 2 cm; lado do octógono = 2√2 cm; área = (4 + 2√2)² - 4·(2²/2) = 16 + 16√2 cm².",
        "Quadrado de lado L = 4 + 2√2 cm do qual se removem quatro triângulos retângulos isósceles congruentes nos cantos.",
        "Cateto c de cada triângulo removido para formar um octógono regular e área exata desse octógono.",
        "Conectar simetria octogonal à subtração de quatro cantos isósceles idênticos.",
        "Octógono regular obtido por cortes em um quadrado",
        (
            "De uma placa quadrada de aresta $L = 4 + 2\\sqrt{2}\\,\\text{cm}$, recortam-se nos quatro "
            "vértices quatro cantos triangulares retângulos cujos catetos medem $c$, "
            "restando um octógono regular.\n\n"
            "a) Escrevendo a condição de igualdade entre as arestas do octógono, calcule o cateto $c$ "
            "e o lado do octógono formado.\n"
            "b) Determine a área exata desse octógono regular."
        ),
        "A hipotenusa de cada canto removido mede $c\\sqrt{2}$, enquanto o trecho que resta em cada lado do quadrado mede $L - 2c$; iguale ambos.",
        (
            "**a)** Em cada lado do quadrado original restam $L - 2c$, enquanto cada canto cortado cria "
            "uma aresta oblíqua igual à hipotenusa $c\\sqrt{2}$. Para que o octógono seja regular:\n"
            "$$L - 2c = c\\sqrt{2} \\implies c(2 + \\sqrt{2}) = 4 + 2\\sqrt{2} = 2(2 + \\sqrt{2}) \\implies c = 2\\,\\text{cm}.$$\n"
            "Portanto, cada aresta do octógono mede $c\\sqrt{2} = 2\\sqrt{2}\\,\\text{cm}$.\n\n"
            "**b)** Subtraindo dos $(4 + 2\\sqrt{2})^2 = 16 + 16\\sqrt{2} + 8 = 24 + 16\\sqrt{2}\\,\\text{cm}^2$ "
            "a área dos quatro triângulos retângulos de catetos $2\\,\\text{cm}$ ($4 \\times \\frac{2 \\cdot 2}{2} = 8\\,\\text{cm}^2$):\n"
            "$$\\text{Área} = (24 + 16\\sqrt{2}) - 8 = 16 + 16\\sqrt{2}\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $c = 2\\,\\text{cm}$ e aresta $2\\sqrt{2}\\,\\text{cm}$; b) $(16 + 16\\sqrt{2})\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nL = 4 + 2*sp.sqrt(2)\nc = sp.simplify(L / (2 + sp.sqrt(2)))\narea = sp.expand(L**2 - 4*(c**2 / 2))\nRESULT = (int(c), str(area))",
        "(2, '16 + 16*sqrt(2)')",
    )

    # 17 — 2019 Nível 2 Q04 — Nível 2 — geometria — dificil
    add_item(
        17,
        "obm:2019:Fase Única:Nível 2:Q04",
        "geometria",
        "Nível 2",
        "dificil",
        "bissetriz_interna_comprimento_segmentos",
        "Divisão do lado oposto pela bissetriz interna e cálculo de seu comprimento exato em ΔUVW",
        "Aplicar o Teorema da Bissetriz Interna e a fórmula métrica da bissetriz l² = bc - mn.",
        "VZ / ZW = 9 / 15 = 3 / 5 e VZ + ZW = 16 => VZ = 6, ZW = 10; UZ² = 9·15 - 6·10 = 135 - 60 = 75 => UZ = 5√3.",
        "Triângulo UVW com UV = 9, UW = 15 e VW = 16; bissetriz interna UZ encontrando VW em Z.",
        "Comprimentos dos segmentos VZ e ZW e medida exata da bissetriz UZ.",
        "Combinar proporção da bissetriz interna com a fórmula métrica UZ² = UV·UW - VZ·ZW.",
        "Teorema da bissetriz interna e comprimento da ceviana",
        (
            "No triângulo $UVW$, os lados medem $UV = 9$, $UW = 15$ e $VW = 16$. A bissetriz interna "
            "traçada do vértice $U$ encontra o lado $VW$ no ponto $Z$.\n\n"
            "a) Determine os comprimentos dos segmentos $VZ$ e $ZW$.\n"
            "b) Aplicando a relação métrica da bissetriz interna $UZ^2 = UV \\cdot UW - VZ \\cdot ZW$ "
            "(ou o Teorema de Stewart), calcule o comprimento exato do segmento $UZ$."
        ),
        "Pelo Teorema da Bissetriz Interna, $\\dfrac{VZ}{ZW} = \\dfrac{UV}{UW} = \\dfrac{9}{15} = \\dfrac{3}{5}$, com $VZ + ZW = 16$.",
        (
            "**a)** Pelo Teorema da Bissetriz Interna:\n"
            "$$\\frac{VZ}{ZW} = \\frac{UV}{UW} = \\frac{9}{15} = \\frac{3}{5}.$$\n"
            "Escrevendo $VZ = 3k$ e $ZW = 5k$, temos $3k + 5k = 16 \\implies 8k = 16 \\implies k = 2$. "
            "Portanto, $VZ = 6$ e $ZW = 10$.\n\n"
            "**b)** Aplicando a relação métrica da bissetriz interna:\n"
            "$$UZ^2 = UV \\cdot UW - VZ \\cdot ZW = 9 \\cdot 15 - 6 \\cdot 10 = 135 - 60 = 75 \\implies UZ = \\sqrt{75} = 5\\sqrt{3}.$$\n\n"
            "**Resposta:** a) $VZ = 6$ e $ZW = 10$; b) $UZ = 5\\sqrt{3}$."
        ),
        "import sympy as sp\nvz, zw = 6, 10\nassert vz * 15 == zw * 9 and vz + zw == 16\nuz = sp.sqrt(9*15 - vz*zw)\nRESULT = (vz, zw, str(uz))",
        "(6, 10, '5*sqrt(3)')",
    )

    # 18 — 2019 Nível 2 Q05 — Nível 2 — geometria — dificil (SVG)
    add_item(
        18,
        "obm:2019:Fase Única:Nível 2:Q05",
        "geometria",
        "Nível 2",
        "dificil",
        "cordas_perpendiculares_lema_arquimedes",
        "Cálculo do raio e da distância ao centro a partir de duas cordas perpendiculares que se cortam em H",
        "Projetar o centro O sobre ambas as cordas (pontos médios) e aplicar Pitágoras para achar OH e R.",
        "Meias-cordas valem 7 e 5; distâncias de H aos pontos médios valem |7-2|=5 e |5-4|=1 => OH = sqrt(5²+1²) = sqrt(26) e R = sqrt(7²+1²) = 5√2.",
        "Duas cordas perpendiculares MN e KL cortando-se em H com MH = 2, HN = 12, KH = 4 e HL = 6.",
        "Verificação da potência de ponto, distância OH entre centro e interseção, e raio R da circunferência.",
        "Derivar geometricamente o lema de Arquimedes 4R² = MH² + HN² + KH² + HL² via projeções ortogonais.",
        "Cordas perpendiculares e raio pelo lema de Arquimedes",
        (
            "Na figura, duas cordas perpendiculares $MN$ e $KL$ de uma circunferência centrada em $O$ "
            "cruzam-se no ponto interno $H$, determinando os segmentos $MH = 2$, $HN = 12$, $KH = 4$ e $HL = 6$.\n\n"
            "a) Projetando $O$ perpendicularmente sobre $MN$ e $KL$, encontre a distância $OH$.\n"
            "b) Obtenha o raio exato $R$ dessa circunferência (e confira o resultado pela identidade "
            "de Arquimedes $4R^2 = MH^2 + HN^2 + KH^2 + HL^2$)."
        ),
        "As projeções ortogonais de $O$ sobre $MN$ e $KL$ coincidem com os pontos médios $P$ e $Q$ dessas cordas, formando um retângulo $OPHQ$ cujos lados medem $|PM - HM|$ e $|QK - HK|$.",
        (
            "**a)** Sejam $P$ o ponto médio de $MN$ ($MN = 2 + 12 = 14 \\implies PM = 7$) e $Q$ o ponto "
            "médio de $KL$ ($KL = 4 + 6 = 10 \\implies QK = 5$). Como $OP \\perp MN$, $OQ \\perp KL$ e "
            "$MN \\perp KL$, o quadrilátero $OPHQ$ é um retângulo de lados:\n"
            "- $PH = PM - MH = 7 - 2 = 5$;\n"
            "- $QH = QK - KH = 5 - 4 = 1$.\n"
            "Logo, a distância $OH$ (diagonal do retângulo) vale:\n"
            "$$OH = \\sqrt{PH^2 + QH^2} = \\sqrt{5^2 + 1^2} = \\sqrt{26}.$$\n\n"
            "**b)** No triângulo retângulo $OPN$, temos $PN = 7$ e $OP = QH = 1$, portanto:\n"
            "$$R = ON = \\sqrt{7^2 + 1^2} = \\sqrt{50} = 5\\sqrt{2}.$$\n"
            "Conferência pela identidade de Arquimedes: $2^2 + 12^2 + 4^2 + 6^2 = 4 + 144 + 16 + 36 = 200 = 4(50) = 4R^2$.\n\n"
            "**Resposta:** a) $OH = \\sqrt{26}$; b) $R = 5\\sqrt{2}$."
        ),
        "import sympy as sp\nassert 2 * 12 == 4 * 6\noh = sp.sqrt(((2+12)//2 - 2)**2 + ((4+6)//2 - 4)**2)\nR = sp.sqrt(((2+12)//2)**2 + ((4+6)//2 - 4)**2)\nassert 4*R**2 == 2**2 + 12**2 + 4**2 + 6**2\nRESULT = (str(oh), str(R))",
        "('sqrt(26)', '5*sqrt(2)')",
        figure=QuestionFigure(
            url=fig_18,
            alt="Circunferência de centro O com cordas perpendiculares MN e KL cruzando-se em H",
            caption="Cordas perpendiculares MN (2 e 12) e KL (4 e 6) com interseção interna H.",
        ),
        figure_archetype="cordas_perpendiculares_circunferencia",
    )

    # 19 — 2019 Nível 2 Q06 — Nível 2 — geometria — dificil
    add_item(
        19,
        "obm:2019:Fase Única:Nível 2:Q06",
        "geometria",
        "Nível 2",
        "dificil",
        "tetraedro_regular_altura_volume",
        "Dedução da altura e do volume de um tetraedro regular de aresta 6 cm",
        "Localizar o baricentro da base equilátera (distância ao vértice = a√3/3) e aplicar Pitágoras espacial.",
        "Base equilátera a = 6 => distância do baricentro ao vértice = 2√3 => h = sqrt(6² - (2√3)²) = sqrt(24) = 2√6; V = (1/3)(9√3)(2√6) = 18√2 cm³.",
        "Tetraedro regular cujas seis arestas medem 6 cm cada.",
        "Altura h do tetraedro e volume exato V em função de √2.",
        "Exigir construção geométrica completa a partir do baricentro da face de apoio.",
        "Altura e volume de um tetraedro regular de aresta 6 cm",
        (
            "Um tetraedro regular tem todas as seis arestas medindo $6\\,\\text{cm}$.\n\n"
            "a) Projetando o ápice sobre o baricentro da face triangular de apoio, deduza a altura "
            "exata $h$ desse sólido.\n"
            "b) Calcule o volume exato $V$ do tetraedro regular."
        ),
        "Na face equilátera de aresta $6$, a mediana mede $3\\sqrt{3}$ e o baricentro divide a mediana na razão $2:1$, ficando a distância $2\\sqrt{3}$ de cada vértice da base.",
        (
            "**a)** Cada face é um triângulo equilátero de lado $a = 6\\,\\text{cm}$, cuja altura mede "
            "$m = \\dfrac{6\\sqrt{3}}{2} = 3\\sqrt{3}\\,\\text{cm}$. Por simetria, a projeção ortogonal do ápice "
            "cai no baricentro $G$ da base, cuja distância a qualquer vértice da base vale "
            "$\\dfrac{2}{3}m = 2\\sqrt{3}\\,\\text{cm}$. Pelo Teorema de Pitágoras:\n"
            "$$h = \\sqrt{6^2 - (2\\sqrt{3})^2} = \\sqrt{36 - 12} = \\sqrt{24} = 2\\sqrt{6}\\,\\text{cm}.$$\n\n"
            "**b)** A área da base equilátera vale $A_b = \\dfrac{6^2\\sqrt{3}}{4} = 9\\sqrt{3}\\,\\text{cm}^2$. "
            "Logo, o volume do tetraedro é:\n"
            "$$V = \\frac{1}{3} A_b \\cdot h = \\frac{1}{3} \\cdot 9\\sqrt{3} \\cdot 2\\sqrt{6} = 6\\sqrt{18} = 18\\sqrt{2}\\,\\text{cm}^3.$$\n\n"
            "**Resposta:** a) $h = 2\\sqrt{6}\\,\\text{cm}$; b) $V = 18\\sqrt{2}\\,\\text{cm}^3$."
        ),
        "import sympy as sp\na = 6\nh = sp.sqrt(a**2 - (a*sp.sqrt(3)/3)**2)\nV = sp.Rational(1, 3) * (a**2 * sp.sqrt(3) / 4) * h\nRESULT = (str(sp.simplify(h)), str(sp.simplify(V)))",
        "('2*sqrt(6)', '18*sqrt(2)')",
    )

    # 20 — 2019 Nível 3 Q01 — Nível 3 — algebra — medio
    add_item(
        20,
        "obm:2019:Fase Única:Nível 3:Q01",
        "algebra",
        "Nível 3",
        "medio",
        "identidade_cubica_soma_nula",
        "Identidade condicional a³ + b³ + c³ = 3abc para reais não nulos com a + b + c = 0 e soma racional associada",
        "Substituir c = -(a + b) na expansão de c³ e dividir a identidade por abc.",
        "c = -(a+b) => c³ = -a³ - 3a²b - 3ab² - b³ => a³+b³+c³ = -3ab(a+b) = 3abc; dividindo por abc dá a²/(bc) + b²/(ca) + c²/(ab) = 3.",
        "Três números reais não nulos a, b, c satisfazendo a + b + c = 0.",
        "Demonstração de a³ + b³ + c³ = 3abc e valor constante da soma racional a²/(bc) + b²/(ca) + c²/(ab).",
        "Evitar atribuição de casos particulares, derivando a invariância algébrica geral.",
        "Identidade cúbica condicional com soma nula",
        (
            "Dados reais não nulos $a, b, c$ submetidos à condição $a + b + c = 0$:\n\n"
            "a) Substituindo $c = -(a + b)$ (ou usando fatoração cúbica), prove que $a^3 + b^3 + c^3 = 3abc$.\n"
            "b) Deduzindo do item anterior, calcule o valor numérico constante da expressão:\n"
            "$$\\frac{a^2}{bc} + \\frac{b^2}{ca} + \\frac{c^2}{ab}.$$"
        ),
        "Em (a), expanda $(a + b)^3 = a^3 + b^3 + 3ab(a + b)$ e troque $a + b$ por $-c$. Em (b), reduza as três frações ao denominador comum $abc$.",
        (
            "**a)** Como $a + b = -c$, elevando ambos os membros ao cubo:\n"
            "$$(a + b)^3 = (-c)^3 \\implies a^3 + b^3 + 3ab(a + b) = -c^3.$$\n"
            "Substituindo novamente $a + b = -c$ no termo central:\n"
            "$$a^3 + b^3 - 3abc = -c^3 \\implies a^3 + b^3 + c^3 = 3abc.$$\n\n"
            "**b)** Reduzindo ao denominador comum $abc \\ne 0$ e aplicando o item (a):\n"
            "$$\\frac{a^2}{bc} + \\frac{b^2}{ca} + \\frac{c^2}{ab} = \\frac{a^3 + b^3 + c^3}{abc} = \\frac{3abc}{abc} = 3.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $3$."
        ),
        "import sympy as sp\na, b = sp.symbols('a b', nonzero=True)\nc = -(a + b)\nexpr = sp.simplify(a**2/(b*c) + b**2/(c*a) + c**2/(a*b))\nRESULT = int(expr)",
        "3",
    )

    # 21 — 2019 Nível 3 Q02 — Nível 3 — algebra — medio
    add_item(
        21,
        "obm:2019:Fase Única:Nível 3:Q02",
        "algebra",
        "Nível 3",
        "medio",
        "raiz_cubica_unidade_identidades_ciclicas",
        "Simplificação de expressões algébricas envolvendo a raiz cúbica não real da unidade ω",
        "Explorar ω³ = 1 e 1 + ω + ω² = 0 para reduzir potências sem usar forma cartesiana.",
        "1 + ω² = -ω => (1 + ω²)⁶ = (-ω)⁶ = ω⁶ = 1; 1 - ω + ω² = -2ω => (1 - ω + ω²)³ = (-2ω)³ = -8.",
        "Raiz cúbica não real da unidade ω satisfazendo ω³ = 1 e ω ≠ 1.",
        "Prova de 1 + ω + ω² = 0 e valores numéricos de (1 + ω²)⁶ e (1 - ω + ω²)³.",
        "Usar fatoração ciclotômica ω³ - 1 = (ω - 1)(ω² + ω + 1) para evitar cálculos trigonométricos.",
        "Raiz cúbica da unidade e simplificação ciclotômica",
        (
            "Seja $\\omega \\in \\mathbb{C}$ uma raiz cúbica não real da unidade, isto é, $\\omega^3 = 1$ "
            "com $\\omega \\ne 1$.\n\n"
            "a) Fatorando $\\omega^3 - 1 = 0$, prove que $1 + \\omega + \\omega^2 = 0$.\n"
            "b) Sem converter $\\omega$ para a forma cartesiana $a + bi$, calcule os valores exatos de "
            "$(1 + \\omega^2)^6$ e $(1 - \\omega + \\omega^2)^3$."
        ),
        "Em (a), escreva $\\omega^3 - 1 = (\\omega - 1)(\\omega^2 + \\omega + 1)$ e cancele $\\omega - 1 \\ne 0$. Em (b), substitua $1 + \\omega^2 = -\\omega$ dentro de ambos os parênteses.",
        (
            "**a)** Como $\\omega^3 - 1 = (\\omega - 1)(\\omega^2 + \\omega + 1) = 0$ e $\\omega \\ne 1$, "
            "segue necessariamente que $1 + \\omega + \\omega^2 = 0$.\n\n"
            "**b)** Da identidade do item (a), temos $1 + \\omega^2 = -\\omega$. Logo:\n"
            "- $(1 + \\omega^2)^6 = (-\\omega)^6 = \\omega^6 = (\\omega^3)^2 = 1^2 = 1$;\n"
            "- $1 - \\omega + \\omega^2 = (1 + \\omega^2) - \\omega = -2\\omega$, portanto "
            "$(1 - \\omega + \\omega^2)^3 = (-2\\omega)^3 = -8\\omega^3 = -8 \\cdot 1 = -8$.\n\n"
            "**Resposta:** a) Demonstrado; b) $1$ e $-8$."
        ),
        "import sympy as sp\nw = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2\nRESULT = (int(sp.expand((1 + w**2)**6)), int(sp.expand((1 - w + w**2)**3)))",
        "(1, -8)",
    )

    # 22 — 2019 Nível 3 Q03 — Nível 3 — algebra — dificil
    add_item(
        22,
        "obm:2019:Fase Única:Nível 3:Q03",
        "algebra",
        "Nível 3",
        "dificil",
        "recorrencia_linear_segunda_ordem",
        "Solução fechada da recorrência linear homogênea a_{n+2} = 5a_{n+1} - 6a_n com a_0 = 2, a_1 = 5",
        "Resolver a equação característica r² - 5r + 6 = 0 e ajustar constantes iniciais.",
        "Raízes características r = 2 e r = 3 => a_n = A·2^n + B·3^n; a_0 = 2, a_1 = 5 => A = 1, B = 1 => a_n = 2^n + 3^n; a_6 = 64 + 729 = 793.",
        "Sequência definida por a_0 = 2, a_1 = 5 e a_{n+2} = 5a_{n+1} - 6a_n para n >= 0.",
        "Fórmula fechada de a_n em função de n e valor exato de a_6.",
        "Exigir derivação via equação característica e conferência em a_2 e a_6.",
        "Fórmula fechada de recorrência linear de segunda ordem",
        (
            "Uma sequência numérica $(a_n)_{n \\ge 0}$ satisfaz as condições iniciais $a_0 = 2$, $a_1 = 5$ "
            "e a recorrência linear $a_{n+2} = 5a_{n+1} - 6a_n$ para todo $n \\ge 0$.\n\n"
            "a) Resolva a equação característica associada para obter uma fórmula fechada para $a_n$.\n"
            "b) Utilize essa fórmula para avaliar $a_6$."
        ),
        "Busque soluções da forma $a_n = r^n$ na recorrência para obter $r^2 - 5r + 6 = 0$; combine linearmente as duas potências e use $a_0 = 2$ e $a_1 = 5$.",
        (
            "**a)** A equação característica associada é $r^2 - 5r + 6 = 0 \\iff (r - 2)(r - 3) = 0$, "
            "cujas raízes são $r_1 = 2$ e $r_2 = 3$. Logo, a solução geral tem a forma $a_n = A \\cdot 2^n + B \\cdot 3^n$.\n"
            "Impondo as condições iniciais:\n"
            "$$\\begin{cases} A + B = 2 \\\\ 2A + 3B = 5 \\end{cases} \\implies A = 1,\\; B = 1.$$\n"
            "Portanto, $a_n = 2^n + 3^n$ para todo $n \\ge 0$.\n\n"
            "**b)** Para $n = 6$:\n"
            "$$a_6 = 2^6 + 3^6 = 64 + 729 = 793.$$\n\n"
            "**Resposta:** a) $a_n = 2^n + 3^n$; b) $a_6 = 793$."
        ),
        "a = [2, 5]\nfor _ in range(5):\n    a.append(5*a[-1] - 6*a[-2])\nassert all(a[n] == 2**n + 3**n for n in range(7))\nRESULT = a[6]",
        "793",
    )

    # 23 — 2019 Nível 3 Q04 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        23,
        "obm:2019:Fase Única:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "numero_frobenius_selos_7_11",
        "Problema de Frobenius para combinações não negativas de selos de 7 e 11 unidades",
        "Provar impossibilidade de 59 e construir 7 inteiros consecutivos a partir de 60 para indução em passos de 7.",
        "Frobenius(7,11) = 7·11 - 7 - 11 = 59; 60..66 representáveis => todo N >= 60 é representável somando múltiplos de 7.",
        "Selos postais disponíveis apenas nos valores 7 e 11 em quantidade ilimitada.",
        "Prova de que 59 não pode ser formado e demonstração construtiva de que todo inteiro N >= 60 pode ser formado.",
        "Exigir demonstração completa por indução de passo 7 em vez de apenas citar a fórmula ab - a - b.",
        "Número de Frobenius para selos de 7 e 11 unidades",
        (
            "Um posto postal dispõe apenas de selos de $7$ créditos e de $11$ créditos, em estoque ilimitado, "
            "para compor quantias inteiras da forma $7x + 11y$ com inteiros não negativos $x$ e $y$.\n\n"
            "a) Prove que a quantia $59$ **não** pode ser composta.\n"
            "b) Exibindo explicitamente combinações para os sete valores consecutivos de $60$ a $66$, "
            "justifique por indução de passo $7$ que qualquer quantia inteira a partir de $60$ admite composição."
        ),
        "Em (a), teste $y \\in \\{0, 1, 2, 3, 4, 5\\}$ verificando que $59 - 11y$ nunca é múltiplo de $7$. Em (b), após construir $60, 61, \\dots, 66$, basta adicionar selos de $7$ créditos repetidamente.",
        (
            "**a)** Se $7x + 11y = 59$ com $x, y \\ge 0$, então $0 \\le y \\le 5$. Testando os seis valores "
            "possíveis de $59 - 11y$: $59, 48, 37, 26, 15, 4$ — nenhum deles é divisível por $7$. "
            "Logo, $59$ é irrepresentável.\n\n"
            "**b)** Construindo explicitamente os sete inteiros consecutivos a partir de $60$:\n"
            "- $60 = 7(7) + 11(1)$;\n"
            "- $61 = 7(4) + 11(3)$;\n"
            "- $62 = 7(1) + 11(5)$;\n"
            "- $63 = 7(9) + 11(0)$;\n"
            "- $64 = 7(6) + 11(2)$;\n"
            "- $65 = 7(3) + 11(4)$;\n"
            "- $66 = 7(0) + 11(6)$.\n\n"
            "Dado qualquer inteiro $N \\ge 60$, existe um único $r \\in \\{60, 61, 62, 63, 64, 65, 66\\}$ "
            "com $N \\equiv r \\pmod 7$ e $N - r = 7q$ ($q \\ge 0$). Somando $q$ selos de $7$ à representação "
            "de $r$, obtemos $N$.\n\n"
            "**Resposta:** a) e b) Demonstrados (maior valor impossível: $59$)."
        ),
        "rep = {7*x + 11*y for x in range(30) for y in range(20)}\nRESULT = (59 not in rep, all(n in rep for n in range(60, 150)))",
        "(True, True)",
    )

    # 24 — 2019 Nível 3 Q05 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        24,
        "obm:2019:Fase Única:Nível 3:Q05",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "mdc_numeros_mersenne_euclides",
        "Cálculo de mdc(2¹⁸ - 1, 2¹² - 1) pela redução euclidiana de expoentes em números de Mersenne",
        "Aplicar a identidade 2^a - 1 = 2^{a-b}(2^b - 1) + (2^{a-b} - 1) para reduzir o MDC ao dos expoentes.",
        "2¹⁸ - 1 = 2⁶(2¹² - 1) + (2⁶ - 1) => mdc(2¹⁸ - 1, 2¹² - 1) = mdc(2¹² - 1, 2⁶ - 1) = 2⁶ - 1 = 63.",
        "Números de Mersenne da forma 2^k - 1 para expoentes a = 18 e b = 12.",
        "Prova da identidade de redução mdc(2^a - 1, 2^b - 1) = mdc(2^{a-b} - 1, 2^b - 1) e cálculo exato de mdc(2¹⁸ - 1, 2¹² - 1).",
        "Evitar fatoração completa de 262143 reduzindo diretamente o MDC sobre os expoentes.",
        "Redução euclidiana em potências $2^k - 1$",
        (
            "a) Para inteiros $a > b \\ge 1$, estabeleça a decomposição "
            "$2^a - 1 = 2^{a - b}(2^b - 1) + (2^{a - b} - 1)$ e justifique a invariância "
            "$\\operatorname{mdc}(2^a - 1,\\; 2^b - 1) = \\operatorname{mdc}(2^{a - b} - 1,\\; 2^b - 1)$.\n"
            "b) Iterando essa redução sobre os expoentes (sem fatorar em primos), avalie "
            "$\\operatorname{mdc}(2^{18} - 1,\\; 2^{12} - 1)$."
        ),
        "Em (a), expanda o lado direito e use $\\operatorname{mdc}(A, B) = \\operatorname{mdc}(A - qB, B)$. Em (b), aplique a redução duas vezes: $(18, 12) \\to (6, 12) \\to (6, 6)$.",
        (
            "**a)** Expandindo o membro direito:\n"
            "$$2^{a - b}(2^b - 1) + (2^{a - b} - 1) = 2^a - 2^{a - b} + 2^{a - b} - 1 = 2^a - 1.$$\n"
            "Como qualquer divisor comum de $2^a - 1$ e $2^b - 1$ divide também a diferença "
            "$(2^a - 1) - 2^{a - b}(2^b - 1) = 2^{a - b} - 1$ (e reciprocamente), segue:\n"
            "$$\\operatorname{mdc}(2^a - 1,\\; 2^b - 1) = \\operatorname{mdc}(2^{a - b} - 1,\\; 2^b - 1).$$\n\n"
            "**b)** Aplicando a redução repetidamente aos expoentes $(18, 12)$:\n"
            "$$\\operatorname{mdc}(2^{18} - 1,\\; 2^{12} - 1) = \\operatorname{mdc}(2^6 - 1,\\; 2^{12} - 1) = \\operatorname{mdc}(2^6 - 1,\\; 2^6 - 1) = 2^6 - 1 = 63.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $63$."
        ),
        "import math\nRESULT = math.gcd(2**18 - 1, 2**12 - 1)",
        "63",
    )

    # 25 — 2019 Nível 3 Q06 — Nível 3 — geometria — dificil
    add_item(
        25,
        "obm:2019:Fase Única:Nível 3:Q06",
        "geometria",
        "Nível 3",
        "dificil",
        "teorema_ceva_razoes_cevianas",
        "Aplicação do Teorema de Ceva para determinar a razão de divisão de um lado por três cevianas concorrentes",
        "Impor (PF/FQ)·(QD/DR)·(RE/EP) = 1 e deduzir a razão de áreas [PRF]/[PQR] = PF/PQ.",
        "(PF/FQ)·(2/3)·(3/5) = 1 => PF/FQ = 5/2 => PF/PQ = 5/7 => se [PQR] = 42, então [PRF] = (5/7)·42 = 30.",
        "Triângulo PQR de área 42 cm² com cevianas concorrentes PD, QE e RF tais que QD/DR = 2/3 e RE/EP = 3/5.",
        "Razão PF/FQ pelo Teorema de Ceva e área exata do triângulo PRF.",
        "Associar concorrência projetiva de Ceva à proporcionalidade de áreas sobre bases colineares.",
        "Concorrência de cevianas e áreas pelo Teorema de Ceva",
        (
            "Em um triângulo $PQR$ de área $42\\,\\text{cm}^2$, três cevianas internas $PD$, $QE$ e $RF$ "
            "(com $D \\in QR$, $E \\in RP$ e $F \\in PQ$) concorrem em um único ponto interno $I$. "
            "Sabe-se que $\\dfrac{QD}{DR} = \\dfrac{2}{3}$ e $\\dfrac{RE}{EP} = \\dfrac{3}{5}$.\n\n"
            "a) Aplicando o Teorema de Ceva, encontre a razão $\\dfrac{PF}{FQ}$.\n"
            "b) Obtenha a superfície do triângulo $PRF$."
        ),
        "Pelo Teorema de Ceva, $\\dfrac{PF}{FQ} \\cdot \\dfrac{QD}{DR} \\cdot \\dfrac{RE}{EP} = 1$. Em (b), note que $\\triangle PRF$ e $\\triangle PQR$ compartilham a mesma altura relativa à reta $PQ$.",
        (
            "**a)** Pelo Teorema de Ceva aplicado às cevianas concorrentes $PD$, $QE$ e $RF$:\n"
            "$$\\frac{PF}{FQ} \\cdot \\frac{QD}{DR} \\cdot \\frac{RE}{EP} = 1 \\implies \\frac{PF}{FQ} \\cdot \\frac{2}{3} \\cdot \\frac{3}{5} = 1 \\implies \\frac{PF}{FQ} \\cdot \\frac{2}{5} = 1 \\implies \\frac{PF}{FQ} = \\frac{5}{2}.$$\n\n"
            "**b)** Como $\\dfrac{PF}{FQ} = \\dfrac{5}{2}$, temos $\\dfrac{PF}{PQ} = \\dfrac{5}{5 + 2} = \\dfrac{5}{7}$. "
            "Compartilhando o vértice $R$ (mesma altura relativa à reta $PQ$), as áreas são proporcionais às bases:\n"
            "$$[PRF] = \\frac{PF}{PQ} \\cdot [PQR] = \\frac{5}{7} \\cdot 42 = 30\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $\\dfrac{5}{2}$; b) $30\\,\\text{cm}^2$."
        ),
        "from fractions import Fraction\npf_fq = Fraction(1, 1) / (Fraction(2, 3) * Fraction(3, 5))\narea_prf = (pf_fq / (pf_fq + 1)) * 42\nRESULT = (pf_fq, int(area_prf))",
        "(Fraction(5, 2), 30)",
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
