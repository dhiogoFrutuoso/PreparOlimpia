"""Gera o lote mandacaru_b7 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b7"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_angulo_inscrito_prato() -> str:
    """Ilustração contextualizada: prato circular de cerâmica com ângulo central AOB = 116° e inscrito ACB = x."""
    svg = EditorialSvg(
        330,
        260,
        aria_label="Prato circular de centro O com ângulo central AOB medindo 116 graus e ângulo inscrito ACB medindo x subtendendo o mesmo arco AB",
        bg=T["bg"],
    )
    cx, cy, R = 165.0, 130.0, 92.0
    # A em 32°, B em 148° (diferença 116° no arco inferior); C no topo em 270° (-90°)
    pO = (cx, cy)
    pA = (cx + R * math.cos(math.radians(32)), cy + R * math.sin(math.radians(32)))
    pB = (cx + R * math.cos(math.radians(148)), cy + R * math.sin(math.radians(148)))
    pC = (cx, cy - R)

    svg.circle(cx, cy, R, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.5)
    # Raios OA e OB
    svg.line(pO[0], pO[1], pA[0], pA[1], stroke=T["terracotta"], stroke_width=2.0)
    svg.line(pO[0], pO[1], pB[0], pB[1], stroke=T["terracotta"], stroke_width=2.0)
    # Cordas CA e CB
    svg.line(pC[0], pC[1], pA[0], pA[1], stroke=T["ink"], stroke_width=2.0)
    svg.line(pC[0], pC[1], pB[0], pB[1], stroke=T["ink"], stroke_width=2.0)

    for p in [pO, pA, pB, pC]:
        svg.circle(p[0], p[1], 3.8, fill=T["ink"], stroke="none")

    svg.text(pO[0] + 12, pO[1] - 6, "O", size=13, weight=700, fill=T["terracotta"])
    svg.text(pA[0] + 12, pA[1] + 8, "A", size=14, weight=700, fill=T["ink"])
    svg.text(pB[0] - 12, pB[1] + 8, "B", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pC[0], pC[1] - 12, "C", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(cx, cy + 32, "116°", size=13, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text(cx, pC[1] + 34, "x = ?", size=13, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b7-03-prato-angulo-inscrito.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_moldura_quadrada() -> str:
    """Ilustração contextualizada: moldura quadrada externa 15 cm x 15 cm com foto interna 9 cm x 9 cm."""
    svg = EditorialSvg(
        320,
        260,
        aria_label="Moldura quadrada externa de 15 cm de lado envolvendo uma fotografia quadrada central de 9 cm de lado",
        bg=T["bg"],
    )
    # Escala 1 cm = 12 px -> externo 180x180 em (70, 36), interno 108x108 em (106, 72)
    svg.rect(70, 36, 180, 180, rx=6, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.6)
    svg.rect(106, 72, 108, 108, fill=T["surface"], stroke=T["ink"], stroke_width=2.0)

    svg.text(160, 122, "Foto", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(160, 140, "9 cm × 9 cm", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text(160, 238, "Moldura externa: 15 cm × 15 cm", size=12, weight=700, fill=T["terracotta"], anchor="middle")

    fname = "mandacaru-b7-05-moldura-quadrada.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_tira_tres_quadrados() -> str:
    """Ilustração contextualizada: faixa formada por 3 quadrados iguais de 5 cm colados lado a lado."""
    svg = EditorialSvg(
        360,
        180,
        aria_label="Faixa retangular formada por três quadrados iguais de 5 cm de lado colados lado a lado em fila",
        bg=T["bg"],
    )
    x0, y0, s = 75.0, 50.0, 70.0
    fills = [T["sun_soft"], T["cactus_soft"], T["terracotta_soft"]]
    for i in range(3):
        svg.rect(x0 + i * s, y0, s, s, fill=fills[i], stroke=T["ink"], stroke_width=2.2)

    svg.text(x0 + s / 2, y0 - 10, "5 cm", size=13, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(x0 - 12, y0 + s / 2 + 4, "5 cm", size=13, weight=700, fill=T["crimson"], anchor="end")
    svg.text(x0 + 1.5 * s, y0 + s + 28, "3 quadrados congruentes de 5 cm", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b7-12-tira-tres-quadrados.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_parede_janela_malha() -> str:
    """Ilustração contextualizada: parede 7x4 quadradinhos de 1 cm com janela branca 2x2 no centro."""
    svg = EditorialSvg(
        360,
        220,
        aria_label="Malha retangular de 7 colunas por 4 linhas de quadradinhos de 1 cm de lado, com um quadrado central 2 por 2 deixado em branco representando uma janela",
        bg=T["bg"],
    )
    x0, y0, cell = 68.0, 34.0, 32.0
    window = {(1, 2), (1, 3), (2, 2), (2, 3)}
    for r in range(4):
        for c in range(7):
            fill = T["surface"] if (r, c) in window else T["sky_soft"]
            svg.rect(x0 + c * cell, y0 + r * cell, cell, cell, fill=fill, stroke=T["border"], stroke_width=1.4)
    # Contorno da janela
    svg.rect(x0 + 2 * cell, y0 + 1 * cell, 2 * cell, 2 * cell, fill="none", stroke=T["terracotta"], stroke_width=2.4)
    svg.rect(x0, y0, 7 * cell, 4 * cell, fill="none", stroke=T["ink"], stroke_width=2.2)

    svg.text(x0 + 3.5 * cell, y0 + 4 * cell + 26, "Cada quadradinho mede 1 cm × 1 cm (janela 2 × 2 em branco)", size=11, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b7-20-parede-janela-malha.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_03 = build_svg_angulo_inscrito_prato()
    fig_05 = build_svg_moldura_quadrada()
    fig_12 = build_svg_tira_tres_quadrados()
    fig_20 = build_svg_parede_janela_malha()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        topic: str,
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
        options: list[tuple[str, str]],
        correct_option: str,
        figure: QuestionFigure | None = None,
        figure_archetype: str = "",
    ) -> None:
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = figure is not None
        parts = ref_id.split(":")
        phase = parts[2]
        level = parts[3]
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="mandacaru",
                area="matematica",
                targetPhase=phase,
                targetLevel=level,
                targetType="multipla_escolha",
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
                visualStyle="ilustracao_contextualizada" if has_fig else "texto_puro",
                abstractionProfile="contextualizado_cultural",
                sourceKind="metadata_only",
            )
        )
        opt_objs = [QuestionOption(label=lbl, text=txt) for lbl, txt in options]
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="mandacaru",
            level=level,
            topic=topic,
            subtopic="",
            difficulty=difficulty,
            type="multipla_escolha",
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

    # 01 — Zumbi dos Palmares Presencial Q12 — algebra — medio (Key A)
    add_item(
        1,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q12",
        "algebra",
        "medio",
        "inequacao_orcamento_cadernos_frete",
        "Quantidade máxima inteira de cadernos de R$ 14 comprados com orçamento de R$ 180 descontando frete fixo de R$ 26",
        "14n + 26 <= 180 => 14n <= 154 => n <= 11 cadernos.",
        "Orçamento de R$ 180,00; frete fixo de R$ 26,00; preço unitário de R$ 14,00.",
        "Número máximo de cadernos que podem ser encomendados.",
        "Subtrair o frete fixo antes de dividir pelo preço unitário.",
        "Orçamento escolar para encomenda de cadernos",
        (
            "O grêmio estudantil dispõe de $\\text{R\\$}\\,180{,}00$ para encomendar cadernos de desenho que "
            "custam $\\text{R\\$}\\,14{,}00$ cada, mais uma entrega fixa de $\\text{R\\$}\\,26{,}00$. "
            "Qual é o limite máximo de cadernos que o grêmio consegue comprar sem estourar o caixa?"
        ),
        "Desconte primeiro os $\\text{R\\$}\\,26{,}00$ da entrega ($180 - 26 = 154$) e divida por $14$.",
        (
            "Montando a inequação $14n + 26 \\le 180 \\implies 14n \\le 154 \\implies n \\le 11$. "
            "Logo, o máximo é **$11$ cadernos**.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (180 - 26) // 14",
        "11",
        [("A", "$11$"), ("B", "$10$"), ("C", "$12$"), ("D", "$9$"), ("E", "$13$")],
        "A",
    )

    # 02 — Zumbi dos Palmares Presencial Q13 — algebra — medio (Key B)
    add_item(
        2,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q13",
        "algebra",
        "medio",
        "diluicao_polpa_acerola_proporcao_1_para_3",
        "Volume de polpa concentrada de acerola necessário em 2.400 mL de suco preparado na razão 1 parte de polpa para 3 de água",
        "Total = 1 + 3 = 4 partes => 1 parte = 2400 / 4 = 600 mL de polpa.",
        "Proporção 1:3 (polpa : água) para obter 2,4 L (2.400 mL) de suco pronto.",
        "Quantidade de polpa concentrada em mililitros.",
        "Dividir por 4 (total de partes), evitando dividir por 3 (que daria 800 mL).",
        "Preparo de suco de acerola na cantina",
        (
            "Na cantina da escola, o suco de acerola é preparado misturando $1$ medida de polpa concentrada "
            "para cada $3$ medidas de água. Para preparar uma jarra com $2\\,400\\,\\text{mL}$ de suco pronto, "
            "quantos mililitros de polpa concentrada devem ser colocados?"
        ),
        "A mistura completa tem $1 + 3 = 4$ partes iguais, sendo $1$ parte de polpa: divida $2\\,400$ por $4$.",
        (
            "Como $1$ parte de polpa somada a $3$ partes de água perfaz $4$ partes, a polpa corresponde a "
            "$\\dfrac{1}{4}$ do total: $\\dfrac{2\\,400}{4} = 600\\,\\text{mL}$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 2400 // (1 + 3)",
        "600",
        [("A", "$800\\,\\text{mL}$"), ("B", "$600\\,\\text{mL}$"), ("C", "$480\\,\\text{mL}$"), ("D", "$720\\,\\text{mL}$"), ("E", "$500\\,\\text{mL}$")],
        "B",
    )

    # 03 — Zumbi dos Palmares Presencial Q14 — geometria — medio (Key C, SVG)
    add_item(
        3,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q14",
        "geometria",
        "medio",
        "angulo_inscrito_metade_central_prato_ceramica",
        "Medida do ângulo inscrito ACB em um prato circular sabendo que o ângulo central AOB mede 116°",
        "Ângulo inscrito = metade do ângulo central correspondente => 116° / 2 = 58°.",
        "Circunferência de centro O com ângulo central AOB = 116° e ponto C no arco maior.",
        "Medida em graus do ângulo inscrito x = ∠ACB.",
        "Aplicar diretamente a propriedade ∠ACB = (1/2)∠AOB.",
        "Ângulo inscrito na pintura do prato de barro",
        (
            "Na decoração geométrica de um prato circular de cerâmica centrado em $O$, dois raios formam "
            "o ângulo central $\\angle AOB = 116^\\circ$, conforme a ilustração. Quantos graus mede o ângulo "
            "inscrito $x = \\angle ACB$ apoiado sobre o mesmo arco $AB$?"
        ),
        "Todo ângulo inscrito em uma circunferência mede exatamente a metade do ângulo central que enxerga o mesmo arco.",
        (
            "Pela propriedade do ângulo inscrito:\n"
            "$$x = \\frac{\\angle AOB}{2} = \\frac{116^\\circ}{2} = 58^\\circ.$$\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 116 // 2",
        "58",
        [("A", "$116^\\circ$"), ("B", "$64^\\circ$"), ("C", "$58^\\circ$"), ("D", "$54^\\circ$"), ("E", "$62^\\circ$")],
        "C",
        figure=QuestionFigure(
            url=fig_03,
            alt="Prato circular de centro O com ângulo central AOB de 116 graus e ângulo inscrito ACB igual a x",
            caption="Prato circular destacando o ângulo central de 116° e o ângulo inscrito x.",
        ),
        figure_archetype="circunferencia_angulo_inscrito_central",
    )

    # 04 — Zumbi dos Palmares Presencial Q15 — algebra — dificil (Key D)
    add_item(
        4,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q15",
        "algebra",
        "dificil",
        "sistema_cestas_basquete_escolar_2_e_3_pontos",
        "Número de cestas de 3 pontos em uma partida de basquete escolar com 18 cestas (de 2 e 3 pontos) somando 41 pontos",
        "3x + 2(18 - x) = 41 => x + 36 = 41 => x = 5 cestas de 3 pontos.",
        "18 cestas convertidas (apenas de 2 ou 3 pontos) totalizando 41 pontos.",
        "Quantidade de cestas de 3 pontos marcadas.",
        "Subtrair 2 × 18 = 36 do total 41 para achar diretamente o número de cestas de 3 pontos.",
        "Cestas de dois e três pontos no interclasses",
        (
            "No torneio interclasses de basquete, a equipe da escola converteu exatamente $18$ arremessos de "
            "quadra (somente cestas de $2$ pontos e de $3$ pontos, sem lances livres), acumulando $41$ pontos "
            "no placar. Quantas cestas de **$3$ pontos** essa equipe converteu?"
        ),
        "Se todas as $18$ cestas valessem $2$ pontos, o placar seria $36$; cada cesta de $3$ pontos acrescenta $+1$ ponto extra.",
        (
            "Chamando de $x$ o total de cestas de $3$ pontos: $3x + 2(18 - x) = 41 \\implies x + 36 = 41 \\implies x = 5$ "
            "cestas de $3$ pontos (e $13$ de $2$ pontos).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = next(x for x in range(19) if 3*x + 2*(18 - x) == 41)",
        "5",
        [("A", "$3$"), ("B", "$4$"), ("C", "$6$"), ("D", "$5$"), ("E", "$7$")],
        "D",
    )

    # 05 — Zumbi dos Palmares Presencial Q16 — geometria — dificil (Key E, SVG)
    add_item(
        5,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q16",
        "geometria",
        "dificil",
        "area_moldura_madeira_quadrados_concentricos",
        "Área exclusiva da moldura de madeira entre um quadrado externo de 15 cm e uma foto quadrada interna de 9 cm",
        "15² - 9² = 225 - 81 = 144 cm².",
        "Moldura quadrada externa 15 cm × 15 cm envolvendo abertura quadrada 9 cm × 9 cm.",
        "Superfície exclusiva da madeira da moldura em cm².",
        "Aplicar diferença de quadrados (15 - 9)(15 + 9) = 6 × 24 = 144 cm².",
        "Superfície de madeira em porta-retratos",
        (
            "Um porta-retratos artesanal quadrado mede $15\\,\\text{cm}$ de lado por fora e acomoda no centro "
            "uma fotografia quadrada de $9\\,\\text{cm}$ de lado, conforme o esquema. Quantos centímetros "
            "quadrados correspondem exclusivamente à área da moldura de madeira?"
        ),
        "Subtraia a área da fotografia ($9^2 = 81\\,\\text{cm}^2$) da área externa total ($15^2 = 225\\,\\text{cm}^2$).",
        (
            "A área exclusiva da moldura vale $15^2 - 9^2 = 225 - 81 = 144\\,\\text{cm}^2$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 15**2 - 9**2",
        "144",
        [("A", "$36\\,\\text{cm}^2$"), ("B", "$96\\,\\text{cm}^2$"), ("C", "$120\\,\\text{cm}^2$"), ("D", "$136\\,\\text{cm}^2$"), ("E", "$144\\,\\text{cm}^2$")],
        "E",
        figure=QuestionFigure(
            url=fig_05,
            alt="Moldura quadrada externa de 15 cm contendo fotografia quadrada interna de 9 cm",
            caption="Porta-retratos quadrado (15 cm externos e fotografia de 9 cm).",
        ),
        figure_archetype="quadrados_concentricos_moldura",
    )

    # 06 — Zumbi dos Palmares Presencial Q17 — geometria — dificil (Key A)
    add_item(
        6,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q17",
        "geometria",
        "dificil",
        "comprimento_arco_semicircular_portico",
        "Extensão da parte curva de um pórtico semicircular de diâmetro 10 m usando π ≈ 3,14",
        "Raio R = 5 m => comprimento do semicírculo = π · R ≈ 3,14 × 5 = 15,7 m.",
        "Arco semicircular (meia circunferência) com 10 m de diâmetro; π ≈ 3,14.",
        "Comprimento apenas da curva do arco em metros.",
        "Usar πR = (2πR)/2 com R = 5 m (evitando usar o diâmetro como raio).",
        "Pórtico semicircular na entrada do parque",
        (
            "Na entrada do parque da cidade, ergue-se um pórtico luminoso em formato de **meia circunferência** "
            "com $10\\,\\text{m}$ de abertura (diâmetro) na base. Adotando $\\pi \\approx 3{,}14$, quantos metros "
            "de mangueira de LED cobrem apenas o arco curvo superior?"
        ),
        "O raio é metade do diâmetro ($R = 5\\,\\text{m}$); o arco de meia circunferência mede $\\pi R$.",
        (
            "Com $R = \\dfrac{10}{2} = 5\\,\\text{m}$, o comprimento do arco semicircular vale "
            "$\\pi R \\approx 3{,}14 \\times 5 = 15{,}7\\,\\text{m}$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = round(3.14 * 5, 1)",
        "15.7",
        [("A", "$15{,}7\\,\\text{m}$"), ("B", "$31{,}4\\,\\text{m}$"), ("C", "$25{,}7\\,\\text{m}$"), ("D", "$12{,}5\\,\\text{m}$"), ("E", "$18{,}8\\,\\text{m}$")],
        "A",
    )

    # 07 — Zumbi dos Palmares Presencial Q18 — geometria — dificil (Key B)
    add_item(
        7,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q18",
        "geometria",
        "dificil",
        "volume_prisma_triangular_barraca_camping",
        "Volume interno de uma barraca em prisma triangular reto com frente triangular de base 2 m, altura 1,5 m e profundidade 3 m",
        "Área da frente = (2 × 1,5)/2 = 1,5 m² => Volume = 1,5 × 3 = 4,5 m³.",
        "Prisma triangular reto: base do triângulo 2 m, altura do triângulo 1,5 m, comprimento 3 m.",
        "Volume interno em metros cúbicos.",
        "Multiplicar a área da secção triangular pela profundidade do prisma.",
        "Volume interno de barraca prismática",
        (
            "Uma barraca de acampamento tem o formato de um prisma triangular reto: a entrada triangular mede "
            "$2\\,\\text{m}$ na base por $1{,}5\\,\\text{m}$ de altura, e a barraca estende-se por $3\\,\\text{m}$ "
            "de profundidade. Qual é o volume interno dessa barraca?"
        ),
        "Calcule primeiro a área do triângulo da entrada ($\\dfrac{2 \\times 1{,}5}{2} = 1{,}5\\,\\text{m}^2$) e multiplique pela profundidade ($3\\,\\text{m}$).",
        (
            "A área da base triangular é $\\dfrac{2 \\times 1{,}5}{2} = 1{,}5\\,\\text{m}^2$. Multiplicando "
            "pela profundidade de $3\\,\\text{m}$, o volume vale $1{,}5 \\times 3 = 4{,}5\\,\\text{m}^3$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = round(((2 * 1.5) / 2) * 3, 1)",
        "4.5",
        [("A", "$3{,}0\\,\\text{m}^3$"), ("B", "$4{,}5\\,\\text{m}^3$"), ("C", "$6{,}0\\,\\text{m}^3$"), ("D", "$9{,}0\\,\\text{m}^3$"), ("E", "$5{,}5\\,\\text{m}^3$")],
        "B",
    )

    # 08 — Zumbi dos Palmares Presencial Q19 — geometria — dificil (Key C)
    add_item(
        8,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q19",
        "geometria",
        "dificil",
        "numero_lados_poligono_regular_externo_40",
        "Número de lados de um canteiro poligonal regular sabendo que cada ângulo externo mede 40°",
        "n = 360° / 40° = 9 lados (eneágono regular).",
        "Polígono convexo regular com ângulo externo igual a 40°.",
        "Quantidade de lados do polígono.",
        "Usar a constância da soma dos ângulos externos (360°).",
        "Identificando um polígono pelo ângulo externo",
        (
            "Um arquiteto desenhou um espelho d'água em formato de polígono convexo regular em que cada "
            "ângulo externo mede exatamente $40^\\circ$. Quantos lados possui esse espelho d'água?"
        ),
        "Em todo polígono convexo, a soma dos ângulos externos vale sempre $360^\\circ$: divida $360^\\circ$ por $40^\\circ$.",
        (
            "Como os $n$ ângulos externos são iguais e somam $360^\\circ$, temos $n = \\dfrac{360^\\circ}{40^\\circ} = 9$ lados "
            "(um eneágono regular).\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 360 // 40",
        "9",
        [("A", "$6$"), ("B", "$8$"), ("C", "$9$"), ("D", "$10$"), ("E", "$12$")],
        "C",
    )

    # 09 — Zumbi dos Palmares Presencial Q20 — algebra — dificil (Key D)
    add_item(
        9,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q20",
        "algebra",
        "dificil",
        "taxa_variacao_funcao_afim_entregas",
        "Taxa por quilômetro (coeficiente angular) de uma entrega linear que custa R$ 15 para 2 km e R$ 27 para 6 km",
        "a = (27 - 15) / (6 - 2) = 12 / 4 = R$ 3,00 por km.",
        "Função afim C(d) = ad + b com C(2) = 15 e C(6) = 27.",
        "Valor cobrado por quilômetro adicional (coeficiente a).",
        "Calcular ΔC / Δd diretamente sem precisar achar o termo fixo b = 9.",
        "Tarifa por quilômetro no serviço de entregas",
        (
            "Uma cooperativa de entregas rápidas calcula a tarifa pela lei linear $C(d) = ad + b$, em que "
            "$d$ indica o trajeto em quilômetros. Se uma entrega de $2\\,\\text{km}$ sai por $\\text{R\\$}\\,15{,}00$ "
            "e uma entrega de $6\\,\\text{km}$ sai por $\\text{R\\$}\\,27{,}00$, quanto vale o acréscimo por "
            "quilômetro rodado ($a$)?"
        ),
        "Compare o aumento no preço ($27 - 15 = \\text{R\\$}\\,12{,}00$) com o aumento na distância ($6 - 2 = 4\\,\\text{km}$).",
        (
            "Pela taxa de variação da função afim:\n"
            "$$a = \\frac{27 - 15}{6 - 2} = \\frac{12}{4} = \\text{R\\$}\\,3{,}00\\text{ por quilômetro.}$$\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (27 - 15) // (6 - 2)",
        "3",
        [("A", "$\\text{R\\$}\\,2{,}00$"), ("B", "$\\text{R\\$}\\,2{,}50$"), ("C", "$\\text{R\\$}\\,4{,}00$"), ("D", "$\\text{R\\$}\\,3{,}00$"), ("E", "$\\text{R\\$}\\,4{,}50$")],
        "D",
    )

    # 10 — Cajuína 2025 On-line Q01 — geometria — facil (Key E)
    add_item(
        10,
        "mandacaru:2025:On-line:Cajuína:Q01",
        "geometria",
        "facil",
        "reconhecimento_solido_cilindro_lata",
        "Associação de uma lata redonda de leite condensado (duas bases circulares paralelas) ao sólido cilindro",
        "Duas bases circulares congruentes e superfície lateral curva caracterizam o cilindro.",
        "Objeto cotidiano: lata redonda com tampa e fundo circulares planos.",
        "Nome do sólido geométrico correspondente.",
        "Diferenciar cilindro (2 bases circulares) de cone (1 base) e esfera (sem faces planas).",
        "Formas geométricas na despensa de casa",
        (
            "Ao organizar a despensa da cozinha, Sofia observou uma lata fechada de doce de leite, que tem "
            "tampa e fundo em formato de círculo plano ligados por uma parede arredondada. Qual sólido "
            "geométrico representa essa lata?"
        ),
        "Pense no sólido redondo que possui **duas** bases circulares paralelas e nenhuma ponta afiada.",
        (
            "O sólido com duas bases circulares paralelas e corpo lateral arredondado é o **cilindro**.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 'cilindro'",
        "cilindro",
        [("A", "Cone"), ("B", "Esfera"), ("C", "Pirâmide"), ("D", "Cubo"), ("E", "Cilindro")],
        "E",
    )

    # 11 — Cajuína 2025 On-line Q02 — algebra — facil (Key A)
    add_item(
        11,
        "mandacaru:2025:On-line:Cajuína:Q02",
        "algebra",
        "facil",
        "adicao_tres_parcelas_figurinhas_semana",
        "Soma de três parcelas de figurinhas ganhas por Tiago (14 + 19 + 12 = 45)",
        "14 + 19 + 12 = 45 figurinhas.",
        "Três lotes de figurinhas: 14, 19 e 12.",
        "Total acumulado de figurinhas novas.",
        "Agrupar parcelas convenientes (14 + 12 = 26; 26 + 19 = 45).",
        "Coleção de figurinhas durante a semana",
        (
            "Durante as férias no interior, Tiago recebeu $14$ figurinhas na feira, ganhou $19$ em trocas com "
            "os primos e ainda recebeu $12$ de presente do avô. Quantas figurinhas novas Tiago reuniu ao todo?"
        ),
        "Some primeiro $14 + 12 = 26$ e depois acrescente $19$ (dica: somar $20$ e tirar $1$).",
        (
            "Efetuando a adição: $14 + 19 + 12 = 33 + 12 = 45$ figurinhas.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 14 + 19 + 12",
        "45",
        [("A", "$45$"), ("B", "$43$"), ("C", "$44$"), ("D", "$46$"), ("E", "$47$")],
        "A",
    )

    # 12 — Cajuína 2025 On-line Q03 — geometria — facil (Key B, SVG)
    add_item(
        12,
        "mandacaru:2025:On-line:Cajuína:Q03",
        "geometria",
        "facil",
        "perimetro_tira_tres_quadrados_5cm",
        "Perímetro externo de uma tira formada por três quadrados congruentes de 5 cm de lado colados em fila",
        "Largura = 3 × 5 = 15 cm, altura = 5 cm => perímetro = 2·(15 + 5) = 40 cm (8 segmentos externos de 5 cm).",
        "Três quadrados de 5 cm de lado unidos em linha formando um retângulo 15 cm × 5 cm.",
        "Comprimento da borda externa da faixa inteira.",
        "Contar apenas os 8 segmentos externos de 5 cm (descartando as 2 divisórias internas).",
        "Borda externa da faixa de três quadrados",
        (
            "Três quadrados coloridos de $5\\,\\text{cm}$ de lado foram colados em fila formando a faixa "
            "retangular ilustrada. Quantos centímetros mede a borda externa completa dessa faixa?"
        ),
        "A faixa tem $3$ segmentos em cima, $3$ embaixo, $1$ na esquerda e $1$ na direita: são $8$ segmentos de $5\\,\\text{cm}$.",
        (
            "Contando os segmentos externos ao redor da faixa: $3 + 3 + 1 + 1 = 8$ segmentos de $5\\,\\text{cm}$, "
            "somando $8 \\times 5 = 40\\,\\text{cm}$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 8 * 5",
        "40",
        [("A", "$30\\,\\text{cm}$"), ("B", "$40\\,\\text{cm}$"), ("C", "$45\\,\\text{cm}$"), ("D", "$60\\,\\text{cm}$"), ("E", "$35\\,\\text{cm}$")],
        "B",
        figure=QuestionFigure(
            url=fig_12,
            alt="Faixa retangular formada por três quadrados de 5 cm colados lado a lado",
            caption="Faixa retangular composta por 3 quadrados de 5 cm de lado.",
        ),
        figure_archetype="tira_tres_quadrados_perimetro",
    )

    # 13 — Cajuína 2025 On-line Q04 — geometria — facil (Key C)
    add_item(
        13,
        "mandacaru:2025:On-line:Cajuína:Q04",
        "geometria",
        "facil",
        "vertices_piramide_base_quadrada",
        "Contagem total de vértices de uma pirâmide de base quadrada (4 na base + 1 no ápice = 5)",
        "4 vértices da base quadrada + 1 vértice superior = 5 vértices.",
        "Pirâmide reta cuja base é um quadrado.",
        "Número total de vértices (pontas) do sólido.",
        "Somar os 4 cantos da base quadrada ao vértice do topo.",
        "Vértices da tenda piramidal",
        (
            "Na aula de artes, os alunos montaram uma maquete de tenda piramidal apoiada sobre um quadrado, "
            "usando palitos como arestas e bolinhas de massinha para unir cada ponta (vértice). Quantas bolinhas "
            "de massinha são necessárias para montar uma tenda?"
        ),
        "Conte as $4$ pontas do quadrado da base e acrescente a ponta lá no alto onde todos os palitos inclinados se encontram.",
        (
            "Uma pirâmide de base quadrada possui $4$ vértices na base e $1$ vértice no topo, "
            "totalizando $4 + 1 = 5$ vértices.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 4 + 1",
        "5",
        [("A", "$4$"), ("B", "$6$"), ("C", "$5$"), ("D", "$8$"), ("E", "$3$")],
        "C",
    )

    # 14 — Cajuína 2025 On-line Q05 — algebra — facil (Key D)
    add_item(
        14,
        "mandacaru:2025:On-line:Cajuína:Q05",
        "algebra",
        "facil",
        "divisao_exata_balas_gengibre_netos",
        "Divisão igualitária de 56 balas de gengibre entre 7 netos",
        "56 / 7 = 8 balas para cada neto.",
        "56 balas repartidas igualmente entre 7 netos.",
        "Quantidade recebida por cada neto.",
        "Aplicar a tabuada do 7 (7 × 8 = 56).",
        "Repartindo balas de gengibre entre os netos",
        (
            "Dona Antônia guardou $56$ balas de gengibre em um pote de vidro e decidiu distribuí-las em "
            "quantidades exatamente iguais entre seus $7$ netos. Quantas balas cada neto recebeu?"
        ),
        "Pense na tabuada do $7$: qual número multiplicado por $7$ resulta em $56$?",
        (
            "Dividindo igualmente: $\\dfrac{56}{7} = 8$ balas para cada neto.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 56 // 7",
        "8",
        [("A", "$6$"), ("B", "$7$"), ("C", "$9$"), ("D", "$8$"), ("E", "$10$")],
        "D",
    )

    # 15 — Cajuína 2025 On-line Q06 — logica — facil (Key E)
    add_item(
        15,
        "mandacaru:2025:On-line:Cajuína:Q06",
        "logica",
        "facil",
        "sequencia_dobrando_palmas_brincadeira",
        "Quinto termo da sequência de palmas que dobra a cada rodada: 3, 6, 12, 24, ...",
        "24 × 2 = 48 palmas.",
        "Sequência 3, 6, 12, 24 dobrando a cada nova rodada.",
        "Quantidade de palmas na 5ª rodada.",
        "Identificar a razão multiplicativa ×2.",
        "Brincadeira rítmica dobrando as palmas",
        (
            "Em uma roda musical na quadra, as crianças batem palmas dobrando a quantidade a cada nova "
            "rodada: $3$ na $1^\\text{a}$, $6$ na $2^\\text{a}$, $12$ na $3^\\text{a}$ e $24$ na $4^\\text{a}$. "
            "Quantas palmas devem ser batidas na $5^\\text{a}$ rodada?"
        ),
        "Para achar a $5^\\text{a}$ rodada, basta dobrar o número da $4^\\text{a}$ rodada ($24 \\times 2$).",
        (
            "Dobrando a $4^\\text{a}$ rodada: $24 \\times 2 = 48$ palmas.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 3 * (2**4)",
        "48",
        [("A", "$30$"), ("B", "$36$"), ("C", "$42$"), ("D", "$44$"), ("E", "$48$")],
        "E",
    )

    # 16 — Cajuína 2025 On-line Q07 — geometria — facil (Key A)
    add_item(
        16,
        "mandacaru:2025:On-line:Cajuína:Q07",
        "geometria",
        "facil",
        "conversao_centimetros_milimetros_lapis",
        "Conversão do comprimento de um lápis de 14 cm para milímetros (140 mm)",
        "1 cm = 10 mm => 14 cm = 140 mm.",
        "Lápis medindo 14 cm na régua escolar.",
        "Mesma medida expressa em milímetros.",
        "Multiplicar centímetros por 10 (evitando multiplicar por 100).",
        "Medindo o lápis em milímetros na régua",
        (
            "Ao medir seu lápis de cor novo com uma régua escolar, Caio verificou que ele tem exatamente "
            "$14\\,\\text{cm}$ de comprimento. Quantos **milímetros** mede esse lápis?"
        ),
        "Cada $1\\,\\text{cm}$ na régua é dividido em $10$ risquinhos de $1\\,\\text{mm}$: multiplique $14 \\times 10$.",
        (
            "Como $1\\,\\text{cm} = 10\\,\\text{mm}$, temos $14\\,\\text{cm} = 14 \\times 10 = 140\\,\\text{mm}$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 14 * 10",
        "140",
        [("A", "$140\\,\\text{mm}$"), ("B", "$1\\,400\\,\\text{mm}$"), ("C", "$28\\,\\text{mm}$"), ("D", "$70\\,\\text{mm}$"), ("E", "$104\\,\\text{mm}$")],
        "A",
    )

    # 17 — Cajuína 2025 On-line Q08 — logica — facil (Key B)
    add_item(
        17,
        "mandacaru:2025:On-line:Cajuína:Q08",
        "logica",
        "facil",
        "transitividade_massas_tres_frutas_feira",
        "Ordenação transitiva de três frutas: melancia > abacaxi > manga => manga é a mais leve",
        "Melancia > Abacaxi > Manga => menor massa = Manga.",
        "Comparações: melancia mais pesada que abacaxi; abacaxi mais pesado que manga.",
        "Qual das três frutas é a mais leve.",
        "Aplicar transitividade da relação 'mais pesado que'.",
        "Comparando frutas na cesta da feira",
        (
            "Na cesta de frutas trazida da feira, a melancia é mais pesada que o abacaxi, e o abacaxi é mais "
            "pesado que a manga. Qual dessas três frutas é a mais leve?"
        ),
        "Ordene da mais pesada para a mais leve: melancia $\\to$ abacaxi $\\to$ manga.",
        (
            "Pela ordem decrescente de peso (melancia $\\gt$ abacaxi $\\gt$ manga), a fruta mais leve é a **manga**.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 'manga'",
        "manga",
        [("A", "Melancia"), ("B", "Manga"), ("C", "Abacaxi"), ("D", "Abacaxi e manga empatam"), ("E", "Não dá para saber")],
        "B",
    )

    # 18 — Cajuína 2025 On-line Q09 — logica — facil (Key C)
    add_item(
        18,
        "mandacaru:2025:On-line:Cajuína:Q09",
        "logica",
        "facil",
        "contagem_meses_exposicao_artesanato",
        "Número de meses inteiros de uma exposição aberta de 1º de março até 31 de agosto do mesmo ano",
        "Março (3), abril (4), maio (5), junho (6), julho (7) e agosto (8) => 8 - 3 + 1 = 6 meses.",
        "Período de 1º de março a 31 de agosto do mesmo ano.",
        "Total de meses completos de funcionamento.",
        "Contar inclusivamente ambos os meses extremos (março e agosto).",
        "Duração em meses da mostra de artesanato",
        (
            "Uma mostra itinerante de bonecos de barro abriu suas portas no dia $1^\\circ$ de março e "
            "permaneceu aberta até o dia $31$ de agosto do mesmo ano. Por quantos meses completos essa "
            "mostra ficou aberta ao público?"
        ),
        "Conte incluindo o mês inicial e o final: março, abril, maio, junho, julho e agosto.",
        (
            "Os meses completos de funcionamento são março, abril, maio, junho, julho e agosto — "
            "exatamente **$6$ meses**.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 8 - 3 + 1",
        "6",
        [("A", "$4$ meses"), ("B", "$5$ meses"), ("C", "$6$ meses"), ("D", "$7$ meses"), ("E", "$8$ meses")],
        "C",
    )

    # 19 — Cajuína 2025 On-line Q10 — geometria — facil (Key D)
    add_item(
        19,
        "mandacaru:2025:On-line:Cajuína:Q10",
        "geometria",
        "facil",
        "metade_angulo_reto_dobradura_papel",
        "Ângulo obtido ao dobrar exatamente ao meio um canto reto (90°) de um papel quadrado",
        "90° / 2 = 45°.",
        "Ângulo reto (90°) bissectado por uma dobra diagonal.",
        "Medida em graus de cada ângulo formado.",
        "Dividir 90° por 2.",
        "Dobradura na quina do papel quadrado",
        (
            "Na oficina de dobraduras, Gabriel traçou a bissetriz diagonal de um ângulo de $90^\\circ$ em um "
            "cartão quadrado, repartindo-o em dois setores congruentes. Quantos graus mede cada setor obtido?"
        ),
        "Divida o ângulo reto ($90^\\circ$) por $2$.",
        (
            "A metade de $90^\\circ$ é $\\dfrac{90^\\circ}{2} = 45^\\circ$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 90 // 2",
        "45",
        [("A", "$30^\\circ$"), ("B", "$60^\\circ$"), ("C", "$40^\\circ$"), ("D", "$45^\\circ$"), ("E", "$50^\\circ$")],
        "D",
    )

    # 20 — Cajuína 2025 On-line Q11 — geometria — medio (Key E, SVG)
    add_item(
        20,
        "mandacaru:2025:On-line:Cajuína:Q11",
        "geometria",
        "medio",
        "area_malha_parede_azul_janela_branca",
        "Área pintada de azul em uma malha 7 × 4 quadradinhos de 1 cm² com uma janela branca 2 × 2 no interior",
        "Total = 7 × 4 = 28 cm²; janela = 2 × 2 = 4 cm² => azul = 28 - 4 = 24 cm².",
        "Malha retangular 7 cm × 4 cm com abertura quadrada branca 2 cm × 2 cm.",
        "Área da parte pintada de azul em cm².",
        "Subtrair os 4 quadradinhos da janela dos 28 quadradinhos totais.",
        "Pintura da parede com janela na malha",
        (
            "Na malha desenhada, cada quadradinho tem área de $1\\,\\text{cm}^2$. A região retangular de "
            "$7$ por $4$ quadradinhos representa uma parede pintada de azul, com uma janelinha quadrada "
            "$2 \\times 2$ deixada em branco. Quantos centímetros quadrados foram pintados de azul?"
        ),
        "Multiplique $7 \\times 4 = 28$ quadradinhos no retângulo inteiro e desconte os $2 \\times 2 = 4$ quadradinhos brancos da janela.",
        (
            "O retângulo completo contém $7 \\times 4 = 28$ quadradinhos, e a janela ocupa $2 \\times 2 = 4$ "
            "quadradinhos. Logo, a área pintada de azul é $28 - 4 = 24\\,\\text{cm}^2$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 7 * 4 - 2 * 2",
        "24",
        [("A", "$20\\,\\text{cm}^2$"), ("B", "$22\\,\\text{cm}^2$"), ("C", "$26\\,\\text{cm}^2$"), ("D", "$28\\,\\text{cm}^2$"), ("E", "$24\\,\\text{cm}^2$")],
        "E",
        figure=QuestionFigure(
            url=fig_20,
            alt="Malha de 7 por 4 quadradinhos azuis de 1 cm com quadrado central 2 por 2 em branco",
            caption="Representação quadriculada (7 × 4) da parede azul com janela branca 2 × 2.",
        ),
        figure_archetype="malha_subtracao_janela",
    )

    # 21 — Cajuína 2025 On-line Q12 — geometria — medio (Key A)
    add_item(
        21,
        "mandacaru:2025:On-line:Cajuína:Q12",
        "geometria",
        "medio",
        "barbante_caixa_quadrada_mais_laco",
        "Comprimento de barbante para dar uma volta em uma caixa quadrada de 13 cm de lado mais 8 cm para o laço",
        "4 × 13 + 8 = 52 + 8 = 60 cm.",
        "Caixa quadrada de lado 13 cm + sobra de 8 cm para o laço.",
        "Comprimento total de barbante necessário.",
        "Somar o laço (8 cm) ao perímetro do quadrado (52 cm).",
        "Barbante e laço na caixa de presente",
        (
            "Para enfeitar uma caixinha quadrada de $13\\,\\text{cm}$ de lado, Lara passou um barbante "
            "dando exatamente uma volta ao redor das quatro laterais e deixou mais $8\\,\\text{cm}$ extras "
            "para fazer o laço. Quantos centímetros de barbante ela usou ao todo?"
        ),
        "Multiplique $4 \\times 13 = 52\\,\\text{cm}$ para a volta completa e some os $8\\,\\text{cm}$ do laço.",
        (
            "A volta completa consome $4 \\times 13 = 52\\,\\text{cm}$. Com os $8\\,\\text{cm}$ do laço, "
            "são $52 + 8 = 60\\,\\text{cm}$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 4 * 13 + 8",
        "60",
        [("A", "$60\\,\\text{cm}$"), ("B", "$52\\,\\text{cm}$"), ("C", "$56\\,\\text{cm}$"), ("D", "$64\\,\\text{cm}$"), ("E", "$48\\,\\text{cm}$")],
        "A",
    )

    # 22 — Cajuína 2025 On-line Q13 — teoria-dos-numeros — medio (Key B)
    add_item(
        22,
        "mandacaru:2025:On-line:Cajuína:Q13",
        "teoria-dos-numeros",
        "medio",
        "soma_tres_primeiros_multiplos_positivos_7",
        "Soma dos três menores múltiplos positivos de 7 (7 + 14 + 21 = 42)",
        "7 + 14 + 21 = 42.",
        "Três primeiros múltiplos positivos de 7.",
        "Soma desses três múltiplos.",
        "Lembrar que múltiplos positivos começam em 7 (não em 0).",
        "Soma dos primeiros múltiplos positivos de $7$",
        (
            "Em um jogo de tabuada na sala de aula, o desafio pede para encontrar os **três menores "
            "múltiplos positivos de $7$** (maiores que zero) e somá-los. Qual resultado se obtém?"
        ),
        "Liste os três primeiros resultados da tabuada do $7$ ($7, 14$ e $21$) e faça a adição.",
        (
            "Os três menores múltiplos positivos de $7$ são $7$, $14$ e $21$. Somando: $7 + 14 + 21 = 42$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 7 + 14 + 21",
        "42",
        [("A", "$21$"), ("B", "$42$"), ("C", "$35$"), ("D", "$49$"), ("E", "$28$")],
        "B",
    )

    # 23 — Cajuína 2025 On-line Q14 — geometria — medio (Key C)
    add_item(
        23,
        "mandacaru:2025:On-line:Cajuína:Q14",
        "geometria",
        "medio",
        "encaixe_pecas_2cm_tabuleiro_6cm",
        "Quantidade de peças quadradas de 2 cm que preenchem um tabuleiro quadrado de 6 cm de lado",
        "Cabem 6/2 = 3 peças em cada fileira e 3 fileiras => 3 × 3 = 9 peças.",
        "Tabuleiro quadrado 6 cm × 6 cm e peças quadradas 2 cm × 2 cm.",
        "Número total de peças que cabem exatamente no tabuleiro.",
        "Combater o erro linear de dividir 6 por 2 (= 3) em vez de multiplicar 3 × 3 (= 9).",
        "Preenchendo o tabuleiro com peças quadradas",
        (
            "Um mini tabuleiro quadrado mede $6\\,\\text{cm}$ de lado e será coberto completamente por "
            "pecinhas quadradas de madeira com $2\\,\\text{cm}$ de lado, sem sobreposições. Quantas pecinhas "
            "cabem ao todo nesse tabuleiro?"
        ),
        "Veja quantas pecinhas de $2\\,\\text{cm}$ cabem em uma fileira de $6\\,\\text{cm}$ ($3$) e quantas fileiras cabem ($3$): multiplique $3 \\times 3$.",
        (
            "Em cada direção cabem $\\dfrac{6}{2} = 3$ pecinhas. Portanto, o tabuleiro comporta "
            "$3 \\times 3 = 9$ pecinhas (ou $\\dfrac{6^2}{2^2} = \\dfrac{36}{4} = 9$).\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (6 // 2) * (6 // 2)",
        "9",
        [("A", "$3$"), ("B", "$6$"), ("C", "$9$"), ("D", "$12$"), ("E", "$8$")],
        "C",
    )

    # 24 — Cajuína 2025 On-line Q15 — logica — medio (Key D)
    add_item(
        24,
        "mandacaru:2025:On-line:Cajuína:Q15",
        "logica",
        "medio",
        "movimentos_degraus_arquibancada_quadra",
        "Posição final na arquibancada partindo do 5º degrau após subir 7, descer 4 e subir 6",
        "5 + 7 - 4 + 6 = 14º degrau.",
        "Posição inicial: 5º degrau; deslocamentos: +7, -4, +6.",
        "Degrau final alcançado por Júlia.",
        "Acompanhar passo a passo as adições e subtrações de posição.",
        "Subindo e descendo na arquibancada",
        (
            "Na arquibancada do ginásio escolar, Júlia está sentada no $5^\\circ$ degrau. Para conversar com "
            "amigas, ela sobe $7$ degraus, depois desce $4$ degraus e, por fim, sobe mais $6$ degraus. Em qual "
            "degrau Júlia parou?"
        ),
        "Acompanhe cada movimento a partir do $5$: $5 + 7 = 12$, depois $12 - 4 = 8$, e por último $8 + 6$.",
        (
            "Efetuando os deslocamentos em ordem: $5 + 7 = 12$; $12 - 4 = 8$; $8 + 6 = 14^\\circ$ degrau.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 5 + 7 - 4 + 6",
        "14",
        [("A", "$10^\\circ$ degrau"), ("B", "$12^\\circ$ degrau"), ("C", "$13^\\circ$ degrau"), ("D", "$14^\\circ$ degrau"), ("E", "$16^\\circ$ degrau")],
        "D",
    )

    # 25 — Cajuína 2025 On-line Q16 — teoria-dos-numeros — dificil (Key E)
    add_item(
        25,
        "mandacaru:2025:On-line:Cajuína:Q16",
        "teoria-dos-numeros",
        "dificil",
        "relacao_fundamental_divisao_cocadas_caixas",
        "Reconstrução do dividendo (total de cocadas) sabendo que 6 caixas receberam 9 cocadas cada com sobra de 4",
        "Dividendo = divisor × quociente + resto = 6 × 9 + 4 = 54 + 4 = 58 cocadas.",
        "6 caixas contendo 9 cocadas cada e resto igual a 4 cocadas.",
        "Quantidade inicial total de cocadas.",
        "Aplicar D = d · q + r na prova real da divisão.",
        "Embalando cocadas cremosas em caixas",
        (
            "Dona Dalva distribuiu todas as suas cocadas cremosas igualmente em $6$ caixas, colocando "
            "exatamente $9$ cocadas em cada caixa, e ainda sobraram $4$ cocadas sobre a bandeja. Quantas "
            "cocadas Dona Dalva havia preparado ao todo?"
        ),
        "Multiplique o número de caixas ($6$) pela quantidade em cada caixa ($9$) e some as $4$ cocadas que sobraram.",
        (
            "Pela relação fundamental da divisão: $6 \\times 9 + 4 = 54 + 4 = 58$ cocadas.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 6 * 9 + 4",
        "58",
        [("A", "$54$"), ("B", "$50$"), ("C", "$60$"), ("D", "$62$"), ("E", "$58$")],
        "E",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (25 objetivas + 4 SVGs).")


if __name__ == "__main__":
    main()
