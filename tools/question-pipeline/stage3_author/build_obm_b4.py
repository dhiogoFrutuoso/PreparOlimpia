"""Construtor do lote obm_b4 (25 questões autorais dissertativas OBM 2022/2021 Nível 1 a Universitário)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b4"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["editorial_formal"]

    # 1. Quadrado PQRS com triângulo equilátero interno PQT (obm-b4-01-quadrado-triangulo-equilatero.svg)
    svg1 = EditorialSvg(420, 270, "Quadrado PQRS com triângulo equilátero interno PQT sobre a base PQ e triângulo sombreado TRS", bg=th["bg"])
    x0, y0, s = 120, 35, 180
    # S(120,35), R(300,35), Q(300,215), P(120,215)
    S = (x0, y0)
    R = (x0 + s, y0)
    Q = (x0 + s, y0 + s)
    P = (x0, y0 + s)
    # T acima de PQ com altura s*sqrt(3)/2 ≈ 155.88
    T = (x0 + s / 2, y0 + s - s * (3**0.5) / 2)
    svg1.rect(x0, y0, s, s, fill=th["surface"], stroke=th["ink"], stroke_width=2.2)
    svg1.polygon([P, Q, T], fill=th["primary_soft"], stroke=th["primary"], stroke_width=1.8)
    svg1.polygon([T, R, S], fill=th["accent_soft"], stroke=th["accent"], stroke_width=2.0)
    for pt, lbl, ox, oy in [
        (P, "P", -14, 14),
        (Q, "Q", 14, 14),
        (R, "R", 14, -8),
        (S, "S", -14, -8),
        (T, "T", 0, 18),
    ]:
        svg1.circle(pt[0], pt[1], 3.5, fill=th["ink"], stroke="none")
        svg1.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg1.text(x0 + s / 2, y0 + s + 22, "10", fill=th["ink"], size=12, weight=700)
    svg1.text(x0 - 20, y0 + s / 2, "10", fill=th["ink"], size=12, weight=700)
    (FIGURES_DIR / "obm-b4-01-quadrado-triangulo-equilatero.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Dois postes e cabos cruzados — média harmônica (obm-b4-06-escada-semelhanca.svg)
    svg2 = EditorialSvg(480, 260, "Dois postes verticais de alturas 6 e 12 ligados por cabos cruzados que se interceptam à altura H", bg=th["bg"])
    base_y = 220
    xA, xB = 90, 390
    h1, h2 = 84, 168  # proporção 6:12
    A = (xA, base_y)
    B = (xB, base_y)
    C = (xA, base_y - h1)
    D = (xB, base_y - h2)
    # Interseção E de AD e BC: razão x = 1/3 -> xE = 90 + 100 = 190, hE = 56
    xE = xA + (xB - xA) / 3
    yE = base_y - 56
    svg2.line(40, base_y, 440, base_y, stroke=th["ink"], stroke_width=2.2)
    svg2.line(A[0], A[1], C[0], C[1], stroke=th["ink"], stroke_width=2.8)
    svg2.line(B[0], B[1], D[0], D[1], stroke=th["ink"], stroke_width=2.8)
    svg2.line(A[0], A[1], D[0], D[1], stroke=th["primary"], stroke_width=2.0)
    svg2.line(B[0], B[1], C[0], C[1], stroke=th["primary"], stroke_width=2.0)
    svg2.line(xE, yE, xE, base_y, stroke=th["accent"], stroke_width=2.2, dash="5,4")
    for pt, lbl, ox, oy in [
        (A, "A", -14, 16),
        (B, "B", 14, 16),
        (C, "C", -14, -8),
        (D, "D", 14, -8),
        ((xE, yE), "E", 0, -12),
        ((xE, base_y), "F", 0, 18),
    ]:
        svg2.circle(pt[0], pt[1], 3.5, fill=th["accent"] if lbl == "E" else th["ink"], stroke="none")
        svg2.text(pt[0] + ox, pt[1] + oy, lbl, fill=th["ink"], size=13, weight=700)
    svg2.text(xA - 22, base_y - h1 / 2, "6", fill=th["ink"], size=13, weight=700)
    svg2.text(xB + 22, base_y - h2 / 2, "12", fill=th["ink"], size=13, weight=700)
    svg2.text(xE + 14, base_y - 26, "H", fill=th["accent"], size=13, weight=700)
    (FIGURES_DIR / "obm-b4-06-escada-semelhanca.svg").write_text(svg2.render(), encoding="utf-8")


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

    # 01 — 2022 N2 Q03 — geometria (SVG)
    add_item(
        1,
        "obm:2022:Fase Única:Nível 2:Q03",
        "geometria",
        "Nível 2",
        "dificil",
        "quadrado_triangulo_equilatero_interno",
        "Ângulo obtuso e área do triângulo superior TRS formado por triângulo equilátero interno em quadrado",
        "Explorar isosceles laterais PST e QRT (ângulos de 30°, 75°, 75°) para obter ângulos e área de TRS.",
        "∠SPT = 30° e PS = PT = 10 => ∠PST = 75° => ∠TSR = 15° => ∠STR = 150°; altura de T a RS vale 10 - 5√3 => [TRS] = 25(2 - √3).",
        "Quadrado PQRS de lado 10 com triângulo equilátero interno PQT.",
        "Medida do ângulo ∠STR e área exata da região triangular superior TRS.",
        "Combinar caça a ângulos isósceles com cálculo de altura complementar.",
        "Triângulo equilátero inserido em um quadrado",
        (
            "No esquema, o quadrado $PQRS$ tem aresta medindo $10$ e contém em sua região interior o "
            "triângulo $PQT$ de três lados iguais a $10$, erguido sobre o bordo $PQ$.\n\n"
            "a) Obtenha o valor angular de $\\angle STR$.\n"
            "b) Encontre a área exata da região sombreada $TRS$."
        ),
        "Note que $PS = PT = 10$ e $\\angle SPT = 90^\\circ - 60^\\circ = 30^\\circ$, tornando $PST$ isósceles. Para a área, subtraia a altura do triângulo equilátero do lado do quadrado.",
        (
            "**a)** Como $PQRS$ é quadrado e $PQT$ é equilátero, temos $PS = PQ = PT = 10$ e "
            "$\\angle SPT = 90^\\circ - 60^\\circ = 30^\\circ$.\n\n"
            "No triângulo isósceles $PST$:\n"
            "$$\\angle PST = \\angle PTS = \\frac{180^\\circ - 30^\\circ}{2} = 75^\\circ.$$\n\n"
            "Logo, $\\angle TSR = 90^\\circ - 75^\\circ = 15^\\circ$. Por simetria, "
            "$\\angle TRS = 15^\\circ$, donde:\n"
            "$$\\angle STR = 180^\\circ - 15^\\circ - 15^\\circ = 150^\\circ.$$\n\n"
            "**b)** A altura do triângulo equilátero $PQT$ vale $\\dfrac{10\\sqrt{3}}{2} = 5\\sqrt{3}$. "
            "Portanto, a distância perpendicular de $T$ até o lado superior $RS$ mede $10 - 5\\sqrt{3}$, "
            "e a área de $TRS$ é:\n"
            "$$[TRS] = \\frac{10 \\cdot (10 - 5\\sqrt{3})}{2} = 5(10 - 5\\sqrt{3}) = 50 - 25\\sqrt{3}.$$\n\n"
            "**Resposta:** a) $150^\\circ$; b) $50 - 25\\sqrt{3}$."
        ),
        "import sympy as sp\narea = sp.expand(sp.Rational(1, 2) * 10 * (10 - 5*sp.sqrt(3)))\nRESULT = (150, str(area))",
        "(150, '50 - 25*sqrt(3)')",
        figure=QuestionFigure(
            url="/figures/obm-b4-01-quadrado-triangulo-equilatero.svg",
            alt="Quadrado PQRS de lado 10 contendo o triângulo equilátero PQT em azul e o triângulo superior TRS em destaque âmbar.",
            caption="Quadrado PQRS com triângulo equilátero interno PQT.",
        ),
        figure_archetype="quadrado_equilatero_interno",
    )

    # 02 — 2022 N2 Q04 — geometria
    add_item(
        2,
        "obm:2022:Fase Única:Nível 2:Q04",
        "geometria",
        "Nível 2",
        "dificil",
        "reta_de_euler_triangulo_retangulo",
        "Posições relativas do ortocentro, baricentro e circuncentro na reta de Euler de um triângulo retângulo",
        "Localizar ortocentro, circuncentro e baricentro em um triângulo retângulo 12-16-20 e calcular o segmento OG.",
        "Ortocentro H = E, circuncentro O = ponto médio da hipotenusa FG (EO = 10); baricentro G divide HO na razão 2:1 => HG = 20/3 e OG = 10/3.",
        "Triângulo retângulo EFG com ângulo reto em E e catetos EF = 12 e EG = 16.",
        "Distância do ortocentro ao circuncentro e distâncias do baricentro G a ambos.",
        "Conectar a reta de Euler (HO = 3·OG) à mediana relativa à hipotenusa.",
        "Reta de Euler em um triângulo retângulo",
        (
            "Em um triângulo retângulo $EFG$ com vértice reto em $E$ e catetos $EF = 12$ e $EG = 16$, "
            "sejam $H$ o ortocentro, $O$ o circuncentro e $G$ o baricentro.\n\n"
            "a) Identifique as posições geométricas de $H$ e $O$ e calcule a distância $HO$.\n"
            "b) Sabendo que $G$ pertence ao segmento $HO$ e satisfaz $HG = 2\\,GO$, encontre os "
            "comprimentos exatos de $HG$ e $GO$."
        ),
        "Em qualquer triângulo retângulo, o ortocentro coincide com o vértice do ângulo reto e o circuncentro coincide com o ponto médio da hipotenusa.",
        (
            "**a)** Como $EF \\perp EG$, as alturas relativas aos catetos coincidem com os próprios "
            "catetos, cruzando-se no vértice reto; logo $H = E$. O circuncentro $O$ é o ponto médio "
            "da hipotenusa $FG = \\sqrt{12^2 + 16^2} = 20$. Assim, $HO = EO$ é o circunraio:\n"
            "$$HO = \\frac{FG}{2} = 10.$$\n\n"
            "**b)** Como $G$ divide o segmento $HO$ na razão $HG : GO = 2 : 1$ (propriedade do "
            "baricentro sobre a mediana $EO$):\n"
            "$$GO = \\frac{10}{3} \\quad \\text{e} \\quad HG = \\frac{20}{3}.$$\n\n"
            "**Resposta:** a) $H = E$, $O$ é o ponto médio de $FG$ e $HO = 10$; b) $HG = \\dfrac{20}{3}$ e $GO = \\dfrac{10}{3}$."
        ),
        "from fractions import Fraction\nho = 20 // 2\nRESULT = (ho, str(Fraction(2*ho, 3)), str(Fraction(ho, 3)))",
        "(10, '20/3', '10/3')",
    )

    # 03 — 2022 N2 Q05 — teoria-dos-numeros
    add_item(
        3,
        "obm:2022:Fase Única:Nível 2:Q05",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "criterio_divisibilidade_por_7",
        "Demonstração e aplicação do critério iterativo de divisibilidade por 7 (q - 2u)",
        "Provar que 7 | (10q + u) <=> 7 | (q - 2u) usando 21u ≡ 0 (mod 7) e testar 20 258.",
        "10q + u - 10(q - 2u) = 21u ≡ 0 (mod 7); como mdc(10, 7) = 1, 7|(10q+u) <=> 7|(q-2u). 20258 -> 2009 -> 182 -> 14 (múltiplo de 7).",
        "Inteiro escrito como 10q + u e teste específico sobre N = 20 258.",
        "Prova da equivalência modular e aplicação passo a passo ao número 20 258.",
        "Demonstrar o algoritmo clássico de remoção de dígito para divisibilidade por 7.",
        "Demonstração do critério de divisibilidade por 7",
        (
            "Representando um inteiro natural como $N = 10q + u$, onde $u \\in \\{0, \\dots, 9\\}$ "
            "designa o dígito final e $q$ o prefixo decimal:\n\n"
            "a) Justifique a equivalência modular $7 \\mid (10q + u) \\iff 7 \\mid (q - 2u)$.\n"
            "b) Empregando iterativamente essa regra de redução (sem efetuar a divisão longa), "
            "verifique se $20\\,258$ é múltiplo de $7$."
        ),
        "Observe a combinação linear $(10q + u) - 10(q - 2u) = 21u$ e lembre que $\\operatorname{mdc}(10, 7) = 1$.",
        (
            "**a)** Considere a identidade:\n"
            "$$(10q + u) - 10(q - 2u) = 21u = 7(3u).$$\n\n"
            "Reduzindo módulo $7$, temos $10q + u \\equiv 10(q - 2u) \\pmod 7$. Como "
            "$\\operatorname{mdc}(10, 7) = 1$, o fator $10$ é invertível módulo $7$; portanto:\n"
            "$$7 \\mid (10q + u) \\iff 7 \\mid 10(q - 2u) \\iff 7 \\mid (q - 2u).$$\n\n"
            "**b)** Aplicando iterativamente $N \\mapsto q - 2u$ a $20\\,258$:\n"
            "- $2\\,025 - 2(8) = 2\\,009$;\n"
            "- $200 - 2(9) = 182$;\n"
            "- $18 - 2(2) = 14$.\n\n"
            "Como $7 \\mid 14$, conclui-se que $20\\,258$ é divisível por $7$.\n\n"
            "**Resposta:** a) Demonstrado; b) Sim, $20\\,258$ é divisível por $7$."
        ),
        "RESULT = (20258 % 7 == 0)",
        "True",
    )

    # 04 — 2022 N2 Q06 — logica
    add_item(
        4,
        "obm:2022:Fase Única:Nível 2:Q06",
        "logica",
        "Nível 2",
        "dificil",
        "teoria_jogos_posicoes_perdedoras",
        "Estratégia vencedora em jogo de retirada de 1, 2 ou 4 fichas de um monte com 35 fichas",
        "Classificar posições vencedoras e perdedoras por invariante módulo 3 em jogo combinatório imparcial.",
        "Posições múltiplas de 3 são perdedoras (retirar 1, 2 ou 4 sai de 0 mod 3); de 3k+1 tira 1, de 3k+2 tira 2. 35 ≡ 2 (mod 3) => 1º jogador vence retirando 2.",
        "Monte de 35 fichas com retiradas permitidas de 1, 2 ou 4 fichas por turno; vence quem retirar a última.",
        "Qual participante possui estratégia vitoriosa garantida e qual deve ser seu primeiro lance.",
        "Usar conjunto de movimentos não contíguo {1, 2, 4} com periodicidade módulo 3.",
        "Estratégia vitoriosa no jogo de 1, 2 ou 4 fichas",
        (
            "Duas pessoas alternam lances sobre um monte contendo inicialmente $35$ fichas. Em cada "
            "rodada, retira-se obrigatoriamente $1$, $2$ ou $4$ fichas (sendo vedado retirar $3$). "
            "Ganha quem recolher a última ficha.\n\n"
            "Mostre quem dispõe de estratégia vitoriosa garantida e explicite o lance inicial bem "
            "como a regra de resposta em cada rodada."
        ),
        "Analise o resto da quantidade de pedras na divisão por $3$: observe que de um múltiplo de $3$, nenhuma retirada permitida ($1, 2$ ou $4$) devolve outro múltiplo de $3$.",
        (
            "Classificamos qualquer quantidade $n$ de pedras pelo seu resto módulo $3$:\n"
            "- Se $n \\equiv 0 \\pmod 3$ (**posição perdedora**): como $1 \\equiv 1$, $2 \\equiv 2$ e "
            "$4 \\equiv 1 \\pmod 3$, qualquer jogada válida reduz $n$ para um número não múltiplo de $3$. "
            "Em particular, $n = 0$ significa que o adversário já venceu.\n"
            "- Se $n \\equiv 1 \\pmod 3$: o jogador retira $1$ pedra (ou $4$, se $n \\ge 4$), "
            "deixando um múltiplo de $3$.\n"
            "- Se $n \\equiv 2 \\pmod 3$: o jogador retira $2$ pedras, deixando um múltiplo de $3$.\n\n"
            "Como $35 = 3 \\times 11 + 2 \\equiv 2 \\pmod 3$, o **primeiro jogador** vence retirando "
            "$2$ pedras na jogada inicial (deixando $33$) e, a cada resposta do adversário, "
            "devolvendo sempre um múltiplo de $3$ até alcançar $0$.\n\n"
            "**Resposta:** O primeiro jogador vence, retirando $2$ pedras na jogada inicial."
        ),
        "win = [False] * 36\nfor n in range(1, 36):\n    win[n] = any(n >= m and not win[n - m] for m in (1, 2, 4))\nfirst_moves = [m for m in (1, 2, 4) if not win[35 - m]]\nRESULT = (win[35], first_moves)",
        "(True, [2])",
    )

    # 05 — 2022 N3 Q01 — combinatoria
    add_item(
        5,
        "obm:2022:Fase Única:Nível 3:Q01",
        "combinatoria",
        "Nível 3",
        "medio",
        "funcoes_sobrejetoras_pie",
        "Contagem de aplicações sobrejetoras de um domínio de 4 elementos em contradomínio de 3 elementos",
        "Aplicar Inclusão-Exclusão para contar funções sobrejetoras de tamanho 4 em tamanho 3.",
        "3^4 - C(3,1)·2^4 + C(3,2)·1^4 = 81 - 48 + 3 = 36.",
        "Conjunto domínio A com 4 elementos e contradomínio B com 3 elementos.",
        "Número exato de funções sobrejetoras f: A -> B.",
        "Exigir demonstração via Princípio da Inclusão-Exclusão.",
        "Contagem de funções sobrejetoras por Inclusão-Exclusão",
        (
            "Dados dois conjuntos finitos $A$ (com $|A| = 4$) e $B$ (com $|B| = 3$), empregue o "
            "Princípio da Inclusão-Exclusão para contar quantas aplicações sobrejetoras "
            "$f : A \\to B$ existem."
        ),
        "Do total $3^4$ de funções de $A$ em $B$, subtraia as funções cuja imagem omite ao menos um elemento de $B$.",
        (
            "O total de funções $f : A \\to B$ sem restrições é $3^4 = 81$.\n\n"
            "Denote por $F_b$ o conjunto das funções que não atingem o elemento $b \\in B$:\n"
            "- Para cada $b \\in B$ fixado, $|F_b| = 2^4 = 16$ (há $\\binom{3}{1} = 3$ escolhas).\n"
            "- Para cada par distinto $\\{b_1, b_2\\} \\subset B$, $|F_{b_1} \\cap F_{b_2}| = 1^4 = 1$ "
            "(há $\\binom{3}{2} = 3$ escolhas).\n"
            "- Nenhuma função pode omitir todos os $3$ elementos de $B$.\n\n"
            "Pelo Princípio da Inclusão-Exclusão:\n"
            "$$3^4 - \\binom{3}{1}2^4 + \\binom{3}{2}1^4 = 81 - 48 + 3 = 36.$$\n\n"
            "**Resposta:** $36$ funções sobrejetoras."
        ),
        "from itertools import product\nRESULT = sum(1 for f in product(range(3), repeat=4) if len(set(f)) == 3)",
        "36",
    )

    # 06 — 2022 N3 Q02 — geometria (SVG)
    add_item(
        6,
        "obm:2022:Fase Única:Nível 3:Q02",
        "geometria",
        "Nível 3",
        "medio",
        "semelhanca_media_harmonica",
        "Invariância da altura de interseção de dois cabos cruzados ligando dois postes de alturas 6 e 12",
        "Usar semelhança de triângulos retângulos para provar 1/H = 1/h_1 + 1/h_2 independentemente da distância d.",
        "H/6 = FB/AB e H/12 = AF/AB; somando resulta H(1/6 + 1/12) = (AF+FB)/AB = 1 => H = 4.",
        "Dois postes verticais AC = 6 e BD = 12 separados por distância arbitrária AB = d, cabos AD e BC cruzando em E.",
        "Prova de que a altura H = EF independe de d e cálculo exato de H.",
        "Demonstrar a relação harmônica 1/H = 1/6 + 1/12 sem atribuir valor numérico a d.",
        "Altura invariante de cabos cruzados",
        (
            "Dois postes verticais $AC$ e $BD$, de alturas $6$ e $12$, erguem-se sobre um piso "
            "horizontal separados por uma distância positiva arbitrária $AB = d$. Dois cabos retos "
            "$AD$ e $BC$ cruzam-se no ponto $E$, situado à altura perpendicular $H = EF$ acima do "
            "piso.\n\n"
            "Demonstre que $H$ não depende da distância $d$ entre os postes e calcule seu valor exato."
        ),
        "Aplique semelhança nos pares de triângulos $\\triangle BFE \\sim \\triangle BAC$ e $\\triangle AFE \\sim \\triangle ABD$, depois some as duas razões.",
        (
            "Como $AC$, $EF$ e $BD$ são paralelos (todos perpendiculares ao piso $AB$), temos:\n"
            "- $\\triangle BFE \\sim \\triangle BAC \\implies \\dfrac{H}{6} = \\dfrac{FB}{AB}$;\n"
            "- $\\triangle AFE \\sim \\triangle ABD \\implies \\dfrac{H}{12} = \\dfrac{AF}{AB}$.\n\n"
            "Somando membro a membro as duas igualdades:\n"
            "$$\\frac{H}{6} + \\frac{H}{12} = \\frac{FB + AF}{AB} = \\frac{AB}{AB} = 1.$$\n\n"
            "Observe que a distância $AB = d$ cancelou-se integralmente! Isolando $H$:\n"
            "$$H\\left(\\frac{2 + 1}{12}\\right) = 1 \\implies \\frac{H}{4} = 1 \\implies H = 4.$$\n\n"
            "**Resposta:** $H = 4$ (independente de $d$)."
        ),
        "from fractions import Fraction\nRESULT = int(1 / (Fraction(1, 6) + Fraction(1, 12)))",
        "4",
        figure=QuestionFigure(
            url="/figures/obm-b4-06-escada-semelhanca.svg",
            alt="Dois postes verticais AC de altura 6 e BD de altura 12 ligados pelos cabos cruzados AD e BC que se interceptam em E à altura H.",
            caption="Cabos cruzados AD e BC entre postes verticais de alturas 6 e 12.",
        ),
        figure_archetype="cabos_cruzados_harmonica",
    )

    # 07 — 2022 N3 Q03 — algebra
    add_item(
        7,
        "obm:2022:Fase Única:Nível 3:Q03",
        "algebra",
        "Nível 3",
        "dificil",
        "equacao_reciproca_grau_4",
        "Resolução real de equação polinomial recíproca simétrica de quarto grau via substituição u = x + 1/x",
        "Dividir por x² e reduzir a equação recíproca x^4 - 5x^3 + 6x^2 - 5x + 1 = 0 a uma quadrática em u = x + 1/x.",
        "(u² - 2) - 5u + 6 = 0 => u² - 5u + 4 = 0 => u = 1 (sem raiz real) ou u = 4 => x = 2 ± √3.",
        "Equação recíproca x^4 - 5x^3 + 6x^2 - 5x + 1 = 0.",
        "Todas as raízes reais da equação e soma dessas raízes reais.",
        "Explorar simetria palindrômica dos coeficientes de equações recíprocas.",
        "Equação polinomial recíproca de quarto grau",
        (
            "Encontre o conjunto-solução real da equação simétrica de quarto grau:\n"
            "$$x^4 - 5x^3 + 6x^2 - 5x + 1 = 0,$$\n"
            "indicando também o total obtido ao somar suas soluções reais."
        ),
        "Como $x = 0$ não é raiz, divida toda a equação por $x^2$ e faça a mudança $u = x + \\dfrac{1}{x}$, usando $x^2 + \\dfrac{1}{x^2} = u^2 - 2$.",
        (
            "Observando que $x = 0$ não satisfaz a equação, dividimos ambos os lados por $x^2$:\n"
            "$$\\left(x^2 + \\frac{1}{x^2}\\right) - 5\\left(x + \\frac{1}{x}\\right) + 6 = 0.$$\n\n"
            "Fazendo $u = x + \\dfrac{1}{x}$, temos $x^2 + \\dfrac{1}{x^2} = u^2 - 2$, donde:\n"
            "$$(u^2 - 2) - 5u + 6 = 0 \\implies u^2 - 5u + 4 = 0 \\implies (u - 1)(u - 4) = 0.$$\n\n"
            "Analisando cada caso real:\n"
            "- $u = 1 \\implies x^2 - x + 1 = 0$: discriminante $\\Delta = -3 < 0$ (sem raízes reais).\n"
            "- $u = 4 \\implies x^2 - 4x + 1 = 0$: raízes reais $x = 2 + \\sqrt{3}$ e $x = 2 - \\sqrt{3}$.\n\n"
            "A soma das raízes reais vale $(2 + \\sqrt{3}) + (2 - \\sqrt{3}) = 4$.\n\n"
            "**Resposta:** Raízes reais $2 + \\sqrt{3}$ e $2 - \\sqrt{3}$; soma igual a $4$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nroots = sp.solve(x**4 - 5*x**3 + 6*x**2 - 5*x + 1, x)\nRESULT = (len(roots), int(sp.simplify(sum(roots))))",
        "(2, 4)",
    )

    # 08 — 2022 N3 Q04 — teoria-dos-numeros
    add_item(
        8,
        "obm:2022:Fase Única:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "funcao_soma_divisores",
        "Cálculo da soma dos divisores positivos σ(720) pela fatoração prima e multiplicatividade",
        "Aplicar a fórmula multiplicativa σ(p^a q^b r^c) = σ(p^a)σ(q^b)σ(r^c) ao inteiro 720.",
        "720 = 2^4 · 3^2 · 5 => σ(720) = (1+2+4+8+16)(1+3+9)(1+5) = 31·13·6 = 2418.",
        "Inteiro composto 720.",
        "Soma exata σ(720) de todos os divisores positivos de 720.",
        "Exigir derivação via produto de progressões geométricas em vez de listar todos os 30 divisores.",
        "Soma multiplicativa dos divisores de 720",
        (
            "Fatore o inteiro $720$ em potências de primos e utilize a propriedade multiplicativa da "
            "função aritmética $\\sigma(n)$ para obter o valor exato de $\\sigma(720)$ (soma dos "
            "divisores naturais de $720$) sem listá-los individualmente."
        ),
        "Escreva $720 = 2^4 \\cdot 3^2 \\cdot 5^1$ e observe que a expansão do produto $(1 + 2 + 4 + 8 + 16)(1 + 3 + 9)(1 + 5)$ gera cada divisor positivo exatamente uma vez.",
        (
            "A decomposição prima de $720$ é $720 = 2^4 \\cdot 3^2 \\cdot 5^1$.\n\n"
            "Pela distributividade, cada termo da expansão do produto abaixo corresponde de forma "
            "única a um divisor positivo $2^a \\cdot 3^b \\cdot 5^c$ de $720$:\n"
            "$$\\sigma(720) = (1 + 2 + 4 + 8 + 16)(1 + 3 + 9)(1 + 5) = 31 \\times 13 \\times 6 = 2\\,418.$$\n\n"
            "**Resposta:** $\\sigma(720) = 2\\,418$."
        ),
        "import sympy as sp\nRESULT = int(sp.divisor_sigma(720, 1))",
        "2418",
    )

    # 09 — 2022 N3 Q05 — teoria-dos-numeros
    add_item(
        9,
        "obm:2022:Fase Única:Nível 3:Q05",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "diferenca_de_quadrados_diofantina",
        "Listagem completa das soluções inteiras não negativas de a² - b² = 120",
        "Fatorar (a - b)(a + b) = 120 e impor paridade comum dos fatores para listar todas as soluções.",
        "a-b e a+b têm mesma paridade; como produto 120 é par, ambos são pares => (a-b)/2 · (a+b)/2 = 30 => 4 pares: (31,29), (17,13), (13,7), (11,1).",
        "Equação diofantina a² - b² = 120 com a > b >= 0 inteiros.",
        "Todos os pares inteiros (a, b) com a > b >= 0 que satisfazem a igualdade.",
        "Destacar a restrição de paridade simultânea de (a - b) e (a + b).",
        "Representações de 120 como diferença de quadrados",
        (
            "Quantas e quais são as soluções inteiras $(a, b)$ da diferença de quadrados "
            "$a^2 - b^2 = 120$ sujeitas a $a > b \\ge 0$? Mostre inicialmente por que $(a - b)$ e "
            "$(a + b)$ precisam ser ambos pares."
        ),
        "Note que $(a + b) - (a - b) = 2b$ é sempre par; logo, $a - b$ e $a + b$ têm obrigatoriamente a mesma paridade.",
        (
            "Fatorando, temos $(a - b)(a + b) = 120$. Como $(a + b) - (a - b) = 2b$ é par, os "
            "fatores $a - b$ e $a + b$ possuem a mesma paridade. Como o produto $120$ é par, ambos "
            "devem ser **pares**.\n\n"
            "Escrevendo $a - b = 2u$ e $a + b = 2v$ com $0 < u < v$ (pois $a > b \\ge 0$):\n"
            "$$4uv = 120 \\implies uv = 30.$$\n\n"
            "Os pares $(u, v)$ com $u < v$ e $uv = 30$ são $(1, 30)$, $(2, 15)$, $(3, 10)$ e $(5, 6)$. "
            "Como $a = v + u$ e $b = v - u$, obtemos exatamente quatro soluções:\n"
            "- $(u, v) = (1, 30) \\implies (a, b) = (31, 29)$;\n"
            "- $(u, v) = (2, 15) \\implies (a, b) = (17, 13)$;\n"
            "- $(u, v) = (3, 10) \\implies (a, b) = (13, 7)$;\n"
            "- $(u, v) = (5, 6) \\implies (a, b) = (11, 1)$.\n\n"
            "**Resposta:** $(31, 29)$, $(17, 13)$, $(13, 7)$ e $(11, 1)$."
        ),
        "RESULT = sorted([(a, b) for a in range(1, 121) for b in range(0, a) if a*a - b*b == 120])",
        "[(11, 1), (13, 7), (17, 13), (31, 29)]",
    )

    # 10 — 2022 N3 Q06 — combinatoria
    add_item(
        10,
        "obm:2022:Fase Única:Nível 3:Q06",
        "combinatoria",
        "Nível 3",
        "dificil",
        "formula_euler_poliedros_fulereno",
        "Demonstração de que todo poliedro convexo trivalente de pentágonos e hexágonos possui exatamente 12 pentágonos",
        "Combinar a Relação de Euler V - A + F = 2 com contagem dupla de arestas por faces e vértices.",
        "2A = 5P + 6H, 2A = 3V => 6V - 6A + 6F = 12 => 4A - 6A + 6(P+H) = 12 => 6P + 6H - (5P + 6H) = 12 => P = 12.",
        "Poliedro convexo com P faces pentagonais, H faces hexagonais e grau 3 em todo vértice.",
        "Demonstração de que P = 12 independentemente do número H de hexágonos.",
        "Provar o resultado clássico dos fulerenos via Relação de Euler.",
        "Os doze pentágonos inevitáveis de um fulereno",
        (
            "Um poliedro convexo possui exclusivamente faces pentagonais (em quantidade $P$) e faces "
            "hexagonais (em quantidade $H$), sendo que exatamente $3$ arestas concorrem em cada "
            "vértice. Aplicando a Relação de Euler $V - A + F = 2$, prove que $P = 12$, qualquer "
            "que seja a quantidade $H$ de faces hexagonais."
        ),
        "Expresse $2A$ de duas maneiras: contando os lados das faces ($2A = 5P + 6H$) e contando os graus dos vértices ($2A = 3V$).",
        (
            "Sejam $V$, $A$ e $F = P + H$ os números de vértices, arestas e faces do poliedro. "
            "Pela contagem dupla das arestas:\n"
            "- Cada aresta separa duas faces: $2A = 5P + 6H$.\n"
            "- Cada vértice tem grau $3$ e cada aresta tem $2$ extremidades: $3V = 2A \\implies V = \\dfrac{2A}{3}$.\n\n"
            "Multiplicando a Relação de Euler $V - A + F = 2$ por $6$ e substituindo $6V = 4A$ e $F = P + H$:\n"
            "$$4A - 6A + 6(P + H) = 12 \\implies 6P + 6H - 2A = 12.$$\n\n"
            "Substituindo $2A = 5P + 6H$:\n"
            "$$6P + 6H - (5P + 6H) = 12 \\implies P = 12.$$\n\n"
            "O termo $6H$ cancela-se identicamente, provando que há sempre exatamente $12$ pentágonos.\n\n"
            "**Resposta:** $P = 12$."
        ),
        "import sympy as sp\nP, H = sp.symbols('P H')\nA = (5*P + 6*H) / 2\nV = 2*A / 3\nF = P + H\nRESULT = int(sp.solve(V - A + F - 2, P)[0])",
        "12",
    )

    # 11 — 2022 Universitário Q01 — algebra
    add_item(
        11,
        "obm:2022:Fase Única:Universitário:Q01",
        "algebra",
        "Universitário",
        "medio",
        "gram_schmidt_ortogonalizacao",
        "Ortogonalização de Gram-Schmidt aplicada a dois vetores linearmente independentes em R³",
        "Aplicar o processo de Gram-Schmidt para obter uma base ortogonal e depois ortonormalizar.",
        "w1 = (1,1,1); proj = (<v2,w1>/<w1,w1>)w1 = (3/3)(1,1,1) = (1,1,1); w2 = (1,-2,4)-(1,1,1) = (0,-3,3).",
        "Vetores v_1 = (1, 1, 1) e v_2 = (1, -2, 4) em R³.",
        "Base ortogonal {w_1, w_2} e base ortonormal {e_1, e_2} geradas por Gram-Schmidt.",
        "Verificar explicitamente a ortogonalidade <w_1, w_2> = 0 e normas unitárias.",
        "Processo de Gram-Schmidt em R³",
        (
            "Considere os vetores $v_1 = (1, 1, 1)$ e $v_2 = (1, -2, 4)$ em $\\mathbb{R}^3$ com o "
            "produto interno canônico.\n\n"
            "a) Aplique o processo de Gram-Schmidt tomando $w_1 = v_1$ para construir uma base "
            "ortogonal $\\{w_1, w_2\\}$ do subespaço gerado por $v_1$ e $v_2$.\n"
            "b) Normalize os vetores obtidos para exibir uma base ortonormal $\\{e_1, e_2\\}$."
        ),
        "Calcule $w_2 = v_2 - \\dfrac{\\langle v_2, w_1 \\rangle}{\\langle w_1, w_1 \\rangle} w_1$ e verifique que $\\langle w_1, w_2 \\rangle = 0$.",
        (
            "**a)** Tomando $w_1 = (1, 1, 1)$, temos $\\langle w_1, w_1 \\rangle = 1 + 1 + 1 = 3$ e "
            "$\\langle v_2, w_1 \\rangle = 1 - 2 + 4 = 3$. Logo:\n"
            "$$w_2 = v_2 - \\frac{3}{3} w_1 = (1, -2, 4) - (1, 1, 1) = (0, -3, 3).$$\n\n"
            "Verificação: $\\langle w_1, w_2 \\rangle = 1(0) + 1(-3) + 1(3) = 0$.\n\n"
            "**b)** As normas valem $\\|w_1\\| = \\sqrt{3}$ e $\\|w_2\\| = \\sqrt{0 + 9 + 9} = 3\\sqrt{2}$. "
            "Dividindo cada vetor por sua norma:\n"
            "$$e_1 = \\left(\\frac{1}{\\sqrt{3}},\\; \\frac{1}{\\sqrt{3}},\\; \\frac{1}{\\sqrt{3}}\\right), \\qquad e_2 = \\left(0,\\; -\\frac{1}{\\sqrt{2}},\\; \\frac{1}{\\sqrt{2}}\\right).$$\n\n"
            "**Resposta:** a) $w_1 = (1, 1, 1)$ e $w_2 = (0, -3, 3)$; b) $e_1 = \\frac{1}{\\sqrt{3}}(1,1,1)$ e $e_2 = \\frac{1}{\\sqrt{2}}(0,-1,1)$."
        ),
        "import sympy as sp\nv1 = sp.Matrix([1, 1, 1])\nv2 = sp.Matrix([1, -2, 4])\nw2 = v2 - (v2.dot(v1)/v1.dot(v1))*v1\nassert v1.dot(w2) == 0\nRESULT = list(w2)",
        "[0, -3, 3]",
    )

    # 12 — 2022 Universitário Q02 — algebra
    add_item(
        12,
        "obm:2022:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "series_potencias_aritmetico_geometrica",
        "Avaliação da série aritmético-geométrica Σ n / 3^n por derivação de série geométrica",
        "Derivar Σ x^n = 1/(1 - x) para obter Σ n x^n = x/(1 - x)² e avaliar em x = 1/3.",
        "Para |x| < 1, Σ_{n=1}^∞ n x^n = x/(1 - x)²; em x = 1/3 resulta (1/3)/(4/9) = 3/4.",
        "Série infinita S = Σ_{n=1}^{∞} n / 3^n.",
        "Valor exato da soma da série infinita com justificativa.",
        "Permitir tanto derivação de série de potências quanto multiplicação por (1 - 1/3).",
        "Série aritmético-geométrica de razão 1/3",
        (
            "Calcule a soma exata da série numérica convergente:\n"
            "$$S = \\sum_{n=1}^{\\infty} \\frac{n}{3^n} = \\frac{1}{3} + \\frac{2}{9} + \\frac{3}{27} + \\frac{4}{81} + \\dots,$$\n"
            "justificando por derivação de série de potências ou pelo método da diferença $S - \\frac{1}{3}S$."
        ),
        "Para $|x| < 1$, derive termo a termo a série geométrica $\\sum_{n=0}^{\\infty} x^n = \\dfrac{1}{1 - x}$ e multiplique por $x$.",
        (
            "Para $|x| < 1$, a série geométrica $\\sum_{n=0}^{\\infty} x^n = \\dfrac{1}{1 - x}$ pode "
            "ser derivada termo a termo no interior do intervalo de convergência:\n"
            "$$\\sum_{n=1}^{\\infty} n x^{n-1} = \\frac{1}{(1 - x)^2} \\implies \\sum_{n=1}^{\\infty} n x^n = \\frac{x}{(1 - x)^2}.$$\n\n"
            "Substituindo $x = \\dfrac{1}{3}$ (que satisfaz $|x| < 1$):\n"
            "$$S = \\frac{1/3}{(1 - 1/3)^2} = \\frac{1/3}{(2/3)^2} = \\frac{1/3}{4/9} = \\frac{3}{4}.$$\n\n"
            "**Resposta:** $\\dfrac{3}{4}$."
        ),
        "import sympy as sp\nn = sp.Symbol('n', integer=True, positive=True)\nRESULT = str(sp.summation(n / 3**n, (n, 1, sp.oo)))",
        "3/4",
    )

    # 13 — 2022 Universitário Q03 — teoria-dos-numeros
    add_item(
        13,
        "obm:2022:Fase Única:Universitário:Q03",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "ordem_multiplicativa_raiz_primitiva",
        "Determinação da ordem multiplicativa de 2 módulo 19 e prova de raiz primitiva",
        "Testar os divisores próprios de φ(19) = 18 para provar que ord_19(2) = 18.",
        "ord_19(2) divide 18; como 2^6 ≡ 7 ≢ 1 e 2^9 ≡ -1 ≢ 1 (mod 19), nenhum divisor próprio de 18 funciona => ordem = 18.",
        "Elemento 2 no grupo multiplicativo (Z/19Z)*.",
        "Ordem multiplicativa de 2 módulo 19 e conclusão de que 2 é raiz primitiva módulo 19.",
        "Exigir checagem apenas nos divisores maximais 6 e 9 de 18.",
        "Ordem multiplicativa e raiz primitiva módulo 19",
        (
            "No grupo multiplicativo $(\\mathbb{Z}/19\\mathbb{Z})^\\times$, determine a ordem "
            "multiplicativa do elemento $2$ módulo $19$ (isto é, o menor inteiro $d \\ge 1$ tal que "
            "$2^d \\equiv 1 \\pmod{19}$) e conclua se $2$ é uma raiz primitiva módulo $19$."
        ),
        "Pelo Teorema de Lagrange/Fermat, a ordem $d$ divide $18$. Basta verificar se $2^{18/2} = 2^9$ ou $2^{18/3} = 2^6$ são congruentes a $1$ módulo $19$.",
        (
            "Como $19$ é primo, $2^{18} \\equiv 1 \\pmod{19}$ e a ordem multiplicativa $d = \\operatorname{ord}_{19}(2)$ "
            "deve dividir $18$. Os divisores próprios maximais de $18$ são $18/3 = 6$ e $18/2 = 9$ "
            "(qualquer outro divisor próprio divide $6$ ou $9$).\n\n"
            "Calculando módulo $19$:\n"
            "- $2^6 = 64 = 3 \\times 19 + 7 \\equiv 7 \\not\\equiv 1 \\pmod{19}$;\n"
            "- $2^9 = 2^6 \\cdot 2^3 \\equiv 7 \\times 8 = 56 = 3 \\times 19 - 1 \\equiv -1 \\not\\equiv 1 \\pmod{19}$.\n\n"
            "Como nenhum divisor próprio de $18$ satisfaz $2^k \\equiv 1 \\pmod{19}$, concluímos que "
            "$\\operatorname{ord}_{19}(2) = 18 = \\varphi(19)$, logo $2$ é uma **raiz primitiva** módulo $19$.\n\n"
            "**Resposta:** Ordem $18$; sim, $2$ é raiz primitiva módulo $19$."
        ),
        "ord2 = next(d for d in range(1, 19) if pow(2, d, 19) == 1)\nRESULT = (ord2, ord2 == 18)",
        "(18, True)",
    )

    # 14 — 2021 N1 Q01 — teoria-dos-numeros
    add_item(
        14,
        "obm:2021:Fase Única:Nível 1:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "mmc_ciclos_periodicos",
        "Sincronização periódica de três sinais luminosos com períodos 18 s, 24 s e 30 s",
        "Calcular o mínimo múltiplo comum de três períodos por fatoração prima e converter segundos em minutos.",
        "18 = 2·3², 24 = 2³·3, 30 = 2·3·5 => mmc = 2³·3²·5 = 360 s = 6 min => 21h06.",
        "Três faróis piscando a cada 18 s, 24 s e 30 s, sincronizados às 21h00.",
        "Intervalo em minutos até a próxima sincronização e horário exato.",
        "Relacionar fatoração prima ao cálculo do mmc de três números.",
        "Sincronização de três sinais periódicos",
        (
            "Três faróis costeiros emitem lampejos luminosos em intervalos regulares de $18\\,\\text{s}$, "
            "$24\\,\\text{s}$ e $30\\,\\text{s}$, respectivamente. Os três lampejaram juntos exatamente "
            "às $21\\,\\text{h}\\,00\\,\\text{min}$. Após quantos minutos voltarão a lampejar "
            "simultaneamente pela primeira vez, e em qual horário isso ocorrerá?"
        ),
        "Calcule $\\operatorname{mmc}(18, 24, 30)$ em segundos usando a decomposição em fatores primos e divida o resultado por $60$.",
        (
            "Decompondo os três períodos em fatores primos:\n"
            "$$18 = 2 \\cdot 3^2, \\qquad 24 = 2^3 \\cdot 3, \\qquad 30 = 2 \\cdot 3 \\cdot 5.$$\n\n"
            "O mínimo múltiplo comum toma a maior potência de cada primo presente:\n"
            "$$\\operatorname{mmc}(18, 24, 30) = 2^3 \\cdot 3^2 \\cdot 5 = 8 \\times 9 \\times 5 = 360\\,\\text{segundos}.$$\n\n"
            "Convertendo para minutos: $360 / 60 = 6\\,\\text{minutos}$. Logo, os três faróis "
            "lampejam juntos novamente às $21\\,\\text{h}\\,06\\,\\text{min}$.\n\n"
            "**Resposta:** Após $6$ minutos, às $21\\,\\text{h}\\,06\\,\\text{min}$."
        ),
        "import math\nsecs = math.lcm(18, 24, 30)\nRESULT = secs // 60",
        "6",
    )

    # 15 — 2021 N1 Q02 — teoria-dos-numeros
    add_item(
        15,
        "obm:2021:Fase Única:Nível 1:Q02",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "multiplos_consecutivos_divisibilidade",
        "Divisibilidade por 12 da soma de três múltiplos consecutivos de 4 e determinação da terna de soma 156",
        "Parametrizar três múltiplos consecutivos de 4 em torno do termo central 4k para provar divisibilidade por 12.",
        "4(k-1) + 4k + 4(k+1) = 12k; 12k = 156 => k = 13 => múltiplos 48, 52 e 56.",
        "Três múltiplos consecutivos de 4 cuja soma vale 156.",
        "Prova de divisibilidade por 12 e identificação exata dos três múltiplos.",
        "Usar múltiplos consecutivos de 4 para evitar colisão com soma de inteiros consecutivos.",
        "Três múltiplos consecutivos de 4",
        (
            "a) Demonstre que somar três múltiplos consecutivos de $4$ produz obrigatoriamente um "
            "múltiplo de $12$.\n"
            "b) Descubra quais são os três múltiplos consecutivos de $4$ que somam $156$."
        ),
        "Escreva os três múltiplos consecutivos de $4$ na forma $4(k - 1)$, $4k$ e $4(k + 1)$ e efetue a soma.",
        (
            "**a)** Representando os três múltiplos consecutivos de $4$ como $4(k - 1)$, $4k$ e "
            "$4(k + 1)$ (com $k \\in \\mathbb{Z}$):\n"
            "$$4(k - 1) + 4k + 4(k + 1) = 12k,$$\n"
            "que é múltiplo de $12$ para qualquer inteiro $k$.\n\n"
            "**b)** Igualando $12k = 156$, obtemos $k = 13$. Logo, o termo central é "
            "$4 \\times 13 = 52$, e os três múltiplos consecutivos são $48, 52$ e $56$.\n\n"
            "**Resposta:** a) Demonstrado; b) $48$, $52$ e $56$."
        ),
        "k = 156 // 12\nseq = [4*(k-1), 4*k, 4*(k+1)]\nassert sum(seq) == 156\nRESULT = seq",
        "[48, 52, 56]",
    )

    # 16 — 2021 N1 Q03 — geometria
    add_item(
        16,
        "obm:2021:Fase Única:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "dificil",
        "quadrado_inscrito_circulo",
        "Área de um quadrado inscrito em disco de raio 8 e da região complementar interna ao disco",
        "Relacionar a diagonal do quadrado inscrito ao diâmetro 2R = 16 e calcular área como d²/2.",
        "Diagonal d = 2R = 16 => área do quadrado = d²/2 = 128; área complementar = 64π - 128.",
        "Disco circular de raio 8 contendo um quadrado cujos quatro vértices tocam a circunferência.",
        "Área do quadrado e área da região do disco situada fora do quadrado.",
        "Usar a área pela diagonal d²/2 para evitar radicais intermediários.",
        "Quadrado inscrito em disco de raio 8",
        (
            "Um quadrado tem seus quatro vértices apoiados sobre a borda de um disco circular de "
            "raio $R = 8$.\n\n"
            "a) Obtenha a medida superficial do quadrado utilizando o comprimento de sua diagonal.\n"
            "b) Calcule, mantendo $\\pi$ explícito, a medida da região do disco situada fora do quadrado."
        ),
        "A diagonal do quadrado coincide com o diâmetro $2R = 16$ do círculo, e a área de qualquer quadrado de diagonal $d$ vale $\\dfrac{d^2}{2}$.",
        (
            "**a)** Como os quatro vértices pertencem à circunferência de raio $8$, cada diagonal do "
            "quadrado é um diâmetro de comprimento $d = 2R = 16$. Como as diagonais são "
            "perpendiculares, a área do quadrado vale:\n"
            "$$S_{\\text{quad}} = \\frac{d^2}{2} = \\frac{16^2}{2} = 128.$$\n\n"
            "**b)** A área do disco é $\\pi R^2 = 64\\pi$. Subtraindo a área do quadrado:\n"
            "$$S_{\\text{fora}} = 64\\pi - 128.$$\n\n"
            "**Resposta:** a) $128$; b) $64\\pi - 128$."
        ),
        "import sympy as sp\nsq = (16**2) // 2\nrem = sp.pi * 8**2 - sq\nRESULT = (sq, str(rem))",
        "(128, '-128 + 64*pi')",
    )

    # 17 — 2021 N1 Q04 — algebra
    add_item(
        17,
        "obm:2021:Fase Única:Nível 1:Q04",
        "algebra",
        "Nível 1",
        "dificil",
        "media_aritmetica_inclusao",
        "Determinação da oitava nota a partir da variação da média aritmética de 6,8 para 7,1",
        "Converter médias em somas totais antes e depois da inclusão do oitavo valor.",
        "Soma inicial = 7 · 6,8 = 47,6; nova soma = 8 · 7,1 = 56,8; oitava nota = 56,8 - 47,6 = 9,2.",
        "Grupo de 7 estudantes com média 6,8; inclusão de um 8º estudante eleva a média para 7,1.",
        "Nota exata obtida pelo oitavo estudante.",
        "Destacar a equivalência entre média e soma acumulada.",
        "Impacto de uma nova nota na média da turma",
        (
            "A média aritmética das pontuações de $7$ estudantes em um simulado foi igual a $6{,}8$. "
            "Após incluir a avaliação de um oitavo estudante, a média aritmética do grupo completo "
            "subiu para $7{,}1$. Qual pontuação alcançou esse oitavo estudante?"
        ),
        "Multiplique cada média pela quantidade correspondente de participantes para achar a soma das notas antes e depois da inclusão.",
        (
            "A soma das notas dos $7$ primeiros participantes é:\n"
            "$$S_7 = 7 \\times 6{,}8 = 47{,}6.$$\n\n"
            "Com a entrada do oitavo participante, a soma das $8$ notas passa a ser:\n"
            "$$S_8 = 8 \\times 7{,}1 = 56{,}8.$$\n\n"
            "Logo, a nota do oitavo participante foi:\n"
            "$$x_8 = S_8 - S_7 = 56{,}8 - 47{,}6 = 9{,}2.$$\n\n"
            "**Resposta:** $9{,}2$."
        ),
        "RESULT = round(8 * 7.1 - 7 * 6.8, 1)",
        "9.2",
    )

    # 18 — 2021 N1 Q05 — combinatoria
    add_item(
        18,
        "obm:2021:Fase Única:Nível 1:Q05",
        "combinatoria",
        "Nível 1",
        "dificil",
        "arranjos_e_combinacoes_comissao",
        "Formação de diretoria com presidente, vice-presidente e dois conselheiros indistintos dentre 8 voluntários",
        "Combinar escolhas ordenadas (cargos distintos) com escolhas não ordenadas (conselheiros equivalentes).",
        "8 opções para presidente, 7 para vice, C(6,2) = 15 para os dois conselheiros => 8 · 7 · 15 = 840.",
        "Grupo de 8 candidatos para preencher 1 presidência, 1 vice-presidência e 2 vagas idênticas de conselheiro.",
        "Quantidade total de diretorias distintas que podem ser montadas.",
        "Testar a distinção exata entre ordem relevante e ordem irrelevante no mesmo problema.",
        "Diretoria mista com cargos distintos e equivalentes",
        (
            "Dentre $8$ voluntários de um grêmio, deseja-se formar uma comissão composta por $1$ "
            "presidente, $1$ vice-presidente e $2$ conselheiros (os dois conselheiros desempenham "
            "função idêntica, sem distinção entre si). Ninguém pode acumular dois cargos. Quantas "
            "comissões distintas podem ser montadas?"
        ),
        "Escolha primeiro o presidente ($8$ opções), depois o vice-presidente ($7$ opções) e, por fim, selecione um par não ordenado dentre os $6$ restantes.",
        (
            "Aplicando o princípio multiplicativo em etapas sucessivas:\n"
            "- Escolha do presidente: $8$ possibilidades.\n"
            "- Escolha do vice-presidente dentre os $7$ restantes: $7$ possibilidades.\n"
            "- Escolha dos $2$ conselheiros (sem ordem) dentre os $6$ restantes: "
            "$\\binom{6}{2} = \\dfrac{6 \\times 5}{2} = 15$ possibilidades.\n\n"
            "Multiplicando as etapas:\n"
            "$$8 \\times 7 \\times 15 = 840.$$\n\n"
            "**Resposta:** $840$ comissões."
        ),
        "import math\nRESULT = 8 * 7 * math.comb(6, 2)",
        "840",
    )

    # 19 — 2021 N2 Q01 — teoria-dos-numeros
    add_item(
        19,
        "obm:2021:Fase Única:Nível 2:Q01",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "sistemas_de_numeracao_bases",
        "Conversão do inteiro decimal 107 para as bases binária e ternária via divisões sucessivas",
        "Executar divisões euclidianas sucessivas para converter 107 às bases 2 e 3.",
        "107 = 64+32+8+2+1 = (1101011)_2; 107 = 81+18+6+2 = (10222)_3.",
        "Número inteiro 107 escrito na base dez.",
        "Representações exatas de 107 na base 2 e na base 3.",
        "Explorar mudança de base posicional com conferência pela soma de potências.",
        "Representação de 107 nas bases 2 e 3",
        (
            "Escreva o inteiro decimal $107$:\n\n"
            "a) no sistema binário (base $2$);\n"
            "b) no sistema ternário (base $3$), apresentando as divisões sucessivas ou a "
            "decomposição em potências da base."
        ),
        "Divida repetidamente por $2$ (ou por $3$) anotando os restos de baixo para cima, ou subtraia as maiores potências da base menores ou iguais ao número.",
        (
            "**a) Base $2$:** Decompondo em potências de $2$:\n"
            "$$107 = 64 + 32 + 8 + 2 + 1 = 1\\cdot 2^6 + 1\\cdot 2^5 + 0\\cdot 2^4 + 1\\cdot 2^3 + 0\\cdot 2^2 + 1\\cdot 2^1 + 1\\cdot 2^0.$$\n\n"
            "Logo, $107_{10} = (1101011)_2$.\n\n"
            "**b) Base $3$:** Decompondo em potências de $3$ ($3^4 = 81$, $3^3 = 27$, $3^2 = 9$, $3^1 = 3$):\n"
            "$$107 = 1\\cdot 81 + 0\\cdot 27 + 2\\cdot 9 + 2\\cdot 3 + 2\\cdot 1 = 81 + 18 + 6 + 2.$$\n\n"
            "Logo, $107_{10} = (10222)_3$.\n\n"
            "**Resposta:** a) $(1101011)_2$; b) $(10222)_3$."
        ),
        "b2 = bin(107)[2:]\nn, digits = 107, []\nwhile n:\n    digits.append(str(n % 3))\n    n //= 3\nb3 = ''.join(reversed(digits))\nRESULT = (b2, b3)",
        "('1101011', '10222')",
    )

    # 20 — 2021 N2 Q02 — geometria
    add_item(
        20,
        "obm:2021:Fase Única:Nível 2:Q02",
        "geometria",
        "Nível 2",
        "medio",
        "lei_dos_senos_circunraio",
        "Determinação do circunraio e do comprimento da circunferência circunscrita pela Lei dos Senos",
        "Aplicar a forma estendida da Lei dos Senos a / sen(α) = 2R.",
        "2R = 14√3 / sen(60°) = 14√3 / (√3/2) = 28 => R = 14; comprimento = 2πR = 28π.",
        "Triângulo com um lado de medida 14√3 oposto a um ângulo interno de 60°.",
        "Raio R e comprimento exato da circunferência circunscrita ao triângulo.",
        "Enfatizar que basta conhecer um lado e seu ângulo oposto para fixar o circunraio.",
        "Circunraio pela Lei dos Senos estendida",
        (
            "Em um triângulo $UVW$, o lado $VW$ mede $14\\sqrt{3}$ e o ângulo interno oposto "
            "$\\angle VUW$ mede $60^\\circ$. Empregando a Lei dos Senos, determine o raio $R$ e o "
            "comprimento exato da circunferência circunscrita a $UVW$."
        ),
        "Na forma estendida da Lei dos Senos, a razão entre qualquer lado e o seno do ângulo oposto equivale ao diâmetro $2R$ da circunferência circunscrita.",
        (
            "Pela Lei dos Senos estendida:\n"
            "$$2R = \\frac{VW}{\\operatorname{sen}(\\angle VUW)} = \\frac{14\\sqrt{3}}{\\operatorname{sen} 60^\\circ} = \\frac{14\\sqrt{3}}{\\frac{\\sqrt{3}}{2}} = 28.$$\n\n"
            "Portanto, o circunraio mede $R = 14$, e o comprimento da circunferência circunscrita é:\n"
            "$$C = 2\\pi R = 28\\pi.$$\n\n"
            "**Resposta:** $R = 14$ e comprimento $28\\pi$."
        ),
        "import sympy as sp\nR = sp.simplify(14*sp.sqrt(3) / (2 * sp.sin(sp.pi/3)))\nRESULT = (int(R), str(2*sp.pi*R))",
        "(14, '28*pi')",
    )

    # 21 — 2021 N2 Q03 — combinatoria
    add_item(
        21,
        "obm:2021:Fase Única:Nível 2:Q03",
        "combinatoria",
        "Nível 2",
        "dificil",
        "permutacoes_vogais_separadas",
        "Contagem de permutações da palavra BRASIL sem que as duas vogais A e I fiquem adjacentes",
        "Usar contagem complementar subtraindo os anagramas com bloco AI/IA do total 6!.",
        "Total = 6! = 720; vogais juntas = 5! · 2! = 240; vogais separadas = 720 - 240 = 480.",
        "Seis letras distintas da palavra BRASIL (duas vogais A, I e quatro consoantes B, R, S, L).",
        "Quantidade de anagramas nos quais A e I não ocupam posições adjacentes.",
        "Aplicar contagem complementar em permutações sem repetição.",
        "Permutações de BRASIL com vogais separadas",
        (
            "Quantos anagramas da palavra **BRASIL** (formada por $6$ letras distintas) mantêm as "
            "duas vogais **A** e **I** sempre separadas por pelo menos uma consoante?"
        ),
        "Subtraia do total de $6!$ anagramas aqueles em que **A** e **I** formam um bloco contíguo (**AI** ou **IA**).",
        (
            "Como todas as $6$ letras de **BRASIL** são distintas, existem $6! = 720$ anagramas ao todo.\n\n"
            "Para contar os anagramas proibidos (com **A** e **I** adjacentes), agrupamos o par em "
            "um bloco único, permutando $5$ objetos ($5! = 120$ modos) e escolhendo a ordem interna "
            "do bloco (**AI** ou **IA**, $2! = 2$ modos), o que produz $120 \\times 2 = 240$ casos.\n\n"
            "Subtraindo do total:\n"
            "$$720 - 240 = 480.$$\n\n"
            "**Resposta:** $480$ anagramas."
        ),
        "from itertools import permutations\nRESULT = sum(1 for p in permutations('BRASIL') if abs(p.index('A') - p.index('I')) > 1)",
        "480",
    )

    # 22 — 2021 N2 Q04 — geometria
    add_item(
        22,
        "obm:2021:Fase Única:Nível 2:Q04",
        "geometria",
        "Nível 2",
        "dificil",
        "quadrilatero_de_varignon",
        "Propriedades métricas do quadrilátero de Varignon para diagonais ortogonais de comprimentos 18 e 26",
        "Aplicar o Teorema da Base Média nos quatro triângulos diagonais para identificar o retângulo de Varignon.",
        "Lados de Varignon são paralelos às diagonais e valem suas metades (9 e 13); diagonais ortogonais => retângulo de perímetro 44 e área 117.",
        "Quadrilátero convexo cujas diagonais são perpendiculares e medem 18 e 26.",
        "Classificação, perímetro e área do quadrilátero formado pelos pontos médios dos quatro lados.",
        "Demonstrar o Teorema de Varignon no caso de diagonais ortogonais.",
        "O retângulo de Varignon de diagonais ortogonais",
        (
            "Um quadrilátero convexo possui diagonais perpendiculares de comprimentos $18$ e $26$. "
            "Ligam-se consecutivamente os pontos médios dos quatro lados desse quadrilátero, "
            "formando um novo quadrilátero interno (chamado *quadrilátero de Varignon*).\n\n"
            "a) Justifique por que o quadrilátero de Varignon obtido é um retângulo.\n"
            "b) Obtenha o contorno total e a superfície interna desse retângulo."
        ),
        "Em cada triângulo determinado por uma diagonal, o segmento que liga dois pontos médios é paralelo a essa diagonal e mede exatamente a metade dela.",
        (
            "**a)** Pelo Teorema da Base Média aplicado aos quatro triângulos formados pelas "
            "diagonais:\n"
            "- dois lados opostos do quadrilátero de Varignon são paralelos à diagonal de "
            "comprimento $18$ e medem $18/2 = 9$;\n"
            "- os outros dois lados opostos são paralelos à diagonal de comprimento $26$ e medem "
            "$26/2 = 13$.\n\n"
            "Como as diagonais são perpendiculares entre si, lados adjacentes do quadrilátero de "
            "Varignon também formam ângulo de $90^\\circ$, caracterizando um **retângulo** $9 \\times 13$.\n\n"
            "**b)** Seu perímetro e sua área valem:\n"
            "$$P = 2(9 + 13) = 44 \\quad \\text{e} \\quad S = 9 \\times 13 = 117.$$\n\n"
            "**Resposta:** a) Retângulo $9 \\times 13$; b) Perímetro $44$ e área $117$."
        ),
        "a, b = 18 // 2, 26 // 2\nRESULT = (2*(a + b), a*b)",
        "(44, 117)",
    )

    # 23 — 2021 N2 Q05 — teoria-dos-numeros
    add_item(
        23,
        "obm:2021:Fase Única:Nível 2:Q05",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "congruencia_linear_modulo_composto",
        "Resolução completa da congruência linear 15x ≡ 9 (mod 24) com múltiplas classes solução",
        "Dividir a congruência e o módulo por mdc(15, 24) = 3 e levantar a solução única módulo 8 para 3 soluções módulo 24.",
        "15x ≡ 9 (mod 24) <=> 5x ≡ 3 (mod 8) <=> x ≡ 7 (mod 8) => soluções em {0..23}: 7, 15, 23.",
        "Congruência linear 15x ≡ 9 (mod 24).",
        "Todas as soluções x no intervalo {0, 1, ..., 23}.",
        "Destacar o surgimento de exatamente mdc(a, m) = 3 soluções distintas módulo m.",
        "Múltiplas soluções em congruência linear",
        (
            "Determine todos os inteiros $x \\in \\{0, 1, 2, \\dots, 23\\}$ que satisfazem a "
            "congruência linear:\n"
            "$$15x \\equiv 9 \\pmod{24},$$\n"
            "explicando por que existem exatamente três soluções distintas módulo $24$."
        ),
        "Como $\\operatorname{mdc}(15, 24) = 3$ divide $9$, divida os coeficientes e o módulo por $3$ para reduzir a congruência a módulo $8$.",
        (
            "Temos $d = \\operatorname{mdc}(15, 24) = 3$, que divide $9$. Logo, existem exatamente "
            "$d = 3$ soluções incongruentes módulo $24$.\n\n"
            "Dividindo toda a congruência (inclusive o módulo) por $3$:\n"
            "$$5x \\equiv 3 \\pmod 8.$$\n\n"
            "Multiplicando ambos os lados por $5$ (pois $5 \\times 5 = 25 \\equiv 1 \\pmod 8$):\n"
            "$$x \\equiv 15 \\equiv 7 \\pmod 8.$$\n\n"
            "Os representantes de $x = 8k + 7$ no conjunto $\\{0, 1, \\dots, 23\\}$ ocorrem para "
            "$k = 0, 1, 2$, fornecendo $x \\in \\{7, 15, 23\\}$.\n\n"
            "**Resposta:** $x \\in \\{7, 15, 23\\}$."
        ),
        "RESULT = [x for x in range(24) if (15 * x) % 24 == 9]",
        "[7, 15, 23]",
    )

    # 24 — 2021 N2 Q06 — teoria-dos-numeros
    add_item(
        24,
        "obm:2021:Fase Única:Nível 2:Q06",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "periodicidade_algarismo_unidades",
        "Prova de divisibilidade de 3^2027 + 7^2027 por 10 via periodicidade módulo 10",
        "Identificar o período 4 das potências de 3 e 7 módulo 10 e somar os algarismos terminais.",
        "2027 = 4·506 + 3 => 3^2027 ≡ 3^3 ≡ 7 e 7^2027 ≡ 7^3 ≡ 3 (mod 10) => soma ≡ 0 (mod 10).",
        "Soma de potências ímpares 3^2027 + 7^2027.",
        "Algarismo das unidades de cada parcela e demonstração de divisibilidade por 10.",
        "Usar periodicidade curta de 4 termos módulo 10.",
        "Periodicidade das unidades em 3²⁰²⁷ + 7²⁰²⁷",
        (
            "Analisando o comportamento periódico dos restos módulo $10$ das potências de $3$ e de "
            "$7$, identifique o dígito terminal de $3^{2027}$ e o dígito terminal de $7^{2027}$, "
            "concluindo que $3^{2027} + 7^{2027}$ é múltiplo de $10$."
        ),
        "Liste os primeiros cinco restos de $3^k$ e $7^k$ módulo $10$ para confirmar o ciclo de período $4$ e divida $2027$ por $4$.",
        (
            "Módulo $10$, as potências de $3$ seguem o ciclo $(3, 9, 7, 1)$ de período $4$ "
            "(pois $3^4 = 81 \\equiv 1$), e as potências de $7$ seguem o ciclo $(7, 9, 3, 1)$, também "
            "de período $4$ (pois $7^4 = 2401 \\equiv 1$).\n\n"
            "Como $2027 = 4 \\times 506 + 3$, o expoente deixa resto $3$ na divisão por $4$:\n"
            "- $3^{2027} \\equiv 3^3 = 27 \\equiv 7 \\pmod{10}$;\n"
            "- $7^{2027} \\equiv 7^3 = 343 \\equiv 3 \\pmod{10}$.\n\n"
            "Somando os algarismos das unidades:\n"
            "$$3^{2027} + 7^{2027} \\equiv 7 + 3 = 10 \\equiv 0 \\pmod{10}.$$\n\n"
            "Logo, a soma termina em $0$ e é múltipla de $10$.\n\n"
            "**Resposta:** Unidades $7$ e $3$; soma múltipla de $10$."
        ),
        "u3 = pow(3, 2027, 10)\nu7 = pow(7, 2027, 10)\nRESULT = (u3, u7, (u3 + u7) % 10 == 0)",
        "(7, 3, True)",
    )

    # 25 — 2021 N3 Q01 — geometria
    add_item(
        25,
        "obm:2021:Fase Única:Nível 3:Q01",
        "geometria",
        "Nível 3",
        "medio",
        "teorema_de_stewart_ceviana",
        "Cálculo exato de uma ceviana interna em triângulo 13-14-15 pelo Teorema de Stewart",
        "Aplicar a relação de Stewart a(d² + mn) = b²m + c²n para obter PD = 12.",
        "14(d² + 5·9) = 13²·9 + 15²·5 = 1521 + 1125 = 2646 => d² + 45 = 189 => d² = 144 => d = 12.",
        "Triângulo PQR de lados PQ = 13, PR = 15 e QR = 14 com ponto D em QR tal que QD = 5 e DR = 9.",
        "Comprimento exato da ceviana PD e verificação geométrica de que PD ⊥ QR.",
        "Combinar Teorema de Stewart com verificação pitagórica de ortogonalidade.",
        "Ceviana exata pelo Teorema de Stewart",
        (
            "Considere um triângulo $PQR$ com lados $PQ = 13$, $PR = 15$ e $QR = 14$. Marca-se "
            "sobre o lado $QR$ o ponto $D$ tal que $QD = 5$ e $DR = 9$.\n\n"
            "a) Aplicando o Teorema de Stewart, obtenha o comprimento exato da ceviana $PD$.\n"
            "b) Verifique, pelo Teorema de Pitágoras, que $PD$ coincide com a altura relativa ao lado $QR$."
        ),
        "Pelo Teorema de Stewart, $QR \\cdot (PD^2 + QD \\cdot DR) = PQ^2 \\cdot DR + PR^2 \\cdot QD$.",
        (
            "**a)** Pelo Teorema de Stewart aplicado à ceviana $PD$:\n"
            "$$14(PD^2 + 5 \\cdot 9) = 13^2 \\cdot 9 + 15^2 \\cdot 5.$$\n\n"
            "Calculando o membro direito:\n"
            "$$169 \\times 9 + 225 \\times 5 = 1\\,521 + 1\\,125 = 2\\,646.$$\n\n"
            "Dividindo ambos os lados por $14$:\n"
            "$$PD^2 + 45 = \\frac{2\\,646}{14} = 189 \\implies PD^2 = 144 \\implies PD = 12.$$\n\n"
            "**b)** Conferimos $QD^2 + PD^2 = 5^2 + 12^2 = 169 = 13^2 = PQ^2$ (e $DR^2 + PD^2 = 9^2 + 12^2 = 225 = 15^2 = PR^2$), "
            "provando que $\\angle PDQ = \\angle PDR = 90^\\circ$, logo $PD \\perp QR$.\n\n"
            "**Resposta:** a) $PD = 12$; b) Verificado por Pitágoras."
        ),
        "pd_sq = (13**2 * 9 + 15**2 * 5) // 14 - 5 * 9\npd = int(pd_sq ** 0.5)\nassert 5**2 + pd**2 == 13**2 and 9**2 + pd**2 == 15**2\nRESULT = pd",
        "12",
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
