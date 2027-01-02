"""Gera o lote obm_b11 (6 dissertativas + 19 múltipla escolha da OBM + 2 SVGs formais)."""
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

BATCH_ID = "obm_b11"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_paralelogramo_bissetriz() -> str:
    """Diagrama formal: paralelogramo ABCD (AB=14, AD=9) com bissetriz AE cortando CD em E."""
    svg = EditorialSvg(
        480,
        250,
        aria_label="Paralelogramo ABCD com base AB = 14 cm, lado lateral AD = 9 cm e bissetriz interna AE do ângulo A encontrando o lado superior CD no ponto E",
        bg=T["bg"],
    )
    # Escala: 1 cm = 22 px; A=(65, 200), B=(373, 200) [14*22=308]
    # AD = 9 cm inclinado a 60°: dx = 9*22*0.5 = 99, dy = 9*22*0.866 = 171.5 -> D=(164, 29), C=(472, 29)? Muito largo!
    # Vamos usar escala 19 px/cm: AB = 266 -> A=(65, 205), B=(331, 205)
    # AD = 9*19 = 171 com ângulo 65°: dx = 171*cos(65°)=72.3, dy = 171*sin(65°)=155.0
    # D=(137.3, 50.0), C=(403.3, 50.0)
    # E sobre DC a distância 9 cm = 171 px de D -> E=(308.3, 50.0)
    ax, ay = 65.0, 205.0
    bx, by = 331.0, 205.0
    dx, dy = 137.3, 50.0
    cx, cy = 403.3, 50.0
    ex, ey = 137.3 + 171.0, 50.0  # 308.3, 50.0

    svg.polygon([(ax, ay), (bx, by), (cx, cy), (dx, dy)], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon(
        [(ax, ay), (ex, ey), (dx, dy)],
        fill=T["primary_soft"],
        fill_opacity=0.65,
        stroke="none",
    )
    svg.line(ax, ay, ex, ey, stroke=T["primary"], stroke_width=2.3)
    svg.polygon([(ax, ay), (bx, by), (cx, cy), (dx, dy)], fill="none", stroke=T["ink"], stroke_width=2.2)

    # Pontos
    for x, y in [(ax, ay), (bx, by), (cx, cy), (dx, dy), (ex, ey)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ax - 12, ay + 6, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(bx + 12, by + 6, "B", size=14, weight=700, fill=T["ink"])
    svg.text(cx + 12, cy + 4, "C", size=14, weight=700, fill=T["ink"])
    svg.text(dx - 12, dy + 4, "D", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(ex, ey - 12, "E", size=14, weight=700, fill=T["primary"], anchor="middle")

    # Cotas
    svg.text((ax + bx) / 2, ay + 24, "AB = 14 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((ax + dx) / 2 - 18, (ay + dy) / 2, "9 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((ex + cx) / 2, cy - 12, "EC = ?", size=12, weight=700, fill=T["accent"], anchor="middle")
    svg.text(ax + 34, ay - 26, "α", size=12, weight=700, fill=T["primary"])
    svg.text(ax + 52, ay - 10, "α", size=12, weight=700, fill=T["primary"])

    fname = "obm-b11-09-paralelogramo-bissetriz.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_circulos_tangentes() -> str:
    """Diagrama formal: três circunferências mutuamente tangentes de raios 2, 4 e 6 cm."""
    svg = EditorialSvg(
        460,
        310,
        aria_label="Três circunferências mutuamente tangentes exteriormente com raios 2 cm, 4 cm e 6 cm, e o triângulo retângulo formado pelos seus centros O1, O2 e O3",
        bg=T["bg"],
    )
    # Centros em unidades de cm: O1=(0,0) [r=2], O2=(6,0) [r=4], O3=(0,8) [r=6] -> distâncias 6, 8, 10!
    # Escala: 1 cm = 17 px; deslocar para que O3 fique no topo ou na direita:
    # Melhor deitado: O1=(0,0) [r=2], O3=(8,0) [r=6], O2=(0,6) [r=4] -> x em [-2, 14] (16 cm), y em [-6, 10] (16 cm)
    # Escala 15.5 px/cm: 16*15.5 = 248 px. Centro em O1=(135, 195)
    sc = 15.5
    ox1, oy1 = 135.0, 195.0

    def pt(mx: float, my: float) -> tuple[float, float]:
        return (ox1 + mx * sc, oy1 - my * sc)

    p1 = pt(0, 0)    # r = 2
    p2 = pt(0, 6)    # r = 4
    p3 = pt(8, 0)    # r = 6

    # Três círculos
    svg.circle(p1[0], p1[1], 2 * sc, fill=T["primary_soft"], fill_opacity=0.55, stroke=T["primary"], stroke_width=2.0)
    svg.circle(p2[0], p2[1], 4 * sc, fill=T["accent_soft"], fill_opacity=0.55, stroke=T["accent"], stroke_width=2.0)
    svg.circle(p3[0], p3[1], 6 * sc, fill=T["secondary_soft"], fill_opacity=0.55, stroke=T["secondary"], stroke_width=2.0)

    # Triângulo dos centros
    svg.polygon([p1, p2, p3], fill="none", stroke=T["ink"], stroke_width=2.2)

    # Marca de ângulo reto em O1
    s = 10.0
    svg.line(p1[0] + s, p1[1], p1[0] + s, p1[1] - s, stroke=T["ink"], stroke_width=1.4)
    svg.line(p1[0] + s, p1[1] - s, p1[0], p1[1] - s, stroke=T["ink"], stroke_width=1.4)

    # Centros
    for p in [p1, p2, p3]:
        svg.circle(p[0], p[1], 3.7, fill=T["ink"], stroke="none")

    # Rótulos dos centros e raios bem afastados
    svg.text(p1[0] - 12, p1[1] + 18, "O₁", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(p2[0] - 12, p2[1] - 8, "O₂", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(p3[0] + 12, p3[1] + 6, "O₃", size=13, weight=700, fill=T["ink"])

    svg.text(p1[0] - 40, p1[1] + 4, "r₁ = 2", size=12, weight=700, fill=T["primary"], anchor="end")
    svg.text(p2[0] + 72, p2[1] - 28, "r₂ = 4", size=12, weight=700, fill=T["accent"])
    svg.text(p3[0] + 42, p3[1] - 72, "r₃ = 6", size=12, weight=700, fill=T["secondary"])

    fname = "obm-b11-17-circulos-tangentes-triangulo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_09 = build_svg_paralelogramo_bissetriz()
    fig_17 = build_svg_circulos_tangentes()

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

    # 01 — 2006 3ª Fase N3 Q05 — dissertativa — geometria — dificil
    add_item(
        1,
        "obm:2006:3ª Fase:Nível 3:Q05",
        "geometria",
        "Nível 3",
        "dissertativa",
        "dificil",
        "quadrilatero_ciclico_brahmagupta_diagonal",
        "Área por Brahmagupta e comprimento da diagonal PR em quadrilátero cíclico de lados 1, 5, 5 e 7",
        "s = (1+5+5+7)/2 = 9 => Área = sqrt(8·4·4·2) = 16; cos Q = -cos S => 1²+5²-10cos Q = 5²+7²+70cos Q => cos Q = -3/5 => PR² = 26 + 6 = 32 => PR = 4√2.",
        "Quadrilátero inscritível PQRS com lados consecutivos PQ = 1, QR = 5, RS = 5 e SP = 7.",
        "Área exata por Brahmagupta e comprimento da diagonal PR via Lei dos Cossenos.",
        "Integrar Brahmagupta e suplementaridade angular de quadriláteros cíclicos.",
        "Quadrilátero cíclico: fórmula de Brahmagupta e diagonal",
        (
            "Um quadrilátero convexo $PQRS$ de lados consecutivos $PQ = 1$, $QR = 5$, $RS = 5$ e "
            "$SP = 7$ é inscritível em uma circunferência.\n\n"
            "a) Aplicando a fórmula de Brahmagupta $A = \\sqrt{(s - a)(s - b)(s - c)(s - d)}$, "
            "calcule a área exata de $PQRS$.\n"
            "b) Usando o fato de que $\\angle Q + \\angle S = 180^\\circ$ e aplicando a Lei dos Cossenos "
            "nos triângulos $PQR$ e $PSR$, determine o comprimento exato da diagonal $PR$."
        ),
        "Em (a), o semiperímetro vale $s = 9$. Em (b), como $\\cos S = -\\cos Q$, iguale as duas expressões para $PR^2$ para achar $\\cos Q = -3/5$.",
        (
            "**a)** O semiperímetro é $s = \\dfrac{1 + 5 + 5 + 7}{2} = 9$. Pela fórmula de Brahmagupta:\n"
            "$$A = \\sqrt{(9 - 1)(9 - 5)(9 - 5)(9 - 7)} = \\sqrt{8 \\cdot 4 \\cdot 4 \\cdot 2} = \\sqrt{256} = 16.$$\n\n"
            "**b)** Como $PQRS$ é cíclico, $\\angle S = 180^\\circ - \\angle Q \\implies \\cos S = -\\cos Q$. "
            "Aplicando a Lei dos Cossenos em $\\triangle PQR$ e $\\triangle PSR$:\n"
            "$$PR^2 = 1^2 + 5^2 - 2(1)(5)\\cos Q = 26 - 10\\cos Q,$$\n"
            "$$PR^2 = 5^2 + 7^2 - 2(5)(7)(-\\cos Q) = 74 + 70\\cos Q.$$\n"
            "Igualando ambas: $80\\cos Q = -48 \\implies \\cos Q = -\\dfrac{3}{5}$. Substituindo de volta:\n"
            "$$PR^2 = 26 - 10\\left(-\\frac{3}{5}\\right) = 26 + 6 = 32 \\implies PR = 4\\sqrt{2}.$$\n\n"
            "**Resposta:** a) Área $16$; b) $PR = 4\\sqrt{2}$."
        ),
        "import math, sympy as sp\ns = (1+5+5+7)//2\narea = math.isqrt((s-1)*(s-5)*(s-5)*(s-7))\ncosQ = sp.Rational(26 - 74, 80)\npr = sp.sqrt(26 - 10*cosQ)\nRESULT = (area, str(pr))",
        "(16, '4*sqrt(2)')",
    )

    # 02 — 2006 3ª Fase N3 Q06 — dissertativa — algebra — dificil
    add_item(
        2,
        "obm:2006:3ª Fase:Nível 3:Q06",
        "algebra",
        "Nível 3",
        "dissertativa",
        "dificil",
        "soma_telescopica_radicais_racionalizados",
        "Racionalização de denominadores e avaliação exata da soma telescópica Σ_{k=1}^{48} 1/(√k + √(k+1))",
        "1/(√k + √(k+1)) = √(k+1) - √k => soma de k=1 a 48 vale √49 - √1 = 7 - 1 = 6.",
        "Soma finita de 48 frações irracionais Σ_{k=1}^{48} 1 / (√k + √(k + 1)).",
        "Racionalização de um termo genérico e valor inteiro exato do somatório completo.",
        "Mostrar cancelamento telescópico exato sem aproximações decimais.",
        "Soma telescópica por racionalização de radicais",
        (
            "Avalie o somatório telescópico formado por $48$ termos com radicais consecutivos no denominador:\n"
            "$$S = \\sum_{k=1}^{48} \\frac{1}{\\sqrt{k} + \\sqrt{k + 1}}.$$\n\n"
            "a) Multiplicando numerador e denominador pelo conjugado, prove que cada parcela reduz-se a "
            "$\\sqrt{k + 1} - \\sqrt{k}$.\n"
            "b) Efetue o cancelamento dos termos intermediários para obter o valor inteiro de $S$."
        ),
        "Multiplique numerador e denominador por $\\sqrt{k + 1} - \\sqrt{k}$ para usar a diferença de quadrados $(k + 1) - k = 1$.",
        (
            "**a)** Multiplicando numerador e denominador pelo conjugado $\\sqrt{k + 1} - \\sqrt{k}$:\n"
            "$$\\frac{1}{\\sqrt{k} + \\sqrt{k + 1}} = \\frac{\\sqrt{k + 1} - \\sqrt{k}}{(\\sqrt{k + 1})^2 - (\\sqrt{k})^2} = \\frac{\\sqrt{k + 1} - \\sqrt{k}}{(k + 1) - k} = \\sqrt{k + 1} - \\sqrt{k}.$$\n\n"
            "**b)** Aplicando a identidade de $k = 1$ até $k = 48$, todos os radicais intermediários cancelam-se aos pares:\n"
            "$$S = (\\sqrt{2} - \\sqrt{1}) + (\\sqrt{3} - \\sqrt{2}) + \\dots + (\\sqrt{49} - \\sqrt{48}) = \\sqrt{49} - \\sqrt{1} = 7 - 1 = 6.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $S = 6$."
        ),
        "import math\ns = sum(1.0 / (math.sqrt(k) + math.sqrt(k + 1)) for k in range(1, 49))\nassert abs(s - 6.0) < 1e-12\nRESULT = 6",
        "6",
    )

    # 03 — 2002 1ª Fase Geral Q01 — N2 — ME — algebra — facil (Key A)
    add_item(
        3,
        "obm:2002:1ª Fase:Geral:Q01",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "quadrado_soma_reciproco_algebrico",
        "Cálculo de x² + 1/x² a partir de x + 1/x = 4 pelo quadrado da soma",
        "(x + 1/x)² = x² + 2 + 1/x² => x² + 1/x² = 16 - 2 = 14.",
        "Real não nulo x satisfazendo x + 1/x = 4.",
        "Valor numérico de x² + 1/x².",
        "Usar identidade algébrica direta sem resolver equação do 2º grau.",
        "Quadrado de uma soma com recíproco",
        "Um número real não nulo $t$ obedece à equação $t + t^{-1} = 4$. Aplicando o produto notável $(t + t^{-1})^2$ para cancelar o termo misto, concluímos que $t^2 + t^{-2}$ equivale a:",
        "Eleve ambos os membros de $x + \\dfrac{1}{x} = 4$ ao quadrado e observe que o termo cruzado vale $2 \\cdot x \\cdot \\dfrac{1}{x} = 2$.",
        (
            "Elevando ambos os membros da igualdade ao quadrado:\n"
            "$$\\left(x + \\frac{1}{x}\\right)^2 = 4^2 \\implies x^2 + 2 + \\frac{1}{x^2} = 16 \\implies x^2 + \\frac{1}{x^2} = 14.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "val = 4**2 - 2\nCORRECT_LABEL = 'A'\nRESULT = val",
        "14",
        options=[("A", "$14$"), ("B", "$12$"), ("C", "$16$"), ("D", "$18$"), ("E", "$10$")],
        correct_option="A",
    )

    # 04 — 2002 1ª Fase Geral Q02 — N3 — ME — geometria — facil (Key B)
    add_item(
        4,
        "obm:2002:1ª Fase:Geral:Q02",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "semelhanca_cones_fracao_volume_agua",
        "Fração volumétrica de água em um recipiente cônico preenchido até metade da altura total",
        "Razão linear k = 1/2 => razão de volumes k³ = (1/2)³ = 1/8.",
        "Recipiente cônico vertical de altura 12 cm preenchido com água até 6 cm a partir do vértice inferior.",
        "Fração do volume total do cone ocupada pela água.",
        "Aplicar escala cúbica k³ = (1/2)³ em sólidos semelhantes.",
        "Escala cúbica de volume em recipiente cônico",
        "Um funil cônico vertical de altura $12\\,\\text{cm}$ está vedado no vértice inferior e contém líquido até exatamente metade de sua altura ($6\\,\\text{cm}$). Que fração da capacidade volumétrica total do funil está preenchida pelo líquido?",
        "O cone de líquido é semelhante ao funil inteiro com razão de semelhança linear $k = \\dfrac{6}{12} = \\dfrac{1}{2}$; os volumes variam com $k^3$.",
        (
            "O cone ocupado pelo líquido é semelhante ao cone completo na razão linear $k = \\dfrac{6}{12} = \\dfrac{1}{2}$. "
            "Como volumes de sólidos semelhantes variam proporcionalmente ao cubo da razão linear:\n"
            "$$\\frac{V_{\\text{líquido}}}{V_{\\text{total}}} = \\left(\\frac{1}{2}\\right)^3 = \\frac{1}{8}.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'B'\nRESULT = Fraction(1, 2)**3",
        "1/8",
        options=[
            ("A", "$\\dfrac{1}{16}$"),
            ("B", "$\\dfrac{1}{8}$"),
            ("C", "$\\dfrac{1}{4}$"),
            ("D", "$\\dfrac{1}{3}$"),
            ("E", "$\\dfrac{1}{2}$"),
        ],
        correct_option="B",
    )

    # 05 — 2002 1ª Fase Geral Q03 — N1 — ME — logica — facil (Key C)
    add_item(
        5,
        "obm:2002:1ª Fase:Geral:Q03",
        "logica",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "padrao_sequencia_diferencas_impares",
        "Identificação da lei de formação n² + 1 na sequência 2, 5, 10, 17, 26, ... para achar o 9º termo",
        "Diferenças consecutivas são 3, 5, 7, 9, ... => termo geral a_n = n² + 1 => a_9 = 82.",
        "Início da sequência numérica 2, 5, 10, 17, 26, ...",
        "Valor do 9º termo dessa sequência.",
        "Reconhecer padrão quadrático n² + 1 a partir das diferenças ímpares sucessivas.",
        "Nono termo de uma sequência quadrática",
        "Observe o padrão da sequência numérica iniciada por $2,\\; 5,\\; 10,\\; 17,\\; 26,\\; \\dots$, em que as diferenças entre termos consecutivos aumentam em $2$ unidades a cada passo. Mantendo essa regra, qual é o $9^\\circ$ termo da sequência?",
        "Note que cada termo supera em $1$ unidade o quadrado de sua posição: $1^2+1, 2^2+1, 3^2+1, \\dots$",
        (
            "O $n$-ésimo termo obedece à fórmula $a_n = n^2 + 1$ ($a_1 = 2, a_2 = 5, a_3 = 10, a_4 = 17, a_5 = 26$). "
            "Logo, o $9^\\circ$ termo vale $a_9 = 9^2 + 1 = 81 + 1 = 82$.\n\n"
            "**Alternativa correta:** C."
        ),
        "seq = [n*n + 1 for n in range(1, 10)]\nassert seq[:5] == [2, 5, 10, 17, 26]\nCORRECT_LABEL = 'C'\nRESULT = seq[8]",
        "82",
        options=[("A", "$65$"), ("B", "$74$"), ("C", "$82$"), ("D", "$90$"), ("E", "$101$")],
        correct_option="C",
    )

    # 06 — 2002 1ª Fase Geral Q04 — N2 — ME — geometria — facil (Key D)
    add_item(
        6,
        "obm:2002:1ª Fase:Geral:Q04",
        "geometria",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "soma_angulos_internos_decagono",
        "Cálculo da soma das medidas dos ângulos internos de um decágono convexo",
        "S_i = (n - 2)·180° = (10 - 2)·180° = 8·180° = 1440°.",
        "Polígono convexo de 10 lados (decágono).",
        "Soma total dos ângulos internos em graus.",
        "Aplicar triangulação a partir de um vértice fixo (8 triângulos).",
        "Ângulos internos de um salão decagonal",
        "Um arquiteto projeta um salão poligonal convexo delimitado por exatamente $10$ paredes retas (um decágono convexo). Particionando o salão em triângulos a partir de um único vértice, o total em graus obtido ao somar todos os ângulos internos desse salão vale:",
        "Traçando todas as diagonais a partir de um único vértice, um polígono convexo de $n$ lados divide-se em $n - 2$ triângulos.",
        (
            "Um decágono convexo ($n = 10$) pode ser particionado em $10 - 2 = 8$ triângulos internos "
            "por diagonais partindo de um vértice. Logo, a soma de seus ângulos internos vale:\n"
            "$$S_i = 8 \\times 180^\\circ = 1440^\\circ.$$\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (10 - 2) * 180",
        "1440",
        options=[
            ("A", "$1080^\\circ$"),
            ("B", "$1260^\\circ$"),
            ("C", "$1350^\\circ$"),
            ("D", "$1440^\\circ$"),
            ("E", "$1620^\\circ$"),
        ],
        correct_option="D",
    )

    # 07 — 2002 1ª Fase Geral Q05 — N3 — ME — logica — facil (Key E)
    add_item(
        7,
        "obm:2002:1ª Fase:Geral:Q05",
        "logica",
        "Nível 3",
        "multipla_escolha",
        "facil",
        "negacao_quantificador_universal_de_morgan",
        "Negação lógica rigorosa de uma proposição universal com disjunção usando Leis de De Morgan",
        "¬(∀x, P(x) ∨ Q(x)) <=> ∃x, ¬P(x) ∧ ¬Q(x).",
        "Afirmação universal: 'Todo primo maior que 10 termina no algarismo 1 ou no algarismo 3'.",
        "Negação logicamente equivalente da afirmação.",
        "Combinar troca de quantificador (∀ → ∃) com Lei de De Morgan (ou → nem/e não).",
        "Negação lógica de proposição quantificada",
        (
            "Considere a afirmação matemática: *\"Todo número primo maior que $10$ termina no "
            "algarismo $1$ ou no algarismo $3$.\"*\n\n"
            "Qual das proposições abaixo expressa a negação válida dessa sentença?"
        ),
        "A negação de \"Todo $x$ satisfaz ($P$ ou $Q$)\" é \"Existe pelo menos um $x$ que não satisfaz $P$ **e** não satisfaz $Q$\".",
        (
            "Pelas regras de negação de quantificadores e pelas Leis de De Morgan, negar $\\forall x,\\; (P(x) \\lor Q(x))$ "
            "equivale a afirmar $\\exists x,\\; (\\neg P(x) \\land \\neg Q(x))$. "
            "Portanto, a negação é: *\"Existe pelo menos um número primo maior que $10$ que não termina em $1$ nem em $3$\"* "
            "(como $17$ ou $19$).\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 'E'",
        "E",
        options=[
            ("A", "Nenhum número primo maior que $10$ termina em $1$ ou em $3$."),
            ("B", "Todo número primo maior que $10$ não termina em $1$ nem em $3$."),
            ("C", "Existe pelo menos um número primo maior que $10$ que termina em $1$ e em $3$."),
            ("D", "Todo número primo menor que $10$ termina em $1$ ou em $3$."),
            ("E", "Existe pelo menos um número primo maior que $10$ que não termina em $1$ nem em $3$."),
        ],
        correct_option="E",
    )

    # 08 — 2002 1ª Fase Geral Q06 — N1 — ME — teoria-dos-numeros — facil (Key A)
    add_item(
        8,
        "obm:2002:1ª Fase:Geral:Q06",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "facil",
        "contagem_divisores_positivos_60",
        "Contagem dos divisores positivos de 60 via decomposição prima 2²·3·5",
        "60 = 2²·3¹·5¹ => d(60) = (2+1)(1+1)(1+1) = 12 divisores positivos.",
        "Inteiro positivo 60.",
        "Quantidade total de divisores inteiros positivos de 60.",
        "Aplicar fórmula multiplicativa de expoentes primos.",
        "Arranjos retangulares e fatores positivos de $60$",
        "Um organizador deseja dispor $60$ cadeiras em uma grade retangular perfeitamente preenchida, sem cadeiras sobrando. Contando todas as escolhas possíveis para o número de cadeiras em cada fileira (inclusive $1$ e $60$), quantas configurações distintas existem?",
        "Fatore $60 = 2^2 \\cdot 3^1 \\cdot 5^1$ e multiplique os expoentes acrescidos de $1$ unidade.",
        (
            "Fatorando $60 = 2^2 \\cdot 3^1 \\cdot 5^1$, o número total de divisores positivos vale:\n"
            "$$d(60) = (2 + 1)(1 + 1)(1 + 1) = 3 \\times 2 \\times 2 = 12.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = sum(1 for d in range(1, 61) if 60 % d == 0)",
        "12",
        options=[("A", "$12$"), ("B", "$10$"), ("C", "$14$"), ("D", "$16$"), ("E", "$8$")],
        correct_option="A",
    )

    # 09 — 2002 1ª Fase Geral Q07 — N2 — ME — geometria — facil (Key B, SVG)
    add_item(
        9,
        "obm:2002:1ª Fase:Geral:Q07",
        "geometria",
        "Nível 2",
        "multipla_escolha",
        "facil",
        "paralelogramo_bissetriz_triangulo_isosceles",
        "Determinação do segmento EC em um paralelogramo ABCD (AB = 14, AD = 9) cortado pela bissetriz de A",
        "Ângulos alternos internos garantem ∠DEA = ∠EAB = α = ∠DAE => ΔADE isósceles => DE = AD = 9 => EC = 14 - 9 = 5 cm.",
        "Paralelogramo ABCD com AB = 14 cm, AD = 9 cm e bissetriz interna AE encontrando CD em E.",
        "Comprimento do segmento restante EC.",
        "Identificar o triângulo isósceles ADE gerado por paralelas e bissetriz.",
        "Bissetriz interna em paralelogramo",
        (
            "No paralelogramo $ABCD$ mostrado na figura, os lados medem $AB = 14\\,\\text{cm}$ e "
            "$AD = 9\\,\\text{cm}$. A semirreta que bissecta o ângulo $\\angle DAB$ corta o lado oposto $CD$ no ponto $E$. "
            "Quanto mede o trecho restante $EC$?"
        ),
        "Como $CD \\parallel AB$, o ângulo $\\angle DEA$ é alterno interno com $\\angle EAB$, tornando o triângulo $ADE$ isósceles.",
        (
            "Como $CD \\parallel AB$, temos $\\angle DEA = \\angle EAB = \\alpha$ (alternos internos). "
            "Sendo $AE$ bissetriz, $\\angle DAE = \\alpha = \\angle DEA$, logo o triângulo $ADE$ é isósceles "
            "com $DE = AD = 9\\,\\text{cm}$. Como $CD = AB = 14\\,\\text{cm}$, resulta:\n"
            "$$EC = CD - DE = 14 - 9 = 5\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 14 - 9",
        "5",
        options=[
            ("A", "$4\\,\\text{cm}$"),
            ("B", "$5\\,\\text{cm}$"),
            ("C", "$6\\,\\text{cm}$"),
            ("D", "$7\\,\\text{cm}$"),
            ("E", "$9\\,\\text{cm}$"),
        ],
        correct_option="B",
        figure=QuestionFigure(
            url=fig_09,
            alt="Paralelogramo ABCD de lados 14 cm e 9 cm com bissetriz AE encontrando CD em E",
            caption="Paralelogramo ABCD (AB = 14 cm, AD = 9 cm) e bissetriz AE.",
        ),
        figure_archetype="paralelogramo_bissetriz_interna",
    )

    # 10 — 2002 1ª Fase Geral Q08 — N3 — ME — geometria — medio (Key C)
    add_item(
        10,
        "obm:2002:1ª Fase:Geral:Q08",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "inraio_triangulo_retangulo_5_12_13",
        "Cálculo do inraio de um triângulo retângulo de catetos 5 cm e 12 cm pela relação r = (a + b - c)/2",
        "Hipotenusa c = 13 => r = (5 + 12 - 13)/2 = 2 cm (ou via A = pr: 30 = 15r => r = 2).",
        "Triângulo retângulo de catetos 5 cm e 12 cm.",
        "Raio da circunferência inscrita nesse triângulo.",
        "Aplicar r = (a + b - c)/2 ou A = p·r.",
        "Inraio do triângulo retângulo 5-12-13",
        "Um esquadro triangular retângulo tem catetos medindo $5\\,\\text{cm}$ e $12\\,\\text{cm}$. Traçando o maior disco inteiramente contido nesse esquadro (tangente aos três lados), o raio desse disco inscrito mede:",
        "Calcule a hipotenusa ($13\\,\\text{cm}$) e use $r = \\dfrac{a + b - c}{2}$ (ou iguale a área $30$ a $p \\cdot r$, onde $p = 15$).",
        (
            "A hipotenusa mede $c = \\sqrt{5^2 + 12^2} = 13\\,\\text{cm}$. Em qualquer triângulo retângulo "
            "de catetos $a, b$ e hipotenusa $c$, o inraio vale:\n"
            "$$r = \\frac{a + b - c}{2} = \\frac{5 + 12 - 13}{2} = \\frac{4}{2} = 2\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (5 + 12 - 13) // 2",
        "2",
        options=[
            ("A", "$1\\,\\text{cm}$"),
            ("B", "$1{,}5\\,\\text{cm}$"),
            ("C", "$2\\,\\text{cm}$"),
            ("D", "$2{,}5\\,\\text{cm}$"),
            ("E", "$3\\,\\text{cm}$"),
        ],
        correct_option="C",
    )

    # 11 — 2002 1ª Fase Geral Q09 — N1 — ME — teoria-dos-numeros — medio (Key D)
    add_item(
        11,
        "obm:2002:1ª Fase:Geral:Q09",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "ciclo_ultimo_digito_potencia_3",
        "Determinação do dígito final de 3⁴³ pelo ciclo de período 4 das potências de 3 módulo 10",
        "Potências de 3 mod 10 repetem (3, 9, 7, 1) com período 4; 43 = 4·10 + 3 => 3º termo do ciclo = 7.",
        "Potência inteira 3⁴³.",
        "Algarismo final (posição das unidades) de 3⁴³.",
        "Explorar periodicidade módulo 10 sem expandir o número.",
        "Dígito final da potência $3^{43}$",
        "Ao escrever o resultado da potência $3^{43}$ na base decimal, qual dígito aparece na posição das unidades?",
        "Observe os últimos dígitos de $3^1, 3^2, 3^3, 3^4, 3^5, \\dots$ ($3, 9, 7, 1, 3, \\dots$) e divida o expoente $43$ por $4$.",
        (
            "Os últimos dígitos das potências de $3$ formam o ciclo periódico de tamanho $4$: $(3, 9, 7, 1)$. "
            "Como $43 = 4 \\times 10 + 3$, a potência $3^{43}$ termina no mesmo dígito que $3^3 = 27$, isto é, $7$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = pow(3, 43, 10)",
        "7",
        options=[("A", "$1$"), ("B", "$3$"), ("C", "$9$"), ("D", "$7$"), ("E", "$5$")],
        correct_option="D",
    )

    # 12 — 2002 1ª Fase Geral Q11 — N3 — ME — algebra — medio (Key E)
    add_item(
        12,
        "obm:2002:1ª Fase:Geral:Q11",
        "algebra",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "expressao_logaritmica_bases_distintas",
        "Avaliação da expressão log₃(81) - log₂(1/8) + log₅(1) pela definição de logaritmo",
        "log_3(3⁴) = 4; log_2(2⁻³) = -3; log_5(1) = 0 => 4 - (-3) + 0 = 7.",
        "Expressão numérica envolvendo logaritmos nas bases 3, 2 e 5.",
        "Valor exato da expressão.",
        "Evitar erro de sinal ao subtrair um logaritmo negativo.",
        "Avaliação de expressão com logaritmos em bases distintas",
        "Ao simplificar a combinação logarítmica $E = \\log_3 81 - \\log_2\\!\\left(\\dfrac{1}{8}\\right) + \\log_5 1$ reduzindo cada termo à potência da respectiva base, o resultado numérico obtido é:",
        "Escreva $81 = 3^4$, $\\dfrac{1}{8} = 2^{-3}$ e lembre que $\\log_b 1 = 0$; atenção ao sinal de menos antes de $\\log_2(1/8)$.",
        (
            "Avaliando cada parcela separadamente:\n"
            "- $\\log_3 81 = \\log_3(3^4) = 4$;\n"
            "- $\\log_2(1/8) = \\log_2(2^{-3}) = -3$;\n"
            "- $\\log_5 1 = 0$.\n"
            "Portanto: $4 - (-3) + 0 = 4 + 3 = 7$.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nval = round(math.log(81, 3) - math.log(1/8, 2) + math.log(1, 5))\nCORRECT_LABEL = 'E'\nRESULT = val",
        "7",
        options=[("A", "$1$"), ("B", "$3$"), ("C", "$5$"), ("D", "$6$"), ("E", "$7$")],
        correct_option="E",
    )

    # 13 — 2002 1ª Fase Geral Q12 — N1 — ME — probabilidade-estatistica — medio (Key A)
    add_item(
        13,
        "obm:2002:1ª Fase:Geral:Q12",
        "probabilidade-estatistica",
        "Nível 1",
        "multipla_escolha",
        "medio",
        "meta_media_aritmetica_cinco_provas",
        "Cálculo da nota necessária na 5ª avaliação para elevar a média de 7,5 (em 4 provas) para 8,0",
        "Soma atual = 4·7,5 = 30; soma alvo = 5·8,0 = 40 => nota necessária = 40 - 30 = 10,0.",
        "Média aritmética 7,5 nas quatro primeiras avaliações e meta de média 8,0 após a quinta.",
        "Nota mínima necessária na quinta avaliação.",
        "Trabalhar diretamente com a soma total de pontos em vez de médias isoladas.",
        "Nota alvo para elevar a média aritmética",
        "Após realizar $4$ provas de matemática, Helena acumula média aritmética igual a $7{,}5$. Que nota ela precisa alcançar na $5^\\text{a}$ prova para que sua média final das cinco provas passe a ser exatamente $8{,}0$?",
        "Multiplique cada média pelo número de provas correspondente para comparar a soma atual ($4 \\times 7{,}5$) com a soma desejada ($5 \\times 8{,}0$).",
        (
            "Nas $4$ primeiras provas, Helena somou $4 \\times 7{,}5 = 30$ pontos. "
            "Para atingir média $8{,}0$ em $5$ provas, precisa somar $5 \\times 8{,}0 = 40$ pontos. "
            "Logo, a nota necessária na $5^\\text{a}$ prova é $40 - 30 = 10{,}0$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = int(5*8.0 - 4*7.5)",
        "10",
        options=[("A", "$10{,}0$"), ("B", "$9{,}5$"), ("C", "$9{,}0$"), ("D", "$8{,}5$"), ("E", "$8{,}0$")],
        correct_option="A",
    )

    # 14 — 2002 1ª Fase Geral Q13 — N2 — ME — algebra — medio (Key B)
    add_item(
        14,
        "obm:2002:1ª Fase:Geral:Q13",
        "algebra",
        "Nível 2",
        "multipla_escolha",
        "medio",
        "soma_raizes_equacao_modular_simples",
        "Soma das raízes reais da equação modular |x - 3| = 7 explorando simetria em torno de x = 3",
        "x - 3 = ±7 => x ∈ {10, -4} => soma = 10 + (-4) = 6 (dobro do centro de simetria 3).",
        "Equação modular |x - 3| = 7 em R.",
        "Soma de todas as soluções reais.",
        "Observar simetria geométrica na reta real em torno do ponto 3.",
        "Soma das soluções de equação modular",
        "Na reta real, os pontos $x$ cuja distância até o ponto $3$ equivale exatamente a $7$ unidades obedecem à igualdade $|x - 3| = 7$. Adicionando as duas abscissas que satisfazem essa condição, obtém-se:",
        "A equação $|x - 3| = 7$ equivale a $x - 3 = 7$ ou $x - 3 = -7$.",
        (
            "Resolvendo os dois casos:\n"
            "- $x - 3 = 7 \\implies x = 10$;\n"
            "- $x - 3 = -7 \\implies x = -4$.\n"
            "A soma das duas soluções vale $10 + (-4) = 6$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (3 + 7) + (3 - 7)",
        "6",
        options=[("A", "$3$"), ("B", "$6$"), ("C", "$7$"), ("D", "$10$"), ("E", "$14$")],
        correct_option="B",
    )

    # 15 — 2002 1ª Fase Geral Q14 — N3 — ME — teoria-dos-numeros — medio (Key C)
    add_item(
        15,
        "obm:2002:1ª Fase:Geral:Q14",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "medio",
        "resto_potencia_2_modulo_7",
        "Cálculo do resto de 2²⁵ módulo 7 usando o ciclo curto 2³ = 8 ≡ 1 (mod 7)",
        "2³ ≡ 1 (mod 7) e 25 = 3·8 + 1 => 2²⁵ ≡ 2¹ = 2 (mod 7).",
        "Potência 2²⁵ analisada módulo 7.",
        "Resto na divisão euclidiana por 7.",
        "Reduzir o expoente 25 módulo a ordem 3 de 2 em Z/7Z.",
        "Resto de $2^{25}$ módulo 7",
        "Explorando o ciclo curto das potências de base $2$ na aritmética módulo $7$ (já que $2^3 = 8 \\equiv 1 \\pmod 7$), o resíduo euclidiano de $2^{25}$ módulo $7$ vale:",
        "Escreva $25 = 3 \\times 8 + 1$ e substitua $2^3 \\equiv 1 \\pmod 7$ em $2^{25} = (2^3)^8 \\cdot 2$.",
        (
            "Como $2^3 = 8 \\equiv 1 \\pmod 7$ e $25 = 3 \\cdot 8 + 1$, temos:\n"
            "$$2^{25} = (2^3)^8 \\cdot 2^1 \\equiv 1^8 \\cdot 2 = 2 \\pmod 7.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = pow(2, 25, 7)",
        "2",
        options=[("A", "$0$"), ("B", "$1$"), ("C", "$2$"), ("D", "$4$"), ("E", "$6$")],
        correct_option="C",
    )

    # 16 — 2002 1ª Fase Geral Q15 — N1 — ME — geometria — dificil (Key D)
    add_item(
        16,
        "obm:2002:1ª Fase:Geral:Q15",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "escala_quadratica_area_disco_percentual",
        "Aumento percentual na área de um disco circular quando seu raio sofre acréscimo de 20%",
        "R' = 1,2 R => A' = π(1,2 R)² = 1,44 πR² => aumento de 44%.",
        "Disco circular cujo raio é ampliado em 20%.",
        "Percentual de aumento da área do disco.",
        "Combater a intuição linear equivocada de que a área também cresceria 20% ou 40%.",
        "Acréscimo percentual na área de um disco",
        "Se o raio de um disco circular for aumentado em $20\\%$, em quantos por cento aumentará a área desse disco?",
        "O novo raio vale $1{,}2 R$; eleve o fator de escala $1{,}2$ ao quadrado para descobrir o fator multiplicativo da área.",
        (
            "Sendo $R$ o raio inicial, a área original é $A = \\pi R^2$. Com o novo raio $R' = 1{,}2 R$, "
            "a nova área passa a ser:\n"
            "$$A' = \\pi (1{,}2 R)^2 = 1{,}44\\,\\pi R^2 = 1{,}44\\,A,$$\n"
            "o que corresponde a um aumento de $44\\%$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = round((1.2**2 - 1) * 100)",
        "44",
        options=[("A", "$20\\%$"), ("B", "$24\\%$"), ("C", "$40\\%$"), ("D", "$44\\%$"), ("E", "$48\\%$")],
        correct_option="D",
    )

    # 17 — 2002 1ª Fase Geral Q16 — N2 — ME — geometria — dificil (Key E, SVG)
    add_item(
        17,
        "obm:2002:1ª Fase:Geral:Q16",
        "geometria",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "circulos_mutuamente_tangentes_area_centros",
        "Área do triângulo formado pelos centros de três circunferências mutuamente tangentes de raios 2, 4 e 6 cm",
        "Lados do triângulo O1O2O3 são 2+4=6, 2+6=8 e 4+6=10 => triângulo retângulo 6-8-10 => área = 6·8/2 = 24 cm².",
        "Três circunferências mutuamente tangentes exteriormente com raios 2 cm, 4 cm e 6 cm.",
        "Área do triângulo cujos vértices são os centros O1, O2 e O3.",
        "Reconhecer a terna pitagórica 6-8-10 formada pelas somas dos pares de raios.",
        "Triângulo dos centros de três círculos tangentes",
        (
            "O diagrama ilustra três engrenagens circulares encostadas externamente aos pares, com raios "
            "$r_1 = 2\\,\\text{cm}$, $r_2 = 4\\,\\text{cm}$ e $r_3 = 6\\,\\text{cm}$. Unindo seus eixos "
            "$O_1$, $O_2$ e $O_3$, obtém-se um triângulo cuja superfície interna vale:"
        ),
        "A distância entre os centros de duas circunferências tangentes exteriormente é a soma de seus raios; verifique se os três lados encontrados satisfazem Pitágoras.",
        (
            "As distâncias entre os centros são as somas dos raios aos pares:\n"
            "- $O_1 O_2 = 2 + 4 = 6\\,\\text{cm}$;\n"
            "- $O_1 O_3 = 2 + 6 = 8\\,\\text{cm}$;\n"
            "- $O_2 O_3 = 4 + 6 = 10\\,\\text{cm}$.\n"
            "Como $6^2 + 8^2 = 36 + 64 = 100 = 10^2$, o triângulo $O_1 O_2 O_3$ é retângulo em $O_1$, "
            "e sua área vale $\\dfrac{6 \\times 8}{2} = 24\\,\\text{cm}^2$.\n\n"
            "**Alternativa correta:** E."
        ),
        "a, b, c = 2+4, 2+6, 4+6\nassert a*a + b*b == c*c\nCORRECT_LABEL = 'E'\nRESULT = a * b // 2",
        "24",
        options=[
            ("A", "$12\\,\\text{cm}^2$"),
            ("B", "$16\\,\\text{cm}^2$"),
            ("C", "$18\\,\\text{cm}^2$"),
            ("D", "$20\\,\\text{cm}^2$"),
            ("E", "$24\\,\\text{cm}^2$"),
        ],
        correct_option="E",
        figure=QuestionFigure(
            url=fig_17,
            alt="Três circunferências mutuamente tangentes de raios 2, 4 e 6 cm com triângulo de centros O1O2O3",
            caption="Circunferências mutuamente tangentes (raios 2, 4 e 6 cm) e triângulo dos centros.",
        ),
        figure_archetype="tres_circulos_tangentes_centros",
    )

    # 18 — 2002 1ª Fase Geral Q17 — N3 — ME — geometria — dificil (Key A)
    add_item(
        18,
        "obm:2002:1ª Fase:Geral:Q17",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "circunferencias_ortogonais_distancia_centros",
        "Distância entre os centros de duas circunferências ortogonais de raios 5 cm e 12 cm",
        "Ortogonalidade significa raios perpendiculares no ponto de interseção => d = sqrt(5² + 12²) = 13 cm.",
        "Duas circunferências secantes de raios 5 cm e 12 cm cujas tangentes no ponto comum são perpendiculares.",
        "Distância entre os dois centros.",
        "Traduzir ortogonalidade de curvas circulares diretamente para triângulo retângulo 5-12-13.",
        "Distância entre centros de circunferências ortogonais",
        (
            "Dois discos planos de raios $5\\,\\text{cm}$ e $12\\,\\text{cm}$ têm fronteiras que se interceptam "
            "ortogonalmente em $P$, de modo que os segmentos radiais $O_1 P$ e $O_2 P$ formam ângulo de $90^\\circ$. "
            "Nesse arranjo, o afastamento $O_1 O_2$ entre seus centros equivale a:"
        ),
        "Como $O_1 P \\perp O_2 P$, o triângulo $O_1 P O_2$ é retângulo em $P$ com catetos $5\\,\\text{cm}$ e $12\\,\\text{cm}$.",
        (
            "No triângulo retângulo $O_1 P O_2$ (reto em $P$), os catetos são os raios $O_1 P = 5\\,\\text{cm}$ "
            "e $O_2 P = 12\\,\\text{cm}$. Pelo Teorema de Pitágoras:\n"
            "$$O_1 O_2 = \\sqrt{5^2 + 12^2} = \\sqrt{25 + 144} = \\sqrt{169} = 13\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "import math\nCORRECT_LABEL = 'A'\nRESULT = math.isqrt(5**2 + 12**2)",
        "13",
        options=[
            ("A", "$13\\,\\text{cm}$"),
            ("B", "$15\\,\\text{cm}$"),
            ("C", "$17\\,\\text{cm}$"),
            ("D", "$11\\,\\text{cm}$"),
            ("E", "$14\\,\\text{cm}$"),
        ],
        correct_option="A",
    )

    # 19 — 2002 1ª Fase Geral Q18 — N1 — ME — logica — dificil (Key B)
    add_item(
        19,
        "obm:2002:1ª Fase:Geral:Q18",
        "logica",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "torneio_eliminatorio_invariante_32_equipes",
        "Contagem total de jogos em um torneio eliminatório simples (mata-mata) com 32 equipes por invariante de eliminação",
        "Cada partida elimina exatamente 1 equipe; para restar 1 campeã dentre 32, devem ser eliminadas 31 equipes => 31 jogos.",
        "Campeonato de eliminação direta com 32 equipes (sem empates) até definir uma única campeã.",
        "Número total de partidas disputadas em todo o campeonato.",
        "Usar argumento de bijeção (1 jogo ↔ 1 eliminada) em vez de somar potências de 2.",
        "Total de partidas em torneio eliminatório de 32 equipes",
        "Um campeonato escolar de badminton reúne $32$ competidores no formato de eliminação direta: em cada partida, quem perde é imediatamente eliminado e quem vence avança, sem empates, até restar uma única campeã. Quantas partidas serão disputadas ao todo nesse campeonato?",
        "Em vez de contar rodada por rodada, pense em quantas participantes precisam ser eliminadas para que reste exatamente $1$ campeã — lembrando que cada partida elimina exatamente $1$ participante.",
        (
            "Como cada partida elimina exatamente $1$ participante e, ao final, restará apenas $1$ campeã "
            "entre as $32$ inscritas, exatamente $32 - 1 = 31$ participantes devem ser eliminadas. "
            "Logo, ocorrem exatamente $31$ partidas (conferindo por rodadas: $16 + 8 + 4 + 2 + 1 = 31$).\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 32 - 1",
        "31",
        options=[
            ("A", "$30$"),
            ("B", "$31$"),
            ("C", "$32$"),
            ("D", "$16$"),
            ("E", "$63$"),
        ],
        correct_option="B",
    )

    # 20 — 2002 1ª Fase Geral Q19 — N2 — ME — teoria-dos-numeros — dificil (Key C)
    add_item(
        20,
        "obm:2002:1ª Fase:Geral:Q19",
        "teoria-dos-numeros",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "divisibilidade_racional_n_mais_24_sobre_n",
        "Contagem de inteiros positivos n para os quais (n + 24)/n resulta em um número inteiro",
        "(n + 24)/n = 1 + 24/n é inteiro <=> n | 24; 24 = 2³·3 => d(24) = 4·2 = 8 valores.",
        "Expressão racional (n + 24) / n com n inteiro positivo.",
        "Quantidade de valores de n > 0 que tornam o quociente inteiro.",
        "Separar a parte inteira 1 + 24/n para reduzir à contagem de divisores de 24.",
        "Valores positivos de $n$ com $\\dfrac{n + 24}{n}$ inteiro",
        "Ao simplificar a expressão fracionária $f(n) = \\dfrac{n + 24}{n}$ para valores naturais positivos de $n$, quantas escolhas distintas de $n$ produzem um resultado inteiro exato?",
        "Divida termo a termo: $\\dfrac{n + 24}{n} = 1 + \\dfrac{24}{n}$, e conte quantos divisores positivos $24$ possui.",
        (
            "Separando o numerador, $\\dfrac{n + 24}{n} = 1 + \\dfrac{24}{n}$, que é inteiro se, e somente se, "
            "$n$ divide $24$. Como $24 = 2^3 \\cdot 3^1$, o total de divisores positivos de $24$ é "
            "$(3 + 1)(1 + 1) = 8$ (a saber: $1, 2, 3, 4, 6, 8, 12, 24$).\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = sum(1 for n in range(1, 25) if (n + 24) % n == 0)",
        "8",
        options=[("A", "$4$"), ("B", "$6$"), ("C", "$8$"), ("D", "$10$"), ("E", "$12$")],
        correct_option="C",
    )

    # 21 — 2002 1ª Fase Geral Q20 — N3 — ME — geometria — dificil (Key D)
    add_item(
        21,
        "obm:2002:1ª Fase:Geral:Q20",
        "geometria",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "razao_volumes_cone_esfera_mesmo_raio",
        "Razão entre o volume de um cone reto de raio R e altura 2R e o volume de uma esfera de raio R",
        "V_cone = (1/3)πR²(2R) = (2/3)πR³; V_esfera = (4/3)πR³ => V_cone / V_esfera = 1/2.",
        "Cone circular reto (raio da base R, altura 2R) e esfera (raio R).",
        "Razão V_cone / V_esfera.",
        "Comparar diretamente os volumes espaciais em função de πR³.",
        "Comparação volumétrica entre cone e esfera",
        "Um cálice cônico circular reto tem abertura de raio $R$ e profundidade igual a $2R$, enquanto uma esfera sólida possui o mesmo raio $R$. Comparando suas capacidades volumétricas, o quociente $V_{\\text{cálice}} / V_{\\text{esfera}}$ vale:",
        "Escreva $V_{\\text{cone}} = \\dfrac{1}{3}\\pi R^2 (2R)$ e divida por $V_{\\text{esfera}} = \\dfrac{4}{3}\\pi R^3$.",
        (
            "Os dois volumes valem:\n"
            "$$V_{\\text{cone}} = \\frac{1}{3}\\pi R^2 (2R) = \\frac{2}{3}\\pi R^3, \\qquad V_{\\text{esfera}} = \\frac{4}{3}\\pi R^3.$$\n"
            "Dividindo o primeiro pelo segundo: $\\dfrac{2/3}{4/3} = \\dfrac{1}{2}$.\n\n"
            "**Alternativa correta:** D."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'D'\nRESULT = Fraction(2, 3) / Fraction(4, 3)",
        "1/2",
        options=[
            ("A", "$\\dfrac{1}{4}$"),
            ("B", "$\\dfrac{1}{3}$"),
            ("C", "$\\dfrac{2}{3}$"),
            ("D", "$\\dfrac{1}{2}$"),
            ("E", "$\\dfrac{3}{4}$"),
        ],
        correct_option="D",
    )

    # 22 — 2002 2ª Fase Geral Q01 — N1 — dissertativa — teoria-dos-numeros — medio
    add_item(
        22,
        "obm:2002:2ª Fase:Geral:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "medio",
        "restos_quadrados_modulo_4_potencia_10",
        "Prova de que 10^{2026} + 3 nunca é quadrado perfeito usando restos de quadrados módulo 4",
        "Todo quadrado deixa resto 0 ou 1 na divisão por 4; como 4 | 10^{2026}, 10^{2026} + 3 ≡ 3 (mod 4), impossível ser quadrado.",
        "Inteiro gigante N = 10^{2026} + 3.",
        "Classificação dos restos de m² módulo 4 e prova de que N e N + 4 não são quadrados perfeitos.",
        "Usar obstrução aritmética simples módulo 4 em vez de extrair raízes.",
        "Obstrução módulo 4 em $10^{2026} + 3$",
        (
            "a) Demonstre que qualquer quadrado perfeito $m^2$ satisfaz $m^2 \\equiv 0$ ou $m^2 \\equiv 1 \\pmod 4$.\n"
            "b) A partir dessa propriedade modular, deduza que nem $10^{2026} + 3$ nem $10^{2026} + 7$ podem ser "
            "quadrados perfeitos."
        ),
        "Separe os inteiros em pares ($m = 2q$) e ímpares ($m = 2q + 1$) e eleve ao quadrado; depois observe que $10^{2026} = 100 \\cdot 10^{2024}$ é múltiplo de $4$.",
        (
            "**a)** Se $m = 2q$ é par, então $m^2 = 4q^2 \\equiv 0 \\pmod 4$. "
            "Se $m = 2q + 1$ é ímpar, então $m^2 = 4q^2 + 4q + 1 = 4(q^2 + q) + 1 \\equiv 1 \\pmod 4$. "
            "Assim, nenhum quadrado perfeito deixa resto $2$ ou $3$ na divisão por $4$.\n\n"
            "**b)** Como $10^2 = 100 = 4 \\times 25$, temos $4 \\mid 10^{2026}$. Portanto:\n"
            "- $10^{2026} + 3 \\equiv 0 + 3 = 3 \\pmod 4$;\n"
            "- $10^{2026} + 7 \\equiv 0 + 7 \\equiv 3 \\pmod 4$.\n"
            "Como ambos deixam resto $3$ módulo $4$, nenhum dos dois pode ser quadrado perfeito.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "sq_mod4 = {(m*m) % 4 for m in range(4)}\nRESULT = (sorted(sq_mod4), (10**6 + 3) % 4 in sq_mod4, (10**6 + 7) % 4 in sq_mod4)",
        "([0, 1], False, False)",
    )

    # 23 — 2002 2ª Fase Geral Q02 — N2 — dissertativa — geometria — medio
    add_item(
        23,
        "obm:2002:2ª Fase:Geral:Q02",
        "geometria",
        "Nível 2",
        "dissertativa",
        "medio",
        "triangulo_medial_base_media_semelhanca",
        "Perímetro e área do triângulo medial MNK formado pelos pontos médios de um triângulo de lados 10, 14 e 16",
        "Pelo Teorema da Base Média, os lados de MNK valem 5, 7 e 8 (razão 1/2) => perímetro = 20 e área = (1/4)[PQR] = 10√3.",
        "Triângulo PQR com lados 10 cm, 14 cm e 16 cm e triângulo medial MNK.",
        "Justificativa das razões de perímetro (1/2) e área (1/4), mais perímetro e área exatos de MNK.",
        "Conectar Teorema da Base Média à razão quadrática de áreas em figuras semelhantes.",
        "Triângulo medial: base média, perímetro e área",
        (
            "Em um triângulo $PQR$ de lados $10\\,\\text{cm}$, $14\\,\\text{cm}$ e $16\\,\\text{cm}$, "
            "ligam-se os pontos médios $M$, $N$ e $K$ dos três lados, formando o triângulo medial $MNK$.\n\n"
            "a) Aplicando o Teorema da Base Média, determine os comprimentos dos lados e o perímetro de $\\triangle MNK$.\n"
            "b) Calculando a área de $\\triangle PQR$ pela fórmula de Herão (ou diretamente sobre os lados "
            "de $\\triangle MNK$), obtenha a área exata de $\\triangle MNK$ e confirme a razão $1:4$ entre as áreas."
        ),
        "Cada lado de $\\triangle MNK$ liga dois pontos médios, logo mede metade do lado oposto de $\\triangle PQR$ ($5, 7$ e $8\\,\\text{cm}$); a razão de semelhança $1/2$ eleva-se ao quadrado para áreas.",
        (
            "**a)** Pelo Teorema da Base Média, cada segmento unindo dois pontos médios é paralelo e "
            "igual à metade do terceiro lado. Assim, os lados de $\\triangle MNK$ medem $5\\,\\text{cm}$, "
            "$7\\,\\text{cm}$ e $8\\,\\text{cm}$, com perímetro $5 + 7 + 8 = 20\\,\\text{cm}$ (metade de $40\\,\\text{cm}$).\n\n"
            "**b)** Em $\\triangle PQR$, o semiperímetro é $s = 20\\,\\text{cm}$, dando pela fórmula de Herão:\n"
            "$$[PQR] = \\sqrt{20 \\cdot 10 \\cdot 6 \\cdot 4} = \\sqrt{4800} = 40\\sqrt{3}\\,\\text{cm}^2.$$\n"
            "Como $\\triangle MNK \\sim \\triangle PQR$ na razão $\\dfrac{1}{2}$, suas áreas obedecem à razão "
            "$\\left(\\dfrac{1}{2}\\right)^2 = \\dfrac{1}{4}$, resultando $[MNK] = \\dfrac{40\\sqrt{3}}{4} = 10\\sqrt{3}\\,\\text{cm}^2$ "
            "(confirmado por Herão em $5, 7, 8$: $\\sqrt{10 \\cdot 5 \\cdot 3 \\cdot 2} = \\sqrt{300} = 10\\sqrt{3}$).\n\n"
            "**Resposta:** a) Lados $5, 7, 8\\,\\text{cm}$ e perímetro $20\\,\\text{cm}$; b) $[MNK] = 10\\sqrt{3}\\,\\text{cm}^2$."
        ),
        "import sympy as sp\na_pqr = sp.sqrt(20*10*6*4)\na_mnk = sp.sqrt(10*5*3*2)\nassert sp.simplify(a_pqr / a_mnk) == 4\nRESULT = (5+7+8, str(a_mnk))",
        "(20, '10*sqrt(3)')",
    )

    # 24 — 2002 2ª Fase Geral Q03 — N3 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        24,
        "obm:2002:2ª Fase:Geral:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "dissertativa",
        "dificil",
        "fatoracao_5_elevado_12_menos_1",
        "Prova de divisibilidade de 5¹² - 1 por 403 (= 13 · 31) via fatorações distintas de x^k - 1",
        "5¹² - 1 = (5³)⁴ - 1 múltiplo de 5³ - 1 = 124 = 4·31; e (5⁴)³ - 1 múltiplo de 5⁴ - 1 = 624 = 48·13 => como mdc(13,31)=1, 403 | (5¹² - 1).",
        "Inteiro 5¹² - 1 e divisor composto 403 = 13 × 31.",
        "Demonstração sem expandir 5¹² de que tanto 31 quanto 13 dividem 5¹² - 1, concluindo divisibilidade por 403.",
        "Explorar duas formas diferentes de agrupar o expoente 12 (3×4 e 4×3) na identidade a^k - 1.",
        "Divisibilidade de $5^{12} - 1$ por $403$ via agrupamento de expoentes",
        (
            "Sem calcular o valor decimal de $5^{12}$:\n\n"
            "a) Escrevendo $5^{12} - 1 = (5^3)^4 - 1$, mostre que $5^3 - 1 = 124$ divide $5^{12} - 1$ e conclua que $31 \\mid (5^{12} - 1)$.\n"
            "b) Escrevendo $5^{12} - 1 = (5^4)^3 - 1$, mostre que $13 \\mid (5^{12} - 1)$ e conclua que $403 \\mid (5^{12} - 1)$."
        ),
        "Use que $(x - 1)$ divide $(x^m - 1)$ para qualquer natural $m \\ge 1$, e note que $124 = 4 \\cdot 31$, $624 = 48 \\cdot 13$ e $13 \\cdot 31 = 403$.",
        (
            "**a)** Como $(x - 1)$ sempre divide $(x^m - 1)$, tomando $x = 5^3 = 125$ e $m = 4$:\n"
            "$$(5^3 - 1) \\mid \\bigl((5^3)^4 - 1\\bigr) \\implies 124 \\mid (5^{12} - 1).$$\n"
            "Como $124 = 4 \\times 31$, segue imediatamente que $31 \\mid (5^{12} - 1)$.\n\n"
            "**b)** Tomando agora $x = 5^4 = 625$ e $m = 3$:\n"
            "$$(5^4 - 1) \\mid \\bigl((5^4)^3 - 1\\bigr) \\implies 624 \\mid (5^{12} - 1).$$\n"
            "Como $624 = 48 \\times 13$, segue que $13 \\mid (5^{12} - 1)$. Sendo $13$ e $31$ primos distintos "
            "($\\operatorname{mdc}(13, 31) = 1$), seu produto $13 \\times 31 = 403$ também divide $5^{12} - 1$.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "N = 5**12 - 1\nRESULT = (N % 31 == 0, N % 13 == 0, N % 403 == 0)",
        "(True, True, True)",
    )

    # 25 — 2002 2ª Fase Geral Q04 — N1 — dissertativa — probabilidade-estatistica — dificil
    add_item(
        25,
        "obm:2002:2ª Fase:Geral:Q04",
        "probabilidade-estatistica",
        "Nível 1",
        "dissertativa",
        "dificil",
        "espaco_amostral_moeda_e_dado_uniao",
        "Probabilidade conjunta e probabilidade da união no lançamento simultâneo de uma moeda honesta e um dado cúbico",
        "Espaço de 12 resultados equiprováveis: P(cara ∩ primo) = (1/2)·(3/6) = 1/4; P(coroa ∪ >4) = 1/2 + 2/6 - 1/6 = 2/3.",
        "Lançamento simultâneo e independente de uma moeda honesta (cara/coroa) e um dado comum de 6 faces (1 a 6).",
        "Probabilidade de sair cara e número primo, e probabilidade de sair coroa ou número maior que 4.",
        "Contrastando regra do produto (interseção independente) com inclusão-exclusão probabilística (união).",
        "Probabilidade de interseção e união com moeda e dado",
        (
            "Lançam-se simultaneamente uma moeda honesta (faces *cara* e *coroa*) e um dado cúbico "
            "honesto com pontuações de $1$ a $6$.\n\n"
            "a) Encontre a chance de ocorrer **cara** na moeda **e** um número **primo** no dado.\n"
            "b) Aplicando a regra da união $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$, obtenha a chance "
            "de ocorrer **coroa** na moeda **ou** pontuação **acima de $4$** no dado."
        ),
        "Os números primos entre $1$ e $6$ são $2, 3$ e $5$ (metade das faces), e os maiores que $4$ são $5$ e $6$; lembre-se de descontar a interseção (coroa e $> 4$) no item (b).",
        (
            "**a)** O espaço amostral possui $2 \\times 6 = 12$ pares equiprováveis. Os números primos em "
            "$\\{1, 2, 3, 4, 5, 6\\}$ são $\\{2, 3, 5\\}$ ($3$ faces). Por independência:\n"
            "$$P(\\text{cara e primo}) = \\frac{1}{2} \\cdot \\frac{3}{6} = \\frac{1}{4}.$$\n\n"
            "**b)** Sejam $A = \\{\\text{coroa}\\}$ ($P(A) = \\frac{1}{2}$) e $B = \\{\\text{dado} > 4\\} = \\{5, 6\\}$ "
            "($P(B) = \\frac{2}{6} = \\frac{1}{3}$). Como $A$ e $B$ são independentes, "
            "$P(A \\cap B) = \\frac{1}{2} \\cdot \\frac{1}{3} = \\frac{1}{6}$. Logo:\n"
            "$$P(A \\cup B) = \\frac{1}{2} + \\frac{1}{3} - \\frac{1}{6} = \\frac{3 + 2 - 1}{6} = \\frac{4}{6} = \\frac{2}{3}.$$\n\n"
            "**Resposta:** a) $\\dfrac{1}{4}$; b) $\\dfrac{2}{3}$."
        ),
        "from fractions import Fraction\nspace = [(c, d) for c in ('K', 'C') for d in range(1, 7)]\np_a = Fraction(sum(1 for c, d in space if c == 'K' and d in (2, 3, 5)), len(space))\np_b = Fraction(sum(1 for c, d in space if c == 'C' or d > 4), len(space))\nRESULT = (p_a, p_b)",
        "(Fraction(1, 4), Fraction(2, 3))",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (6 dissertativas + 19 objetivas).")


if __name__ == "__main__":
    main()
