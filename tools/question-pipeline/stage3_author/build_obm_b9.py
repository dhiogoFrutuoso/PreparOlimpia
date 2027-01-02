"""Gera o lote obm_b9 (25 questões dissertativas da OBM + 2 SVGs formais)."""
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

BATCH_ID = "obm_b9"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_quadrado_triangulo() -> str:
    """Diagrama formal: quadrado PQRS inscrito no triângulo retângulo ABC (AB=12, AC=6)."""
    svg = EditorialSvg(
        480,
        260,
        aria_label="Triângulo retângulo ABC com ângulo reto em A, catetos AB = 12 cm e AC = 6 cm, contendo o quadrado inscrito AQRS de lado x",
        bg=T["bg"],
    )
    # A=(75, 210), B=(411, 210) [12*28=336], C=(75, 42) [6*28=168]
    # Quadrado de lado x=4 -> 4*28=112: A=(75, 210), Q=(187, 210), R=(187, 98), S=(75, 98)
    ax, ay = 75.0, 210.0
    bx, by = 411.0, 210.0
    cx, cy = 75.0, 42.0
    qx, qy = 187.0, 210.0
    rx, ry = 187.0, 98.0
    sx, sy = 75.0, 98.0

    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon(
        [(ax, ay), (qx, qy), (rx, ry), (sx, sy)],
        fill=T["primary_soft"],
        fill_opacity=0.85,
        stroke=T["primary"],
        stroke_width=2.2,
    )

    # Marca de ângulo reto em A
    s = 12.0
    svg.line(ax + s, ay, ax + s, ay - s, stroke=T["ink"], stroke_width=1.4)
    svg.line(ax + s, ay - s, ax, ay - s, stroke=T["ink"], stroke_width=1.4)

    # Pontos
    for x, y in [(ax, ay), (bx, by), (cx, cy), (qx, qy), (rx, ry), (sx, sy)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ax - 14, ay + 6, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(bx + 12, by + 6, "B", size=14, weight=700, fill=T["ink"])
    svg.text(cx - 14, cy + 4, "C", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(qx, qy + 20, "Q", size=13, weight=700, fill=T["primary"], anchor="middle")
    svg.text(rx + 12, ry - 8, "R", size=13, weight=700, fill=T["primary"])
    svg.text(sx - 14, sy + 4, "S", size=13, weight=700, fill=T["primary"], anchor="end")

    # Cotas
    svg.text((ax + qx) / 2, ay - 8, "x", size=13, weight=700, fill=T["primary"], anchor="middle")
    svg.text(qx + 14, (qy + ry) / 2 + 4, "x", size=13, weight=700, fill=T["primary"])
    svg.text(ax - 22, (ay + cy) / 2 + 4, "6", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text((ax + bx) / 2, ay + 36, "AB = 12 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b9-11-quadrado-inscrito-triangulo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_circulo_trapezio() -> str:
    """Diagrama formal: circunferência inscrita no trapézio isósceles KLMN (bases 4 e 16)."""
    svg = EditorialSvg(
        480,
        280,
        aria_label="Trapézio isósceles KLMN com base menor KN = 4 cm, base maior LM = 16 cm e circunferência inscrita tangenciando os quatro lados",
        bg=T["bg"],
    )
    # Escala: 1 cm = 18 px; centro do círculo O=(240, 140), raio r = 4*18 = 72
    # Base menor KN: y = 140 - 72 = 68, x de 240 - 36 = 204 a 240 + 36 = 276 (comprimento 72 = 4 cm)
    # Base maior LM: y = 140 + 72 = 212, x de 240 - 144 = 96 a 240 + 144 = 384 (comprimento 288 = 16 cm)
    ox, oy, r = 240.0, 140.0, 72.0
    kx, ky = 204.0, 68.0
    nx, ny = 276.0, 68.0
    lx, ly = 96.0, 212.0
    mx, my = 384.0, 212.0

    svg.polygon([(kx, ky), (nx, ny), (mx, my), (lx, ly)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.circle(ox, oy, r, fill=T["accent_soft"], fill_opacity=0.6, stroke=T["accent"], stroke_width=2.1)

    # Altura tracejada baixada de N até H=(276, 212) e diâmetro vertical por O
    hx, hy = nx, my
    svg.line(nx, ny, hx, hy, stroke=T["primary"], stroke_width=1.5, dash="5,4")
    svg.line(ox, oy, ox, ky, stroke=T["accent"], stroke_width=1.5, dash="4,4")

    # Marca de ângulo reto em H
    s = 10.0
    svg.line(hx + s, hy, hx + s, hy - s, stroke=T["primary"], stroke_width=1.3)
    svg.line(hx + s, hy - s, hx, hy - s, stroke=T["primary"], stroke_width=1.3)

    # Pontos
    for x, y in [(kx, ky), (nx, ny), (lx, ly), (mx, my), (ox, oy), (hx, hy)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(kx - 12, ky - 4, "K", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(nx + 12, ny - 4, "N", size=14, weight=700, fill=T["ink"])
    svg.text(lx - 12, ly + 6, "L", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(mx + 12, my + 6, "M", size=14, weight=700, fill=T["ink"])
    svg.text(ox - 12, oy + 4, "O", size=13, weight=700, fill=T["accent"], anchor="end")
    svg.text(hx, hy + 20, "H", size=12, weight=700, fill=T["primary"], anchor="middle")

    # Cotas
    svg.text(ox, ky - 12, "4 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(ox, my + 38, "LM = 16 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(ox + 10, (oy + ky) / 2 + 4, "r", size=13, weight=700, fill=T["accent"])
    svg.text(hx + 14, (ny + hy) / 2 + 4, "2r", size=12, weight=700, fill=T["primary"])
    svg.text((nx + mx) / 2 + 18, (ny + my) / 2 - 4, "NM", size=12, weight=700, fill=T["ink"])

    fname = "obm-b9-16-circulo-trapezio-isosceles.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_11 = build_svg_quadrado_triangulo()
    fig_16 = build_svg_circulo_trapezio()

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

    # 01 — 2018 Geral Q20 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        1,
        "obm:2018:Fase Única:Geral:Q20",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "ciclo_potencias_10_mod37",
        "Divisibilidade por 37 de potências de 10 e da soma 10²⁰ + 10¹⁰ + 1 via 10³ ≡ 1 (mod 37)",
        "Usar 111 = 3·37 => 999 = 27·37 => 10³ ≡ 1 (mod 37) para reduzir expoentes módulo 3.",
        "10³ ≡ 1 (mod 37) => 10²⁰ ≡ 10² e 10¹⁰ ≡ 10¹ => 10²⁰ + 10¹⁰ + 1 ≡ 100 + 10 + 1 = 111 ≡ 0 (mod 37).",
        "Primo p = 37 e expressão 10²⁰ + 10¹⁰ + 1.",
        "Verificação de 10³ ≡ 1 (mod 37) e demonstração de que 37 divide 10²⁰ + 10¹⁰ + 1.",
        "Evitar expansão de 21 dígitos explorando periodicidade de comprimento 3 módulo 37.",
        "Periodicidade de potências de 10 módulo 37",
        (
            "a) Mostre que $10^3 \\equiv 1 \\pmod{37}$ usando a fatoração de $999$.\n"
            "b) Aplicando o item anterior, prove que $37$ divide exatamente o inteiro de vinte e um "
            "algarismos $N = 10^{20} + 10^{10} + 1$."
        ),
        "Fatore $999 = 9 \\times 111 = 27 \\times 37$, depois reduza os expoentes $20$ e $10$ módulo $3$.",
        (
            "**a)** Como $111 = 3 \\times 37$, temos $999 = 9 \\times 111 = 27 \\times 37$. "
            "Logo, $10^3 - 1 = 999 \\equiv 0 \\pmod{37} \\implies 10^3 \\equiv 1 \\pmod{37}$.\n\n"
            "**b)** Escrevendo $20 = 3 \\cdot 6 + 2$ e $10 = 3 \\cdot 3 + 1$:\n"
            "$$10^{20} = (10^3)^6 \\cdot 10^2 \\equiv 1^6 \\cdot 100 = 100 \\pmod{37},$$\n"
            "$$10^{10} = (10^3)^3 \\cdot 10^1 \\equiv 1^3 \\cdot 10 = 10 \\pmod{37}.$$\n"
            "Somando os três termos:\n"
            "$$10^{20} + 10^{10} + 1 \\equiv 100 + 10 + 1 = 111 = 3 \\cdot 37 \\equiv 0 \\pmod{37}.$$\n"
            "Portanto, $37 \\mid (10^{20} + 10^{10} + 1)$.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "RESULT = (pow(10, 3, 37) == 1, (10**20 + 10**10 + 1) % 37 == 0)",
        "(True, True)",
    )

    # 02 — 2018 Geral Q21 — Nível 3 — logica — dificil
    add_item(
        2,
        "obm:2018:Fase Única:Geral:Q21",
        "logica",
        "Nível 3",
        "dificil",
        "coloracao_tabuleiro_mutilado_dominos",
        "Prova por coloração em xadrez de que o tabuleiro 8×8 sem dois cantos opostos não admite recobrimento por 31 dominós",
        "Usar a invariância de 1 casa clara + 1 casa escura por dominó para refutar o recobrimento de 32 claras e 30 escuras.",
        "Cada dominó 1×2 cobre 1 casa clara e 1 escura; a1 e h8 têm a mesma cor => restam 32 de uma cor e 30 da outra => impossível cobrir com 31 dominós. Removendo a1 e a2 (cores opostas), restam 31+31 e o recobrimento existe.",
        "Tabuleiro quadriculado 8×8 com duas casas opostas diagonalmente removidas e 31 peças dominó 1×2.",
        "Demonstração de impossibilidade por argumento de coloração e exibição de recobrimento quando duas casas adjacentes de borda são removidas.",
        "Contrastando condição necessária de coloração com construção explícita em caso viável.",
        "Recobrimento por dominós em tabuleiro $8 \\times 8$ mutilado",
        (
            "Um tabuleiro quadriculado $8 \\times 8$ (com $64$ casas pintadas alternadamente em claro e escuro) "
            "tem suas duas casas extremas diagonalmente opostas (`a1` e `h8`) recortadas, restando $62$ casas.\n\n"
            "a) Prove, empregando a coloração alternada das casas, que é **impossível** cobrir exatamente essas "
            "$62$ casas usando $31$ peças retangulares $1 \\times 2$ (dominós) sem sobreposição.\n"
            "b) Se, em vez de recortar `a1` e `h8`, recortarmos duas casas vizinhas no mesmo canto (`a1` e `a2`), "
            "mostre de forma construtiva que o recobrimento por $31$ dominós torna-se possível."
        ),
        "Verifique quantas casas claras e quantas casas escuras sobram após remover `a1` e `h8`, e observe quantas casas de cada cor cada dominó $1 \\times 2$ cobre obrigatoriamente.",
        (
            "**a)** No tabuleiro $8 \\times 8$ completo, há $32$ casas claras e $32$ casas escuras. "
            "As duas casas diagonalmente opostas `a1` e `h8` possuem a **mesma cor** (ambas escuras na "
            "convenção usual). Ao removê-las, restam $32$ casas claras e apenas $30$ casas escuras. "
            "Como todo dominó $1 \\times 2$ cobre duas casas adjacentes — obrigatoriamente $1$ clara e $1$ escura —, "
            "$31$ dominós cobririam $31$ casas claras e $31$ escuras, o que contradiz a contagem $(32, 30)$. "
            "Logo, o recobrimento é impossível.\n\n"
            "**b)** Removendo `a1` e `a2` (primeiras duas casas da coluna `a`), restam $6$ casas contínuas "
            "na coluna `a` (cobertas por $3$ dominós verticais) e $7$ colunas inteiras de $8$ casas cada "
            "(cobertas por $7 \\times 4 = 28$ dominós verticais), totalizando $3 + 28 = 31$ dominós.\n\n"
            "**Resposta:** a) Impossível (sobram $32$ de uma cor e $30$ da outra); b) Possível com $3 + 28 = 31$ dominós."
        ),
        "dark = sum(1 for r in range(8) for c in range(8) if (r+c)%2==0 and (r,c) not in {(0,0),(7,7)})\nlight = sum(1 for r in range(8) for c in range(8) if (r+c)%2==1 and (r,c) not in {(0,0),(7,7)})\nRESULT = (dark, light, dark == light)",
        "(30, 32, False)",
    )

    # 03 — 2018 Geral Q22 — Nível 1 — algebra — dificil
    add_item(
        3,
        "obm:2018:Fase Única:Geral:Q22",
        "algebra",
        "Nível 1",
        "dificil",
        "mistura_solucoes_salinas_sistema",
        "Determinação dos volumes de duas soluções salinas (15% e 40%) para compor 50 L a 25%",
        "Equacionar balanço de volume total (x + y = 50) e balanço de soluto (0,15x + 0,40y = 12,5).",
        "0,15(50 - y) + 0,40y = 12,5 => 7,5 + 0,25y = 12,5 => y = 20 L e x = 30 L.",
        "Solução A a 15% e solução B a 40% misturadas para gerar 50 L a 25%.",
        "Volumes exatos em litros necessários de cada solução.",
        "Exigir balanço de soluto explícito e conferência da concentração final.",
        "Mistura de soluções salinas por balanço de soluto",
        (
            "Em um laboratório, deseja-se preparar exatamente $50$ litros de solução salina com "
            "concentração de $25\\%$ misturando duas soluções em estoque: uma solução A a $15\\%$ e "
            "uma solução B a $40\\%$.\n\n"
            "Montando o sistema de balanço de volume total e de quantidade de sal, calcule quantos "
            "litros de cada solução devem ser combinados."
        ),
        "Chame de $x$ e $y$ os volumes das soluções A e B: $x + y = 50$ e $0{,}15x + 0{,}40y = 0{,}25 \\times 50 = 12{,}5$.",
        (
            "Sejam $x$ o volume (em litros) da solução A e $y$ o da solução B. O balanço de volume e o "
            "balanço de soluto fornecem:\n"
            "$$\\begin{cases} x + y = 50 \\\\ 0{,}15x + 0{,}40y = 0{,}25 \\cdot 50 = 12{,}5 \\end{cases}$$\n"
            "Substituindo $x = 50 - y$ na segunda equação:\n"
            "$$0{,}15(50 - y) + 0{,}40y = 12{,}5 \\implies 7{,}5 + 0{,}25y = 12{,}5 \\implies 0{,}25y = 5 \\implies y = 20\\,\\text{L}.$$\n"
            "Logo, $x = 50 - 20 = 30\\,\\text{L}$.\n"
            "Conferência: $0{,}15(30) + 0{,}40(20) = 4{,}5 + 8 = 12{,}5 = 25\\%$ de $50\\,\\text{L}$.\n\n"
            "**Resposta:** $30$ litros da solução A ($15\\%$) e $20$ litros da solução B ($40\\%$)."
        ),
        "import sympy as sp\nx, y = sp.symbols('x y')\nsol = sp.solve([x + y - 50, sp.Rational(15, 100)*x + sp.Rational(40, 100)*y - sp.Rational(25, 100)*50], [x, y])\nRESULT = (int(sol[x]), int(sol[y]))",
        "(30, 20)",
    )

    # 04 — 2018 Geral Q23 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        4,
        "obm:2018:Fase Única:Geral:Q23",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "mudanca_base_numerica_digitos_invertidos",
        "Número positivo de dois dígitos em base 7 cujos dígitos se invertem ao ser convertido para base 9",
        "Igualar 7a + b = 9b + a sujeito às restrições de dígitos 1 <= a, b <= 6.",
        "7a + b = 9b + a => 6a = 8b => 3a = 4b; com 1 <= a, b <= 6, única solução é a = 4, b = 3 => N = 7·4 + 3 = 31.",
        "Inteiro positivo N escrito como (ab)_7 em base 7 e (ba)_9 em base 9 com a, b >= 1.",
        "Valores únicos dos dígitos a e b e representação de N em base 10.",
        "Destacar a restrição superior de dígitos (menores que a menor base, 7) para garantir unicidade.",
        "Inversão de dígitos entre as bases 7 e 9",
        (
            "Considere um número natural $N$ cuja escrita na base $7$ utiliza dois dígitos não nulos "
            "$\\overline{ab}_7$ e, ao ser convertido para a base $9$, passa a ser escrito com os mesmos "
            "dígitos em ordem invertida, $\\overline{ba}_9$.\n\n"
            "a) Escreva a equação linear que relaciona $a$ e $b$, explicitando os limites permitidos para cada dígito.\n"
            "b) Encontre $a$, $b$ e o valor de $N$ na base decimal."
        ),
        "Expanda $\\overline{ab}_7 = 7a + b$ e $\\overline{ba}_9 = 9b + a$, lembrando que dígitos na base $7$ satisfazem $1 \\le a, b \\le 6$.",
        (
            "**a)** Pela definição de representação posicional, $N = 7a + b$ na base $7$ e $N = 9b + a$ "
            "na base $9$. Como ambos os dígitos aparecem na base $7$ e nenhum é nulo, devemos ter "
            "$1 \\le a \\le 6$ e $1 \\le b \\le 6$. Igualando as duas formas:\n"
            "$$7a + b = 9b + a \\implies 6a = 8b \\implies 3a = 4b.$$\n\n"
            "**b)** Como $\\operatorname{mdc}(3, 4) = 1$, $a$ deve ser múltiplo de $4$ e $b$ múltiplo de $3$. "
            "Dentro do intervalo $\\{1, 2, 3, 4, 5, 6\\}$, a única solução é $a = 4$ e $b = 3$. "
            "Logo, na base $10$, $N = 7 \\cdot 4 + 3 = 31$ (e $31 = 3 \\cdot 9 + 4 = 34_9$).\n\n"
            "**Resposta:** a) $3a = 4b$ com $1 \\le a, b \\le 6$; b) $a = 4$, $b = 3$ e $N = 31$."
        ),
        "sols = [(a, b, 7*a + b) for a in range(1, 7) for b in range(1, 7) if 7*a + b == 9*b + a]\nRESULT = sols",
        "[(4, 3, 31)]",
    )

    # 05 — 2018 Geral Q24 — Nível 3 — algebra — dificil
    add_item(
        5,
        "obm:2018:Fase Única:Geral:Q24",
        "algebra",
        "Nível 3",
        "dificil",
        "cauchy_schwarz_esfera_r3",
        "Cota máxima da forma linear x + 2y + 3z sobre a esfera x² + y² + z² = 14 via Cauchy-Schwarz",
        "Aplicar (x + 2y + 3z)² <= (1² + 2² + 3²)(x² + y² + z²) = 14·14 = 196 e caracterizar a igualdade.",
        "|x + 2y + 3z| <= sqrt(14 · 14) = 14; máximo 14 atingido unicamente por proporcionalidade (x, y, z) = (1, 2, 3).",
        "Reais x, y, z submetidos à restrição quadrática x² + y² + z² = 14.",
        "Prova de |x + 2y + 3z| <= 14 e única terna (x, y, z) que atinge o valor máximo +14.",
        "Usar desigualdade de Cauchy-Schwarz (ou produto escalar) em R³ sem multiplicadores de Lagrange.",
        "Extremo linear sobre esfera por Cauchy-Schwarz",
        (
            "Sejam $x, y, z \\in \\mathbb{R}$ tais que $x^2 + y^2 + z^2 = 14$.\n\n"
            "a) Aplicando a desigualdade de Cauchy-Schwarz, prove que $|x + 2y + 3z| \\le 14$.\n"
            "b) Determine a única terna $(x, y, z)$ que atinge o valor máximo $x + 2y + 3z = 14$."
        ),
        "Aplique Cauchy-Schwarz aos vetores $(1, 2, 3)$ e $(x, y, z)$: $(1\\cdot x + 2\\cdot y + 3\\cdot z)^2 \\le (1^2 + 2^2 + 3^2)(x^2 + y^2 + z^2)$.",
        (
            "**a)** Pela desigualdade de Cauchy-Schwarz aplicada aos vetores $(1, 2, 3)$ e $(x, y, z)$:\n"
            "$$(x + 2y + 3z)^2 \\le (1^2 + 2^2 + 3^2)(x^2 + y^2 + z^2) = (1 + 4 + 9) \\cdot 14 = 14^2 = 196.$$\n"
            "Extraindo a raiz quadrada, resulta $|x + 2y + 3z| \\le 14$.\n\n"
            "**b)** A igualdade em Cauchy-Schwarz ocorre se, e somente se, $(x, y, z) = \\lambda(1, 2, 3)$ "
            "para algum real $\\lambda$. Substituindo em $x + 2y + 3z = 14$:\n"
            "$$\\lambda(1 + 4 + 9) = 14 \\implies 14\\lambda = 14 \\implies \\lambda = 1.$$\n"
            "Portanto, a única terna que realiza o máximo é $(1, 2, 3)$ (verificação: $1^2 + 2^2 + 3^2 = 14$).\n\n"
            "**Resposta:** a) Demonstrado; b) $(1, 2, 3)$."
        ),
        "x, y, z = 1, 2, 3\nRESULT = (x*x + y*y + z*z, x + 2*y + 3*z)",
        "(14, 14)",
    )

    # 06 — 2018 Geral Q25 — Nível 1 — logica — dificil
    add_item(
        6,
        "obm:2018:Fase Única:Geral:Q25",
        "logica",
        "Nível 1",
        "dificil",
        "aritmetica_modular_calendario_semana",
        "Cálculo do dia da semana de 1º de setembro a partir de 1º de março e contagem de domingos em março",
        "Somar os dias exatos de março a agosto (184 dias) e reduzir módulo 7.",
        "31+30+31+30+31+31 = 184 dias; 184 = 7·26 + 2 => quinta + 2 dias = sábado; em março (31 dias, 1º=qui), os domingos são dias 4, 11, 18 e 25 (4 domingos).",
        "Ano civil em que 1º de março cai em uma quinta-feira.",
        "Dia da semana de 1º de setembro do mesmo ano e quantidade total de domingos no mês de março.",
        "Integrar contagem exata de durações mensais com redução módulo 7.",
        "Aritmética do calendário entre março e setembro",
        (
            "Em um determinado ano, o dia $1^\\circ$ de março cai em uma **quinta-feira**.\n\n"
            "a) Somando as durações dos meses de março a agosto e usando o resto na divisão por $7$, "
            "indique qual dia semanal corresponde a $1^\\circ$ de setembro desse mesmo ano.\n"
            "b) Quantos domingos ocorrem no mês de março desse ano?"
        ),
        "Lembre-se das durações mensais: março (31), abril (30), maio (31), junho (30), julho (31) e agosto (31); avance a partir de quinta-feira o resto da soma por $7$.",
        (
            "**a)** O total de dias transcorridos de $1^\\circ$ de março até $1^\\circ$ de setembro é:\n"
            "$$31 + 30 + 31 + 30 + 31 + 31 = 184\\text{ dias.}$$\n"
            "Dividindo por $7$: $184 = 7 \\times 26 + 2$, logo avançamos exatamente $2$ dias a partir "
            "de quinta-feira (sexta $\\to$ **sábado**).\n\n"
            "**b)** Como $1^\\circ$ de março é quinta-feira, o primeiro domingo do mês cai em $4$ de março. "
            "Somando múltiplos de $7$, os domingos de março são os dias $4, 11, 18$ e $25$ "
            "(o próximo seria $32 > 31$). Portanto, há exatamente $4$ domingos.\n\n"
            "**Resposta:** a) Sábado; b) $4$ domingos."
        ),
        "days = 31 + 30 + 31 + 30 + 31 + 31\nshift = days % 7\nsundays_mar = len([d for d in range(1, 32) if (3 + d - 1) % 7 == 6])\nRESULT = (shift, sundays_mar)",
        "(2, 4)",
    )

    # 07 — 2017 Nível 1 Q01 — Nível 1 — combinatoria — medio
    add_item(
        7,
        "obm:2017:Fase Única:Nível 1:Q01",
        "combinatoria",
        "Nível 1",
        "medio",
        "contagem_senhas_alfanumericas_restricao",
        "Contagem de códigos de acesso com duas letras distintas seguidas por dois dígitos distintos",
        "Aplicar princípio multiplicativo para o total e contagem complementar para presença obrigatória do dígito 6.",
        "Total = 5·4·6·5 = 600; sem o dígito 6 = 5·4·5·4 = 400 => com o dígito 6 = 600 - 400 = 200.",
        "Códigos de 4 posições: 2 letras distintas em {A, B, C, D, E} seguidas por 2 dígitos distintos em {1, 2, 3, 4, 5, 6}.",
        "Total de códigos possíveis e quantos dentre eles contêm o dígito 6.",
        "Demonstrar a vantagem da contagem complementar no item (b).",
        "Códigos de acesso alfanuméricos sem repetição",
        (
            "Um cadeado eletrônico aceita códigos de $4$ caracteres formados por $2$ letras distintas "
            "escolhidas em $\\{A, B, C, D, E\\}$, seguidas por $2$ algarismos distintos escolhidos em "
            "$\\{1, 2, 3, 4, 5, 6\\}$ (por exemplo, `CA41`).\n\n"
            "a) Quantos códigos distintos esse cadeado admite ao todo?\n"
            "b) Quantos desses códigos contêm o algarismo `6`?"
        ),
        "Em (a), multiplique as opções de cada posição: $5 \\times 4 \\times 6 \\times 5$. Em (b), conte quantos códigos **não** usam o algarismo `6` e subtraia do total.",
        (
            "**a)** Escolhendo cada caractere em sequência:\n"
            "- $1^\\text{a}$ letra: $5$ opções; $2^\\text{a}$ letra: $4$ opções;\n"
            "- $1^\\circ$ algarismo: $6$ opções; $2^\\circ$ algarismo: $5$ opções.\n"
            "Total: $5 \\times 4 \\times 6 \\times 5 = 600$ códigos.\n\n"
            "**b)** Por contagem complementar, os códigos que **não** utilizam o algarismo `6` escolhem "
            "os $2$ algarismos apenas em $\\{1, 2, 3, 4, 5\\}$, gerando $5 \\times 4 \\times 5 \\times 4 = 400$ códigos. "
            "Logo, os códigos que contêm `6` são:\n"
            "$$600 - 400 = 200.$$\n\n"
            "**Resposta:** a) $600$; b) $200$."
        ),
        "total = 5 * 4 * 6 * 5\nno6 = 5 * 4 * 5 * 4\nRESULT = (total, total - no6)",
        "(600, 200)",
    )

    # 08 — 2017 Nível 1 Q02 — Nível 1 — combinatoria — medio
    add_item(
        8,
        "obm:2017:Fase Única:Nível 1:Q02",
        "combinatoria",
        "Nível 1",
        "medio",
        "combinacoes_completas_estrelas_barras",
        "Distribuição de 10 esferas idênticas em 3 gavetas rotuladas via método de estrelas e barras",
        "Calcular soluções não negativas de x + y + z = 10 e soluções positivas com x, y, z >= 1.",
        "Não negativas: C(10 + 3 - 1, 2) = C(12, 2) = 66; positivas (dando 1 a cada gaveta, restam 7): C(7 + 3 - 1, 2) = C(9, 2) = 36.",
        "10 esferas idênticas e 3 gavetas distintas A, B e C.",
        "Número de distribuições permitindo gavetas vazias e número exigindo ao menos 1 esfera por gaveta.",
        "Exigir justificativa pelo método de separadores (estrelas e barras).",
        "Distribuição de esferas idênticas por estrelas e barras",
        (
            "Um técnico precisa guardar $10$ esferas idênticas em três gavetas rotuladas A, B e C.\n\n"
            "a) Quantas distribuições distintas existem se for permitido deixar gavetas vazias?\n"
            "b) Quantas distribuições válidas existem se cada uma das três gavetas precisar receber "
            "**ao menos $1$ esfera**?"
        ),
        "Em (a), posicione $2$ divisórias entre $10$ esferas ($\\binom{10+2}{2}$). Em (b), deposite inicialmente $1$ esfera em cada gaveta e distribua livremente as $7$ esferas restantes.",
        (
            "**a)** Buscamos o número de soluções inteiras não negativas de $x + y + z = 10$. "
            "Alinhando $10$ esferas e $2$ separadores ($12$ posições ao todo), escolhemos onde colocar os $2$ separadores:\n"
            "$$\\binom{10 + 2}{2} = \\binom{12}{2} = \\frac{12 \\times 11}{2} = 66.$$\n\n"
            "**b)** Colocando previamente $1$ esfera em cada gaveta ($x' = x - 1, y' = y - 1, z' = z - 1 \\ge 0$), "
            "restam $7$ esferas para distribuir livremente ($x' + y' + z' = 7$):\n"
            "$$\\binom{7 + 2}{2} = \\binom{9}{2} = \\frac{9 \\times 8}{2} = 36.$$\n\n"
            "**Resposta:** a) $66$; b) $36$."
        ),
        "nonneg = sum(1 for x in range(11) for y in range(11 - x))\npos = sum(1 for x in range(1, 10) for y in range(1, 10 - x) if 10 - x - y >= 1)\nRESULT = (nonneg, pos)",
        "(66, 36)",
    )

    # 09 — 2017 Nível 1 Q03 — Nível 1 — teoria-dos-numeros — dificil
    add_item(
        9,
        "obm:2017:Fase Única:Nível 1:Q03",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "blocos_impares_consecutivos_nicomaco",
        "Partição dos inteiros ímpares positivos em blocos crescentes cuja soma equivale a cubos perfeitos",
        "Calcular quantos ímpares antecedem o n-ésimo bloco (n(n-1)/2), achar o primeiro termo do 8º bloco e somar a PA.",
        "Antes do 8º bloco há 1+2+...+7 = 28 ímpares => 29º ímpar é 2·29 - 1 = 57; bloco 8 = {57,59,...,71} soma (57+71)·8/2 = 512 = 8³.",
        "Sequência de blocos de ímpares consecutivos: (1), (3, 5), (7, 9, 11), (13, 15, 17, 19), ...",
        "Primeiro e último termos do 8º bloco e demonstração de que a soma do 8º bloco vale 8³ = 512.",
        "Generalizar a contagem de elementos anteriores pela soma triangular T_{n-1}.",
        "Blocos de ímpares consecutivos e cubos de Nicômaco",
        (
            "Os inteiros ímpares positivos são agrupados em blocos consecutivos de tamanhos $1, 2, 3, 4, \\dots$:\n"
            "$$\\underbrace{(1)}_{1^\\circ\\text{ bloco}},\\quad \\underbrace{(3, 5)}_{2^\\circ\\text{ bloco}},\\quad "
            "\\underbrace{(7, 9, 11)}_{3^\\circ\\text{ bloco}},\\quad \\underbrace{(13, 15, 17, 19)}_{4^\\circ\\text{ bloco}},\\;\\dots$$\n\n"
            "a) Obtenha o menor e o maior elemento que compõem o $8^\\circ$ bloco.\n"
            "b) Obtenha o somatório dos oito elementos do $8^\\circ$ bloco e verifique que ele coincide com $8^3$."
        ),
        "Conte quantos ímpares aparecem nos sete primeiros blocos ($1 + 2 + \\dots + 7 = 28$); o primeiro termo do $8^\\circ$ bloco é o $29^\\circ$ número ímpar positivo ($2 \\cdot 29 - 1$).",
        (
            "**a)** Nos sete primeiros blocos aparecem $1 + 2 + 3 + 4 + 5 + 6 + 7 = 28$ números ímpares. "
            "Logo, o $8^\\circ$ bloco inicia no $29^\\circ$ ímpar positivo:\n"
            "$$a_1 = 2(29) - 1 = 57.$$\n"
            "Como o bloco contém $8$ ímpares consecutivos (PA de razão $2$), o último termo vale "
            "$a_8 = 57 + 7 \\cdot 2 = 71$.\n\n"
            "**b)** Pela fórmula da soma de PA:\n"
            "$$S = \\frac{(57 + 71) \\cdot 8}{2} = 128 \\cdot 4 = 512 = 8^3.$$\n\n"
            "**Resposta:** a) Primeiro termo $57$ e último termo $71$; b) Soma $512 = 8^3$."
        ),
        "block8 = [57 + 2*k for k in range(8)]\nRESULT = (block8[0], block8[-1], sum(block8), sum(block8) == 8**3)",
        "(57, 71, 512, True)",
    )

    # 10 — 2017 Nível 1 Q04 — Nível 1 — combinatoria — dificil
    add_item(
        10,
        "obm:2017:Fase Única:Nível 1:Q04",
        "combinatoria",
        "Nível 1",
        "dificil",
        "subconjuntos_sem_consecutivos_fibonacci",
        "Contagem de subconjuntos de {1, 2, 3, 4, 5, 6} sem inteiros consecutivos via recorrência de Fibonacci",
        "Separar subconjuntos conforme incluam ou não o maior elemento n para obter f_n = f_{n-1} + f_{n-2}.",
        "f_1 = 2, f_2 = 3, f_3 = 5, f_4 = 8, f_5 = 13, f_6 = 21 subconjuntos (incluindo o conjunto vazio).",
        "Conjunto {1, 2, 3, 4, 5, 6} sob restrição de não escolher dois inteiros consecutivos.",
        "Justificativa da recorrência f_n = f_{n-1} + f_{n-2} e valor de f_6.",
        "Conectar contagem combinatória restrita à sequência de Fibonacci.",
        "Subconjuntos sem elementos consecutivos e recorrência",
        (
            "Dado um inteiro $n \\ge 1$, denote por $c_n$ o total de seleções extraídas de $\\{1, 2, \\dots, n\\}$ "
            "(contando também a seleção vazia) que **não** reúnem dois inteiros adjacentes $k$ e $k + 1$.\n\n"
            "a) Separando as seleções que incluem $n$ daquelas que omitem $n$, justifique a lei recorrente "
            "$c_n = c_{n-1} + c_{n-2}$ para $n \\ge 3$.\n"
            "b) Avaliando $c_1$ e $c_2$ diretamente, itere a recorrência para obter $c_6$."
        ),
        "Se um subconjunto válido não contém $n$, ele é qualquer subconjunto válido de $\\{1, \\dots, n-1\\}$; se contém $n$, então não pode conter $n - 1$, restando um subconjunto válido de $\\{1, \\dots, n-2\\}$.",
        (
            "**a)** Particionamos os subconjuntos válidos de $\\{1, 2, \\dots, n\\}$ em duas classes disjuntas:\n"
            "- **Não contêm $n$:** são exatamente os $f_{n-1}$ subconjuntos válidos de $\\{1, \\dots, n-1\\}$;\n"
            "- **Contêm $n$:** como $n - 1$ fica proibido, os demais elementos formam um subconjunto válido "
            "arbitrário de $\\{1, \\dots, n-2\\}$, havendo $f_{n-2}$ escolhas.\n"
            "Logo, $f_n = f_{n-1} + f_{n-2}$ para todo $n \\ge 3$.\n\n"
            "**b)** Diretamente: $f_1 = 2$ ($\\emptyset, \\{1\\}$) e $f_2 = 3$ ($\\emptyset, \\{1\\}, \\{2\\}$). "
            "Iterando a recorrência:\n"
            "- $f_3 = 3 + 2 = 5$;\n"
            "- $f_4 = 5 + 3 = 8$;\n"
            "- $f_5 = 8 + 5 = 13$;\n"
            "- $f_6 = 13 + 8 = 21$.\n\n"
            "**Resposta:** a) Demonstrado; b) $f_6 = 21$."
        ),
        "from itertools import combinations\nvalid = [s for r in range(7) for s in combinations(range(1, 7), r) if all(s[i+1] - s[i] > 1 for i in range(len(s)-1))]\nRESULT = len(valid)",
        "21",
    )

    # 11 — 2017 Nível 1 Q05 — Nível 1 — geometria — dificil (SVG)
    add_item(
        11,
        "obm:2017:Fase Única:Nível 1:Q05",
        "geometria",
        "Nível 1",
        "dificil",
        "quadrado_inscrito_triangulo_retangulo",
        "Cálculo do lado e da área de um quadrado inscrito no ângulo reto de um triângulo retângulo de catetos 6 e 12",
        "Aplicar semelhança de triângulos retângulos ΔQBR ~ ΔABC para obter x = ab / (a + b).",
        "x / 6 = (12 - x) / 12 => 12x = 72 - 6x => 18x = 72 => x = 4 cm; área quadrado = 16 cm², área ΔABC = 36 cm² => razão = 4/9.",
        "Triângulo retângulo ABC (reto em A) com AB = 12 cm, AC = 6 cm e quadrado inscrito AQRS com R sobre BC.",
        "Lado x do quadrado inscrito e razão entre a área do quadrado e a área do triângulo ABC.",
        "Mostrar que x = (ab)/(a+b) pela semelhança de triângulos.",
        "Quadrado inscrito em um triângulo retângulo",
        (
            "Na figura, o quadrado $AQRS$ de lado $x$ está inscrito no triângulo retângulo $ABC$ "
            "(reto em $A$), de catetos $AB = 12\\,\\text{cm}$ e $AC = 6\\,\\text{cm}$, com $Q \\in AB$, "
            "$S \\in AC$ e o vértice $R$ apoiado sobre a hipotenusa $BC$.\n\n"
            "a) Utilizando semelhança entre os triângulos $QBR$ e $ABC$, calcule o lado $x$ do quadrado.\n"
            "b) Determine a razão irredutível entre a área do quadrado $AQRS$ e a área de $\\triangle ABC$."
        ),
        "Como $RQ \\parallel AC$, o triângulo retângulo $QBR$ (catetos $QB = 12 - x$ e $QR = x$) é semelhante ao triângulo retângulo $ABC$ (catetos $12$ e $6$).",
        (
            "**a)** Como $QR \\parallel AC$ e $\\angle RQB = \\angle CAB = 90^\\circ$, os triângulos $QBR$ e $ABC$ "
            "são semelhantes (caso AA). Igualando as razões entre catetos correspondentes:\n"
            "$$\\frac{QR}{AC} = \\frac{QB}{AB} \\implies \\frac{x}{6} = \\frac{12 - x}{12} \\implies 12x = 72 - 6x \\implies 18x = 72 \\implies x = 4\\,\\text{cm}.$$\n\n"
            "**b)** A área do quadrado vale $4^2 = 16\\,\\text{cm}^2$ e a área de $\\triangle ABC$ vale "
            "$\\dfrac{12 \\times 6}{2} = 36\\,\\text{cm}^2$. Logo, a razão pedida é:\n"
            "$$\\frac{16}{36} = \\frac{4}{9}.$$\n\n"
            "**Resposta:** a) $x = 4\\,\\text{cm}$; b) $\\dfrac{4}{9}$."
        ),
        "from fractions import Fraction\nx = Fraction(12 * 6, 12 + 6)\nratio = (x * x) / Fraction(12 * 6, 2)\nRESULT = (int(x), ratio)",
        "(4, Fraction(4, 9))",
        figure=QuestionFigure(
            url=fig_11,
            alt="Triângulo retângulo ABC de catetos 12 cm e 6 cm contendo quadrado inscrito AQRS",
            caption="Quadrado AQRS inscrito no triângulo retângulo ABC (AB = 12 cm, AC = 6 cm).",
        ),
        figure_archetype="quadrado_inscrito_triangulo_retangulo",
    )

    # 12 — 2017 Nível 2 Q01 — Nível 2 — geometria — medio
    add_item(
        12,
        "obm:2017:Fase Única:Nível 2:Q01",
        "geometria",
        "Nível 2",
        "medio",
        "esfera_inscrita_cilindro_arquimedes",
        "Teorema de Arquimedes para esfera de raio 6 cm inscrita em cilindro equilátero (razão 2/3 de volumes e áreas)",
        "Expressar volume e área total do cilindro equilátero (H = 2R) e comparar diretamente com a esfera de raio R.",
        "R = 6 => V_esfera = (4/3)π·216 = 288π; V_cil = π·36·12 = 432π => razão = 2/3; A_esfera = 144π, A_cil = 2π·36 + 2π·6·12 = 216π => razão = 2/3.",
        "Esfera sólida de raio R = 6 cm tangenciando internamente as bases e a superfície lateral de um cilindro circular reto.",
        "Volumes exatos da esfera e do cilindro e demonstração de que tanto a razão dos volumes quanto a das áreas totais vale 2/3.",
        "Evidenciar a dupla proporção clássica de Arquimedes (volume e área superficial).",
        "Esfera inscrita em cilindro equilátero e proporção de Arquimedes",
        (
            "Considere um cilindro circular reto equilátero (raio da base $R = 6\\,\\text{cm}$ e altura "
            "$H = 2R = 12\\,\\text{cm}$) circunscrito a uma esfera maciça de mesmo raio $R = 6\\,\\text{cm}$ "
            "(tocando as duas tampas circulares e a parede lateral).\n\n"
            "a) Calcule, em função de $\\pi$, os volumes exatos da esfera e do cilindro, verificando que "
            "a razão $V_{\\text{esfera}} / V_{\\text{cilindro}}$ vale $\\dfrac{2}{3}$.\n"
            "b) Calcule a superfície esférica e a superfície total do cilindro (lateral mais duas bases) "
            "e mostre que a razão entre elas também vale exatamente $\\dfrac{2}{3}$."
        ),
        "Substitua $H = 2R$ em $V_{\\text{cil}} = \\pi R^2 H$ e em $A_{\\text{cil}} = 2\\pi R^2 + 2\\pi R H$, depois compare com $V_{\\text{esf}} = \\frac{4}{3}\\pi R^3$ e $A_{\\text{esf}} = 4\\pi R^2$.",
        (
            "**a)** Para $R = 6\\,\\text{cm}$ e $H = 12\\,\\text{cm}$:\n"
            "- $V_{\\text{esfera}} = \\dfrac{4}{3}\\pi R^3 = \\dfrac{4}{3}\\pi \\cdot 216 = 288\\pi\\,\\text{cm}^3$;\n"
            "- $V_{\\text{cilindro}} = \\pi R^2 H = \\pi \\cdot 36 \\cdot 12 = 432\\pi\\,\\text{cm}^3$.\n"
            "Logo, $\\dfrac{V_{\\text{esfera}}}{V_{\\text{cilindro}}} = \\dfrac{288\\pi}{432\\pi} = \\dfrac{2}{3}$.\n\n"
            "**b)** Calculando as áreas superficiais:\n"
            "- $A_{\\text{esfera}} = 4\\pi R^2 = 4\\pi \\cdot 36 = 144\\pi\\,\\text{cm}^2$;\n"
            "- $A_{\\text{cilindro}} = 2\\pi R^2 + 2\\pi R H = 72\\pi + 144\\pi = 216\\pi\\,\\text{cm}^2$.\n"
            "Portanto, $\\dfrac{A_{\\text{esfera}}}{A_{\\text{cilindro}}} = \\dfrac{144\\pi}{216\\pi} = \\dfrac{2}{3}$ "
            "(o celebre resultado de Arquimedes).\n\n"
            "**Resposta:** a) $288\\pi$ e $432\\pi\\,\\text{cm}^3$ (razão $2/3$); b) $144\\pi$ e $216\\pi\\,\\text{cm}^2$ (razão $2/3$)."
        ),
        "from fractions import Fraction\nv_e, v_c = Fraction(4, 3) * 6**3, 6**2 * 12\na_e, a_c = 4 * 6**2, 2 * 6**2 + 2 * 6 * 12\nRESULT = (int(v_e), v_c, v_e/v_c, a_e, a_c, Fraction(a_e, a_c))",
        "(288, 432, Fraction(2, 3), 144, 216, Fraction(2, 3))",
    )

    # 13 — 2017 Nível 2 Q02 — Nível 2 — algebra — medio
    add_item(
        13,
        "obm:2017:Fase Única:Nível 2:Q02",
        "algebra",
        "Nível 2",
        "medio",
        "funcao_inversa_homografica",
        "Inversão da função racional f(x) = (2x + 3)/(x - 1) e determinação de seu domínio e imagem",
        "Isolar x em função de y = (2x + 3)/(x - 1) e identificar o valor excluído da imagem (y = 2).",
        "y(x - 1) = 2x + 3 => x(y - 2) = y + 3 => f⁻¹(y) = (y + 3)/(y - 2) para y != 2; f⁻¹(7) = 10/5 = 2.",
        "Função racional bijetora f(x) = (2x + 3) / (x - 1) definida em R \\ {1}.",
        "Expressão explícita da função inversa f⁻¹(y), seu domínio e valor f⁻¹(7).",
        "Explicitar a exclusão da assíntota horizontal y = 2 na imagem de f.",
        "Inversa de uma função racional homográfica",
        (
            "Considere a função racional definida para $x \\in \\mathbb{R} \\setminus \\{1\\}$ por:\n"
            "$$f(x) = \\frac{2x + 3}{x - 1}.$$\n\n"
            "a) Isolando $x$ em função de $y = f(x)$, determine a fórmula da função inversa $f^{-1}(y)$ "
            "e indique o único número real que não pertence ao domínio de $f^{-1}$.\n"
            "b) Calcule $f^{-1}(7)$ e verifique diretamente que $f\\bigl(f^{-1}(7)\\bigr) = 7$."
        ),
        "Multiplique ambos os lados de $y = \\dfrac{2x + 3}{x - 1}$ por $(x - 1)$, agrupe os termos com $x$ no mesmo membro e coloque $x$ em evidência.",
        (
            "**a)** Partindo de $y = \\dfrac{2x + 3}{x - 1}$ (com $x \\ne 1$):\n"
            "$$y(x - 1) = 2x + 3 \\implies xy - 2x = y + 3 \\implies x(y - 2) = y + 3 \\implies x = \\frac{y + 3}{y - 2}.$$\n"
            "Logo, $f^{-1}(y) = \\dfrac{y + 3}{y - 2}$, cujo domínio é $\\mathbb{R} \\setminus \\{2\\}$ "
            "(o valor $y = 2$ anula o denominador e nunca é atingido por $f$).\n\n"
            "**b)** $f^{-1}(7) = \\dfrac{7 + 3}{7 - 2} = \\dfrac{10}{5} = 2$. "
            "Conferência: $f(2) = \\dfrac{2(2) + 3}{2 - 1} = \\dfrac{7}{1} = 7$.\n\n"
            "**Resposta:** a) $f^{-1}(y) = \\dfrac{y + 3}{y - 2}$ ($y \\ne 2$); b) $f^{-1}(7) = 2$."
        ),
        "import sympy as sp\nx, y = sp.symbols('x y')\nfinv = sp.solve(sp.Eq(y, (2*x + 3)/(x - 1)), x)[0]\nRESULT = (str(finv), int(finv.subs(y, 7)))",
        "('(y + 3)/(y - 2)', 2)",
    )

    # 14 — 2017 Nível 2 Q03 — Nível 2 — combinatoria — dificil
    add_item(
        14,
        "obm:2017:Fase Única:Nível 2:Q03",
        "combinatoria",
        "Nível 2",
        "dificil",
        "inclusao_exclusao_multiplos_2_3_5",
        "Contagem de inteiros de 1 a 120 divisíveis por 2, 3 ou 5 e de inteiros coprimos com 30",
        "Aplicar Princípio da Inclusão-Exclusão aos três conjuntos de múltiplos em {1,...,120}.",
        "|A2∪A3∪A5| = 60 + 40 + 24 - 20 - 12 - 8 + 4 = 88; coprimos com 30 = 120 - 88 = 32.",
        "Intervalo discreto {1, 2, ..., 120} e divisores primos 2, 3 e 5.",
        "Quantidade de elementos divisíveis por pelo menos um entre 2, 3 e 5, e quantidade de elementos coprimos com 30.",
        "Conectar inclusão-exclusão ao valor da função totiente em múltiplos de 30.",
        "Inclusão-Exclusão de múltiplos de 2, 3 e 5 até 120",
        (
            "Considere o conjunto $U = \\{1, 2, 3, \\dots, 120\\}$.\n\n"
            "a) Por contagem da união com correção de interseções (inclusão e exclusão), calcule quantos "
            "elementos de $U$ são múltiplos de $2$, $3$ ou $5$.\n"
            "b) Deduzindo do item anterior, quantos elementos de $U$ são primos entre si com $30$?"
        ),
        "Calcule $|A_2| = 60, |A_3| = 40, |A_5| = 24$, subtraia as interseções duplas ($|A_6|, |A_{10}|, |A_{15}|$) e some de volta a interseção tripla ($|A_{30}|$).",
        (
            "**a)** Denotando por $A_d$ o conjunto dos múltiplos de $d$ em $U = \\{1, \\dots, 120\\}$, temos:\n"
            "- Individuais: $|A_2| = 60$, $|A_3| = 40$, $|A_5| = 24$;\n"
            "- Interseções duplas: $|A_6| = 20$, $|A_{10}| = 12$, $|A_{15}| = 8$;\n"
            "- Interseção tripla: $|A_{30}| = 4$.\n\n"
            "Pelo Princípio da Inclusão-Exclusão:\n"
            "$$|A_2 \\cup A_3 \\cup A_5| = (60 + 40 + 24) - (20 + 12 + 8) + 4 = 124 - 40 + 4 = 88.$$\n\n"
            "**b)** Como $30 = 2 \\cdot 3 \\cdot 5$, um inteiro é coprimo com $30$ se, e somente se, não é "
            "divisível por $2$, nem por $3$, nem por $5$. Logo há $120 - 88 = 32$ elementos.\n\n"
            "**Resposta:** a) $88$; b) $32$."
        ),
        "import math\nmult = sum(1 for n in range(1, 121) if n % 2 == 0 or n % 3 == 0 or n % 5 == 0)\ncopr = sum(1 for n in range(1, 121) if math.gcd(n, 30) == 1)\nRESULT = (mult, copr)",
        "(88, 32)",
    )

    # 15 — 2017 Nível 2 Q04 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        15,
        "obm:2017:Fase Única:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "equacao_diofantina_linear_pacotes_3_5",
        "Enumeração completa das soluções inteiras não negativas de 3x + 5y = 47 e minimização de x + y",
        "Reduzir módulo 3 para parametrizar y = 3k + 1 e x = 14 - 5k e aplicar x, y >= 0.",
        "5y ≡ 47 ≡ 2 (mod 3) => 2y ≡ 2 => y = 3k + 1; 3x = 47 - 5(3k+1) = 42 - 15k => x = 14 - 5k; k ∈ {0, 1, 2} => (14,1), (9,4), (4,7); menor soma x+y = 11 em (4,7).",
        "Equação linear diofantina 3x + 5y = 47 com x, y inteiros não negativos.",
        "Todas as soluções (x, y) não negativas e o par que minimiza o total x + y.",
        "Parametrizar sistematicamente via congruência módulo 3 em vez de tentativa desordenada.",
        "Soluções não negativas e mínimo de $x + y$ em $3x + 5y = 47$",
        (
            "Uma papelaria vende cadernos apenas em pacotes de $3$ unidades ou em pacotes de $5$ unidades. "
            "Para comprar exatamente $47$ cadernos, um cliente resolve a equação $3x + 5y = 47$, em que "
            "$x$ e $y$ são inteiros não negativos.\n\n"
            "a) Utilizando congruência módulo $3$, liste todas as soluções $(x, y)$ com $x, y \\ge 0$.\n"
            "b) Qual dessas soluções exige o mínimo de pacotes ($x + y$)?"
        ),
        "Reduza $3x + 5y = 47$ módulo $3$ para descobrir o resto de $y$ por $3$ ($2y \\equiv 2 \\pmod 3 \\implies y \\equiv 1 \\pmod 3$).",
        (
            "**a)** Tomando a equação módulo $3$, temos $5y \\equiv 47 \\pmod 3 \\implies 2y \\equiv 2 \\pmod 3 \\implies y \\equiv 1 \\pmod 3$. "
            "Escrevendo $y = 3k + 1$ ($k \\ge 0$) e substituindo em $3x + 5y = 47$:\n"
            "$$3x + 5(3k + 1) = 47 \\implies 3x = 42 - 15k \\implies x = 14 - 5k.$$\n"
            "Impondo $x \\ge 0 \\iff 14 - 5k \\ge 0 \\iff k \\in \\{0, 1, 2\\}$, obtemos exatamente três soluções:\n"
            "- $k = 0$: $(x, y) = (14, 1)$ (total $15$ pacotes);\n"
            "- $k = 1$: $(x, y) = (9, 4)$ (total $13$ pacotes);\n"
            "- $k = 2$: $(x, y) = (4, 7)$ (total $11$ pacotes).\n\n"
            "**b)** O menor total de pacotes é $11$, obtido com $x = 4$ pacotes de $3$ e $y = 7$ pacotes de $5$.\n\n"
            "**Resposta:** a) $(14, 1), (9, 4), (4, 7)$; b) $(4, 7)$ com $11$ pacotes."
        ),
        "sols = [(x, y) for y in range(10) for x in range(20) if 3*x + 5*y == 47]\nbest = min(sols, key=lambda p: p[0] + p[1])\nRESULT = (sols, best, sum(best))",
        "([(14, 1), (9, 4), (4, 7)], (4, 7), 11)",
    )

    # 16 — 2017 Nível 2 Q05 — Nível 2 — geometria — dificil (SVG)
    add_item(
        16,
        "obm:2017:Fase Única:Nível 2:Q05",
        "geometria",
        "Nível 2",
        "dificil",
        "trapezio_isosceles_circunscritivel_pitot",
        "Raio da circunferência inscrita em um trapézio isósceles de bases 4 cm e 16 cm pelo Teorema de Pitot",
        "Aplicar Pitot (soma das bases = soma dos lados oblíquos) para achar lado oblíquo 10 cm e Pitágoras para 2r = 8 cm.",
        "KL + MN = KN + LM = 20 => KL = MN = 10 cm; projeção HM = (16 - 4)/2 = 6 cm => h = 2r = sqrt(10² - 6²) = 8 cm => r = 4 cm; área trapézio = 80 cm², círculo = 16π cm².",
        "Trapézio isósceles KLMN circunscrito a uma circunferência, com bases paralelas KN = 4 cm e LM = 16 cm.",
        "Comprimento dos lados oblíquos pelo Teorema de Pitot, raio r do círculo inscrito e área exata do círculo e do trapézio.",
        "Conectar o Teorema de Pitot à média geométrica h = sqrt(b_1 · b_2) = 8.",
        "Trapézio isósceles circunscrito e Teorema de Pitot",
        (
            "O esquema mostra uma circunferência (centro $O$, raio $r$) tangenciando internamente os quatro "
            "segmentos do trapézio isósceles $KLMN$, cujas bases paralelas medem $KN = 4\\,\\text{cm}$ "
            "e $LM = 16\\,\\text{cm}$.\n\n"
            "a) Usando o Teorema de Pitot para quadriláteros circunscritíveis, determine o comprimento "
            "dos lados oblíquos $KL$ e $NM$.\n"
            "b) Obtenha o raio $r$ e a superfície total desse quadrilátero."
        ),
        "Pelo Teorema de Pitot, $KL + NM = KN + LM$; em seguida, baixe a altura $NH = 2r$ sobre $LM$ e aplique Pitágoras no triângulo retângulo $NHM$ de cateto $HM = \\frac{16 - 4}{2} = 6$.",
        (
            "**a)** Como o quadrilátero $KLMN$ circunscreve uma circunferência, o Teorema de Pitot "
            "assegura que as somas de lados opostos são iguais:\n"
            "$$KL + NM = KN + LM = 4 + 16 = 20\\,\\text{cm}.$$\n"
            "Sendo o trapézio isósceles ($KL = NM$), cada lado oblíquo mede $10\\,\\text{cm}$.\n\n"
            "**b)** Baixando a altura $NH$ sobre $LM$, temos $HM = \\dfrac{16 - 4}{2} = 6\\,\\text{cm}$ e "
            "$NH = 2r$ (diâmetro da circunferência tangente às duas bases). No triângulo retângulo $NHM$:\n"
            "$$(2r)^2 + 6^2 = 10^2 \\implies (2r)^2 = 64 \\implies 2r = 8 \\implies r = 4\\,\\text{cm}.$$\n"
            "A área do trapézio vale $\\dfrac{(4 + 16) \\cdot 8}{2} = 80\\,\\text{cm}^2$.\n\n"
            "**Resposta:** a) $10\\,\\text{cm}$; b) $r = 4\\,\\text{cm}$ e área $80\\,\\text{cm}^2$."
        ),
        "import math\nleg = (4 + 16) // 2\nh = math.isqrt(leg**2 - ((16 - 4) // 2)**2)\nr = h // 2\narea = (4 + 16) * h // 2\nRESULT = (leg, r, area)",
        "(10, 4, 80)",
        figure=QuestionFigure(
            url=fig_16,
            alt="Trapézio isósceles KLMN de bases 4 cm e 16 cm com circunferência inscrita",
            caption="Circunferência de raio r inscrita no trapézio isósceles KLMN (KN = 4 cm, LM = 16 cm).",
        ),
        figure_archetype="trapezio_isosceles_circunferencia_inscrita",
    )

    # 17 — 2017 Nível 2 Q06 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        17,
        "obm:2017:Fase Única:Nível 2:Q06",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "dizima_periodica_composta_geratriz",
        "Conversão da dízima periódica composta 0,2363636... em fração geratriz irredutível e 100º dígito decimal",
        "Multiplicar por 1000 e por 10 para cancelar a parte periódica e analisar a paridade da posição decimal.",
        "1000x - 10x = 236 - 2 = 234 => x = 234/990 = 13/55; posições pares >= 2 têm dígito 3, ímpares >= 3 têm dígito 6 => 100ª casa = 3.",
        "Dízima periódica composta x = 0,2363636... (anteperíodo 2, período 36).",
        "Fração geratriz irredutível de x e algarismo que ocupa a 100ª casa decimal após a vírgula.",
        "Exigir derivação algébrica da geratriz sem uso mecânico de fórmula decorada.",
        "Fração geratriz e posição decimal de dízima composta",
        (
            "Analise o número racional periódico $x = 0{,}2363636\\dots = 0{,}2\\overline{36}$.\n\n"
            "a) Multiplicando $x$ por potências convenientes de $10$, deduza sua fração geratriz na forma irredutível.\n"
            "b) Qual algarismo ocupa exatamente a $100^\\text{a}$ casa decimal após a vírgula na representação de $x$?"
        ),
        "Calcule $1000x - 10x$ para cancelar integralmente a cauda periódica $0{,}3636\\dots$; em (b), observe que todas as casas de ordem par a partir da $2^\\text{a}$ contêm o mesmo dígito.",
        (
            "**a)** Multiplicando $x = 0{,}2363636\\dots$ por $10$ e por $1000$:\n"
            "$$1000x = 236{,}363636\\dots, \\qquad 10x = 2{,}363636\\dots$$\n"
            "Subtraindo a segunda equação da primeira:\n"
            "$$990x = 234 \\implies x = \\frac{234}{990} = \\frac{13}{55}$$\n"
            "(dividindo numerador e denominador por $\\operatorname{mdc}(234, 990) = 18$).\n\n"
            "**b)** A $1^\\text{a}$ casa decimal é $2$. A partir da $2^\\text{a}$ casa, o bloco $(3, 6)$ "
            "se repete indefinidamente: casas **pares** ($2^\\text{a}, 4^\\text{a}, 6^\\text{a}, \\dots$) "
            "recebem o dígito $3$, e casas **ímpares** ($3^\\text{a}, 5^\\text{a}, \\dots$) recebem o dígito $6$. "
            "Como $100$ é par, a $100^\\text{a}$ casa decimal é $3$.\n\n"
            "**Resposta:** a) $\\dfrac{13}{55}$; b) Algarismo $3$."
        ),
        "from fractions import Fraction\nf = Fraction(234, 990)\ndec = '2' + '36' * 60\nRESULT = (f, int(dec[99]))",
        "(Fraction(13, 55), 3)",
    )

    # 18 — 2017 Nível 3 Q01 — Nível 3 — combinatoria — medio
    add_item(
        18,
        "obm:2017:Fase Única:Nível 3:Q01",
        "combinatoria",
        "Nível 3",
        "medio",
        "teorema_colunas_pascal_taco_hoquei",
        "Demonstração por indução do Teorema das Colunas (taco de hóquei) Σ_{k=3}^n C(k,3) = C(n+1,4) e aplicação",
        "Usar a Relação de Stifel C(m, 3) + C(m, 4) = C(m+1, 4) no passo indutivo e avaliar para n = 10.",
        "Base n=3: C(3,3)=1=C(4,4); passo: C(n+1,4) + C(n+1,3) = C(n+2,4); para n=10 dá C(11,4) = 330.",
        "Soma binomial Σ_{k=3}^n C(k, 3) para n >= 3.",
        "Prova por indução da identidade do taco de hóquei e valor exato para n = 10.",
        "Destacar o papel central da Relação de Stifel no passo indutivo.",
        "Identidade do taco de hóquei no Triângulo de Pascal",
        (
            "a) Utilizando indução matemática em $n \\ge 3$ e a Relação de Stifel "
            "$\\binom{m}{r} + \\binom{m}{r - 1} = \\binom{m + 1}{r}$, prove a identidade das colunas:\n"
            "$$\\sum_{k=3}^{n} \\binom{k}{3} = \\binom{n + 1}{4}.$$\n"
            "b) Empregue essa identidade para calcular $\\binom{3}{3} + \\binom{4}{3} + \\binom{5}{3} + \\dots + \\binom{10}{3}$."
        ),
        "Verifique o caso base $n = 3$ ($\\binom{3}{3} = \\binom{4}{4} = 1$); no passo indutivo, some $\\binom{n+1}{3}$ à hipótese $\\binom{n+1}{4}$ e aplique Stifel.",
        (
            "**a)** **Caso base ($n = 3$):** $\\binom{3}{3} = 1 = \\binom{4}{4}$, verdadeiro.\n"
            "**Passo indutivo:** suponha válido para $n \\ge 3$. Somando o termo $k = n + 1$:\n"
            "$$\\sum_{k=3}^{n+1} \\binom{k}{3} = \\binom{n + 1}{4} + \\binom{n + 1}{3} = \\binom{n + 2}{4}$$\n"
            "(pela Relação de Stifel com $m = n + 1$ e $r = 4$), completando a indução.\n\n"
            "**b)** Aplicando com $n = 10$:\n"
            "$$\\sum_{k=3}^{10} \\binom{k}{3} = \\binom{11}{4} = \\frac{11 \\times 10 \\times 9 \\times 8}{24} = 330.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $330$."
        ),
        "import math\ns = sum(math.comb(k, 3) for k in range(3, 11))\nassert s == math.comb(11, 4)\nRESULT = s",
        "330",
    )

    # 19 — 2017 Nível 3 Q02 — Nível 3 — teoria-dos-numeros — medio
    add_item(
        19,
        "obm:2017:Fase Única:Nível 3:Q02",
        "teoria-dos-numeros",
        "Nível 3",
        "medio",
        "inverso_modular_congruencia_linear_mod19",
        "Cálculo do inverso modular de 7 módulo 19, resolução de 7x ≡ 5 (mod 19) e valor de 7¹⁷ (mod 19)",
        "Encontrar 7⁻¹ ≡ 11 (mod 19), resolver 7x ≡ 5 multiplicando por 11 e notar que 7¹⁷ ≡ 7⁻¹ pelo Pequeno Teorema de Fermat.",
        "7·11 = 77 = 4·19 + 1 => 7⁻¹ ≡ 11 (mod 19); x ≡ 5·11 = 55 ≡ 17 (mod 19); 7¹⁸ ≡ 1 => 7¹⁷ ≡ 7⁻¹ ≡ 11 (mod 19).",
        "Corpo finito Z/19Z e congruência linear 7x ≡ 5 (mod 19).",
        "Inverso multiplicativo de 7 módulo 19, solução de 7x ≡ 5 (mod 19) e resto de 7¹⁷ módulo 19.",
        "Relacionar o inverso modular diretamente à potência p - 2 em Z/pZ.",
        "Inverso modular e potência $7^{17}$ módulo 19",
        (
            "Trabalhando com aritmética modular de módulo primo $19$:\n\n"
            "a) Encontre o inteiro $u \\in \\{1, \\dots, 18\\}$ que satisfaz $7u \\equiv 1 \\pmod{19}$ "
            "(inverso multiplicativo de $7$) e empregue-o para resolver $7x \\equiv 5 \\pmod{19}$.\n"
            "b) Sem expandir $7^{17}$, deduza rapidamente o resto de $7^{17}$ módulo $19$."
        ),
        "Em (a), note que $4 \\times 19 + 1 = 77 = 7 \\times 11$. Em (b), use que $7^{18} \\equiv 1 \\pmod{19}$, logo $7^{17} \\equiv 7^{-1} \\pmod{19}$.",
        (
            "**a)** Como $7 \\times 11 = 77 = 4 \\times 19 + 1$, temos $7 \\cdot 11 \\equiv 1 \\pmod{19}$, "
            "portanto $u = 11$ é o inverso multiplicativo de $7$ módulo $19$. "
            "Multiplicando $7x \\equiv 5 \\pmod{19}$ por $11$:\n"
            "$$x \\equiv 11 \\cdot 5 = 55 = 2 \\cdot 19 + 17 \\equiv 17 \\pmod{19}.$$\n\n"
            "**b)** Como $19$ é primo e $19 \\nmid 7$, vale $7^{18} \\equiv 1 \\pmod{19}$. "
            "Multiplicando ambos os lados pelo inverso $11$:\n"
            "$$7^{17} \\equiv 11 \\cdot 7^{18} \\equiv 11 \\pmod{19}.$$\n\n"
            "**Resposta:** a) Inverso $11$ e $x \\equiv 17 \\pmod{19}$; b) $11$."
        ),
        "u = pow(7, -1, 19)\nx = (5 * u) % 19\np17 = pow(7, 17, 19)\nRESULT = (u, x, p17)",
        "(11, 17, 11)",
    )

    # 20 — 2017 Nível 3 Q03 — Nível 3 — geometria — dificil
    add_item(
        20,
        "obm:2017:Fase Única:Nível 3:Q03",
        "geometria",
        "Nível 3",
        "dificil",
        "lei_dos_senos_circunraio_triangulo_30_45_105",
        "Determinação exata dos três lados de um triângulo de ângulos 30°, 45° e 105° inscrito em círculo de raio 10",
        "Aplicar a Lei dos Senos generalizada a/sen A = 2R e decompor sen(105°) = sen(60° + 45°).",
        "2R = 20 => a = 20·(1/2) = 10, b = 20·(√2/2) = 10√2, c = 20·(√6+√2)/4 = 5(√6 + √2).",
        "Triângulo ABC com ângulos internos A = 30°, B = 45° e circunraio R = 10 cm.",
        "Medidas exatas dos três lados BC, AC e AB em forma radical.",
        "Integrar a Lei dos Senos generalizada à identidade trigonométrica de soma de arcos.",
        "Lei dos Senos generalizada no triângulo $30^\\circ$-$45^\\circ$-$105^\\circ$",
        (
            "Um triângulo $ABC$ possui ângulos internos $\\angle A = 30^\\circ$ e $\\angle B = 45^\\circ$, "
            "estando inscrito em uma circunferência de raio $R = 10\\,\\text{cm}$.\n\n"
            "a) Usando a relação $a / \\operatorname{sen} A = 2R$ no círculo circunscrito, "
            "obtenha os comprimentos exatos dos lados $BC$ e $AC$.\n"
            "b) Calculando $\\operatorname{sen} 105^\\circ$ como $\\operatorname{sen}(60^\\circ + 45^\\circ)$, "
            "encontre o comprimento exato do lado $AB$."
        ),
        "Como $2R = 20\\,\\text{cm}$, cada lado mede $20\\operatorname{sen}(\\text{ângulo oposto})$; use $\\operatorname{sen}(60^\\circ + 45^\\circ) = \\operatorname{sen} 60^\\circ \\cos 45^\\circ + \\cos 60^\\circ \\operatorname{sen} 45^\\circ$.",
        (
            "**a)** Como $2R = 20\\,\\text{cm}$, pela Lei dos Senos generalizada:\n"
            "- $BC = 2R\\operatorname{sen} 30^\\circ = 20 \\cdot \\dfrac{1}{2} = 10\\,\\text{cm}$;\n"
            "- $AC = 2R\\operatorname{sen} 45^\\circ = 20 \\cdot \\dfrac{\\sqrt{2}}{2} = 10\\sqrt{2}\\,\\text{cm}$.\n\n"
            "**b)** O terceiro ângulo mede $\\angle C = 180^\\circ - 30^\\circ - 45^\\circ = 105^\\circ$. "
            "Pela fórmula do seno da soma:\n"
            "$$\\operatorname{sen} 105^\\circ = \\operatorname{sen}(60^\\circ + 45^\\circ) = \\frac{\\sqrt{3}}{2}\\cdot\\frac{\\sqrt{2}}{2} + \\frac{1}{2}\\cdot\\frac{\\sqrt{2}}{2} = \\frac{\\sqrt{6} + \\sqrt{2}}{4}.$$\n"
            "Logo:\n"
            "$$AB = 20 \\cdot \\frac{\\sqrt{6} + \\sqrt{2}}{4} = 5(\\sqrt{6} + \\sqrt{2})\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $BC = 10\\,\\text{cm}$ e $AC = 10\\sqrt{2}\\,\\text{cm}$; b) $AB = 5(\\sqrt{6} + \\sqrt{2})\\,\\text{cm}$."
        ),
        "import sympy as sp\nbc = 20 * sp.sin(sp.pi/6)\nac = 20 * sp.sin(sp.pi/4)\nab = sp.simplify(20 * sp.sin(7*sp.pi/12))\nRESULT = (int(bc), str(ac), str(sp.expand(ab)))",
        "(10, '10*sqrt(2)', '5*sqrt(2) + 5*sqrt(6)')",
    )

    # 21 — 2017 Nível 3 Q04 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        21,
        "obm:2017:Fase Única:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "mdc_polinomial_n2_mais_1_e_n_mais_1",
        "Classificação completa de mdc(n² + 1, n + 1) segundo a paridade do inteiro n",
        "Aplicar a divisão euclidiana n² + 1 = (n + 1)(n - 1) + 2 para restringir o MDC aos divisores de 2.",
        "mdc(n²+1, n+1) = mdc(2, n+1) => vale 2 quando n é ímpar e vale 1 quando n é par.",
        "Par de expressões inteiras n² + 1 e n + 1 para n ∈ Z.",
        "Prova de que mdc(n² + 1, n + 1) ∈ {1, 2} e caracterização exata de quando ocorre cada valor.",
        "Mostrar redução euclidiana polinomial aplicada a inteiros arbitrários.",
        "Classificação de $\\operatorname{mdc}(n^2 + 1,\\; n + 1)$ por paridade",
        (
            "Para um inteiro arbitrário $n$, considere $d_n = \\operatorname{mdc}(n^2 + 1,\\; n + 1)$.\n\n"
            "a) Escrevendo $n^2 + 1 = (n + 1)(n - 1) + 2$, prove que $d_n$ só pode assumir os valores $1$ ou $2$.\n"
            "b) Determine exatamente para quais inteiros $n$ ocorre $d_n = 2$ e para quais ocorre $d_n = 1$."
        ),
        "Como $n^2 + 1 = (n + 1)(n - 1) + 2$, vale $\\operatorname{mdc}(n^2 + 1, n + 1) = \\operatorname{mdc}(2, n + 1)$; analise agora se $n + 1$ é par ou ímpar.",
        (
            "**a)** Usando a identidade algébrica $n^2 + 1 = (n + 1)(n - 1) + 2$, pela propriedade "
            "fundamental do algoritmo de Euclides:\n"
            "$$d_n = \\operatorname{mdc}(n^2 + 1,\\; n + 1) = \\operatorname{mdc}\\bigl((n + 1)(n - 1) + 2,\\; n + 1\\bigr) = \\operatorname{mdc}(2,\\; n + 1).$$\n"
            "Como $d_n$ divide $2$ e é positivo, só pode valer $1$ ou $2$.\n\n"
            "**b)** Analisando $\\operatorname{mdc}(2, n + 1)$:\n"
            "- Se **$n$ é ímpar**, então $n + 1$ é par, logo $2 \\mid (n + 1)$ e $d_n = 2$.\n"
            "- Se **$n$ é par**, então $n + 1$ é ímpar, logo $2 \\nmid (n + 1)$ e $d_n = 1$.\n\n"
            "**Resposta:** a) Demonstrado; b) $d_n = 2$ para $n$ ímpar e $d_n = 1$ para $n$ par."
        ),
        "import math\nodd_ok = all(math.gcd(n*n + 1, n + 1) == 2 for n in range(-51, 52, 2))\neven_ok = all(math.gcd(n*n + 1, n + 1) == 1 for n in range(-50, 52, 2))\nRESULT = (odd_ok, even_ok)",
        "(True, True)",
    )

    # 22 — 2017 Nível 3 Q05 — Nível 3 — geometria — dificil
    add_item(
        22,
        "obm:2017:Fase Única:Nível 3:Q05",
        "geometria",
        "Nível 3",
        "dificil",
        "cone_planificacao_setor_216_graus",
        "Construção de cone circular reto a partir de setor circular de raio 15 cm e ângulo central 216°",
        "Igualar o arco do setor ao perímetro da base do cone (2πr = (216/360)·2πg), achar h por Pitágoras e calcular V.",
        "g = 15 => r = 15·(3/5) = 9 cm => h = sqrt(15² - 9²) = 12 cm => V = (1/3)π·81·12 = 324π cm³.",
        "Setor circular metálico de raio 15 cm e ângulo 216° enrolado sem sobreposição em cone circular reto.",
        "Raio da base r, altura h e volume exato V do cone formado.",
        "Relacionar geometria plana da planificação à métrica espacial do cone.",
        "Volume de cone reto formado a partir de um setor circular",
        (
            "Um funil cônico (cone circular reto sem tampa) é confeccionado enrolando-se, sem "
            "sobreposição, um setor circular de papelão de raio $g = 15\\,\\text{cm}$ e abertura angular "
            "de $216^\\circ$.\n\n"
            "a) Igualando o comprimento do arco do setor ao perímetro da base circular, obtenha o "
            "raio da base $r$ e a altura $h$ do cone.\n"
            "b) Determine a capacidade volumétrica exata $V$ desse cone em função de $\\pi$."
        ),
        "A fração de volta completa é $\\dfrac{216^\\circ}{360^\\circ} = \\dfrac{3}{5}$, logo $r = \\dfrac{3}{5}g$; depois use $g^2 = r^2 + h^2$ para achar $h$.",
        (
            "**a)** O arco do setor mede $\\dfrac{216^\\circ}{360^\\circ} \\cdot 2\\pi g = \\dfrac{3}{5} \\cdot 2\\pi(15) = 18\\pi\\,\\text{cm}$. "
            "Igualando ao perímetro $2\\pi r$ da base do cone:\n"
            "$$2\\pi r = 18\\pi \\implies r = 9\\,\\text{cm}.$$\n"
            "Como a geratriz $g = 15\\,\\text{cm}$, o raio $r = 9\\,\\text{cm}$ e a altura $h$ formam um "
            "triângulo retângulo:\n"
            "$$h = \\sqrt{15^2 - 9^2} = \\sqrt{225 - 81} = \\sqrt{144} = 12\\,\\text{cm}.$$\n\n"
            "**b)** O volume do cone vale:\n"
            "$$V = \\frac{1}{3}\\pi r^2 h = \\frac{1}{3}\\pi \\cdot 9^2 \\cdot 12 = 324\\pi\\,\\text{cm}^3.$$\n\n"
            "**Resposta:** a) $r = 9\\,\\text{cm}$ e $h = 12\\,\\text{cm}$; b) $V = 324\\pi\\,\\text{cm}^3$."
        ),
        "import math, sympy as sp\nr = 15 * 216 // 360\nh = math.isqrt(15**2 - r**2)\nV = sp.Rational(1, 3) * sp.pi * r**2 * h\nRESULT = (r, h, str(V))",
        "(9, 12, '324*pi')",
    )

    # 23 — 2017 Nível 3 Q06 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        23,
        "obm:2017:Fase Única:Nível 3:Q06",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "inducao_divisibilidade_7_exponencial",
        "Prova por indução matemática de que 7 divide 3^{2n+1} + 2^{n+2} para todo inteiro positivo n",
        "Verificar base n = 1 (35 = 5·7) e reescrever 3^{2n+3} + 2^{n+3} = 2(3^{2n+1} + 2^{n+2}) + 7·3^{2n+1}.",
        "Base n=1: 27 + 8 = 35; passo: 9·3^{2n+1} + 2·2^{n+2} = 2(3^{2n+1} + 2^{n+2}) + 7·3^{2n+1}, ambos múltiplos de 7.",
        "Expressão exponencial A_n = 3^{2n+1} + 2^{n+2} para inteiros n >= 1.",
        "Demonstração completa por indução matemática de que 7 | A_n e conferência por aritmética modular.",
        "Exigir a estrutura formal da indução (base, hipótese e passo) além da conferência via 9 ≡ 2 (mod 7).",
        "Divisibilidade de $3^{2n+1} + 2^{n+2}$ por 7 via indução",
        (
            "Considere a sequência inteira $A_n = 3^{2n + 1} + 2^{n + 2}$, indexada por $n \\in \\mathbb{Z}_{>0}$.\n\n"
            "a) Demonstre por indução matemática em $n$ que $A_n$ é sempre múltiplo de $7$.\n"
            "b) Confirme o resultado diretamente por congruência módulo $7$, observando que $3^2 = 9 \\equiv 2 \\pmod 7$."
        ),
        "No passo indutivo, escreva $A_{n+1} = 9 \\cdot 3^{2n+1} + 2 \\cdot 2^{n+2}$ e decomponha $9 = 2 + 7$ para isolar $2 A_n$.",
        (
            "**a)** **Caso base ($n = 1$):** $A_1 = 3^3 + 2^3 = 27 + 8 = 35 = 7 \\times 5$, múltiplo de $7$.\n"
            "**Hipótese indutiva:** suponha $7 \\mid A_n$ para algum $n \\ge 1$.\n"
            "**Passo indutivo:** reescrevemos $A_{n+1}$ separando o fator $2$:\n"
            "$$A_{n+1} = 3^{2n+3} + 2^{n+3} = 9 \\cdot 3^{2n+1} + 2 \\cdot 2^{n+2} = (2 + 7)\\cdot 3^{2n+1} + 2 \\cdot 2^{n+2}$$\n"
            "$$= 2\\bigl(3^{2n+1} + 2^{n+2}\\bigr) + 7 \\cdot 3^{2n+1} = 2A_n + 7 \\cdot 3^{2n+1}.$$\n"
            "Como $7 \\mid A_n$ (hipótese) e $7 \\mid 7 \\cdot 3^{2n+1}$, segue $7 \\mid A_{n+1}$, encerrando a indução.\n\n"
            "**b)** Por aritmética modular, como $3^2 = 9 \\equiv 2 \\pmod 7$:\n"
            "$$A_n = 3 \\cdot (3^2)^n + 4 \\cdot 2^n \\equiv 3 \\cdot 2^n + 4 \\cdot 2^n = 7 \\cdot 2^n \\equiv 0 \\pmod 7.$$\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "RESULT = all((3**(2*n+1) + 2**(n+2)) % 7 == 0 for n in range(1, 30))",
        "True",
    )

    # 24 — 2017 Universitário Q01 — Universitário — logica — medio
    add_item(
        24,
        "obm:2017:Fase Única:Universitário:Q01",
        "logica",
        "Universitário",
        "medio",
        "casas_pombos_geometrico_quadrado_5_pontos",
        "Princípio das Casas dos Pombos geométrico para 5 pontos em um quadrado de lado 2 com cota √2",
        "Particionar o quadrado 2×2 em 4 subquadrados unitários de diâmetro √2 e exibir configuração extremal.",
        "4 subquadrados 1×1 cobrem o quadrado 2×2; dentre 5 pontos, ao menos 2 caem no mesmo subquadrado => distância <= diagonal √2. Os 4 vértices + centro atingem exatamente √2.",
        "Região quadrada fechada [0, 2] × [0, 2] contendo 5 pontos arbitrários.",
        "Prova de existência de um par a distância <= √2 e exibição explícita de 5 pontos cuja menor distância par a par é exatamente √2.",
        "Combinar argumento de particionamento geométrico com prova de otimalidade da cota √2.",
        "Cinco pontos no quadrado $2 \\times 2$ e cota extremal",
        (
            "Considere a região quadrada fechada $Q = [0, 2] \\times [0, 2]$ no plano euclidiano.\n\n"
            "a) Prove que, quaisquer que sejam $5$ pontos escolhidos em $Q$, existem sempre dois deles "
            "cuja distância euclidiana é no máximo $\\sqrt{2}$.\n"
            "b) Exiba explicitamente $5$ pontos em $Q$ tais que a menor distância entre dois pontos "
            "quaisquer do conjunto seja exatamente $\\sqrt{2}$, provando que a cota não pode ser melhorada."
        ),
        "Divida $Q$ em $4$ quadrados unitários de lado $1$ usando as retas $x = 1$ e $y = 1$; qual é a maior distância possível entre dois pontos dentro de um mesmo quadrado unitário?",
        (
            "**a)** Particione $Q = [0, 2] \\times [0, 2]$ em $4$ subquadrados fechados de lado $1$ "
            "(os quadrantes $[0,1]\\times[0,1]$, $[1,2]\\times[0,1]$, $[0,1]\\times[1,2]$ e $[1,2]\\times[1,2]$). "
            "Como distribuímos $5$ pontos em $4$ subquadrados, pelo Princípio das Casas dos Pombos "
            "ao menos $2$ pontos pertencem ao mesmo subquadrado de lado $1$. A distância máxima entre "
            "dois pontos em um quadrado de lado $1$ é o comprimento de sua diagonal, $\\sqrt{1^2 + 1^2} = \\sqrt{2}$.\n\n"
            "**b)** Tome os quatro vértices e o centro de $Q$: $(0, 0), (2, 0), (0, 2), (2, 2)$ e $(1, 1)$. "
            "As distâncias entre vértices distintos valem $2$ ou $2\\sqrt{2}$ (ambas $> \\sqrt{2}$), "
            "e a distância do centro $(1, 1)$ a qualquer vértice vale $\\sqrt{1^2 + 1^2} = \\sqrt{2}$. "
            "Logo, a distância mínima é exatamente $\\sqrt{2}$.\n\n"
            "**Resposta:** a) Demonstrado; b) $\\{(0,0), (2,0), (0,2), (2,2), (1,1)\\}$."
        ),
        "import math\npts = [(0,0), (2,0), (0,2), (2,2), (1,1)]\nmin_d2 = min((p[0]-q[0])**2 + (p[1]-q[1])**2 for i, p in enumerate(pts) for q in pts[i+1:])\nRESULT = min_d2",
        "2",
    )

    # 25 — 2017 Universitário Q02 — Universitário — teoria-dos-numeros — medio
    add_item(
        25,
        "obm:2017:Fase Única:Universitário:Q02",
        "teoria-dos-numeros",
        "Universitário",
        "medio",
        "inteiros_gauss_norma_soma_quadrados_221",
        "Fatoração no anel dos inteiros de Gauss Z[i] para obter duas decomposições de 221 em soma de dois quadrados",
        "Usar a multiplicatividade da norma N(z·w) = N(z)·N(w) sobre 13 = (3+2i)(3-2i) e 17 = (4+i)(4-i).",
        "(3+2i)(4+i) = 10 + 11i => 10² + 11² = 221; (3+2i)(4-i) = 14 + 5i => 14² + 5² = 221.",
        "Anel dos inteiros de Gauss Z[i] com norma N(a + bi) = a² + b² e o inteiro composto 221 = 13 · 17.",
        "Demonstração da multiplicatividade da norma e construção das duas representações de 221 como soma de dois quadrados positivos.",
        "Substituir tentativa e erro pela aritmética complexa em Z[i].",
        "Inteiros de Gauss e norma multiplicativa em $221$",
        (
            "No anel dos inteiros de Gauss $\\mathbb{Z}[i] = \\{a + bi : a, b \\in \\mathbb{Z}\\}$, define-se a "
            "norma $N(a + bi) = a^2 + b^2$.\n\n"
            "a) Mostre que a norma preserva produtos: $N(z \\cdot w) = N(z) \\cdot N(w)$ para quaisquer $z, w \\in \\mathbb{Z}[i]$.\n"
            "b) Partindo de $13 = N(3 + 2i)$ e $17 = N(4 \\pm i)$, efetue os produtos $(3 + 2i)(4 + i)$ e "
            "$(3 + 2i)(4 - i)$ para exibir dois pares distintos $(u, v)$ de inteiros positivos tais que $u^2 + v^2 = 221$."
        ),
        "Em (a), use $N(z) = |z|^2 = z\\bar{z}$ ou expanda $(ac - bd)^2 + (ad + bc)^2$. Em (b), tome a norma de cada um dos dois produtos complexos.",
        (
            "**a)** Como $N(z) = z\\bar{z}$ e o conjugado preserva produtos ($\\overline{zw} = \\bar{z}\\bar{w}$), temos:\n"
            "$$N(zw) = (zw)(\\overline{zw}) = (z\\bar{z})(w\\bar{w}) = N(z)\\,N(w).$$\n\n"
            "**b)** Efetuando os dois produtos em $\\mathbb{Z}[i]$:\n"
            "- $(3 + 2i)(4 + i) = (12 - 2) + (3 + 8)i = 10 + 11i \\implies 221 = N(10 + 11i) = 10^2 + 11^2$;\n"
            "- $(3 + 2i)(4 - i) = (12 + 2) + (-3 + 8)i = 14 + 5i \\implies 221 = N(14 + 5i) = 14^2 + 5^2$.\n"
            "Conferência: $100 + 121 = 221$ e $196 + 25 = 221$.\n\n"
            "**Resposta:** a) Demonstrado; b) $221 = 10^2 + 11^2 = 5^2 + 14^2$."
        ),
        "z1 = (3+2j)*(4+1j)\nz2 = (3+2j)*(4-1j)\np1 = tuple(sorted((abs(int(z1.real)), abs(int(z1.imag)))))\np2 = tuple(sorted((abs(int(z2.real)), abs(int(z2.imag)))))\nassert p1[0]**2 + p1[1]**2 == 221 and p2[0]**2 + p2[1]**2 == 221\nRESULT = sorted([p1, p2])",
        "[(5, 14), (10, 11)]",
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
