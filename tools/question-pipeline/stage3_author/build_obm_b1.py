"""Construtor do lote obm_b1 (25 questões autorais dissertativas OBM 2025/2024 Nível 1 a Universitário)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b1"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["editorial_formal"]

    # 1. Retângulo ABCD com triângulo inscrito AMN (obm-b1-02-retangulo-particao.svg)
    svg1 = EditorialSvg(460, 260, "Retângulo ABCD de lados 18 e 10 com triângulo sombreado AMN", bg=th["bg"])
    # Retângulo: A(80,210), B(380,210), C(380,50), D(80,50) -> w=300 (18), h=160 (10)
    ax, ay = 80, 210
    bx, by = 380, 210
    cx, cy = 380, 50
    dx, dy = 80, 50
    # M em CD com DM = 6 -> 6/18 * 300 = 100 -> M(180, 50)
    mx, my = 180, 50
    # N em BC com BN = 4 -> 4/10 * 160 = 64 -> N(380, 210 - 64) = (380, 146)
    nx, ny = 380, 146
    svg1.rect(dx, dy, 300, 160, fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg1.polygon([(ax, ay), (mx, my), (nx, ny)], fill=th["primary_soft"], stroke=th["primary"], stroke_width=2.4)
    for px, py, lbl, ox, oy in [
        (ax, ay, "A", -14, 16),
        (bx, by, "B", 14, 16),
        (cx, cy, "C", 14, -8),
        (dx, dy, "D", -14, -8),
        (mx, my, "M", 0, -12),
        (nx, ny, "N", 16, 4),
    ]:
        svg1.circle(px, py, 3.8, fill=th["ink"], stroke="none")
        svg1.text(px + ox, py + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg1.text(130, 40, "6", fill=th["accent"], size=12, weight=700)
    svg1.text(280, 40, "12", fill=th["muted"], size=12, weight=700)
    svg1.text(400, 102, "6", fill=th["muted"], size=12, weight=700)
    svg1.text(400, 182, "4", fill=th["accent"], size=12, weight=700)
    svg1.text(230, 236, "18", fill=th["ink"], size=12, weight=700)
    svg1.text(56, 134, "10", fill=th["ink"], size=12, weight=700)
    (FIGURES_DIR / "obm-b1-02-retangulo-particao.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Cordas perpendiculares AB e CD (obm-b1-08-circunferencia-cordas.svg)
    svg2 = EditorialSvg(440, 280, "Circunferência com cordas perpendiculares AB e CD interceptando-se em P", bg=th["bg"])
    ox, oy, r = 220, 140, 106
    svg2.circle(ox, oy, r, fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    # P = (ox - 24, oy + 26)
    px, py = 196, 166
    # Corda horizontal CD em y = py -> dx = sqrt(106^2 - 26^2) ≈ 102.8
    c_x, d_x = ox - 102.8, ox + 102.8
    # Corda vertical AB em x = px -> dy = sqrt(106^2 - 24^2) ≈ 103.2
    a_y, b_y = oy - 103.2, oy + 103.2
    svg2.line(c_x, py, d_x, py, stroke=th["primary"], stroke_width=2.2)
    svg2.line(px, a_y, px, b_y, stroke=th["primary"], stroke_width=2.2)
    # Marca de ângulo reto em P
    svg2.rect(px, py - 12, 12, 12, fill="none", stroke=th["accent"], stroke_width=1.6)
    for x, y, lbl, dx_l, dy_l in [
        (px, a_y, "A", 0, -10),
        (px, b_y, "B", 0, 18),
        (c_x, py, "C", -14, 4),
        (d_x, py, "D", 14, 4),
        (px, py, "P", -14, 16),
    ]:
        svg2.circle(x, y, 3.6, fill=th["ink"], stroke="none")
        svg2.text(x + dx_l, y + dy_l, lbl, fill=th["ink"], size=13, weight=700)
    svg2.text(px - 18, (a_y + py) / 2, "6", fill=th["accent"], size=12, weight=700)
    svg2.text(px - 18, (b_y + py) / 2, "6", fill=th["accent"], size=12, weight=700)
    svg2.text((c_x + px) / 2, py - 10, "4", fill=th["accent"], size=12, weight=700)
    svg2.text((px + d_x) / 2, py - 10, "9", fill=th["accent"], size=12, weight=700)
    (FIGURES_DIR / "obm-b1-08-circunferencia-cordas.svg").write_text(svg2.render(), encoding="utf-8")

    # 3. Triângulo ABC com cevianas concorrentes em P (obm-b1-13-triangulo-cevians.svg)
    svg3 = EditorialSvg(460, 270, "Triângulo ABC com cevianas AD, BE e CF concorrentes em P", bg=th["bg"])
    ax, ay = 215, 36
    bx, by = 78, 226
    cx, cy = 382, 226
    # P baricêntrico (1/5, 1/4, 11/20) = (0.20, 0.25, 0.55)
    px = 0.20 * ax + 0.25 * bx + 0.55 * cx
    py = 0.20 * ay + 0.25 * by + 0.55 * cy
    # D em BC: (0.25*B + 0.55*C)/0.80
    dx = (0.25 * bx + 0.55 * cx) / 0.80
    dy = (0.25 * by + 0.55 * cy) / 0.80
    # E em CA: (0.20*A + 0.55*C)/0.75
    ex = (0.20 * ax + 0.55 * cx) / 0.75
    ey = (0.20 * ay + 0.55 * cy) / 0.75
    # F em AB: (0.20*A + 0.25*B)/0.45
    fx = (0.20 * ax + 0.25 * bx) / 0.45
    fy = (0.20 * ay + 0.25 * by) / 0.45
    svg3.polygon([(ax, ay), (bx, by), (cx, cy)], fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg3.line(ax, ay, dx, dy, stroke=th["primary"], stroke_width=1.8)
    svg3.line(bx, by, ex, ey, stroke=th["primary"], stroke_width=1.8)
    svg3.line(cx, cy, fx, fy, stroke=th["primary"], stroke_width=1.8)
    for x, y, lbl, ox, oy in [
        (ax, ay, "A", 0, -10),
        (bx, by, "B", -14, 14),
        (cx, cy, "C", 14, 14),
        (dx, dy, "D", 0, 18),
        (ex, ey, "E", 14, -4),
        (fx, fy, "F", -14, -4),
        (px, py, "P", 10, -10),
    ]:
        svg3.circle(x, y, 3.6, fill=th["accent"] if lbl == "P" else th["ink"], stroke="none")
        svg3.text(x + ox, y + oy, lbl, fill=th["ink"], size=13, weight=700)
    (FIGURES_DIR / "obm-b1-13-triangulo-cevians.svg").write_text(svg3.render(), encoding="utf-8")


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

    # 01 — N1 Q01 — teoria-dos-numeros
    add_item(
        1,
        "obm:2025:Fase Única:Nível 1:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "facil",
        "congruencias_elementares",
        "Sistema de duas congruências lineares com módulos coprimos 9 e 13",
        "Resolver um sistema de duas congruências lineares usando aritmética modular.",
        "n ≡ 5 (mod 9) e n ≡ 9 (mod 13) equivalem a n + 4 divisível por 9 e por 13, logo n + 4 = 117k.",
        "Condições de divisibilidade envolvendo n + 4 pelos módulos 9 e 13.",
        "Menor inteiro positivo n que satisfaz simultaneamente ambas as divisibilidades.",
        "Explorar o deslocamento constante n + 4 para simplificar o Teorema Chinês dos Restos.",
        "Menor solução de um sistema modular",
        (
            "Determine o menor inteiro $n \\ge 1$ tal que $n + 4$ seja divisível por $9$ e, "
            "simultaneamente, $n + 4$ seja divisível por $13$."
        ),
        "Como $9$ e $13$ são primos entre si, qualquer inteiro divisível por ambos precisa ser múltiplo de $9 \\times 13$.",
        (
            "Se $9 \\mid (n + 4)$ e $13 \\mid (n + 4)$, como $\\operatorname{mdc}(9, 13) = 1$, segue que:\n"
            "$$\\operatorname{mmc}(9, 13) = 9 \\times 13 = 117 \\mid (n + 4).$$\n\n"
            "Assim, existe um inteiro $k$ tal que $n + 4 = 117k$, isto é, $n = 117k - 4$.\n\n"
            "Para $k = 0$ teríamos $n = -4 < 1$. Logo, o menor valor admissível ocorre para $k = 1$:\n"
            "$$n = 117(1) - 4 = 113.$$\n\n"
            "**Resposta:** $113$."
        ),
        "n = 1\nwhile not ((n + 4) % 9 == 0 and (n + 4) % 13 == 0):\n    n += 1\nRESULT = n",
        "113",
    )

    # 02 — N1 Q02 — geometria (SVG)
    add_item(
        2,
        "obm:2025:Fase Única:Nível 1:Q02",
        "geometria",
        "Nível 1",
        "medio",
        "areas_poligonos",
        "Cálculo de área de triângulo inscrito em retângulo por decomposição complementar",
        "Calcular a área de um triângulo inscrito subtraindo três triângulos retângulos da área do retângulo.",
        "[AMN] = [ABCD] - [ADM] - [ABN] - [MCN].",
        "Retângulo ABCD de lados 18 e 10 com M em CD (DM = 6) e N em BC (BN = 4).",
        "Área exata do triângulo AMN.",
        "Usar decomposição por complemento em figura geométrica limpa.",
        "Área de um triângulo inscrito em retângulo",
        (
            "Considere a chapa retangular $ABCD$ ilustrada abaixo, cujas dimensões são $AB = 18$ e "
            "$BC = 10$. Marcando-se $M$ sobre o bordo $CD$ com $DM = 6$ e $N$ sobre o bordo $BC$ com "
            "$BN = 4$, encontre a medida superficial do triângulo sombreado $AMN$."
        ),
        "Calcule a área total do retângulo $ABCD$ e subtraia as áreas dos três triângulos retângulos $ADM$, $ABN$ e $MCN$.",
        (
            "A área do retângulo $ABCD$ vale:\n"
            "$$[ABCD] = 18 \\times 10 = 180.$$\n\n"
            "Os segmentos complementares medem $MC = 18 - 6 = 12$ e $NC = 10 - 4 = 6$. As áreas dos "
            "três triângulos retângulos externos a $\\triangle AMN$ são:\n"
            "- $[ADM] = \\dfrac{10 \\times 6}{2} = 30$;\n"
            "- $[ABN] = \\dfrac{18 \\times 4}{2} = 36$;\n"
            "- $[MCN] = \\dfrac{12 \\times 6}{2} = 36$.\n\n"
            "Subtraindo da área total:\n"
            "$$[AMN] = 180 - (30 + 36 + 36) = 180 - 102 = 78.$$\n\n"
            "**Resposta:** $78$."
        ),
        "RESULT = 18*10 - (10*6)//2 - (18*4)//2 - (12*6)//2",
        "78",
        figure=QuestionFigure(
            url="/figures/obm-b1-02-retangulo-particao.svg",
            alt="Retângulo ABCD de dimensões 18 por 10 com o triângulo sombreado AMN, onde DM = 6 e BN = 4.",
            caption="Retângulo ABCD com o triângulo interno AMN.",
        ),
        figure_archetype="retangulo_triangulo_inscrito",
    )

    # 03 — N1 Q03 — logica
    add_item(
        3,
        "obm:2025:Fase Única:Nível 1:Q03",
        "logica",
        "Nível 1",
        "medio",
        "invariantes_paridade_tabelas",
        "Análise de somas de linhas e colunas e paridade em tabela quadrada 4×4",
        "Usar contagem dupla e invariante de paridade em uma grade numérica 4×4.",
        "Soma das linhas iguala soma das colunas; soma de 4 ímpares é necessariamente par, gerando contradição com 15.",
        "Grade 4×4 com soma 15 em cada linha e somas 12, 18 e 11 nas três primeiras colunas.",
        "Soma da quarta coluna e demonstração sobre a possibilidade de preencher a grade apenas com ímpares.",
        "Combinar contagem dupla com argumento curto de paridade.",
        "Somas e paridade em uma grade 4×4",
        (
            "Em uma grade $4 \\times 4$, cada célula abriga um inteiro. Os quatro registros de cada "
            "fila horizontal totalizam $15$; já os totais verticais da primeira, segunda e terceira "
            "colunas valem, nessa ordem, $12$, $18$ e $11$.\n\n"
            "a) Obtenha o total vertical da quarta coluna.\n"
            "b) Demonstre se existe algum preenchimento dessa tabela usando somente inteiros ímpares."
        ),
        "Para (a), some todas as linhas e iguale à soma de todas as colunas. Para (b), verifique a paridade da soma de quatro inteiros ímpares.",
        (
            "**a)** A soma total de todos os $16$ números da grade, calculada linha por linha, é:\n"
            "$$S = 4 \\times 15 = 60.$$\n\n"
            "Somando coluna por coluna, sendo $c_4$ a soma da quarta coluna:\n"
            "$$12 + 18 + 11 + c_4 = 60 \\implies 41 + c_4 = 60 \\implies c_4 = 19.$$\n\n"
            "**b) Não é possível.** Em qualquer linha há $4$ casas. Se todas contivessem inteiros "
            "ímpares, a soma de $4$ inteiros ímpares seria obrigatoriamente um número **par**, "
            "contradizendo a hipótese de que a soma de cada linha é $15$ (ímpar).\n\n"
            "**Resposta:** a) $19$; b) Não é possível."
        ),
        "c4 = 4*15 - (12 + 18 + 11)\nRESULT = (c4, False)",
        "(19, False)",
    )

    # 04 — N1 Q04 — teoria-dos-numeros
    add_item(
        4,
        "obm:2025:Fase Única:Nível 1:Q04",
        "teoria-dos-numeros",
        "Nível 1",
        "dificil",
        "equacoes_diofantinas_primos",
        "Equação diofantina quadrática p² - 2q² = 1 em números primos",
        "Fatorar p² - 1 = 2q² e usar divisibilidade por 2 e primalidade para determinar todas as soluções.",
        "p é ímpar => (p-1)(p+1) = 2q² é divisível por 4 => 2 | q => q = 2 => p = 3.",
        "Equação p² - 2q² = 1 com p e q primos.",
        "Todos os pares ordenados de primos (p, q) que satisfazem a igualdade.",
        "Explorar paridade e fatoração de diferença de quadrados em primos.",
        "Equação quadrática em números primos",
        (
            "Obtenha cada dupla ordenada $(p, q)$ formada por inteiros primos positivos que verifica "
            "a igualdade:\n"
            "$$p^2 - 2q^2 = 1,$$\n"
            "justificando rigorosamente por que não existem outras duplas."
        ),
        "Reescreva como $(p - 1)(p + 1) = 2q^2$ e analise a paridade de $p$ e a potência de $2$ que divide o lado esquerdo.",
        (
            "Reescrevemos a equação como:\n"
            "$$(p - 1)(p + 1) = 2q^2.$$\n\n"
            "Como $2q^2 + 1$ é ímpar, $p^2$ é ímpar e portanto $p$ é ímpar. Assim, $p - 1$ e $p + 1$ "
            "são dois inteiros pares consecutivos, de modo que seu produto $(p - 1)(p + 1)$ é "
            "divisível por $4$ (na verdade, por $8$).\n\n"
            "Logo, $4 \\mid 2q^2 \\implies 2 \\mid q^2 \\implies 2 \\mid q$. Como $q$ é primo, "
            "necessariamente $q = 2$.\n\n"
            "Substituindo $q = 2$ na equação original:\n"
            "$$p^2 = 2(2^2) + 1 = 9 \\implies p = 3,$$\n"
            "que é primo e satisfaz $3^2 - 2 \\cdot 2^2 = 1$.\n\n"
            "**Resposta:** O único par de primos é $(p, q) = (3, 2)$."
        ),
        "import sympy as sp\nsols = [(p, q) for p in sp.primerange(2, 500) for q in sp.primerange(2, 500) if p**2 - 2*q**2 == 1]\nRESULT = sols",
        "[(3, 2)]",
    )

    # 05 — N1 Q05 — combinatoria
    add_item(
        5,
        "obm:2025:Fase Única:Nível 1:Q05",
        "combinatoria",
        "Nível 1",
        "dificil",
        "coloracao_ciclos",
        "Contagem de colorações próprias de um hexágono rotulado com 3 cores",
        "Aplicar recorrência de coloração em ciclos ou divisão de casos para contar colorações válidas de C_6.",
        "Para ciclo C_n com k cores, o número de colorações próprias é (k-1)^n + (-1)^n (k-1); para n=6, k=3 dá 2^6 + 2 = 66.",
        "Hexágono com vértices numerados de 1 a 6 e 3 cores disponíveis sem adjacentes iguais.",
        "Número total de colorações válidas.",
        "Trabalhar contagem estruturada em grafo ciclo C_6.",
        "Coloração própria de um hexágono rotulado",
        (
            "Seis pontos numerados de $1$ a $6$ dispõem-se ciclicamente formando um polígono convexo "
            "de seis lados. Quantas colorações distintas atribuem a cada ponto uma dentre três tintas "
            "(azul, branca ou cinza) sem que extremidades de um mesmo lado recebam cor coincidente?"
        ),
        "Considere $a_n$ o número de maneiras de pintar um ciclo de $n$ vértices com $3$ cores e relacione $a_n$ com $a_{n-1}$ analisando se os vizinhos de um vértice têm a mesma cor ou cores distintas.",
        (
            "Seja $c_n$ o número de colorações válidas de um ciclo $C_n$ com $3$ cores ($n \\ge 3$). "
            "Ao percorrer os vértices $1, 2, \\dots, n$ em fila aberta (ignorando a aresta entre $n$ e $1$), "
            "há $3 \\cdot 2^{n-1}$ colorações.\n\n"
            "Dessas, as que têm os vértices $1$ e $n$ com a **mesma cor** correspondem exatamente às "
            "colorações válidas de um ciclo $C_{n-1}$ (fundindo $n$ com $1$). Logo:\n"
            "$$c_n + c_{n-1} = 3 \\cdot 2^{n-1}.$$\n\n"
            "Partindo de $c_3 = 3 \\times 2 \\times 1 = 6$, obtemos:\n"
            "- $c_4 = 3 \\cdot 2^3 - 6 = 24 - 6 = 18$;\n"
            "- $c_5 = 3 \\cdot 2^4 - 18 = 48 - 18 = 30$;\n"
            "- $c_6 = 3 \\cdot 2^5 - 30 = 96 - 30 = 66$.\n\n"
            "**Resposta:** $66$ maneiras."
        ),
        "from itertools import product\nRESULT = sum(1 for c in product(range(3), repeat=6) if all(c[i] != c[(i+1)%6] for i in range(6)))",
        "66",
    )

    # 06 — N2 Q01 — teoria-dos-numeros
    add_item(
        6,
        "obm:2025:Fase Única:Nível 2:Q01",
        "teoria-dos-numeros",
        "Nível 2",
        "facil",
        "divisores_fatoracao_prima",
        "Contagem de divisores sujeitos a condições simultâneas de divisibilidade e não divisibilidade",
        "Contar divisores de um inteiro fatorado impondo cotas inferiores e superiores aos expoentes primos.",
        "d = 2^a 3^b 5^c divide N com 12|d e 25∤d <=> 2<=a<=5, 1<=b<=4, 0<=c<=1.",
        "Inteiro N = 2^5 · 3^4 · 5^2 e restrições 'múltiplo de 12' e 'não múltiplo de 25'.",
        "Quantidade exata de divisores positivos satisfazendo ambas as restrições.",
        "Combinar restrição positiva (múltiplo de 12) com restrição negativa (não múltiplo de 25).",
        "Divisores filtrados por expoentes primos",
        (
            "Dado o inteiro decomposto $N = 2^5 \\cdot 3^4 \\cdot 5^2$, conte quantos divisores "
            "naturais de $N$ admitem $12$ como fator e simultaneamente rejeitam $25$ como fator, "
            "justificando via expoentes da fatoração prima."
        ),
        "Escreva qualquer divisor positivo como $d = 2^a \\cdot 3^b \\cdot 5^c$ e traduza $12 \\mid d$ e $25 \\nmid d$ em intervalos para $a$, $b$ e $c$.",
        (
            "Todo divisor positivo $d$ de $N$ tem a forma $d = 2^a \\cdot 3^b \\cdot 5^c$, com "
            "$0 \\le a \\le 5$, $0 \\le b \\le 4$ e $0 \\le c \\le 2$.\n\n"
            "- Para que $d$ seja múltiplo de $12 = 2^2 \\cdot 3^1$, é necessário e suficiente que "
            "$a \\ge 2$ e $b \\ge 1$. Logo, $a \\in \\{2, 3, 4, 5\\}$ ($4$ opções) e "
            "$b \\in \\{1, 2, 3, 4\\}$ ($4$ opções).\n"
            "- Para que $d$ **não** seja múltiplo de $25 = 5^2$, devemos ter $c \\le 1$, isto é, "
            "$c \\in \\{0, 1\\}$ ($2$ opções).\n\n"
            "Pelo princípio multiplicativo, o total de divisores é:\n"
            "$$4 \\times 4 \\times 2 = 32.$$\n\n"
            "**Resposta:** $32$ divisores."
        ),
        "import sympy as sp\nN = (2**5) * (3**4) * (5**2)\nRESULT = sum(1 for d in sp.divisors(N) if d % 12 == 0 and d % 25 != 0)",
        "32",
    )

    # 07 — N2 Q02 — combinatoria
    add_item(
        7,
        "obm:2025:Fase Única:Nível 2:Q02",
        "combinatoria",
        "Nível 2",
        "medio",
        "combinacoes_espacadas",
        "Contagem de sequências binárias sem blocos '11' consecutivos",
        "Aplicar o método de separação (estrelas e barras) para selecionar posições não adjacentes.",
        "Posicionar 6 zeros cria 7 espaços; escolher 4 espaços para os uns garante ausência de uns consecutivos: C(7,4)=35.",
        "Sequências de comprimento 10 formadas por 6 zeros e 4 uns.",
        "Número de sequências sem dois dígitos 1 adjacentes.",
        "Provar via bijeção com escolha de lacunas entre zeros.",
        "Sequências binárias sem uns consecutivos",
        (
            "Considere palavras binárias de dez posições construídas exclusivamente com os símbolos "
            "$0$ e $1$, contendo exatamente quatro símbolos $1$. Quantas dessas palavras evitam "
            "completamente a ocorrência do bloco adjacente $11$?"
        ),
        "Disponha primeiro os seis algarismos $0$ em fila e observe quantas lacunas (incluindo as extremidades) podem receber um algarismo $1$.",
        (
            "Uma sequência válida possui exatamente seis algarismos $0$ e quatro algarismos $1$. "
            "Alinhando os seis zeros:\n"
            "$$\\_\\;0\\;\\_\\;0\\;\\_\\;0\\;\\_\\;0\\;\\_\\;0\\;\\_\\;0\\;\\_$$\n\n"
            "Formam-se exatamente $7$ lacunas disponíveis (antes do primeiro zero, entre zeros "
            "consecutivos e após o último zero). Para que nenhum par de algarismos $1$ fique "
            "adjacente, cada lacuna pode receber no máximo um algarismo $1$.\n\n"
            "Portanto, o número de sequências válidas é:\n"
            "$$\\binom{7}{4} = \\frac{7 \\times 6 \\times 5}{3 \\times 2 \\times 1} = 35.$$\n\n"
            "**Resposta:** $35$ sequências."
        ),
        "from itertools import combinations\nRESULT = sum(1 for comb in combinations(range(10), 4) if all(comb[i+1] - comb[i] > 1 for i in range(3)))",
        "35",
    )

    # 08 — N2 Q03 — geometria (SVG)
    add_item(
        8,
        "obm:2025:Fase Única:Nível 2:Q03",
        "geometria",
        "Nível 2",
        "dificil",
        "geometria_circunferencia_arquimedes",
        "Identidade métrica das cordas perpendiculares em uma circunferência",
        "Demonstrar e aplicar a relação 4R² = PA² + PB² + PC² + PD² para cordas ortogonais.",
        "Usando distâncias do centro O às duas cordas e Pitágoras, obtém-se 4R² = (6²+6²+4²+9²) = 169 => R = 13/2.",
        "Cordas perpendiculares AB e CD com PA = 6, PB = 6, PC = 4 e PD = 9.",
        "Raio exato R da circunferência.",
        "Explorar a identidade de Arquimedes com soma pitagórica exata 169 = 13².",
        "Raio determinado por cordas perpendiculares",
        (
            "Na circunferência ilustrada, os segmentos internos $AB$ e $CD$ cruzam-se ortogonalmente "
            "no ponto $P$, dividindo-se em partes de comprimentos $PA = 6$, $PB = 6$, $PC = 4$ e "
            "$PD = 9$. Obtenha o comprimento do raio $R$."
        ),
        "Seja $O$ o centro da circunferência e projete $O$ perpendicularmente sobre $AB$ (ponto $M$) e sobre $CD$ (ponto $N$); forme um retângulo $OMPN$ e aplique Pitágoras.",
        (
            "Seja $O$ o centro da circunferência, $M$ o ponto médio da corda $AB$ e $N$ o ponto médio "
            "da corda $CD$. Como $OM \\perp AB$, $ON \\perp CD$ e $AB \\perp CD$, o quadrilátero "
            "$OMPN$ é um retângulo.\n\n"
            "Os comprimentos das cordas são $AB = 6 + 6 = 12$ e $CD = 4 + 9 = 13$, logo:\n"
            "- $AM = 6$ e $PM = |PA - AM| = |6 - 6| = 0$ (isto é, $M$ coincide com $P$);\n"
            "- $CN = \\dfrac{13}{2}$ e $PN = \\left|\\dfrac{13}{2} - 4\\right| = \\dfrac{5}{2}$.\n\n"
            "Como $OM = PN = \\dfrac{5}{2}$, aplicando o Teorema de Pitágoras no triângulo retângulo $OMA$:\n"
            "$$R^2 = OA^2 = OM^2 + AM^2 = \\left(\\frac{5}{2}\\right)^2 + 6^2 = \\frac{25}{4} + 36 = \\frac{169}{4}.$$\n\n"
            "Logo:\n"
            "$$R = \\frac{13}{2} = 6{,}5.$$\n\n"
            "**Resposta:** $R = \\dfrac{13}{2}$ (ou $6{,}5$)."
        ),
        "from fractions import Fraction\nimport sympy as sp\n# 4R^2 = 6^2 + 6^2 + 4^2 + 9^2\nR = sp.sqrt(sp.Rational(6**2 + 6**2 + 4**2 + 9**2, 4))\nRESULT = str(R)",
        "13/2",
        figure=QuestionFigure(
            url="/figures/obm-b1-08-circunferencia-cordas.svg",
            alt="Circunferência com cordas perpendiculares AB e CD cruzando-se em P, com segmentos PA=6, PB=6, PC=4 e PD=9.",
            caption="Cordas perpendiculares AB e CD interceptando-se no ponto P.",
        ),
        figure_archetype="cordas_perpendiculares",
    )

    # 09 — N2 Q04 — geometria
    add_item(
        9,
        "obm:2025:Fase Única:Nível 2:Q04",
        "geometria",
        "Nível 2",
        "medio",
        "quadrilateros_ciclicos_ptolomeu",
        "Cálculo de diagonal e área em quadrilátero cíclico com dois triângulos pitagóricos opostos",
        "Aplicar o Teorema de Ptolomeu a um quadrilátero inscrito cuja diagonal é diâmetro da circunferência.",
        "7²+24² = 15²+20² = 25² => AC=25 é diâmetro; por Ptolomeu 25·BD = 7·15 + 24·20 = 585 => BD = 117/5.",
        "Quadrilátero inscritível ABCD com lados consecutivos 7, 24, 15 e 20 e diagonal AC = 25.",
        "Comprimento da diagonal BD e área do quadrilátero ABCD.",
        "Combinar duas ternas pitagóricas sobre a mesma hipotenusa com o Teorema de Ptolomeu.",
        "Diagonais de um quadrilátero cíclico pitagórico",
        (
            "Um quadrilátero convexo $ABCD$ tem seus quatro vértices situados sobre uma mesma "
            "circunferência e apresenta lados consecutivos $AB = 7$, $BC = 24$, $CD = 15$ e $DA = 20$, além da diagonal $AC = 25$.\n\n"
            "a) Justifique por que $\\angle ABC = \\angle ADC = 90^\\circ$ e obtenha a área de $ABCD$.\n"
            "b) Aplicando o Teorema de Ptolomeu, calcule o comprimento exato da outra diagonal $BD$."
        ),
        "Verifique as recíprocas de Pitágoras nos triângulos $ABC$ e $ADC$; em seguida aplique $AC \\cdot BD = AB \\cdot CD + BC \\cdot DA$.",
        (
            "**a)** Verificamos diretamente que:\n"
            "$$AB^2 + BC^2 = 7^2 + 24^2 = 49 + 576 = 625 = 25^2 = AC^2,$$\n"
            "$$CD^2 + DA^2 = 15^2 + 20^2 = 225 + 400 = 625 = 25^2 = AC^2.$$\n\n"
            "Pela recíproca do Teorema de Pitágoras, $\\angle ABC = 90^\\circ$ e $\\angle ADC = 90^\\circ$ "
            "(logo $AC$ é diâmetro da circunferência circunscrita). A área do quadrilátero é a soma "
            "das áreas dos dois triângulos retângulos:\n"
            "$$[ABCD] = \\frac{7 \\times 24}{2} + \\frac{15 \\times 20}{2} = 84 + 150 = 234.$$\n\n"
            "**b)** Pelo Teorema de Ptolomeu em quadriláteros cíclicos:\n"
            "$$AC \\cdot BD = AB \\cdot CD + BC \\cdot DA \\implies 25 \\cdot BD = 7 \\times 15 + 24 \\times 20 = 105 + 480 = 585.$$\n\n"
            "Portanto:\n"
            "$$BD = \\frac{585}{25} = \\frac{117}{5} = 23{,}4.$$\n\n"
            "**Resposta:** a) $234$; b) $\\dfrac{117}{5}$ (ou $23{,}4$)."
        ),
        "from fractions import Fraction\narea = (7*24)//2 + (15*20)//2\nbd = Fraction(7*15 + 24*20, 25)\nRESULT = (area, str(bd))",
        "(234, '117/5')",
    )

    # 10 — N2 Q05 — algebra
    add_item(
        10,
        "obm:2025:Fase Única:Nível 2:Q05",
        "algebra",
        "Nível 2",
        "medio",
        "equacoes_irracionais",
        "Resolução de equação irracional com soma de dois radicais complementares",
        "Resolver equação irracional elevando ao quadrado com verificação rigorosa do domínio real.",
        "u + v = 7 e u² + v² = 25 => uv = 12 => {u, v} = {3, 4} => x ∈ {4, 11}.",
        "Equação √(x + 5) + √(20 - x) = 7 no conjunto dos números reais.",
        "Todas as soluções reais da equação.",
        "Usar substituição simétrica u = √(x+5), v = √(20-x) com u² + v² = 25.",
        "Equação irracional por substituição simétrica",
        (
            "Resolva em $\\mathbb{R}$ a equação radical:\n"
            "$$\\sqrt{x + 5} + \\sqrt{20 - x} = 7,$$\n"
            "exibindo todas as raízes admissíveis e verificando o domínio de definição."
        ),
        "Defina $u = \\sqrt{x + 5} \\ge 0$ e $v = \\sqrt{20 - x} \\ge 0$; observe que $u + v = 7$ e $u^2 + v^2 = 25$.",
        (
            "Para que os radicais existam em $\\mathbb{R}$, devemos ter $-5 \\le x \\le 20$. "
            "Fazendo $u = \\sqrt{x + 5} \\ge 0$ e $v = \\sqrt{20 - x} \\ge 0$, obtemos o sistema:\n"
            "$$u + v = 7 \\quad \\text{e} \\quad u^2 + v^2 = (x + 5) + (20 - x) = 25.$$\n\n"
            "Elevando $u + v = 7$ ao quadrado:\n"
            "$$u^2 + 2uv + v^2 = 49 \\implies 25 + 2uv = 49 \\implies uv = 12.$$\n\n"
            "Portanto, $u$ e $v$ são as raízes da equação quadrática $t^2 - 7t + 12 = 0$, ou seja, "
            "$\\{u, v\\} = \\{3, 4\\}$.\n\n"
            "- Se $u = 3$: $\\sqrt{x + 5} = 3 \\implies x + 5 = 9 \\implies x = 4$.\n"
            "- Se $u = 4$: $\\sqrt{x + 5} = 4 \\implies x + 5 = 16 \\implies x = 11$.\n\n"
            "Verificando ambas: $\\sqrt{9} + \\sqrt{16} = 3 + 4 = 7$ e $\\sqrt{16} + \\sqrt{9} = 4 + 3 = 7$.\n\n"
            "**Resposta:** $x = 4$ ou $x = 11$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nRESULT = sorted(int(s) for s in sp.solve(sp.sqrt(x + 5) + sp.sqrt(20 - x) - 7, x))",
        "[4, 11]",
    )

    # 11 — N2 Q06 — combinatoria
    add_item(
        11,
        "obm:2025:Fase Única:Nível 2:Q06",
        "combinatoria",
        "Nível 2",
        "dificil",
        "torneios_grafos_desigualdades",
        "Otimização da soma dos quadrados dos graus de saída em um torneio completo de 9 jogadores",
        "Combinar contagem de partidas em um torneio com Cauchy-Schwarz e construção explícita do torneio regular.",
        "Total de partidas = C(9,2) = 36; por Cauchy-Schwarz Σ v_i² >= 36² / 9 = 144, atingido quando todo v_i = 4.",
        "Torneio todos-contra-todos de 9 jogadores sem empates e contagens de vitórias v_1, ..., v_9.",
        "Valor exato de Σ v_i e mínimo possível de Σ v_i² com construção explícita.",
        "Integrar teoria de torneios (grafos orientados) com desigualdade quadrática.",
        "Soma de quadrados de vitórias em um torneio",
        (
            "Em um torneio individual de tênis de mesa com $9$ competidores, cada dupla disputa "
            "exatamente uma partida, sempre havendo um vencedor. Indicando por $v_1, v_2, \\dots, v_9$ "
            "as quantidades de triunfos de cada atleta:\n\n"
            "a) Calcule $v_1 + v_2 + \\dots + v_9$.\n"
            "b) Prove que a cota mínima atingível pela soma quadrática $v_1^2 + v_2^2 + \\dots + v_9^2$ "
            "é $144$, construindo explicitamente uma tabela de resultados que realize essa cota."
        ),
        "Em (a), cada partida contribui com exatamente $1$ vitória no total. Em (b), aplique a desigualdade de Cauchy-Schwarz e construa um torneio circular onde todos vencem exatamente $4$ partidas.",
        (
            "**a)** Como cada par de jogadores disputa uma única partida e cada partida gera "
            "exatamente uma vitória:\n"
            "$$\\sum_{i=1}^{9} v_i = \\binom{9}{2} = \\frac{9 \\times 8}{2} = 36.$$\n\n"
            "**b)** Pela desigualdade de Cauchy-Schwarz:\n"
            "$$\\left(\\sum_{i=1}^{9} v_i^2\\right)\\left(\\sum_{i=1}^{9} 1^2\\right) \\ge \\left(\\sum_{i=1}^{9} v_i\\right)^2 \\implies 9\\sum_{i=1}^{9} v_i^2 \\ge 36^2 = 1\\,296 \\implies \\sum_{i=1}^{9} v_i^2 \\ge 144.$$\n\n"
            "A igualdade ocorre se, e somente se, $v_1 = v_2 = \\dots = v_9 = 4$. Para mostrar que "
            "esse valor é realizável, disponha os jogadores $0, 1, \\dots, 8$ em círculo e defina que "
            "o jogador $i$ vence os quatro jogadores seguintes no sentido horário: "
            "$i + 1, i + 2, i + 3, i + 4 \\pmod 9$. Assim, cada par joga exatamente uma vez e todos "
            "obtêm exatamente $4$ vitórias.\n\n"
            "**Resposta:** a) $36$; b) $144$."
        ),
        "total = 9 * 8 // 2\nmin_sq = (total**2) // 9\n# Verifica torneio regular\nwins = [0]*9\nfor i in range(9):\n    for step in range(1, 5):\n        wins[i] += 1\nassert sum(wins) == 36 and sum(w*w for w in wins) == 144\nRESULT = (total, min_sq)",
        "(36, 144)",
    )

    # 12 — N3 Q01 — algebra
    add_item(
        12,
        "obm:2025:Fase Única:Nível 3:Q01",
        "algebra",
        "Nível 3",
        "medio",
        "desigualdade_cauchy_schwarz",
        "Minimização de soma ponderada de inversos sob restrição linear positiva",
        "Aplicar a desigualdade de Cauchy-Schwarz (forma de Engel/Titu) com análise de igualdade.",
        "(a+b+c)(1/a + 4/b + 9/c) >= (1 + 2 + 3)² = 36 => 1/a + 4/b + 9/c >= 6.",
        "Três reais positivos a, b, c com soma igual a 6.",
        "Valor mínimo de 1/a + 4/b + 9/c e terna (a, b, c) em que ele é atingido.",
        "Exigir demonstração rigorosa da cota e exibição do ponto de igualdade.",
        "Mínimo de uma soma ponderada de inversos",
        (
            "Três grandezas reais estritamente positivas $a, b, c$ obedecem à restrição linear "
            "$a + b + c = 6$. Demonstre qual é a cota inferior exata da soma racional:\n"
            "$$E = \\frac{1}{a} + \\frac{4}{b} + \\frac{9}{c},$$\n"
            "exibindo a terna $(a, b, c)$ que alcança essa cota."
        ),
        "Multiplique $E$ por $(a + b + c)$ e aplique a desigualdade de Cauchy-Schwarz aos vetores $(\\sqrt{a}, \\sqrt{b}, \\sqrt{c})$ e $(1/\\sqrt{a}, 2/\\sqrt{b}, 3/\\sqrt{c})$.",
        (
            "Pela desigualdade de Cauchy-Schwarz (forma de Engel):\n"
            "$$(a + b + c)\\left(\\frac{1^2}{a} + \\frac{2^2}{b} + \\frac{3^2}{c}\\right) \\ge (1 + 2 + 3)^2 = 36.$$\n\n"
            "Como $a + b + c = 6$, obtemos:\n"
            "$$6E \\ge 36 \\implies E \\ge 6.$$\n\n"
            "A igualdade vale se, e somente se, $\\dfrac{1}{a} = \\dfrac{2}{b} = \\dfrac{3}{c} = k$, "
            "isto é, $a = 1/k$, $b = 2/k$ e $c = 3/k$. Somando:\n"
            "$$\\frac{6}{k} = 6 \\implies k = 1 \\implies (a, b, c) = (1, 2, 3).$$\n\n"
            "Para $(1, 2, 3)$, confirma-se $E = 1 + 2 + 3 = 6$.\n\n"
            "**Resposta:** Valor mínimo $6$, atingido exclusivamente em $(a, b, c) = (1, 2, 3)$."
        ),
        "from fractions import Fraction\nE = Fraction(1, 1) + Fraction(4, 2) + Fraction(9, 3)\nRESULT = int(E)",
        "6",
    )

    # 13 — N3 Q02 — geometria (SVG)
    add_item(
        13,
        "obm:2025:Fase Única:Nível 3:Q02",
        "geometria",
        "Nível 3",
        "dificil",
        "cevianas_areas_geometria",
        "Identidade de áreas para três cevianas concorrentes em um triângulo",
        "Demonstrar e usar PD/AD + PE/BE + PF/CF = 1 via razões de áreas.",
        "[PBC]/[ABC] = PD/AD, [PCA]/[ABC] = PE/BE e [PAB]/[ABC] = PF/CF; somando resulta 1.",
        "Triângulo ABC com cevianas AD, BE, CF concorrentes em P, sendo PD/AD = 1/5 e PE/BE = 1/4.",
        "Valor exato da razão PF/CF.",
        "Demonstrar a relação clássica de áreas antes de substituir os valores.",
        "Razão de segmentos em cevianas concorrentes",
        (
            "Observe o esquema triangular $ABC$, cujas três cevianas $AD$, $BE$ e $CF$ encontram-se "
            "simultaneamente no ponto interior $P$. Conhecendo as proporções $\\dfrac{PD}{AD} = \\dfrac{1}{5}$ "
            "e $\\dfrac{PE}{BE} = \\dfrac{1}{4}$, obtenha a fração irredutível correspondente a $\\dfrac{PF}{CF}$."
        ),
        "Relacione $\\dfrac{PD}{AD}$ à razão entre as áreas dos triângulos $PBC$ e $ABC$ (que compartilham a mesma base $BC$).",
        (
            "Os triângulos $PBC$ e $ABC$ possuem a mesma base $BC$; portanto, a razão entre suas "
            "áreas iguala-se à razão entre suas alturas relativas a $BC$, que por semelhança de "
            "triângulos coincide com $\\dfrac{PD}{AD}$:\n"
            "$$\\frac{[PBC]}{[ABC]} = \\frac{PD}{AD}.$$\n\n"
            "Analogamente, $\\dfrac{[PCA]}{[ABC]} = \\dfrac{PE}{BE}$ e $\\dfrac{[PAB]}{[ABC]} = \\dfrac{PF}{CF}$. "
            "Somando as três igualdades:\n"
            "$$\\frac{PD}{AD} + \\frac{PE}{BE} + \\frac{PF}{CF} = \\frac{[PBC] + [PCA] + [PAB]}{[ABC]} = 1.$$\n\n"
            "Substituindo os dados:\n"
            "$$\\frac{PF}{CF} = 1 - \\frac{1}{5} - \\frac{1}{4} = \\frac{20 - 4 - 5}{20} = \\frac{11}{20}.$$\n\n"
            "**Resposta:** $\\dfrac{11}{20}$."
        ),
        "from fractions import Fraction\nRESULT = str(1 - Fraction(1, 5) - Fraction(1, 4))",
        "11/20",
        figure=QuestionFigure(
            url="/figures/obm-b1-13-triangulo-cevians.svg",
            alt="Triângulo ABC com três cevianas AD, BE e CF concorrentes em um ponto interior P.",
            caption="Cevianas AD, BE e CF concorrentes no ponto interno P.",
        ),
        figure_archetype="triangulo_cevianas_concorrentes",
    )

    # 14 — N3 Q03 — teoria-dos-numeros
    add_item(
        14,
        "obm:2025:Fase Única:Nível 3:Q03",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "pequeno_teorema_fermat",
        "Cálculo de resto de soma de potências elevadas módulo primo 13",
        "Reduzir expoentes pelo Pequeno Teorema de Fermat e operar inversos modulares módulo 13.",
        "a^12 ≡ 1 (mod 13); 2026 = 12*168 + 10; 7^10 ≡ 7^-2 ≡ 4 e 11^10 ≡ (-2)^-2 ≡ 10 => soma ≡ 1 (mod 13).",
        "Expressão 7^2026 + 11^2026 dividida pelo primo 13.",
        "Resto exato dessa divisão inteira.",
        "Usar inversos modulares a^-2 (mod 13) para evitar potências longas.",
        "Resto de soma de potências módulo 13",
        (
            "Empregando congruências modulares e o Pequeno Teorema de Fermat, encontre o único "
            "representante no conjunto $\\{0, 1, \\dots, 12\\}$ congruente a $7^{2026} + 11^{2026}$ "
            "módulo $13$."
        ),
        "Pelo Pequeno Teorema de Fermat, $a^{12} \\equiv 1 \\pmod{13}$ para todo $a$ não divisível por $13$. Escreva $2026 = 12q + r$.",
        (
            "Como $13$ é primo e não divide $7$ nem $11$, o Pequeno Teorema de Fermat garante "
            "$7^{12} \\equiv 1 \\pmod{13}$ e $11^{12} \\equiv 1 \\pmod{13}$.\n\n"
            "Dividindo o expoente por $12$: $2026 = 12 \\times 168 + 10$. Logo:\n"
            "$$7^{2026} + 11^{2026} \\equiv 7^{10} + 11^{10} \\pmod{13}.$$\n\n"
            "Calculando cada parcela módulo $13$:\n"
            "- $7^2 = 49 \\equiv 10 \\equiv -3 \\pmod{13} \\implies 7^{10} = (7^2)^5 \\equiv (-3)^5 = -243 = -13 \\times 19 + 4 \\equiv 4 \\pmod{13}$;\n"
            "- $11 \\equiv -2 \\pmod{13} \\implies 11^{10} \\equiv (-2)^{10} = 1024 = 13 \\times 78 + 10 \\equiv 10 \\pmod{13}$.\n\n"
            "Somando os restos:\n"
            "$$7^{2026} + 11^{2026} \\equiv 4 + 10 = 14 \\equiv 1 \\pmod{13}.$$\n\n"
            "**Resposta:** Resto $1$."
        ),
        "RESULT = (pow(7, 2026, 13) + pow(11, 2026, 13)) % 13",
        "1",
    )

    # 15 — N3 Q04 — teoria-dos-numeros
    add_item(
        15,
        "obm:2025:Fase Única:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "medio",
        "valorizacao_p_adica_legendre",
        "Cálculo da valoração 5-ádica de 210! via fórmula de Legendre",
        "Aplicar a fórmula de Legendre para v_5(210!) e v_2(210!) determinando os zeros terminais.",
        "v_5(210!) = 42 + 8 + 1 = 51 < v_2(210!), logo 210! termina em exatamente 51 zeros.",
        "Fatorial 210! na base decimal.",
        "Maior expoente inteiro k tal que 10^k divide 210!.",
        "Exigir justificativa explícita de que v_2(210!) > v_5(210!).",
        "Fórmula de Legendre aplicada a 210!",
        (
            "Empregando a fórmula de Legendre para valorações $p$-ádicas, obtenha o maior inteiro "
            "$k \\ge 0$ tal que $10^k$ divida exatamente o fatorial $210!$, justificando por que o "
            "fator primo $5$ é o limitante."
        ),
        "Como $10 = 2 \\cdot 5$, o maior $k$ satisfaz $k = \\min(v_2(210!), v_5(210!))$. Some $\\lfloor 210/5^j \\rfloor$ para $j = 1, 2, 3$.",
        (
            "Cada fator $10$ na fatoração prima de $210!$ provém de um par $(2, 5)$. Portanto, o "
            "maior expoente procurado é $k = \\min\\bigl(v_2(210!),\\; v_5(210!)\\bigr)$.\n\n"
            "Pela fórmula de Legendre, o expoente do fator primo $5$ em $210!$ é:\n"
            "$$v_5(210!) = \\left\\lfloor \\frac{210}{5} \\right\\rfloor + \\left\\lfloor \\frac{210}{25} \\right\\rfloor + \\left\\lfloor \\frac{210}{125} \\right\\rfloor = 42 + 8 + 1 = 51.$$\n\n"
            "Como já há $\\lfloor 210/2 \\rfloor = 105 > 51$ múltiplos de $2$ entre $1$ e $210$, "
            "temos $v_2(210!) > 51 = v_5(210!)$. Logo, $k = 51$.\n\n"
            "**Resposta:** $k = 51$."
        ),
        "import math\ns = str(math.factorial(210))\nRESULT = len(s) - len(s.rstrip('0'))",
        "51",
    )

    # 16 — N3 Q05 — combinatoria
    add_item(
        16,
        "obm:2025:Fase Única:Nível 3:Q05",
        "combinatoria",
        "Nível 3",
        "dificil",
        "inclusao_exclusao_composicoes",
        "Distribuição de 12 esferas idênticas em 4 urnas distintas com limites inferior e superior",
        "Combinar mudança de variável com Princípio da Inclusão-Exclusão para contar soluções inteiras limitadas.",
        "y_i = x_i - 1 => Σ y_i = 8 com 0 <= y_i <= 4 => C(11,3) - 4*C(6,3) = 165 - 80 = 85.",
        "Equação x_1 + x_2 + x_3 + x_4 = 12 com 1 <= x_i <= 5.",
        "Número de soluções inteiras (distribuições distintas).",
        "Combinar cota inferior e cota superior via Inclusão-Exclusão limpa.",
        "Composições limitadas por Inclusão-Exclusão",
        (
            "De quantas maneiras podemos distribuir $12$ esferas idênticas em $4$ urnas distintas "
            "(numeradas de $1$ a $4$) de modo que cada urna contenha pelo menos $1$ esfera e no "
            "máximo $5$ esferas?"
        ),
        "Faça $y_i = x_i - 1$ para obter $y_1 + y_2 + y_3 + y_4 = 8$ com $0 \\le y_i \\le 4$, e subtraia os casos em que alguma variável satisfaz $y_i \\ge 5$.",
        (
            "Seja $x_i$ o número de esferas na urna $i$ ($1 \\le i \\le 4$). Queremos contar as "
            "soluções inteiras de $x_1 + x_2 + x_3 + x_4 = 12$ com $1 \\le x_i \\le 5$.\n\n"
            "Definindo $y_i = x_i - 1$, o problema equivale a contar as soluções inteiras não negativas de:\n"
            "$$y_1 + y_2 + y_3 + y_4 = 8, \\quad \\text{com } 0 \\le y_i \\le 4.$$\n\n"
            "- Sem a restrição superior, há $\\binom{8 + 4 - 1}{4 - 1} = \\binom{11}{3} = 165$ soluções.\n"
            "- Se uma variável específica viola o limite (digamos $y_1 \\ge 5$), fazendo $y_1' = y_1 - 5 \\ge 0$ "
            "obtemos $y_1' + y_2 + y_3 + y_4 = 3$, que possui $\\binom{3 + 4 - 1}{3} = \\binom{6}{3} = 20$ soluções.\n"
            "- É impossível duas variáveis serem simultaneamente $\\ge 5$, pois $5 + 5 = 10 > 8$.\n\n"
            "Pelo Princípio da Inclusão-Exclusão:\n"
            "$$165 - 4 \\times 20 = 165 - 80 = 85.$$\n\n"
            "**Resposta:** $85$ maneiras."
        ),
        "from itertools import product\nRESULT = sum(1 for t in product(range(1, 6), repeat=4) if sum(t) == 12)",
        "85",
    )

    # 17 — N3 Q06 — geometria
    add_item(
        17,
        "obm:2025:Fase Única:Nível 3:Q06",
        "geometria",
        "Nível 3",
        "dificil",
        "relacoes_metricas_triangulo_heron",
        "Cálculo da área, inraio e circunraio do triângulo herônico 13-14-15",
        "Aplicar fórmula de Heron, K = r·s e K = abc/(4R) no triângulo de lados 13, 14 e 15.",
        "s = 21, K = 84, r = 84/21 = 4 e R = (13·14·15)/(4·84) = 65/8.",
        "Triângulo ABC de lados a = 13, b = 14 e c = 15.",
        "Área K, raio da circunferência inscrita r e raio da circunferência circunscrita R.",
        "Integrar os três invariantes clássicos (K, r, R) em demonstração concisa.",
        "Inraio e circunraio de um triângulo herônico",
        (
            "Considere um triângulo $ABC$ cujos lados medem $13$, $14$ e $15$. Calcule:\n\n"
            "a) a área $K$ do triângulo $ABC$;\n"
            "b) o raio $r$ da circunferência inscrita;\n"
            "c) o raio $R$ da circunferência circunscrita."
        ),
        "Calcule o semiperímetro $s = 21$, use a fórmula de Heron para $K$, e em seguida aplique $K = r \\cdot s$ e $K = \\dfrac{abc}{4R}$.",
        (
            "**a)** O semiperímetro é $s = \\dfrac{13 + 14 + 15}{2} = 21$. Pela fórmula de Heron:\n"
            "$$K = \\sqrt{21(21 - 13)(21 - 14)(21 - 15)} = \\sqrt{21 \\cdot 8 \\cdot 7 \\cdot 6} = \\sqrt{(3 \\cdot 7) \\cdot (2^3) \\cdot 7 \\cdot (2 \\cdot 3)} = 2^2 \\cdot 3 \\cdot 7 = 84.$$\n\n"
            "**b)** Como $K = r \\cdot s$:\n"
            "$$r = \\frac{K}{s} = \\frac{84}{21} = 4.$$\n\n"
            "**c)** Da identidade $K = \\dfrac{abc}{4R}$:\n"
            "$$R = \\frac{13 \\times 14 \\times 15}{4 \\times 84} = \\frac{13 \\times 14 \\times 15}{4 \\times 6 \\times 14} = \\frac{13 \\times 15}{24} = \\frac{65}{8}.$$\n\n"
            "**Resposta:** a) $84$; b) $4$; c) $\\dfrac{65}{8}$ (ou $8{,}125$)."
        ),
        "from fractions import Fraction\ns = 21\nK = int((s*(s-13)*(s-14)*(s-15))**0.5)\nr = Fraction(K, s)\nR = Fraction(13*14*15, 4*K)\nRESULT = (K, int(r), str(R))",
        "(84, 4, '65/8')",
    )

    # 18 — Universitário Q01 — teoria-dos-numeros
    add_item(
        18,
        "obm:2025:Fase Única:Universitário:Q01",
        "teoria-dos-numeros",
        "Universitário",
        "medio",
        "residuos_potencias_mod16",
        "Obstrução local módulo 16 para soma de duas quartas potências",
        "Determinar os resíduos quárticos módulo 16 e usá-los para provar inexistência de solução inteira.",
        "x par => x^4 ≡ 0 (mod 16); x ímpar => x^4 ≡ 1 (mod 16), logo x^4 + y^4 ∈ {0, 1, 2} (mod 16).",
        "Equação diofantina x^4 + y^4 = 16z + 7 nos inteiros.",
        "Conjunto de restos de x^4 + y^4 módulo 16 e prova de inexistência de soluções inteiras.",
        "Aplicar análise de obstrução local módulo 16.",
        "Obstrução módulo 16 para quartas potências",
        (
            "a) Liste todos os resíduos possíveis da expressão biquadrática $x^4 + y^4$ módulo $16$, "
            "percorrendo $x, y \\in \\mathbb{Z}$.\n"
            "b) Deduzindo uma contradição aritmética, demonstre que a equação diofantina "
            "$x^4 + y^4 = 16z + 7$ não possui nenhuma terna solução inteira $(x, y, z)$."
        ),
        "Analise separadamente os casos $x$ par e $x = 2k + 1$ ímpar, observando que $(2k + 1)^2 = 4k(k + 1) + 1 \\equiv 1 \\pmod 8$.",
        (
            "**a)** Para qualquer inteiro $a$:\n"
            "- Se $a$ é par, então $2 \\mid a \\implies 2^4 = 16 \\mid a^4$, logo $a^4 \\equiv 0 \\pmod{16}$.\n"
            "- Se $a = 2k + 1$ é ímpar, então $a^2 = 4k(k + 1) + 1$. Como $k(k + 1)$ é sempre par, "
            "$a^2 = 8m + 1$ para algum $m \\in \\mathbb{Z}$. Elevando ao quadrado:\n"
            "$$a^4 = (8m + 1)^2 = 64m^2 + 16m + 1 \\equiv 1 \\pmod{16}.$$\n\n"
            "Assim, tanto $x^4$ quanto $y^4$ pertencem a $\\{0, 1\\} \\pmod{16}$, o que restringe a soma "
            "$x^4 + y^4$ aos restos $\\{0, 1, 2\\} \\pmod{16}$.\n\n"
            "**b)** Na equação $x^4 + y^4 = 16z + 7$, o lado direito deixa resto $7$ módulo $16$, "
            "enquanto o lado esquerdo só pode deixar restos $0$, $1$ ou $2$. Logo, não há solução inteira.\n\n"
            "**Resposta:** a) $\\{0, 1, 2\\}$; b) Demonstrado pela incongruência módulo $16$."
        ),
        "rems = sorted({(x**4 + y**4) % 16 for x in range(16) for y in range(16)})\nRESULT = (rems, 7 in rems)",
        "([0, 1, 2], False)",
    )

    # 19 — Universitário Q02 — teoria-dos-numeros
    add_item(
        19,
        "obm:2025:Fase Única:Universitário:Q02",
        "teoria-dos-numeros",
        "Universitário",
        "medio",
        "teorema_euler_totiente",
        "Determinação dos dois últimos dígitos de 23^82 pelo Teorema de Euler",
        "Calcular φ(100) e aplicar o Teorema de Euler para reduzir 23^82 módulo 100.",
        "mdc(23, 100)=1 e φ(100)=40 => 23^40 ≡ 1 (mod 100) => 23^82 ≡ 23^2 = 529 ≡ 29 (mod 100).",
        "Potência 23^82 na base decimal.",
        "Os dois últimos algarismos (resto módulo 100) de 23^82.",
        "Usar o Teorema de Euler diretamente sobre o módulo composto 100.",
        "Dois últimos dígitos pelo Teorema de Euler",
        (
            "Utilizando a função totiente de Euler $\\varphi(n)$ e o Teorema de Euler, determine os "
            "dois últimos algarismos da representação decimal de $23^{82}$."
        ),
        "Os dois últimos dígitos correspondem ao resto módulo $100$. Calcule $\\varphi(100)$ e observe que $\\operatorname{mdc}(23, 100) = 1$.",
        (
            "Queremos calcular $23^{82} \\pmod{100}$. Como $100 = 2^2 \\cdot 5^2$, a função totiente de Euler vale:\n"
            "$$\\varphi(100) = 100\\left(1 - \\frac{1}{2}\\right)\\left(1 - \\frac{1}{5}\\right) = 40.$$\n\n"
            "Sendo $\\operatorname{mdc}(23, 100) = 1$, o Teorema de Euler garante $23^{40} \\equiv 1 \\pmod{100}$. "
            "Como $82 = 2 \\times 40 + 2$, segue que:\n"
            "$$23^{82} = (23^{40})^2 \\cdot 23^2 \\equiv 1^2 \\cdot 529 \\equiv 29 \\pmod{100}.$$\n\n"
            "**Resposta:** Os dois últimos algarismos são $29$."
        ),
        "RESULT = pow(23, 82, 100)",
        "29",
    )

    # 20 — Universitário Q03 — teoria-dos-numeros
    add_item(
        20,
        "obm:2025:Fase Única:Universitário:Q03",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "soma_coprimos_totiente",
        "Cálculo da soma de todos os inteiros menores que 2025 e coprimos com 2025",
        "Demonstrar a identidade de pareamento Σ_{gcd(k,n)=1} k = n·φ(n)/2 e aplicá-la a n = 2025.",
        "gcd(k, n)=1 <=> gcd(n-k, n)=1; pareando k com n-k obtém-se S = n·φ(n)/2 = 2025·1080/2 = 1093500.",
        "Conjunto dos inteiros k ∈ {1, ..., 2025} coprimos com 2025.",
        "Soma exata desses inteiros.",
        "Exigir prova do pareamento simétrico k <-> n - k.",
        "Soma dos inteiros coprimos com 2025",
        (
            "Considere o conjunto $U$ formado por todos os inteiros $k$ satisfazendo $1 \\le k \\le 2025$ "
            "e $\\operatorname{mdc}(k, 2025) = 1$. Utilizando simetria de pareamento e a função totiente "
            "de Euler, obtenha a soma aritmética $S$ de todos os elementos de $U$."
        ),
        "Observe que, para $n > 1$, $\\operatorname{mdc}(k, n) = 1$ se, e somente se, $\\operatorname{mdc}(n - k, n) = 1$.",
        (
            "Para qualquer $n > 1$ e $1 \\le k < n$, tem-se $\\operatorname{mdc}(k, n) = \\operatorname{mdc}(n - k, n)$. "
            "Logo, $k$ pertence ao conjunto $U_n = \\{1 \\le k \\le n : \\operatorname{mdc}(k, n) = 1\\}$ "
            "se, e somente se, $n - k \\in U_n$.\n\n"
            "Somando os elementos de $U_n$ em ordem direta e reversa:\n"
            "$$2S = \\sum_{k \\in U_n} \\bigl(k + (n - k)\\bigr) = n \\cdot |U_n| = n \\cdot \\varphi(n) \\implies S = \\frac{n\\,\\varphi(n)}{2}.$$\n\n"
            "Fatorando $2025 = 45^2 = 3^4 \\cdot 5^2$, calculamos:\n"
            "$$\\varphi(2025) = 2025\\left(1 - \\frac{1}{3}\\right)\\left(1 - \\frac{1}{5}\\right) = 2025 \\cdot \\frac{2}{3} \\cdot \\frac{4}{5} = 1\\,080.$$\n\n"
            "Portanto:\n"
            "$$S = \\frac{2025 \\times 1\\,080}{2} = 2025 \\times 540 = 1\\,093\\,500.$$\n\n"
            "**Resposta:** $1\\,093\\,500$."
        ),
        "import math\nRESULT = sum(k for k in range(1, 2026) if math.gcd(k, 2025) == 1)",
        "1093500",
    )

    # 21 — Universitário Q04 — algebra
    add_item(
        21,
        "obm:2025:Fase Única:Universitário:Q04",
        "algebra",
        "Universitário",
        "dificil",
        "algebra_linear_autovalores",
        "Cálculo de autovalores e do traço da sexta potência de uma matriz 2×2",
        "Obter o polinômio característico de uma matriz 2×2 e usar invariância do traço para tr(A^6) = λ_1^6 + λ_2^6.",
        "p(λ) = λ² - 3λ + 2 = (λ-1)(λ-2) => autovalores 1 e 2 => tr(A^6) = 1^6 + 2^6 = 65.",
        "Matriz real A = [[5, -2], [6, -2]].",
        "Autovalores de A e valor exato do traço de A^6.",
        "Evitar multiplicação bruta de matrizes usando autovalores.",
        "Autovalores e traço de uma potência matricial",
        (
            "Considere a matriz real $A = \\begin{pmatrix} 5 & -2 \\\\ 6 & -2 \\end{pmatrix}$. "
            "Determine os autovalores de $A$ e calcule o traço da matriz $A^6$."
        ),
        "O polinômio característico de uma matriz $2 \\times 2$ é $\\lambda^2 - \\operatorname{tr}(A)\\lambda + \\det(A) = 0$. Se os autovalores são $\\lambda_1, \\lambda_2$, então $\\operatorname{tr}(A^k) = \\lambda_1^k + \\lambda_2^k$.",
        (
            "O traço e o determinante de $A$ valem:\n"
            "$$\\operatorname{tr}(A) = 5 + (-2) = 3 \\quad \\text{e} \\quad \\det(A) = 5(-2) - (-2)(6) = -10 + 12 = 2.$$\n\n"
            "Logo, o polinômio característico é:\n"
            "$$p(\\lambda) = \\lambda^2 - 3\\lambda + 2 = (\\lambda - 1)(\\lambda - 2) = 0,$$\n"
            "fornecendo os autovalores distintos $\\lambda_1 = 1$ e $\\lambda_2 = 2$.\n\n"
            "Como $A$ tem autovalores distintos, ela é diagonalizável ($A = P D P^{-1}$ com "
            "$D = \\operatorname{diag}(1, 2)$). Assim, $A^6 = P D^6 P^{-1}$ tem traço:\n"
            "$$\\operatorname{tr}(A^6) = \\operatorname{tr}(D^6) = 1^6 + 2^6 = 1 + 64 = 65.$$\n\n"
            "**Resposta:** Autovalores $1$ e $2$; $\\operatorname{tr}(A^6) = 65$."
        ),
        "import sympy as sp\nA = sp.Matrix([[5, -2], [6, -2]])\nRESULT = int((A**6).trace())",
        "65",
    )

    # 22 — Universitário Q05 — algebra
    add_item(
        22,
        "obm:2025:Fase Única:Universitário:Q05",
        "algebra",
        "Universitário",
        "dificil",
        "polinomios_somas_newton",
        "Cálculo da soma dos cubos das raízes complexas de um polinômio cúbico via Somas de Newton",
        "Aplicar as relações de Girard e a recorrência das Somas de Newton a um polinômio mônico de grau 3.",
        "s_1 = 4, s_2 = s_1² - 2e_2 = 6, s_3 = 4s_2 - 5s_1 + 3·3 = 24 - 20 + 9 = 13.",
        "Polinômio P(x) = x^3 - 4x^2 + 5x - 3 com raízes complexas r_1, r_2, r_3.",
        "Valor exato de r_1^3 + r_2^3 + r_3^3.",
        "Usar Somas de Newton diretamente a partir da equação P(r_i) = 0.",
        "Somas de Newton em um polinômio cúbico",
        (
            "Considere o polinômio mônico cúbico $P(x) = x^3 - 4x^2 + 5x - 3$, cujas três raízes "
            "complexas são denotadas por $r_1, r_2, r_3$. Sem extrair explicitamente as raízes, "
            "obtenha o valor numérico de $r_1^3 + r_2^3 + r_3^3$ mediante identidades simétricas."
        ),
        "Denote $s_k = r_1^k + r_2^k + r_3^k$. Use Girard para achar $s_1$ e $s_2$, e some $P(r_i) = 0$ para $i = 1, 2, 3$ a fim de obter $s_3$.",
        (
            "Pelas relações de Girard para $P(x) = x^3 - 4x^2 + 5x - 3$, temos:\n"
            "$$s_1 = r_1 + r_2 + r_3 = 4, \\qquad e_2 = r_1 r_2 + r_2 r_3 + r_3 r_1 = 5.$$\n\n"
            "A soma dos quadrados vale:\n"
            "$$s_2 = r_1^2 + r_2^2 + r_3^2 = s_1^2 - 2e_2 = 4^2 - 2(5) = 16 - 10 = 6.$$\n\n"
            "Como cada raiz satisfaz $r_i^3 = 4r_i^2 - 5r_i + 3$, somando para $i = 1, 2, 3$ obtemos:\n"
            "$$s_3 = 4s_2 - 5s_1 + 9 = 4(6) - 5(4) + 9 = 24 - 20 + 9 = 13.$$\n\n"
            "**Resposta:** $13$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nroots = sp.roots(x**3 - 4*x**2 + 5*x - 3, x)\nval = sp.simplify(sum(r**3 * m for r, m in roots.items()))\nRESULT = int(val)",
        "13",
    )

    # 23 — Universitário Q06 — algebra
    add_item(
        23,
        "obm:2025:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dificil",
        "calculo_integral_simetria",
        "Cálculo de integral trigonométrica definida pela propriedade de reflexão de King",
        "Aplicar a substituição u = π/2 - x para avaliar integral trigonométrica simétrica sem primitiva elementar.",
        "I = ∫ sen³x/(sen³x+cos³x) dx = ∫ cos³u/(cos³u+sen³u) du => 2I = ∫_0^{π/2} 1 dx = π/2 => I = π/4.",
        "Integral definida I = ∫_0^{π/2} sen³(x) / (sen³(x) + cos³(x)) dx.",
        "Valor exato de I.",
        "Explorar simetria integranda clássica de nível universitário.",
        "Integral definida por simetria trigonométrica",
        (
            "Avalie a integral trigonométrica definida:\n"
            "$$I = \\int_{0}^{\\pi/2} \\frac{\\operatorname{sen}^3 x}{\\operatorname{sen}^3 x + \\cos^3 x}\\,dx$$\n"
            "explorando uma mudança de variável simétrica no intervalo $[0, \\pi/2]$."
        ),
        "Efetue a mudança de variável $u = \\dfrac{\\pi}{2} - x$ e some a integral obtida com a integral original $I$.",
        (
            "Efetuando a substituição $u = \\dfrac{\\pi}{2} - x$ (com $dx = -du$), os limites de "
            "integração $x = 0$ e $x = \\dfrac{\\pi}{2}$ correspondem a $u = \\dfrac{\\pi}{2}$ e $u = 0$. "
            "Como $\\operatorname{sen}(\\frac{\\pi}{2} - u) = \\cos u$ e $\\cos(\\frac{\\pi}{2} - u) = \\operatorname{sen} u$, resulta:\n"
            "$$I = \\int_{\\pi/2}^{0} \\frac{\\cos^3 u}{\\cos^3 u + \\operatorname{sen}^3 u}(-du) = \\int_{0}^{\\pi/2} \\frac{\\cos^3 x}{\\operatorname{sen}^3 x + \\cos^3 x}\\,dx.$$\n\n"
            "Somando essa expressão à definição original de $I$:\n"
            "$$2I = \\int_{0}^{\\pi/2} \\frac{\\operatorname{sen}^3 x + \\cos^3 x}{\\operatorname{sen}^3 x + \\cos^3 x}\\,dx = \\int_{0}^{\\pi/2} 1\\,dx = \\frac{\\pi}{2}.$$\n\n"
            "Portanto, $I = \\dfrac{\\pi}{4}$.\n\n"
            "**Resposta:** $\\dfrac{\\pi}{4}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\n# Propriedade de simetria: 2I = integral_0^{pi/2} 1 dx\nI = sp.integrate(1, (x, 0, sp.pi/2)) / 2\nRESULT = str(I)",
        "pi/4",
    )

    # 24 — 2024 N1 Q01 — teoria-dos-numeros
    add_item(
        24,
        "obm:2024:Fase Única:Nível 1:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "facil",
        "divisibilidade_restos_iguais",
        "Maior inteiro de três algarismos deixando resto 4 nas divisões por 7 e por 11",
        "Traduzir restos iguais em divisibilidade da diferença pelo mínimo múltiplo comum.",
        "n - 4 múltiplo de mmc(7, 11) = 77; maior 77k + 4 <= 999 ocorre em k = 12 => n = 928.",
        "Inteiro de três algarismos com resto 4 ao dividir por 7 e por 11.",
        "Maior inteiro de três algarismos satisfazendo ambas as condições.",
        "Focar na maximização limitada a 3 dígitos com resto comum 4.",
        "Maior número de três dígitos com resto comum",
        (
            "Um número natural $n$ possui exatamente três dígitos na base dez e apresenta resto "
            "igual a $4$ tanto ao ser dividido por $7$ quanto ao ser dividido por $11$. Encontre o "
            "maior valor admissível para $n$."
        ),
        "Se $n$ deixa resto $4$ na divisão por $7$ e por $11$, então $n - 4$ é divisível simultaneamente por $7$ e por $11$.",
        (
            "Como $n$ deixa resto $4$ tanto por $7$ quanto por $11$, o número $n - 4$ é múltiplo de "
            "ambos. Sendo $\\operatorname{mdc}(7, 11) = 1$, temos:\n"
            "$$\\operatorname{mmc}(7, 11) = 77 \\mid (n - 4) \\implies n = 77k + 4.$$\n\n"
            "Buscamos o maior $n \\le 999$:\n"
            "$$77k + 4 \\le 999 \\implies 77k \\le 995 \\implies k \\le \\left\\lfloor \\frac{995}{77} \\right\\rfloor = 12.$$\n\n"
            "Para $k = 12$, obtemos:\n"
            "$$n = 77 \\times 12 + 4 = 924 + 4 = 928.$$\n\n"
            "**Resposta:** $928$."
        ),
        "RESULT = max(n for n in range(100, 1000) if n % 7 == 4 and n % 11 == 4)",
        "928",
    )

    # 25 — 2024 N1 Q02 — combinatoria
    add_item(
        25,
        "obm:2024:Fase Única:Nível 1:Q02",
        "combinatoria",
        "Nível 1",
        "medio",
        "permutacoes_com_bloco",
        "Permutação de livros distintos em prateleira mantendo bloco de Geometria unido",
        "Aplicar o método de agrupamento em bloco único combinado ao princípio multiplicativo.",
        "Tratar os 3 livros de Geometria como 1 bloco: 6! ordenações externas × 3! internas = 4 320.",
        "5 livros distintos de Álgebra e 3 livros distintos de Geometria.",
        "Número total de ordenações em fila mantendo os 3 livros de Geometria sempre adjacentes.",
        "Justificar claramente o papel das permutações externas e internas do bloco.",
        "Ordenação em bloco na prateleira de matemática",
        (
            "Uma prateleira abriga $5$ obras distintas de Álgebra e $3$ obras distintas de Geometria. "
            "Calcule o número total de permutações lineares dessas $8$ obras nas quais o trio de "
            "Geometria permanece sempre contíguo."
        ),
        "Amarre os $3$ livros de Geometria como se fossem um único bloco, conte as permutações dos $6$ objetos resultantes e multiplique pelas permutações internas do bloco.",
        (
            "Considerando os $3$ livros de Geometria como um único bloco inseparável, passamos a "
            "ordenar $5 + 1 = 6$ objetos distintos (os $5$ livros de Álgebra e o bloco de Geometria), "
            "o que pode ser feito de $6! = 720$ maneiras.\n\n"
            "Em cada uma dessas configurações, os $3$ livros de Geometria podem ser permutados entre "
            "si dentro do bloco de $3! = 6$ maneiras.\n\n"
            "Pelo princípio multiplicativo:\n"
            "$$6! \\times 3! = 720 \\times 6 = 4\\,320.$$\n\n"
            "**Resposta:** $4\\,320$ maneiras."
        ),
        "import math\nRESULT = math.factorial(6) * math.factorial(3)",
        "4320",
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
