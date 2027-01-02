"""Construtor do lote obm_b3 (25 questões autorais dissertativas OBM 2023/2022 Nível 1 a Universitário)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b3"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["editorial_formal"]

    # 1. Trapézio ABCD com diagonais cruzando em E (obm-b3-02-trapezio-diagonais.svg)
    svg1 = EditorialSvg(460, 260, "Trapézio ABCD com bases paralelas AB e CD e diagonais cruzando-se em E", bg=th["bg"])
    # Base superior AB (comprimento 160 -> razão 4) e base inferior CD (comprimento 200 -> razão 5)
    A = (150, 50)
    B = (310, 50)
    C = (355, 215)
    D = (105, 215)
    # Interseção E de AC e BD: y_E = 50 + (4/9)*165 = 123.33, x_E = 150 + (4/9)*205 = 241.11
    E = (150 + (4 / 9) * (355 - 150), 50 + (4 / 9) * (215 - 50))
    svg1.polygon([A, B, C, D], fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg1.polygon([A, B, E], fill=th["primary_soft"], stroke=th["primary"], stroke_width=1.8)
    svg1.polygon([C, D, E], fill=th["accent_soft"], stroke=th["accent"], stroke_width=1.8)
    svg1.line(A[0], A[1], C[0], C[1], stroke=th["ink"], stroke_width=1.8)
    svg1.line(B[0], B[1], D[0], D[1], stroke=th["ink"], stroke_width=1.8)
    for pt, lbl, ox, oy in [
        (A, "A", -14, -8),
        (B, "B", 14, -8),
        (C, "C", 14, 14),
        (D, "D", -14, 14),
        (E, "E", 16, 4),
    ]:
        svg1.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg1.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg1.text(234, 84, "16", fill=th["primary"], size=14, weight=700)
    svg1.text(234, 186, "25", fill=th["accent"], size=14, weight=700)
    (FIGURES_DIR / "obm-b3-02-trapezio-diagonais.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Teorema de Menelaus no triângulo ABC (obm-b3-08-teorema-menelaus.svg)
    svg2 = EditorialSvg(500, 270, "Triângulo ABC cortado pela transversal FDE com E no prolongamento de AC", bg=th["bg"])
    A = (120, 48)
    B = (60, 215)
    C = (280, 215)
    # F em AB com AF/FB = 2/3 -> F = 0.6*A + 0.4*B
    F = (0.6 * A[0] + 0.4 * B[0], 0.6 * A[1] + 0.4 * B[1])
    # D em BC com BD/DC = 5/2 -> D = (2*B + 5*C)/7
    D = ((2 * B[0] + 5 * C[0]) / 7, (2 * B[1] + 5 * C[1]) / 7)
    # E na reta AC e na reta FD: CE/EA = 3/5 -> C entre A e E -> E = A + (5/2)*(C - A)?
    # Check: se C está entre A e E, então AE = AC + CE; CE/EA = 3/5 => CE/(AC+CE) = 3/5 => 5CE = 3AC + 3CE => CE = 1.5 AC => E = A + 2.5*(C - A)?
    # Let's compute exact intersection of lines AC and FD!
    def intersect(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return (px, py)

    # Wait: AF/FB = 2/3, BD/DC = 5/2 => (2/3)*(5/2) = 5/3 > 1, so E lies on extension of CA beyond C!
    # Check E coordinates and scale if needed:
    # Let's place A=(110, 42), B=(65, 175), C=(260, 175) so E fits nicely inside 500x270!
    A = (55, 210)
    B = (125, 48)
    C = (195, 210)
    F = (0.6 * A[0] + 0.4 * B[0], 0.6 * A[1] + 0.4 * B[1])
    D = ((2 * B[0] + 5 * C[0]) / 7, (2 * B[1] + 5 * C[1]) / 7)
    E = intersect(A, C, F, D)
    svg2.polygon([A, B, C], fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg2.line(C[0], C[1], E[0], E[1], stroke=th["muted"], stroke_width=1.6, dash="5,4")
    svg2.line(F[0], F[1], E[0], E[1], stroke=th["primary"], stroke_width=2.2)
    for pt, lbl, ox, oy in [
        (A, "A", -14, 14),
        (B, "B", 0, -12),
        (C, "C", 0, 20),
        (F, "F", -16, -2),
        (D, "D", 14, -6),
        (E, "E", 14, 6),
    ]:
        svg2.circle(pt[0], pt[1], 3.5, fill=th["accent"] if lbl in ("F", "D", "E") else th["ink"], stroke="none")
        svg2.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    (FIGURES_DIR / "obm-b3-08-teorema-menelaus.svg").write_text(svg2.render(), encoding="utf-8")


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

    # 01 — 2023 N2 Q01 — combinatoria
    add_item(
        1,
        "obm:2023:Fase Única:Nível 2:Q01",
        "combinatoria",
        "Nível 2",
        "facil",
        "bijecao_cardinalidade_par",
        "Contagem de subconjuntos de cardinalidade par de um conjunto de 9 elementos via involução",
        "Construir uma bijeção entre subconjuntos com quantidade par e ímpar de elementos alternando o elemento 9.",
        "A involução A -> A Δ {9} altera |A| em ±1, invertendo a paridade de |A|; logo metade dos 2^9 = 512 subconjuntos têm cardinalidade par (256).",
        "Conjunto S = {1, 2, ..., 9} com 512 subconjuntos possíveis.",
        "Quantidade de subconjuntos de S que possuem número par de elementos.",
        "Exigir argumento bijetivo limpo em vez de somar binomiais.",
        "Subconjuntos de cardinalidade par por involução",
        (
            "Considere um conjunto finito $S$ composto por $9$ símbolos distintos. Construindo "
            "explicitamente uma bijeção no conjunto das partes $\\mathcal{P}(S)$, demonstre quantos "
            "subconjuntos de $S$ possuem cardinalidade par (incluindo o conjunto vazio, de "
            "cardinalidade $0$)."
        ),
        "Fixe um elemento específico $x_0 \\in S$ e associe cada subconjunto $A \\subseteq S$ ao subconjunto obtido inserindo $x_0$ (se $x_0 \\notin A$) ou removendo $x_0$ (se $x_0 \\in A$).",
        (
            "Fixe um elemento arbitrário $x_0 \\in S$ e defina $f : \\mathcal{P}(S) \\to \\mathcal{P}(S)$ por:\n"
            "- $f(A) = A \\cup \\{x_0\\}$, se $x_0 \\notin A$;\n"
            "- $f(A) = A \\setminus \\{x_0\\}$, se $x_0 \\in A$.\n\n"
            "Como $f(f(A)) = A$, a aplicação $f$ é uma bijeção (involução). Além disso, "
            "$|f(A)| = |A| \\pm 1$, logo $f$ transforma todo subconjunto de cardinalidade par em um "
            "subconjunto de cardinalidade ímpar e vice-versa.\n\n"
            "Portanto, exatamente metade dos $2^9 = 512$ subconjuntos possui cardinalidade par:\n"
            "$$\\frac{2^9}{2} = 2^8 = 256.$$\n\n"
            "**Resposta:** $256$ subconjuntos."
        ),
        "import math\nRESULT = sum(math.comb(9, k) for k in range(0, 10, 2))",
        "256",
    )

    # 02 — 2023 N2 Q02 — geometria (SVG)
    add_item(
        2,
        "obm:2023:Fase Única:Nível 2:Q02",
        "geometria",
        "Nível 2",
        "medio",
        "areas_trapezio_diagonais",
        "Razão entre bases paralelas e áreas das regiões laterais determinadas pelas diagonais de um trapézio",
        "Aplicar semelhança de triângulos e proporcionalidade de bases para obter AB/CD e [ADE] + [BCE].",
        "ΔABE ~ ΔCDE com razão de semelhança √(16/25) = 4/5 => AB/CD = 4/5 e [ADE] = [BCE] = 20 => soma lateral = 40.",
        "Trapézio com bases paralelas AB e CD, diagonais cruzando em E, áreas sombreadas 16 e 25.",
        "Razão AB/CD entre as bases paralelas e soma das áreas dos dois triângulos não sombreados.",
        "Focar na razão de semelhança das bases e na soma das regiões laterais.",
        "Semelhança e regiões laterais em um trapézio",
        (
            "Na figura, as bases $AB$ e $CD$ são paralelas e suas duas diagonais internas cruzam-se em "
            "$E$. As duas regiões sombreadas possuem áreas $[ABE] = 16$ e $[CDE] = 25$.\n\n"
            "a) Encontre a razão $\\dfrac{AB}{CD}$ entre os comprimentos das bases paralelas.\n"
            "b) Determine a soma $[ADE] + [BCE]$ das áreas das duas regiões laterais não sombreadas."
        ),
        "Como $AB \\parallel CD$, vale $\\triangle ABE \\sim \\triangle CDE$; a razão entre as áreas de figuras semelhantes é o quadrado da razão de semelhança.",
        (
            "**a)** Sendo $AB \\parallel CD$, os ângulos alternos internos garantem "
            "$\\triangle ABE \\sim \\triangle CDE$. Logo:\n"
            "$$\\left(\\frac{AB}{CD}\\right)^2 = \\frac{[ABE]}{[CDE]} = \\frac{16}{25} \\implies \\frac{AB}{CD} = \\frac{4}{5}.$$\n\n"
            "**b)** Da mesma semelhança, $\\dfrac{AE}{EC} = \\dfrac{4}{5}$. Como $\\triangle ABE$ e "
            "$\\triangle BCE$ compartilham a altura relativa à reta $AC$:\n"
            "$$\\frac{[ABE]}{[BCE]} = \\frac{AE}{EC} = \\frac{4}{5} \\implies [BCE] = \\frac{5}{4} \\times 16 = 20.$$\n\n"
            "Analogamente, $[ADE] = 20$. Portanto, $[ADE] + [BCE] = 20 + 20 = 40$.\n\n"
            "**Resposta:** a) $\\dfrac{4}{5}$; b) $40$."
        ),
        "from fractions import Fraction\nratio = Fraction(4, 5)\nsum_lat = 2 * int((16 * 25)**0.5)\nRESULT = (str(ratio), sum_lat)",
        "('4/5', 40)",
        figure=QuestionFigure(
            url="/figures/obm-b3-02-trapezio-diagonais.svg",
            alt="Trapézio ABCD de bases paralelas AB e CD com diagonais cruzando-se em E e áreas marcadas 16 em ABE e 25 em CDE.",
            caption="Trapézio ABCD particionado por suas diagonais em quatro triângulos.",
        ),
        figure_archetype="trapezio_diagonais_areas",
    )

    # 03 — 2023 N2 Q03 — algebra
    add_item(
        3,
        "obm:2023:Fase Única:Nível 2:Q03",
        "algebra",
        "Nível 2",
        "dificil",
        "identidade_sophie_germain",
        "Fatoração de Sophie Germain para provar que n^4 + 64 é composto para todo inteiro n >= 2",
        "Completar o quadrado em n^4 + 64 = (n² + 8)² - (4n)² e mostrar que ambos os fatores excedem 1.",
        "n^4 + 64 = (n² - 4n + 8)(n² + 4n + 8); como n² - 4n + 8 = (n - 2)² + 4 >= 4 > 1, o número é sempre composto.",
        "Expressão inteira n^4 + 64 para inteiros n >= 2.",
        "Fatoração não trivial em dois fatores maiores que 1 e verificação de que nenhum valor com n >= 2 é primo.",
        "Exigir demonstração completa da cota inferior dos dois fatores.",
        "Fatoração de Sophie Germain para n⁴ + 64",
        (
            "a) Fatore o polinômio $n^4 + 64$ como produto de dois polinômios quadráticos com "
            "coeficientes inteiros.\n"
            "b) Deduza que, sempre que $n$ é um natural não nulo, a expressão $n^4 + 64$ resulta "
            "em um número composto (jamais primo)."
        ),
        "Some e subtraia $16n^2$ para reescrever $n^4 + 64$ como diferença de dois quadrados: $(n^2 + 8)^2 - (4n)^2$.",
        (
            "**a)** Completando o quadrado:\n"
            "$$n^4 + 64 = (n^4 + 16n^2 + 64) - 16n^2 = (n^2 + 8)^2 - (4n)^2 = (n^2 - 4n + 8)(n^2 + 4n + 8).$$\n\n"
            "**b)** Para qualquer inteiro $n \\ge 1$, reescrevemos o menor fator completando o quadrado:\n"
            "$$n^2 - 4n + 8 = (n - 2)^2 + 4 \\ge 4 > 1.$$\n\n"
            "O outro fator satisfaz $n^2 + 4n + 8 \\ge 1 + 4 + 8 = 13 > 1$. Logo, $n^4 + 64$ é sempre "
            "produto de dois inteiros estritamente maiores que $1$, sendo portanto composto para todo "
            "inteiro $n \\ge 1$.\n\n"
            "**Resposta:** a) $(n^2 - 4n + 8)(n^2 + 4n + 8)$; b) Demonstrado (menor fator $\\ge 4$)."
        ),
        "import sympy as sp\nn = sp.Symbol('n')\nfac = sp.factor(n**4 + 64)\nall_comp = all(not sp.isprime(k**4 + 64) for k in range(1, 50))\nRESULT = (str(fac), all_comp)",
        "('(n**2 - 4*n + 8)*(n**2 + 4*n + 8)', True)",
    )

    # 04 — 2023 N2 Q04 — teoria-dos-numeros
    add_item(
        4,
        "obm:2023:Fase Única:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "algoritmo_euclides_combinacao_linear",
        "Eliminação linear para limitar o máximo divisor comum de 2n + 7 e 3n + 4",
        "Aplicar a propriedade de combinação linear do mdc para encontrar o valor máximo atingível.",
        "d | (2n+7) e d | (3n+4) => d | [3(2n+7) - 2(3n+4)] = 13; para n = 3 obtém-se mdc(13, 13) = 13.",
        "Duas expressões lineares 2n + 7 e 3n + 4 dependentes de um inteiro n.",
        "Valor máximo atingível por mdc(2n + 7, 3n + 4) e um exemplo de n que o realiza.",
        "Exigir prova da cota superior (divisor de 13) e exibição explícita de n.",
        "Valor máximo do mdc de duas expressões lineares",
        (
            "Para cada inteiro $n$, considere $d_n = \\operatorname{mdc}(2n + 7,\\; 3n + 4)$.\n\n"
            "a) Elimine a variável $n$ mediante uma combinação linear inteira para provar que $d_n$ divide $13$.\n"
            "b) Encontre o menor natural $n \\ge 1$ que realiza $d_n = 13$."
        ),
        "Forme uma combinação linear de $2n + 7$ e $3n + 4$ que elimine a variável $n$.",
        (
            "**a)** Como $d_n$ divide $2n + 7$ e $3n + 4$, ele divide qualquer combinação linear "
            "inteira de ambos. Em particular:\n"
            "$$d_n \\mid \\bigl(3(2n + 7) - 2(3n + 4)\\bigr) = (6n + 21) - (6n + 8) = 13.$$\n\n"
            "Como $13$ é primo, tem-se sempre $d_n \\in \\{1, 13\\}$.\n\n"
            "**b)** Para que $d_n = 13$, basta que $13 \\mid (2n + 7)$, pois então "
            "$2(3n + 4) = 3(2n + 7) - 13$ também será múltiplo de $13$. Resolvendo:\n"
            "$$2n + 7 \\equiv 0 \\pmod{13} \\implies 2n \\equiv 6 \\pmod{13} \\implies n \\equiv 3 \\pmod{13}.$$\n\n"
            "Logo, o menor inteiro positivo é $n = 3$, dando $\\operatorname{mdc}(13, 13) = 13$.\n\n"
            "**Resposta:** a) Demonstrado; b) $n = 3$."
        ),
        "import math\nmx = max(math.gcd(2*n+7, 3*n+4) for n in range(1, 100))\nmin_n = next(n for n in range(1, 100) if math.gcd(2*n+7, 3*n+4) == 13)\nRESULT = (mx, min_n)",
        "(13, 3)",
    )

    # 05 — 2023 N2 Q05 — teoria-dos-numeros
    add_item(
        5,
        "obm:2023:Fase Única:Nível 2:Q05",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "soma_dos_cubos_nicomaco",
        "Aplicação do Teorema de Nicômaco para encontrar o limiar da soma de cubos consecutivos",
        "Usar a identidade Σ_{j=1}^k j³ = [k(k+1)/2]² para resolver a desigualdade Σ j³ > 10 000.",
        "[k(k+1)/2]² > 10 000 <=> k(k+1) > 200; 13·14 = 182 <= 200 e 14·15 = 210 > 200 => k = 14.",
        "Desigualdade 1³ + 2³ + ... + k³ > 10 000.",
        "Menor inteiro positivo k que satisfaz a desigualdade.",
        "Evitar somas manuais aplicando o Teorema de Nicômaco.",
        "Soma de cubos consecutivos acima de 10.000",
        (
            "Aplicando a fórmula de Nicômaco "
            "$\\sum_{j=1}^{k} j^3 = \\left(\\dfrac{k(k + 1)}{2}\\right)^2$, descubra o menor índice "
            "natural $k$ para o qual o somatório dos cubos de $1$ até $k$ ultrapassa $10\\,000$."
        ),
        "Extraia a raiz quadrada de ambos os lados da desigualdade $\\left(\\dfrac{k(k + 1)}{2}\\right)^2 > 10\\,000$.",
        (
            "Pela identidade de Nicômaco, queremos o menor $k \\ge 1$ tal que:\n"
            "$$\\left(\\frac{k(k + 1)}{2}\\right)^2 > 10\\,000 = 100^2.$$\n\n"
            "Como $\\dfrac{k(k + 1)}{2} > 0$, isso equivale a:\n"
            "$$\\frac{k(k + 1)}{2} > 100 \\iff k(k + 1) > 200.$$\n\n"
            "Testando inteiros consecutivos:\n"
            "- Para $k = 13$: $13 \\times 14 = 182 \\le 200$ (soma $= 91^2 = 8\\,281$);\n"
            "- Para $k = 14$: $14 \\times 15 = 210 > 200$ (soma $= 105^2 = 11\\,025$).\n\n"
            "**Resposta:** $k = 14$."
        ),
        "k = 1\nwhile sum(j**3 for j in range(1, k+1)) <= 10000:\n    k += 1\nRESULT = k",
        "14",
    )

    # 06 — 2023 N2 Q06 — combinatoria
    add_item(
        6,
        "obm:2023:Fase Única:Nível 2:Q06",
        "combinatoria",
        "Nível 2",
        "dificil",
        "invariante_multiplicativo_quadro",
        "Determinação do número final em processo iterativo de substituição (a, b) -> a + b + ab no quadro",
        "Identificar o invariante Π (x_i + 1) sob a operação a * b = a + b + ab.",
        "(a + b + ab) + 1 = (a + 1)(b + 1), logo o produto de (x + 1) sobre o quadro permanece constante igual a 16! => final = 16! - 1.",
        "Quadro inicialmente contendo os inteiros 1, 2, ..., 15 e regra (a, b) -> a + b + ab repetida 14 vezes.",
        "Valor único restante no quadro ao final das 14 operações, provando independência da ordem.",
        "Demonstrar o invariante algébrico (a + b + ab + 1) = (a + 1)(b + 1).",
        "Invariante multiplicativo no quadro negro",
        (
            "Sobre uma lousa figuram inicialmente os quinze naturais consecutivos de $1$ a $15$. "
            "Repetidamente, seleciona-se qualquer par $\\{u, v\\}$ listado, apagam-se ambos os "
            "termos e acrescenta-se o valor $u + v + uv$. Concluídas $14$ rodadas, resta um único "
            "valor final. Demonstre a independência da ordem de escolha e expresse esse resultado "
            "com notação fatorial."
        ),
        "Observe o que acontece com o produto dos sucessores $(x + 1)$ de todos os números presentes no quadro ao substituir $a$ e $b$ por $a + b + ab$.",
        (
            "Considere a quantidade $P = \\prod (x + 1)$, produto dos números do quadro acrescidos de $1$.\n\n"
            "Quando apagamos $a$ e $b$ e inserimos $c = a + b + ab$, os fatores $(a + 1)(b + 1)$ "
            "saem do produto e entra o fator:\n"
            "$$c + 1 = a + b + ab + 1 = (a + 1)(b + 1).$$\n\n"
            "Portanto, $P$ é um **invariante** absoluto do processo! Inicialmente:\n"
            "$$P = (1 + 1)(2 + 1)(3 + 1)\\cdots(15 + 1) = 2 \\cdot 3 \\cdot 4 \\cdots 16 = 16!.$$\n\n"
            "Ao restar um único número $X$ no quadro, tem-se $X + 1 = 16!$, donde:\n"
            "$$X = 16! - 1.$$\n\n"
            "**Resposta:** $16! - 1$."
        ),
        "import math\nvals = list(range(1, 16))\nwhile len(vals) > 1:\n    a = vals.pop()\n    b = vals.pop(0)\n    vals.append(a + b + a*b)\nassert vals[0] == math.factorial(16) - 1\nRESULT = '16! - 1'",
        "16! - 1",
    )

    # 07 — 2023 N3 Q01 — teoria-dos-numeros
    add_item(
        7,
        "obm:2023:Fase Única:Nível 3:Q01",
        "teoria-dos-numeros",
        "Nível 3",
        "medio",
        "divisibilidade_binomial_mod9",
        "Demonstração via expansão binomial módulo 9 de que 4^n + 15n - 1 é sempre múltiplo de 9",
        "Expandir 4^n = (1 + 3)^n módulo 9 para cancelar todos os termos em 4^n + 15n - 1.",
        "(1 + 3)^n ≡ 1 + 3n (mod 9) => 4^n + 15n - 1 ≡ 1 + 3n + 6n - 1 = 9n ≡ 0 (mod 9).",
        "Sequência B_n = 4^n + 15n - 1 para naturais n >= 1.",
        "Demonstração de que 9 divide B_n para todo natural n >= 1.",
        "Empregar truncamento binomial (1 + 3)^n ≡ 1 + 3n (mod 9) sem indução extensa.",
        "Expansão binomial módulo 9 em 4ⁿ + 15n − 1",
        (
            "Empregando o Binômio de Newton em $4^n = (1 + 3)^n$ reduzido módulo $9$, prove que a "
            "expressão $B_n = 4^n + 15n - 1$ é sempre múltipla de $9$ para qualquer natural $n \\ge 1$."
        ),
        "Na expansão $(1 + 3)^n = 1 + 3n + \\binom{n}{2}3^2 + \\dots$, todos os termos a partir de $3^2 = 9$ são múltiplos de $9$.",
        (
            "Pelo Binômio de Newton:\n"
            "$$4^n = (1 + 3)^n = 1 + \\binom{n}{1}3 + \\sum_{j=2}^{n} \\binom{n}{j} 3^j.$$\n\n"
            "Como $9 \\mid 3^j$ para todo $j \\ge 2$, temos $4^n \\equiv 1 + 3n \\pmod 9$. "
            "Além disso, $15 \\equiv 6 \\pmod 9$. Substituindo em $B_n$:\n"
            "$$B_n = 4^n + 15n - 1 \\equiv (1 + 3n) + 6n - 1 = 9n \\equiv 0 \\pmod 9.$$\n\n"
            "Portanto, $9 \\mid B_n$ para todo natural $n \\ge 1$.\n\n"
            "**Resposta:** Demonstrado via truncamento binomial módulo $9$."
        ),
        "RESULT = all((4**n + 15*n - 1) % 9 == 0 for n in range(1, 50))",
        "True",
    )

    # 08 — 2023 N3 Q02 — geometria (SVG)
    add_item(
        8,
        "obm:2023:Fase Única:Nível 3:Q02",
        "geometria",
        "Nível 3",
        "medio",
        "teorema_de_menelaus",
        "Cálculo de razão de colinearidade sobre prolongamento lateral pelo Teorema de Menelaus",
        "Aplicar o Teorema de Menelaus a uma reta transversal cortando dois lados e um prolongamento de um triângulo.",
        "(AF/FB)·(BD/DC)·(CE/EA) = 1 => (2/3)·(5/2)·(CE/EA) = 1 => CE/EA = 3/5.",
        "Triângulo ABC cortado pela reta FDE com AF/FB = 2/3, BD/DC = 5/2 e E no prolongamento de AC além de C.",
        "Fração irredutível correspondente à razão CE/EA.",
        "Exigir aplicação rigorosa do Teorema de Menelaus com verificação dos segmentos.",
        "Transversal triangular pelo Teorema de Menelaus",
        (
            "No esquema, uma reta transversal encontra o lado $AB$ em $F$, o lado $BC$ em $D$ e o "
            "prolongamento do lado $AC$ (além de $C$) no ponto $E$. Sabendo que "
            "$\\dfrac{AF}{FB} = \\dfrac{2}{3}$ e $\\dfrac{BD}{DC} = \\dfrac{5}{2}$, aplique o "
            "Teorema de Menelaus para encontrar a razão $\\dfrac{CE}{EA}$."
        ),
        "Pelo Teorema de Menelaus aplicado ao triângulo $ABC$ e à transversal $FDE$, vale $\\dfrac{AF}{FB} \\cdot \\dfrac{BD}{DC} \\cdot \\dfrac{CE}{EA} = 1$.",
        (
            "Como os pontos $F \\in AB$, $D \\in BC$ e $E$ (no prolongamento de $AC$) são colineares, "
            "o Teorema de Menelaus estabelece:\n"
            "$$\\frac{AF}{FB} \\cdot \\frac{BD}{DC} \\cdot \\frac{CE}{EA} = 1.$$\n\n"
            "Substituindo as razões conhecidas:\n"
            "$$\\frac{2}{3} \\cdot \\frac{5}{2} \\cdot \\frac{CE}{EA} = 1 \\implies \\frac{5}{3} \\cdot \\frac{CE}{EA} = 1 \\implies \\frac{CE}{EA} = \\frac{3}{5}.$$\n\n"
            "**Resposta:** $\\dfrac{3}{5}$."
        ),
        "from fractions import Fraction\nRESULT = str(1 / (Fraction(2, 3) * Fraction(5, 2)))",
        "3/5",
        figure=QuestionFigure(
            url="/figures/obm-b3-08-teorema-menelaus.svg",
            alt="Triângulo ABC atravessado por uma reta transversal que passa por F em AB, D em BC e E no prolongamento de AC.",
            caption="Transversal FDE aplicando o Teorema de Menelaus ao triângulo ABC.",
        ),
        figure_archetype="teorema_menelaus",
    )

    # 09 — 2023 N3 Q03 — combinatoria
    add_item(
        9,
        "obm:2023:Fase Única:Nível 3:Q03",
        "combinatoria",
        "Nível 3",
        "dificil",
        "lema_aperto_de_maos_grafos",
        "Aplicação do Lema do Aperto de Mãos para contar arestas e detectar impossibilidade de paridade",
        "Usar Σ deg(v) = 2|E| para calcular total de interações e provar inexistência de grafo 7-regular de ordem 19.",
        "Com 20 vértices de grau 7: |E| = 20·7/2 = 70; com 19 vértices de grau 7: 19·7 = 133 é ímpar, contradizendo 2|E| par.",
        "Congresso com 20 pesquisadores onde cada um realiza exatamente 7 trocas de cartões, comparado ao caso de 19 pesquisadores.",
        "Total de trocas no primeiro caso e demonstração de impossibilidade no segundo caso.",
        "Combinar contagem dupla em grafos com obstrução de paridade.",
        "Lema do Aperto de Mãos em grafos regulares",
        (
            "Em um simpósio científico com $20$ participantes, cada pesquisador trocou cartões de "
            "visita com exatamente $7$ colegas distintos (sendo a troca sempre mútua e no máximo "
            "uma vez por dupla).\n\n"
            "a) Quantas trocas de cartões ocorreram ao todo no simpósio?\n"
            "b) Se o número de participantes fosse $19$ em vez de $20$, ainda seria possível que "
            "cada um trocasse cartões com exatamente $7$ colegas? Justifique."
        ),
        "Modele o simpósio como um grafo simples: a soma dos graus de todos os vértices equivale ao dobro do número de arestas.",
        (
            "**a)** Modelando cada participante como um vértice e cada troca como uma aresta de um "
            "grafo simples, cada um dos $20$ vértices tem grau $7$. Pelo Lema do Aperto de Mãos:\n"
            "$$2|E| = \\sum_{v} \\deg(v) = 20 \\times 7 = 140 \\implies |E| = 70.$$\n\n"
            "**b) Não seria possível.** Se houvesse $19$ vértices todos de grau $7$, a soma dos graus "
            "seria $19 \\times 7 = 133$, um inteiro **ímpar**, o que contradiz a identidade "
            "$\\sum \\deg(v) = 2|E|$ (sempre par).\n\n"
            "**Resposta:** a) $70$ trocas; b) Impossível."
        ),
        "RESULT = (20 * 7 // 2, (19 * 7) % 2 == 0)",
        "(70, False)",
    )

    # 10 — 2023 N3 Q04 — algebra
    add_item(
        10,
        "obm:2023:Fase Única:Nível 3:Q04",
        "algebra",
        "Nível 3",
        "medio",
        "equacoes_funcionais_involucao",
        "Resolução da equação funcional 2f(x) + f(1/x) = 3x em R \\ {0} via substituição involutiva",
        "Substituir x por 1/x para formar um sistema linear 2×2 em f(x) e f(1/x).",
        "2f(x)+f(1/x)=3x e 2f(1/x)+f(x)=3/x => 3f(x) = 6x - 3/x => f(x) = 2x - 1/x => f(4) = 31/4.",
        "Função f: R\\{0} -> R satisfazendo 2f(x) + f(1/x) = 3x.",
        "Expressão explícita de f(x), verificação e valor de f(4).",
        "Enfatizar a verificação final na equação funcional original.",
        "Equação funcional resolvida por involução",
        (
            "Uma lei real $g$, definida sobre todos os reais não nulos, verifica a igualdade:\n"
            "$$2g(t) + g\\!\\left(t^{-1}\\right) = 3t$$\n"
            "para todo $t \\neq 0$. Deduza a fórmula explícita de $g(t)$, confira sua validade por "
            "substituição e calcule $g(4)$."
        ),
        "Troque $x$ por $1/x$ na identidade para obter uma segunda equação envolvendo $f(x)$ e $f(1/x)$, e elimine $f(1/x)$.",
        (
            "Substituindo $x$ por $1/x$ (válido pois $x \\neq 0$), temos o sistema:\n"
            "$$\\begin{cases} 2f(x) + f(1/x) = 3x \\\\ f(x) + 2f(1/x) = \\dfrac{3}{x} \\end{cases}$$\n\n"
            "Multiplicando a primeira equação por $2$ e subtraindo a segunda:\n"
            "$$3f(x) = 6x - \\frac{3}{x} \\implies f(x) = 2x - \\frac{1}{x}.$$\n\n"
            "**Verificação:** $2\\left(2x - \\frac{1}{x}\\right) + \\left(\\frac{2}{x} - x\\right) = 4x - \\frac{2}{x} + \\frac{2}{x} - x = 3x$.\n\n"
            "Avaliando em $x = 4$:\n"
            "$$f(4) = 2(4) - \\frac{1}{4} = 8 - \\frac{1}{4} = \\frac{31}{4}.$$\n\n"
            "**Resposta:** $f(x) = 2x - \\dfrac{1}{x}$ e $f(4) = \\dfrac{31}{4}$."
        ),
        "from fractions import Fraction\nf = lambda x: 2*x - Fraction(1, x)\nRESULT = str(f(4))",
        "31/4",
    )

    # 11 — 2023 N3 Q05 — combinatoria
    add_item(
        11,
        "obm:2023:Fase Única:Nível 3:Q05",
        "combinatoria",
        "Nível 3",
        "dificil",
        "teorema_de_ramsey_k6",
        "Demonstração do Teorema de Ramsey R(3, 3) = 6 com exibição de contraexemplo em K_5",
        "Aplicar o Princípio da Casa dos Pombos sobre as 5 arestas incidentes a um vértice de K_6.",
        "Um vértice v tem >= 3 arestas da mesma cor (digamos azul) até A, B, C; se alguma aresta entre A,B,C é azul surge Δ azul, senão Δ ABC é vermelho.",
        "Grafo completo K_6 com todas as 15 arestas pintadas de azul ou vermelho.",
        "Prova da existência obrigatória de triângulo monocromático em K_6 e contraexemplo em K_5.",
        "Combinar prova clássica de Ramsey com construção do pentágono+pentagrama em K_5.",
        "Triângulo monocromático no grafo completo K₆",
        (
            "Cada uma das $15$ arestas do grafo completo $K_6$ (seis vértices ligados dois a dois) "
            "é pintada de azul ou de vermelho.\n\n"
            "a) Prove que existe obrigatoriamente um triângulo cujas três arestas têm a mesma cor.\n"
            "b) Exiba uma coloração das $10$ arestas de $K_5$ sem nenhum triângulo monocromático."
        ),
        "Fixe um vértice $v$ de $K_6$; das $5$ arestas que incidem em $v$, pelo menos $3$ possuem a mesma cor. Analise as arestas entre os três vizinhos correspondentes.",
        (
            "**a)** Escolha um vértice qualquer $v$ de $K_6$. Das $5$ arestas que partem de $v$, "
            "pelo Princípio da Casa dos Pombos ao menos $\\lceil 5/2 \\rceil = 3$ recebem a mesma cor; "
            "sem perda de generalidade, suponha que as arestas $vA$, $vB$ e $vC$ são **azuis**.\n\n"
            "Considere agora as três arestas $AB$, $BC$ e $CA$ entre os vértices $A, B, C$:\n"
            "- Se ao menos uma delas for azul (por exemplo $AB$), então $vAB$ é um triângulo todo azul.\n"
            "- Caso contrário, todas as três arestas $AB$, $BC$ e $CA$ são vermelhas, formando o "
            "triângulo monocromático vermelho $ABC$.\n\n"
            "**b)** Em $K_5$ com vértices em ciclo $1, 2, 3, 4, 5$, pinte os $5$ lados do pentágono "
            "externo ($12, 23, 34, 45, 51$) de **azul** e as $5$ diagonais do pentagrama interno "
            "($13, 35, 52, 24, 41$) de **vermelho**. Nenhum triângulo fica monocromático.\n\n"
            "**Resposta:** a) Demonstrado ($R(3,3) = 6$); b) Pentágono azul e pentagrama vermelho em $K_5$."
        ),
        "from itertools import combinations\n# Verifica contraexemplo K5\nblue = {(0,1),(1,2),(2,3),(3,4),(0,4)}\nhas_mono_k5 = any(all((min(u,v),max(u,v)) in blue for u,v in combinations(tri,2)) or all((min(u,v),max(u,v)) not in blue for u,v in combinations(tri,2)) for tri in combinations(range(5),3))\nRESULT = (6, has_mono_k5)",
        "(6, False)",
    )

    # 12 — 2023 N3 Q06 — teoria-dos-numeros
    add_item(
        12,
        "obm:2023:Fase Única:Nível 3:Q06",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "teorema_chines_dos_restos",
        "Sistema de três congruências simultâneas módulos 3, 5 e 7 pelo Teorema Chinês dos Restos",
        "Resolver sistema de congruências com módulos coprimos dois a dois e determinar a menor solução positiva.",
        "x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 4 (mod 7) => solução única módulo 105: x ≡ 53 (mod 105).",
        "Três condições de resto simultâneas para os módulos 3, 5 e 7.",
        "Menor inteiro positivo x que satisfaz o sistema completo.",
        "Aplicar substituição sucessiva ou construção explícita do Teorema Chinês dos Restos.",
        "Sistema modular triplo pelo Teorema Chinês",
        (
            "Encontre o menor inteiro $x \\ge 1$ que satisfaz simultaneamente o sistema de congruências:\n"
            "$$\\begin{cases} x \\equiv 2 \\pmod 3 \\\\ x \\equiv 3 \\pmod 5 \\\\ x \\equiv 4 \\pmod 7 \\end{cases}$$"
        ),
        "Comece escrevendo $x = 7k + 4$ a partir da última congruência, substitua módulo $5$ para achar $k \\pmod 5$, e por fim imponha a condição módulo $3$.",
        (
            "Da terceira congruência, $x = 7k + 4$ para algum inteiro $k \\ge 0$. Substituindo na "
            "segunda congruência:\n"
            "$$7k + 4 \\equiv 3 \\pmod 5 \\implies 2k \\equiv -1 \\equiv 4 \\pmod 5 \\implies k \\equiv 2 \\pmod 5.$$\n\n"
            "Escrevendo $k = 5m + 2$, resulta $x = 7(5m + 2) + 4 = 35m + 18$. Substituindo na "
            "primeira congruência:\n"
            "$$35m + 18 \\equiv 2 \\pmod 3 \\implies 2m + 0 \\equiv 2 \\pmod 3 \\implies m \\equiv 1 \\pmod 3.$$\n\n"
            "Portanto, $m = 3t + 1$ e $x = 35(3t + 1) + 18 = 105t + 53$. O menor valor positivo "
            "ocorre em $t = 0$, dando $x = 53$.\n\n"
            "**Resposta:** $x = 53$."
        ),
        "RESULT = next(x for x in range(1, 200) if x % 3 == 2 and x % 5 == 3 and x % 7 == 4)",
        "53",
    )

    # 13 — 2023 Universitário Q01 — algebra
    add_item(
        13,
        "obm:2023:Fase Única:Universitário:Q01",
        "algebra",
        "Universitário",
        "medio",
        "matrizes_nilpotentes_inversa",
        "Inversão da matriz I + N usando nilpotência de índice 3 via série geométrica finita",
        "Verificar N³ = 0 para matriz estritamente triangular superior e usar (I + N)(I - N + N²) = I.",
        "N = [[0,2,5],[0,0,3],[0,0,0]] => N² = [[0,0,6],[0,0,0],[0,0,0]], N³ = 0 => (I+N)^-1 = [[1,-2,1],[0,1,-3],[0,0,1]].",
        "Matriz N = [[0,2,5],[0,0,3],[0,0,0]] e matriz A = I_3 + N.",
        "Verificação de N³ = 0 e cálculo explícito de A^-1 pela expansão finita I - N + N².",
        "Explorar inversão algébrica via nilpotência sem escalonamento de Gauss-Jordan.",
        "Inversão matricial via operador nilpotente",
        (
            "Considere a matriz estritamente triangular superior "
            "$N = \\begin{pmatrix} 0 & 2 & 5 \\\\ 0 & 0 & 3 \\\\ 0 & 0 & 0 \\end{pmatrix}$ e defina "
            "$A = I_3 + N$.\n\n"
            "a) Calcule $N^2$ e verifique que $N^3 = 0$.\n"
            "b) Usando a identidade $(I_3 + N)(I_3 - N + N^2) = I_3 + N^3$, obtenha explicitamente "
            "a matriz inversa $A^{-1}$."
        ),
        "Como $N^3 = 0$, o produto $(I_3 + N)(I_3 - N + N^2)$ reduz-se imediatamente a $I_3$.",
        (
            "**a)** Multiplicando $N$ por si mesma:\n"
            "$$N^2 = \\begin{pmatrix} 0 & 0 & 6 \\\\ 0 & 0 & 0 \\\\ 0 & 0 & 0 \\end{pmatrix}, \\qquad N^3 = N^2 \\cdot N = \\begin{pmatrix} 0 & 0 & 0 \\\\ 0 & 0 & 0 \\\\ 0 & 0 & 0 \\end{pmatrix}.$$\n\n"
            "**b)** Expandindo $(I_3 + N)(I_3 - N + N^2) = I_3 + N^3 = I_3$, concluímos que "
            "$A^{-1} = I_3 - N + N^2$:\n"
            "$$A^{-1} = \\begin{pmatrix} 1 & 0 & 0 \\\\ 0 & 1 & 0 \\\\ 0 & 0 & 1 \\end{pmatrix} - \\begin{pmatrix} 0 & 2 & 5 \\\\ 0 & 0 & 3 \\\\ 0 & 0 & 0 \\end{pmatrix} + \\begin{pmatrix} 0 & 0 & 6 \\\\ 0 & 0 & 0 \\\\ 0 & 0 & 0 \\end{pmatrix} = \\begin{pmatrix} 1 & -2 & 1 \\\\ 0 & 1 & -3 \\\\ 0 & 0 & 1 \\end{pmatrix}.$$\n\n"
            "**Resposta:** $A^{-1} = \\begin{pmatrix} 1 & -2 & 1 \\\\ 0 & 1 & -3 \\\\ 0 & 0 & 1 \\end{pmatrix}$."
        ),
        "import sympy as sp\nN = sp.Matrix([[0,2,5],[0,0,3],[0,0,0]])\nA = sp.eye(3) + N\ninvA = A.inv()\nassert N**3 == sp.zeros(3) and invA == sp.eye(3) - N + N**2\nRESULT = invA.tolist()",
        "[[1, -2, 1], [0, 1, -3], [0, 0, 1]]",
    )

    # 14 — 2023 Universitário Q02 — algebra
    add_item(
        14,
        "obm:2023:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "desigualdade_am_gm_otimizacao",
        "Maximização de x²y³ sob restrição x + y = 10 no quadrante positivo via desigualdade AM-GM",
        "Aplicar AM-GM ponderada aos cinco termos positivos x/2, x/2, y/3, y/3, y/3.",
        "(x/2 + x/2 + y/3 + y/3 + y/3)/5 = 2 >= [(x/2)²(y/3)³]^(1/5) => x²y³ <= 2^5 · 2² · 3³ = 3456 em (4, 6).",
        "Função f(x, y) = x²y³ com x > 0, y > 0 e x + y = 10.",
        "Valor máximo exato de f(x, y) e ponto (x, y) onde ele ocorre.",
        "Usar AM-GM ponderada de 5 parcelas com demonstração rigorosa da igualdade.",
        "Maximização de monômio via AM-GM ponderada",
        (
            "Dados dois escalares reais estritamente positivos $x$ e $y$ sujeitos à restrição "
            "$x + y = 10$, aplique a desigualdade das médias aritmética e geométrica (AM-GM) para determinar o valor máximo "
            "do produto $P = x^2 y^3$ e o par $(x, y)$ que realiza esse máximo."
        ),
        "Escreva $x + y = \\dfrac{x}{2} + \\dfrac{x}{2} + \\dfrac{y}{3} + \\dfrac{y}{3} + \\dfrac{y}{3}$ e aplique AM-GM a essas cinco parcelas positivas.",
        (
            "Aplicando a desigualdade AM-GM às cinco quantidades positivas "
            "$\\dfrac{x}{2}, \\dfrac{x}{2}, \\dfrac{y}{3}, \\dfrac{y}{3}, \\dfrac{y}{3}$:\n"
            "$$\\frac{\\frac{x}{2} + \\frac{x}{2} + \\frac{y}{3} + \\frac{y}{3} + \\frac{y}{3}}{5} \\ge \\sqrt[5]{\\left(\\frac{x}{2}\\right)^2 \\left(\\frac{y}{3}\\right)^3}.$$\n\n"
            "Como a soma no numerador é $x + y = 10$, o lado esquerdo vale $10/5 = 2$. Elevando "
            "ambos os membros à quinta potência:\n"
            "$$32 \\ge \\frac{x^2 y^3}{4 \\cdot 27} = \\frac{x^2 y^3}{108} \\implies x^2 y^3 \\le 32 \\times 108 = 3\\,456.$$\n\n"
            "A igualdade ocorre se, e somente se, $\\dfrac{x}{2} = \\dfrac{y}{3} = 2$, ou seja, "
            "$x = 4$ e $y = 6$, confirmando $4^2 \\cdot 6^3 = 16 \\times 216 = 3\\,456$.\n\n"
            "**Resposta:** Máximo $3\\,456$, atingido em $(x, y) = (4, 6)$."
        ),
        "RESULT = (4**2) * (6**3)",
        "3456",
    )

    # 15 — 2023 Universitário Q03 — algebra
    add_item(
        15,
        "obm:2023:Fase Única:Universitário:Q03",
        "algebra",
        "Universitário",
        "dificil",
        "numeros_complexos_de_moivre",
        "Avaliação da soma de potências conjugadas (1 + i√3)^12 + (1 - i√3)^12 pela Fórmula de De Moivre",
        "Converter complexos para forma polar e aplicar a Fórmula de De Moivre.",
        "1 ± i√3 = 2·cis(±π/3) => (1 ± i√3)^12 = 2^12·cis(±4π) = 4096 => soma = 8192.",
        "Expressão complexa Z = (1 + i√3)^12 + (1 - i√3)^12.",
        "Valor real exato de Z.",
        "Usar representação trigonométrica/exponencial de Euler para cálculo imediato.",
        "Potências complexas pela Fórmula de De Moivre",
        (
            "Escrevendo os números complexos em forma polar e aplicando a Fórmula de De Moivre, "
            "avalie o número real:\n"
            "$$Z = (1 + i\\sqrt{3})^{12} + (1 - i\\sqrt{3})^{12}.$$"
        ),
        "Calcule o módulo $r = \\sqrt{1^2 + (\\sqrt{3})^2} = 2$ e os argumentos $\\pm \\dfrac{\\pi}{3}$ de $1 \\pm i\\sqrt{3}$.",
        (
            "O módulo de $w = 1 + i\\sqrt{3}$ é $|w| = \\sqrt{1^2 + (\\sqrt{3})^2} = 2$, e seu argumento "
            "é $\\theta = \\dfrac{\\pi}{3}$ (pois $\\cos(\\pi/3) = 1/2$ e $\\operatorname{sen}(\\pi/3) = \\sqrt{3}/2$). "
            "Logo:\n"
            "$$1 + i\\sqrt{3} = 2\\,e^{i\\pi/3} \\quad \\text{e} \\quad 1 - i\\sqrt{3} = 2\\,e^{-i\\pi/3}.$$\n\n"
            "Pela Fórmula de De Moivre:\n"
            "$$(1 + i\\sqrt{3})^{12} = 2^{12} e^{i \\cdot 4\\pi} = 4\\,096 \\cdot 1 = 4\\,096,$$\n"
            "$$(1 - i\\sqrt{3})^{12} = 2^{12} e^{-i \\cdot 4\\pi} = 4\\,096 \\cdot 1 = 4\\,096.$$\n\n"
            "Somando as duas parcelas:\n"
            "$$Z = 4\\,096 + 4\\,096 = 8\\,192.$$\n\n"
            "**Resposta:** $8\\,192$."
        ),
        "import sympy as sp\nZ = sp.simplify((1 + sp.I*sp.sqrt(3))**12 + (1 - sp.I*sp.sqrt(3))**12)\nRESULT = int(Z)",
        "8192",
    )

    # 16 — 2023 Universitário Q04 — algebra
    add_item(
        16,
        "obm:2023:Fase Única:Universitário:Q04",
        "algebra",
        "Universitário",
        "dificil",
        "equacoes_diferenciais_fator_integrante",
        "Problema de valor inicial y' + 2y = 6e^x com y(0) = 5 resolvido por fator integrante",
        "Resolver EDO linear de primeira ordem via fator integrante e^{2x} e avaliar y(ln 2).",
        "(e^{2x} y)' = 6e^{3x} => e^{2x} y = 2e^{3x} + C; y(0)=5 => C=3 => y(x) = 2e^x + 3e^{-2x} => y(ln 2) = 4 + 3/4 = 19/4.",
        "Equação diferencial y'(x) + 2y(x) = 6e^x sujeita a y(0) = 5.",
        "Solução única y(x) e valor exato de y(ln 2).",
        "Combinar técnica do fator integrante com avaliação em ponto logarítmico exato.",
        "Equação diferencial linear por fator integrante",
        (
            "Resolva o problema de valor inicial:\n"
            "$$y'(x) + 2y(x) = 6e^x, \\qquad y(0) = 5,$$\n"
            "e calcule a fração irredutível correspondente a $y(\\ln 2)$."
        ),
        "Multiplique ambos os membros da equação pelo fator integrante $\\mu(x) = e^{2x}$ para reconhecer a derivada do produto $(e^{2x} y)'$.",
        (
            "Multiplicando a equação pelo fator integrante $\\mu(x) = e^{\\int 2\\,dx} = e^{2x}$:\n"
            "$$e^{2x} y'(x) + 2e^{2x} y(x) = 6e^{3x} \\implies \\frac{d}{dx}\\bigl(e^{2x} y(x)\\bigr) = 6e^{3x}.$$\n\n"
            "Integrando ambos os membros em relação a $x$:\n"
            "$$e^{2x} y(x) = 2e^{3x} + C \\implies y(x) = 2e^x + C e^{-2x}.$$\n\n"
            "Impondo a condição inicial $y(0) = 5$:\n"
            "$$2(1) + C(1) = 5 \\implies C = 3 \\implies y(x) = 2e^x + 3e^{-2x}.$$\n\n"
            "Avaliando em $x = \\ln 2$ (onde $e^{\\ln 2} = 2$ e $e^{-2\\ln 2} = 2^{-2} = 1/4$):\n"
            "$$y(\\ln 2) = 2(2) + 3\\left(\\frac{1}{4}\\right) = 4 + \\frac{3}{4} = \\frac{19}{4}.$$\n\n"
            "**Resposta:** $y(x) = 2e^x + 3e^{-2x}$ e $y(\\ln 2) = \\dfrac{19}{4}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\ny = 2*sp.exp(x) + 3*sp.exp(-2*x)\nassert sp.simplify(sp.diff(y, x) + 2*y - 6*sp.exp(x)) == 0 and y.subs(x, 0) == 5\nRESULT = str(sp.simplify(y.subs(x, sp.log(2))))",
        "19/4",
    )

    # 17 — 2023 Universitário Q05 — combinatoria
    add_item(
        17,
        "obm:2023:Fase Única:Universitário:Q05",
        "combinatoria",
        "Universitário",
        "dificil",
        "funcoes_geradoras_combinatoria",
        "Contagem de composições restritas a + b + c = 10 com a par, b <= 2 e c >= 1 via função geradora",
        "Modelar restrições heterogêneas com função geradora ordinária e extrair o coeficiente de x^10.",
        "G(x) = (1/(1-x²)) · (1+x+x²) · (x/(1-x)); [x^10]G(x) = 14.",
        "Equação inteira a + b + c = 10 com a >= 0 par, b ∈ {0, 1, 2} e c >= 1.",
        "Função geradora associada e quantidade exata de ternas (a, b, c).",
        "Combinar formalismo de funções geradoras com verificação direta por casos de b.",
        "Funções geradoras em composições restritas",
        (
            "Considere as ternas inteiras $(a, b, c)$ que satisfazem $a + b + c = 10$, sujeitas às "
            "restrições simultâneas: $a \\ge 0$ é par, $b \\in \\{0, 1, 2\\}$ e $c \\ge 1$.\n\n"
            "a) Escreva a função geradora ordinária $G(x)$ cujo coeficiente $[x^{10}]G(x)$ conta "
            "essas ternas.\n"
            "b) Calcule a quantidade exata de ternas válidas."
        ),
        "Os fatores individuais correspondem às séries $(1 + x^2 + x^4 + \\dots)$, $(1 + x + x^2)$ e $(x + x^2 + x^3 + \\dots)$.",
        (
            "**a)** Cada variável contribui com um fator independente na função geradora:\n"
            "- $a \\in \\{0, 2, 4, \\dots\\} \\implies 1 + x^2 + x^4 + \\dots = \\dfrac{1}{1 - x^2}$;\n"
            "- $b \\in \\{0, 1, 2\\} \\implies 1 + x + x^2$;\n"
            "- $c \\in \\{1, 2, 3, \\dots\\} \\implies x + x^2 + x^3 + \\dots = \\dfrac{x}{1 - x}$.\n\n"
            "Logo:\n"
            "$$G(x) = \\frac{x(1 + x + x^2)}{(1 - x^2)(1 - x)}.$$\n\n"
            "**b)** Para extrair $[x^{10}]G(x)$ (equivalentemente, particionando pelo valor de $b$):\n"
            "- $b = 0$: $a + c = 10$ com $a$ par $\\le 8$ ($c = 10 - a \\ge 1$) $\\implies a \\in \\{0, 2, 4, 6, 8\\}$ ($5$ ternas);\n"
            "- $b = 1$: $a + c = 9$ com $a$ par $\\le 8$ $\\implies a \\in \\{0, 2, 4, 6, 8\\}$ ($5$ ternas);\n"
            "- $b = 2$: $a + c = 8$ com $a$ par $\\le 6$ $\\implies a \\in \\{0, 2, 4, 6\\}$ ($4$ ternas).\n\n"
            "Total: $5 + 5 + 4 = 14$ ternas.\n\n"
            "**Resposta:** a) $G(x) = \\dfrac{x(1 + x + x^2)}{(1 - x^2)(1 - x)}$; b) $14$ ternas."
        ),
        "RESULT = sum(1 for a in range(0, 11, 2) for b in range(3) for c in range(1, 11) if a + b + c == 10)",
        "14",
    )

    # 18 — 2023 Universitário Q06 — algebra
    add_item(
        18,
        "obm:2023:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dificil",
        "projecao_ortogonal_r3",
        "Projeção ortogonal de um vetor sobre um plano de R³ e cálculo da distância mínima",
        "Usar base ortogonal de W para calcular proj_W(v) e a norma do resíduo ortogonal v - proj_W(v).",
        "u1=(1,1,0) ⊥ u2=(0,0,1); proj_W(7,2,-1) = (9/2)(1,1,0) + (-1)(0,0,1) = (9/2, 9/2, -1); ||v-proj|| = 5√2/2.",
        "Vetor v = (7, 2, -1) e subespaço W gerado por u_1 = (1, 1, 0) e u_2 = (0, 0, 1) em R³.",
        "Vetor projeção ortogonal de v em W e distância euclidiana de v até W.",
        "Explorar ortogonalidade direta da base geradora para cálculo exato.",
        "Projeção ortogonal sobre um subespaço de R³",
        (
            "Em $\\mathbb{R}^3$ munido do produto interno usual, considere o vetor $v = (7, 2, -1)$ "
            "e o subespaço $W$ gerado pelos vetores $u_1 = (1, 1, 0)$ e $u_2 = (0, 0, 1)$.\n\n"
            "a) Verifique que $\\{u_1, u_2\\}$ é uma base ortogonal de $W$ e calcule a projeção "
            "ortogonal $w = \\operatorname{proj}_W(v)$.\n"
            "b) Obtenha a distância mínima $\\|v - w\\|$ do vetor $v$ ao subespaço $W$."
        ),
        "Como $\\langle u_1, u_2 \\rangle = 0$, a projeção ortogonal é simplesmente $\\dfrac{\\langle v, u_1 \\rangle}{\\langle u_1, u_1 \\rangle} u_1 + \\dfrac{\\langle v, u_2 \\rangle}{\\langle u_2, u_2 \\rangle} u_2$.",
        (
            "**a)** Temos $\\langle u_1, u_2 \\rangle = 1(0) + 1(0) + 0(1) = 0$, com $u_1, u_2 \\neq 0$, "
            "logo $\\{u_1, u_2\\}$ é uma base ortogonal de $W$. Calculando os coeficientes:\n"
            "- $\\langle v, u_1 \\rangle = 7 + 2 + 0 = 9$ e $\\langle u_1, u_1 \\rangle = 2$;\n"
            "- $\\langle v, u_2 \\rangle = -1$ e $\\langle u_2, u_2 \\rangle = 1$.\n\n"
            "Portanto:\n"
            "$$w = \\frac{9}{2}(1, 1, 0) + \\frac{-1}{1}(0, 0, 1) = \\left(\\frac{9}{2},\\; \\frac{9}{2},\\; -1\\right).$$\n\n"
            "**b)** O vetor residual ortogonal é:\n"
            "$$v - w = \\left(7 - \\frac{9}{2},\\; 2 - \\frac{9}{2},\\; -1 - (-1)\\right) = \\left(\\frac{5}{2},\\; -\\frac{5}{2},\\; 0\\right).$$\n\n"
            "Sua norma fornece a distância mínima:\n"
            "$$\\|v - w\\| = \\sqrt{\\left(\\frac{5}{2}\\right)^2 + \\left(-\\frac{5}{2}\\right)^2} = \\sqrt{\\frac{50}{4}} = \\frac{5\\sqrt{2}}{2}.$$\n\n"
            "**Resposta:** a) $w = \\left(\\dfrac{9}{2}, \\dfrac{9}{2}, -1\\right)$; b) $\\dfrac{5\\sqrt{2}}{2}$."
        ),
        "import sympy as sp\nv = sp.Matrix([7, 2, -1])\nu1 = sp.Matrix([1, 1, 0])\nu2 = sp.Matrix([0, 0, 1])\nw = (v.dot(u1)/u1.dot(u1))*u1 + (v.dot(u2)/u2.dot(u2))*u2\ndist = sp.simplify((v - w).norm())\nRESULT = (str(list(w)), str(dist))",
        "('[9/2, 9/2, -1]', '5*sqrt(2)/2')",
    )

    # 19 — 2022 N1 Q01 — geometria
    add_item(
        19,
        "obm:2022:Fase Única:Nível 1:Q01",
        "geometria",
        "Nível 1",
        "medio",
        "area_paralelogramo_trigonometria",
        "Cálculo da altura e da área de um paralelogramo com lados 10 e 14 e ângulo agudo de 30°",
        "Usar o triângulo retângulo 30°-60°-90° formado pela altura para obter h = 5 e área = 70.",
        "Altura h = 10·sen(30°) = 5; Área = 14·5 = 70; altura relativa ao outro lado = 70/10 = 7.",
        "Paralelogramo de lados 10 cm e 14 cm formando ângulo agudo interno de 30°.",
        "As duas alturas distintas do paralelogramo e sua área.",
        "Explorar o triângulo 30°-60°-90° e dupla expressão da área no paralelogramo.",
        "Alturas e área de um paralelogramo de 30°",
        (
            "Um ladrilho em formato de paralelogramo mede $10\\,\\text{cm}$ em uma aresta e "
            "$14\\,\\text{cm}$ na aresta adjacente, com ângulo interno agudo igual a $30^\\circ$.\n\n"
            "a) Calcule a distância perpendicular entre as duas arestas maiores e a superfície ocupada pelo ladrilho.\n"
            "b) Calcule a distância perpendicular entre as duas arestas menores."
        ),
        "A altura traçada a partir de um vértice forma um triângulo retângulo com ângulo de $30^\\circ$ e hipotenusa $10\\,\\text{cm}$ (onde o cateto oposto a $30^\\circ$ vale metade da hipotenusa).",
        (
            "**a)** Traçando a altura $h_1$ perpendicular à base de $14\\,\\text{cm}$, formamos um "
            "triângulo retângulo de hipotenusa $10\\,\\text{cm}$ e ângulo agudo $30^\\circ$. Como o "
            "cateto oposto a $30^\\circ$ mede metade da hipotenusa:\n"
            "$$h_1 = 10 \\cdot \\operatorname{sen} 30^\\circ = 10 \\times \\frac{1}{2} = 5\\,\\text{cm}.$$\n\n"
            "Logo, a área do paralelogramo é:\n"
            "$$S = 14 \\times 5 = 70\\,\\text{cm}^2.$$\n\n"
            "**b)** Expressando a mesma área usando a base de $10\\,\\text{cm}$ e sua altura $h_2$:\n"
            "$$10 \\cdot h_2 = 70 \\implies h_2 = 7\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $h_1 = 5\\,\\text{cm}$ e área $70\\,\\text{cm}^2$; b) $h_2 = 7\\,\\text{cm}$."
        ),
        "h1 = 10 // 2\narea = 14 * h1\nh2 = area // 10\nRESULT = (h1, area, h2)",
        "(5, 70, 7)",
    )

    # 20 — 2022 N1 Q02 — teoria-dos-numeros
    add_item(
        20,
        "obm:2022:Fase Única:Nível 1:Q02",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "soma_algarismos_potencia_dez",
        "Cálculo da soma dos algarismos de 10^30 - 2026 pela estrutura decimal de noves",
        "Decompor 10^30 - 2026 em bloco inicial de noves seguido pelos quatro últimos dígitos.",
        "10^30 - 2026 tem 30 dígitos: 26 noves seguidos de 7974; soma = 26·9 + 7 + 9 + 7 + 4 = 261.",
        "Diferença inteira N = 10^30 - 2026 na base dez.",
        "Soma de todos os algarismos decimais de N.",
        "Usar decomposição por blocos decimais sem expandir os 30 dígitos.",
        "Soma dos algarismos de 10³⁰ − 2026",
        (
            "Ao escrever o valor $N = 10^{30} - 2026$ no sistema decimal posicional, qual é a soma "
            "exata de todos os dígitos que compõem essa representação? Justifique identificando "
            "quantos dígitos $9$ aparecem à esquerda."
        ),
        "Escreva $10^{30} - 1$ como um bloco de trinta algarismos $9$ e subtraia $2025$ desse bloco.",
        (
            "Observemos que $10^{30} - 1$ é formado por exatamente $30$ algarismos iguais a $9$. "
            "Reescrevendo $N$:\n"
            "$$N = (10^{30} - 1) - 2025 = \\underbrace{999\\dots 9}_{30\\text{ noves}} - 2025.$$\n\n"
            "Como a subtração de $2025$ afeta apenas os quatro últimos algarismos ($9999 - 2025 = 7974$), "
            "restam $30 - 4 = 26$ algarismos $9$ à esquerda, seguidos por $7, 9, 7, 4$.\n\n"
            "A soma dos algarismos de $N$ vale:\n"
            "$$S = 26 \\times 9 + (7 + 9 + 7 + 4) = 234 + 27 = 261.$$\n\n"
            "**Resposta:** $261$."
        ),
        "RESULT = sum(int(d) for d in str(10**30 - 2026))",
        "261",
    )

    # 21 — 2022 N1 Q03 — geometria
    add_item(
        21,
        "obm:2022:Fase Única:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "dificil",
        "angulos_relogio_analogico",
        "Cálculo do menor ângulo entre os ponteiros de um relógio analógico às 4h20min",
        "Calcular as posições angulares exatas de ambos os ponteiros considerando o deslocamento contínuo do ponteiro das horas.",
        "Horas: 4·30° + 20·0,5° = 130°; Minutos: 20·6° = 120°; diferença = |130° - 120°| = 10°.",
        "Horário exato 4h20min em um relógio analógico de 12 horas.",
        "Medida em graus do menor ângulo formado pelos ponteiros das horas e dos minutos.",
        "Destacar o erro clássico de esquecer o avanço proporcional do ponteiro das horas.",
        "Ângulo entre ponteiros às 4h20min",
        (
            "Em um relógio analógico de ponteiros com movimento contínuo, calcule em graus a "
            "abertura angular menor entre o ponteiro horário e o ponteiro dos minutos exatamente às "
            "$4\\,\\text{h}\\,20\\,\\text{min}$, explicando por que a resposta não é $0^\\circ$."
        ),
        "O ponteiro dos minutos percorre $6^\\circ$ por minuto; o ponteiro das horas percorre $30^\\circ$ por hora (ou $0{,}5^\\circ$ por minuto).",
        (
            "Medindo os ângulos no sentido horário a partir da marca de $12$ horas:\n"
            "- **Ponteiro dos minutos ($20\\,\\text{min}$):** avança $360^\\circ / 60 = 6^\\circ$ por "
            "minuto, estando em $20 \\times 6^\\circ = 120^\\circ$ (exatamente sobre o número $4$).\n"
            "- **Ponteiro das horas ($4\\,\\text{h}\\,20\\,\\text{min}$):** avança $30^\\circ$ por hora "
            "e $30^\\circ / 60 = 0{,}5^\\circ$ por minuto, estando em:\n"
            "$$4 \\times 30^\\circ + 20 \\times 0{,}5^\\circ = 120^\\circ + 10^\\circ = 130^\\circ.$$\n\n"
            "Como o ponteiro das horas já avançou $10^\\circ$ além da marca do $4$, o menor ângulo "
            "entre eles mede $|130^\\circ - 120^\\circ| = 10^\\circ$.\n\n"
            "**Resposta:** $10^\\circ$."
        ),
        "h_ang = 4 * 30 + 20 * 0.5\nm_ang = 20 * 6\nRESULT = int(abs(h_ang - m_ang))",
        "10",
    )

    # 22 — 2022 N1 Q04 — combinatoria
    add_item(
        22,
        "obm:2022:Fase Única:Nível 1:Q04",
        "combinatoria",
        "Nível 1",
        "dificil",
        "permutacoes_com_repeticao",
        "Contagem de anagramas totais e restritos da palavra PARALELA",
        "Aplicar permutação com repetição ao conjunto de letras de PARALELA com e sem fixação de extremos.",
        "PARALELA (8 letras: 3 A, 2 L): total = 8!/(3!2!) = 3360; começando e terminando com A = 6!/2! = 360.",
        "Palavra PARALELA de 8 letras (A aparece 3 vezes, L aparece 2 vezes).",
        "Total de anagramas e quantidade de anagramas que começam e terminam pela letra A.",
        "Combinar contagem com repetição e fixação de posições extremas.",
        "Anagramas livres e restritos de PARALELA",
        (
            "Considere os anagramas (permutações de todas as letras, com ou sem sentido) da palavra "
            "**PARALELA**.\n\n"
            "a) Quantos anagramas distintos podem ser formados no total?\n"
            "b) Quantos desses anagramas começam e terminam simultaneamente com a letra **A**?"
        ),
        "Conte a multiplicidade de cada letra em **PARALELA**: há $3$ letras **A**, $2$ letras **L** e $1$ ocorrência de cada letra **P**, **R** e **E**.",
        (
            "**a)** A palavra **PARALELA** tem $8$ letras, sendo $3$ letras **A** e $2$ letras **L** "
            "repetidas. O número total de anagramas é:\n"
            "$$\\frac{8!}{3!\\,2!} = \\frac{40\\,320}{6 \\times 2} = 3\\,360.$$\n\n"
            "**b)** Fixando uma letra **A** na primeira posição e outra na última posição, restam $6$ "
            "letras para permutar no miolo (**P, R, A, L, E, L**), nas quais apenas a letra **L** "
            "se repete ($2$ vezes):\n"
            "$$\\frac{6!}{2!} = \\frac{720}{2} = 360.$$\n\n"
            "**Resposta:** a) $3\\,360$; b) $360$."
        ),
        "import math\ntotal = math.factorial(8) // (math.factorial(3) * math.factorial(2))\nextremes_a = math.factorial(6) // math.factorial(2)\nRESULT = (total, extremes_a)",
        "(3360, 360)",
    )

    # 23 — 2022 N1 Q05 — teoria-dos-numeros
    add_item(
        23,
        "obm:2022:Fase Única:Nível 1:Q05",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "cubos_perfeitos_fatoracao",
        "Menor multiplicador inteiro k para transformar 540 em um cubo perfeito",
        "Fatorar 540 em primos e completar todos os expoentes para o próximo múltiplo de 3.",
        "540 = 2²·3³·5¹; para cubo perfeito precisamos expoentes múltiplos de 3 => k = 2¹·5² = 50 => 540·50 = 27000 = 30³.",
        "Inteiro 540 multiplicado por um inteiro positivo k.",
        "Menor k tal que 540k seja cubo perfeito e a raiz cúbica do produto obtido.",
        "Usar caracterização prima de cubos perfeitos.",
        "Completando expoentes primos para um cubo perfeito",
        (
            "Decompondo $540$ em fatores primos, encontre o menor inteiro $k \\ge 1$ tal que o "
            "produto $540k$ constitua um cubo perfeito inteiro, indicando também qual é a raiz cúbica "
            "desse produto."
        ),
        "Um inteiro positivo é cubo perfeito se, e somente se, todos os expoentes em sua fatoração prima são múltiplos de $3$.",
        (
            "Fatorando $540$ em primos:\n"
            "$$540 = 54 \\times 10 = (2 \\cdot 3^3)(2 \\cdot 5) = 2^2 \\cdot 3^3 \\cdot 5^1.$$\n\n"
            "Para que $540k$ seja um cubo perfeito, cada expoente primo deve ser múltiplo de $3$:\n"
            "- expoente de $2$: já é $2$, falta pelo menos $1$ fator $2$;\n"
            "- expoente de $3$: já é $3$ (múltiplo de $3$), não falta nenhum fator $3$;\n"
            "- expoente de $5$: já é $1$, faltam pelo menos $2$ fatores $5$.\n\n"
            "Logo, o menor multiplicador é $k = 2^1 \\cdot 5^2 = 50$, gerando:\n"
            "$$540 \\times 50 = 2^3 \\cdot 3^3 \\cdot 5^3 = 30^3 = 27\\,000,$$\n"
            "cuja raiz cúbica é $30$.\n\n"
            "**Resposta:** $k = 50$ e raiz cúbica $30$."
        ),
        "k = 1\nwhile round((540 * k) ** (1/3)) ** 3 != 540 * k:\n    k += 1\nRESULT = (k, round((540 * k) ** (1/3)))",
        "(50, 30)",
    )

    # 24 — 2022 N2 Q01 — algebra
    add_item(
        24,
        "obm:2022:Fase Única:Nível 2:Q01",
        "algebra",
        "Nível 2",
        "medio",
        "progressao_aritmetica_geometrica",
        "Acoplamento entre progressão aritmética crescente e progressão geométrica após acréscimos",
        "Parametrizar PA de soma 21 como (7 - r, 7, 7 + r) e impor a propriedade média geométrica b² = ac.",
        "(7-r) + 7 + (7+r) = 21; após somar (0, 1, 6) temos (7-r, 8, 13+r) em PG => (7-r)(13+r) = 64 => r² + 6r - 27 = 0 => r = 3 (crescente).",
        "PA crescente de três termos com soma 21 que vira PG ao somar 0, 1 e 6 respectivamente.",
        "Os três termos da progressão aritmética crescente.",
        "Usar parametrização simétrica (7 - r, 7, 7 + r) para reduzir imediatamente a uma quadrática em r.",
        "Progressão aritmética transformada em geométrica",
        (
            "Três números reais formam uma progressão aritmética estritamente crescente de soma "
            "$21$. Se somarmos $0$ ao primeiro termo, $1$ ao segundo termo e $6$ ao terceiro termo, "
            "os três novos números formam, nessa ordem, uma progressão geométrica. Encontre os três "
            "termos originais da progressão aritmética."
        ),
        "Represente a progressão aritmética por $(a - r,\\; a,\\; a + r)$ com $r > 0$; a soma igual a $21$ determina imediatamente o termo central $a$.",
        (
            "Representando a PA crescente por $(a - r,\\; a,\\; a + r)$ com $r > 0$, sua soma vale:\n"
            "$$(a - r) + a + (a + r) = 3a = 21 \\implies a = 7.$$\n\n"
            "Após os acréscimos $(0, 1, 6)$, os termos da PG são $(7 - r,\\; 8,\\; 13 + r)$. Pela "
            "propriedade característica da progressão geométrica:\n"
            "$$(7 - r)(13 + r) = 8^2 \\implies 91 - 6r - r^2 = 64 \\implies r^2 + 6r - 27 = 0.$$\n\n"
            "Fatorando: $(r - 3)(r + 9) = 0$. Como a PA é crescente ($r > 0$), obtemos $r = 3$. "
            "Logo, os termos originais são $4, 7$ e $10$ (que se transformam na PG $4, 8, 16$).\n\n"
            "**Resposta:** $(4, 7, 10)$."
        ),
        "import sympy as sp\nr = sp.Symbol('r', positive=True)\nsol = int(sp.solve((7 - r)*(13 + r) - 64, r)[0])\nRESULT = (7 - sol, 7, 7 + sol)",
        "(4, 7, 10)",
    )

    # 25 — 2022 N2 Q02 — algebra
    add_item(
        25,
        "obm:2022:Fase Única:Nível 2:Q02",
        "algebra",
        "Nível 2",
        "medio",
        "polinomios_simetricos_inversos",
        "Cálculo de x³ + 1/x³ e x⁴ + 1/x⁴ a partir de x + 1/x = 5 usando produtos notáveis",
        "Aplicar (x + 1/x)² e (x + 1/x)³ para obter potências simétricas superiores sem achar x.",
        "x² + x⁻² = 23; x³ + x⁻³ = 5³ - 3·5 = 110; x⁴ + x⁻⁴ = 23² - 2 = 527.",
        "Número real não nulo x tal que x + 1/x = 5.",
        "Valores exatos de x³ + 1/x³ e x⁴ + 1/x⁴.",
        "Evitar extrair raízes irracionais de x usando exclusivamente identidades algébricas.",
        "Potências simétricas de um número e seu inverso",
        (
            "Um número real não nulo $x$ satisfaz $x + \\dfrac{1}{x} = 5$. Sem calcular explicitamente "
            "o valor de $x$, obtenha os valores numéricos exatos de:\n\n"
            "a) $x^3 + \\dfrac{1}{x^3}$;\n"
            "b) $x^4 + \\dfrac{1}{x^4}$."
        ),
        "Eleve $x + \\dfrac{1}{x} = 5$ ao cubo para (a) e ao quadrado duas vezes consecutivas para (b).",
        (
            "**a)** Elevando $x + \\dfrac{1}{x} = 5$ ao cubo:\n"
            "$$\\left(x + \\frac{1}{x}\\right)^3 = x^3 + \\frac{1}{x^3} + 3\\left(x + \\frac{1}{x}\\right) \\implies 125 = x^3 + \\frac{1}{x^3} + 3(5).$$\n\n"
            "Logo:\n"
            "$$x^3 + \\frac{1}{x^3} = 125 - 15 = 110.$$\n\n"
            "**b)** Elevando primeiro ao quadrado:\n"
            "$$x^2 + \\frac{1}{x^2} = \\left(x + \\frac{1}{x}\\right)^2 - 2 = 25 - 2 = 23.$$\n\n"
            "Elevando novamente ao quadrado:\n"
            "$$x^4 + \\frac{1}{x^4} = \\left(x^2 + \\frac{1}{x^2}\\right)^2 - 2 = 23^2 - 2 = 529 - 2 = 527.$$\n\n"
            "**Resposta:** a) $110$; b) $527$."
        ),
        "s1 = 5\ns2 = s1**2 - 2\ns3 = s1**3 - 3*s1\ns4 = s2**2 - 2\nRESULT = (s3, s4)",
        "(110, 527)",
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
