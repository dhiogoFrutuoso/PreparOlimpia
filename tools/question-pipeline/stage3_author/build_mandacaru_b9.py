"""Gera o lote mandacaru_b9 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b9"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_terreno_escaleno() -> str:
    """Ilustração contextualizada: terreno triangular escaleno com lados 7 m, 9 m e 11 m."""
    svg = EditorialSvg(
        360,
        220,
        aria_label="Terreno triangular escaleno com lados medindo 11 metros na base, 7 metros à esquerda e 9 metros à direita",
        bg=T["bg"],
    )
    # Escala 1 m = 20 px; base 11 m = 220 px de (70, 174) a (290, 174)
    # Triângulo 7-9-11: x_C = (7² + 11² - 9²) / (2*11) = (49+121-81)/22 = 89/22 = 4.045 m -> 80.9 px; y_C = sqrt(49 - 16.36) = 5.71 m -> 114.2 px
    pA, pB = (70.0, 174.0), (290.0, 174.0)
    pC = (70.0 + 81.0, 174.0 - 114.0)

    svg.polygon([pA, pB, pC], fill=T["cactus_soft"], stroke=T["cactus"], stroke_width=2.6)
    svg.text((pA[0] + pB[0]) / 2, pA[1] + 24, "11 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((pA[0] + pC[0]) / 2 - 14, (pA[1] + pC[1]) / 2 - 4, "7 m", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text((pB[0] + pC[0]) / 2 + 14, (pB[1] + pC[1]) / 2 - 4, "9 m", size=13, weight=700, fill=T["ink"])

    fname = "mandacaru-b9-01-terreno-escaleno.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_palitos_quadrados() -> str:
    """Ilustração contextualizada: sequência de 1, 2 e 3 quadrados ligados formados por palitos (4, 7, 10)."""
    svg = EditorialSvg(
        400,
        165,
        aria_label="Três etapas de figuras com palitos: 1 quadrado (4 palitos), 2 quadrados colados (7 palitos) e 3 quadrados colados (10 palitos)",
        bg=T["bg"],
    )
    s = 40.0
    y0 = 44.0

    def draw_chain(x_start: float, count: int, label: str) -> None:
        for i in range(count):
            x = x_start + i * s
            svg.rect(x, y0, s, s, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=3.0)
        svg.text(x_start + (count * s) / 2, y0 + s + 26, label, size=11, weight=700, fill=T["ink"], anchor="middle")

    draw_chain(32.0, 1, "1 quad. (4)")
    draw_chain(116.0, 2, "2 quad. (7)")
    draw_chain(240.0, 3, "3 quad. (10)")

    svg.text(200.0, 144.0, "Cada novo quadrado acrescenta +3 palitos", size=12, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b9-11-palitos-quadrados.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_quadrado_inclinado_10() -> str:
    """Ilustração contextualizada: quadrado 10x10 cm contendo quadrado inclinado interno (cortes 3 cm e 7 cm)."""
    svg = EditorialSvg(
        320,
        250,
        aria_label="Quadrado externo de 10 cm de lado dividido nos quatro lados em segmentos de 3 cm e 7 cm, definindo um quadrado inclinado sombreado no interior",
        bg=T["bg"],
    )
    # Escala 1 cm = 17 px -> 170 x 170 px em (75, 40)
    x0, y0, s = 75.0, 40.0, 170.0
    a = 3 * 17.0  # 51 px
    p1 = (x0 + a, y0)
    p2 = (x0 + s, y0 + a)
    p3 = (x0 + s - a, y0 + s)
    p4 = (x0, y0 + s - a)

    svg.rect(x0, y0, s, s, fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon([p1, p2, p3, p4], fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.5)

    svg.text(x0 + a / 2, y0 - 10, "3 cm", size=11, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + a + (s - a) / 2, y0 - 10, "7 cm", size=11, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + s + 12, y0 + a / 2 + 4, "3 cm", size=11, weight=700, fill=T["ink"])
    svg.text(x0 + s + 12, y0 + a + (s - a) / 2 + 4, "7 cm", size=11, weight=700, fill=T["ink"])
    svg.text(x0 + s / 2, y0 + s / 2 + 5, "Área = ?", size=13, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(x0 + s / 2, y0 + s + 24, "Quadrado externo: 10 cm × 10 cm", size=11, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b9-17-quadrado-inclinado.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_opostos_vertice() -> str:
    """Ilustração contextualizada: duas retas cruzadas formando ângulos opostos pelo vértice 3x - 10° e 50°."""
    svg = EditorialSvg(
        360,
        210,
        aria_label="Duas retas concorrentes formando ângulos opostos pelo vértice medindo 3x menos 10 graus à esquerda e 50 graus à direita",
        bg=T["bg"],
    )
    cx, cy = 180.0, 105.0
    dx, dy = 130.0, 62.0
    svg.line(cx - dx, cy - dy, cx + dx, cy + dy, stroke=T["ink"], stroke_width=2.8)
    svg.line(cx - dx, cy + dy, cx + dx, cy - dy, stroke=T["terracotta"], stroke_width=2.8)
    svg.circle(cx, cy, 4.0, fill=T["crimson"], stroke="none")

    svg.text(cx - 72, cy + 5, "3x - 10°", size=13, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(cx + 68, cy + 5, "50°", size=14, weight=700, fill=T["cactus"], anchor="middle")
    svg.text(cx, 192.0, "Ângulos opostos pelo vértice", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b9-20-opostos-vertice.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_01 = build_svg_terreno_escaleno()
    fig_11 = build_svg_palitos_quadrados()
    fig_17 = build_svg_quadrado_inclinado_10()
    fig_20 = build_svg_opostos_vertice()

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

    # 01 — Luiz Gonzaga 2025 On-line Q02 — geometria — facil (Key A, SVG)
    add_item(
        1,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q02",
        "geometria",
        "facil",
        "cerca_terreno_triangular_7_9_11",
        "Perímetro de um canteiro triangular escaleno com lados medindo 7 m, 9 m e 11 m",
        "7 + 9 + 11 = 27 m.",
        "Triângulo escaleno com lados 7 m, 9 m e 11 m.",
        "Extensão total de tela necessária para cercar os três lados.",
        "Somar diretamente as três arestas do triângulo.",
        "Tela para cercar o canteiro triangular",
        (
            "No quintal de uma escola rural, um canteiro de hortaliças tem formato triangular com lados "
            "medindo $7\\,\\text{m}$, $9\\,\\text{m}$ e $11\\,\\text{m}$, conforme ilustrado. Quantos metros "
            "de tela fecham completamente os três lados desse canteiro?"
        ),
        "Some diretamente as medidas das três bordas: $7 + 9 + 11$.",
        (
            "O contorno do canteiro mede $7 + 9 + 11 = 27\\,\\text{m}$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 7 + 9 + 11",
        "27",
        [("A", "$27\\,\\text{m}$"), ("B", "$25\\,\\text{m}$"), ("C", "$29\\,\\text{m}$"), ("D", "$24\\,\\text{m}$"), ("E", "$31\\,\\text{m}$")],
        "A",
        figure=QuestionFigure(
            url=fig_01,
            alt="Terreno triangular escaleno com lados 7 m, 9 m e 11 m",
            caption="Canteiro triangular com arestas de 7 m, 9 m e 11 m.",
        ),
        figure_archetype="triangulo_escaleno_perimetro",
    )

    # 02 — Luiz Gonzaga 2025 On-line Q03 — logica — facil (Key B)
    add_item(
        2,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q03",
        "logica",
        "facil",
        "sequencia_decrescente_subtracao_9",
        "Próximo termo da contagem regressiva 100, 91, 82, 73, 64, ... diminuindo 9 unidades por etapa",
        "64 - 9 = 55.",
        "Sequência decrescente 100, 91, 82, 73, 64 com razão -9.",
        "Sexto termo da sequência.",
        "Reconhecer a diferença constante -9 e subtrair de 64.",
        "Contagem regressiva de $9$ em $9$",
        (
            "Em um desafio de memória numérica, a lista diminui sempre a mesma quantidade a cada etapa: "
            "$100,\\; 91,\\; 82,\\; 73,\\; 64,\\; \\dots$ Mantendo essa regra, qual número aparece logo após o $64$?"
        ),
        "Observe quanto diminui entre termos vizinhos ($100 - 91 = 9$) e subtraia $9$ de $64$.",
        (
            "Cada termo é obtido subtraindo $9$ do anterior. Logo, o próximo termo é $64 - 9 = 55$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 64 - 9",
        "55",
        [("A", "$54$"), ("B", "$55$"), ("C", "$56$"), ("D", "$53$"), ("E", "$57$")],
        "B",
    )

    # 03 — Luiz Gonzaga 2025 On-line Q04 — logica — facil (Key C)
    add_item(
        3,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q04",
        "logica",
        "facil",
        "numero_cortes_ripa_madeira_cinco_pedacos",
        "Quantidade de cortes transversais necessários para dividir uma ripa de madeira em 5 pedaços iguais",
        "Para obter n pedaços a partir de 1 peça inteira, bastam n - 1 = 4 cortes.",
        "Uma ripa inteira de madeira a ser serrada em 5 partes iguais.",
        "Número mínimo de cortes transversais.",
        "Evitar o erro de responder 5 (confundindo número de pedaços com número de cortes).",
        "Serrando uma ripa em cinco pedaços",
        (
            "Seu João, marceneiro da vila, tem uma ripa comprida de madeira e precisa serrá-la em $5$ "
            "pedaços iguais usando cortes retos transversais (sem empilhar pedaços). Quantos cortes ele "
            "precisará fazer?"
        ),
        "Desenhe uma barra e faça riscos para dividi-la em $5$ partes: note que o último corte já separa os dois últimos pedaços de uma vez!",
        (
            "Cada corte aumenta a quantidade de pedaços em $1$. Partindo de $1$ ripa inteira para obter "
            "$5$ pedaços, bastam $5 - 1 = 4$ cortes.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 5 - 1",
        "4",
        [("A", "$3$"), ("B", "$5$"), ("C", "$4$"), ("D", "$6$"), ("E", "$2$")],
        "C",
    )

    # 04 — Luiz Gonzaga 2025 On-line Q05 — logica — facil (Key D)
    add_item(
        4,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q05",
        "logica",
        "facil",
        "cadeiras_estritamente_entre_8_e_15",
        "Contagem exclusiva de cadeiras situadas estritamente entre as posições 8 e 15 em uma fileira",
        "Cadeiras 9, 10, 11, 12, 13 e 14 => 15 - 8 - 1 = 6 cadeiras.",
        "Fileira numerada de 1 a 20; duas pessoas sentadas nas cadeiras 8 e 15.",
        "Quantas cadeiras ficam estritamente entre as duas.",
        "Subtrair 1 da diferença (15 - 8 - 1 = 6) na contagem exclusiva.",
        "Poltronas entre dois irmãos no teatro",
        (
            "Em uma fileira do teatro escolar com assentos identificados em ordem do $1$ até o $20$, Helena "
            "sentou-se no assento $8$ e seu irmão sentou-se no assento $15$. Quantos assentos ficam **entre** eles dois?"
        ),
        "Liste as poltronas situadas estritamente entre a $8$ e a $15$: $9, 10, 11, 12, 13$ e $14$.",
        (
            "Entre a $8$ e a $15$ há exatamente $15 - 8 - 1 = 6$ poltronas ($9, 10, 11, 12, 13$ e $14$).\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = len(range(9, 15))",
        "6",
        [("A", "$5$"), ("B", "$7$"), ("C", "$8$"), ("D", "$6$"), ("E", "$4$")],
        "D",
    )

    # 05 — Luiz Gonzaga 2025 On-line Q06 — logica — facil (Key E)
    add_item(
        5,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q06",
        "logica",
        "facil",
        "padrao_contas_pulseira_azul_amarela",
        "Contagem de contas amarelas em 20 contas de uma pulseira seguindo o ciclo de 1 azul e 3 amarelas",
        "20 / 4 = 5 ciclos completos => 5 × 3 = 15 contas amarelas.",
        "Ciclo de 4 contas (1 azul + 3 amarelas) repetido até completar 20 contas.",
        "Quantidade de contas amarelas na pulseira.",
        "Dividir 20 pelo tamanho do bloco (4) e multiplicar por 3.",
        "Padrão de cores na pulseira artesanal",
        (
            "Para fazer uma pulseira colorida, Clara alterna sempre $1$ conta azul e $3$ contas amarelas "
            "em sequência contínua (*azul, amarela, amarela, amarela, azul, amarela...*). Se a pulseira "
            "completa possui $20$ contas, quantas delas são amarelas?"
        ),
        "Cada grupo completo tem $1 + 3 = 4$ contas; veja quantos grupos de $4$ cabem em $20$ ($5$) e multiplique por $3$.",
        (
            "Em $20$ contas existem $\\dfrac{20}{4} = 5$ grupos completos, contendo $5 \\times 3 = 15$ contas "
            "amarelas.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (20 // 4) * 3",
        "15",
        [("A", "$10$"), ("B", "$12$"), ("C", "$14$"), ("D", "$16$"), ("E", "$15$")],
        "E",
    )

    # 06 — Luiz Gonzaga 2025 On-line Q07 — algebra — facil (Key A)
    add_item(
        6,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q07",
        "algebra",
        "facil",
        "troco_decimais_abacaxi_feira",
        "Troco ao pagar 3 kg de abacaxi a R$ 6,50/kg com R$ 25,00 na feira",
        "3 × 6,50 = R$ 19,50 => troco = 25,00 - 19,50 = R$ 5,50.",
        "3 kg de fruta a R$ 6,50 por quilo; pagamento de R$ 25,00.",
        "Troco exato devolvido.",
        "Multiplicar valor decimal com centavos (0,50) e subtrair de R$ 25,00.",
        "Troco com centavos na banca de abacaxis",
        (
            "Na feira de Campina Grande, o quilograma de abacaxi custa $\\text{R\\$}\\,6{,}50$. Se Rafael "
            "comprou $3\\,\\text{kg}$ e entregou $\\text{R\\$}\\,25{,}00$ ao vendedor, quanto recebeu de troco?"
        ),
        "Multiplique $3 \\times 6{,}50 = \\text{R\\$}\\,19{,}50$ e veja quanto falta para completar $\\text{R\\$}\\,25{,}00$.",
        (
            "O custo dos $3\\,\\text{kg}$ foi $3 \\times 6{,}50 = \\text{R\\$}\\,19{,}50$. O troco recebido foi "
            "$25{,}00 - 19{,}50 = \\text{R\\$}\\,5{,}50$.\n\n**Alternativa correta:** A."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'A'\nRESULT = Fraction(25, 1) - 3 * Fraction(13, 2)",
        "11/2",
        [("A", "$\\text{R\\$}\\,5{,}50$"), ("B", "$\\text{R\\$}\\,4{,}50$"), ("C", "$\\text{R\\$}\\,6{,}50$"), ("D", "$\\text{R\\$}\\,5{,}00$"), ("E", "$\\text{R\\$}\\,6{,}00$")],
        "A",
    )

    # 07 — Luiz Gonzaga 2025 On-line Q08 — logica — facil (Key B)
    add_item(
        7,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q08",
        "logica",
        "facil",
        "equivalencia_massas_meloes_mangas_cajus",
        "Substituição transitiva de massas: 1 melão = 3 mangas e 1 manga = 4 cajus => 2 melões = 24 cajus",
        "1 melão = 3 × 4 = 12 cajus => 2 melões = 24 cajus.",
        "Equivalências: 1 melão = 3 mangas; 1 manga = 4 cajus.",
        "Quantos cajus equilibram 2 melões.",
        "Encadear as duas multiplicações (2 × 3 × 4 = 24).",
        "Equilíbrio entre melões, mangas e cajus",
        (
            "Em uma banca de frutas tropicais, $1$ melão pesa exatamente o mesmo que $3$ mangas, e $1$ manga "
            "pesa exatamente o mesmo que $4$ cajus. Quantos cajus são necessários para igualar o peso de $2$ melões?"
        ),
        "Descubra primeiro quantos cajus equivalem a $1$ melão ($3 \\times 4 = 12$) e depois dobre para $2$ melões.",
        (
            "Um melão equivale a $3$ mangas, que equivalem a $3 \\times 4 = 12$ cajus. "
            "Logo, $2$ melões equivalem a $2 \\times 12 = 24$ cajus.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 2 * 3 * 4",
        "24",
        [("A", "$12$"), ("B", "$24$"), ("C", "$18$"), ("D", "$20$"), ("E", "$36$")],
        "B",
    )

    # 08 — Luiz Gonzaga 2025 On-line Q09 — algebra — facil (Key C)
    add_item(
        8,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q09",
        "algebra",
        "facil",
        "conversao_pacotes_farinha_750g_para_kg",
        "Massa total em quilogramas de 4 pacotes de farinha de mandioca com 750 g cada",
        "4 × 750 g = 3.000 g = 3 kg.",
        "4 pacotes de 750 g cada.",
        "Massa somada em quilogramas.",
        "Multiplicar 4 × 750 e dividir por 1.000.",
        "Pacotes de farinha de mandioca",
        (
            "Em uma casa de farinha tradicional, a farinha de mandioca é empacotada em sacos de $750\\,\\text{g}$. "
            "Ao comprar $4$ desses pacotes, quantos **quilogramas** de farinha uma família leva para casa?"
        ),
        "Multiplique $4 \\times 750\\,\\text{g} = 3\\,000\\,\\text{g}$ e lembre que cada $1\\,000\\,\\text{g}$ corresponde a $1\\,\\text{kg}$.",
        (
            "A massa total é $4 \\times 750 = 3\\,000\\,\\text{g} = 3\\,\\text{kg}$.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (4 * 750) // 1000",
        "3",
        [("A", "$2{,}5\\,\\text{kg}$"), ("B", "$2{,}75\\,\\text{kg}$"), ("C", "$3\\,\\text{kg}$"), ("D", "$3{,}5\\,\\text{kg}$"), ("E", "$4\\,\\text{kg}$")],
        "C",
    )

    # 09 — Luiz Gonzaga 2025 On-line Q10 — logica — facil (Key D)
    add_item(
        9,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q10",
        "logica",
        "facil",
        "operacao_simbolica_estrela_2a_mais_b",
        "Avaliação de uma operação simbólica definida por a ★ b = 2a + b para 6 ★ 5",
        "6 ★ 5 = 2 × 6 + 5 = 12 + 5 = 17.",
        "Regra simbólica a ★ b = 2a + b aplicada a a = 6 e b = 5.",
        "Valor de 6 ★ 5.",
        "Respeitar a ordem dos operandos (dobrar o primeiro e somar o segundo).",
        "Operação simbólica da estrela",
        (
            "Em um clube de matemática, inventou-se a operação simbólica $\\star$ definida pela regra "
            "$a \\star b = 2a + b$ (dobrar o primeiro número e somar o segundo). Seguindo essa regra, "
            "quanto vale $6 \\star 5$?"
        ),
        "Substitua $a = 6$ e $b = 5$ na expressão $2a + b$.",
        (
            "Aplicando a regra: $6 \\star 5 = 2(6) + 5 = 12 + 5 = 17$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 2 * 6 + 5",
        "17",
        [("A", "$16$"), ("B", "$11$"), ("C", "$22$"), ("D", "$17$"), ("E", "$19$")],
        "D",
    )

    # 10 — Luiz Gonzaga 2025 On-line Q11 — logica — medio (Key E)
    add_item(
        10,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q11",
        "logica",
        "medio",
        "sequencia_intercalada_duas_regras",
        "Oitavo termo da sequência intercalada 2, 10, 4, 20, 6, 30, 8, ...",
        "Posições ímpares: 2, 4, 6, 8 (+2); posições pares: 10, 20, 30, 40 (+10) => 8º termo = 40.",
        "Sete primeiros termos: 2, 10, 4, 20, 6, 30, 8.",
        "Oitavo termo da sequência.",
        "Separar a lista em duas sequências alternadas independentes.",
        "Duas sequências intercaladas em uma fila",
        (
            "Na lista numérica $2,\\; 10,\\; 4,\\; 20,\\; 6,\\; 30,\\; 8,\\; \\dots$, os números das posições "
            "ímpares e os das posições pares seguem dois padrões distintos intercalados. Qual número ocupa a "
            "$8^\\text{a}$ posição dessa lista?"
        ),
        "Olhe apenas para as posições pares ($2^\\text{a}, 4^\\text{a}, 6^\\text{a}, 8^\\text{a}$): $10, 20, 30, \\dots$",
        (
            "As posições ímpares crescem de $2$ em $2$ ($2, 4, 6, 8$) e as posições pares crescem de $10$ "
            "em $10$ ($10, 20, 30, \\mathbf{40}$). Logo, o $8^\\text{o}$ termo é **$40$**.\n\n**Alternativa correta:** E."
        ),
        "seq = [2, 10, 4, 20, 6, 30, 8, 40]\nCORRECT_LABEL = 'E'\nRESULT = seq[7]",
        "40",
        [("A", "$10$"), ("B", "$32$"), ("C", "$38$"), ("D", "$50$"), ("E", "$40$")],
        "E",
    )

    # 11 — Luiz Gonzaga 2025 On-line Q13 — logica — medio (Key A, SVG)
    add_item(
        11,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q13",
        "logica",
        "medio",
        "padrao_palitos_cadeia_quadrados",
        "Quantidade de palitos para montar uma fileira de 8 quadrados colados segundo a lei 3n + 1",
        "1 quad = 4; 2 quad = 7; 3 quad = 10 => cada novo quadrado soma +3 => para n = 8: 3×8 + 1 = 25 palitos.",
        "Fileira de quadrados com palitos compartilhando lados vizinhos: 4, 7, 10, ...",
        "Total de palitos para 8 quadrados colados em fila.",
        "Identificar a lei linear 3n + 1 (evitando multiplicar 4 × 8 = 32).",
        "Fileira de quadrados feitos com palitos",
        (
            "Usando palitos de picolé, os alunos montaram fileiras de quadrados colados como na ilustração: "
            "$1$ quadrado usa $4$ palitos, $2$ quadrados usam $7$ palitos e $3$ quadrados usam $10$ palitos. "
            "Seguindo esse mesmo esquema, quantos palitos formam uma fileira com $8$ quadrados?"
        ),
        "O primeiro quadrado usa $4$ palitos e cada quadrado extra acrescenta apenas $3$ palitos: faça $4 + 7 \\times 3$ (ou $3n + 1$).",
        (
            "A regra geral para $n$ quadrados em fila é $3n + 1$ palitos. Para $n = 8$, temos "
            "$3 \\times 8 + 1 = 25$ palitos.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 3 * 8 + 1",
        "25",
        [("A", "$25$"), ("B", "$24$"), ("C", "$28$"), ("D", "$32$"), ("E", "$22$")],
        "A",
        figure=QuestionFigure(
            url=fig_11,
            alt="Sequência de 1, 2 e 3 quadrados feitos com palitos usando 4, 7 e 10 palitos",
            caption="Padrão de crescimento dos palitos: 4, 7 e 10 palitos.",
        ),
        figure_archetype="sequencia_palitos_quadrados",
    )

    # 12 — Luiz Gonzaga 2025 On-line Q14 — logica — medio (Key B)
    add_item(
        12,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q14",
        "logica",
        "medio",
        "despertador_adiantado_12_minutos",
        "Horário real quando um despertador adiantado em 12 minutos marca 07h05",
        "07h05 - 12 min = 06h53.",
        "Despertador 12 minutos adiantado exibindo 07h05.",
        "Horário verdadeiro naquele momento.",
        "Subtrair 12 minutos cruzando a virada da hora (07h05 -> 07h00 -> 06h53).",
        "Acertando a hora no despertador adiantado",
        (
            "O despertador do quarto de Luan está exatamente $12$ minutos **adiantado** em relação à hora "
            "certa. Quando Luan olha para o despertador e lê $07\\text{h}05$, qual é o horário real?"
        ),
        "Como o relógio está adiantado, volte $12$ minutos a partir de $07\\text{h}05$ (volte $5$ min até $07\\text{h}00$ e mais $7$ min).",
        (
            "Voltando $5$ minutos de $07\\text{h}05$ chega-se a $07\\text{h}00$; voltando os $7$ minutos "
            "restantes, o horário real é **$06\\text{h}53$**.\n\n**Alternativa correta:** B."
        ),
        "m = (7 * 60 + 5) - 12\nCORRECT_LABEL = 'B'\nRESULT = f'{m//60:02d}h{m%60:02d}'",
        "06h53",
        [("A", "$06\\text{h}48$"), ("B", "$06\\text{h}53$"), ("C", "$06\\text{h}57$"), ("D", "$07\\text{h}17$"), ("E", "$06\\text{h}55$")],
        "B",
    )

    # 13 — Luiz Gonzaga 2025 On-line Q15 — logica — medio (Key C)
    add_item(
        13,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q15",
        "logica",
        "medio",
        "associacao_logica_cores_camisas_trio",
        "Associação biunívoca de três colegas (Artur, Beto, Caio) às camisas azul, verde e branca",
        "Caio = verde; Artur != azul => Artur = branca => Beto = azul.",
        "Três amigos com camisas de cores distintas (azul, verde, branca); Caio usa verde e Artur não usa azul.",
        "Cor da camisa usada por Beto.",
        "Eliminar opções passo a passo até fixar Beto = azul.",
        "Cores das camisas dos três amigos",
        (
            "Três amigos — Artur, Beto e Caio — vestem camisas de cores distintas, nos tons azul, verde e "
            "branco. Sabe-se que Caio está usando a camisa verde e que Artur **não** está usando a camisa "
            "azul. Qual cor de camisa Beto está vestindo?"
        ),
        "Como Caio já está de verde, sobram azul e branca para Artur e Beto; se Artur não usa azul, quem usa azul?",
        (
            "Caio veste verde. Entre azul e branca, como Artur não veste azul, Artur veste obrigatoriamente "
            "branca, restando a camisa **azul** para Beto.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 'azul'",
        "azul",
        [("A", "Verde"), ("B", "Branca"), ("C", "Azul"), ("D", "Amarela"), ("E", "Não é possível decidir")],
        "C",
    )

    # 14 — Luiz Gonzaga 2025 On-line Q16 — logica — dificil (Key D)
    add_item(
        14,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q16",
        "logica",
        "dificil",
        "arredondamento_para_cima_travessias_barco",
        "Menor número de viagens de ida de um barco (capacidade 4 passageiros) para atravessar 17 turistas",
        "17 = 4 × 4 + 1 => 4 viagens levam 16 turistas e resta 1 turista exigindo uma 5ª viagem.",
        "17 turistas e barco com capacidade máxima de 4 turistas por viagem (além do barqueiro).",
        "Quantidade mínima de viagens de ida necessárias.",
        "Aplicar teto ceil(17/4) = 5, interpretando corretamente o resto 1 no contexto real.",
        "Travessias de barco no rio São Francisco",
        (
            "Um barqueiro no rio São Francisco precisa levar um grupo de $17$ turistas até uma ilha fluvial "
            "em um barco que transporta no máximo $4$ turistas por travessia (além do próprio barqueiro). "
            "Quantas travessias rumo à ilha, no mínimo, são indispensáveis para transportar todo o grupo?"
        ),
        "Em $4$ viagens de ida ele leva $4 \\times 4 = 16$ turistas; ainda resta $1$ turista na margem que precisa de mais uma viagem!",
        (
            "Como $17 = 4 \\times 4 + 1$, quatro viagens transportam $16$ turistas, exigindo uma **$5^\\text{a}$ "
            "viagem** para levar o último turista.\n\n**Alternativa correta:** D."
        ),
        "import math\nCORRECT_LABEL = 'D'\nRESULT = math.ceil(17 / 4)",
        "5",
        [("A", "$3$"), ("B", "$4$"), ("C", "$6$"), ("D", "$5$"), ("E", "$7$")],
        "D",
    )

    # 15 — Luiz Gonzaga 2025 On-line Q17 — logica — dificil (Key E)
    add_item(
        15,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q17",
        "logica",
        "dificil",
        "faces_opostas_dado_comum_soma_7",
        "Soma das duas faces opostas (inferior e traseira) de um dado comum cujas faces superior e frontal mostram 3 e 5",
        "Oposta a 3 é 7 - 3 = 4; oposta a 5 é 7 - 5 = 2 => soma = 4 + 2 = 6.",
        "Dado padrão (faces opostas somam 7) com 3 voltado para cima e 5 voltado para a frente.",
        "Soma dos números nas faces voltadas para baixo e para trás.",
        "Usar a invariância da soma 7 em pares de faces opostas.",
        "Faces escondidas no dado convencional",
        (
            "Um cubo numerado convencional (cujos lados opostos sempre totalizam $7$) repousa sobre o tabuleiro "
            "exibindo o valor $3$ no topo e o valor $5$ voltado para o jogador. Somando os pontos gravados nos "
            "dois lados ocultos diretamente opostos a esses (inferior e traseiro), qual total aparece?"
        ),
        "Descubra o oposto de $3$ ($7 - 3 = 4$) e o oposto de $5$ ($7 - 5 = 2$), depois some os dois valores.",
        (
            "A face inferior (oposta ao $3$) vale $7 - 3 = 4$, e a face traseira (oposta ao $5$) vale "
            "$7 - 5 = 2$. Somando ambas: $4 + 2 = 6$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (7 - 3) + (7 - 5)",
        "6",
        [("A", "$4$"), ("B", "$5$"), ("C", "$7$"), ("D", "$8$"), ("E", "$6$")],
        "E",
    )

    # 16 — Luiz Gonzaga 2025 On-line Q18 — logica — dificil (Key A)
    add_item(
        16,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q18",
        "logica",
        "dificil",
        "pontuacao_acertos_erros_gincana_20_perguntas",
        "Pontuação final em uma prova de 20 questões (+5 por acerto, -2 por erro) com 14 acertos e 6 erros",
        "14 × 5 - 6 × 2 = 70 - 12 = 58 pontos.",
        "20 perguntas respondidas: 14 certas (+5 cada) e 6 erradas (-2 cada).",
        "Pontuação líquida final de Sofia.",
        "Descontar os 12 pontos de penalidade dos 70 pontos obtidos nos acertos.",
        "Pontuação líquida com bônus e penalidade",
        (
            "Em um quiz de conhecimentos gerais com $20$ perguntas, cada resposta certa rende $+5$ pontos "
            "e cada resposta errada desconta $2$ pontos. Se Sofia respondeu todas as perguntas, acertando "
            "$14$ e errando $6$, com quantos pontos ela encerrou o quiz?"
        ),
        "Multiplique $14 \\times 5 = 70$ pontos ganhos e subtraia os $6 \\times 2 = 12$ pontos descontados.",
        (
            "Pelos $14$ acertos Sofia ganhou $14 \\times 5 = 70$ pontos; pelos $6$ erros perdeu "
            "$6 \\times 2 = 12$ pontos. Pontuação final: $70 - 12 = 58$ pontos.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 14 * 5 - 6 * 2",
        "58",
        [("A", "$58$"), ("B", "$64$"), ("C", "$70$"), ("D", "$52$"), ("E", "$62$")],
        "A",
    )

    # 17 — Luiz Gonzaga 2025 On-line Q19 — geometria — dificil (Key B, SVG)
    add_item(
        17,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q19",
        "geometria",
        "dificil",
        "quadrado_inclinado_inscrito_10x10_subtracao",
        "Área de um quadrado inclinado inscrito em um quadrado 10 × 10 cm deixando quatro triângulos retângulos de catetos 3 cm e 7 cm",
        "Área externa = 10² = 100 cm²; 4 triângulos de área (3×7)/2 = 10,5 => 42 cm² => interno = 100 - 42 = 58 cm² (ou 3² + 7² = 58).",
        "Quadrado 10 cm × 10 cm com vértices internos dividindo cada lado em 3 cm e 7 cm.",
        "Área do quadrado inclinado interno em cm².",
        "Subtrair os 4 triângulos de canto do quadrado 10×10 (ou usar Pitágoras L² = 3² + 7² = 58).",
        "Vitral amarelo inclinado na janela $10 \\times 10$",
        (
            "Um vitral quadrado de $10\\,\\text{cm}$ de aresta exibe em seu interior uma peça quadrada "
            "amarela inclinada cujas pontas apoiam-se nas bordas externas a $3\\,\\text{cm}$ e $7\\,\\text{cm}$ "
            "dos cantos. Qual área possui a peça amarela?"
        ),
        "Cada um dos $4$ triângulos brancos nos cantos tem catetos $3\\,\\text{cm}$ e $7\\,\\text{cm}$ (área $10{,}5\\,\\text{cm}^2$): subtraia os quatro da área total $100\\,\\text{cm}^2$.",
        (
            "Os quatro triângulos de canto formam dois retângulos $3 \\times 7$, somando $4 \\times \\dfrac{3 \\times 7}{2} = 42\\,\\text{cm}^2$. "
            "Subtraindo da área total ($100\\,\\text{cm}^2$), o quadrado inclinado mede $100 - 42 = 58\\,\\text{cm}^2$ "
            "(equivalente a $3^2 + 7^2 = 9 + 49 = 58\\,\\text{cm}^2$).\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 10**2 - 4 * (3 * 7) // 2",
        "58",
        [("A", "$42\\,\\text{cm}^2$"), ("B", "$58\\,\\text{cm}^2$"), ("C", "$50\\,\\text{cm}^2$"), ("D", "$64\\,\\text{cm}^2$"), ("E", "$49\\,\\text{cm}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_17,
            alt="Quadrado 10 cm por 10 cm contendo quadrado inclinado sombreado com divisões de 3 cm e 7 cm nos lados",
            caption="Azulejo 10 cm × 10 cm com quadrado inclinado inscrito (cortes 3 cm e 7 cm).",
        ),
        figure_archetype="quadrado_inclinado_inscrito_area",
    )

    # 18 — Luiz Gonzaga 2025 On-line Q20 — logica — dificil (Key C)
    add_item(
        18,
        "mandacaru:2025:On-line:Luiz Gonzaga:Q20",
        "logica",
        "dificil",
        "contagem_quadrados_grade_2x3",
        "Contagem total de quadrados de qualquer tamanho (1×1 e 2×2) contidos em uma grade retangular 2 × 3",
        "Quadrados 1×1: 2×3 = 6; quadrados 2×2: 1×2 = 2 => total = 8 quadrados.",
        "Grade quadriculada de 2 linhas por 3 colunas.",
        "Total de quadrados de todos os tamanhos presentes na grade.",
        "Contar tanto os 6 quadradinhos unitários quanto os 2 quadrados maiores de lado 2.",
        "Contando todos os quadrados na malha $2 \\times 3$",
        (
            "Em uma folha quadriculada, desenhou-se um retângulo formado por $2$ linhas e $3$ colunas de "
            "quadradinhos iguais ($2 \\times 3$). Contando tanto os quadradinhos pequenos ($1 \\times 1$) "
            "quanto os quadrados maiores ($2 \\times 2$) formados pela união deles, quantos quadrados existem "
            "ao todo nessa malha?"
        ),
        "Conte os $6$ quadradinhos $1 \\times 1$ e depois deslize uma janela $2 \\times 2$ para contar os quadrados maiores ($2$).",
        (
            "Há $2 \\times 3 = 6$ quadrados de tamanho $1 \\times 1$ e $2$ quadrados de tamanho $2 \\times 2$ "
            "(um à esquerda e outro à direita), totalizando $6 + 2 = 8$ quadrados.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (2 * 3) + (1 * 2)",
        "8",
        [("A", "$6$"), ("B", "$7$"), ("C", "$8$"), ("D", "$9$"), ("E", "$10$")],
        "C",
    )

    # 19 — Zumbi dos Palmares 2025 On-line Q01 — algebra — facil (Key D)
    add_item(
        19,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q01",
        "algebra",
        "facil",
        "expressao_raizes_quadradas_exatas",
        "Cálculo de √81 + √64 - √25 utilizando quadrados perfeitos",
        "9 + 8 - 5 = 12.",
        "Expressão numérica √81 + √64 - √25.",
        "Valor inteiro resultante.",
        "Extrair cada raiz separadamente (jamais somar os radicandos).",
        "Operações com raízes quadradas exatas",
        (
            "Para destravar o primeiro enigma de um jogo digital educativo, o jogador deve simplificar "
            "a expressão $\\sqrt{81} + \\sqrt{64} - \\sqrt{25}$. Qual número inteiro destrava o enigma?"
        ),
        "Calcule cada raiz separadamente: $\\sqrt{81} = 9$, $\\sqrt{64} = 8$ e $\\sqrt{25} = 5$.",
        (
            "Extraindo cada raiz quadrada exata: $9 + 8 - 5 = 17 - 5 = 12$.\n\n**Alternativa correta:** D."
        ),
        "import math\nCORRECT_LABEL = 'D'\nRESULT = math.isqrt(81) + math.isqrt(64) - math.isqrt(25)",
        "12",
        [("A", "$10$"), ("B", "$14$"), ("C", "$11$"), ("D", "$12$"), ("E", "$15$")],
        "D",
    )

    # 20 — Zumbi dos Palmares 2025 On-line Q02 — geometria — facil (Key E, SVG)
    add_item(
        20,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q02",
        "geometria",
        "facil",
        "equacao_angulos_opostos_vertice",
        "Resolução de 3x - 10° = 50° para dois ângulos opostos pelo vértice formados por retas concorrentes",
        "3x - 10 = 50 => 3x = 60 => x = 20°.",
        "Duas retas concorrentes com ângulos opostos pelo vértice medindo 3x - 10° e 50°.",
        "Valor da incógnita x em graus.",
        "Igualar as duas expressões pela congruência de ângulos opostos pelo vértice.",
        "Ângulos opostos pelo vértice no cruzamento",
        (
            "Duas trilhas retas cruzam-se em uma praça formando ângulos opostos pelo vértice que medem "
            "$3x - 10^\\circ$ e $50^\\circ$, conforme o diagrama. Qual é o valor de $x$?"
        ),
        "Ângulos opostos pelo vértice são sempre congruentes: monte e resolva a equação $3x - 10 = 50$.",
        (
            "Igualando os ângulos opostos pelo vértice: $3x - 10^\\circ = 50^\\circ \\implies 3x = 60^\\circ \\implies x = 20^\\circ$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (50 + 10) // 3",
        "20",
        [("A", "$15^\\circ$"), ("B", "$18^\\circ$"), ("C", "$25^\\circ$"), ("D", "$30^\\circ$"), ("E", "$20^\\circ$")],
        "E",
        figure=QuestionFigure(
            url=fig_20,
            alt="Duas retas cruzadas formando ângulos opostos pelo vértice de 3x menos 10 graus e 50 graus",
            caption="Retas concorrentes destacando os ângulos opostos pelo vértice.",
        ),
        figure_archetype="angulos_opostos_vertice_equacao",
    )

    # 21 — Zumbi dos Palmares 2025 On-line Q03 — logica — facil (Key A)
    add_item(
        21,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q03",
        "logica",
        "facil",
        "negacao_proposicao_nenhum_ensaio",
        "Negação lógica correta da proposição universal negativa 'Nenhum estudante faltou ao ensaio'",
        "¬(∀x ¬P(x)) ⇔ ∃x P(x): pelo menos um estudante faltou ao ensaio.",
        "Frase original: 'Nenhum estudante faltou ao ensaio'.",
        "Negação lógica exata dessa frase.",
        "Evitar o erro de negar 'nenhum' usando 'todos'.",
        "Negando a afirmação sobre o ensaio",
        (
            "O regente do coral escolar afirmou: *\"Nenhum estudante faltou ao ensaio de hoje.\"* "
            "Qual frase expressa corretamente a **negação lógica** da afirmação do regente?"
        ),
        "Para desmentir \"nenhum faltou\", não é preciso que *todos* tenham faltado: basta existir *ao menos um* que faltou.",
        (
            "A negação lógica de \"nenhum $A$ é $B$\" é \"pelo menos um $A$ é $B$\" (ou \"algum $A$ é $B$\"). "
            "Logo, a negação é: **\"Pelo menos um estudante faltou ao ensaio de hoje.\"**\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 'pelo_menos_um_faltou'",
        "pelo_menos_um_faltou",
        [
            ("A", "Pelo menos um estudante faltou ao ensaio de hoje."),
            ("B", "Todos os estudantes faltaram ao ensaio de hoje."),
            ("C", "A maioria dos estudantes faltou ao ensaio de hoje."),
            ("D", "Exatamente um estudante compareceu ao ensaio de hoje."),
            ("E", "Nenhum estudante compareceu ao ensaio de hoje."),
        ],
        "A",
    )

    # 22 — Zumbi dos Palmares 2025 On-line Q04 — probabilidade-estatistica — facil (Key B)
    add_item(
        22,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q04",
        "probabilidade-estatistica",
        "facil",
        "probabilidade_complementar_sacola_bolinhas",
        "Probabilidade de sortear uma bolinha que não seja amarela em uma sacola com 3 verdes, 5 amarelas e 2 brancas",
        "Total = 10; não amarelas = 3 + 2 = 5 => P = 5/10 = 1/2 (50%).",
        "Sacola com 3 bolinhas verdes, 5 amarelas e 2 brancas.",
        "Chance percentual de retirar uma bolinha que não seja amarela.",
        "Somar os casos favoráveis (verdes + brancas = 5) ou usar 100% - 50%.",
        "Sorteio de bolinhas na sacola colorida",
        (
            "Uma sacola opaca guarda $3$ bolinhas verdes, $5$ bolinhas amarelas e $2$ bolinhas brancas, "
            "todas idênticas no tamanho. Retirando uma bolinha sem olhar, que porcentagem corresponde à chance "
            "de ela **não** ser amarela?"
        ),
        "Conte quantas bolinhas existem no total ($3 + 5 + 2 = 10$) e quantas delas não são amarelas ($3 + 2 = 5$).",
        (
            "Há $10$ bolinhas ao todo, das quais $3 + 2 = 5$ não são amarelas. "
            "Logo, a probabilidade é $\\dfrac{5}{10} = 50\\%$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = ((3 + 2) * 100) // (3 + 5 + 2)",
        "50",
        [("A", "$30\\%$"), ("B", "$50\\%$"), ("C", "$40\\%$"), ("D", "$60\\%$"), ("E", "$20\\%$")],
        "B",
    )

    # 23 — Zumbi dos Palmares 2025 On-line Q05 — teoria-dos-numeros — facil (Key C)
    add_item(
        23,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q05",
        "teoria-dos-numeros",
        "facil",
        "fatoracao_prima_completa_84",
        "Decomposição canônica do número 84 exclusivamente em fatores primos (2² × 3 × 7)",
        "84 = 4 × 21 = 2² × 3 × 7.",
        "Inteiro composto 84.",
        "Escrita correta da fatoração prima de 84.",
        "Garantir que todos os fatores exibidos sejam primos (eliminando 4 × 21 ou 2 × 6 × 7).",
        "Decomposição de $84$ em fatores primos",
        (
            "Qual das multiplicações abaixo apresenta a decomposição completa do número $84$ usando "
            "**exclusivamente fatores primos**?"
        ),
        "Divida $84$ sucessivamente pelos menores primos: $84 \\div 2 = 42$, $42 \\div 2 = 21$, $21 \\div 3 = 7$, $7 \\div 7 = 1$.",
        (
            "Fatorando $84$: $84 = 2 \\times 42 = 2 \\times 2 \\times 21 = 2^2 \\times 3 \\times 7$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (2**2) * 3 * 7",
        "84",
        [
            ("A", "$4 \\times 3 \\times 7$"),
            ("B", "$2 \\times 3^2 \\times 7$"),
            ("C", "$2^2 \\times 3 \\times 7$"),
            ("D", "$2^3 \\times 3 \\times 7$"),
            ("E", "$2 \\times 6 \\times 7$"),
        ],
        "C",
    )

    # 24 — Zumbi dos Palmares 2025 On-line Q06 — algebra — facil (Key D)
    add_item(
        24,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q06",
        "algebra",
        "facil",
        "produto_notavel_quadrado_soma_32",
        "Cálculo mental de 32² aplicando o quadrado da soma (30 + 2)² = 30² + 2·30·2 + 2²",
        "900 + 120 + 4 = 1.024.",
        "Expressão (30 + 2)² para calcular 32².",
        "Valor exato de 32².",
        "Incluir o termo central 2ab = 120 (evitando o erro clássico 30² + 2² = 904).",
        "Cálculo mental de $32^2$ por produto notável",
        (
            "Para calcular $32^2$ mentalmente, uma aluna escreveu $(30 + 2)^2$ e aplicou o quadrado da soma "
            "$a^2 + 2ab + b^2$. Qual resultado exato ela obteve?"
        ),
        "Não esqueça o termo do meio $2ab$: $30^2 + 2 \\cdot 30 \\cdot 2 + 2^2 = 900 + 120 + 4$.",
        (
            "Expandindo $(30 + 2)^2 = 30^2 + 2(30)(2) + 2^2 = 900 + 120 + 4 = 1\\,024$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (30 + 2)**2",
        "1024",
        [("A", "$904$"), ("B", "$964$"), ("C", "$1\\,004$"), ("D", "$1\\,024$"), ("E", "$1\\,044$")],
        "D",
    )

    # 25 — Zumbi dos Palmares 2025 On-line Q07 — algebra — facil (Key E)
    add_item(
        25,
        "mandacaru:2025:On-line:Zumbi dos Palmares:Q07",
        "algebra",
        "facil",
        "equacao_primeiro_grau_incognita_dois_lados",
        "Resolução da equação linear 5x - 12 = 2x + 9 isolando a incógnita x",
        "5x - 2x = 9 + 12 => 3x = 21 => x = 7.",
        "Equação linear 5x - 12 = 2x + 9.",
        "Raiz única x da equação.",
        "Transpor 2x e -12 invertendo corretamente os sinais.",
        "Resolução de equação linear com $x$ nos dois membros",
        (
            "Na equação do $1^\\circ$ grau $5x - 12 = 2x + 9$, isolando a incógnita $x$ em um dos membros, "
            "obtém-se como solução única:"
        ),
        "Subtraia $2x$ dos dois lados e some $12$ aos dois lados, obtendo $3x = 21$.",
        (
            "Transpondo os termos: $5x - 2x = 9 + 12 \\implies 3x = 21 \\implies x = 7$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (9 + 12) // (5 - 2)",
        "7",
        [("A", "$3$"), ("B", "$5$"), ("C", "$6$"), ("D", "$9$"), ("E", "$7$")],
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
