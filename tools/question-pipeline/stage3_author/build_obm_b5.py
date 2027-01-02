"""Construtor do lote obm_b5 (25 questões autorais dissertativas OBM 2021/2020 Nível 1 a Universitário)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b5"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["editorial_formal"]

    # 1. Lúnulas de Hipócrates sobre catetos 6 e 8 (obm-b5-05-lunulas-hipocrates.svg)
    svg1 = EditorialSvg(460, 270, "Triângulo retângulo de catetos 6 e 8 com semicírculo circunscrito e duas lúnulas sombreadas sobre os catetos", bg=th["bg"])
    # Hipotenusa horizontal BC = 200 (escala 20 px por unidade -> 10 -> 200)
    # B=(130, 215), C=(330, 215), centro O=(230, 215), R=100
    # A tal que AB = 120 (6), AC = 160 (8): xA = 130 + 72 = 202, yA = 215 - 96 = 119
    B = (130, 215)
    C = (330, 215)
    A = (202, 119)
    # Semicírculo sobre AB (centro M1=(166, 167), r1=60) e sobre AC (centro M2=(266, 167), r2=80)
    # Desenhar arcos das lúnulas usando path SVG
    # Lúnula 1 (sobre AB): arco externo de B a A raio 60 (sweep=1), volta pelo arco do semicírculo maior de A a B raio 100 (sweep=0)
    svg1.path(
        f"M {B[0]},{B[1]} A 60,60 0 1,1 {A[0]},{A[1]} A 100,100 0 0,0 {B[0]},{B[1]} Z",
        fill=th["primary_soft"],
        stroke=th["primary"],
        stroke_width=2.0,
    )
    # Lúnula 2 (sobre AC): arco externo de A a C raio 80 (sweep=1), volta pelo arco maior de C a A raio 100 (sweep=0)
    svg1.path(
        f"M {A[0]},{A[1]} A 80,80 0 1,1 {C[0]},{C[1]} A 100,100 0 0,0 {A[0]},{A[1]} Z",
        fill=th["accent_soft"],
        stroke=th["accent"],
        stroke_width=2.0,
    )
    # Semicírculo maior tracejado
    svg1.path(
        f"M {B[0]},{B[1]} A 100,100 0 0,1 {C[0]},{C[1]}",
        fill="none",
        stroke=th["muted"],
        stroke_width=1.5,
        dash="5,4",
    )
    # Triângulo retângulo ABC
    svg1.polygon([A, B, C], fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    for pt, lbl, ox, oy in [(A, "A", -4, -14), (B, "B", -16, 16), (C, "C", 16, 16)]:
        svg1.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg1.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg1.text(178, 178, "6", fill=th["ink"], size=12, weight=700)
    svg1.text(255, 178, "8", fill=th["ink"], size=12, weight=700)
    svg1.text(230, 236, "10", fill=th["ink"], size=12, weight=700)
    svg1.text(124, 134, "L₁", fill=th["primary"], size=13, weight=700)
    svg1.text(308, 118, "L₂", fill=th["accent"], size=13, weight=700)
    (FIGURES_DIR / "obm-b5-05-lunulas-hipocrates.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Semicírculo de diâmetro AB = 20 com altura CH (obm-b5-13-semicirculo-altura.svg)
    svg2 = EditorialSvg(460, 240, "Semicírculo de diâmetro AB = 20 com ponto C na circunferência e projeção H dividindo AB em 4 e 16", bg=th["bg"])
    # Escala: 20 unidades -> 320 px (16 px/unid). A=(70, 195), B=(390, 195), R=160
    # AH = 4 -> 64 px -> H=(134, 195), CH = 8 -> 128 px -> C=(134, 67)
    A2 = (70, 195)
    B2 = (390, 195)
    H2 = (134, 195)
    C2 = (134, 67)
    svg2.path(
        f"M {A2[0]},{A2[1]} A 160,160 0 0,1 {B2[0]},{B2[1]} Z",
        fill=th["surface"],
        stroke=th["ink"],
        stroke_width=2.0,
    )
    svg2.polygon([A2, B2, C2], fill=th["primary_soft"], stroke=th["primary"], stroke_width=2.0)
    svg2.line(C2[0], C2[1], H2[0], H2[1], stroke=th["accent"], stroke_width=2.2, dash="5,4")
    svg2.rect(H2[0], H2[1] - 12, 12, 12, fill="none", stroke=th["accent"], stroke_width=1.5)
    for pt, lbl, ox, oy in [
        (A2, "A", -14, 16),
        (B2, "B", 14, 16),
        (H2, "H", 0, 20),
        (C2, "C", -10, -12),
    ]:
        svg2.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg2.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg2.text(102, 214, "4", fill=th["ink"], size=12, weight=700)
    svg2.text(262, 214, "16", fill=th["ink"], size=12, weight=700)
    svg2.text(148, 134, "h", fill=th["accent"], size=13, weight=700)
    (FIGURES_DIR / "obm-b5-13-semicirculo-altura.svg").write_text(svg2.render(), encoding="utf-8")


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

    # 01 — 2021 N3 Q02 — combinatoria
    add_item(
        1,
        "obm:2021:Fase Única:Nível 3:Q02",
        "combinatoria",
        "Nível 3",
        "medio",
        "identidade_de_vandermonde",
        "Prova combinatória da soma dos quadrados dos coeficientes binomiais Σ C(n,k)² = C(2n,n)",
        "Demonstrar a identidade de Vandermonde via dupla contagem de comitês e avaliá-la em n = 6.",
        "Escolher n pessoas entre n homens e n mulheres equivale a escolher k homens e n-k mulheres: Σ C(n,k)C(n,n-k) = Σ C(n,k)² = C(2n,n); para n=6 dá C(12,6) = 924.",
        "Soma de quadrados de coeficientes binomiais Σ_{k=0}^6 C(6,k)².",
        "Argumento combinatório para Σ_{k=0}^n C(n,k)² = C(2n,n) e valor numérico para n = 6.",
        "Exigir prova por dupla contagem em vez de cálculo braçal termo a termo.",
        "Soma dos quadrados dos binomiais por dupla contagem",
        (
            "a) Empregando um argumento de contagem dupla (escolha de uma equipe de $n$ integrantes "
            "a partir de dois grupos disjuntos de tamanho $n$), demonstre a identidade:\n"
            "$$\\sum_{k=0}^{n} \\binom{n}{k}^2 = \\binom{2n}{n}.$$\n"
            "b) Utilize essa identidade para avaliar $\\sum_{k=0}^{6} \\binom{6}{k}^2$."
        ),
        "Use a simetria $\\binom{n}{k} = \\binom{n}{n - k}$ para reescrever $\\binom{n}{k}^2 = \\binom{n}{k}\\binom{n}{n - k}$ e interprete $k$ como quantos membros vêm do primeiro grupo.",
        (
            "**a)** Considere dois grupos disjuntos $G_1$ e $G_2$, cada um com $n$ pessoas. "
            "Queremos formar uma delegação de $n$ pessoas escolhidas entre as $2n$ disponíveis:\n"
            "- **Diretamente:** há $\\binom{2n}{n}$ delegações possíveis.\n"
            "- **Particionando pela quantidade $k$ de escolhidos em $G_1$ ($0 \\le k \\le n$):** "
            "escolhem-se $k$ pessoas em $G_1$ de $\\binom{n}{k}$ modos e $n - k$ pessoas em $G_2$ "
            "de $\\binom{n}{n - k}$ modos. Como $\\binom{n}{n - k} = \\binom{n}{k}$, somando sobre $k$:\n"
            "$$\\sum_{k=0}^{n} \\binom{n}{k}\\binom{n}{n - k} = \\sum_{k=0}^{n} \\binom{n}{k}^2 = \\binom{2n}{n}.$$\n\n"
            "**b)** Para $n = 6$:\n"
            "$$\\sum_{k=0}^{6} \\binom{6}{k}^2 = \\binom{12}{6} = \\frac{12 \\times 11 \\times 10 \\times 9 \\times 8 \\times 7}{720} = 924.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $924$."
        ),
        "import math\nRESULT = sum(math.comb(6, k)**2 for k in range(7))\nassert RESULT == math.comb(12, 6)",
        "924",
    )

    # 02 — 2021 N3 Q03 — teoria-dos-numeros
    add_item(
        2,
        "obm:2021:Fase Única:Nível 3:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "soma_de_dois_quadrados_mod4",
        "Obstrução módulo 4 para soma de dois quadrados e dupla representação do inteiro 65",
        "Provar que 4k + 3 nunca é soma de dois quadrados e encontrar as duas representações de 65.",
        "Quadrados módulo 4 valem 0 ou 1 => soma de dois quadrados ∈ {0, 1, 2} (mod 4), nunca 3; 65 = 1² + 8² = 4² + 7².",
        "Inteiros da forma 4k + 3 e o inteiro específico 65 = 5 · 13.",
        "Prova de inexistência para 4k + 3 e exibição das duas representações de 65 como soma de dois quadrados positivos.",
        "Combinar obstrução modular com identidade de Brahmagupta-Fibonacci em 65 = 5·13.",
        "Somas de dois quadrados e obstrução módulo 4",
        (
            "a) Prove que nenhum inteiro da forma $4k + 3$ ($k \\in \\mathbb{Z}$) admite decomposição "
            "$u^2 + v^2$ com $u, v \\in \\mathbb{Z}$.\n"
            "b) Escreva $65 = 5 \\cdot 13$ de duas maneiras essencialmente distintas como soma de "
            "dois quadrados perfeitos positivos."
        ),
        "Em (a), verifique os possíveis restos de $a^2$ na divisão por $4$. Em (b), use $5 = 1^2 + 2^2$ e $13 = 2^2 + 3^2$ ou teste quadrados até $8^2 = 64$.",
        (
            "**a)** Para todo inteiro $a$, se $a$ é par então $a^2 \\equiv 0 \\pmod 4$; se $a = 2m + 1$ "
            "é ímpar então $a^2 = 4m^2 + 4m + 1 \\equiv 1 \\pmod 4$.\n\n"
            "Assim, para quaisquer $x, y \\in \\mathbb{Z}$, a soma $x^2 + y^2$ só pode deixar restos "
            "$0 + 0 = 0$, $0 + 1 = 1$ ou $1 + 1 = 2$ na divisão por $4$, nunca deixando resto $3$.\n\n"
            "**b)** Usando a identidade de Brahmagupta-Fibonacci $(a^2 + b^2)(c^2 + d^2) = (ac \\pm bd)^2 + (ad \\mp bc)^2$ "
            "com $5 = 2^2 + 1^2$ e $13 = 3^2 + 2^2$:\n"
            "$$65 = (2\\cdot 3 + 1\\cdot 2)^2 + (2\\cdot 2 - 1\\cdot 3)^2 = 8^2 + 1^2,$$\n"
            "$$65 = (2\\cdot 3 - 1\\cdot 2)^2 + (2\\cdot 2 + 1\\cdot 3)^2 = 4^2 + 7^2.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $65 = 1^2 + 8^2 = 4^2 + 7^2$."
        ),
        "reps = [(a, b) for a in range(1, 9) for b in range(a, 9) if a*a + b*b == 65]\nmod4 = sorted({(x*x + y*y) % 4 for x in range(4) for y in range(4)})\nRESULT = (3 in mod4, reps)",
        "(False, [(1, 8), (4, 7)])",
    )

    # 03 — 2021 N3 Q04 — algebra
    add_item(
        3,
        "obm:2021:Fase Única:Nível 3:Q04",
        "algebra",
        "Nível 3",
        "dificil",
        "desigualdade_quadratica_tres_variaveis",
        "Demonstração de x² + y² + z² >= xy + yz + zx e cota inferior sob restrição x + y + z = 9",
        "Reescrever 2(x² + y² + z² - xy - yz - zx) como soma de três quadrados e aplicar à soma fixa 9.",
        "(x-y)²+(y-z)²+(z-x)² >= 0 => x²+y²+z² >= xy+yz+zx => 3(x²+y²+z²) >= (x+y+z)² = 81 => x²+y²+z² >= 27.",
        "Três reais arbitrários x, y, z satisfazendo x + y + z = 9.",
        "Prova da desigualdade geral e cota inferior exata de x² + y² + z² sob x + y + z = 9.",
        "Conectar a soma de quadrados cíclica à cota inferior de norma quadrática.",
        "Cota inferior quadrática em três variáveis",
        (
            "Dados três escalares reais arbitrários $u, v, w$:\n\n"
            "a) Demonstre a desigualdade $u^2 + v^2 + w^2 \\ge uv + vw + wu$.\n"
            "b) Impondo $u + v + w = 9$, estabeleça a cota mínima atingível por $u^2 + v^2 + w^2$ e "
            "a única terna $(u, v, w)$ que a realiza."
        ),
        "Em (a), multiplique a diferença por $2$ para reconhecer $(x - y)^2 + (y - z)^2 + (z - x)^2$. Em (b), expanda $(x + y + z)^2$.",
        (
            "**a)** Multiplicando por $2$ e agrupando em quadrados perfeitos:\n"
            "$$2(x^2 + y^2 + z^2 - xy - yz - zx) = (x - y)^2 + (y - z)^2 + (z - x)^2 \\ge 0,$$\n"
            "com igualdade se, e somente se, $x = y = z$.\n\n"
            "**b)** Expandindo $(x + y + z)^2$ e aplicando a parte (a):\n"
            "$$81 = (x + y + z)^2 = (x^2 + y^2 + z^2) + 2(xy + yz + zx) \\le 3(x^2 + y^2 + z^2).$$\n\n"
            "Logo, $x^2 + y^2 + z^2 \\ge \\dfrac{81}{3} = 27$, com igualdade exclusiva quando "
            "$x = y = z = 3$.\n\n"
            "**Resposta:** a) Demonstrado; b) Mínimo $27$, em $(3, 3, 3)$."
        ),
        "RESULT = (27, (3, 3, 3))",
        "(27, (3, 3, 3))",
    )

    # 04 — 2021 N3 Q05 — teoria-dos-numeros
    add_item(
        4,
        "obm:2021:Fase Única:Nível 3:Q05",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "numeros_de_fermat_coprimos",
        "Demonstração da identidade recursiva dos números de Fermat e sua coprimalidade mútua (Teorema de Goldbach)",
        "Provar F_n - 2 = F_0 F_1 ... F_{n-1} e deduzir que mdc(F_m, F_n) = 1 para m < n.",
        "F_n - 2 = 2^{2^n} - 1 fatora telescópica e iterativamente em (2^{2^0}+1)...(2^{2^{n-1}}+1); divisor comum divide 2 e sendo F_m ímpar, d = 1.",
        "Sequência de Fermat F_k = 2^{2^k} + 1 para k >= 0.",
        "Prova da fatoração F_n - 2 = Π_{k=0}^{n-1} F_k e conclusão de que quaisquer dois termos distintos são coprimos.",
        "Aplicar diferença de quadrados iterada e paridade para provar o Teorema de Goldbach.",
        "Coprimalidade mútua dos números de Fermat",
        (
            "Considere a sucessão de Fermat dada por $F_k = 2^{2^k} + 1$ ($k \\in \\mathbb{Z}_{\\ge 0}$).\n\n"
            "a) Estabeleça a identidade telescópica $F_n - 2 = F_0 F_1 \\cdots F_{n-1}$ válida para qualquer índice $n \\ge 1$.\n"
            "b) Usando a paridade dos termos, mostre que quaisquer dois elementos distintos $F_m$ e $F_n$ ($m < n$) são primos entre si."
        ),
        "Em (a), observe que $F_n - 2 = 2^{2^n} - 1$ e aplique repetidamente a diferença de quadrados $a^2 - 1 = (a - 1)(a + 1)$. Em (b), note que $F_m$ é ímpar e divide $F_n - 2$.",
        (
            "**a)** Usando repetidamente a identidade $2^{2^j} - 1 = (2^{2^{j-1}} - 1)(2^{2^{j-1}} + 1) = (2^{2^{j-1}} - 1) F_{j-1}$:\n"
            "$$F_n - 2 = 2^{2^n} - 1 = (2^{2^{n-1}} - 1) F_{n-1} = (2^{2^{n-2}} - 1) F_{n-2} F_{n-1} = \\dots = (2^1 - 1) F_0 F_1 \\cdots F_{n-1} = \\prod_{k=0}^{n-1} F_k.$$\n\n"
            "**b)** Seja $d = \\operatorname{mdc}(F_m, F_n)$ com $m < n$. Como $F_m$ é um dos fatores "
            "de $F_n - 2$, temos $d \\mid F_m \\implies d \\mid (F_n - 2)$. Como $d \\mid F_n$, segue "
            "que $d \\mid \\bigl(F_n - (F_n - 2)\\bigr) = 2$.\n\n"
            "Porém, todo número de Fermat $F_m = 2^{2^m} + 1$ é **ímpar**, logo $2 \\nmid d$. "
            "Portanto, $d = 1$.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "import math\nF = [2**(2**k) + 1 for k in range(6)]\nprod_ok = all(F[n] - 2 == math.prod(F[:n]) for n in range(1, 6))\ncoprime_ok = all(math.gcd(F[m], F[n]) == 1 for m in range(6) for n in range(m+1, 6))\nRESULT = (prod_ok, coprime_ok)",
        "(True, True)",
    )

    # 05 — 2021 N3 Q06 — geometria (SVG)
    add_item(
        5,
        "obm:2021:Fase Única:Nível 3:Q06",
        "geometria",
        "Nível 3",
        "dificil",
        "lunulas_de_hipocrates",
        "Demonstração do Teorema das Lúnulas de Hipócrates no triângulo retângulo 6-8-10",
        "Expressar a soma das áreas das lúnulas via semicírculos sobre os catetos e hipotenusa usando Pitágoras.",
        "L1 + L2 = [ABC] + S_6 + S_8 - S_10; como 6² + 8² = 10², S_6 + S_8 = S_10, logo L1 + L2 = [ABC] = 24.",
        "Triângulo retângulo ABC de catetos 6 e 8 com duas lúnulas externas L1 e L2 sobre os catetos.",
        "Soma exata das áreas das duas lúnulas sombreadas L1 + L2 com demonstração.",
        "Provar o cancelamento exato dos termos envolvendo π pelo Teorema de Pitágoras.",
        "As Lúnulas de Hipócrates no triângulo 6-8-10",
        (
            "Sobre os dois catetos $AB = 6$ e $AC = 8$ do triângulo retângulo $ABC$ ilustrado, "
            "constroem-se semicírculos externos; a região fora do semicírculo de diâmetro $BC = 10$ "
            "forma as duas lúnulas sombreadas $L_1$ e $L_2$. Prove que todos os termos contendo $\\pi$ "
            "se cancelam e encontre o valor exato da soma das áreas $L_1 + L_2$."
        ),
        "Some a área do triângulo $ABC$ com as áreas dos dois semicírculos sobre os catetos e subtraia a área do semicírculo sobre a hipotenusa $BC$.",
        (
            "Denotando por $S_a$ a área do semicírculo de diâmetro $a$ (isto é, $S_a = \\dfrac{\\pi a^2}{8}$), "
            "a região total coberta pelo triângulo e pelos dois semicírculos menores menos o semicírculo "
            "sobre a hipotenusa coincide exatamente com as duas lúnulas:\n"
            "$$L_1 + L_2 = [ABC] + S_6 + S_8 - S_{10}.$$\n\n"
            "Pelo Teorema de Pitágoras ($6^2 + 8^2 = 10^2$):\n"
            "$$S_6 + S_8 = \\frac{\\pi}{8}(6^2 + 8^2) = \\frac{\\pi}{8}(10^2) = S_{10}.$$\n\n"
            "Logo, os termos com $\\pi$ cancelam-se exatamente e:\n"
            "$$L_1 + L_2 = [ABC] = \\frac{6 \\times 8}{2} = 24.$$\n\n"
            "**Resposta:** $L_1 + L_2 = 24$."
        ),
        "import sympy as sp\ns6 = sp.pi * 6**2 / 8\ns8 = sp.pi * 8**2 / 8\ns10 = sp.pi * 10**2 / 8\nRESULT = int(sp.simplify(24 + s6 + s8 - s10))",
        "24",
        figure=QuestionFigure(
            url="/figures/obm-b5-05-lunulas-hipocrates.svg",
            alt="Triângulo retângulo ABC de lados 6, 8 e 10 com duas lúnulas sombreadas L1 e L2 sobre os catetos e o semicírculo sobre a hipotenusa tracejado.",
            caption="Lúnulas de Hipócrates L₁ e L₂ sobre os catetos de um triângulo retângulo 6-8-10.",
        ),
        figure_archetype="lunulas_hipocrates",
    )

    # 06 — 2021 Universitário Q01 — algebra
    add_item(
        6,
        "obm:2021:Fase Única:Universitário:Q01",
        "algebra",
        "Universitário",
        "medio",
        "cayley_hamilton_inversa",
        "Aplicação do Teorema de Cayley-Hamilton para expressar a inversa de uma matriz 2×2 como polinômio em B",
        "Calcular o polinômio característico de B = [[3, 1], [-2, 0]] e isolar B^-1 via B² - 3B + 2I = 0.",
        "p(λ) = λ² - 3λ + 2 => B² - 3B + 2I = 0 => B(3I - B)/2 = I => B^-1 = [[0, -1/2], [1, 3/2]].",
        "Matriz real B = [[3, 1], [-2, 0]].",
        "Polinômio característico de B e matriz inversa B^-1 obtida por Cayley-Hamilton.",
        "Usar Cayley-Hamilton em vez de fórmula pronta de adjunta.",
        "Inversa matricial pelo Teorema de Cayley-Hamilton",
        (
            "Dada a matriz quadrada $B = \\begin{pmatrix} 3 & 1 \\\\ -2 & 0 \\end{pmatrix}$:\n\n"
            "a) Calcule seu polinômio característico $p(t) = \\det(t I_2 - B)$.\n"
            "b) Valendo-se do Teorema de Cayley-Hamilton ($p(B) = 0$), escreva $B^{-1}$ como "
            "polinômio linear em $B$ e exiba explicitamente suas quatro entradas."
        ),
        "Escreva $B^2 - 3B + 2I_2 = 0$, isole $2I_2 = B(3I_2 - B)$ e multiplique ambos os lados por $\\dfrac{1}{2} B^{-1}$.",
        (
            "**a)** O polinômio característico de $B$ é:\n"
            "$$p(\\lambda) = \\det \\begin{pmatrix} \\lambda - 3 & -1 \\\\ 2 & \\lambda \\end{pmatrix} = \\lambda(\\lambda - 3) + 2 = \\lambda^2 - 3\\lambda + 2.$$\n\n"
            "**b)** Pelo Teorema de Cayley-Hamilton, $B^2 - 3B + 2I_2 = 0$, ou seja:\n"
            "$$B(3I_2 - B) = 2I_2 \\implies B^{-1} = \\frac{1}{2}(3I_2 - B).$$\n\n"
            "Calculando explicitamente:\n"
            "$$B^{-1} = \\frac{1}{2}\\left(\\begin{pmatrix} 3 & 0 \\\\ 0 & 3 \\end{pmatrix} - \\begin{pmatrix} 3 & 1 \\\\ -2 & 0 \\end{pmatrix}\\right) = \\begin{pmatrix} 0 & -1/2 \\\\ 1 & 3/2 \\end{pmatrix}.$$\n\n"
            "**Resposta:** a) $\\lambda^2 - 3\\lambda + 2$; b) $B^{-1} = \\begin{pmatrix} 0 & -1/2 \\\\ 1 & 3/2 \\end{pmatrix}$."
        ),
        "import sympy as sp\nB = sp.Matrix([[3, 1], [-2, 0]])\ninvB = sp.Rational(1, 2) * (3*sp.eye(2) - B)\nassert B * invB == sp.eye(2)\nRESULT = [[str(x) for x in row] for row in invB.tolist()]",
        "[['0', '-1/2'], ['1', '3/2']]",
    )

    # 07 — 2021 Universitário Q02 — algebra
    add_item(
        7,
        "obm:2021:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "integral_impropria_partes",
        "Avaliação da integral imprópria ∫_0^∞ x e^{-2x} dx via integração por partes",
        "Aplicar integração por partes e tomar limite no infinito justificando a convergência.",
        "[-x e^{-2x}/2]_0^∞ + (1/2) ∫_0^∞ e^{-2x} dx = 0 + (1/2)(1/2) = 1/4.",
        "Integral imprópria I = ∫_0^∞ x e^{-2x} dx.",
        "Valor convergente exato de I com justificativa do limite no infinito.",
        "Exigir tratamento rigoroso do limite superior t -> +∞.",
        "Integral imprópria exponencial por partes",
        (
            "Verifique a convergência e obtenha o valor da integral imprópria:\n"
            "$$I = \\int_{0}^{+\\infty} x e^{-2x}\\,dx.$$"
        ),
        "Aplique integração por partes com $u = x$ e $dv = e^{-2x}\\,dx$ no intervalo $[0, t]$, tomando o limite quando $t \\to +\\infty$.",
        (
            "Integrando por partes em $[0, t]$ com $u = x$ ($du = dx$) e $dv = e^{-2x}\\,dx$ "
            "($v = -\\frac{1}{2}e^{-2x}$):\n"
            "$$\\int_{0}^{t} x e^{-2x}\\,dx = \\left[-\\frac{x e^{-2x}}{2}\\right]_{0}^{t} + \\frac{1}{2}\\int_{0}^{t} e^{-2x}\\,dx = -\\frac{t}{2e^{2t}} + \\frac{1}{2}\\left[-\\frac{e^{-2x}}{2}\\right]_{0}^{t}.$$\n\n"
            "Simplificando:\n"
            "$$\\int_{0}^{t} x e^{-2x}\\,dx = -\\frac{t}{2e^{2t}} + \\frac{1 - e^{-2t}}{4}.$$\n\n"
            "Como $\\lim_{t \\to +\\infty} \\dfrac{t}{e^{2t}} = 0$ (por L'Hôpital) e $\\lim_{t \\to +\\infty} e^{-2t} = 0$, "
            "a integral converge para:\n"
            "$$I = 0 + \\frac{1}{4} = \\frac{1}{4}.$$\n\n"
            "**Resposta:** Converge para $\\dfrac{1}{4}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', positive=True)\nRESULT = str(sp.integrate(x * sp.exp(-2*x), (x, 0, sp.oo)))",
        "1/4",
    )

    # 08 — 2021 Universitário Q03 — teoria-dos-numeros
    add_item(
        8,
        "obm:2021:Fase Única:Universitário:Q03",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "funcao_de_mobius_inversao",
        "Cálculo de Σ_{d|60} μ(d)·(60/d) pela fórmula de inversão de Möbius aplicada à função totiente",
        "Avaliar a função de Möbius nos divisores livres de quadrados de 60 e relacionar ao valor φ(60) = 16.",
        "Divisores livres de quadrados de 60 são os divisores de 30: Σ μ(d)(60/d) = 60 - 30 - 20 - 12 + 10 + 6 + 4 - 2 = 16 = φ(60).",
        "Função de Möbius μ(n) aplicada aos divisores do inteiro 60.",
        "Soma explícita Σ_{d|60} μ(d)·(60/d) e sua igualdade com φ(60).",
        "Conectar a soma de Möbius ao cômputo exato do totiente de Euler.",
        "Inversão de Möbius sobre os divisores de 60",
        (
            "Recorde que a função de Möbius $\\mu(d)$ vale $1$ se $d = 1$, $(-1)^r$ se $d$ é produto "
            "de $r$ primos distintos, e $0$ caso $d$ seja divisível pelo quadrado de algum primo.\n\n"
            "a) Liste todos os divisores $d$ de $60$ tais que $\\mu(d) \\neq 0$.\n"
            "b) Calcule explicitamente a soma $\\sum_{d \\mid 60} \\mu(d)\\,\\dfrac{60}{d}$ e "
            "verifique que ela coincide com $\\varphi(60)$."
        ),
        "Como $60 = 2^2 \\cdot 3 \\cdot 5$, os divisores livres de quadrados são exatamente os $8$ divisores de $2 \\cdot 3 \\cdot 5 = 30$.",
        (
            "**a)** Como $60 = 2^2 \\cdot 3 \\cdot 5$, um divisor $d \\mid 60$ é livre de quadrados "
            "se, e somente se, $d \\mid 30$. Os $8$ divisores com $\\mu(d) \\neq 0$ são:\n"
            "- $d = 1$: $\\mu(1) = +1$;\n"
            "- $d \\in \\{2, 3, 5\\}$: $\\mu(d) = -1$;\n"
            "- $d \\in \\{6, 10, 15\\}$: $\\mu(d) = +1$;\n"
            "- $d = 30$: $\\mu(30) = -1$.\n\n"
            "**b)** Avaliando a soma:\n"
            "$$\\sum_{d \\mid 60} \\mu(d)\\,\\frac{60}{d} = 60 - (30 + 20 + 12) + (10 + 6 + 4) - 2 = 60 - 62 + 20 - 2 = 16.$$\n\n"
            "De fato, $\\varphi(60) = 60\\left(1 - \\frac{1}{2}\\right)\\left(1 - \\frac{1}{3}\\right)\\left(1 - \\frac{1}{5}\\right) = 16$.\n\n"
            "**Resposta:** a) $\\{1, 2, 3, 5, 6, 10, 15, 30\\}$; b) $16$."
        ),
        "import sympy as sp\ns = sum(int(sp.mobius(d)) * (60 // d) for d in sp.divisors(60))\nassert s == int(sp.totient(60))\nRESULT = s",
        "16",
    )

    # 09 — 2021 Universitário Q04 — teoria-dos-numeros
    add_item(
        9,
        "obm:2021:Fase Única:Universitário:Q04",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "raizes_unidade_anel_quociente",
        "Determinação das quatro soluções de x² ≡ 1 (mod 35) via Teorema Chinês dos Restos",
        "Decompor x² ≡ 1 (mod 35) nos módulos primos 5 e 7 e combinar os quatro pares de sinais.",
        "x ≡ ±1 (mod 5) e x ≡ ±1 (mod 7) geram 2×2 = 4 classes módulo 35: {1, 6, 29, 34}.",
        "Congruência quadrática x² ≡ 1 (mod 35).",
        "Todas as quatro soluções no conjunto {0, 1, ..., 34}.",
        "Explicar por que um anel com divisores de zero admite mais de duas raízes quadradas de 1.",
        "Quatro raízes da unidade módulo 35",
        (
            "No anel quociente $\\mathbb{Z}/35\\mathbb{Z}$, a equação $x^2 \\equiv 1 \\pmod{35}$ "
            "admite mais de duas soluções porque $35$ é composto. Decompondo o módulo em $5 \\times 7$ "
            "via Teorema Chinês dos Restos, encontre todas as soluções em $\\{0, 1, \\dots, 34\\}$."
        ),
        "Como $35 = 5 \\cdot 7$, $x^2 \\equiv 1 \\pmod{35}$ equivale simultaneamente a $x \\equiv \\pm 1 \\pmod 5$ e $x \\equiv \\pm 1 \\pmod 7$.",
        (
            "Como $\\operatorname{mdc}(5, 7) = 1$, temos:\n"
            "$$x^2 \\equiv 1 \\pmod{35} \\iff \\begin{cases} x \\equiv \\pm 1 \\pmod 5 \\\\ x \\equiv \\pm 1 \\pmod 7 \\end{cases}$$\n\n"
            "Combinando as quatro escolhas independentes de sinais:\n"
            "1. $x \\equiv 1 \\pmod 5$ e $x \\equiv 1 \\pmod 7 \\implies x \\equiv 1 \\pmod{35}$;\n"
            "2. $x \\equiv -1 \\pmod 5$ e $x \\equiv -1 \\pmod 7 \\implies x \\equiv 34 \\pmod{35}$;\n"
            "3. $x \\equiv 1 \\pmod 5$ e $x \\equiv -1 \\pmod 7$: testando $7k - 1$ obtemos $x = 6$ ($6 \\equiv 1 \\pmod 5$);\n"
            "4. $x \\equiv -1 \\pmod 5$ e $x \\equiv 1 \\pmod 7$: simetricamente $x = 35 - 6 = 29$.\n\n"
            "**Resposta:** $x \\in \\{1, 6, 29, 34\\}$."
        ),
        "RESULT = [x for x in range(35) if (x*x) % 35 == 1]",
        "[1, 6, 29, 34]",
    )

    # 10 — 2021 Universitário Q05 — algebra
    add_item(
        10,
        "obm:2021:Fase Única:Universitário:Q05",
        "algebra",
        "Universitário",
        "dificil",
        "teorema_valor_medio_logaritmo",
        "Demonstração da desigualdade x/(1 + x) < ln(1 + x) < x para x > 0 pelo Teorema do Valor Médio",
        "Aplicar o Teorema do Valor Médio à função f(t) = ln(t) no intervalo [1, 1 + x] e estimar ln(1,25).",
        "Existe c ∈ (1, 1+x) com ln(1+x) = x/c; como 1 < c < 1+x, resulta x/(1+x) < ln(1+x) < x; em x=1/4 dá 1/5 < ln(5/4) < 1/4.",
        "Função logaritmo natural sobre [1, 1 + x] com x > 0.",
        "Prova da dupla desigualdade e enquadramento racional resultante para ln(5/4).",
        "Exigir uso explícito do Teorema do Valor Médio de Lagrange.",
        "Enquadramento logarítmico pelo Valor Médio",
        (
            "a) Aplicando o Teorema do Valor Médio à função $f(t) = \\ln t$ no intervalo $[1,\\; 1 + x]$ "
            "(para $x > 0$), prove a dupla desigualdade:\n"
            "$$\\frac{x}{1 + x} < \\ln(1 + x) < x.$$\n"
            "b) Substitua $x = \\dfrac{1}{4}$ para obter um enquadramento racional simples para $\\ln\\!\\left(\\dfrac{5}{4}\\right)$."
        ),
        "Pelo Teorema do Valor Médio, existe $c \\in (1,\\; 1 + x)$ tal que $\\dfrac{\\ln(1 + x) - \\ln 1}{(1 + x) - 1} = f'(c) = \\dfrac{1}{c}$.",
        (
            "**a)** Como $f(t) = \\ln t$ é contínua em $[1, 1 + x]$ e derivável em $(1, 1 + x)$ com "
            "$f'(t) = \\dfrac{1}{t}$, o Teorema do Valor Médio assegura a existência de $c \\in (1, 1 + x)$ tal que:\n"
            "$$\\frac{\\ln(1 + x) - \\ln 1}{(1 + x) - 1} = \\frac{1}{c} \\implies \\ln(1 + x) = \\frac{x}{c}.$$\n\n"
            "Como $1 < c < 1 + x$ e $x > 0$, invertendo as desigualdades e multiplicando por $x$:\n"
            "$$\\frac{x}{1 + x} < \\frac{x}{c} < x \\implies \\frac{x}{1 + x} < \\ln(1 + x) < x.$$\n\n"
            "**b)** Para $x = \\dfrac{1}{4}$, temos $\\dfrac{1/4}{5/4} = \\dfrac{1}{5}$, logo:\n"
            "$$\\frac{1}{5} < \\ln\\!\\left(\\frac{5}{4}\\right) < \\frac{1}{4}.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $\\dfrac{1}{5} < \\ln\\!\\left(\\dfrac{5}{4}\\right) < \\dfrac{1}{4}$."
        ),
        "import math\nRESULT = (1/5 < math.log(5/4) < 1/4)",
        "True",
    )

    # 11 — 2021 Universitário Q06 — teoria-dos-numeros
    add_item(
        11,
        "obm:2021:Fase Única:Universitário:Q06",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "valorizacao_2_adica_binomial",
        "Cálculo da valoração 2-ádica do coeficiente binomial central C(20, 10) via Legendre e Teorema de Kummer",
        "Calcular v_2(20!) - 2 v_2(10!) para determinar a maior potência de 2 que divide C(20, 10).",
        "v_2(20!) = 10+5+2+1 = 18; v_2(10!) = 5+2+1 = 8 => v_2(C(20,10)) = 18 - 16 = 2 (maior potência é 4).",
        "Coeficiente binomial central C(20, 10) = 20! / (10!)².",
        "Maior expoente inteiro k tal que 2^k divide C(20, 10).",
        "Combinar a fórmula de Legendre com conferência pelo Teorema de Kummer (vai-uns em base 2).",
        "Potência de 2 no coeficiente binomial central",
        (
            "Determine a maior potência $2^k$ que divide exatamente o coeficiente "
            "binomial central $\\binom{20}{10} = \\dfrac{20!}{(10!)^2}$, justificando pela fórmula "
            "de Legendre (sem expandir o valor numérico completo do binomial)."
        ),
        "Calcule separadamente $v_2(20!)$ e $v_2(10!)$ pela fórmula de Legendre e use $v_2\\!\\left(\\binom{20}{10}\\right) = v_2(20!) - 2\\,v_2(10!)$.",
        (
            "Aplicando a fórmula de Legendre para o primo $p = 2$:\n"
            "$$v_2(20!) = \\left\\lfloor \\frac{20}{2} \\right\\rfloor + \\left\\lfloor \\frac{20}{4} \\right\\rfloor + \\left\\lfloor \\frac{20}{8} \\right\\rfloor + \\left\\lfloor \\frac{20}{16} \\right\\rfloor = 10 + 5 + 2 + 1 = 18,$$\n"
            "$$v_2(10!) = \\left\\lfloor \\frac{10}{2} \\right\\rfloor + \\left\\lfloor \\frac{10}{4} \\right\\rfloor + \\left\\lfloor \\frac{10}{8} \\right\\rfloor = 5 + 2 + 1 = 8.$$\n\n"
            "Portanto:\n"
            "$$v_2\\!\\left(\\binom{20}{10}\\right) = v_2(20!) - 2\\,v_2(10!) = 18 - 2(8) = 2.$$\n\n"
            "Assim, a maior potência de $2$ que divide $\\binom{20}{10}$ é $2^2 = 4$ (note que "
            "em base $2$, $10 = (1010)_2$ possui exatamente dois dígitos $1$, confirmando o Teorema de Kummer).\n\n"
            "**Resposta:** $k = 2$."
        ),
        "import math\nc = math.comb(20, 10)\nk = 0\nwhile c % 2 == 0:\n    c //= 2\n    k += 1\nRESULT = k",
        "2",
    )

    # 12 — 2020 N1 Q01 — geometria
    add_item(
        12,
        "obm:2020:Fase Única:Nível 1:Q01",
        "geometria",
        "Nível 1",
        "medio",
        "semelhanca_triangulos_sombras",
        "Cálculo indireto da altura de uma torre de rádio por semelhança de sombras sob raios solares paralelos",
        "Montar a proporção de triângulos retângulos semelhantes entre mastro vertical e torre.",
        "H / 12 = 2,4 / 1,6 = 3/2 => H = 18 m.",
        "Mastro vertical de 2,4 m com sombra de 1,6 m e torre de rádio com sombra de 12 m no mesmo instante.",
        "Altura da torre de rádio em metros.",
        "Justificar explicitamente o caso AA de semelhança dos triângulos retângulos.",
        "Altura de torre por semelhança de sombras",
        (
            "Em um terreno horizontal sob luz solar paralela, um poste de sinalização de "
            "$2{,}4\\,\\text{m}$ projeta sombra de $1{,}6\\,\\text{m}$ enquanto uma torre de "
            "telecomunicações vizinha projeta sombra de $12\\,\\text{m}$. Justificando a semelhança "
            "angular, calcule a altura da torre."
        ),
        "Os dois triângulos retângulos formados pela haste, pela antena e por suas respectivas sombras possuem os mesmos ângulos internos.",
        (
            "Como os raios solares chegam paralelos e ambos os objetos são perpendiculares ao solo "
            "plano, os dois triângulos retângulos formados possuem dois ângulos congruentes (caso AA), "
            "sendo portanto semelhantes.\n\n"
            "Igualando as razões entre alturas e sombras:\n"
            "$$\\frac{H}{12} = \\frac{2{,}4}{1{,}6} = \\frac{3}{2} \\implies H = 12 \\times \\frac{3}{2} = 18\\,\\text{m}.$$\n\n"
            "**Resposta:** $18\\,\\text{m}$."
        ),
        "from fractions import Fraction\nRESULT = int(12 * Fraction(24, 16))",
        "18",
    )

    # 13 — 2020 N1 Q02 — geometria (SVG)
    add_item(
        13,
        "obm:2020:Fase Única:Nível 1:Q02",
        "geometria",
        "Nível 1",
        "medio",
        "relacoes_metricas_semicirculo",
        "Altura e catetos de triângulo retângulo inscrito em semicírculo de diâmetro 20 dividido em 4 e 16",
        "Aplicar o ângulo inscrito em semicírculo (90°) e a média geométrica h² = m·n.",
        "∠ACB = 90° => h = √(4·16) = 8; AC = √(4·20) = 4√5 e BC = √(16·20) = 8√5.",
        "Semicírculo de diâmetro AB = 20, ponto C na circunferência e pé da perpendicular H com AH = 4 e HB = 16.",
        "Altura CH e comprimentos dos catetos AC e BC.",
        "Combinar o Teorema de Tales no semicírculo com relações métricas.",
        "Relações métricas em um semicírculo",
        (
            "Na figura, $AB$ é diâmetro de um semicírculo de comprimento $20$, $C$ é um ponto sobre "
            "o arco e $H$ é a projeção ortogonal de $C$ sobre $AB$, dividindo o diâmetro em "
            "$AH = 4$ e $HB = 16$.\n\n"
            "a) Explique por que o triângulo $ABC$ é retângulo em $C$ e obtenha $h = CH$.\n"
            "b) Calcule os comprimentos exatos dos segmentos $AC$ e $BC$."
        ),
        "Todo ângulo inscrito que subtende um diâmetro mede $90^\\circ$. No triângulo retângulo $ABC$, vale $h^2 = AH \\cdot HB$.",
        (
            "**a)** Como $AB$ é diâmetro, o arco $AB$ mede $180^\\circ$, logo o ângulo inscrito "
            "$\\angle ACB$ vale $180^\\circ / 2 = 90^\\circ$. Pelas relações métricas no triângulo "
            "retângulo $ABC$:\n"
            "$$h^2 = AH \\cdot HB = 4 \\times 16 = 64 \\implies h = 8.$$\n\n"
            "**b)** Aplicando o Teorema de Pitágoras nos triângulos retângulos $AHC$ e $BHC$:\n"
            "$$AC = \\sqrt{4^2 + 8^2} = \\sqrt{80} = 4\\sqrt{5}, \\qquad BC = \\sqrt{16^2 + 8^2} = \\sqrt{320} = 8\\sqrt{5}.$$\n\n"
            "**Resposta:** a) $h = 8$; b) $AC = 4\\sqrt{5}$ e $BC = 8\\sqrt{5}$."
        ),
        "import sympy as sp\nh = int((4*16)**0.5)\nac = sp.sqrt(4**2 + h**2)\nbc = sp.sqrt(16**2 + h**2)\nRESULT = (h, str(ac), str(bc))",
        "(8, '4*sqrt(5)', '8*sqrt(5)')",
        figure=QuestionFigure(
            url="/figures/obm-b5-13-semicirculo-altura.svg",
            alt="Semicírculo de diâmetro AB = 20 com triângulo inscrito ABC e altura CH dividindo AB em AH = 4 e HB = 16.",
            caption="Triângulo retângulo ABC inscrito no semicírculo de diâmetro AB = 20.",
        ),
        figure_archetype="semicirculo_altura_metrica",
    )

    # 14 — 2020 N1 Q03 — teoria-dos-numeros
    add_item(
        14,
        "obm:2020:Fase Única:Nível 1:Q03",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "inclusao_exclusao_multiplos",
        "Contagem de inteiros entre 1 e 120 divisíveis por 6 ou por 8 via Inclusão-Exclusão",
        "Usar |A ∪ B| = |A| + |B| - |A ∩ B| reconhecendo que A ∩ B são os múltiplos de mmc(6, 8) = 24.",
        "⌊120/6⌋ = 20, ⌊120/8⌋ = 15, ⌊120/24⌋ = 5 => 20 + 15 - 5 = 30.",
        "Intervalo inteiro {1, 2, ..., 120} e divisores 6 e 8.",
        "Quantidade exata de inteiros no intervalo que são múltiplos de 6 ou de 8.",
        "Destacar o erro comum de multiplicar 6×8 = 48 em vez de usar mmc(6, 8) = 24.",
        "Múltiplos de 6 ou de 8 até 120",
        (
            "Quantos inteiros pertencentes ao intervalo $\\{1, 2, 3, \\dots, 120\\}$ são múltiplos de "
            "$6$ ou múltiplos de $8$ (ou de ambos)? Justifique cuidadosamente qual é o divisor "
            "correspondente à interseção."
        ),
        "Um inteiro é múltiplo simultâneo de $6$ e de $8$ se, e somente se, é múltiplo de $\\operatorname{mmc}(6, 8) = 24$ (e não de $48$).",
        (
            "Contamos separadamente os múltiplos de $6$, os múltiplos de $8$ e os múltiplos comuns "
            "(múltiplos de $\\operatorname{mmc}(6, 8) = 24$) em $\\{1, 2, \\dots, 120\\}$:\n"
            "- Múltiplos de $6$: $120 / 6 = 20$.\n"
            "- Múltiplos de $8$: $120 / 8 = 15$.\n"
            "- Múltiplos de $24$: $120 / 24 = 5$.\n\n"
            "Pelo Princípio da Inclusão-Exclusão:\n"
            "$$20 + 15 - 5 = 30.$$\n\n"
            "**Resposta:** $30$ inteiros."
        ),
        "RESULT = sum(1 for n in range(1, 121) if n % 6 == 0 or n % 8 == 0)",
        "30",
    )

    # 15 — 2020 N1 Q04 — teoria-dos-numeros
    add_item(
        15,
        "obm:2020:Fase Única:Nível 1:Q04",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "aritmetica_modular_nove",
        "Redução módulo 9 de expressão aritmética envolvendo 2025, 2026 e 2027 pela soma de algarismos",
        "Substituir cada parcela por sua soma de dígitos módulo 9 antes de operar.",
        "2025 ≡ 0, 2026 ≡ 1, 2027 ≡ 2 (mod 9) => 2025·2026 + 2027² ≡ 0·1 + 2² = 4 (mod 9).",
        "Expressão M = 2025 · 2026 + 2027².",
        "Resto de M na divisão por 9 sem efetuar as multiplicações completas.",
        "Mostrar o poder prático da congruência módulo 9 em expressões grandes.",
        "Redução módulo 9 de expressão aritmética",
        (
            "Sem efetuar as multiplicações completas, utilize propriedades de restos módulo $9$ "
            "(soma dos algarismos) para encontrar o resto de $M = 2025 \\cdot 2026 + 2027^2$ quando "
            "dividido por $9$."
        ),
        "Todo inteiro deixa o mesmo resto na divisão por $9$ que a soma de seus algarismos decimais.",
        (
            "Reduzindo cada parcela módulo $9$ pela soma de seus algarismos:\n"
            "- $2025 \\equiv 2 + 0 + 2 + 5 = 9 \\equiv 0 \\pmod 9$;\n"
            "- $2026 \\equiv 2 + 0 + 2 + 6 = 10 \\equiv 1 \\pmod 9$;\n"
            "- $2027 \\equiv 2 + 0 + 2 + 7 = 11 \\equiv 2 \\pmod 9$.\n\n"
            "Substituindo em $M$:\n"
            "$$M \\equiv 0 \\cdot 1 + 2^2 = 4 \\pmod 9.$$\n\n"
            "**Resposta:** Resto $4$."
        ),
        "RESULT = (2025 * 2026 + 2027**2) % 9",
        "4",
    )

    # 16 — 2020 N1 Q05 — geometria
    add_item(
        16,
        "obm:2020:Fase Única:Nível 1:Q05",
        "geometria",
        "Nível 1",
        "dificil",
        "geometria_espacial_cubo",
        "Obtenção da aresta, área superficial total e volume de um cubo dada sua diagonal espacial 5√3",
        "Usar d = a√3 para achar a aresta a = 5 e calcular área total 6a² e volume a³.",
        "a√3 = 5√3 => a = 5 cm; área total = 6·25 = 150 cm²; volume = 5³ = 125 cm³.",
        "Cubo sólido cuja diagonal espacial interna mede 5√3 cm.",
        "Comprimento da aresta, área superficial total e volume do cubo.",
        "Integrar Pitágoras espacial (d = a√3) com área e volume do cubo.",
        "Diagonal espacial, área e volume de um cubo",
        (
            "Um bloco cúbico maciço possui diagonal espacial (segmento ligando dois vértices "
            "opostos através do interior do sólido) medindo $5\\sqrt{3}\\,\\text{cm}$.\n\n"
            "a) Mostre por duas aplicações do Teorema de Pitágoras que a aresta do cubo mede $5\\,\\text{cm}$.\n"
            "b) Calcule a área superficial total e o volume desse cubo."
        ),
        "A diagonal de uma face mede $a\\sqrt{2}$; aplicando Pitágoras com a aresta perpendicular $a$, obtém-se $d^2 = (a\\sqrt{2})^2 + a^2 = 3a^2$.",
        (
            "**a)** Sendo $a$ a aresta do cubo, a diagonal de uma face quadrada mede "
            "$d_{\\text{face}} = \\sqrt{a^2 + a^2} = a\\sqrt{2}$. Como a aresta vertical é "
            "perpendicular à face da base, a diagonal espacial satisfaz:\n"
            "$$d = \\sqrt{(a\\sqrt{2})^2 + a^2} = \\sqrt{3a^2} = a\\sqrt{3}.$$\n\n"
            "Igualando $a\\sqrt{3} = 5\\sqrt{3}$, resulta $a = 5\\,\\text{cm}$.\n\n"
            "**b)** A área total das $6$ faces quadradas e o volume valem:\n"
            "$$S = 6a^2 = 6 \\times 25 = 150\\,\\text{cm}^2, \\qquad V = a^3 = 5^3 = 125\\,\\text{cm}^3.$$\n\n"
            "**Resposta:** a) $a = 5\\,\\text{cm}$; b) $150\\,\\text{cm}^2$ e $125\\,\\text{cm}^3$."
        ),
        "a = 5\nRESULT = (a, 6*a**2, a**3)",
        "(5, 150, 125)",
    )

    # 17 — 2020 N2 Q01 — geometria
    add_item(
        17,
        "obm:2020:Fase Única:Nível 2:Q01",
        "geometria",
        "Nível 2",
        "medio",
        "setor_circular_arco_area",
        "Comprimento de arco e área de um setor circular de 135° e raio 8",
        "Aplicar proporcionalidade angular (135°/360° = 3/8) ao comprimento da circunferência e à área do círculo.",
        "135/360 = 3/8 => arco = (3/8)·2π·8 = 6π; área = (3/8)·π·64 = 24π.",
        "Setor circular de raio R = 8 e ângulo central α = 135°.",
        "Comprimento do arco circular e área do setor em termos exatos de π.",
        "Relacionar arco e área pela fração exata 3/8 da volta completa.",
        "Arco e área de um setor de 135°",
        (
            "Um setor circular de raio $R = 8$ possui abertura central igual a $135^\\circ$. "
            "Encontre, mantendo $\\pi$ indicado, o comprimento do arco correspondente e a área "
            "desse setor."
        ),
        "Simplifique a fração $\\dfrac{135^\\circ}{360^\\circ} = \\dfrac{3}{8}$ e multiplique tanto pelo perímetro $2\\pi R$ quanto pela área $\\pi R^2$.",
        (
            "A fração da volta completa representada por $135^\\circ$ é:\n"
            "$$\\frac{135^\\circ}{360^\\circ} = \\frac{3}{8}.$$\n\n"
            "Portanto:\n"
            "- **Comprimento do arco:** $L = \\dfrac{3}{8} \\cdot 2\\pi(8) = 6\\pi$.\n"
            "- **Área do setor:** $S = \\dfrac{3}{8} \\cdot \\pi(8^2) = \\dfrac{3}{8} \\cdot 64\\pi = 24\\pi$.\n\n"
            "**Resposta:** Arco $6\\pi$ e área $24\\pi$."
        ),
        "import sympy as sp\nfrac = sp.Rational(135, 360)\nL = frac * 2 * sp.pi * 8\nS = frac * sp.pi * 8**2\nRESULT = (str(L), str(S))",
        "('6*pi', '24*pi')",
    )

    # 18 — 2020 N2 Q02 — algebra
    add_item(
        18,
        "obm:2020:Fase Única:Nível 2:Q02",
        "algebra",
        "Nível 2",
        "medio",
        "relacoes_vieta_quadratica",
        "Avaliação de funções simétricas das raízes de 3x² - 12x + 5 = 0 pelas relações de Vieta",
        "Aplicar soma e produto das raízes para obter r_1² + r_2² e 1/r_1 + 1/r_2 sem usar Bhaskara.",
        "r1 + r2 = 4, r1·r2 = 5/3 => r1² + r2² = 16 - 10/3 = 38/3; 1/r1 + 1/r2 = 4/(5/3) = 12/5.",
        "Equação quadrática 3x² - 12x + 5 = 0 com raízes r_1 e r_2.",
        "Valores fracionários exatos de r_1² + r_2² e 1/r_1 + 1/r_2.",
        "Exigir uso exclusivo das relações de soma e produto.",
        "Expressões simétricas pelas relações de Vieta",
        (
            "Sejam $r_1$ e $r_2$ as raízes da equação quadrática $3x^2 - 12x + 5 = 0$. Sem resolver "
            "a equação pela fórmula quadrática, calcule como frações irredutíveis:\n\n"
            "a) $r_1^2 + r_2^2$;\n"
            "b) $\\dfrac{1}{r_1} + \\dfrac{1}{r_2}$."
        ),
        "Pelas relações de Vieta, $r_1 + r_2 = -\\dfrac{b}{a}$ e $r_1 r_2 = \\dfrac{c}{a}$. Use $r_1^2 + r_2^2 = (r_1 + r_2)^2 - 2r_1 r_2$.",
        (
            "Para $3x^2 - 12x + 5 = 0$, as relações de Vieta fornecem:\n"
            "$$r_1 + r_2 = \\frac{12}{3} = 4 \\quad \\text{e} \\quad r_1 r_2 = \\frac{5}{3}.$$\n\n"
            "**a)** Usando a identidade $(r_1 + r_2)^2 = r_1^2 + r_2^2 + 2r_1 r_2$:\n"
            "$$r_1^2 + r_2^2 = 4^2 - 2\\left(\\frac{5}{3}\\right) = 16 - \\frac{10}{3} = \\frac{38}{3}.$$\n\n"
            "**b)** Reduzindo ao mesmo denominador:\n"
            "$$\\frac{1}{r_1} + \\frac{1}{r_2} = \\frac{r_1 + r_2}{r_1 r_2} = \\frac{4}{5/3} = \\frac{12}{5}.$$\n\n"
            "**Resposta:** a) $\\dfrac{38}{3}$; b) $\\dfrac{12}{5}$."
        ),
        "from fractions import Fraction\ns = Fraction(12, 3)\np = Fraction(5, 3)\nRESULT = (str(s**2 - 2*p), str(s / p))",
        "('38/3', '12/5')",
    )

    # 19 — 2020 N2 Q03 — teoria-dos-numeros
    add_item(
        19,
        "obm:2020:Fase Única:Nível 2:Q03",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "fracao_geratriz_dizima",
        "Dedução da fração geratriz irredutível da dízima periódica composta 0,4272727...",
        "Multiplicar por 1000 e por 10 para cancelar a parte periódica e simplificar a fração resultante.",
        "1000x - 10x = 427 - 4 => 990x = 423 => x = 423/990 = 47/110 (dividindo por 9).",
        "Dízima periódica composta x = 0,4272727...",
        "Fração irredutível p/q igual a x e soma p + q.",
        "Exigir dedução algébrica via deslocamento decimal e simplificação completa.",
        "Fração geratriz de dízima periódica composta",
        (
            "Determine a fração irredutível $\\dfrac{p}{q}$ equivalente à dízima periódica composta "
            "$x = 0{,}4272727\\dots = 0{,}4\\overline{27}$, demonstrando algebricamente o método "
            "utilizado e calculando $p + q$."
        ),
        "Calcule $10x$ (alinhando o início do período logo após a vírgula) e $1000x$, depois subtraia as duas equações.",
        (
            "Multiplicando $x = 0{,}4272727\\dots$ por $10$ e por $1\\,000$:\n"
            "$$10x = 4{,}272727\\dots,$$\n"
            "$$1\\,000x = 427{,}272727\\dots$$\n\n"
            "Subtraindo a primeira equação da segunda, as partes decimais cancelam-se exatamente:\n"
            "$$990x = 427 - 4 = 423 \\implies x = \\frac{423}{990}.$$\n\n"
            "Como $\\operatorname{mdc}(423, 990) = 9$, simplificamos dividindo numerador e denominador por $9$:\n"
            "$$x = \\frac{47}{110},$$\n"
            "onde $47$ é primo e não divide $110$. Logo, $p + q = 47 + 110 = 157$.\n\n"
            "**Resposta:** $\\dfrac{47}{110}$ e $p + q = 157$."
        ),
        "from fractions import Fraction\nf = Fraction(423, 990)\nRESULT = (str(f), f.numerator + f.denominator)",
        "('47/110', 157)",
    )

    # 20 — 2020 N2 Q04 — teoria-dos-numeros
    add_item(
        20,
        "obm:2020:Fase Única:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "mdc_mmc_pares_inteiros",
        "Listagem dos pares não ordenados {a, b} com mdc(a, b) = 12 e mmc(a, b) = 360",
        "Parametrizar a = 12u e b = 12v com mdc(u, v) = 1 e uv = 30.",
        "uv = 360/12 = 30 com mdc(u, v) = 1 e u < v => (1,30), (2,15), (3,10), (5,6) => 4 pares {12,360}, {24,180}, {36,120}, {60,72}.",
        "Condições simultâneas mdc(a, b) = 12 e mmc(a, b) = 360 para inteiros positivos a <= b.",
        "Todos os pares (a, b) com a <= b satisfazendo ambas as condições.",
        "Explorar a redução u·v = mmc/mdc com coprimalidade obrigatória.",
        "Reconstrução de pares a partir de mdc e mmc",
        (
            "Liste todas as duplas naturais $(a, b)$ satisfazendo $a \\le b$, $\\operatorname{mdc}(a, b) = 12$ "
            "e $\\operatorname{mmc}(a, b) = 360$, justificando mediante fatoração em fatores coprimos."
        ),
        "Escreva $a = 12u$ e $b = 12v$ com $\\operatorname{mdc}(u, v) = 1$ e use $\\operatorname{mmc}(12u, 12v) = 12uv = 360$.",
        (
            "Como $\\operatorname{mdc}(a, b) = 12$, escrevemos $a = 12u$ e $b = 12v$ com $u, v \\ge 1$, "
            "$u \\le v$ e $\\operatorname{mdc}(u, v) = 1$.\n\n"
            "Pela identidade $\\operatorname{mmc}(a, b) = 12uv$, resulta:\n"
            "$$12uv = 360 \\implies uv = 30.$$\n\n"
            "Como $30 = 2 \\cdot 3 \\cdot 5$ é livre de quadrados, todo par de divisores complementares "
            "de $30$ é automaticamente coprimo. Listando $u < v$:\n"
            "- $(u, v) = (1, 30) \\implies (a, b) = (12, 360)$;\n"
            "- $(u, v) = (2, 15) \\implies (a, b) = (24, 180)$;\n"
            "- $(u, v) = (3, 10) \\implies (a, b) = (36, 120)$;\n"
            "- $(u, v) = (5, 6) \\implies (a, b) = (60, 72)$.\n\n"
            "**Resposta:** $(12, 360)$, $(24, 180)$, $(36, 120)$ e $(60, 72)$."
        ),
        "import math\nRESULT = [(a, b) for a in range(12, 361, 12) for b in range(a, 361, 12) if math.gcd(a, b) == 12 and math.lcm(a, b) == 360]",
        "[(12, 360), (24, 180), (36, 120), (60, 72)]",
    )

    # 21 — 2020 N2 Q05 — geometria
    add_item(
        21,
        "obm:2020:Fase Única:Nível 2:Q05",
        "geometria",
        "Nível 2",
        "dificil",
        "trapezio_isosceles_ptolomeu",
        "Cálculo de altura, área e diagonal de um trapézio isósceles por Pitágoras e Teorema de Ptolomeu",
        "Determinar altura, área e diagonal de um trapézio isósceles de bases 11 e 21 e lados oblíquos 13.",
        "Projeção lateral = (21 - 11)/2 = 5 => altura h = sqrt(13² - 5²) = 12; área = 16·12 = 192; como todo trapézio isósceles é inscritível, Ptolomeu dá d² = 11·21 + 13² = 400 => d = 20.",
        "Trapézio isósceles com bases paralelas medindo 11 cm e 21 cm e cada lado não paralelo medindo 13 cm.",
        "Altura, área total e comprimento de cada diagonal, confirmando o valor da diagonal pelo Teorema de Ptolomeu.",
        "Conectar a simetria métrica do trapézio isósceles à sua inscritibilidade e ao Teorema de Ptolomeu.",
        "Diagonal e área de um trapézio isósceles via Ptolomeu",
        (
            "Um trapézio isósceles possui bases paralelas de comprimentos $11\\,\\text{cm}$ e $21\\,\\text{cm}$, "
            "enquanto seus dois lados oblíquos medem $13\\,\\text{cm}$ cada um.\n\n"
            "a) Calcule a altura e a área desse trapézio.\n"
            "b) Justifique por que todo trapézio isósceles é inscritível e empregue o Teorema de Ptolomeu "
            "para obter o comprimento exato de suas diagonais."
        ),
        "Em (a), projete a base menor sobre a maior para isolar dois triângulos retângulos congruentes de hipotenusa $13$ e cateto $5$. Em (b), use que ângulos opostos somam $180^\\circ$ e $d^2 = b_1 b_2 + \\ell^2$.",
        (
            "**a)** Projetando os vértices da base menor sobre a base maior, formam-se dois triângulos "
            "retângulos congruentes nas extremidades, cada um com cateto horizontal $\\dfrac{21 - 11}{2} = 5\\,\\text{cm}$ "
            "e hipotenusa $13\\,\\text{cm}$. Pelo Teorema de Pitágoras:\n"
            "$$h = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\,\\text{cm}.$$\n"
            "Logo, a área do trapézio vale:\n"
            "$$\\text{Área} = \\frac{11 + 21}{2} \\times 12 = 16 \\times 12 = 192\\,\\text{cm}^2.$$\n\n"
            "**b)** Como os ângulos de cada base são congruentes e os adjacentes ao mesmo lado oblíquo são "
            "suplementares, cada par de ângulos opostos soma $180^\\circ$; portanto, o trapézio isósceles é "
            "sempre inscritível em uma circunferência. Sendo $d$ o comprimento comum das duas diagonais, "
            "o Teorema de Ptolomeu fornece:\n"
            "$$d \\cdot d = 11 \\cdot 21 + 13 \\cdot 13 = 231 + 169 = 400 \\implies d = 20\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $h = 12\\,\\text{cm}$ e área $192\\,\\text{cm}^2$; b) $d = 20\\,\\text{cm}$."
        ),
        "import math\nh = math.isqrt(13**2 - ((21 - 11) // 2)**2)\narea = ((11 + 21) // 2) * h\nd = math.isqrt(11 * 21 + 13**2)\nRESULT = (h, area, d)",
        "(12, 192, 20)",
    )

    # 22 — 2020 N2 Q06 — combinatoria
    add_item(
        22,
        "obm:2020:Fase Única:Nível 2:Q06",
        "combinatoria",
        "Nível 2",
        "dificil",
        "torres_nao_atacantes_tabuleiro",
        "Contagem de configurações de 3 torres idênticas não atacantes em um tabuleiro 4×4",
        "Escolher as 3 linhas ocupadas e alocar colunas distintas sequencialmente via princípio multiplicativo.",
        "Escolher 3 linhas dentre 4: C(4,3) = 4; na 1ª linha escolhida 4 colunas, na 2ª 3 colunas, na 3ª 2 colunas => 4·4·3·2 = 96.",
        "Tabuleiro quadrado 4×4 e 3 torres idênticas que não podem dividir linha nem coluna.",
        "Quantidade total de posições válidas para as 3 torres.",
        "Decompor claramente a escolha de linhas da alocação injetora de colunas.",
        "Três torres não atacantes em tabuleiro 4×4",
        (
            "De quantas maneiras podemos posicionar $3$ torres idênticas em uma grade quadrada "
            "$4 \\times 4$ sem que duas peças compartilhem a mesma fila horizontal ou a mesma fila vertical?"
        ),
        "Escolha primeiro quais $3$ das $4$ linhas receberão uma torre; em seguida, escolha colunas distintas para cada uma dessas três linhas.",
        (
            "Como cada linha pode abrigar no máximo uma torre, selecionamos inicialmente o conjunto "
            "das $3$ linhas que serão ocupadas: há $\\binom{4}{3} = 4$ escolhas.\n\n"
            "Fixadas as $3$ linhas (de cima para baixo):\n"
            "- para a primeira linha escolhida há $4$ colunas disponíveis;\n"
            "- para a segunda linha escolhida há $3$ colunas restantes;\n"
            "- para a terceira linha escolhida há $2$ colunas restantes.\n\n"
            "Como as torres são idênticas, cada escolha de $3$ casas determina uma única configuração:\n"
            "$$\\binom{4}{3} \\times 4 \\times 3 \\times 2 = 4 \\times 24 = 96.$$\n\n"
            "**Resposta:** $96$ configurações."
        ),
        "from itertools import combinations, permutations\nRESULT = len(list(combinations(range(4), 3))) * len(list(permutations(range(4), 3)))",
        "96",
    )

    # 23 — 2020 N3 Q01 — teoria-dos-numeros
    add_item(
        23,
        "obm:2020:Fase Única:Nível 3:Q01",
        "teoria-dos-numeros",
        "Nível 3",
        "medio",
        "valorizacao_3_adica_fatorial",
        "Determinação do menor natural n tal que 3^10 divida o fatorial n!",
        "Inverter a fórmula de Legendre para o primo 3 buscando o limiar v_3(n!) >= 10.",
        "v_3(23!) = 7 + 2 = 9 < 10; v_3(24!) = 8 + 2 = 10 => menor n = 24.",
        "Condição 3^10 | n! para natural n.",
        "Menor inteiro positivo n que satisfaz a divisibilidade.",
        "Usar a monotonicidade de v_3(n!) e saltos nos múltiplos de 3.",
        "Menor fatorial múltiplo de 3¹⁰",
        (
            "Descubra o menor natural $n$ cujo fatorial $n!$ admite $3^{10}$ como divisor, "
            "comprovando pela fórmula de Legendre que $(n - 1)!$ ainda não satisfaz essa condição."
        ),
        "A potência de $3$ em $n!$ vale $v_3(n!) = \\lfloor n/3 \\rfloor + \\lfloor n/9 \\rfloor + \\lfloor n/27 \\rfloor + \\dots$; teste múltiplos de $3$ próximos de $24$.",
        (
            "Pela fórmula de Legendre, o expoente do fator primo $3$ em $n!$ é "
            "$v_3(n!) = \\lfloor n/3 \\rfloor + \\lfloor n/9 \\rfloor + \\lfloor n/27 \\rfloor + \\dots$, "
            "que cresce apenas quando $n$ atinge um múltiplo de $3$.\n\n"
            "Avaliando próximo do limiar:\n"
            "- Para $n = 21$: $v_3(21!) = 7 + 2 = 9$ (logo $v_3(23!) = 9 < 10$);\n"
            "- Para $n = 24$: $v_3(24!) = \\lfloor 24/3 \\rfloor + \\lfloor 24/9 \\rfloor = 8 + 2 = 10$.\n\n"
            "Como $24$ contribui com um fator $3$ e $23!$ possuía apenas $3^9$, o menor inteiro "
            "que satisfaz $3^{10} \\mid n!$ é $n = 24$.\n\n"
            "**Resposta:** $n = 24$."
        ),
        "import math\nn = 1\nwhile math.factorial(n) % (3**10) != 0:\n    n += 1\nRESULT = n",
        "24",
    )

    # 24 — 2020 N3 Q02 — algebra
    add_item(
        24,
        "obm:2020:Fase Única:Nível 3:Q02",
        "algebra",
        "Nível 3",
        "medio",
        "equacao_exponencial_quadratica",
        "Resolução de equação exponencial redutível a quadrática 9^x - 10·3^x + 9 = 0",
        "Efetuar mudança de variável t = 3^x > 0 e resolver a quadrática t² - 10t + 9 = 0.",
        "(t - 1)(t - 9) = 0 => 3^x = 1 ou 3^x = 9 => x = 0 ou x = 2.",
        "Equação exponencial 9^x - 10 · 3^x + 9 = 0 no conjunto dos reais.",
        "Todas as raízes reais da equação e verificação de positividade de t = 3^x.",
        "Combinar substituição exponencial com equação quadrática fatorável.",
        "Equação exponencial redutível a quadrática",
        (
            "Encontre todos os valores reais de $x$ que satisfazem a equação exponencial:\n"
            "$$9^x - 10 \\cdot 3^x + 9 = 0,$$\n"
            "justificando cada passo mediante mudança de variável."
        ),
        "Note que $9^x = (3^2)^x = (3^x)^2$ e defina $t = 3^x > 0$.",
        (
            "Reescrevendo $9^x = (3^x)^2$ e definindo $t = 3^x$ (com $t > 0$), obtemos a equação "
            "quadrática:\n"
            "$$t^2 - 10t + 9 = 0 \\implies (t - 1)(t - 9) = 0.$$\n\n"
            "Ambas as raízes $t = 1$ e $t = 9$ são estritamente positivas, fornecendo:\n"
            "- $3^x = 1 = 3^0 \\implies x = 0$;\n"
            "- $3^x = 9 = 3^2 \\implies x = 2$.\n\n"
            "**Resposta:** $x = 0$ ou $x = 2$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nRESULT = sorted(int(s) for s in sp.solve(9**x - 10*3**x + 9, x))",
        "[0, 2]",
    )

    # 25 — 2020 N3 Q03 — geometria
    add_item(
        25,
        "obm:2020:Fase Única:Nível 3:Q03",
        "geometria",
        "Nível 3",
        "dificil",
        "geometria_analitica_triangulo",
        "Área e altura de triângulo no plano cartesiano pelos vértices A(1,2), B(7,5) e C(3,11)",
        "Calcular a área pelo produto vetorial (determinante) dos vetores AB e AC e obter a altura relativa a AB.",
        "AB = (6, 3), AC = (2, 9) => Área = |6·9 - 3·2|/2 = 24; |AB| = √45 = 3√5 => h_C = 48/(3√5) = 16√5/5.",
        "Vértices cartesianos A(1, 2), B(7, 5) e C(3, 11).",
        "Área do triângulo ABC e altura perpendicular baixada de C sobre a reta AB.",
        "Integrar área por determinante com distância ponto-reta via dupla expressão de área.",
        "Área e altura analítica por determinante",
        (
            "No plano cartesiano, considere o triângulo de vértices $A(1, 2)$, $B(7, 5)$ e $C(3, 11)$.\n\n"
            "a) Utilizando os vetores $\\overrightarrow{AB}$ e $\\overrightarrow{AC}$ (ou determinante), "
            "calcule a área de $ABC$.\n"
            "b) Encontre a distância perpendicular de $C$ à reta suporte do lado $AB$."
        ),
        "Calcule $\\overrightarrow{AB} = B - A = (6, 3)$ e $\\overrightarrow{AC} = C - A = (2, 9)$; a área vale metade do módulo do determinante $2 \\times 2$ formado por eles.",
        (
            "**a)** Os vetores laterais a partir de $A$ são $\\overrightarrow{AB} = (6, 3)$ e "
            "$\\overrightarrow{AC} = (2, 9)$. A área do triângulo vale:\n"
            "$$[ABC] = \\frac{1}{2}\\left|\\det \\begin{pmatrix} 6 & 3 \\\\ 2 & 9 \\end{pmatrix}\\right| = \\frac{|54 - 6|}{2} = \\frac{48}{2} = 24.$$\n\n"
            "**b)** O comprimento do lado $AB$ é:\n"
            "$$AB = \\sqrt{6^2 + 3^2} = \\sqrt{45} = 3\\sqrt{5}.$$\n\n"
            "Como $[ABC] = \\dfrac{AB \\cdot h}{2} = 24$, temos:\n"
            "$$h = \\frac{48}{3\\sqrt{5}} = \\frac{16}{\\sqrt{5}} = \\frac{16\\sqrt{5}}{5}.$$\n\n"
            "**Resposta:** a) $24$; b) $\\dfrac{16\\sqrt{5}}{5}$."
        ),
        "import sympy as sp\narea = abs(6*9 - 3*2) // 2\nab = sp.sqrt(6**2 + 3**2)\nh = sp.simplify(2 * area / ab)\nRESULT = (area, str(h))",
        "(24, '16*sqrt(5)/5')",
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
