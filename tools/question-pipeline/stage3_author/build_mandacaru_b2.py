"""Gera o lote mandacaru_b2 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b2"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_rampa_mirante() -> str:
    """Ilustração contextualizada: rampa de 14 m inclinada a 30° até o mirante de Pipa."""
    svg = EditorialSvg(
        380,
        230,
        aria_label="Rampa inclinada de 14 metros formando ângulo de 30 graus com o solo horizontal, com altura vertical desconhecida h no lado direito",
        bg=T["bg"],
    )
    # Triângulo retângulo 30-60-90: base horizontal 220 px, altura 127 px
    pA = (62.0, 184.0)
    pB = (282.0, 184.0)
    pC = (282.0, 57.0)

    svg.polygon([pA, pB, pC], fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.3)
    svg.line(pA[0], pA[1], pC[0], pC[1], stroke=T["terracotta"], stroke_width=3.2)

    # Ângulo reto em B
    ra = 13.0
    svg.line(pB[0] - ra, pB[1], pB[0] - ra, pB[1] - ra, stroke=T["ink"], stroke_width=1.4)
    svg.line(pB[0], pB[1] - ra, pB[0] - ra, pB[1] - ra, stroke=T["ink"], stroke_width=1.4)

    # Arco de 30° em A
    r_arc = 36.0
    ax1, ay1 = pA[0] + r_arc, pA[1]
    ax2 = pA[0] + r_arc * math.cos(math.radians(30))
    ay2 = pA[1] - r_arc * math.sin(math.radians(30))
    svg.path(f"M {ax1:.1f} {ay1:.1f} A {r_arc:.1f} {r_arc:.1f} 0 0 0 {ax2:.1f} {ay2:.1f}", fill="none", stroke=T["terracotta"], stroke_width=2.0)

    svg.text(pA[0] + 54, pA[1] - 10, "30°", size=13, weight=700, fill=T["terracotta"])
    svg.text((pA[0] + pC[0]) / 2 - 14, (pA[1] + pC[1]) / 2 - 14, "rampa = 14 m", size=13, weight=700, fill=T["terracotta"], anchor="end")
    svg.text(pB[0] + 14, (pB[1] + pC[1]) / 2 + 4, "h = ?", size=14, weight=700, fill=T["crimson"])
    svg.text((pA[0] + pB[0]) / 2, pA[1] + 24, "solo horizontal", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b2-03-rampa-mirante.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_pilar_viaduto() -> str:
    """Ilustração contextualizada: aclive reto de 10 m horizontais com pilar de 3 m a 2 m do início e altura H no topo."""
    svg = EditorialSvg(
        400,
        240,
        aria_label="Aclive reto de viaduto com 10 metros de extensão horizontal, pilar intermediário de 3 metros a 2 metros do início e altura máxima H na extremidade direita",
        bg=T["bg"],
    )
    x0, y0 = 56.0, 188.0
    # 10 m = 260 px (26 px/m), H = 15 m -> 140 px; a 2 m (52 px) altura = 28 px
    x_pilar = x0 + 52.0
    y_pilar = y0 - 28.0
    x_fim = x0 + 260.0
    y_fim = y0 - 140.0

    svg.polygon([(x0, y0), (x_fim, y0), (x_fim, y_fim)], fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.2)
    svg.line(x0, y0, x_fim, y_fim, stroke=T["terracotta"], stroke_width=3.2)
    svg.line(x_pilar, y0, x_pilar, y_pilar, stroke=T["cactus"], stroke_width=3.0)

    # Símbolos de ângulo reto
    ra = 10.0
    svg.line(x_fim - ra, y0, x_fim - ra, y0 - ra, stroke=T["ink"], stroke_width=1.4)
    svg.line(x_fim, y0 - ra, x_fim - ra, y0 - ra, stroke=T["ink"], stroke_width=1.4)

    svg.text((x0 + x_pilar) / 2, y0 + 20, "2 m", size=12, weight=700, fill=T["cactus"], anchor="middle")
    svg.text(x_pilar + 8, (y0 + y_pilar) / 2 + 4, "3 m", size=12, weight=700, fill=T["cactus"])
    svg.text(x_fim + 12, (y0 + y_fim) / 2 + 4, "H = ?", size=14, weight=700, fill=T["crimson"])
    svg.text((x0 + x_fim) / 2, y0 + 40, "extensão horizontal total = 10 m", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b2-05-aclive-viaduto.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_quadra_calcada() -> str:
    """Ilustração contextualizada: quadra 12 m x 8 m cercada por calçada de 2 m de largura."""
    svg = EditorialSvg(
        380,
        260,
        aria_label="Quadra retangular de 12 metros por 8 metros cercada externamente por uma calçada de largura uniforme de 2 metros em toda a volta",
        bg=T["bg"],
    )
    # Externo: 16 m x 12 m -> escala 14 px/m => 224 x 168 px em (78, 44)
    x0, y0, s = 78.0, 44.0, 14.0
    svg.rect(x0, y0, 16 * s, 12 * s, rx=6, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.2)
    svg.rect(x0 + 2 * s, y0 + 2 * s, 12 * s, 8 * s, fill=T["cactus_soft"], stroke=T["ink"], stroke_width=2.0)

    # Cotas internas
    svg.text(x0 + 8 * s, y0 + 6 * s - 4, "Quadra", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + 8 * s, y0 + 6 * s + 16, "12 m × 8 m", size=12, weight=700, fill=T["cactus"], anchor="middle")

    # Largura da calçada (2 m)
    svg.text(x0 + 8 * s, y0 + s + 4, "2 m", size=11, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text(x0 + s, y0 + 6 * s + 4, "2 m", size=11, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text(x0 + 8 * s, y0 + 12 * s + 24, "Calçada uniforme de 2 m em toda a volta", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b2-13-quadra-calcada.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_fachada_isosceles() -> str:
    """Ilustração contextualizada: telhado triangular isósceles com base 10 m e lados iguais x."""
    svg = EditorialSvg(
        340,
        240,
        aria_label="Fachada triangular isósceles de telhado com base horizontal de 10 metros e dois lados inclinados congruentes medindo x",
        bg=T["bg"],
    )
    pA, pB, pC = (70.0, 184.0), (270.0, 184.0), (170.0, 56.0)
    svg.polygon([pA, pB, pC], fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.6)

    # Marcas de congruência nos lados AC e BC
    for mx, my in [((pA[0] + pC[0]) / 2, (pA[1] + pC[1]) / 2), ((pB[0] + pC[0]) / 2, (pB[1] + pC[1]) / 2)]:
        svg.circle(mx, my, 3.6, fill=T["crimson"], stroke="none")

    svg.text((pA[0] + pC[0]) / 2 - 16, (pA[1] + pC[1]) / 2 - 4, "x", size=15, weight=700, fill=T["crimson"], anchor="end")
    svg.text((pB[0] + pC[0]) / 2 + 16, (pB[1] + pC[1]) / 2 - 4, "x", size=15, weight=700, fill=T["crimson"])
    svg.text(170.0, 208.0, "base = 10 m (perímetro = 26 m)", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b2-21-telhado-isosceles.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_03 = build_svg_rampa_mirante()
    fig_05 = build_svg_pilar_viaduto()
    fig_13 = build_svg_quadra_calcada()
    fig_21 = build_svg_fachada_isosceles()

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

    # 01 — Lampião Q07 — logica — facil (Key A)
    add_item(
        1,
        "mandacaru:2026:On-line:Lampião:Q07",
        "logica",
        "facil",
        "calendario_festival_garanhuns_mod7",
        "Determinação do dia da semana de 27 de julho sabendo que 5 de julho cai em um sábado",
        "27 - 5 = 22 dias = 3 semanas + 1 dia => sábado + 1 dia = domingo.",
        "5 de julho é sábado; data alvo: 27 de julho do mesmo ano.",
        "Dia da semana correspondente a 27 de julho.",
        "Reduzir o intervalo de 22 dias módulo 7.",
        "Agenda do Festival de Inverno de Garanhuns",
        (
            "A abertura do Festival de Inverno de Garanhuns ocorreu em um sábado, dia $5$ de julho. "
            "Como o concerto de encerramento está agendado para $22$ dias depois (dia $27$ de julho), "
            "qual dia da semana coincidirá com o encerramento?"
        ),
        "Calcule quantos dias se passam de $5$ até $27$ ($22$ dias) e encontre o resto de $22$ na divisão por $7$.",
        (
            "Entre os dias $5$ e $27$ transcorrem $27 - 5 = 22$ dias. Como $22 = 3 \\times 7 + 1$, passam-se "
            "$3$ semanas inteiras mais $1$ dia, avançando de sábado para **domingo**.\n\n**Alternativa correta:** A."
        ),
        "dias = ['sábado', 'domingo', 'segunda', 'terça', 'quarta', 'quinta', 'sexta']\nCORRECT_LABEL = 'A'\nRESULT = dias[(27 - 5) % 7]",
        "domingo",
        [("A", "Domingo"), ("B", "Sábado"), ("C", "Segunda-feira"), ("D", "Sexta-feira"), ("E", "Terça-feira")],
        "A",
    )

    # 02 — Lampião Q08 — probabilidade-estatistica — facil (Key B)
    add_item(
        2,
        "mandacaru:2026:On-line:Lampião:Q08",
        "probabilidade-estatistica",
        "facil",
        "sorteio_brindes_feira_artesanato",
        "Probabilidade percentual de sortear um marcador de cordel em uma cesta com 5 pulseiras, 4 chaveiros e 6 marcadores",
        "Total = 5 + 4 + 6 = 15 itens => P = 6/15 = 2/5 = 40%.",
        "Cesta com 5 pulseiras de renda, 4 chaveiros de couro e 6 marcadores de cordel.",
        "Probabilidade percentual de retirar um marcador de cordel ao acaso.",
        "Converter fração simplificada 2/5 em porcentagem.",
        "Sorteio de lembranças culturais",
        (
            "Uma cesta cultural reúne $5$ pulseiras de renda, $4$ chaveiros de couro e $6$ marcadores de livro "
            "em cordel, embalados em envelopes idênticos. Ao escolher um envelope sem olhar, qual porcentagem "
            "representa a probabilidade de retirar um marcador em cordel?"
        ),
        "Some todos os brindes ($5 + 4 + 6 = 15$) e divida a quantidade de marcadores ($6$) pelo total.",
        (
            "Há $5 + 4 + 6 = 15$ envelopes no total. A probabilidade de retirar um marcador é "
            "$\\dfrac{6}{15} = \\dfrac{2}{5} = 40\\%$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (6 * 100) // (5 + 4 + 6)",
        "40",
        [("A", "$30\\%$"), ("B", "$40\\%$"), ("C", "$45\\%$"), ("D", "$35\\%$"), ("E", "$50\\%$")],
        "B",
    )

    # 03 — Lampião Q09 — geometria — facil (Key C, SVG)
    add_item(
        3,
        "mandacaru:2026:On-line:Lampião:Q09",
        "geometria",
        "facil",
        "rampa_mirante_seno_30_graus",
        "Altura vertical vencida por uma rampa de 14 m inclinada a 30° em relação ao piso horizontal",
        "sen 30° = h / 14 => 1/2 = h / 14 => h = 7 m.",
        "Rampa reta de 14 m com inclinação de 30° em relação ao solo plano.",
        "Desnível vertical h alcançado no topo.",
        "Aplicar sen 30° = 1/2 diretamente em contexto de acessibilidade.",
        "Rampa de acesso ao mirante de Pipa",
        (
            "Uma passarela acessível construída rumo ao mirante da Praia de Pipa tem $14\\,\\text{m}$ de "
            "extensão inclinada e forma um ângulo constante de $30^\\circ$ com o piso horizontal, conforme o "
            "esquema. Qual altura vertical $h$ a passarela alcança em seu ponto mais alto?"
        ),
        "No triângulo retângulo formado pela rampa, use $\\operatorname{sen} 30^\\circ = \\dfrac{h}{14} = \\dfrac{1}{2}$.",
        (
            "Como $\\operatorname{sen} 30^\\circ = \\dfrac{1}{2}$, temos:\n"
            "$$\\frac{h}{14} = \\frac{1}{2} \\implies h = 7\\,\\text{m}.$$\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 14 // 2",
        "7",
        [("A", "$5\\,\\text{m}$"), ("B", "$6\\,\\text{m}$"), ("C", "$7\\,\\text{m}$"), ("D", "$7\\sqrt{2}\\,\\text{m}$"), ("E", "$7\\sqrt{3}\\,\\text{m}$")],
        "C",
        figure=QuestionFigure(
            url=fig_03,
            alt="Rampa inclinada de 14 m formando 30 graus com o solo horizontal e altura vertical h desconhecida",
            caption="Perfil da passarela inclinada de 14 m com ângulo de 30° em relação ao solo.",
        ),
        figure_archetype="trigonometria_rampa_30_graus",
    )

    # 04 — Lampião Q10 — geometria — facil (Key D)
    add_item(
        4,
        "mandacaru:2026:On-line:Lampião:Q10",
        "geometria",
        "facil",
        "area_canteiro_circular_diametro_14",
        "Área de uma rotatória ajardinada circular com 14 m de diâmetro expressa em função de π",
        "Diâmetro 14 m => raio R = 7 m => área = π·7² = 49π m².",
        "Jardim circular cujo diâmetro mede 14 m.",
        "Superfície do jardim em função de π.",
        "Dividir o diâmetro por 2 antes de aplicar πR² (evitando o distrator 196π).",
        "Jardim circular na orla de Petrolina",
        (
            "Na revitalização da orla de Petrolina, a prefeitura projetou uma rotatória ajardinada perfeitamente "
            "circular com $14\\,\\text{m}$ de diâmetro. Mantendo $\\pi$ indicado, qual é a medida da superfície "
            "dessa rotatória?"
        ),
        "Atenção: $14\\,\\text{m}$ é o **diâmetro**; divida por $2$ para obter o raio $R = 7\\,\\text{m}$ e depois aplique $\\pi R^2$.",
        (
            "O raio vale $R = \\dfrac{14}{2} = 7\\,\\text{m}$. Logo, a área do círculo é "
            "$\\pi \\cdot 7^2 = 49\\pi\\,\\text{m}^2$.\n\n**Alternativa correta:** D."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'D'\nRESULT = str(sp.pi * (14 // 2)**2)",
        "49*pi",
        [("A", "$14\\pi\\,\\text{m}^2$"), ("B", "$28\\pi\\,\\text{m}^2$"), ("C", "$196\\pi\\,\\text{m}^2$"), ("D", "$49\\pi\\,\\text{m}^2$"), ("E", "$98\\pi\\,\\text{m}^2$")],
        "D",
    )

    # 05 — Lampião Q11 — geometria — medio (Key E, SVG)
    add_item(
        5,
        "mandacaru:2026:On-line:Lampião:Q11",
        "geometria",
        "medio",
        "semelhanca_triangulos_aclive_viaduto",
        "Determinação da altura máxima H de um viaduto em aclive de 10 m horizontais sabendo que um pilar a 2 m do início mede 3 m",
        "H / 10 = 3 / 2 => H = 15 m.",
        "Aclive reto de 10 m de projeção horizontal; pilar vertical de 3 m instalado a 2 m do início.",
        "Altura vertical máxima H na extremidade direita.",
        "Aplicar semelhança de triângulos retângulos aninhados.",
        "Altura máxima no aclive de um viaduto",
        (
            "Uma ponte de acesso sobre um riacho no sertão sobe em aclive retilíneo por $10\\,\\text{m}$ "
            "horizontais até atingir sua elevação máxima $H$. A exatamente $2\\,\\text{m}$ do início, "
            "um pilar vertical de apoio ergue-se $3\\,\\text{m}$ acima do solo, segundo o desenho. Qual é o valor de $H$?"
        ),
        "O triângulo pequeno ($2\\,\\text{m}$ por $3\\,\\text{m}$) é semelhante ao triângulo completo ($10\\,\\text{m}$ por $H$): monte $\\dfrac{H}{10} = \\dfrac{3}{2}$.",
        (
            "Pela semelhança entre os dois triângulos retângulos:\n"
            "$$\\frac{H}{10} = \\frac{3}{2} \\implies H = \\frac{30}{2} = 15\\,\\text{m}.$$\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (3 * 10) // 2",
        "15",
        [("A", "$12\\,\\text{m}$"), ("B", "$14\\,\\text{m}$"), ("C", "$18\\,\\text{m}$"), ("D", "$20\\,\\text{m}$"), ("E", "$15\\,\\text{m}$")],
        "E",
        figure=QuestionFigure(
            url=fig_05,
            alt="Aclive reto de viaduto com 10 m de base horizontal, pilar de 3 m a 2 m do início e altura máxima H",
            caption="Perfil triangular do aclive de 10 m com pilar intermediário de 3 m.",
        ),
        figure_archetype="semelhanca_triangulos_aclive_pilar",
    )

    # 06 — Lampião Q12 — algebra — medio (Key A)
    add_item(
        6,
        "mandacaru:2026:On-line:Lampião:Q12",
        "algebra",
        "medio",
        "tempo_total_viagem_fortaleza_sobral",
        "Cálculo do tempo total de ida e volta em um trajeto de 240 km percorrido a 80 km/h na ida e 60 km/h na volta",
        "t_ida = 240 / 80 = 3 h; t_volta = 240 / 60 = 4 h => t_total = 7 h.",
        "Distância de 240 km entre duas cidades; ida a 80 km/h e retorno a 60 km/h.",
        "Duração somada dos dois deslocamentos (sem paradas).",
        "Calcular cada trecho separadamente via t = d/v.",
        "Tempo de viagem entre Fortaleza e Sobral",
        (
            "Um ônibus rodoviário percorre os $240\\,\\text{km}$ entre Fortaleza e Sobral mantendo velocidade "
            "média de $80\\,\\text{km/h}$ na ida e, devido à chuva, de $60\\,\\text{km/h}$ na volta. Descontando "
            "paradas, quantas horas o ônibus passa rodando ao somar ida e volta?"
        ),
        "Calcule separadamente o tempo da ida ($240 \\div 80$) e o tempo da volta ($240 \\div 60$), depois some os dois.",
        (
            "Na ida, o ônibus gasta $\\dfrac{240}{80} = 3$ horas; na volta, gasta $\\dfrac{240}{60} = 4$ horas. "
            "Ao todo, são $3 + 4 = 7$ horas de viagem.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 240 // 80 + 240 // 60",
        "7",
        [("A", "$7$ horas"), ("B", "$6$ horas"), ("C", "$6{,}5$ horas"), ("D", "$8$ horas"), ("E", "$7{,}5$ horas")],
        "A",
    )

    # 07 — Lampião Q13 — geometria — medio (Key B)
    add_item(
        7,
        "mandacaru:2026:On-line:Lampião:Q13",
        "geometria",
        "medio",
        "capacidade_cisterna_retangular_litros",
        "Volume em litros de uma cisterna retangular com base 2,5 m × 2 m e profundidade de 1,6 m",
        "V = 2,5 · 2 · 1,6 = 8 m³ = 8.000 litros.",
        "Cisterna prismática retangular medindo 2,5 m por 2 m de base e 1,6 m de altura.",
        "Capacidade máxima em litros (sabendo que 1 m³ = 1.000 L).",
        "Multiplicar as três dimensões e converter metros cúbicos em litros.",
        "Capacidade da cisterna comunitária",
        (
            "Uma associação rural construiu uma cisterna em formato de prisma retangular medindo internamente "
            "$2{,}5\\,\\text{m}$ por $2\\,\\text{m}$ no fundo e $1{,}6\\,\\text{m}$ de profundidade. Lembrando que "
            "$1\\,\\text{m}^3$ equivale a $1\\,000$ litros, qual é a capacidade máxima dessa cisterna?"
        ),
        "Multiplique $2{,}5 \\times 2 \\times 1{,}6$ para obter o volume em metros cúbicos e multiplique por $1\\,000$.",
        (
            "O volume interno vale $2{,}5 \\times 2 \\times 1{,}6 = 5 \\times 1{,}6 = 8\\,\\text{m}^3$, o que "
            "corresponde a $8 \\times 1\\,000 = 8\\,000$ litros.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = round(2.5 * 2 * 1.6 * 1000)",
        "8000",
        [("A", "$6\\,400\\,\\text{L}$"), ("B", "$8\\,000\\,\\text{L}$"), ("C", "$7\\,500\\,\\text{L}$"), ("D", "$9\\,600\\,\\text{L}$"), ("E", "$800\\,\\text{L}$")],
        "B",
    )

    # 08 — Lampião Q14 — logica — medio (Key C)
    add_item(
        8,
        "mandacaru:2026:On-line:Lampião:Q14",
        "logica",
        "medio",
        "conjuntos_oficina_percussao_violao",
        "Interseção de dois conjuntos em oficina musical com 40 alunos (24 percussão, 18 violão, 6 nenhum)",
        "União = 40 - 6 = 34; interseção = 24 + 18 - 34 = 8 alunos.",
        "40 estudantes: 24 tocam percussão, 18 tocam violão e 6 não participam de nenhuma das duas oficinas.",
        "Número de estudantes que praticam ambos os instrumentos.",
        "Aplicar |A ∩ B| = |A| + |B| - |A ∪ B| descontando os 6 de fora.",
        "Oficinas de percussão e violão em Salvador",
        (
            "Em uma pesquisa com $40$ estudantes de uma escola em Salvador, $24$ afirmaram tocar percussão, "
            "$18$ afirmaram tocar violão e $6$ não tocam nenhum desses dois instrumentos. Quantos estudantes "
            "tocam simultaneamente percussão e violão?"
        ),
        "Desconte os $6$ que não tocam nenhum instrumento ($40 - 6 = 34$); compare com a soma $24 + 18 = 42$ para achar o excesso contado duas vezes.",
        (
            "Pelo menos um dos instrumentos é tocado por $40 - 6 = 34$ estudantes. Como $24 + 18 = 42$, "
            "a interseção (quem toca os dois) contém $42 - 34 = 8$ estudantes.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 24 + 18 - (40 - 6)",
        "8",
        [("A", "$4$"), ("B", "$6$"), ("C", "$8$"), ("D", "$10$"), ("E", "$12$")],
        "C",
    )

    # 09 — Lampião Q15 — logica — medio (Key D)
    add_item(
        9,
        "mandacaru:2026:On-line:Lampião:Q15",
        "logica",
        "medio",
        "relogio_atrasado_rodoviaria",
        "Horário indicado às 15h30 reais por um relógio acertado às 08h00 que atrasa 4 minutos por hora real",
        "Intervalo real = 7,5 horas => atraso acumulado = 7,5 · 4 = 30 min => relógio marca 15h00.",
        "Relógio sincronizado às 08h00 atrasando 4 minutos a cada hora real; instante real: 15h30.",
        "Horário exibido pelo relógio atrasado.",
        "Calcular proporcionalmente o atraso em meia hora adicional (2 min) além das 7 horas inteiras (28 min).",
        "Relógio atrasado na rodoviária",
        (
            "O relógio antigo de uma rodoviária atrasa exatamente $4$ minutos a cada hora real decorrida. "
            "Ele foi acertado perfeitamente às $08\\text{h}00$ da manhã. Quando o relógio oficial marcar "
            "$15\\text{h}30$ do mesmo dia, que horas o relógio antigo estará indicando?"
        ),
        "Das $08\\text{h}00$ às $15\\text{h}30$ passam-se $7$ horas e meia; multiplique $7{,}5 \\times 4$ minutos para achar o atraso total.",
        (
            "O tempo real decorrido é de $7{,}5$ horas. O atraso acumulado vale $7{,}5 \\times 4 = 30$ minutos. "
            "Subtraindo $30$ minutos de $15\\text{h}30$, o relógio antigo marca **$15\\text{h}00$**.\n\n"
            "**Alternativa correta:** D."
        ),
        "atraso = int(7.5 * 4)\nreal_m = 15 * 60 + 30\nshow_m = real_m - atraso\nCORRECT_LABEL = 'D'\nRESULT = f'{show_m//60}h{show_m%60:02d}'",
        "15h00",
        [("A", "$14\\text{h}56$"), ("B", "$15\\text{h}02$"), ("C", "$14\\text{h}50$"), ("D", "$15\\text{h}00$"), ("E", "$15\\text{h}06$")],
        "D",
    )

    # 10 — Lampião Q16 — combinatoria — dificil (Key E)
    add_item(
        10,
        "mandacaru:2026:On-line:Lampião:Q16",
        "combinatoria",
        "dificil",
        "anagramas_palavra_frevo_comecando_vogal",
        "Contagem de anagramas da palavra FREVO que iniciam obrigatoriamente por uma vogal (E ou O)",
        "2 escolhas para a 1ª letra (E ou O) × 4! = 24 permutações das 4 letras restantes => 2 × 24 = 48.",
        "Letras distintas F, R, E, V, O; restrição de primeira posição ser vogal.",
        "Número de anagramas válidos.",
        "Fixar primeiro a posição restrita (2 opções) antes de permutar as 4 letras livres.",
        "Anagramas da palavra FREVO",
        (
            "Um bloco carnavalesco cria senhas de $5$ caracteres reorganizando sem repetições os cinco sinais da palavra "
            "**FREVO**. Quantas senhas distintas começam obrigatoriamente por uma vogal?"
        ),
        "Há $2$ vogais disponíveis para a primeira posição ($E$ ou $O$); depois de escolhê-la, permute livremente as $4$ letras restantes ($4!$).",
        (
            "Para a primeira casa há $2$ escolhas ($E$ ou $O$). As $4$ letras restantes podem ser ordenadas de "
            "$4! = 24$ modos. Pelo princípio multiplicativo, existem $2 \\times 24 = 48$ códigos.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = 2 * math.factorial(4)",
        "48",
        [("A", "$24$"), ("B", "$36$"), ("C", "$60$"), ("D", "$72$"), ("E", "$48$")],
        "E",
    )

    # 11 — Lampião Q17 — algebra — dificil (Key A)
    add_item(
        11,
        "mandacaru:2026:On-line:Lampião:Q17",
        "algebra",
        "dificil",
        "vertice_parabola_receita_barraca_acai",
        "Valor máximo da receita diária modelada por R(x) = -2x² + 24x + 50 pelo vértice da parábola",
        "x_v = -24 / (2·(-2)) = 6 => R(6) = -2(36) + 24(6) + 50 = -72 + 144 + 50 = 122 reais.",
        "Função quadrática de receita R(x) = -2x² + 24x + 50.",
        "Valor máximo de R(x).",
        "Encontrar a abscissa do vértice x_v = -b/(2a) e avaliar R(x_v).",
        "Receita máxima na barraca de sucos regionais",
        (
            "O lucro diário $L(x)$ (em reais) de uma barraca de sucos regionais varia conforme o ajuste $x$ no "
            "preço segundo o modelo quadrático $L(x) = -2x^2 + 24x + 50$. Qual é o maior lucro diário possível "
            "previsto por esse modelo?"
        ),
        "Calcule a abscissa do vértice $x_v = \\dfrac{-b}{2a} = \\dfrac{-24}{-4} = 6$ e substitua $x = 6$ em $L(x)$.",
        (
            "O ponto de máximo ocorre em $x_v = \\dfrac{-24}{2(-2)} = 6$. Substituindo na função:\n"
            "$$L(6) = -2(6^2) + 24(6) + 50 = -72 + 144 + 50 = \\text{R\\$}\\,122{,}00.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "xv = -24 // (2 * (-2))\nCORRECT_LABEL = 'A'\nRESULT = -2 * xv**2 + 24 * xv + 50",
        "122",
        [("A", "$\\text{R\\$}\\,122{,}00$"), ("B", "$\\text{R\\$}\\,110{,}00$"), ("C", "$\\text{R\\$}\\,118{,}00$"), ("D", "$\\text{R\\$}\\,126{,}00$"), ("E", "$\\text{R\\$}\\,130{,}00$")],
        "A",
    )

    # 12 — Lampião Q18 — teoria-dos-numeros — dificil (Key B)
    add_item(
        12,
        "mandacaru:2026:On-line:Lampião:Q18",
        "teoria-dos-numeros",
        "dificil",
        "divisores_proprios_caixas_cooperativa_rendas",
        "Contagem de divisores positivos de 90 estritamente entre 1 e 90 para embalar peças de renda em caixas iguais",
        "90 = 2¹ · 3² · 5¹ => d(90) = 2·3·2 = 12 divisores; excluindo 1 e 90, restam 10 tamanhos de caixa.",
        "90 peças distribuídas igualmente em caixas com mais de 1 e menos de 90 peças por caixa.",
        "Quantidade de tamanhos possíveis de caixa.",
        "Aplicar fórmula do número de divisores e subtrair os dois casos triviais (1 e 90).",
        "Embalando peças na cooperativa de rendas",
        (
            "Uma cooperativa de rendeiras precisa acondicionar $90$ peças artesanais em caixas idênticas, "
            "sem sobras, colocando mais de $1$ peça e menos de $90$ peças em cada caixa. Quantas escolhas "
            "diferentes existem para a quantidade de peças por caixa?"
        ),
        "Fatore $90 = 2^1 \\cdot 3^2 \\cdot 5^1$ para contar todos os divisores ($2 \\times 3 \\times 2 = 12$) e exclua os extremos $1$ e $90$.",
        (
            "Como $90 = 2^1 \\cdot 3^2 \\cdot 5^1$, o número total de divisores positivos de $90$ é "
            "$(1 + 1)(2 + 1)(1 + 1) = 12$. Excluindo $1$ e $90$, restam $12 - 2 = 10$ opções.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = sum(1 for d in range(2, 90) if 90 % d == 0)",
        "10",
        [("A", "$8$"), ("B", "$10$"), ("C", "$12$"), ("D", "$9$"), ("E", "$11$")],
        "B",
    )

    # 13 — Lampião Q19 — geometria — dificil (Key C, SVG)
    add_item(
        13,
        "mandacaru:2026:On-line:Lampião:Q19",
        "geometria",
        "dificil",
        "area_calcada_uniforme_ao_redor_quadra",
        "Área exclusiva de uma calçada de 2 m de largura construída em volta de uma quadra retangular de 12 m × 8 m",
        "Retângulo externo = (12 + 4) × (8 + 4) = 16 × 12 = 192 m²; quadra = 12 × 8 = 96 m² => calçada = 192 - 96 = 96 m².",
        "Quadra 12 m × 8 m contornada por calçada de 2 m de largura em todos os quatro lados.",
        "Superfície exclusiva da calçada em m².",
        "Lembrar de somar 2 m em cada extremidade (+4 m no comprimento e +4 m na largura).",
        "Calçada ao redor da quadra poliesportiva",
        (
            "Uma quadra escolar de $12\\,\\text{m}$ por $8\\,\\text{m}$ será contornada em todos os quatro lados "
            "por um passeio pavimentado de $2\\,\\text{m}$ de faixa externa, conforme o esquema. Quantos metros "
            "quadrados de piso serão assentados **apenas no passeio**?"
        ),
        "A calçada acrescenta $2\\,\\text{m}$ em cada lado oposto, fazendo o retângulo externo medir $16\\,\\text{m} \\times 12\\,\\text{m}$; subtraia a área interna da quadra.",
        (
            "As dimensões externas são $12 + 2 + 2 = 16\\,\\text{m}$ e $8 + 2 + 2 = 12\\,\\text{m}$, "
            "gerando área total de $16 \\times 12 = 192\\,\\text{m}^2$. Subtraindo a quadra "
            "($12 \\times 8 = 96\\,\\text{m}^2$), a calçada ocupa $192 - 96 = 96\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (12 + 4) * (8 + 4) - (12 * 8)",
        "96",
        [("A", "$44\\,\\text{m}^2$"), ("B", "$80\\,\\text{m}^2$"), ("C", "$96\\,\\text{m}^2$"), ("D", "$112\\,\\text{m}^2$"), ("E", "$88\\,\\text{m}^2$")],
        "C",
        figure=QuestionFigure(
            url=fig_13,
            alt="Quadra retangular de 12 m por 8 m cercada por calçada uniforme de 2 m de largura em toda a volta",
            caption="Planta da quadra (12 m × 8 m) com faixa externa de calçada de 2 m.",
        ),
        figure_archetype="moldura_retangular_area_faixa",
    )

    # 14 — Lampião Q20 — algebra — dificil (Key D)
    add_item(
        14,
        "mandacaru:2026:On-line:Lampião:Q20",
        "algebra",
        "dificil",
        "pa_fileiras_teatro_jose_alencar",
        "Número de poltronas na 10ª fileira de um teatro que começa com 14 poltronas e cresce 3 por fileira",
        "a_10 = a_1 + 9r = 14 + 9·3 = 14 + 27 = 41 poltronas.",
        "Progressão aritmética com a_1 = 14 e razão r = 3.",
        "Termo a_10.",
        "Usar n - 1 = 9 saltos (evitando multiplicar por 10).",
        "Poltronas em leque no teatro",
        (
            "Em um teatro histórico nordestino, a $1^\\text{a}$ fileira dispõe de $14$ poltronas e cada fileira "
            "seguinte possui exatamente $3$ poltronas a mais que a anterior. Quantas poltronas existem na "
            "$10^\\text{a}$ fileira?"
        ),
        "Da $1^\\text{a}$ até a $10^\\text{a}$ fileira há $9$ acréscimos de $3$ poltronas: $a_{10} = 14 + 9 \\times 3$.",
        (
            "Pelo termo geral da progressão aritmética:\n"
            "$$a_{10} = 14 + (10 - 1) \\times 3 = 14 + 27 = 41\\text{ poltronas.}$$\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 14 + 9 * 3",
        "41",
        [("A", "$38$"), ("B", "$44$"), ("C", "$40$"), ("D", "$41$"), ("E", "$39$")],
        "D",
    )

    # 15 — Luiz Gonzaga Q01 — geometria — facil (Key E)
    add_item(
        15,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q01",
        "geometria",
        "facil",
        "soma_angulos_internos_bandeirinha_triangular",
        "Terceiro ângulo interno de uma bandeirinha triangular cujos outros dois ângulos medem 65° e 75°",
        "180° - (65° + 75°) = 180° - 140° = 40°.",
        "Triângulo com dois ângulos conhecidos: 65° e 75°.",
        "Medida do terceiro ângulo interno.",
        "Aplicar soma dos ângulos internos igual a 180°.",
        "Ângulos da bandeirinha triangular",
        (
            "Para montar uma guirlanda escolar, Caíque recortou bandeirinhas triangulares de papel colorido. "
            "Se dois dos ângulos internos de cada bandeirinha medem $65^\\circ$ e $75^\\circ$, quantos graus "
            "mede o ângulo restante?"
        ),
        "A soma dos três ângulos internos de qualquer triângulo é sempre $180^\\circ$; subtraia $65^\\circ + 75^\\circ$.",
        (
            "Somando os dois ângulos conhecidos: $65^\\circ + 75^\\circ = 140^\\circ$. "
            "Logo, o terceiro ângulo mede $180^\\circ - 140^\\circ = 40^\\circ$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 180 - (65 + 75)",
        "40",
        [("A", "$30^\\circ$"), ("B", "$35^\\circ$"), ("C", "$45^\\circ$"), ("D", "$50^\\circ$"), ("E", "$40^\\circ$")],
        "E",
    )

    # 16 — Luiz Gonzaga Q02 — algebra — facil (Key A)
    add_item(
        16,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q02",
        "algebra",
        "facil",
        "fracoes_fatias_bolo_de_rolo",
        "Fatias restantes de um bolo de rolo de 12 fatias após consumir 5/12 pela manhã e 1/4 à tarde",
        "5/12 de 12 = 5 fatias; 1/4 de 12 = 3 fatias => restam 12 - 8 = 4 fatias.",
        "Bolo dividido em 12 fatias iguais; consumo de 5/12 e depois de 1/4 do bolo inteiro.",
        "Número de fatias que restaram.",
        "Converter 1/4 em 3/12 antes de somar frações de um mesmo todo.",
        "Fatias de bolo de rolo no café da tarde",
        (
            "Dona Cleide fatiou um bolo de rolo pernambucano em $12$ pedaços iguais. Pela manhã foram servidos "
            "$\\dfrac{5}{12}$ do bolo e, no lanche da tarde, mais $\\dfrac{1}{4}$ do bolo inteiro. Quantas fatias "
            "sobraram na travessa?"
        ),
        "Note que $\\dfrac{1}{4}$ de $12$ equivale a $3$ fatias; some com as $5$ fatias da manhã e subtraia de $12$.",
        (
            "Foram servidas $5$ fatias de manhã e $\\dfrac{1}{4} \\times 12 = 3$ fatias à tarde, totalizando "
            "$8$ fatias. Assim, restaram $12 - 8 = 4$ fatias.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 12 - 5 - 12 // 4",
        "4",
        [("A", "$4$"), ("B", "$3$"), ("C", "$5$"), ("D", "$6$"), ("E", "$2$")],
        "A",
    )

    # 17 — Luiz Gonzaga Q03 — teoria-dos-numeros — facil (Key B)
    add_item(
        17,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q03",
        "teoria-dos-numeros",
        "facil",
        "divisibilidade_por_3_bilhetes_rifa",
        "Identificação do único número múltiplo de 3 entre cinco bilhetes da rifa escolar via soma dos dígitos",
        "2 + 3 + 7 = 12 (múltiplo de 3), enquanto 124 (7), 314 (8), 415 (10) e 502 (7) não são.",
        "Cinco números candidatos de bilhetes: 124, 237, 314, 415 e 502.",
        "Qual bilhete é divisível exatamente por 3.",
        "Aplicar o critério de divisibilidade por 3 (soma dos algarismos).",
        "Bilhete premiado múltiplo de $3$",
        (
            "Em uma rifa beneficente da escola, apenas os bilhetes cuja numeração é múltipla exata de $3$ "
            "recebem um brinde extra. Entre os cinco bilhetes listados nas alternativas, qual é o único premiado?"
        ),
        "Um número é múltiplo de $3$ se, e somente se, a soma de seus algarismos também for múltipla de $3$.",
        (
            "Testando a soma dos dígitos de cada opção: $1+2+4=7$, $2+3+7=12$ (múltiplo de $3$), $3+1+4=8$, "
            "$4+1+5=10$ e $5+0+2=7$. Logo, o único bilhete divisível por $3$ é **$237$**.\n\n"
            "**Alternativa correta:** B."
        ),
        "cands = [124, 237, 314, 415, 502]\nCORRECT_LABEL = 'B'\nRESULT = next(x for x in cands if x % 3 == 0)",
        "237",
        [("A", "$124$"), ("B", "$237$"), ("C", "$314$"), ("D", "$415$"), ("E", "$502$")],
        "B",
    )

    # 18 — Luiz Gonzaga Q04 — algebra — facil (Key C)
    add_item(
        18,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q04",
        "algebra",
        "facil",
        "conversao_unidades_trilha_chapada_diamantina",
        "Distância restante em metros em uma trilha de 3,4 km após caminhar 1.850 m",
        "3,4 km = 3.400 m => 3.400 - 1.850 = 1.550 m.",
        "Trilha de 3,4 km com 1.850 m já percorridos.",
        "Quantos metros faltam para completar a trilha.",
        "Converter quilômetros para metros (× 1000) antes de subtrair.",
        "Trilha ecológica na Chapada Diamantina",
        (
            "Um grupo de estudantes faz uma caminhada guiada por uma trilha de $3{,}4\\,\\text{km}$ na Chapada "
            "Diamantina. Quando o marcador de distância indica que eles já percorreram $1\\,850\\,\\text{m}$, "
            "quantos metros ainda faltam até o final da trilha?"
        ),
        "Converta $3{,}4\\,\\text{km}$ multiplicando por $1\\,000$ ($3\\,400\\,\\text{m}$) e subtraia $1\\,850\\,\\text{m}$.",
        (
            "Como $3{,}4\\,\\text{km} = 3\\,400\\,\\text{m}$, restam $3\\,400 - 1\\,850 = 1\\,550\\,\\text{m}$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 3400 - 1850",
        "1550",
        [("A", "$1\\,450\\,\\text{m}$"), ("B", "$1\\,650\\,\\text{m}$"), ("C", "$1\\,550\\,\\text{m}$"), ("D", "$1\\,350\\,\\text{m}$"), ("E", "$1\\,750\\,\\text{m}$")],
        "C",
    )

    # 19 — Luiz Gonzaga Q05 — teoria-dos-numeros — facil (Key D)
    add_item(
        19,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q05",
        "teoria-dos-numeros",
        "facil",
        "contagem_primos_intervalo_20_a_35",
        "Contagem de números primos situados entre 20 e 35 (23, 29 e 31)",
        "Ímpares em (20, 35): 21=3·7, 23 (primo), 25=5², 27=3³, 29 (primo), 31 (primo), 33=3·11 => 3 primos.",
        "Faixa numérica de 20 a 35.",
        "Quantidade de números primos nessa faixa.",
        "Descartar múltiplos ímpares de 3, 5 e 7 (21, 25, 27, 33).",
        "Caça aos números primos entre $20$ e $35$",
        (
            "Em um jogo de cartelas numeradas na aula de Matemática, os alunos devem circular apenas os números "
            "**primos** compreendidos entre $20$ e $35$. Quantos números serão circulados?"
        ),
        "Teste os ímpares maiores que $20$ e menores que $35$ ($21, 23, 25, 27, 29, 31, 33$) eliminando múltiplos de $3$ e $5$.",
        (
            "Entre $20$ e $35$, os únicos números que possuem exatamente dois divisores ($1$ e eles mesmos) são "
            "**$23$, $29$ e $31$** — exatamente $3$ primos.\n\n**Alternativa correta:** D."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'D'\nRESULT = sum(1 for n in range(21, 35) if sp.isprime(n))",
        "3",
        [("A", "$2$"), ("B", "$4$"), ("C", "$5$"), ("D", "$3$"), ("E", "$6$")],
        "D",
    )

    # 20 — Luiz Gonzaga Q06 — algebra — facil (Key E)
    add_item(
        20,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q06",
        "algebra",
        "facil",
        "desconto_20_porcento_livro_cordeis",
        "Preço com 20% de desconto de uma coletânea de cordéis que custava R$ 60,00",
        "20% de 60 = 12 => 60 - 12 = R$ 48,00.",
        "Preço original R$ 60,00 com desconto de 20%.",
        "Valor pago após o desconto.",
        "Calcular 10% (R$ 6) e dobrar para obter 20% (R$ 12).",
        "Desconto na feira literária do sertão",
        (
            "Durante uma feira literária em Juazeiro do Norte, uma coletânea ilustrada de cordéis marcada por "
            "$\\text{R\\$}\\,60{,}00$ está sendo vendida com $20\\%$ de desconto. Quanto um estudante paga por "
            "esse livro?"
        ),
        "Calcule $10\\%$ de $60$ ($\\text{R\\$}\\,6{,}00$), dobre para achar $20\\%$ ($\\text{R\\$}\\,12{,}00$) e subtraia de $60$.",
        (
            "O desconto equivale a $0{,}20 \\times 60 = \\text{R\\$}\\,12{,}00$. Subtraindo do valor original, "
            "o estudante paga $60 - 12 = \\text{R\\$}\\,48{,}00$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 60 - (60 * 20 // 100)",
        "48",
        [("A", "$\\text{R\\$}\\,40{,}00$"), ("B", "$\\text{R\\$}\\,42{,}00$"), ("C", "$\\text{R\\$}\\,45{,}00$"), ("D", "$\\text{R\\$}\\,50{,}00$"), ("E", "$\\text{R\\$}\\,48{,}00$")],
        "E",
    )

    # 21 — Luiz Gonzaga Q07 — geometria — facil (Key A, SVG)
    add_item(
        21,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q07",
        "geometria",
        "facil",
        "triangulo_isosceles_telhado_perimetro",
        "Cálculo de cada lado congruente x de uma fachada triangular isósceles de base 10 m e perímetro 26 m",
        "2x + 10 = 26 => 2x = 16 => x = 8 m.",
        "Triângulo isósceles com base 10 m e perímetro 26 m.",
        "Comprimento x de cada um dos dois lados iguais.",
        "Subtrair a base do perímetro e dividir o restante por 2.",
        "Estrutura isósceles de um telhado",
        (
            "A frente do telhado de uma casa de farinha forma um triângulo isósceles com base de $10\\,\\text{m}$ "
            "e perímetro total de $26\\,\\text{m}$, conforme ilustrado. Quanto mede a aresta inclinada $x$ em "
            "qualquer um dos dois caimentos congruentes?"
        ),
        "Retire a base ($10\\,\\text{m}$) do perímetro ($26\\,\\text{m}$) e divida a sobra igualmente entre os dois lados iguais.",
        (
            "Como os dois lados inclinados medem $x$, temos $2x + 10 = 26 \\implies 2x = 16 \\implies x = 8\\,\\text{m}$.\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (26 - 10) // 2",
        "8",
        [("A", "$8\\,\\text{m}$"), ("B", "$6\\,\\text{m}$"), ("C", "$9\\,\\text{m}$"), ("D", "$7\\,\\text{m}$"), ("E", "$10\\,\\text{m}$")],
        "A",
        figure=QuestionFigure(
            url=fig_21,
            alt="Triângulo isósceles de base 10 m, lados inclinados iguais x e perímetro 26 m",
            caption="Esquema frontal do telhado triangular isósceles com base 10 m.",
        ),
        figure_archetype="triangulo_isosceles_perimetro",
    )

    # 22 — Luiz Gonzaga Q08 — teoria-dos-numeros — facil (Key B)
    add_item(
        22,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q08",
        "teoria-dos-numeros",
        "facil",
        "ordem_operacoes_expressao_parenteses",
        "Avaliação correta da expressão numérica 50 - 3 × (4 + 6) + 8 respeitando parênteses e multiplicação",
        "4 + 6 = 10; 3 × 10 = 30; 50 - 30 + 8 = 28.",
        "Expressão aritmética 50 - 3 × (4 + 6) + 8.",
        "Valor numérico exato respeitando a prioridade das operações.",
        "Evitar o erro de efetuar 50 - 3 = 47 antes da multiplicação.",
        "Prioridade das operações numéricas",
        (
            "Em um desafio de cálculo rápido na gincana escolar, os competidores devem resolver a expressão "
            "$50 - 3 \\times (4 + 6) + 8$ respeitando rigorosamente a ordem das operações. Qual resultado é o "
            "correto?"
        ),
        "Resolva primeiro os parênteses ($4 + 6 = 10$), depois a multiplicação ($3 \\times 10 = 30$), e só então subtraia e some da esquerda para a direita.",
        (
            "Seguindo a prioridade das operações:\n"
            "$$50 - 3 \\times (4 + 6) + 8 = 50 - 3 \\times 10 + 8 = 50 - 30 + 8 = 28.$$\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 50 - 3 * (4 + 6) + 8",
        "28",
        [("A", "$12$"), ("B", "$28$"), ("C", "$38$"), ("D", "$478$"), ("E", "$20$")],
        "B",
    )

    # 23 — Luiz Gonzaga Q09 — geometria — facil (Key C)
    add_item(
        23,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q09",
        "geometria",
        "facil",
        "perimetro_octogono_regular_coreto",
        "Perímetro de um coreto octogonal regular cujos lados medem 3,5 m cada",
        "Octógono tem 8 lados => 8 × 3,5 = 28 m.",
        "Coreto em formato de octógono regular com lado de 3,5 m.",
        "Comprimento total do guarda-corpo ao redor dos 8 lados.",
        "Associar corretamente 'octógono' a 8 lados e multiplicar por 3,5.",
        "Guarda-corpo do coreto octogonal",
        (
            "O coreto central de uma cidade histórica do interior tem formato de **octógono regular**, com "
            "cada um de seus lados medindo $3{,}5\\,\\text{m}$. Quantos metros de grade de ferro contornam "
            "integralmente as bordas desse coreto?"
        ),
        "Um octógono regular possui $8$ lados iguais; multiplique $8 \\times 3{,}5$.",
        (
            "Multiplicando os $8$ lados iguais por $3{,}5\\,\\text{m}$:\n"
            "$$P = 8 \\times 3{,}5 = 28\\,\\text{m}.$$\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = int(8 * 3.5)",
        "28",
        [("A", "$21\\,\\text{m}$"), ("B", "$24{,}5\\,\\text{m}$"), ("C", "$28\\,\\text{m}$"), ("D", "$31{,}5\\,\\text{m}$"), ("E", "$35\\,\\text{m}$")],
        "C",
    )

    # 24 — Luiz Gonzaga Q10 — logica — facil (Key D)
    add_item(
        24,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q10",
        "logica",
        "facil",
        "numeros_triangulares_pilhas_potes_barro",
        "Sexto termo da sequência de números triangulares 1, 3, 6, 10, 15, ... em pilhas de potes de barro",
        "Diferenças consecutivas +2, +3, +4, +5, +6 => 15 + 6 = 21 potes.",
        "Cinco primeiras pilhas de potes: 1, 3, 6, 10, 15.",
        "Quantidade de potes na 6ª pilha.",
        "Reconhecer o crescimento linear dos incrementos (+2, +3, +4, +5, +6).",
        "Pilhas triangulares de potes de barro",
        (
            "Em uma oficina de cerâmica no interior da Paraíba, os artesãos organizam potes de barro em pilhas "
            "seguindo a sequência $1,\\; 3,\\; 6,\\; 10,\\; 15,\\; \\dots$ Mantendo exatamente o mesmo padrão de "
            "crescimento, quantos potes compõem a $6^\\text{a}$ pilha?"
        ),
        "Observe quanto aumenta de uma pilha para a seguinte: $+2$, $+3$, $+4$, $+5$; logo, para a $6^\\text{a}$ pilha, some $+6$.",
        (
            "Os acréscimos sucessivos são $+2, +3, +4, +5$ e, na etapa seguinte, $+6$. "
            "Portanto, a $6^\\text{a}$ pilha tem $15 + 6 = 21$ potes.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = sum(range(1, 7))",
        "21",
        [("A", "$18$"), ("B", "$20$"), ("C", "$24$"), ("D", "$21$"), ("E", "$25$")],
        "D",
    )

    # 25 — Luiz Gonzaga Q11 — algebra — medio (Key E)
    add_item(
        25,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q11",
        "algebra",
        "medio",
        "proporcionalidade_receita_cuscuz_flocao",
        "Quantidade de flocão de milho necessária para servir 8 pessoas sabendo que 400 g servem 5 pessoas",
        "400 / 5 = 80 g por pessoa => 8 × 80 = 640 g.",
        "Receita proporcional: 400 g de flocão para 5 pessoas; nova meta: 8 pessoas.",
        "Massa de flocão em gramas para 8 pessoas.",
        "Determinar a porção unitária (80 g/pessoa) e multiplicar por 8.",
        "Proporção na receita de cuscuz nordestino",
        (
            "Para o café da manhã de uma família, uma receita de cuscuz nordestino utiliza $400\\,\\text{g}$ de "
            "flocão de milho para servir $5$ pessoas. Mantendo exatamente a mesma proporção por pessoa, quantos "
            "gramas de flocão serão necessários para servir $8$ pessoas?"
        ),
        "Descubra quantos gramas cabem a cada pessoa ($400 \\div 5 = 80\\,\\text{g}$) e multiplique por $8$.",
        (
            "Cada pessoa consome $\\dfrac{400}{5} = 80\\,\\text{g}$ de flocão. Para $8$ pessoas, são necessários "
            "$8 \\times 80 = 640\\,\\text{g}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (400 // 5) * 8",
        "640",
        [("A", "$560\\,\\text{g}$"), ("B", "$600\\,\\text{g}$"), ("C", "$720\\,\\text{g}$"), ("D", "$620\\,\\text{g}$"), ("E", "$640\\,\\text{g}$")],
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
