"""Gera o lote mandacaru_b8 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b8"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_lenco_dobrado() -> str:
    """Ilustração contextualizada: lenço quadrado de 12 cm dividido pela diagonal em metade triangular."""
    svg = EditorialSvg(
        300,
        240,
        aria_label="Lenço quadrado de 12 cm de lado com uma diagonal tracejada destacando metade triangular sombreada",
        bg=T["bg"],
    )
    x0, y0, s = 78.0, 36.0, 144.0
    svg.rect(x0, y0, s, s, fill=T["surface"], stroke=T["muted"], stroke_width=1.6, dash="5,4")
    svg.polygon([(x0, y0), (x0, y0 + s), (x0 + s, y0 + s)], fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.6)

    svg.text(x0 - 12, y0 + s / 2 + 4, "12 cm", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(x0 + s / 2, y0 + s + 24, "12 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + s * 0.34, y0 + s * 0.72, "lenço dobrado", size=11, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b8-04-lenco-dobrado.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_cabo_mastro_60() -> str:
    """Ilustração contextualizada: cabo de 20 m preso ao solo a 60° com distância horizontal x até o mastro."""
    svg = EditorialSvg(
        360,
        240,
        aria_label="Mastro vertical sustentado por um cabo de aço inclinado de 20 metros formando 60 graus com o solo horizontal e afastamento horizontal x desconhecido",
        bg=T["bg"],
    )
    # Triângulo 30-60-90: base x = 100 px, altura = 173 px
    pM = (106.0, 194.0)   # base mastro
    pT = (106.0, 38.0)    # topo mastro
    pP = (214.0, 194.0)   # estaca no solo

    svg.polygon([pM, pP, pT], fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.0)
    svg.line(pM[0], pM[1], pT[0], pT[1], stroke=T["ink"], stroke_width=4.0)
    svg.line(pT[0], pT[1], pP[0], pP[1], stroke=T["terracotta"], stroke_width=3.0)

    ra = 12.0
    svg.line(pM[0] + ra, pM[1], pM[0] + ra, pM[1] - ra, stroke=T["ink"], stroke_width=1.4)
    svg.line(pM[0], pM[1] - ra, pM[0] + ra, pM[1] - ra, stroke=T["ink"], stroke_width=1.4)

    svg.text((pT[0] + pP[0]) / 2 + 16, (pT[1] + pP[1]) / 2 - 4, "cabo = 20 m", size=13, weight=700, fill=T["terracotta"])
    svg.text(pP[0] - 32, pP[1] - 12, "60°", size=13, weight=700, fill=T["cactus"], anchor="end")
    svg.text((pM[0] + pP[0]) / 2, pM[1] + 24, "x = ?", size=14, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b8-11-cabo-mastro-60.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_arco_pendulo_60() -> str:
    """Ilustração contextualizada: pêndulo de 18 cm descrevendo um arco circular de 60°."""
    svg = EditorialSvg(
        330,
        240,
        aria_label="Pêndulo de 18 centímetros de comprimento balançando em um setor circular de ângulo central 60 graus",
        bg=T["bg"],
    )
    cx, cy, R = 165.0, 42.0, 142.0
    # Ângulos 60° e 120° para baixo (em SVG y cresce para baixo)
    x1 = cx + R * math.cos(math.radians(60))
    y1 = cy + R * math.sin(math.radians(60))
    x2 = cx + R * math.cos(math.radians(120))
    y2 = cy + R * math.sin(math.radians(120))

    d = f"M {cx:.1f} {cy:.1f} L {x1:.1f} {y1:.1f} A {R:.1f} {R:.1f} 0 0 1 {x2:.1f} {y2:.1f} Z"
    svg.path(d, fill=T["sky_soft"], stroke=T["ink"], stroke_width=2.0)
    # Arco destacado
    arc_only = f"M {x1:.1f} {y1:.1f} A {R:.1f} {R:.1f} 0 0 1 {x2:.1f} {y2:.1f}"
    svg.path(arc_only, fill="none", stroke=T["crimson"], stroke_width=3.2)

    svg.circle(cx, cy, 4.0, fill=T["ink"], stroke="none")
    svg.circle(x1, y1, 6.0, fill=T["terracotta"], stroke=T["ink"], stroke_width=1.5)
    svg.circle(x2, y2, 6.0, fill=T["terracotta"], stroke=T["ink"], stroke_width=1.5)

    svg.text(cx, cy + 54, "60°", size=14, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text((cx + x1) / 2 + 18, (cy + y1) / 2, "R = 18 cm", size=12, weight=700, fill=T["ink"])
    svg.text(cx, y1 + 36, "comprimento do arco = ?", size=12, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b8-16-pendulo-arco-60.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_pista_chafariz() -> str:
    """Ilustração contextualizada: pista circular concêntrica (R = 7 m) ao redor de chafariz (r = 4 m)."""
    svg = EditorialSvg(
        330,
        240,
        aria_label="Pista circular concêntrica de raio externo R = 7 m envolvendo um chafariz circular central de raio r = 4 m",
        bg=T["bg"],
    )
    cx, cy = 165.0, 118.0
    R_px, r_px = 88.0, 50.0
    svg.circle(cx, cy, R_px, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.5)
    svg.circle(cx, cy, r_px, fill=T["sky_soft"], stroke=T["ink"], stroke_width=2.0)
    svg.circle(cx, cy, 3.4, fill=T["ink"], stroke="none")

    svg.line(cx, cy, cx - r_px, cy, stroke=T["ink"], stroke_width=1.7, dash="4,3")
    svg.line(cx, cy, cx + R_px, cy, stroke=T["crimson"], stroke_width=1.9)

    svg.text(cx - r_px / 2, cy - 10, "r = 4 m", size=11, weight=700, fill=T["ink"], anchor="middle")
    svg.text(cx + R_px / 2 + 12, cy - 10, "R = 7 m", size=11, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(cx, cy + R_px + 24, "Pista circular (R = 7 m) e chafariz (r = 4 m)", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b8-21-pista-chafariz.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_04 = build_svg_lenco_dobrado()
    fig_11 = build_svg_cabo_mastro_60()
    fig_16 = build_svg_arco_pendulo_60()
    fig_21 = build_svg_pista_chafariz()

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

    # 01 — Cajuína 2025 On-line Q17 — algebra — dificil (Key A)
    add_item(
        1,
        "mandacaru:2025:On-line:Cajuína:Q17",
        "algebra",
        "dificil",
        "vaquinha_presente_avo_proporcao_1_2_3",
        "Contribuição do irmão caçula em uma vaquinha de R$ 72 onde o do meio deu o dobro e o mais velho deu o triplo",
        "1 parte + 2 partes + 3 partes = 6 partes => 72 / 6 = R$ 12,00.",
        "Total R$ 72,00 dividido entre caçula (x), irmão do meio (2x) e mais velho (3x).",
        "Quantia contribuída pelo caçula.",
        "Somar todas as partes (1 + 2 + 3 = 6) antes de dividir R$ 72,00.",
        "Vaquinha para o presente da avó",
        (
            "Três irmãos juntaram $\\text{R\\$}\\,72{,}00$ para comprar um xale bordado para a avó. "
            "O irmão do meio deu o dobro da quantia do caçula, e o mais velho deu o triplo da quantia do caçula. "
            "Quantos reais o caçula colocou nessa vaquinha?"
        ),
        "Juntos, os três irmãos contribuíram com $1 + 2 + 3 = 6$ partes iguais ao valor do caçula: divida $72$ por $6$.",
        (
            "Representando a cota do caçula por $x$, temos $x + 2x + 3x = 72 \\implies 6x = 72 \\implies x = \\text{R\\$}\\,12{,}00$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 72 // (1 + 2 + 3)",
        "12",
        [("A", "$\\text{R\\$}\\,12{,}00$"), ("B", "$\\text{R\\$}\\,14{,}00$"), ("C", "$\\text{R\\$}\\,18{,}00$"), ("D", "$\\text{R\\$}\\,24{,}00$"), ("E", "$\\text{R\\$}\\,10{,}00$")],
        "A",
    )

    # 02 — Cajuína 2025 On-line Q18 — teoria-dos-numeros — dificil (Key B)
    add_item(
        2,
        "mandacaru:2025:On-line:Cajuína:Q18",
        "teoria-dos-numeros",
        "dificil",
        "soma_sete_primeiros_impares_boliche",
        "Soma dos sete primeiros números ímpares (1 + 3 + 5 + 7 + 9 + 11 + 13 = 49) em um jogo de boliche escolar",
        "Agrupando pares extremos (1+13) + (3+11) + (5+9) + 7 = 3×14 + 7 = 49 (= 7²).",
        "Sete pinos de boliche numerados com os ímpares consecutivos de 1 a 13.",
        "Pontuação total ao derrubar todos os sete pinos.",
        "Emparelhar extremos somando 14 (ou usar a identidade da soma dos n primeiros ímpares = n²).",
        "Pontuação máxima no boliche de garrafas",
        (
            "No boliche de garrafas recicladas da gincana, as sete garrafas valem exatamente os números "
            "ímpares $1$, $3$, $5$, $7$, $9$, $11$ e $13$. Se Beatriz conseguiu derrubar todas as sete "
            "garrafas em uma só jogada, quantos pontos ela marcou?"
        ),
        "Emparelhe as pontas que somam $14$: $(1 + 13) + (3 + 11) + (5 + 9)$ e some o pino central $7$.",
        (
            "Somando os sete primeiros ímpares: $1 + 3 + 5 + 7 + 9 + 11 + 13 = 7^2 = 49$ pontos.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = sum(range(1, 14, 2))",
        "49",
        [("A", "$42$"), ("B", "$49$"), ("C", "$56$"), ("D", "$36$"), ("E", "$51$")],
        "B",
    )

    # 03 — Cajuína 2025 On-line Q19 — teoria-dos-numeros — dificil (Key C)
    add_item(
        3,
        "mandacaru:2025:On-line:Cajuína:Q19",
        "teoria-dos-numeros",
        "dificil",
        "contagem_algarismo_5_paginas_1_a_60",
        "Frequência exata do dígito 5 ao numerar todas as páginas de um caderno de 1 até 60",
        "Unidades: {5,15,25,35,45,55} (6 vezes); dezenas: {50,51,...,59} (10 vezes) => 6 + 10 = 16 vezes.",
        "Numeração sequencial de páginas de 1 até 60.",
        "Quantas vezes o algarismo 5 é escrito ao todo.",
        "Lembrar de contar o número 55 duas vezes (uma na dezena e outra na unidade).",
        "Contando o algarismo $5$ nas páginas do caderno",
        (
            "Um poeta numerou à mão as folhas de seu caderno de cordéis da folha $1$ até a folha $60$. "
            "Quantas vezes ele precisou traçar o dígito **$5$** durante toda essa numeração?"
        ),
        "Conte separadamente quantas vezes o $5$ aparece na casa das unidades ($5, 15, 25, 35, 45, 55$) e na casa das dezenas ($50$ até $59$).",
        (
            "Na casa das unidades o $5$ surge $6$ vezes ($5, 15, 25, 35, 45, 55$), e na casa das dezenas "
            "surge $10$ vezes ($50, 51, \\dots, 59$). Ao todo, ele é escrito $6 + 10 = 16$ vezes.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = sum(str(n).count('5') for n in range(1, 61))",
        "16",
        [("A", "$14$"), ("B", "$15$"), ("C", "$16$"), ("D", "$17$"), ("E", "$11$")],
        "C",
    )

    # 04 — Cajuína 2025 On-line Q20 — geometria — dificil (Key D, SVG)
    add_item(
        4,
        "mandacaru:2025:On-line:Cajuína:Q20",
        "geometria",
        "dificil",
        "area_lenco_quadrado_dobrado_diagonal",
        "Área do triângulo obtido ao dobrar um lenço quadrado de 12 cm de lado exatamente ao meio pela diagonal",
        "Área do quadrado = 12 × 12 = 144 cm² => metade triangular = 144 / 2 = 72 cm².",
        "Lenço quadrado de 12 cm × 12 cm dobrado pela diagonal em um triângulo.",
        "Área do lenço dobrado em cm².",
        "Dividir a área do quadrado (144 cm²) exatamente por 2.",
        "Superfície do lenço dobrado na diagonal",
        (
            "Para enfeitar o chapéu de palha, Cecília dobrou um lenço quadrado de $12\\,\\text{cm}$ de lado "
            "pela diagonal, obtendo o triângulo sombreado no desenho. Qual área corresponde à face desse lenço dobrado?"
        ),
        "Calcule a área do lenço quadrado aberto ($12 \\times 12 = 144\\,\\text{cm}^2$) e pegue exatamente a metade.",
        (
            "A área do lenço aberto é $12 \\times 12 = 144\\,\\text{cm}^2$. Dobrando pela diagonal, obtém-se "
            "exatamente a metade: $\\dfrac{144}{2} = 72\\,\\text{cm}^2$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (12 * 12) // 2",
        "72",
        [("A", "$48\\,\\text{cm}^2$"), ("B", "$60\\,\\text{cm}^2$"), ("C", "$144\\,\\text{cm}^2$"), ("D", "$72\\,\\text{cm}^2$"), ("E", "$84\\,\\text{cm}^2$")],
        "D",
        figure=QuestionFigure(
            url=fig_04,
            alt="Lenço quadrado de 12 cm de lado dobrado pela diagonal formando metade triangular sombreada",
            caption="Lenço quadrado de 12 cm dobrado ao meio pela diagonal.",
        ),
        figure_archetype="quadrado_dobrado_diagonal_area",
    )

    # 05 — Lampião 2025 On-line Q01 — algebra — facil (Key E)
    add_item(
        5,
        "mandacaru:2025:On-line:Lampião:Q01",
        "algebra",
        "facil",
        "funcao_linear_aquecimento_estufa_flores",
        "Temperatura de uma estufa de flores após 4 horas partindo de 16 °C com aquecimento constante de 1,5 °C/h",
        "T(4) = 16 + 1,5 × 4 = 16 + 6 = 22 °C.",
        "Temperatura inicial 16 °C; taxa linear +1,5 °C por hora durante 4 horas.",
        "Temperatura atingida ao fim de 4 horas.",
        "Avaliar função afim T(t) = 16 + 1,5t em t = 4.",
        "Aquecimento linear na estufa de flores",
        (
            "Na serra de Guaramiranga, uma estufa de rosas inicia a manhã a $16^\\circ\\text{C}$ e aquece "
            "a uma taxa constante de $1{,}5^\\circ\\text{C}$ por hora. Após exatamente $4$ horas, qual "
            "temperatura o termômetro da estufa marcará?"
        ),
        "Multiplique a taxa horária ($1{,}5^\\circ\\text{C}$) pelas $4$ horas ($6^\\circ\\text{C}$) e some à temperatura inicial ($16^\\circ\\text{C}$).",
        (
            "Em $4$ horas a temperatura sobe $4 \\times 1{,}5 = 6^\\circ\\text{C}$, atingindo "
            "$16 + 6 = 22^\\circ\\text{C}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = int(16 + 1.5 * 4)",
        "22",
        [("A", "$19^\\circ\\text{C}$"), ("B", "$20{,}5^\\circ\\text{C}$"), ("C", "$21{,}5^\\circ\\text{C}$"), ("D", "$23{,}5^\\circ\\text{C}$"), ("E", "$22^\\circ\\text{C}$")],
        "E",
    )

    # 06 — Lampião 2025 On-line Q02 — logica — facil (Key A)
    add_item(
        6,
        "mandacaru:2025:On-line:Lampião:Q02",
        "logica",
        "facil",
        "equivalencia_disjuntiva_regra_biblioteca",
        "Equivalência lógica (P -> Q) ⇔ (¬P ∨ Q) aplicada à regra de livros raros na biblioteca",
        "Se é raro -> não sai da sala equivale a: não é raro OU não sai da sala.",
        "Regra condicional: 'Se o livro for raro, ele não pode sair da sala'.",
        "Expressão logicamente equivalente utilizando o conectivo 'ou'.",
        "Aplicar a equivalência (P -> Q) ≡ (¬P ∨ Q).",
        "Equivalência disjuntiva na regra da biblioteca",
        (
            "A placa da biblioteca estadual avisa: *\"Se o livro for raro, então ele não pode sair da sala.\"* "
            "Qual das frases listadas usando o conectivo **ou** preserva exatamente o mesmo sentido dessa regra?"
        ),
        "Lembre a equivalência clássica $(P \\to Q) \\equiv (\\neg P \\lor Q)$: negue a primeira parte, troque \"se... então\" por \"ou\" e mantenha a segunda parte.",
        (
            "Aplicando $(P \\to Q) \\equiv (\\neg P \\lor Q)$, obtemos: "
            "**\"O livro não é raro ou não pode sair da sala.\"**\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 'nao_raro_ou_nao_sai'",
        "nao_raro_ou_nao_sai",
        [
            ("A", "O livro não é raro ou não pode sair da sala."),
            ("B", "O livro é raro ou não pode sair da sala."),
            ("C", "O livro não é raro e não pode sair da sala."),
            ("D", "O livro é raro ou pode sair da sala."),
            ("E", "O livro não é raro ou pode sair da sala."),
        ],
        "A",
    )

    # 07 — Lampião 2025 On-line Q03 — teoria-dos-numeros — facil (Key B)
    add_item(
        7,
        "mandacaru:2025:On-line:Lampião:Q03",
        "teoria-dos-numeros",
        "facil",
        "criterio_divisibilidade_9_codigo_barras",
        "Algarismo oculto d que torna o código de cinco dígitos 28d45 divisível por 9",
        "2 + 8 + d + 4 + 5 = 19 + d; único múltiplo de 9 com 0 <= d <= 9 é 27 => d = 8.",
        "Código de cinco dígitos 28d45 múltiplo exato de 9.",
        "Único dígito d entre 0 e 9.",
        "Aplicar o critério da soma dos algarismos módulo 9.",
        "Dígito verificador múltiplo de $9$",
        (
            "Um selo de autenticidade traz um código de cinco algarismos na forma $28d45$, onde $d$ é um "
            "único dígito apagado. Se o numeral completo for divisível por $9$, qual algarismo substitui $d$?"
        ),
        "Some os dígitos visíveis ($2 + 8 + 4 + 5 = 19$) e veja quanto falta para alcançar o próximo múltiplo de $9$ ($27$).",
        (
            "Pelo critério de divisibilidade por $9$, $2 + 8 + d + 4 + 5 = 19 + d$ deve ser múltiplo de $9$. "
            "O único múltiplo de $9$ entre $19$ e $28$ é $27$, logo $d = 27 - 19 = 8$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = next(d for d in range(10) if int(f'28{d}45') % 9 == 0)",
        "8",
        [("A", "$6$"), ("B", "$8$"), ("C", "$7$"), ("D", "$9$"), ("E", "$5$")],
        "B",
    )

    # 08 — Lampião 2025 On-line Q04 — logica — facil (Key C)
    add_item(
        8,
        "mandacaru:2025:On-line:Lampião:Q04",
        "logica",
        "facil",
        "tabela_verdade_conectivos_proposicoes",
        "Identificação da única proposição composta verdadeira quando P é verdadeira e Q é falsa",
        "Com P = V e Q = F: P ∧ Q (F), P -> Q (F), P ∨ Q (V), P <-> Q (F), ¬P (F).",
        "Proposição P verdadeira ('20 é múltiplo de 4') e proposição Q falsa ('15 é primo').",
        "Qual proposição composta tem valor lógico verdadeiro.",
        "Aplicar tabela-verdade básica dos conectivos lógicos.",
        "Valor lógico com conectivos proposicionais",
        (
            "Considere as duas sentenças: $P$: *\"$20$ é múltiplo de $4$\"* (verdadeira) e $Q$: *\"$15$ é "
            "número primo\"* (falsa). Dentre as cinco fórmulas lógicas apresentadas, assinale a única **verdadeira**."
        ),
        "Com $P$ verdadeira e $Q$ falsa, a disjunção ($P \\lor Q$, \"ou\") é verdadeira, enquanto $P \\land Q$, $P \\to Q$ e $P \\leftrightarrow Q$ são falsas.",
        (
            "Avaliando cada conectivo para $P = V$ e $Q = F$: $P \\land Q = F$, $P \\to Q = F$, "
            "$P \\lor Q = V$, $P \\leftrightarrow Q = F$ e $\\neg P = F$. Logo, apenas **$P \\lor Q$** é verdadeira.\n\n"
            "**Alternativa correta:** C."
        ),
        "P, Q = True, False\nCORRECT_LABEL = 'C'\nRESULT = (P or Q) and not (P and Q) and not ((not P) or Q)",
        "True",
        [
            ("A", "$P \\land Q$"),
            ("B", "$P \\to Q$"),
            ("C", "$P \\lor Q$"),
            ("D", "$P \\leftrightarrow Q$"),
            ("E", "$\\neg P$"),
        ],
        "C",
    )

    # 09 — Lampião 2025 On-line Q05 — logica — facil (Key D)
    add_item(
        9,
        "mandacaru:2025:On-line:Lampião:Q05",
        "logica",
        "facil",
        "escala_plantoes_medica_pa_calendario",
        "Dia do 5º plantão do mês de uma médica que trabalha a cada 6 dias começando no dia 3",
        "3 + 4 × 6 = 3 + 24 = dia 27 (dias: 3, 9, 15, 21, 27).",
        "Primeiro plantão no dia 3; intervalo fixo de 6 dias entre plantões consecutivos.",
        "Dia do mês em que ocorre o 5º plantão.",
        "Somar 4 intervalos de 6 dias (não 5 intervalos) à data inicial.",
        "Escala de plantões no calendário mensal",
        (
            "Uma médica cumpre plantão em um posto de saúde de Maceió rigorosamente a cada $6$ dias. "
            "Se o seu $1^\\circ$ plantão de outubro caiu no dia $3$, em qual dia do mês acontecerá o seu "
            "$5^\\circ$ plantão?"
        ),
        "Liste os plantões somando $6$ a cada etapa: $3, 9, 15, 21, \\dots$ (são $4$ saltos de $6$ dias até o $5^\\circ$ plantão).",
        (
            "Os cinco primeiros plantões caem nos dias $3, 9, 15, 21$ e **$27$** ($3 + 4 \\times 6 = 27$).\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 3 + 4 * 6",
        "27",
        [("A", "Dia $21$"), ("B", "Dia $24$"), ("C", "Dia $30$"), ("D", "Dia $27$"), ("E", "Dia $29$")],
        "D",
    )

    # 10 — Lampião 2025 On-line Q06 — geometria — facil (Key E)
    add_item(
        10,
        "mandacaru:2025:On-line:Lampião:Q06",
        "geometria",
        "facil",
        "conversao_graus_radianos_turbina_eolica",
        "Conversão de um giro angular de 150° de uma pá eólica para radianos (5π/6 rad)",
        "150° × (π / 180°) = 15π / 18 = 5π / 6 rad.",
        "Ângulo de rotação igual a 150°.",
        "Medida equivalente em radianos (fração simplificada de π).",
        "Simplificar 150/180 dividindo numerador e denominador por 30.",
        "Giro de pá eólica em radianos",
        (
            "Em um parque eólico no litoral potiguar, uma pá de aerogerador girou exatamente "
            "$150^\\circ$ em torno de seu eixo. Qual é a medida desse giro expressa em **radianos**?"
        ),
        "Use a equivalência $180^\\circ = \\pi\\,\\text{rad}$ e simplifique a fração $\\dfrac{150\\pi}{180}$.",
        (
            "Convertendo por regra de três com $180^\\circ = \\pi\\,\\text{rad}$:\n"
            "$$\\theta = \\frac{150\\pi}{180} = \\frac{5\\pi}{6}\\,\\text{rad}.$$\n\n**Alternativa correta:** E."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'E'\nRESULT = Fraction(150, 180)",
        "5/6",
        [
            ("A", "$\\dfrac{2\\pi}{3}\\,\\text{rad}$"),
            ("B", "$\\dfrac{3\\pi}{4}\\,\\text{rad}$"),
            ("C", "$\\dfrac{7\\pi}{6}\\,\\text{rad}$"),
            ("D", "$\\dfrac{4\\pi}{5}\\,\\text{rad}$"),
            ("E", "$\\dfrac{5\\pi}{6}\\,\\text{rad}$"),
        ],
        "E",
    )

    # 11 — Lampião 2025 On-line Q07 — geometria — facil (Key A, SVG)
    add_item(
        11,
        "mandacaru:2025:On-line:Lampião:Q07",
        "geometria",
        "facil",
        "cosseno_60_graus_cabo_mastro_solo",
        "Afastamento horizontal x entre a base de um mastro e a estaca de um cabo de 20 m inclinado a 60° com o chão",
        "cos 60° = x / 20 => 1/2 = x / 20 => x = 10 m.",
        "Cabo reto de 20 m formando 60° com o solo horizontal.",
        "Distância horizontal x até o pé do mastro.",
        "Aplicar cos 60° = 1/2 sem confundir com sen 60° = √3/2.",
        "Ancoragem de mastro com cabo a $60^\\circ$",
        (
            "Um cabo de aço esticado de $20\\,\\text{m}$ liga o topo de um mastro vertical de iluminação "
            "a uma estaca cravada no solo plano, formando $60^\\circ$ com o chão, como ilustrado. Qual é a "
            "distância horizontal $x$ entre a base do mastro e a estaca?"
        ),
        "No triângulo retângulo, $x$ é o cateto adjacente ao ângulo de $60^\\circ$: use $\\cos 60^\\circ = \\dfrac{x}{20} = \\dfrac{1}{2}$.",
        (
            "Aplicando o cosseno de $60^\\circ$: $\\dfrac{x}{20} = \\cos 60^\\circ = \\dfrac{1}{2} \\implies x = 10\\,\\text{m}$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 20 // 2",
        "10",
        [("A", "$10\\,\\text{m}$"), ("B", "$10\\sqrt{3}\\,\\text{m}$"), ("C", "$10\\sqrt{2}\\,\\text{m}$"), ("D", "$12\\,\\text{m}$"), ("E", "$15\\,\\text{m}$")],
        "A",
        figure=QuestionFigure(
            url=fig_11,
            alt="Mastro vertical com cabo de aço de 20 m formando 60 graus com o solo e base horizontal x",
            caption="Esquema do cabo de 20 m ancorado a 60° em relação ao piso horizontal.",
        ),
        figure_archetype="trigonometria_cosseno_60_mastro",
    )

    # 12 — Lampião 2025 On-line Q08 — combinatoria — facil (Key B)
    add_item(
        12,
        "mandacaru:2025:On-line:Lampião:Q08",
        "combinatoria",
        "facil",
        "etiquetas_alfanumericas_oficina_bicicletas",
        "Contagem de etiquetas com 1 letra de {A, B, C} seguida de 2 dígitos distintos de {1, 2, 3, 4}",
        "3 letras × 4 opções para o 1º dígito × 3 opções para o 2º dígito = 36 etiquetas.",
        "1 letra em {A, B, C} + 2 dígitos distintos em {1, 2, 3, 4}.",
        "Quantidade total de etiquetas distintas.",
        "Combinar escolha independente da letra com arranjo sem repetição dos dois dígitos.",
        "Matrículas alfanuméricas na colônia de pescadores",
        (
            "Para cadastrar jangadas na colônia de pescadores, cada embarcação recebe uma matrícula composta "
            "por $1$ letra escolhida em $\\{A, B, C\\}$ seguida por um par de dígitos diferentes tomados do "
            "conjunto $\\{1, 2, 3, 4\\}$ (como `B42`). Quantas matrículas diferentes podem ser emitidas?"
        ),
        "Multiplique as $3$ escolhas de letra pelas $4$ escolhas do primeiro dígito e pelas $3$ escolhas restantes do segundo dígito.",
        (
            "Pelo princípio multiplicativo: $3 \\times 4 \\times 3 = 36$ etiquetas distintas.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 3 * 4 * 3",
        "36",
        [("A", "$24$"), ("B", "$36$"), ("C", "$48$"), ("D", "$18$"), ("E", "$32$")],
        "B",
    )

    # 13 — Lampião 2025 On-line Q09 — algebra — facil (Key C)
    add_item(
        13,
        "mandacaru:2025:On-line:Lampião:Q09",
        "algebra",
        "facil",
        "soma_logaritmos_exatos_base_2_e_10",
        "Avaliação exata da soma log₂(32) + log₁₀(100) pela definição de logaritmo",
        "2⁵ = 32 => log₂(32) = 5; 10² = 100 => log₁₀(100) = 2 => soma = 7.",
        "Expressão logarítmica log₂(32) + log₁₀(100).",
        "Valor inteiro exato da soma.",
        "Converter cada logaritmo na potência correspondente (2⁵ = 32 e 10² = 100).",
        "Avaliação de logaritmos em bases $2$ e $10$",
        (
            "Um técnico de acústica precisa calcular mentalmente a soma logarítmica $\\log_2(32) + \\log_{10}(100)$ "
            "ao calibrar um medidor de decibéis. Que inteiro exato resulta desse cálculo?"
        ),
        "Pergunte-se: a que expoente elevamos $2$ para obter $32$ ($5$), e a que expoente elevamos $10$ para obter $100$ ($2$)?",
        (
            "Como $2^5 = 32$ e $10^2 = 100$, temos $\\log_2(32) = 5$ e $\\log_{10}(100) = 2$. "
            "Portanto, $5 + 2 = 7$.\n\n**Alternativa correta:** C."
        ),
        "import math\nCORRECT_LABEL = 'C'\nRESULT = round(math.log2(32) + math.log10(100))",
        "7",
        [("A", "$5$"), ("B", "$6$"), ("C", "$7$"), ("D", "$8$"), ("E", "$10$")],
        "C",
    )

    # 14 — Lampião 2025 On-line Q10 — geometria — facil (Key D)
    add_item(
        14,
        "mandacaru:2025:On-line:Lampião:Q10",
        "geometria",
        "facil",
        "volume_cilindro_lata_oleo_castanha",
        "Volume exato em termos de π de uma lata cilíndrica de raio 4 cm e altura 10 cm",
        "V = π · r² · h = π · 4² · 10 = 160π cm³.",
        "Cilindro circular reto com raio da base 4 cm e altura 10 cm.",
        "Volume interno em função de π.",
        "Aplicar πr²h elevando o raio 4 ao quadrado (16) antes de multiplicar por 10.",
        "Volume da lata cilíndrica de óleo de castanha",
        (
            "Uma pequena agroindústria nordestina envasa óleo de castanha em latas cilíndricas retas com "
            "raio interno de $4\\,\\text{cm}$ e altura de $10\\,\\text{cm}$. Exprimindo o resultado em termos "
            "de $\\pi$, determine a capacidade interna de cada lata."
        ),
        "Use a fórmula do volume do cilindro $V = \\pi r^2 h$ substituindo $r = 4$ e $h = 10$.",
        (
            "Calculando o volume: $V = \\pi \\cdot 4^2 \\cdot 10 = 160\\pi\\,\\text{cm}^3$.\n\n"
            "**Alternativa correta:** D."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'D'\nRESULT = str(sp.pi * 4**2 * 10)",
        "160*pi",
        [("A", "$40\\pi\\,\\text{cm}^3$"), ("B", "$80\\pi\\,\\text{cm}^3$"), ("C", "$120\\pi\\,\\text{cm}^3$"), ("D", "$160\\pi\\,\\text{cm}^3$"), ("E", "$200\\pi\\,\\text{cm}^3$")],
        "D",
    )

    # 15 — Lampião 2025 On-line Q11 — combinatoria — medio (Key E)
    add_item(
        15,
        "mandacaru:2025:On-line:Lampião:Q11",
        "combinatoria",
        "medio",
        "anagramas_com_repeticao_palavra_cariri",
        "Contagem de anagramas distintos da palavra CARIRI (6 letras, com dois R e dois I)",
        "6! / (2! · 2!) = 720 / 4 = 180 anagramas.",
        "Palavra CARIRI com 6 letras: C(1), A(1), R(2), I(2).",
        "Quantidade de anagramas distintos.",
        "Dividir 6! por 2! · 2! para descontar as trocas entre letras repetidas.",
        "Anagramas da região do CARIRI",
        (
            "Quantos anagramas distintos (com ou sem sentido na língua portuguesa) podem ser formados "
            "reorganizando as seis letras da palavra **CARIRI**?"
        ),
        "A palavra tem $6$ letras, sendo dois `R` e dois `I`: aplique permutação com repetição $\\dfrac{6!}{2!\\,2!}$.",
        (
            "Como `R` e `I` repetem-se duas vezes cada, o total de anagramas distintos é:\n"
            "$$\\frac{6!}{2! \\cdot 2!} = \\frac{720}{4} = 180.$$\n\n**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.factorial(6) // (math.factorial(2) * math.factorial(2))",
        "180",
        [("A", "$720$"), ("B", "$360$"), ("C", "$120$"), ("D", "$90$"), ("E", "$180$")],
        "E",
    )

    # 16 — Lampião 2025 On-line Q12 — geometria — medio (Key A, SVG)
    add_item(
        16,
        "mandacaru:2025:On-line:Lampião:Q12",
        "geometria",
        "medio",
        "comprimento_arco_pendulo_60_graus",
        "Comprimento do arco circular de 60° descrito pela ponta de um pêndulo de 18 cm em função de π",
        "60° = 1/6 de volta => L = (1/6) · 2π · 18 = 6π cm.",
        "Pêndulo de comprimento R = 18 cm oscilando em arco de 60°.",
        "Comprimento exato do arco em termos de π.",
        "Tomar 1/6 da circunferência inteira 2πR = 36π.",
        "Arco percorrido por um pêndulo de $18\\,\\text{cm}$",
        (
            "O pêndulo de um relógio antigo mede $18\\,\\text{cm}$ e balança descrevendo um arco circular "
            "de ângulo central igual a $60^\\circ$, conforme o desenho. Conservando a constante $\\pi$, quanto "
            "mede o arco percorrido pela ponta do pêndulo em uma oscilação?"
        ),
        "Como $60^\\circ$ equivale a $\\dfrac{1}{6}$ da volta completa ($360^\\circ$), divida o perímetro inteiro $2\\pi \\cdot 18$ por $6$.",
        (
            "O comprimento do arco vale:\n"
            "$$L = \\frac{60^\\circ}{360^\\circ} \\cdot 2\\pi (18) = \\frac{1}{6} \\cdot 36\\pi = 6\\pi\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'A'\nRESULT = str(sp.Rational(60, 360) * 2 * sp.pi * 18)",
        "6*pi",
        [("A", "$6\\pi\\,\\text{cm}$"), ("B", "$3\\pi\\,\\text{cm}$"), ("C", "$9\\pi\\,\\text{cm}$"), ("D", "$12\\pi\\,\\text{cm}$"), ("E", "$18\\pi\\,\\text{cm}$")],
        "A",
        figure=QuestionFigure(
            url=fig_16,
            alt="Pêndulo de 18 cm balançando em setor circular de ângulo central 60 graus",
            caption="Oscilação de 60° de um pêndulo de comprimento R = 18 cm.",
        ),
        figure_archetype="arco_pendulo_60_graus",
    )

    # 17 — Lampião 2025 On-line Q13 — geometria — medio (Key B)
    add_item(
        17,
        "mandacaru:2025:On-line:Lampião:Q13",
        "geometria",
        "medio",
        "area_superficial_total_cubo_5cm",
        "Área superficial total (6 faces quadradas) de uma caixa cúbica de aresta 5 cm",
        "6 × 5² = 6 × 25 = 150 cm².",
        "Cubo fechado com aresta medindo 5 cm.",
        "Área das seis faces externas reunidas.",
        "Multiplicar a área de uma face (25 cm²) por 6 faces (sem confundir com volume 125 cm³).",
        "Revestimento externo de caixa cúbica",
        (
            "Uma loja de artesanato embala perfumes regionais em caixas cúbicas fechadas de $5\\,\\text{cm}$ "
            "de aresta. Desconsiderando dobras, que área de papelão laminado reveste toda a superfície "
            "exterior de uma caixa?"
        ),
        "Cada face é um quadrado de $5 \\times 5 = 25\\,\\text{cm}^2$; multiplique pelas $6$ faces do cubo.",
        (
            "A área total do cubo é $A = 6a^2 = 6 \\times 5^2 = 6 \\times 25 = 150\\,\\text{cm}^2$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 6 * (5**2)",
        "150",
        [("A", "$125\\,\\text{cm}^2$"), ("B", "$150\\,\\text{cm}^2$"), ("C", "$100\\,\\text{cm}^2$"), ("D", "$180\\,\\text{cm}^2$"), ("E", "$60\\,\\text{cm}^2$")],
        "B",
    )

    # 18 — Lampião 2025 On-line Q14 — geometria — medio (Key C)
    add_item(
        18,
        "mandacaru:2025:On-line:Lampião:Q14",
        "geometria",
        "medio",
        "coeficiente_angular_reta_dois_pontos",
        "Coeficiente angular da reta cartesiana que liga P(2, 3) a Q(6, 15)",
        "m = (15 - 3) / (6 - 2) = 12 / 4 = 3.",
        "Dois pontos cartesianos P(2, 3) e Q(6, 15).",
        "Coeficiente angular (declividade) m da reta PQ.",
        "Calcular Δy / Δx mantendo a mesma ordem dos pontos no numerador e denominador.",
        "Inclinação da reta no plano cartesiano",
        (
            "No perfil topográfico representado no plano cartesiano, um trecho retilíneo de subida conecta "
            "os pontos $P(2, 3)$ e $Q(6, 15)$. Quanto vale a declividade (taxa de inclinação $m$) dessa reta?"
        ),
        "Aplique $m = \\dfrac{y_Q - y_P}{x_Q - x_P} = \\dfrac{15 - 3}{6 - 2}$.",
        (
            "Calculando a razão das variações:\n"
            "$$m = \\frac{15 - 3}{6 - 2} = \\frac{12}{4} = 3.$$\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (15 - 3) // (6 - 2)",
        "3",
        [("A", "$2$"), ("B", "$4$"), ("C", "$3$"), ("D", "$\\dfrac{1}{3}$"), ("E", "$6$")],
        "C",
    )

    # 19 — Lampião 2025 On-line Q15 — geometria — medio (Key D)
    add_item(
        19,
        "mandacaru:2025:On-line:Lampião:Q15",
        "geometria",
        "medio",
        "escala_cubica_volume_esfera_dobro_raio",
        "Fator multiplicativo do volume de uma esfera quando seu raio é dobrado (2³ = 8)",
        "V = (4/3)πR³ => dobrando R para 2R, V' = (4/3)π(2R)³ = 8V.",
        "Esfera inflável cujo raio aumenta para o dobro do raio inicial.",
        "Por qual fator o volume interno da esfera é multiplicado.",
        "Aplicar razão cúbica (2³ = 8), evitando confundir com escala linear (2) ou quadrática (4).",
        "Escala volumétrica ao dobrar o raio da esfera",
        (
            "Uma bola esférica inflável de praia recebeu mais ar até que seu raio atingisse exatamente o "
            "**dobro** do raio inicial. Por qual fator o volume de ar no interior da bola foi multiplicado?"
        ),
        "Como o volume da esfera depende do **cubo** do raio ($V = \\dfrac{4}{3}\\pi R^3$), elevar o fator $2$ ao cubo dá $2^3$.",
        (
            "Substituindo $R$ por $2R$ na fórmula do volume: "
            "$V' = \\dfrac{4}{3}\\pi (2R)^3 = 8 \\cdot \\dfrac{4}{3}\\pi R^3 = 8V$. O volume fica multiplicado por **$8$**.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 2**3",
        "8",
        [("A", "$2$"), ("B", "$4$"), ("C", "$6$"), ("D", "$8$"), ("E", "$16$")],
        "D",
    )

    # 20 — Lampião 2025 On-line Q16 — algebra — dificil (Key E)
    add_item(
        20,
        "mandacaru:2025:On-line:Lampião:Q16",
        "algebra",
        "dificil",
        "soma_pg_infinita_razao_um_terco",
        "Soma da progressão geométrica infinita 12 + 4 + 4/3 + ... de razão q = 1/3",
        "S_∞ = a₁ / (1 - q) = 12 / (1 - 1/3) = 12 / (2/3) = 18.",
        "PG infinita com a₁ = 12 e razão q = 1/3.",
        "Limite exato da soma dos infinitos termos.",
        "Aplicar S_∞ = a₁ / (1 - q) para |q| < 1.",
        "Soma de uma progressão geométrica infinita",
        (
            "Considere a soma infinita $S = 12 + 4 + \\dfrac{4}{3} + \\dfrac{4}{9} + \\cdots$, na qual cada "
            "parcela a partir da segunda equivale exatamente a $\\dfrac{1}{3}$ da parcela anterior. "
            "Para qual valor exato converge essa soma infinita?"
        ),
        "Como a razão $q = \\dfrac{1}{3}$ satisfaz $|q| \\lt 1$, use $S = \\dfrac{a_1}{1 - q} = \\dfrac{12}{1 - 1/3}$.",
        (
            "Aplicando a fórmula da soma da PG infinita:\n"
            "$$S = \\frac{12}{1 - \\frac{1}{3}} = \\frac{12}{\\frac{2}{3}} = 12 \\times \\frac{3}{2} = 18.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'E'\nRESULT = int(Fraction(12, 1) / (1 - Fraction(1, 3)))",
        "18",
        [("A", "$16$"), ("B", "$17$"), ("C", "$20$"), ("D", "$24$"), ("E", "$18$")],
        "E",
    )

    # 21 — Lampião 2025 On-line Q17 — geometria — dificil (Key A, SVG)
    add_item(
        21,
        "mandacaru:2025:On-line:Lampião:Q17",
        "geometria",
        "dificil",
        "area_pista_circular_chafariz_7_e_4",
        "Área de uma pista circular concêntrica (R = 7 m) ao redor de um chafariz circular central (r = 4 m)",
        "A = π(R² - r²) = π(49 - 16) = 33π m².",
        "Anel circular com raio externo R = 7 m e chafariz central de raio r = 4 m.",
        "Área da pista em função de π.",
        "Subtrair os quadrados dos raios (7² - 4² = 33), evitando o erro (7 - 4)² = 9.",
        "Pista circular ao redor do chafariz",
        (
            "Uma praça moderna possui um chafariz circular central de raio $r = 4\\,\\text{m}$ cercado por "
            "uma pista circular concêntrica de raio externo $R = 7\\,\\text{m}$, ilustrada no diagrama. "
            "Expresso em termos de $\\pi$, qual área pertence exclusivamente à pista?"
        ),
        "Calcule a diferença entre a área do disco maior ($\\pi \\cdot 7^2$) e a do chafariz ($\\pi \\cdot 4^2$) — cuidado para não fazer $(7 - 4)^2$.",
        (
            "Subtraindo as áreas dos discos: $A = \\pi(7^2 - 4^2) = \\pi(49 - 16) = 33\\pi\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** A."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'A'\nRESULT = str(sp.pi * (7**2 - 4**2))",
        "33*pi",
        [("A", "$33\\pi\\,\\text{m}^2$"), ("B", "$9\\pi\\,\\text{m}^2$"), ("C", "$22\\pi\\,\\text{m}^2$"), ("D", "$36\\pi\\,\\text{m}^2$"), ("E", "$45\\pi\\,\\text{m}^2$")],
        "A",
        figure=QuestionFigure(
            url=fig_21,
            alt="Pista circular concêntrica de raio externo 7 m ao redor de chafariz de raio 4 m",
            caption="Pista circular (R = 7 m) envolvendo o chafariz central (r = 4 m).",
        ),
        figure_archetype="pista_circular_chafariz",
    )

    # 22 — Lampião 2025 On-line Q18 — geometria — dificil (Key B)
    add_item(
        22,
        "mandacaru:2025:On-line:Lampião:Q18",
        "geometria",
        "dificil",
        "volume_copinho_conico_raio_3_altura_8",
        "Volume exato em termos de π de um copo descartável cônico de raio 3 cm e altura 8 cm",
        "V = (1/3) · π · 3² · 8 = (1/3) · 72π = 24π cm³.",
        "Cone circular reto com raio da boca 3 cm e altura 8 cm.",
        "Capacidade volumétrica em função de π.",
        "Incluir o fator 1/3 do volume do cone (evitando o volume do cilindro 72π).",
        "Capacidade do copo cônico no bebedouro",
        (
            "Os copinhos de papel de um bebedouro escolar são cones circulares retos de raio $3\\,\\text{cm}$ "
            "na abertura e altura $8\\,\\text{cm}$. Exprimindo a resposta com $\\pi$ indicado, qual volume "
            "cabe em um copinho cheio até a borda?"
        ),
        "Aplique a fórmula do volume do cone $V = \\dfrac{1}{3}\\pi r^2 h$ com $r = 3$ e $h = 8$.",
        (
            "Substituindo $r = 3$ e $h = 8$: $V = \\dfrac{1}{3}\\pi \\cdot 3^2 \\cdot 8 = 3 \\cdot 8\\pi = 24\\pi\\,\\text{cm}^3$.\n\n"
            "**Alternativa correta:** B."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'B'\nRESULT = str(sp.Rational(1, 3) * sp.pi * 3**2 * 8)",
        "24*pi",
        [("A", "$18\\pi\\,\\text{cm}^3$"), ("B", "$24\\pi\\,\\text{cm}^3$"), ("C", "$36\\pi\\,\\text{cm}^3$"), ("D", "$72\\pi\\,\\text{cm}^3$"), ("E", "$12\\pi\\,\\text{cm}^3$")],
        "B",
    )

    # 23 — Lampião 2025 On-line Q19 — logica — dificil (Key C)
    add_item(
        23,
        "mandacaru:2025:On-line:Lampião:Q19",
        "logica",
        "dificil",
        "diagrama_venn_apenas_forro_pesquisa_musical",
        "Estudantes que apreciam exclusivamente forró em pesquisa com 60 jovens (35 forró, 30 MPB, 10 nenhum)",
        "União = 60 - 10 = 50; interseção = 35 + 30 - 50 = 15; somente forró = 35 - 15 = 20 jovens.",
        "60 jovens: 35 gostam de forró, 30 gostam de MPB e 10 não gostam de nenhum dos dois.",
        "Quantidade que gosta exclusivamente de forró (e não de MPB).",
        "Achar a interseção (15) e subtraí-la do total de forró (35), ou diretamente fazer 50 - 30 = 20.",
        "Preferências musicais no grêmio estudantil",
        (
            "Em uma enquete com $60$ jovens de uma escola em João Pessoa, $35$ disseram gostar de forró, "
            "$30$ disseram gostar de MPB e $10$ não gostam de nenhum desses dois estilos. Quantos desses "
            "jovens gostam **exclusivamente de forró**?"
        ),
        "Os que gostam de pelo menos um estilo são $60 - 10 = 50$; quem gosta exclusivamente de forró corresponde aos $50$ menos os $30$ que gostam de MPB.",
        (
            "O total na união dos dois grupos é $60 - 10 = 50$. A interseção (gostam dos dois) tem "
            "$35 + 30 - 50 = 15$ jovens. Logo, gostam **apenas de forró** $35 - 15 = 20$ jovens.\n\n"
            "**Alternativa correta:** C."
        ),
        "uniao = 60 - 10\ninter = 35 + 30 - uniao\nCORRECT_LABEL = 'C'\nRESULT = 35 - inter",
        "20",
        [("A", "$15$"), ("B", "$25$"), ("C", "$20$"), ("D", "$30$"), ("E", "$10$")],
        "C",
    )

    # 24 — Lampião 2025 On-line Q20 — logica — dificil (Key D)
    add_item(
        24,
        "mandacaru:2025:On-line:Lampião:Q20",
        "logica",
        "dificil",
        "sinais_luminosos_cinco_lampadas_binarias",
        "Quantidade de sinais luminosos distintos emitidos por 5 lâmpadas (acesa/apagada) com ao menos uma acesa",
        "2⁵ - 1 = 32 - 1 = 31 sinais distintos.",
        "Painel de 5 lâmpadas independentes (cada uma acesa ou apagada), exigindo pelo menos 1 acesa.",
        "Total de configurações luminosas válidas.",
        "Descontar 1 (configuração todas apagadas) do total binário 2⁵ = 32.",
        "Sinais luminosos no painel de cinco lâmpadas",
        (
            "Um farol didático possui um painel alinhado com $5$ lâmpadas independentes, onde cada lâmpada "
            "alterna entre os estados ligada ou desligada. Excluindo a configuração em que todas ficam desligadas, "
            "quantos sinais luminosos diferentes esse painel pode exibir?"
        ),
        "Cada uma das $5$ lâmpadas tem $2$ estados ($2^5 = 32$ combinações no total); subtraia $1$ correspondente ao painel totalmente apagado.",
        (
            "Há $2^5 = 32$ estados possíveis no painel. Retirando o único estado totalmente apagado, "
            "restam $32 - 1 = 31$ sinais luminosos.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 2**5 - 1",
        "31",
        [("A", "$25$"), ("B", "$30$"), ("C", "$32$"), ("D", "$31$"), ("E", "$15$")],
        "D",
    )

    # 25 — Luiz Gonzaga 2025 On-line Q01 — algebra — facil (Key E)
    add_item(
        25,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q01",
        "algebra",
        "facil",
        "simplificacao_fracao_oficina_xadrez_24_36",
        "Simplificação à forma irredutível da fração 24/36 representando participantes da oficina de xadrez",
        "mdc(24, 36) = 12 => 24/36 = 2/3.",
        "24 estudantes participantes em uma turma de 36 estudantes.",
        "Fração irredutível correspondente.",
        "Dividir numerador e denominador por 12 (ou sucessivamente por 2, 2 e 3).",
        "Fração simplificada da turma no xadrez",
        (
            "De uma turma de $36$ estudantes do $6^\\circ$ ano, exatamente $24$ inscreveram-se na oficina "
            "vespertina de xadrez. Qual fração irredutível representa a parcela da turma inscrita nessa oficina?"
        ),
        "Monte $\\dfrac{24}{36}$ e divida o numerador e o denominador pelo seu maior divisor comum ($12$).",
        (
            "Dividindo numerador e denominador de $\\dfrac{24}{36}$ por $12$, obtemos $\\dfrac{2}{3}$.\n\n"
            "**Alternativa correta:** E."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'E'\nRESULT = Fraction(24, 36)",
        "2/3",
        [("A", "$\\dfrac{1}{2}$"), ("B", "$\\dfrac{3}{4}$"), ("C", "$\\dfrac{4}{5}$"), ("D", "$\\dfrac{3}{5}$"), ("E", "$\\dfrac{2}{3}$")],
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
