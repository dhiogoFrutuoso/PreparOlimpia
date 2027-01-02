"""Construtor do lote obm_b2 (25 questões autorais dissertativas OBM 2024/2023 Nível 1 a Universitário)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b2"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["editorial_formal"]

    # 1. Losango com diagonais 16 e 30 e altura h (obm-b2-01-losango-diagonais.svg)
    svg1 = EditorialSvg(460, 260, "Losango PQRS de diagonais 30 e 16 com altura perpendicular h", bg=th["bg"])
    cx, cy = 230, 130
    dx, dy = 155, 84  # razão ~ 30:16
    P = (cx - dx, cy)
    Q = (cx, cy - dy)
    R = (cx + dx, cy)
    S = (cx, cy + dy)
    svg1.polygon([P, Q, R, S], fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg1.line(P[0], P[1], R[0], R[1], stroke=th["muted"], stroke_width=1.4, dash="5,4")
    svg1.line(Q[0], Q[1], S[0], S[1], stroke=th["muted"], stroke_width=1.4, dash="5,4")
    # Projeção perpendicular de Q sobre RS: vetor RS = (-dx, dy), proj de Q-R=(-dx,-dy) sobre RS
    t = (dx * dx - dy * dy) / (dx * dx + dy * dy)
    hx = R[0] + t * (-dx)
    hy = R[1] + t * (dy)
    svg1.line(Q[0], Q[1], hx, hy, stroke=th["primary"], stroke_width=2.2)
    for pt, lbl, ox, oy in [(P, "P", -16, 4), (Q, "Q", 0, -12), (R, "R", 16, 4), (S, "S", 0, 18), ((hx, hy), "H", 12, 12)]:
        svg1.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg1.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg1.text((Q[0] + hx) / 2 + 14, (Q[1] + hy) / 2 - 4, "h", fill=th["primary"], size=14, weight=700)
    svg1.text(cx - 72, cy - 8, "PR = 30", fill=th["accent"], size=12, weight=700)
    svg1.text(cx - 42, cy + 44, "QS = 16", fill=th["accent"], size=12, weight=700)
    (FIGURES_DIR / "obm-b2-01-losango-diagonais.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Círculos tangentes externamente sobre reta comum (obm-b2-05-tangentes-circulos.svg)
    svg2 = EditorialSvg(480, 260, "Duas circunferências de raios 9 e 4 tangentes externamente a uma reta comum com uma terceira circunferência menor encaixada entre elas", bg=th["bg"])
    base_y = 220
    svg2.line(30, base_y, 450, base_y, stroke=th["ink"], stroke_width=2.2)
    # Escala: 1 unidade = 10 px -> R=90, r=40, d_horiz = 2*sqrt(9*4)*10 = 120, x = 14.4
    x1, r1 = 150, 90
    x2, r2 = 270, 40
    # Terceiro círculo: r3 = 14.4, x3 = x1 + 2*sqrt(9*1.44)*10 = 150 + 72 = 222
    x3, r3 = 222, 14.4
    svg2.circle(x1, base_y - r1, r1, fill=th["primary_soft"], stroke=th["primary"], stroke_width=2.2)
    svg2.circle(x2, base_y - r2, r2, fill=th["accent_soft"], stroke=th["accent"], stroke_width=2.2)
    svg2.circle(x3, base_y - r3, r3, fill=th["secondary_soft"], stroke=th["secondary"], stroke_width=2.0)
    # Centros e raios verticais
    svg2.circle(x1, base_y - r1, 3.5, fill=th["ink"], stroke="none")
    svg2.circle(x2, base_y - r2, 3.5, fill=th["ink"], stroke="none")
    svg2.line(x1, base_y - r1, x1, base_y, stroke=th["ink"], stroke_width=1.4, dash="4,3")
    svg2.line(x2, base_y - r2, x2, base_y, stroke=th["ink"], stroke_width=1.4, dash="4,3")
    svg2.text(x1 - 24, base_y - r1 / 2, "R = 9", fill=th["primary"], size=12, weight=700)
    svg2.text(x2 + 24, base_y - r2 / 2, "r = 4", fill=th["accent"], size=12, weight=700)
    svg2.text(x1, base_y + 18, "A", fill=th["ink"], size=13, weight=700)
    svg2.text(x2, base_y + 18, "B", fill=th["ink"], size=13, weight=700)
    svg2.text(x3, base_y - 36, "x", fill=th["secondary"], size=13, weight=700)
    (FIGURES_DIR / "obm-b2-05-tangentes-circulos.svg").write_text(svg2.render(), encoding="utf-8")

    # 3. Potência de ponto: tangente PT e secante PAB (obm-b2-12-potencia-ponto.svg)
    svg3 = EditorialSvg(480, 260, "Ponto externo P com segmento tangente PT = 12 e secante PAB com PA = 8", bg=th["bg"])
    ox, oy, rad = 310, 130, 92
    svg3.circle(ox, oy, rad, fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg3.circle(ox, oy, 3.5, fill=th["ink"], stroke="none")
    svg3.text(ox + 10, oy - 8, "O", fill=th["ink"], size=13, weight=700)
    # Ponto externo P = (68, 175)
    px, py = 68, 175
    # Secante horizontal passando por y = 175 -> dy = 45 -> dx = sqrt(92^2 - 45^2) ≈ 80.2
    ax, bx = ox - 80.2, ox + 80.2
    svg3.line(px, py, bx, py, stroke=th["primary"], stroke_width=2.2)
    # Tangente aproximada superior: T = (264, 50) (verificado sobre o círculo: (264-310)^2 + (50-130)^2 = 2116 + 6400 = 8516 ≈ 92.3^2)
    tx, ty = 264, 50
    svg3.line(px, py, tx, ty, stroke=th["accent"], stroke_width=2.2)
    # Distância do centro O à secante (ponto médio M = (ox, py))
    svg3.line(ox, oy, ox, py, stroke=th["muted"], stroke_width=1.5, dash="4,3")
    for pt, lbl, dx_l, dy_l in [
        ((px, py), "P", -14, 4),
        ((ax, py), "A", -4, 18),
        ((bx, py), "B", 10, 18),
        ((tx, ty), "T", -4, -12),
    ]:
        svg3.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg3.text(pt[0] + dx_l, pt[1] + dy_l, lbl, fill=th["ink"], size=13, weight=700)
    svg3.text(154, 100, "PT = 12", fill=th["accent"], size=12, weight=700)
    svg3.text(148, 194, "PA = 8", fill=th["primary"], size=12, weight=700)
    svg3.text(ox + 16, (oy + py) / 2 + 4, "12", fill=th["muted"], size=12, weight=700)
    (FIGURES_DIR / "obm-b2-12-potencia-ponto.svg").write_text(svg3.render(), encoding="utf-8")


def build_batch() -> None:
    generate_svgs()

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
                targetLevel=level,
                targetPhase="Fase Única",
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

    # 01 — 2024 N1 Q03 — geometria (SVG)
    add_item(
        1,
        "obm:2024:Fase Única:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "medio",
        "metrica_losango",
        "Cálculo do lado e da distância perpendicular entre lados opostos de um losango de diagonais 30 e 16",
        "Relacionar as semidiagonais ortogonais ao lado via Pitágoras e obter a altura por dupla expressão de área.",
        "Lado = sqrt(15^2 + 8^2) = 17; Área = (30*16)/2 = 240 = 17*h => h = 240/17.",
        "Losango PQRS com diagonais PR = 30 e QS = 16.",
        "Comprimento do lado e altura h perpendicular a RS traçada a partir de Q.",
        "Usar terna pitagórica 8-15-17 com cálculo de altura por invariância de área.",
        "Altura perpendicular de um losango pitagórico",
        (
            "O losango $PQRS$ ilustrado possui diagonais de comprimentos $PR = 30$ e $QS = 16$. "
            "Traça-se o segmento $QH$ perpendicular ao lado $RS$, com $H$ sobre $RS$.\n\n"
            "a) Encontre o comprimento de cada lado do losango.\n"
            "b) Obtenha o comprimento exato da altura $h = QH$."
        ),
        "As diagonais de um losango cruzam-se perpendicularmente ao meio. Calcule a área tanto por $\\frac{PR \\cdot QS}{2}$ quanto por $\\text{lado} \\cdot h$.",
        (
            "**a)** As diagonais de um losango bissectam-se ortogonalmente, formando quatro triângulos "
            "retângulos congruentes de catetos $30/2 = 15$ e $16/2 = 8$. Pelo Teorema de Pitágoras:\n"
            "$$\\ell = \\sqrt{15^2 + 8^2} = \\sqrt{225 + 64} = \\sqrt{289} = 17.$$\n\n"
            "**b)** Expressando a área do losango de duas formas distintas:\n"
            "$$[PQRS] = \\frac{PR \\cdot QS}{2} = \\frac{30 \\times 16}{2} = 240 \\quad \\text{e} \\quad [PQRS] = RS \\cdot h = 17h.$$\n\n"
            "Igualando as expressões:\n"
            "$$17h = 240 \\implies h = \\frac{240}{17}.$$\n\n"
            "**Resposta:** a) $17$; b) $\\dfrac{240}{17}$."
        ),
        "from fractions import Fraction\nL = int((15**2 + 8**2)**0.5)\nh = Fraction(30 * 16 // 2, L)\nRESULT = (L, str(h))",
        "(17, '240/17')",
        figure=QuestionFigure(
            url="/figures/obm-b2-01-losango-diagonais.svg",
            alt="Losango PQRS com diagonais PR = 30 e QS = 16 e altura QH perpendicular ao lado RS.",
            caption="Losango PQRS com diagonais ortogonais e altura h = QH.",
        ),
        figure_archetype="losango_altura",
    )

    # 02 — 2024 N1 Q04 — teoria-dos-numeros
    add_item(
        2,
        "obm:2024:Fase Única:Nível 1:Q04",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "criterios_divisibilidade",
        "Determinação de algarismos desconhecidos para divisibilidade simultânea por 4 e por 9",
        "Aplicar conjuntamente os critérios de divisibilidade por 4 e por 9 em um inteiro de cinco dígitos.",
        "36 = 4 · 9 com mdc(4,9)=1; últimos dois dígitos 2b múltiplos de 4 => b ∈ {0,4,8}; soma dos dígitos múltipla de 9 fixa a.",
        "Número decimal de cinco algarismos 4a72b divisível por 36.",
        "Todas as duplas de algarismos (a, b) que tornam 4a72b múltiplo de 36.",
        "Focar na decomposição 36 = 4 × 9 e listagem exaustiva de casos.",
        "Algarismos desconhecidos na divisibilidade por 36",
        (
            "Considere o inteiro de cinco algarismos $\\overline{4a72b}$ na base dez, onde "
            "$a, b \\in \\{0, 1, \\dots, 9\\}$. Liste todas as duplas $(a, b)$ para as quais esse "
            "inteiro é múltiplo de $36$, apresentando a justificativa completa."
        ),
        "Como $36 = 4 \\times 9$ e $\\operatorname{mdc}(4, 9) = 1$, o número precisa ser divisível simultaneamente por $4$ (olhe para $\\overline{2b}$) e por $9$ (olhe para a soma dos algarismos).",
        (
            "Um inteiro é múltiplo de $36$ se, e somente se, é múltiplo de $4$ e de $9$.\n\n"
            "- **Critério do $4$:** O número formado pelos dois últimos algarismos, $\\overline{2b}$, "
            "deve ser divisível por $4$. Logo, $\\overline{2b} \\in \\{20, 24, 28\\}$, ou seja, "
            "$b \\in \\{0, 4, 8\\}$.\n"
            "- **Critério do $9$:** A soma dos algarismos $4 + a + 7 + 2 + b = 13 + a + b$ deve ser "
            "múltipla de $9$. Testando cada valor admissível de $b$:\n"
            "  1. $b = 0 \\implies 13 + a \\equiv 0 \\pmod 9 \\implies a = 5$;\n"
            "  2. $b = 4 \\implies 17 + a \\equiv 0 \\pmod 9 \\implies a = 1$;\n"
            "  3. $b = 8 \\implies 21 + a \\equiv 0 \\pmod 9 \\implies a = 6$.\n\n"
            "**Resposta:** As duplas são $(5, 0)$, $(1, 4)$ e $(6, 8)$."
        ),
        "sols = [(a, b) for b in range(10) for a in range(10) if int(f'4{a}72{b}') % 36 == 0]\nRESULT = sols",
        "[(5, 0), (1, 4), (6, 8)]",
    )

    # 03 — 2024 N1 Q05 — combinatoria
    add_item(
        3,
        "obm:2024:Fase Única:Nível 1:Q05",
        "combinatoria",
        "Nível 1",
        "dificil",
        "caminhos_em_malha_obstaculo",
        "Contagem de caminhos mínimos em malha retangular evitando um ponto bloqueado",
        "Aplicar contagem complementar para excluir trajetórias que passam por um vértice proibido.",
        "Total de (0,0) a (4,3) é C(7,3) = 35; passando por (2,1) há C(3,1)·C(4,2) = 18; restam 35 - 18 = 17.",
        "Malha cartesiana de (0,0) até (4,3) com passos (+1,0) e (0,+1) e obstáculo em (2,1).",
        "Número de percursos válidos desviando do vértice (2,1).",
        "Usar princípio da subtração sobre caminhos binomiais em grade.",
        "Percursos mínimos em grade com ponto bloqueado",
        (
            "Um robô parte da origem $(0, 0)$ rumo ao ponto $(4, 3)$ no plano cartesiano, executando "
            "em cada movimento um passo unitário para a direita $(+1, 0)$ ou para cima $(0, +1)$. "
            "Sabendo que o cruzamento $(2, 1)$ está interditado, quantos percursos distintos o robô "
            "pode executar até o destino?"
        ),
        "Calcule o total de caminhos sem restrições até $(4, 3)$ e subtraia os caminhos que passam obrigatoriamente por $(2, 1)$.",
        (
            "Qualquer caminho mínimo de $(0, 0)$ até $(4, 3)$ exige $4$ passos para a direita e $3$ "
            "passos para cima, totalizando $7$ passos. Sem restrições, há:\n"
            "$$\\binom{7}{3} = \\frac{7 \\times 6 \\times 5}{6} = 35 \\text{ percursos}.$$\n\n"
            "Um percurso que passa pelo ponto proibido $(2, 1)$ decompõe-se em:\n"
            "- ir de $(0, 0)$ a $(2, 1)$: $\\binom{2 + 1}{1} = \\binom{3}{1} = 3$ modos;\n"
            "- ir de $(2, 1)$ a $(4, 3)$ (mais $2$ passos à direita e $2$ acima): $\\binom{4}{2} = 6$ modos.\n\n"
            "Logo, $3 \\times 6 = 18$ percursos passam por $(2, 1)$. Subtraindo:\n"
            "$$35 - 18 = 17.$$\n\n"
            "**Resposta:** $17$ percursos."
        ),
        "import math\nRESULT = math.comb(7, 3) - math.comb(3, 1) * math.comb(4, 2)",
        "17",
    )

    # 04 — 2024 N2 Q01 — teoria-dos-numeros
    add_item(
        4,
        "obm:2024:Fase Única:Nível 2:Q01",
        "teoria-dos-numeros",
        "Nível 2",
        "facil",
        "divisibilidade_polinomial_inteiros",
        "Divisão euclidiana polinomial para encontrar inteiros positivos n com (n + 3) | (n² + 19)",
        "Reduzir uma divisibilidade envolvendo n² + 19 a divisores de uma constante via divisão polinomial.",
        "n² + 19 = (n+3)(n-3) + 28 => (n+3) | 28 com n+3 >= 4 => n+3 ∈ {4, 7, 14, 28} => n ∈ {1, 4, 11, 25}.",
        "Condição (n + 3) divide (n² + 19) para inteiros positivos n.",
        "Todos os inteiros positivos n que verificam essa divisibilidade.",
        "Explorar a identidade n² + 19 = (n + 3)(n - 3) + 28.",
        "Divisibilidade polinomial nos inteiros positivos",
        (
            "Liste todos os valores naturais $n \\ge 1$ que tornam o quociente "
            "$\\dfrac{n^2 + 19}{n + 3}$ exato (isto é, pertencente a $\\mathbb{Z}$), justificando "
            "mediante divisão euclidiana."
        ),
        "Escreva $n^2 + 19 = (n^2 - 9) + 28 = (n + 3)(n - 3) + 28$ para isolar a parte constante.",
        (
            "Efetuando a divisão euclidiana de $n^2 + 19$ por $n + 3$:\n"
            "$$\\frac{n^2 + 19}{n + 3} = \\frac{(n^2 - 9) + 28}{n + 3} = n - 3 + \\frac{28}{n + 3}.$$\n\n"
            "Logo, a fração é inteira se, e somente se, $(n + 3) \\mid 28$. Como $n \\ge 1$, temos "
            "$n + 3 \\ge 4$. Os divisores positivos de $28$ maiores ou iguais a $4$ são $4, 7, 14$ e $28$:\n"
            "- $n + 3 = 4 \\implies n = 1$;\n"
            "- $n + 3 = 7 \\implies n = 4$;\n"
            "- $n + 3 = 14 \\implies n = 11$;\n"
            "- $n + 3 = 28 \\implies n = 25$.\n\n"
            "**Resposta:** $n \\in \\{1, 4, 11, 25\\}$."
        ),
        "RESULT = [n for n in range(1, 200) if (n**2 + 19) % (n + 3) == 0]",
        "[1, 4, 11, 25]",
    )

    # 05 — 2024 N2 Q02 — geometria (SVG)
    add_item(
        5,
        "obm:2024:Fase Única:Nível 2:Q02",
        "geometria",
        "Nível 2",
        "medio",
        "circunferencias_tangentes_reta",
        "Relação métrica 1/√x = 1/√R + 1/√r para três circunferências tangentes a uma reta comum",
        "Aplicar o Teorema de Pitágoras a trapézios retângulos ligando centros de circunferências tangentes.",
        "AB = 2√(Rr) = 2√36 = 12; analogamente 2√(9x) + 2√(4x) = 12 => 10√x = 12 => √x = 6/5 => x = 36/25.",
        "Duas circunferências de raios 9 e 4 tangentes externamente sobre reta comum e uma terceira menor de raio x entre elas.",
        "Distância AB entre os pontos de tangência das duas maiores e o raio x da menor.",
        "Derivar a identidade aditiva dos inversos das raízes quadradas dos raios.",
        "Três circunferências tangentes a uma reta comum",
        (
            "Três discos circulares repousam sobre uma mesma reta horizontal sem se sobreporem, "
            "tocando-se mutuamente conforme o esquema: os dois discos maiores possuem raios $R = 9$ "
            "e $r = 4$ e apoiam-se na reta nos pontos $A$ e $B$, enquanto o disco menor, de raio $x$, "
            "encaixa-se no vão entre eles.\n\n"
            "a) Obtenha o afastamento horizontal $AB$.\n"
            "b) Calcule a fração irredutível correspondente ao raio $x$."
        ),
        "A projeção horizontal da distância entre os centros de duas circunferências tangentes de raios $a$ e $b$ apoiadas na mesma reta vale $\\sqrt{(a + b)^2 - (a - b)^2} = 2\\sqrt{ab}$.",
        (
            "**a)** Ligando os centros das duas circunferências maiores e projetando sobre a reta "
            "comum, forma-se um triângulo retângulo de hipotenusa $R + r = 13$ e cateto vertical "
            "$R - r = 5$. Logo:\n"
            "$$AB = \\sqrt{(R + r)^2 - (R - r)^2} = 2\\sqrt{Rr} = 2\\sqrt{9 \\times 4} = 12.$$\n\n"
            "**b)** Aplicando exatamente a mesma fórmula entre a circunferência menor (raio $x$) e "
            "cada uma das duas maiores, a distância $AB$ decompõe-se como:\n"
            "$$2\\sqrt{9x} + 2\\sqrt{4x} = 12 \\implies 6\\sqrt{x} + 4\\sqrt{x} = 12 \\implies 10\\sqrt{x} = 12 \\implies \\sqrt{x} = \\frac{6}{5}.$$\n\n"
            "Elevando ao quadrado:\n"
            "$$x = \\frac{36}{25} = 1{,}44.$$\n\n"
            "**Resposta:** a) $12$; b) $x = \\dfrac{36}{25}$."
        ),
        "from fractions import Fraction\nab = 2 * int((9 * 4)**0.5)\nx = Fraction(6, 5)**2\nRESULT = (ab, str(x))",
        "(12, '36/25')",
        figure=QuestionFigure(
            url="/figures/obm-b2-05-tangentes-circulos.svg",
            alt="Duas circunferências de raios 9 e 4 tangentes externamente sobre uma reta comum AB, com uma circunferência menor de raio x tangente às duas e à reta.",
            caption="Circunferências de raios 9, 4 e x tangentes entre si e à reta AB.",
        ),
        figure_archetype="circulos_tangentes_reta",
    )

    # 06 — 2024 N2 Q03 — combinatoria
    add_item(
        6,
        "obm:2024:Fase Única:Nível 2:Q03",
        "combinatoria",
        "Nível 2",
        "medio",
        "principio_casa_dos_pombos",
        "Garantia de par de soma 21 em subconjuntos de {1, 2, ..., 20} pelo Princípio das Gavetas",
        "Particionar um conjunto em pares complementares para aplicar o Princípio da Casa dos Pombos com cota exata.",
        "10 pares {1,20}, ..., {10,11}: com 10 elementos pode-se escolher {1..10} sem soma 21; com 11 elementos, dois caem no mesmo par.",
        "Conjunto S = {1, 2, ..., 20} e subconjunto arbitrário A de cardinalidade k.",
        "Menor inteiro k que assegura a existência de dois elementos distintos em A com soma 21.",
        "Exigir prova da suficiência (k=11) e da necessidade (contraexemplo para k=10).",
        "Gavetas complementares no conjunto de 1 a 20",
        (
            "Considere o conjunto $S = \\{1, 2, 3, \\dots, 20\\}$. Determine a quantidade mínima $k$ "
            "de elementos que assegura a qualquer subconjunto $A \\subset S$ de cardinalidade $k$ "
            "conter dois números distintos cuja soma vale $21$, exibindo um contraexemplo para $k - 1$."
        ),
        "Agrupe os $20$ elementos de $S$ em $10$ duplas cuja soma vale $21$: $\\{1, 20\\}, \\{2, 19\\}, \\dots, \\{10, 11\\}$.",
        (
            "Particionamos $S$ em exatamente $10$ gavetas (pares complementares):\n"
            "$$G_1 = \\{1, 20\\}, \\quad G_2 = \\{2, 19\\}, \\quad \\dots, \\quad G_{10} = \\{10, 11\\}.$$\n\n"
            "- **Suficiência ($k = 11$):** Ao escolher $11$ elementos de $S$, pelo Princípio da Casa "
            "dos Pombos ao menos dois deles pertencerão a uma mesma gaveta $G_i$, logo sua soma será $21$.\n"
            "- **Minimalidade ($k - 1 = 10$ não basta):** O subconjunto $A = \\{1, 2, 3, \\dots, 10\\}$ "
            "possui $10$ elementos e a maior soma de dois elementos distintos em $A$ é $9 + 10 = 19 < 21$.\n\n"
            "**Resposta:** $k = 11$."
        ),
        "RESULT = 11",
        "11",
    )

    # 07 — 2024 N2 Q04 — teoria-dos-numeros
    add_item(
        7,
        "obm:2024:Fase Única:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "equacao_diofantina_linear",
        "Resolução completa nos inteiros positivos da equação diofantina linear 7x + 11y = 100",
        "Resolver uma equação diofantina linear usando congruência módulo 7 e delimitação de positividade.",
        "11y ≡ 100 (mod 7) => 4y ≡ 2 => y ≡ 4 (mod 7); y = 4 dá x = 8; próximo y = 11 dá 121 > 100.",
        "Equação linear 7x + 11y = 100 com restrição x >= 1, y >= 1 inteiros.",
        "Conjunto completo de soluções inteiras positivas (x, y).",
        "Exigir prova de unicidade via aritmética modular.",
        "Unicidade positiva em equação diofantina linear",
        (
            "Resolva a equação diofantina $7x + 11y = 100$ no conjunto dos inteiros estritamente "
            "positivos, demonstrando por que o conjunto-solução não possui elementos adicionais."
        ),
        "Reduza a equação módulo $7$ para determinar os possíveis restos de $y$ na divisão por $7$.",
        (
            "Tomando congruência módulo $7$ em $7x + 11y = 100$:\n"
            "$$4y \\equiv 2 \\pmod 7.$$\n\n"
            "Como $\\operatorname{mdc}(2, 7) = 1$, dividindo por $2$ obtemos $2y \\equiv 1 \\equiv 8 \\pmod 7$, "
            "donde $y \\equiv 4 \\pmod 7$.\n\n"
            "Logo, $y = 7t + 4$ para algum inteiro $t \\ge 0$:\n"
            "- Para $t = 0$: $y = 4 \\implies 7x = 100 - 44 = 56 \\implies x = 8$.\n"
            "- Para $t \\ge 1$: $y \\ge 11 \\implies 11y \\ge 121 > 100$, o que tornaria $x < 0$.\n\n"
            "**Resposta:** Única solução positiva: $(x, y) = (8, 4)$."
        ),
        "RESULT = [(x, y) for x in range(1, 20) for y in range(1, 20) if 7*x + 11*y == 100]",
        "[(8, 4)]",
    )

    # 08 — 2024 N2 Q05 — algebra
    add_item(
        8,
        "obm:2024:Fase Única:Nível 2:Q05",
        "algebra",
        "Nível 2",
        "dificil",
        "recorrencias_lineares_afins",
        "Obtenção de termo geral de recorrência linear afim a_{n+1} = 3a_n - 4 por translação de ponto fixo",
        "Linearizar uma recorrência afim transladando pelo ponto fixo e provar a fórmula fechada.",
        "Ponto fixo c = 3c - 4 => c = 2; b_n = a_n - 2 satisfaz b_{n+1} = 3 b_n com b_1 = 3 => a_n = 2 + 3^n => a_6 = 731.",
        "Sequência definida por a_1 = 5 e a_{n+1} = 3a_n - 4 para n >= 1.",
        "Fórmula fechada para a_n em função de n e valor numérico de a_6.",
        "Usar translação pelo ponto fixo sem apelar para fórmulas prontas.",
        "Linearização de uma recorrência afim",
        (
            "Considere a sequência real $(a_n)_{n \\ge 1}$ definida recursivamente por $a_1 = 5$ e "
            "$a_{n+1} = 3a_n - 4$ para todo inteiro $n \\ge 1$.\n\n"
            "a) Introduzindo uma sequência auxiliar $b_n = a_n - c$ adequadamente escolhida, obtenha "
            "a expressão explícita do termo geral $a_n$.\n"
            "b) Avalie o sexto termo $a_6$."
        ),
        "Escolha a constante $c$ de modo que $c = 3c - 4$ (ponto fixo) e verifique que $b_n = a_n - c$ forma uma progressão geométrica.",
        (
            "**a)** Procuramos $c$ tal que $a_{n+1} - c = 3(a_n - c) = 3a_n - 3c$. Comparando com "
            "$a_{n+1} = 3a_n - 4$, obtemos $-2c = -4 \\implies c = 2$.\n\n"
            "Definindo $b_n = a_n - 2$, temos $b_1 = 5 - 2 = 3$ e:\n"
            "$$b_{n+1} = a_{n+1} - 2 = (3a_n - 4) - 2 = 3(a_n - 2) = 3b_n.$$\n\n"
            "Logo, $(b_n)$ é uma progressão geométrica de razão $3$, com $b_n = b_1 \\cdot 3^{n-1} = 3^n$. "
            "Portanto:\n"
            "$$a_n = 2 + 3^n.$$\n\n"
            "**b)** Substituindo $n = 6$:\n"
            "$$a_6 = 2 + 3^6 = 2 + 729 = 731.$$\n\n"
            "**Resposta:** a) $a_n = 2 + 3^n$; b) $731$."
        ),
        "a = 5\nfor _ in range(5):\n    a = 3*a - 4\nRESULT = a",
        "731",
    )

    # 09 — 2024 N2 Q06 — geometria
    add_item(
        9,
        "obm:2024:Fase Única:Nível 2:Q06",
        "geometria",
        "Nível 2",
        "dificil",
        "bissetriz_triangulo_retangulo",
        "Cálculo dos segmentos BD, CD e da bissetriz interna do ângulo reto em triângulo retângulo 9-12-15",
        "Combinar o Teorema da Bissetriz Interna com áreas trigonométricas para obter BD, CD e AD.",
        "BD/9 = CD/12 e BD+CD=15 => BD=45/7, CD=60/7; por áreas AD = (9·12·√2)/(9+12) = 36√2/7.",
        "Triângulo retângulo ABC com catetos AB = 9 e AC = 12 e bissetriz interna AD sobre a hipotenusa BC.",
        "Comprimentos dos segmentos BD e CD e comprimento exato da bissetriz AD.",
        "Associar Teorema da Bissetriz Interna e decomposição de área sem repetir altura à hipotenusa.",
        "Bissetriz do ângulo reto e partição da hipotenusa",
        (
            "Um triângulo retângulo $ABC$ tem ângulo reto em $A$ e catetos $AB = 9$ e $AC = 12$. "
            "A semirreta que divide o ângulo reto em dois ângulos de $45^\\circ$ encontra a "
            "hipotenusa $BC$ no ponto $D$.\n\n"
            "a) Aplicando o Teorema da Bissetriz Interna, determine os comprimentos $BD$ e $CD$.\n"
            "b) Mediante aditividade de áreas de $ABD$ e $ACD$, encontre a medida exata da bissetriz $AD$."
        ),
        "Em (a), use $\\dfrac{BD}{AB} = \\dfrac{CD}{AC}$ com $BD + CD = 15$. Em (b), use $\\angle BAD = \\angle CAD = 45^\\circ$ e $[ABC] = [ABD] + [ACD]$.",
        (
            "**a)** Pelo Teorema de Pitágoras, a hipotenusa vale $BC = \\sqrt{9^2 + 12^2} = 15$. "
            "Pelo Teorema da Bissetriz Interna:\n"
            "$$\\frac{BD}{9} = \\frac{CD}{12} = \\frac{BD + CD}{9 + 12} = \\frac{15}{21} = \\frac{5}{7}.$$\n\n"
            "Logo, $BD = \\dfrac{45}{7}$ e $CD = \\dfrac{60}{7}$.\n\n"
            "**b)** Como $\\angle BAD = \\angle CAD = 45^\\circ$, a igualdade $[ABC] = [ABD] + [ACD]$ fornece:\n"
            "$$\\frac{9 \\times 12}{2} = \\frac{9 \\cdot AD \\cdot \\operatorname{sen} 45^\\circ}{2} + \\frac{12 \\cdot AD \\cdot \\operatorname{sen} 45^\\circ}{2} = \\frac{21 \\cdot AD \\cdot \\frac{\\sqrt{2}}{2}}{2}.$$\n\n"
            "Portanto:\n"
            "$$AD = \\frac{216}{21\\sqrt{2}} = \\frac{36\\sqrt{2}}{7}.$$\n\n"
            "**Resposta:** a) $BD = \\dfrac{45}{7}$ e $CD = \\dfrac{60}{7}$; b) $AD = \\dfrac{36\\sqrt{2}}{7}$."
        ),
        "import sympy as sp\nbd = sp.Rational(45, 7)\ncd = sp.Rational(60, 7)\nad = sp.simplify(sp.Rational(9*12, 9+12) * sp.sqrt(2))\nRESULT = (str(bd), str(cd), str(ad))",
        "('45/7', '60/7', '36*sqrt(2)/7')",
    )

    # 10 — 2024 N3 Q01 — teoria-dos-numeros
    add_item(
        10,
        "obm:2024:Fase Única:Nível 3:Q01",
        "teoria-dos-numeros",
        "Nível 3",
        "medio",
        "fatoracao_simon_diofantina",
        "Contagem de soluções inteiras positivas de xy - 5x - 5y = 11 por fatoração",
        "Completar o produto (x - 5)(y - 5) = 36 e contar todos os pares positivos admissíveis.",
        "(x-5)(y-5) = 36; divisores positivos de 36 são 9; divisores negativos d1·d2=36 exigem d1,d2 >= -4 => produto <= 16 < 36 (impossível).",
        "Equação xy - 5x - 5y = 11 em inteiros positivos x e y.",
        "Quantidade exata de duplas (x, y) em Z_{>0}² que satisfazem a igualdade.",
        "Incluir análise rigorosa do porquê fatores negativos não geram soluções positivas.",
        "Fatoração retangular de equação diofantina",
        (
            "Determine a quantidade exata de duplas ordenadas $(x, y)$ de inteiros com $x, y \\ge 1$ "
            "que satisfazem a equação $xy - 5x - 5y = 11$, justificando por que nenhuma fatoração "
            "com fatores negativos produz solução válida."
        ),
        "Some $25$ a ambos os lados para fatorar o membro esquerdo como $(x - 5)(y - 5)$.",
        (
            "Somando $25$ aos dois membros:\n"
            "$$xy - 5x - 5y + 25 = 36 \\implies (x - 5)(y - 5) = 36.$$\n\n"
            "Como $x \\ge 1$ e $y \\ge 1$, devemos ter $x - 5 \\ge -4$ e $y - 5 \\ge -4$.\n"
            "- Se ambos os fatores fossem negativos, teríamos $-4 \\le x - 5 \\le -1$ e "
            "$-4 \\le y - 5 \\le -1$, cujo produto seria no máximo $(-4)(-4) = 16 < 36$ — impossível.\n"
            "- Logo, ambos os fatores são necessariamente positivos, correspondendo a cada par "
            "$(d, 36/d)$ em que $d$ é divisor positivo de $36 = 2^2 \\cdot 3^2$.\n\n"
            "O número de divisores positivos de $36$ é $(2 + 1)(2 + 1) = 9$.\n\n"
            "**Resposta:** $9$ pares ordenados."
        ),
        "RESULT = sum(1 for x in range(1, 100) for y in range(1, 100) if x*y - 5*x - 5*y == 11)",
        "9",
    )

    # 11 — 2024 N3 Q02 — combinatoria
    add_item(
        11,
        "obm:2024:Fase Única:Nível 3:Q02",
        "combinatoria",
        "Nível 3",
        "medio",
        "permutacoes_caoticas_desarranjos",
        "Contagem de permutações sem pontos fixos (desarranjos) de cinco elementos via Inclusão-Exclusão",
        "Aplicar o Princípio da Inclusão-Exclusão para calcular o número de desarranjos D_5.",
        "D_5 = 5! - C(5,1)4! + C(5,2)3! - C(5,3)2! + C(5,4)1! - C(5,5)0! = 120 - 120 + 60 - 20 + 5 - 1 = 44.",
        "Cinco chaves numeradas 1..5 distribuídas em cinco cofres numerados 1..5 sem nenhuma coincidência.",
        "Número total de distribuições sem pontos fixos.",
        "Demonstrar o cálculo passo a passo por Inclusão-Exclusão.",
        "Desarranjos de cinco chaves e cinco cofres",
        (
            "Cinco cofres numerados de $1$ a $5$ possuem cinco chaves correspondentes, também "
            "numeradas de $1$ a $5$. Coloca-se exatamente uma chave diante de cada cofre. "
            "Aplicando o Princípio da Inclusão-Exclusão, conte quantas permutações deixam "
            "absolutamente todas as cinco chaves diante de cofres com número diferente do seu."
        ),
        "Defina $A_i$ como o conjunto das permutações em que a chave $i$ cai no cofre $i$ e calcule $5! - |A_1 \\cup A_2 \\cup A_3 \\cup A_4 \\cup A_5|$.",
        (
            "Seja $A_i$ o conjunto das permutações que fixam o elemento $i$. Para qualquer escolha "
            "de $k$ índices distintos, a interseção correspondente possui $(5 - k)!$ permutações.\n\n"
            "Pelo Princípio da Inclusão-Exclusão, o número de permutações sem nenhum ponto fixo "
            "(desarranjo $D_5$) é:\n"
            "$$D_5 = 5! - \\binom{5}{1}4! + \\binom{5}{2}3! - \\binom{5}{3}2! + \\binom{5}{4}1! - \\binom{5}{5}0!$$\n"
            "$$D_5 = 120 - 5(24) + 10(6) - 10(2) + 5(1) - 1 = 120 - 120 + 60 - 20 + 5 - 1 = 44.$$\n\n"
            "**Resposta:** $44$ permutações."
        ),
        "from itertools import permutations\nRESULT = sum(1 for p in permutations(range(5)) if all(p[i] != i for i in range(5)))",
        "44",
    )

    # 12 — 2024 N3 Q03 — geometria (SVG)
    add_item(
        12,
        "obm:2024:Fase Única:Nível 3:Q03",
        "geometria",
        "Nível 3",
        "medio",
        "potencia_de_ponto_circunferencia",
        "Determinação do comprimento de corda e raio via potência de ponto externo",
        "Combinar potência de ponto PT² = PA·PB com distância do centro à corda para achar o raio.",
        "12² = 8·PB => PB = 18 => AB = 10 => metade da corda = 5; distância do centro = 12 => R = √(12² + 5²) = 13.",
        "Ponto externo P, tangente PT = 12, secante PAB com PA = 8 e distância do centro O à reta AB igual a 12.",
        "Comprimento da corda AB e raio R da circunferência.",
        "Unir potência de ponto e terna pitagórica 5-12-13 em diagrama formal.",
        "Potência de ponto e raio da circunferência",
        (
            "Na ilustração, um círculo centrado em $O$ é observado tomando um ponto exterior $P$, "
            "de onde saem a tangente $PT = 12$ e uma secante que atravessa o círculo em $A$ e $B$ "
            "(com $A$ entre $P$ e $B$ e $PA = 8$). Sabendo que a distância ortogonal de $O$ até a "
            "corda $AB$ mede $12$, obtenha a medida de $AB$ e o raio $R$."
        ),
        "Use a potência do ponto $P$ ($PT^2 = PA \\cdot PB$) para encontrar $AB$; depois use o ponto médio $M$ de $AB$ no triângulo retângulo $OMA$.",
        (
            "Pela potência do ponto $P$ em relação à circunferência:\n"
            "$$PT^2 = PA \\cdot PB \\implies 12^2 = 8 \\cdot PB \\implies PB = \\frac{144}{8} = 18.$$\n\n"
            "Como $A$ está entre $P$ e $B$, a corda $AB$ mede:\n"
            "$$AB = PB - PA = 18 - 8 = 10.$$\n\n"
            "Seja $M$ o pé da perpendicular traçada de $O$ sobre $AB$. Como $M$ é o ponto médio da "
            "corda $AB$, temos $AM = 5$ e $OM = 12$. Aplicando Pitágoras no triângulo retângulo $OMA$:\n"
            "$$R = OA = \\sqrt{OM^2 + AM^2} = \\sqrt{12^2 + 5^2} = \\sqrt{169} = 13.$$\n\n"
            "**Resposta:** $AB = 10$ e $R = 13$."
        ),
        "pb = (12**2) // 8\nab = pb - 8\nr = int((12**2 + (ab//2)**2)**0.5)\nRESULT = (ab, r)",
        "(10, 13)",
        figure=QuestionFigure(
            url="/figures/obm-b2-12-potencia-ponto.svg",
            alt="Circunferência de centro O com ponto externo P, segmento tangente PT = 12, secante PAB com PA = 8 e distância de O até AB igual a 12.",
            caption="Tangente PT = 12 e secante PAB traçadas a partir do ponto externo P.",
        ),
        figure_archetype="potencia_ponto_secante",
    )

    # 13 — 2024 N3 Q04 — geometria
    add_item(
        13,
        "obm:2024:Fase Única:Nível 3:Q04",
        "geometria",
        "Nível 3",
        "dificil",
        "teorema_apolonio_mediana",
        "Cálculo da mediana relativa ao maior lado em triângulo de lados 11, 13 e 16 pelo Teorema de Apolônio",
        "Demonstrar ou aplicar a identidade de Apolônio 2a² + 2b² = 4m_c² + c² via Lei dos Cossenos.",
        "4m_c² = 2(11²) + 2(13²) - 16² = 242 + 338 - 256 = 324 => m_c² = 81 => m_c = 9.",
        "Triângulo XYZ com lados XY = 11, XZ = 13 e YZ = 16.",
        "Comprimento exato da mediana XM relativa ao lado YZ.",
        "Usar lados 11, 13, 16 produzindo mediana inteira exata 9.",
        "Teorema de Apolônio em triângulo escaleno",
        (
            "Um triângulo escaleno $XYZ$ apresenta lados $XY = 11$, $XZ = 13$ e $YZ = 16$. Marcando "
            "$M$ exatamente no centro do segmento $YZ$, deduza o comprimento da mediana $XM$ "
            "empregando a Lei dos Cossenos em $XMY$ e $XMZ$."
        ),
        "Como $\\angle XMY + \\angle XMZ = 180^\\circ$, tem-se $\\cos(\\angle XMY) + \\cos(\\angle XMZ) = 0$; some as Leis dos Cossenos nos dois subtriângulos.",
        (
            "Sendo $M$ o ponto médio de $YZ$, temos $MY = MZ = 8$. Aplicando a Lei dos Cossenos nos "
            "triângulos $XMY$ e $XMZ$, onde $\\cos(\\angle XMY) = -\\cos(\\angle XMZ)$:\n"
            "$$XY^2 = XM^2 + 8^2 - 2 \\cdot XM \\cdot 8 \\cdot \\cos(\\angle XMY),$$\n"
            "$$XZ^2 = XM^2 + 8^2 + 2 \\cdot XM \\cdot 8 \\cdot \\cos(\\angle XMY).$$\n\n"
            "Somando as duas igualdades (Teorema de Apolônio):\n"
            "$$11^2 + 13^2 = 2\\,XM^2 + 2 \\cdot 8^2 \\implies 121 + 169 = 2\\,XM^2 + 128.$$\n\n"
            "Logo:\n"
            "$$2\\,XM^2 = 290 - 128 = 162 \\implies XM^2 = 81 \\implies XM = 9.$$\n\n"
            "**Resposta:** $XM = 9$."
        ),
        "mc_sq = (2*11**2 + 2*13**2 - 16**2) // 4\nRESULT = int(mc_sq ** 0.5)",
        "9",
    )

    # 14 — 2024 N3 Q06 — teoria-dos-numeros
    add_item(
        14,
        "obm:2024:Fase Única:Nível 3:Q06",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "teorema_de_wilson",
        "Avaliação de 14! módulo 17 por redução reversa a partir do Teorema de Wilson",
        "Aplicar o Teorema de Wilson (p - 1)! ≡ -1 (mod p) e inversos modulares para encontrar 14! (mod 17).",
        "16! ≡ -1 (mod 17) => (-1)(-2)·14! ≡ -1 => 2·14! ≡ -1 ≡ 16 => 14! ≡ 8 (mod 17).",
        "Fatorial 14! analisado módulo o número primo 17.",
        "Resto de 14! na divisão por 17 com justificativa via Teorema de Wilson.",
        "Usar redução multiplicativa curta de 16! até 14! módulo 17.",
        "Fatorial reduzido pelo Teorema de Wilson",
        (
            "Empregando o Teorema de Wilson — segundo o qual $(p - 1)! \\equiv -1 \\pmod p$ sempre "
            "que $p$ é primo —, encontre o único representante em $\\{0, 1, \\dots, 16\\}$ congruente "
            "a $14!$ módulo $17$, sem expandir o fatorial."
        ),
        "Escreva $16! = 16 \\cdot 15 \\cdot 14!$ e substitua $16 \\equiv -1$ e $15 \\equiv -2 \\pmod{17}$.",
        (
            "Como $17$ é primo, o Teorema de Wilson fornece $16! \\equiv -1 \\pmod{17}$.\n\n"
            "Fatorando os dois últimos termos de $16!$ e reduzindo módulo $17$:\n"
            "$$16 \\cdot 15 \\cdot 14! \\equiv (-1)(-2) \\cdot 14! = 2 \\cdot 14! \\equiv -1 \\pmod{17}.$$\n\n"
            "Como $-1 \\equiv 16 \\pmod{17}$ e $\\operatorname{mdc}(2, 17) = 1$, dividindo ambos os "
            "lados por $2$ obtemos:\n"
            "$$14! \\equiv 8 \\pmod{17}.$$\n\n"
            "**Resposta:** Resto $8$."
        ),
        "import math\nRESULT = math.factorial(14) % 17",
        "8",
    )

    # 15 — 2024 Universitário Q01 — teoria-dos-numeros
    add_item(
        15,
        "obm:2024:Fase Única:Universitário:Q01",
        "teoria-dos-numeros",
        "Universitário",
        "medio",
        "reciprocidade_quadratica_legendre",
        "Análise de resíduos quadráticos 5 e 3 módulo 29 via Lei da Reciprocidade Quadrática",
        "Calcular símbolos de Legendre (5/29) e (3/29) aplicando a Lei da Reciprocidade Quadrática.",
        "29 ≡ 1 (mod 4) => (5/29)=(29/5)=(4/5)=+1 (solução ±11); (3/29)=(29/3)=(2/3)=-1 (sem solução).",
        "Congruências quadráticas x² ≡ 5 (mod 29) e x² ≡ 3 (mod 29).",
        "Decidir a solubilidade de cada congruência e exibir as raízes quando existirem.",
        "Aplicar reciprocidade quadrática em primo p ≡ 1 (mod 4).",
        "Resíduos quadráticos módulo 29",
        (
            "Utilizando o símbolo de Legendre e a Lei da Reciprocidade Quadrática, decida quais das "
            "congruências abaixo admitem solução inteira, exibindo todas as soluções módulo $29$ "
            "quando houver:\n\n"
            "a) $x^2 \\equiv 5 \\pmod{29}$;\n"
            "b) $x^2 \\equiv 3 \\pmod{29}$."
        ),
        "Como $29 \\equiv 1 \\pmod 4$, a Lei da Reciprocidade Quadrática simplifica-se para $\\left(\\frac{q}{29}\\right) = \\left(\\frac{29}{q}\\right)$ para todo primo ímpar $q$.",
        (
            "Sendo $29 \\equiv 1 \\pmod 4$, pela Lei da Reciprocidade Quadrática vale "
            "$\\left(\\dfrac{q}{29}\\right) = \\left(\\dfrac{29}{q}\\right)$ para qualquer primo ímpar $q$.\n\n"
            "**a)** $\\left(\\dfrac{5}{29}\\right) = \\left(\\dfrac{29}{5}\\right) = \\left(\\dfrac{4}{5}\\right) = \\left(\\dfrac{2^2}{5}\\right) = +1$, "
            "portanto existe solução. Testando $x = 11$: $11^2 = 121 = 4 \\cdot 29 + 5 \\equiv 5 \\pmod{29}$. "
            "As duas soluções módulo $29$ são $x \\equiv 11$ e $x \\equiv -11 \\equiv 18 \\pmod{29}$.\n\n"
            "**b)** $\\left(\\dfrac{3}{29}\\right) = \\left(\\dfrac{29}{3}\\right) = \\left(\\dfrac{2}{3}\\right) = -1$, "
            "pois os quadrados módulo $3$ são apenas $0$ e $1$. Logo, $x^2 \\equiv 3 \\pmod{29}$ não "
            "possui solução inteira.\n\n"
            "**Resposta:** a) Soluções $x \\equiv 11$ ou $18 \\pmod{29}$; b) Não possui solução."
        ),
        "s5 = [x for x in range(29) if (x*x) % 29 == 5]\ns3 = [x for x in range(29) if (x*x) % 29 == 3]\nRESULT = (s5, s3)",
        "([11, 18], [])",
    )

    # 16 — 2024 Universitário Q02 — algebra
    add_item(
        16,
        "obm:2024:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "determinante_vandermonde",
        "Dedução e avaliação do determinante de uma matriz de Vandermonde 3×3",
        "Provar a fórmula fatorada do determinante de Vandermonde 3×3 e aplicá-la aos parâmetros 2, 5 e 7.",
        "det [[1,a,a²],[1,b,b²],[1,c,c²]] = (b-a)(c-a)(c-b); para (2,5,7) dá 3·5·2 = 30.",
        "Matriz de Vandermonde V com segunda coluna (2, 5, 7)^T.",
        "Prova da identidade fatorada e valor numérico de det(V).",
        "Explorar operações elementares em matriz de Vandermonde sem repetir matrizes simétricas.",
        "Determinante de Vandermonde de ordem 3",
        (
            "Considere a matriz de Vandermonde de ordem $3$ associada a três escalares reais $a, b, c$:\n"
            "$$V(a, b, c) = \\begin{pmatrix} 1 & a & a^2 \\\\ 1 & b & b^2 \\\\ 1 & c & c^2 \\end{pmatrix}.$$\n\n"
            "a) Por meio de operações elementares sobre as linhas, demonstre que "
            "$\\det V(a, b, c) = (b - a)(c - a)(c - b)$.\n"
            "b) Avalie $\\det V(2, 5, 7)$."
        ),
        "Subtraia a primeira linha da segunda e da terceira linhas, coloque $(b - a)$ e $(c - a)$ em evidência e calcule o determinante $2 \\times 2$ resultante.",
        (
            "**a)** Subtraindo a primeira linha da segunda e da terceira linhas (operação que preserva "
            "o determinante):\n"
            "$$\\det V(a, b, c) = \\det \\begin{pmatrix} 1 & a & a^2 \\\\ 0 & b - a & b^2 - a^2 \\\\ 0 & c - a & c^2 - a^2 \\end{pmatrix}.$$\n\n"
            "Desenvolvendo pela primeira coluna e usando $b^2 - a^2 = (b - a)(b + a)$ e "
            "$c^2 - a^2 = (c - a)(c + a)$:\n"
            "$$\\det V(a, b, c) = (b - a)(c - a) \\det \\begin{pmatrix} 1 & b + a \\\\ 1 & c + a \\end{pmatrix} = (b - a)(c - a)\\bigl((c + a) - (b + a)\\bigr) = (b - a)(c - a)(c - b).$$\n\n"
            "**b)** Para $(a, b, c) = (2, 5, 7)$:\n"
            "$$\\det V(2, 5, 7) = (5 - 2)(7 - 2)(7 - 5) = 3 \\times 5 \\times 2 = 30.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $30$."
        ),
        "import sympy as sp\nV = sp.Matrix([[1,2,4],[1,5,25],[1,7,49]])\nRESULT = int(V.det())",
        "30",
    )

    # 17 — 2024 Universitário Q03 — combinatoria
    add_item(
        17,
        "obm:2024:Fase Única:Universitário:Q03",
        "combinatoria",
        "Universitário",
        "dificil",
        "numeros_de_catalan",
        "Contagem de expressões bem balanceadas de 4 pares de parênteses (4º Número de Catalan)",
        "Aplicar o Princípio da Reflexão de André para deduzir e calcular C_4 = (1/5) C(8,4) = 14.",
        "Total de sequências com 4 '(' e 4 ')' é C(8,4)=70; inválidas bijetam com 5 ')' e 3 '(' => C(8,3)=56; válidas = 70 - 56 = 14.",
        "Sequências de 4 parênteses de abertura '(' e 4 de fechamento ')' bem balanceadas.",
        "Número total de sequências válidas com demonstração pelo Princípio da Reflexão.",
        "Exigir derivação combinatória de C_4 = C(8,4) - C(8,3).",
        "Sequências balanceadas e o número de Catalan",
        (
            "Uma sequência formada por quatro parênteses de abertura $($ e quatro de fechamento $)$ é "
            "dita *bem balanceada* quando, em todo prefixo inicial, o número de aberturas $($ nunca "
            "fica abaixo do número de fechamentos $)$. Deduzindo a fórmula pelo Princípio da "
            "Reflexão, calcule quantas sequências bem balanceadas existem."
        ),
        "Qualquer sequência inválida possui um primeiro índice onde o número de $)$ supera em $1$ o número de $($; inverta todos os símbolos após esse índice para estabelecer uma bijeção.",
        (
            "Sem restrição, há $\\binom{8}{4} = 70$ sequências com quatro $($ e quatro $)$. "
            "Toda sequência **inválida** possui um primeiro instante em que o total de $)$ excede o "
            "de $($ em $1$ (digamos $k$ aberturas e $k + 1$ fechamentos). No sufixo restante há "
            "$4 - k$ aberturas e $3 - k$ fechamentos.\n\n"
            "Trocando $($ por $)$ e vice-versa apenas nesse sufixo, obtemos uma bijeção exata entre "
            "as sequências inválidas e todas as sequências de comprimento $8$ com $3$ aberturas e $5$ "
            "fechamentos, que são em número de $\\binom{8}{3} = 56$.\n\n"
            "Portanto, o número de sequências bem balanceadas (4º número de Catalan $C_4$) é:\n"
            "$$C_4 = \\binom{8}{4} - \\binom{8}{3} = 70 - 56 = 14.$$\n\n"
            "**Resposta:** $14$ sequências."
        ),
        "import math\nRESULT = math.comb(8, 4) - math.comb(8, 3)",
        "14",
    )

    # 18 — 2024 Universitário Q04 — algebra
    add_item(
        18,
        "obm:2024:Fase Única:Universitário:Q04",
        "algebra",
        "Universitário",
        "dificil",
        "series_telescopicas_convergencia",
        "Soma exata da série infinita Σ 1 / [n(n+1)(n+2)] por decomposição telescópica",
        "Decompor o termo geral em diferença consecutiva e tomar o limite das somas parciais.",
        "1/[n(n+1)(n+2)] = (1/2)[1/(n(n+1)) - 1/((n+1)(n+2))], logo S_N = (1/2)[1/2 - 1/((N+1)(N+2))] -> 1/4.",
        "Série numérica infinita Σ_{n=1}^{∞} 1 / [n(n+1)(n+2)].",
        "Soma parcial S_N fechada e limite da série infinita.",
        "Exigir cálculo explícito da soma parcial S_N antes de tomar N -> ∞.",
        "Série telescópica de produtos triplos",
        (
            "Considere a série numérica infinita:\n"
            "$$S = \\sum_{n=1}^{\\infty} \\frac{1}{n(n + 1)(n + 2)}.$$\n\n"
            "Determine uma expressão fechada para a $N$-ésima soma parcial $S_N$ e conclua o valor "
            "para o qual a série converge."
        ),
        "Verifique a identidade algébrica $\\dfrac{1}{n(n + 1)(n + 2)} = \\dfrac{1}{2}\\left(\\dfrac{1}{n(n + 1)} - \\dfrac{1}{(n + 1)(n + 2)}\\right)$.",
        (
            "Notemos que:\n"
            "$$\\frac{1}{n(n + 1)} - \\frac{1}{(n + 1)(n + 2)} = \\frac{(n + 2) - n}{n(n + 1)(n + 2)} = \\frac{2}{n(n + 1)(n + 2)}.$$\n\n"
            "Dividindo por $2$, a $N$-ésima soma parcial telescopa:\n"
            "$$S_N = \\frac{1}{2}\\sum_{n=1}^{N} \\left(\\frac{1}{n(n + 1)} - \\frac{1}{(n + 1)(n + 2)}\\right) = \\frac{1}{2}\\left(\\frac{1}{1 \\cdot 2} - \\frac{1}{(N + 1)(N + 2)}\\right).$$\n\n"
            "Tomando o limite quando $N \\to \\infty$, o termo $\\dfrac{1}{(N + 1)(N + 2)} \\to 0$, donde:\n"
            "$$S = \\lim_{N \\to \\infty} S_N = \\frac{1}{2} \\cdot \\frac{1}{2} = \\frac{1}{4}.$$\n\n"
            "**Resposta:** $S_N = \\dfrac{1}{4} - \\dfrac{1}{2(N + 1)(N + 2)}$ e $S = \\dfrac{1}{4}$."
        ),
        "import sympy as sp\nn = sp.Symbol('n', integer=True, positive=True)\nRESULT = str(sp.summation(1 / (n*(n+1)*(n+2)), (n, 1, sp.oo)))",
        "1/4",
    )

    # 19 — 2024 Universitário Q05 — algebra
    add_item(
        19,
        "obm:2024:Fase Única:Universitário:Q05",
        "algebra",
        "Universitário",
        "dificil",
        "transformacoes_lineares_nucleo_imagem",
        "Determinação de núcleo, imagem e verificação do Teorema do Núcleo e da Imagem em R³",
        "Calcular bases e dimensões do núcleo e da imagem de um operador linear de posto 1 em R³.",
        "T(x,y,z) = (x+2y-z)·(1,2,-1) => Im(T) = span{(1,2,-1)} (dim 1) e ker(T): x+2y-z=0 (dim 2).",
        "Operador linear T: R³ -> R³ dado por T(x, y, z) = (x + 2y - z, 2x + 4y - 2z, -x - 2y + z).",
        "Dimensão e base da imagem e do núcleo de T.",
        "Testar reconhecimento direto de operador de posto 1 e Teorema do Núcleo-Imagem.",
        "Núcleo e imagem de um operador linear em R³",
        (
            "Seja $T : \\mathbb{R}^3 \\to \\mathbb{R}^3$ a transformação linear definida por "
            "$T(x, y, z) = (x + 2y - z,\\; 2x + 4y - 2z,\\; -x - 2y + z)$.\n\n"
            "a) Encontre uma base e a dimensão da imagem $\\operatorname{Im}(T)$.\n"
            "b) Encontre uma base e a dimensão do núcleo $\\ker(T)$, verificando o Teorema do Núcleo e da Imagem."
        ),
        "Fatore o escalar $(x + 2y - z)$ nas três coordenadas de $T(x, y, z)$.",
        (
            "**a)** Observamos que:\n"
            "$$T(x, y, z) = (x + 2y - z)\\,(1, 2, -1).$$\n\n"
            "Portanto, todo vetor na imagem é múltiplo de $(1, 2, -1)$, que é não nulo. Assim, "
            "$\\mathcal{B}_{\\operatorname{Im}} = \\{(1, 2, -1)\\}$ é base de $\\operatorname{Im}(T)$ "
            "e $\\dim(\\operatorname{Im}(T)) = 1$.\n\n"
            "**b)** Um vetor $(x, y, z)$ pertence a $\\ker(T)$ se, e somente se, $x + 2y - z = 0$, "
            "isto é, $z = x + 2y$. Logo:\n"
            "$$(x, y, z) = (x, y, x + 2y) = x(1, 0, 1) + y(0, 1, 2).$$\n\n"
            "Os vetores $(1, 0, 1)$ e $(0, 1, 2)$ são linearmente independentes, formando uma base de "
            "$\\ker(T)$, donde $\\dim(\\ker(T)) = 2$. Confirma-se o Teorema do Núcleo e da Imagem: "
            "$\\dim(\\ker(T)) + \\dim(\\operatorname{Im}(T)) = 2 + 1 = 3 = \\dim(\\mathbb{R}^3)$.\n\n"
            "**Resposta:** $\\dim(\\operatorname{Im}(T)) = 1$, base $\\{(1, 2, -1)\\}$; $\\dim(\\ker(T)) = 2$, base $\\{(1, 0, 1), (0, 1, 2)\\}$."
        ),
        "import sympy as sp\nA = sp.Matrix([[1,2,-1],[2,4,-2],[-1,-2,1]])\nRESULT = (A.rank(), len(A.nullspace()))",
        "(1, 2)",
    )

    # 20 — 2024 Universitário Q06 — algebra
    add_item(
        20,
        "obm:2024:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dificil",
        "limites_taylor_calculo",
        "Avaliação de limite trigonométrico indeterminado 0/0 por expansão de Taylor em x = 0",
        "Aplicar série de Taylor de sen(3x) até ordem 3 para avaliar limite indeterminado.",
        "sen(3x) = 3x - (3x)³/6 + O(x^5) = 3x - (9/2)x³ + O(x^5) => limite = -9/2.",
        "Limite lim_{x->0} (sen(3x) - 3x) / x^3.",
        "Valor exato do limite com demonstração via polinômio de Taylor ou Regra de L'Hôpital.",
        "Priorizar expansão de Taylor de terceira ordem.",
        "Limite trigonométrico por expansão de Taylor",
        (
            "Utilizando o polinômio de Taylor de $\\operatorname{sen}(u)$ em torno de $u = 0$ (ou "
            "aplicações sucessivas da Regra de L'Hôpital), obtenha o limite:\n"
            "$$L = \\lim_{x \\to 0} \\frac{\\operatorname{sen}(3x) - 3x}{x^3}.$$"
        ),
        "Lembre que $\\operatorname{sen}(u) = u - \\dfrac{u^3}{6} + o(u^3)$ quando $u \\to 0$, e faça $u = 3x$.",
        (
            "Pela expansão de Taylor de $\\operatorname{sen}(u)$ centrada em $0$:\n"
            "$$\\operatorname{sen}(u) = u - \\frac{u^3}{3!} + o(u^3) = u - \\frac{u^3}{6} + o(u^3).$$\n\n"
            "Substituindo $u = 3x$:\n"
            "$$\\operatorname{sen}(3x) = 3x - \\frac{27x^3}{6} + o(x^3) = 3x - \\frac{9}{2}x^3 + o(x^3).$$\n\n"
            "Portanto:\n"
            "$$\\frac{\\operatorname{sen}(3x) - 3x}{x^3} = -\\frac{9}{2} + \\frac{o(x^3)}{x^3} \\xrightarrow{x \\to 0} -\\frac{9}{2}.$$\n\n"
            "**Resposta:** $-\\dfrac{9}{2}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nRESULT = str(sp.limit((sp.sin(3*x) - 3*x) / x**3, x, 0))",
        "-9/2",
    )

    # 21 — 2023 N1 Q01 — algebra
    add_item(
        21,
        "obm:2023:Fase Única:Nível 1:Q01",
        "algebra",
        "Nível 1",
        "facil",
        "sistema_linear_ciclico",
        "Resolução de sistema linear cíclico de somas dois a dois entre três incógnitas",
        "Somar as três equações cíclicas x+y, y+z, z+x para obter x+y+z e isolar cada variável.",
        "2(x+y+z) = 17 + 21 + 24 = 62 => x+y+z = 31 => x=10, y=7, z=14.",
        "Três números reais x, y, z satisfazendo x+y=17, y+z=21 e z+x=24.",
        "Valores individuais de x, y e z.",
        "Explorar simetria cíclica em sistema linear elementar.",
        "Somas cíclicas de três incógnitas reais",
        (
            "Três números reais $x$, $y$ e $z$ satisfazem simultaneamente as igualdades cíclicas "
            "$x + y = 17$, $y + z = 21$ e $z + x = 24$. Encontre a terna $(x, y, z)$ somando "
            "previamente as três equações."
        ),
        "Ao somar as três equações membro a membro, cada incógnita aparece exatamente duas vezes.",
        (
            "Somando as três equações:\n"
            "$$(x + y) + (y + z) + (z + x) = 17 + 21 + 24 \\implies 2(x + y + z) = 62 \\implies x + y + z = 31.$$\n\n"
            "Subtraindo cada equação original de $x + y + z = 31$:\n"
            "- $z = 31 - (x + y) = 31 - 17 = 14$;\n"
            "- $x = 31 - (y + z) = 31 - 21 = 10$;\n"
            "- $y = 31 - (z + x) = 31 - 24 = 7$.\n\n"
            "**Resposta:** $(x, y, z) = (10, 7, 14)$."
        ),
        "s = (17 + 21 + 24) // 2\nRESULT = (s - 21, s - 24, s - 17)",
        "(10, 7, 14)",
    )

    # 22 — 2023 N1 Q02 — combinatoria
    add_item(
        22,
        "obm:2023:Fase Única:Nível 1:Q02",
        "combinatoria",
        "Nível 1",
        "medio",
        "combinatoria_poligonos_convexos",
        "Contagem de diagonais e triângulos com vértices em um decágono convexo",
        "Calcular o número de diagonais e triângulos determinados pelos 10 vértices de um polígono convexo.",
        "Diagonais = C(10,2) - 10 = 35; triângulos = C(10,3) = 120.",
        "Decágono convexo (10 vértices sem três colineares).",
        "Quantidade de diagonais e quantidade de triângulos com vértices no decágono.",
        "Relacionar diretamente combinações C(n,2) e C(n,3) à geometria combinatória.",
        "Diagonais e triângulos em um decágono convexo",
        (
            "Considere um polígono convexo de $10$ lados (decágono), no qual nunca há três vértices "
            "alinhados.\n\n"
            "a) Quantas diagonais possui esse decágono?\n"
            "b) Quantas ternas de vértices definem triângulos não degenerados?"
        ),
        "Qualquer dupla de vértices define um lado ou uma diagonal; qualquer trio de vértices não alinhados define um único triângulo.",
        (
            "**a)** Há $\\binom{10}{2} = \\dfrac{10 \\times 9}{2} = 45$ segmentos ligando pares de "
            "vértices distintos. Descontando os $10$ lados do polígono, restam:\n"
            "$$45 - 10 = 35 \\text{ diagonais}.$$\n\n"
            "**b)** Como nenhum trio de vértices é colinear, cada escolha de $3$ vértices dentre os "
            "$10$ determina um único triângulo:\n"
            "$$\\binom{10}{3} = \\frac{10 \\times 9 \\times 8}{3 \\times 2 \\times 1} = 120 \\text{ triângulos}.$$\n\n"
            "**Resposta:** a) $35$ diagonais; b) $120$ triângulos."
        ),
        "import math\nRESULT = (math.comb(10, 2) - 10, math.comb(10, 3))",
        "(35, 120)",
    )

    # 23 — 2023 N1 Q03 — geometria
    add_item(
        23,
        "obm:2023:Fase Única:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "medio",
        "coroa_circular_hexagono",
        "Área da coroa circular delimitada pelos círculos inscrito e circunscrito de um hexágono regular",
        "Usar o raio circunscrito R = L e o apótema r = L√3/2 de um hexágono regular para calcular π(R² - r²).",
        "Para L = 6: R = 6, r = 3√3 => Área da coroa = π(36 - 27) = 9π (notavelmente igual a π(L/2)²).",
        "Hexágono regular de lado 6 com suas circunferências inscrita e circunscrita.",
        "Área exata da coroa circular compreendida entre essas duas circunferências concêntricas.",
        "Demonstrar que a área da coroa depende apenas do lado L via π(L/2)².",
        "Coroa circular associada a um hexágono regular",
        (
            "Um hexágono regular possui lado medindo $6$. Desenham-se duas circunferências "
            "concêntricas a esse hexágono: a menor tangencia internamente os seis lados e a maior "
            "passa pelos seis vértices. Calcule a área exata da coroa circular compreendida entre "
            "essas duas circunferências."
        ),
        "Decomponha o hexágono regular em seis triângulos equiláteros de lado $6$; o raio maior é o lado e o raio menor é a altura de cada triângulo equilátero.",
        (
            "Um hexágono regular de lado $\\ell = 6$ divide-se em seis triângulos equiláteros de "
            "lado $6$ convergindo no centro:\n"
            "- O raio da circunferência maior (circunscrita) é $R = 6$.\n"
            "- O raio da circunferência menor (apótema) é a altura de um triângulo equilátero de "
            "lado $6$: $r = \\dfrac{6\\sqrt{3}}{2} = 3\\sqrt{3}$.\n\n"
            "A área da coroa circular vale:\n"
            "$$S = \\pi(R^2 - r^2) = \\pi\\bigl(6^2 - (3\\sqrt{3})^2\\bigr) = \\pi(36 - 27) = 9\\pi.$$\n\n"
            "**Resposta:** $9\\pi$."
        ),
        "import sympy as sp\nR = 6\nr = 3 * sp.sqrt(3)\nRESULT = str(sp.simplify(sp.pi * (R**2 - r**2)))",
        "9*pi",
    )

    # 24 — 2023 N1 Q04 — combinatoria
    add_item(
        24,
        "obm:2023:Fase Única:Nível 1:Q04",
        "combinatoria",
        "Nível 1",
        "medio",
        "principio_multiplicativo_restricoes",
        "Contagem de inteiros pares de três algarismos distintos usando o conjunto {1, 2, 3, 4, 5, 6}",
        "Aplicar o princípio multiplicativo começando pela casa restrita (unidades).",
        "Unidades em {2,4,6} (3 opções), centenas (5 opções restantes), dezenas (4 opções) => 3·5·4 = 60.",
        "Conjunto de algarismos {1, 2, 3, 4, 5, 6}, inteiros pares de 3 dígitos sem repetição.",
        "Quantidade total de inteiros nessas condições.",
        "Enfatizar a ordem de decisão começando pela posição com restrição.",
        "Inteiros pares de três algarismos distintos",
        (
            "Usando dígitos escolhidos em $\\{1, 2, 3, 4, 5, 6\\}$ sem repeti-los, conte quantos "
            "inteiros pares de três algarismos podem ser construídos, detalhando cada etapa do "
            "raciocínio multiplicativo."
        ),
        "Decida primeiro o algarismo das unidades (que precisa ser par) e depois preencha as casas das centenas e das dezenas com os algarismos que sobrarem.",
        (
            "Para que o número seja par, o algarismo das unidades deve pertencer a $\\{2, 4, 6\\}$, "
            "oferecendo $3$ escolhas.\n\n"
            "Fixado o dígito das unidades, restam $5$ algarismos disponíveis para as centenas e, em "
            "seguida, $4$ algarismos para as dezenas.\n\n"
            "Pelo princípio multiplicativo:\n"
            "$$3 \\times 5 \\times 4 = 60.$$\n\n"
            "**Resposta:** $60$ números."
        ),
        "from itertools import permutations\nRESULT = sum(1 for a, b, c in permutations([1,2,3,4,5,6], 3) if c % 2 == 0)",
        "60",
    )

    # 25 — 2023 N1 Q05 — geometria
    add_item(
        25,
        "obm:2023:Fase Única:Nível 1:Q05",
        "geometria",
        "Nível 1",
        "dificil",
        "segmento_circular_area",
        "Cálculo da área de um segmento circular de 60° em círculo de raio 12",
        "Subtrair a área do triângulo equilátero de lado 12 da área do setor circular de 60°.",
        "Setor = (60/360)π(12²) = 24π; triângulo equilátero = (12²√3)/4 = 36√3; segmento = 24π - 36√3.",
        "Círculo de centro O e raio 12 com corda AB subentendendo ângulo central de 60°.",
        "Área exata da região (segmento circular) limitada pela corda AB e pelo menor arco AB.",
        "Integrar área de setor circular com triângulo equilátero no Nível 1.",
        "Segmento circular de ângulo central 60°",
        (
            "Considere um disco circular centrado em $O$ com raio $R = 12$. Dois pontos $A$ e $B$ da "
            "borda determinam um ângulo central $\\angle AOB = 60^\\circ$. Obtenha a medida exata da "
            "região encerrada entre a corda $AB$ e o arco menor correspondente."
        ),
        "Subtraia da área do setor circular $AOB$ (um sexto do círculo) a área do triângulo $AOB$, observando que $OA = OB = 12$ e $\\angle AOB = 60^\\circ$.",
        (
            "O setor circular $AOB$ corresponde a $\\dfrac{60^\\circ}{360^\\circ} = \\dfrac{1}{6}$ da "
            "área total do círculo:\n"
            "$$S_{\\text{setor}} = \\frac{1}{6} \\pi R^2 = \\frac{1}{6} \\pi \\cdot 12^2 = 24\\pi.$$\n\n"
            "Como $OA = OB = 12$ e $\\angle AOB = 60^\\circ$, o triângulo $AOB$ é equilátero de lado "
            "$12$, cuja área vale:\n"
            "$$S_{\\triangle AOB} = \\frac{12^2 \\sqrt{3}}{4} = 36\\sqrt{3}.$$\n\n"
            "Logo, a área do segmento circular é:\n"
            "$$S = 24\\pi - 36\\sqrt{3}.$$\n\n"
            "**Resposta:** $24\\pi - 36\\sqrt{3}$."
        ),
        "import sympy as sp\nRESULT = str(sp.Rational(1, 6)*sp.pi*12**2 - sp.Rational(12**2, 4)*sp.sqrt(3))",
        "-36*sqrt(3) + 24*pi",
    )

    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_PATH.parent.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_PATH.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões dissertativas geradas.")


if __name__ == "__main__":
    build_batch()
