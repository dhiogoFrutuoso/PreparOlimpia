"""Gera o lote mandacaru_b4 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b4"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_palco_trapezoidal() -> str:
    """Ilustração contextualizada: palco trapezoidal com bases 14 m e 6 m e altura 5 m."""
    svg = EditorialSvg(
        380,
        230,
        aria_label="Planta de um palco em formato de trapézio com base inferior de 14 metros, base superior de 6 metros e altura perpendicular de 5 metros",
        bg=T["bg"],
    )
    # Escala 1 m = 18 px -> base 14 m = 252 px (x=64..316), base 6 m = 108 px (x=136..244), h = 90 px (y=172..82)
    pA, pB, pC, pD = (64.0, 172.0), (316.0, 172.0), (244.0, 82.0), (136.0, 82.0)
    svg.polygon([pA, pB, pC, pD], fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.5)
    # Altura tracejada
    svg.line(pD[0], pD[1], pD[0], pA[1], stroke=T["crimson"], stroke_width=2.0, dash="5,4")
    ra = 10.0
    svg.line(pD[0] + ra, pA[1], pD[0] + ra, pA[1] - ra, stroke=T["crimson"], stroke_width=1.4)
    svg.line(pD[0], pA[1] - ra, pD[0] + ra, pA[1] - ra, stroke=T["crimson"], stroke_width=1.4)

    svg.text(190.0, 68.0, "b = 6 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(190.0, 198.0, "B = 14 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pD[0] + 10, (pD[1] + pA[1]) / 2 + 4, "h = 5 m", size=13, weight=700, fill=T["crimson"])

    fname = "mandacaru-b4-01-palco-trapezoidal.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_mesa_hexagonal() -> str:
    """Ilustração contextualizada: tampo hexagonal regular com cada lado medindo 30 cm."""
    svg = EditorialSvg(
        340,
        240,
        aria_label="Tampo de mesa em formato de hexágono regular com seis lados iguais medindo 30 centímetros cada",
        bg=T["bg"],
    )
    cx, cy, R = 170.0, 118.0, 78.0
    pts = [
        (cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)))
        for a in range(0, 360, 60)
    ]
    svg.polygon(pts, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.6)
    svg.text(cx, cy + 5, "6 lados iguais", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(cx, cy - R - 10, "30 cm", size=13, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(cx, cy + R + 24, "Tampo hexagonal (lado = 30 cm)", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b4-05-mesa-hexagonal.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_tapete_retalhos() -> str:
    """Ilustração contextualizada: tapete quadrado 3x3 de retalhos coloridos de 20 cm cada."""
    svg = EditorialSvg(
        320,
        250,
        aria_label="Tapete quadrado de retalhos dividido em grade 3 por 3 com nove quadrados coloridos de 20 cm de lado cada",
        bg=T["bg"],
    )
    x0, y0, cell = 88.0, 40.0, 48.0
    palette = [T["sun_soft"], T["cactus_soft"], T["terracotta_soft"], T["sky_soft"]]
    for r in range(3):
        for c in range(3):
            fill = palette[(r * 3 + c) % len(palette)]
            svg.rect(x0 + c * cell, y0 + r * cell, cell, cell, fill=fill, stroke=T["ink"], stroke_width=1.8)

    svg.text(x0 + cell / 2, y0 - 10, "20 cm", size=12, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(x0 - 10, y0 + cell / 2 + 4, "20 cm", size=12, weight=700, fill=T["crimson"], anchor="end")
    svg.text(x0 + 1.5 * cell, y0 + 3 * cell + 28, "Tapete 3 × 3 retalhos", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b4-14-tapete-retalhos.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_triangulo_forro() -> str:
    """Ilustração contextualizada: instrumento musical triângulo de forró com três lados de 18 cm."""
    svg = EditorialSvg(
        320,
        240,
        aria_label="Instrumento musical triângulo de forró com os três lados congruentes medindo 18 centímetros cada",
        bg=T["bg"],
    )
    pA, pB, pC = (76.0, 186.0), (244.0, 186.0), (160.0, 42.0)
    svg.polygon([pA, pB, pC], fill=T["sun_soft"], fill_opacity=0.65, stroke=T["ink"], stroke_width=4.0)
    # Baqueta metálica ilustrativa ao lado
    svg.line(238, 60, 286, 134, stroke=T["terracotta"], stroke_width=3.2)

    svg.text(160.0, 212.0, "18 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(102.0, 108.0, "18 cm", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(218.0, 108.0, "18 cm", size=13, weight=700, fill=T["ink"])

    fname = "mandacaru-b4-18-triangulo-forro.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_01 = build_svg_palco_trapezoidal()
    fig_05 = build_svg_mesa_hexagonal()
    fig_14 = build_svg_tapete_retalhos()
    fig_18 = build_svg_triangulo_forro()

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

    # 01 — Zumbi dos Palmares Q17 — geometria — dificil (Key A, SVG)
    add_item(
        1,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q17",
        "geometria",
        "dificil",
        "area_palco_trapezoidal_sao_joao",
        "Cálculo da área de um palco trapezoidal de bases 14 m e 6 m e altura 5 m",
        "A = (B + b)·h / 2 = (14 + 6)·5 / 2 = 20·5 / 2 = 50 m².",
        "Trapézio com base maior 14 m, base menor 6 m e altura perpendicular 5 m.",
        "Superfície do tablado do palco em m².",
        "Aplicar a fórmula da área do trapézio usando a média das bases (10 m) vezes a altura (5 m).",
        "Tablado trapezoidal para o festival de forró",
        (
            "Para as apresentações de sanfona na praça, os carpinteiros montaram um tablado trapezoidal com "
            "frente de $14\\,\\text{m}$, fundo paralelo de $6\\,\\text{m}$ e profundidade perpendicular de "
            "$5\\,\\text{m}$, conforme a planta. Qual medida de superfície esse tablado ocupa?"
        ),
        "Some as duas bases paralelas ($14 + 6 = 20\\,\\text{m}$), multiplique pela altura ($5\\,\\text{m}$) e divida por $2$.",
        (
            "Aplicando a área do trapézio:\n"
            "$$A = \\frac{(14 + 6) \\times 5}{2} = \\frac{20 \\times 5}{2} = 50\\,\\text{m}^2.$$\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (14 + 6) * 5 // 2",
        "50",
        [("A", "$50\\,\\text{m}^2$"), ("B", "$40\\,\\text{m}^2$"), ("C", "$70\\,\\text{m}^2$"), ("D", "$100\\,\\text{m}^2$"), ("E", "$45\\,\\text{m}^2$")],
        "A",
        figure=QuestionFigure(
            url=fig_01,
            alt="Palco trapezoidal com base maior 14 m, base menor 6 m e altura 5 m",
            caption="Planta do palco trapezoidal com bases 14 m e 6 m e altura 5 m.",
        ),
        figure_archetype="trapezio_area_palco",
    )

    # 02 — Zumbi dos Palmares Q18 — logica — dificil (Key B)
    add_item(
        2,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q18",
        "logica",
        "dificil",
        "enigma_tres_baus_uma_etiqueta_verdadeira",
        "Identificação do baú com a medalha entre três opções (Verde, Azul, Amarelo) quando exatamente uma etiqueta diz a verdade",
        "Testando os 3 casos: só quando a medalha está no Azul há exatamente 1 etiqueta verdadeira (a do Amarelo).",
        "Três baús (Verde, Azul, Amarelo); etiquetas: Verde='Está aqui', Azul='Não está aqui', Amarelo='Não está no Verde'; exatamente 1 verdadeira.",
        "Qual baú guarda a medalha.",
        "Testar sistematicamente cada uma das três hipóteses contando quantas etiquetas ficam verdadeiras.",
        "O desafio das etiquetas nos três baús",
        (
            "Na etapa final da gincana, uma chave dourada foi escondida em apenas um de três baús — **Verde**, "
            "**Azul** ou **Amarelo** — e **exatamente uma** das três etiquetas abaixo diz a verdade:\n"
            "- Baú Verde: *\"A chave dourada está dentro.\"*\n"
            "- Baú Azul: *\"Este baú está vazio.\"*\n"
            "- Baú Amarelo: *\"O Baú Verde está vazio.\"*\n\n"
            "Em qual baú a chave dourada está guardada?"
        ),
        "Teste as três possibilidades (Verde, Azul, Amarelo) e verifique em qual delas o total de frases verdadeiras é exatamente $1$.",
        (
            "Testando cada hipótese:\n"
            "- No **Verde**: Verde (V), Azul (V), Amarelo (F) $\\to 2$ verdadeiras (descartado).\n"
            "- No **Azul**: Verde (F), Azul (F), Amarelo (V) $\\to$ **exatamente $1$ verdadeira** (válido!).\n"
            "- No **Amarelo**: Verde (F), Azul (V), Amarelo (V) $\\to 2$ verdadeiras (descartado).\n"
            "Logo, a medalha está no **Baú Azul**.\n\n**Alternativa correta:** B."
        ),
        "sols = [b for b in ('Verde','Azul','Amarelo') if ((b=='Verde') + (b!='Azul') + (b!='Verde')) == 1]\nCORRECT_LABEL = 'B'\nRESULT = sols[0]",
        "Azul",
        [("A", "Baú Verde"), ("B", "Baú Azul"), ("C", "Baú Amarelo"), ("D", "Não é possível determinar"), ("E", "Em nenhum dos três")],
        "B",
    )

    # 03 — Zumbi dos Palmares Q19 — probabilidade-estatistica — dificil (Key C)
    add_item(
        3,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q19",
        "probabilidade-estatistica",
        "dificil",
        "probabilidade_roleta_12_setores_primos",
        "Probabilidade de o ponteiro de uma roleta com 12 setores iguais (1 a 12) parar em um número primo",
        "Primos em {1..12} = {2, 3, 5, 7, 11} (5 casos; lembrando que 1 não é primo) => P = 5/12.",
        "Roleta circular dividida em 12 setores congruentes numerados de 1 a 12.",
        "Probabilidade exata de sortear um número primo em um giro.",
        "Evitar o erro clássico de classificar o número 1 como primo (que daria 6/12 = 1/2).",
        "Roleta numerada e números primos",
        (
            "Em uma quermesse escolar, uma roleta circular foi dividida em $12$ setores congruentes marcados "
            "de $1$ até $12$. Ao acionar o ponteiro para um giro livre, qual fração irredutível corresponde "
            "à probabilidade de sortear um número **primo**?"
        ),
        "Conte os primos de $1$ a $12$ ($2, 3, 5, 7$ e $11$), lembrando que $1$ **não** é primo.",
        (
            "Entre os $12$ setores equiprováveis, exatamente $5$ exibem números primos ($2, 3, 5, 7$ e $11$; "
            "o número $1$ possui apenas um divisor e não é primo). Logo, $P = \\dfrac{5}{12}$.\n\n"
            "**Alternativa correta:** C."
        ),
        "import sympy as sp\nfrom fractions import Fraction\nfav = sum(1 for n in range(1, 13) if sp.isprime(n))\nCORRECT_LABEL = 'C'\nRESULT = Fraction(fav, 12)",
        "5/12",
        [("A", "$\\dfrac{1}{2}$"), ("B", "$\\dfrac{1}{3}$"), ("C", "$\\dfrac{5}{12}$"), ("D", "$\\dfrac{7}{12}$"), ("E", "$\\dfrac{1}{4}$")],
        "C",
    )

    # 04 — Zumbi dos Palmares Q20 — algebra — dificil (Key D)
    add_item(
        4,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q20",
        "algebra",
        "dificil",
        "variacao_percentual_producao_ceramica",
        "Crescimento percentual da produção mensal de peças de cerâmica de 80 unidades em março para 100 em abril",
        "(100 - 80) / 80 = 20 / 80 = 1/4 = 25%.",
        "Produção inicial de 80 peças em março e final de 100 peças em abril.",
        "Taxa percentual de aumento de março para abril.",
        "Dividir o aumento (20) pela base inicial (80), evitando o erro de responder 20%.",
        "Crescimento percentual na olaria",
        (
            "Uma pequena olaria no interior de Pernambuco produziu $80$ moringas de barro em março e ampliou "
            "sua produção para $100$ moringas em abril. Em quantos por cento a produção mensal aumentou de "
            "março para abril?"
        ),
        "Divida o aumento absoluto ($100 - 80 = 20$) pela produção inicial ($80$) e transforme em porcentagem.",
        (
            "O aumento foi de $20$ moringas sobre a base inicial de $80$: "
            "$\\dfrac{20}{80} = \\dfrac{1}{4} = 25\\%$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = ((100 - 80) * 100) // 80",
        "25",
        [("A", "$20\\%$"), ("B", "$15\\%$"), ("C", "$30\\%$"), ("D", "$25\\%$"), ("E", "$40\\%$")],
        "D",
    )

    # 05 — Cajuína Presencial Q01 — geometria — facil (Key E, SVG)
    add_item(
        5,
        "mandacaru:2026:Presencial:Cajuína:Q01",
        "geometria",
        "facil",
        "perimetro_tampo_mesa_hexagonal",
        "Perímetro de um tampo de mesa em hexágono regular com cada lado medindo 30 cm",
        "6 lados × 30 cm = 180 cm.",
        "Tampo hexagonal com 6 lados iguais de 30 cm.",
        "Comprimento total da fita de acabamento ao redor da mesa.",
        "Multiplicar os 6 lados do hexágono por 30 cm.",
        "Acabamento na borda da mesa hexagonal",
        (
            "Um marceneiro fez uma mesinha de centro com tampo em formato de hexágono regular, em que cada "
            "um dos seis lados mede $30\\,\\text{cm}$, segundo o esquema anexo. De quantos centímetros de fita de "
            "borda ele precisa para revestir toda a volta da mesa?"
        ),
        "Multiplique o número de lados do hexágono ($6$) pela medida de cada lado ($30\\,\\text{cm}$).",
        (
            "O contorno da mesa hexagonal mede $6 \\times 30 = 180\\,\\text{cm}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 6 * 30",
        "180",
        [("A", "$120\\,\\text{cm}$"), ("B", "$150\\,\\text{cm}$"), ("C", "$210\\,\\text{cm}$"), ("D", "$90\\,\\text{cm}$"), ("E", "$180\\,\\text{cm}$")],
        "E",
        figure=QuestionFigure(
            url=fig_05,
            alt="Tampo hexagonal regular com seis lados iguais de 30 cm cada",
            caption="Tampo hexagonal com seis arestas congruentes de 30 cm.",
        ),
        figure_archetype="hexagono_perimetro_mesa",
    )

    # 06 — Cajuína Presencial Q02 — logica — facil (Key A)
    add_item(
        6,
        "mandacaru:2026:Presencial:Cajuína:Q02",
        "logica",
        "facil",
        "padrao_sementes_colar_artesanal",
        "Contagem de sementes vermelhas nas 15 primeiras contas de um colar no padrão V-V-B-V-V-B...",
        "15 contas = 5 blocos completos de (2 vermelhas + 1 branca) => 5 × 2 = 10 sementes vermelhas.",
        "Sequência periódica de 3 sementes (2 vermelhas, 1 branca) repetida até 15 sementes.",
        "Quantidade total de sementes vermelhas.",
        "Agrupar as 15 contas em 5 trios idênticos.",
        "Padrão de sementes no colar artesanal",
        (
            "Para montar um colar de sementes, Nina enfileira sempre $2$ sementes vermelhas seguidas de "
            "$1$ semente branca, repetindo o ritmo: *vermelha, vermelha, branca, vermelha, vermelha, branca...* "
            "Entre as $15$ primeiras sementes do colar, quantas são vermelhas?"
        ),
        "Cada grupinho completo tem $3$ sementes ($2$ vermelhas e $1$ branca); veja quantos grupinhos de $3$ cabem em $15$.",
        (
            "Em $15$ sementes cabem exatamente $\\dfrac{15}{3} = 5$ blocos completos. Como cada bloco contém "
            "$2$ sementes vermelhas, há $5 \\times 2 = 10$ sementes vermelhas.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (15 // 3) * 2",
        "10",
        [("A", "$10$"), ("B", "$8$"), ("C", "$9$"), ("D", "$11$"), ("E", "$12$")],
        "A",
    )

    # 07 — Cajuína Presencial Q03 — algebra — facil (Key B)
    add_item(
        7,
        "mandacaru:2026:Presencial:Cajuína:Q03",
        "algebra",
        "facil",
        "bolinhos_macaxeira_bandejas_subtracao",
        "Bolinhos levados para a festa após assar 4 bandejas de 9 bolinhos de macaxeira e reservar 11 em casa",
        "4 × 9 = 36 bolinhos assados; 36 - 11 = 25 bolinhos levados à festa.",
        "4 bandejas × 9 bolinhos cada; 11 reservados em casa.",
        "Quantidade de bolinhos levados para a festa.",
        "Multiplicar 4 × 9 e subtrair 11.",
        "Bolinhos de macaxeira para o arraial",
        (
            "Tia Rosa preparou $4$ bandejas com $9$ bolinhos de macaxeira em cada bandeja. Antes de sair "
            "para o arraial da escola, ela separou $11$ bolinhos para deixar em casa. Quantos bolinhos ela "
            "levou para o arraial?"
        ),
        "Multiplique $4 \\times 9$ para saber quantos bolinhos foram assados e subtraia os $11$ que ficaram em casa.",
        (
            "Ao todo foram assados $4 \\times 9 = 36$ bolinhos. Descontando os $11$ reservados, "
            "Tia Rosa levou $36 - 11 = 25$ bolinhos.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 4 * 9 - 11",
        "25",
        [("A", "$23$"), ("B", "$25$"), ("C", "$27$"), ("D", "$24$"), ("E", "$29$")],
        "B",
    )

    # 08 — Cajuína Presencial Q04 — logica — facil (Key C)
    add_item(
        8,
        "mandacaru:2026:Presencial:Cajuína:Q04",
        "logica",
        "facil",
        "contagem_inclusiva_paginas_lidas_livro",
        "Contagem inclusiva de páginas lidas desde a página 20 até o final da página 31",
        "31 - 20 + 1 = 12 páginas lidas (incluindo tanto a página 20 quanto a página 31).",
        "Leitura contínua da página 20 até o fim da página 31.",
        "Total de páginas lidas hoje.",
        "Evitar o erro de apenas subtrair 31 - 20 = 11 sem incluir a página inicial 20.",
        "Contando páginas lidas no livro do sertão",
        (
            "Rafaela está lendo um livro ilustrado de contos do sertão. Ontem ela terminou na página $19$, "
            "e hoje leu desde o início da página $20$ até o fim da página $31$. Quantas páginas Rafaela leu hoje?"
        ),
        "Ao contar da página $20$ até a $31$ incluindo as duas pontas, faça $31 - 20 + 1$ (ou $31 - 19$).",
        (
            "Como Rafaela já havia lido $19$ páginas e chegou ao fim da página $31$, hoje ela leu "
            "$31 - 19 = 12$ páginas.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 31 - 20 + 1",
        "12",
        [("A", "$10$"), ("B", "$11$"), ("C", "$12$"), ("D", "$13$"), ("E", "$14$")],
        "C",
    )

    # 09 — Cajuína Presencial Q05 — combinatoria — facil (Key D)
    add_item(
        9,
        "mandacaru:2026:Presencial:Cajuína:Q05",
        "combinatoria",
        "facil",
        "sorvetes_frutas_regionais_combinacoes",
        "Combinações de 1 bola de sorvete regional (4 sabores) com 1 tipo de casquinha (2 opções)",
        "4 × 2 = 8 opções diferentes.",
        "4 sabores (mangaba, seriguela, graviola, cupuaçu) e 2 casquinhas (tradicional ou trufada).",
        "Quantidade de sorvetes simples distintos possíveis.",
        "Multiplicar 4 opções de sabor por 2 opções de casquinha.",
        "Sorvetes de frutas regionais na praça",
        (
            "Uma sorveteria artesanal oferece $4$ sabores de frutas regionais (mangaba, seriguela, graviola "
            "e cupuaçu) e $2$ tipos de casquinha (tradicional ou trufada). Quantos sorvetes diferentes de "
            "uma única bola podem ser montados?"
        ),
        "Cada um dos $4$ sabores pode ser servido em $2$ tipos de casquinha: multiplique $4 \\times 2$.",
        (
            "Pelo princípio multiplicativo, existem $4 \\times 2 = 8$ sorvetes distintos.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 4 * 2",
        "8",
        [("A", "$4$"), ("B", "$6$"), ("C", "$10$"), ("D", "$8$"), ("E", "$12$")],
        "D",
    )

    # 10 — Cajuína Presencial Q06 — probabilidade-estatistica — facil (Key E)
    add_item(
        10,
        "mandacaru:2026:Presencial:Cajuína:Q06",
        "probabilidade-estatistica",
        "facil",
        "comparacao_dados_emprestimos_biblioteca",
        "Diferença entre livros retirados pela Turma C (15) e pela Turma B (8) na biblioteca escolar",
        "15 - 8 = 7 livros a mais.",
        "Registros por turma: Turma A (12), Turma B (8), Turma C (15), Turma D (10).",
        "Quantos livros a Turma C retirou a mais em relação à Turma B.",
        "Selecionar exatamente as duas turmas pedidas e calcular a diferença.",
        "Empréstimos por turma na biblioteca",
        (
            "O caderno da biblioteca escolar registrou os livros retirados em uma semana por quatro turmas: "
            "Turma A ($12$ livros), Turma B ($8$ livros), Turma C ($15$ livros) e Turma D ($10$ livros). "
            "Quantos livros a Turma C retirou a mais em comparação à Turma B?"
        ),
        "Localize apenas os valores da Turma C ($15$) e da Turma B ($8$) e faça a subtração.",
        (
            "Subtraindo os empréstimos da Turma B ($8$) dos da Turma C ($15$), temos $15 - 8 = 7$ livros a mais.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 15 - 8",
        "7",
        [("A", "$3$"), ("B", "$5$"), ("C", "$6$"), ("D", "$8$"), ("E", "$7$")],
        "E",
    )

    # 11 — Cajuína Presencial Q07 — algebra — facil (Key A)
    add_item(
        11,
        "mandacaru:2026:Presencial:Cajuína:Q07",
        "algebra",
        "facil",
        "troco_lanche_padaria_dois_itens",
        "Troco de R$ 20 após comprar 2 sucos de maracujá (R$ 6 cada) e 1 pão de queijo (R$ 5)",
        "2 × 6 + 5 = 17 reais => troco = 20 - 17 = R$ 3.",
        "2 sucos de R$ 6 + 1 pão de queijo de R$ 5; pagamento com R$ 20.",
        "Troco recebido por Lucas.",
        "Somar o valor dos dois itens antes de subtrair de 20.",
        "Lanche na padaria da esquina",
        (
            "Na padaria perto da escola, Lucas comprou $2$ copos de suco de maracujá por $\\text{R\\$}\\,6$ "
            "cada e $1$ pão de queijo por $\\text{R\\$}\\,5$. Se ele pagou com uma cédula de $\\text{R\\$}\\,20$, "
            "quanto recebeu de troco?"
        ),
        "Some primeiro o gasto total ($2 \\times 6 + 5 = 17$) e depois subtraia de $20$.",
        (
            "Os sucos custaram $2 \\times 6 = \\text{R\\$}\\,12$; com o pão de queijo de $\\text{R\\$}\\,5$, "
            "o total foi $\\text{R\\$}\\,17$. O troco foi $20 - 17 = \\text{R\\$}\\,3$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 20 - (2 * 6 + 5)",
        "3",
        [("A", "$\\text{R\\$}\\,3$"), ("B", "$\\text{R\\$}\\,4$"), ("C", "$\\text{R\\$}\\,5$"), ("D", "$\\text{R\\$}\\,2$"), ("E", "$\\text{R\\$}\\,6$")],
        "A",
    )

    # 12 — Cajuína Presencial Q08 — logica — medio (Key B)
    add_item(
        12,
        "mandacaru:2026:Presencial:Cajuína:Q08",
        "logica",
        "medio",
        "ordenacao_alturas_quatro_amigos",
        "Identificação da criança mais baixa entre Davi, Enzo, Flora e Gabi por relações de altura",
        "Flora < Enzo < Davi < Gabi => Flora é a mais baixa.",
        "Davi > Enzo, Flora < Enzo e Gabi é a mais alta dos quatro.",
        "Quem é a pessoa mais baixa do grupo.",
        "Encadear as comparações em ordem crescente: Flora < Enzo < Davi < Gabi.",
        "Fila por ordem de altura no recreio",
        (
            "Quatro colegas — Davi, Enzo, Flora e Gabi — compararam suas alturas na aula de Educação Física. "
            "Sabe-se que Davi é mais alto que Enzo, Flora é mais baixa que Enzo e Gabi é a mais alta dos quatro. "
            "Qual dos quatro colegas tem a menor estatura?"
        ),
        "Ordene do mais baixo ao mais alto: Flora está abaixo de Enzo, que está abaixo de Davi, e Gabi está no topo.",
        (
            "A ordenação crescente de alturas é: **Flora** $\\lt$ Enzo $\\lt$ Davi $\\lt$ Gabi. "
            "Logo, **Flora** é a mais baixa.\n\n**Alternativa correta:** B."
        ),
        "ordem = ['Flora', 'Enzo', 'Davi', 'Gabi']\nCORRECT_LABEL = 'B'\nRESULT = ordem[0]",
        "Flora",
        [("A", "Enzo"), ("B", "Flora"), ("C", "Davi"), ("D", "Gabi"), ("E", "Empate entre Enzo e Flora")],
        "B",
    )

    # 13 — Cajuína Presencial Q09 — algebra — medio (Key C)
    add_item(
        13,
        "mandacaru:2026:Presencial:Cajuína:Q09",
        "algebra",
        "medio",
        "fracoes_metade_terco_adesivos_aves",
        "Adesivos restantes de um pacote com 36 unidades após usar metade no caderno e doar um terço do total inicial",
        "Metade de 36 = 18; um terço de 36 = 12 => restam 36 - 18 - 12 = 6 adesivos.",
        "36 adesivos iniciais; uso de 1/2 e doação de 1/3 do total inicial.",
        "Quantidade de adesivos que restaram com Helena.",
        "Calcular ambas as frações sobre o total inicial de 36.",
        "Coleção de adesivos de aves do Nordeste",
        (
            "Helena ganhou uma cartela com $36$ adesivos de aves do Nordeste. Ela colou exatamente a metade "
            "em seu caderno e presenteou sua irmã com um terço da cartela inicial. Quantos adesivos ainda "
            "ficaram na cartela de Helena?"
        ),
        "Calcule metade de $36$ ($18$) e um terço de $36$ ($12$), some os dois e subtraia de $36$.",
        (
            "Helena usou $\\dfrac{36}{2} = 18$ adesivos e deu $\\dfrac{36}{3} = 12$ adesivos, totalizando "
            "$30$ adesivos. Sobraram $36 - 30 = 6$ adesivos.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 36 - 36 // 2 - 36 // 3",
        "6",
        [("A", "$4$"), ("B", "$8$"), ("C", "$6$"), ("D", "$9$"), ("E", "$12$")],
        "C",
    )

    # 14 — Cajuína Presencial Q10 — geometria — medio (Key D, SVG)
    add_item(
        14,
        "mandacaru:2026:Presencial:Cajuína:Q10",
        "geometria",
        "medio",
        "perimetro_tapete_3x3_retalhos_20cm",
        "Perímetro externo de um tapete quadrado composto por 3 × 3 retalhos quadrados de 20 cm de lado",
        "Cada lado do tapete tem 3 × 20 = 60 cm => perímetro = 4 × 60 = 240 cm.",
        "Grade 3 × 3 de retalhos quadrados de 20 cm de lado.",
        "Perímetro total externo do tapete.",
        "Obter o lado total (60 cm) e multiplicar pelos 4 lados do tapete (não somar os perímetros internos).",
        "Contorno do tapete de retalhos",
        (
            "Vovó Zefa montou um tapete quadrado costurando $9$ retalhos coloridos em $3$ fileiras de $3$, "
            "tendo cada retalho aresta de $20\\,\\text{cm}$. Qual é a extensão total da borda externa ao "
            "redor do tapete inteiro?"
        ),
        "Cada borda do tapete reúne $3$ retalhos de $20\\,\\text{cm}$ ($60\\,\\text{cm}$ por lado); multiplique pelos $4$ lados do quadrado.",
        (
            "Cada lado do tapete mede $3 \\times 20 = 60\\,\\text{cm}$. Logo, o contorno externo completo mede "
            "$4 \\times 60 = 240\\,\\text{cm}$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 4 * (3 * 20)",
        "240",
        [("A", "$180\\,\\text{cm}$"), ("B", "$200\\,\\text{cm}$"), ("C", "$360\\,\\text{cm}$"), ("D", "$240\\,\\text{cm}$"), ("E", "$120\\,\\text{cm}$")],
        "D",
        figure=QuestionFigure(
            url=fig_14,
            alt="Tapete quadrado 3 por 3 feito de nove retalhos quadrados de 20 cm de lado",
            caption="Tapete de retalhos formado por 3 × 3 quadrados de 20 cm de lado.",
        ),
        figure_archetype="malha_3x3_perimetro_tapete",
    )

    # 15 — Cajuína Presencial Q11 — geometria — medio (Key E)
    add_item(
        15,
        "mandacaru:2026:Presencial:Cajuína:Q11",
        "geometria",
        "medio",
        "arestas_cubo_madeira_brinquedo",
        "Contagem de arestas de um cubo maciço de madeira usado em jogo pedagógico",
        "Um cubo possui 4 arestas na base superior, 4 na base inferior e 4 verticais => 12 arestas.",
        "Sólido geométrico em formato de cubo.",
        "Número total de arestas do cubo.",
        "Distinguir faces (6), vértices (8) e arestas (12).",
        "Arestas de um cubo de madeira",
        (
            "Na oficina de brinquedos educativos, cada estudante recebeu um bloquinho de madeira em formato de "
            "**cubo** e pintou de vermelho apenas as quinas retas (arestas) que ligam os vértices. Quantas "
            "arestas cada bloquinho cúbico possui ao todo?"
        ),
        "Conte $4$ arestas na tampa de cima, $4$ na base de baixo e $4$ arestas verticais ligando as duas bases.",
        (
            "Um cubo tem $4$ arestas superiores, $4$ inferiores e $4$ verticais, totalizando $12$ arestas "
            "(além de $6$ faces e $8$ vértices).\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 12",
        "12",
        [("A", "$6$"), ("B", "$8$"), ("C", "$10$"), ("D", "$16$"), ("E", "$12$")],
        "E",
    )

    # 16 — Cajuína Presencial Q12 — geometria — medio (Key A)
    add_item(
        16,
        "mandacaru:2026:Presencial:Cajuína:Q12",
        "geometria",
        "medio",
        "dobradura_folha_retangular_perimetro",
        "Perímetro de uma folha retangular de 24 cm × 16 cm após ser dobrada ao meio reduzindo o lado de 24 cm para 12 cm",
        "Novas dimensões: 12 cm × 16 cm => perímetro = 2·(12 + 16) = 56 cm.",
        "Folha 24 cm × 16 cm dobrada ao meio no sentido do maior lado.",
        "Perímetro da folha dobrada.",
        "Recalcular o perímetro com as novas dimensões (não dividir o perímetro original por 2).",
        "Contorno do tecido após dobra central",
        (
            "Um tecido de chita mede $24\\,\\text{cm}$ por $16\\,\\text{cm}$. Uma costureira dobra esse tecido "
            "ao meio de modo que o lado de $24\\,\\text{cm}$ passa a medir $12\\,\\text{cm}$ e o outro lado "
            "permanece com $16\\,\\text{cm}$. Quanto mede a soma das quatro bordas do tecido dobrado?"
        ),
        "A folha dobrada passa a medir $12\\,\\text{cm}$ por $16\\,\\text{cm}$; some os quatro lados desse novo retângulo.",
        (
            "O retângulo dobrado tem lados $12\\,\\text{cm}$ e $16\\,\\text{cm}$. Seu perímetro vale "
            "$2 \\times (12 + 16) = 2 \\times 28 = 56\\,\\text{cm}$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 2 * (24 // 2 + 16)",
        "56",
        [("A", "$56\\,\\text{cm}$"), ("B", "$40\\,\\text{cm}$"), ("C", "$48\\,\\text{cm}$"), ("D", "$64\\,\\text{cm}$"), ("E", "$52\\,\\text{cm}$")],
        "A",
    )

    # 17 — Cajuína Presencial Q13 — algebra — medio (Key B)
    add_item(
        17,
        "mandacaru:2026:Presencial:Cajuína:Q13",
        "algebra",
        "medio",
        "soma_duracoes_musicas_sanfona",
        "Duração somada de três músicas de sanfona: 3 min 20 s, 2 min 50 s e 3 min 50 s",
        "Minutos: 3 + 2 + 3 = 8 min; segundos: 20 + 50 + 50 = 120 s = 2 min => total = 10 minutos.",
        "Três faixas musicais com durações 3m20s, 2m50s e 3m50s.",
        "Duração somada das três faixas em minutos exatos.",
        "Agrupar 120 segundos em 2 minutos adicionais.",
        "Duração do repertório de sanfona",
        (
            "Na abertura da festa escolar, um trio de forró tocou três músicas seguidas sem pausa, com "
            "durações de $3\\,\\text{min}\\,20\\,\\text{s}$, $2\\,\\text{min}\\,50\\,\\text{s}$ e "
            "$3\\,\\text{min}\\,50\\,\\text{s}$. Qual foi a duração total exata dessa apresentação?"
        ),
        "Some os minutos ($3 + 2 + 3 = 8\\,\\text{min}$) e os segundos ($20 + 50 + 50 = 120\\,\\text{s} = 2\\,\\text{min}$) separadamente.",
        (
            "Somando minutos e segundos separadamente: $8\\,\\text{min}$ e $120\\,\\text{s}$. Como "
            "$120\\,\\text{s} = 2\\,\\text{min}$, a apresentação durou exatamente $8 + 2 = 10$ minutos.\n\n"
            "**Alternativa correta:** B."
        ),
        "tot_s = (3*60+20) + (2*60+50) + (3*60+50)\nCORRECT_LABEL = 'B'\nRESULT = tot_s // 60",
        "10",
        [("A", "$9\\,\\text{min}\\,20\\,\\text{s}$"), ("B", "$10\\,\\text{min}$"), ("C", "$9\\,\\text{min}\\,40\\,\\text{s}$"), ("D", "$10\\,\\text{min}\\,20\\,\\text{s}$"), ("E", "$8\\,\\text{min}\\,50\\,\\text{s}$")],
        "B",
    )

    # 18 — Cajuína Presencial Q14 — geometria — medio (Key C, SVG)
    add_item(
        18,
        "mandacaru:2026:Presencial:Cajuína:Q14",
        "geometria",
        "medio",
        "perimetro_triangulo_musical_forro",
        "Comprimento total da barra de aço usada para dobrar um triângulo musical de forró com três lados de 18 cm",
        "3 × 18 = 54 cm.",
        "Triângulo equilátero de aço com lados medindo 18 cm cada.",
        "Comprimento total da barra metálica em centímetros.",
        "Multiplicar o lado do triângulo equilátero por 3.",
        "Haste de aço do triângulo de forró",
        (
            "Um ferreiro nordestino dobrou uma haste reta de aço para fabricar o triângulo musical de forró "
            "ilustrado, deixando os três lados com exatamente $18\\,\\text{cm}$ cada. Qual era o comprimento "
            "da haste de aço antes de ser dobrada?"
        ),
        "Some os comprimentos dos três lados iguais: $18 + 18 + 18$.",
        (
            "A haste inteira mede $3 \\times 18 = 54\\,\\text{cm}$.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 3 * 18",
        "54",
        [("A", "$36\\,\\text{cm}$"), ("B", "$48\\,\\text{cm}$"), ("C", "$54\\,\\text{cm}$"), ("D", "$60\\,\\text{cm}$"), ("E", "$72\\,\\text{cm}$")],
        "C",
        figure=QuestionFigure(
            url=fig_18,
            alt="Triângulo musical de forró com três lados congruentes de 18 cm cada",
            caption="Triângulo musical equilátero com três lados de 18 cm.",
        ),
        figure_archetype="triangulo_equilatero_instrumento",
    )

    # 19 — Cajuína Presencial Q15 — algebra — dificil (Key D)
    add_item(
        19,
        "mandacaru:2026:Presencial:Cajuína:Q15",
        "algebra",
        "dificil",
        "soma_e_diferenca_dois_cestos_mangas",
        "Quantidade de mangas no cesto maior sabendo que dois cestos somam 54 mangas com diferença de 8 entre eles",
        "(54 + 8) / 2 = 62 / 2 = 31 mangas no cesto maior (e 23 no menor).",
        "Soma de dois cestos = 54 mangas; diferença entre eles = 8 mangas.",
        "Número de mangas no cesto maior.",
        "Retirar a diferença de 8, dividir igualmente (23 cada) e devolver os 8 ao cesto maior (31).",
        "Colheita de mangas em dois cestos",
        (
            "No sítio da família, dois cestos de palha guardam juntos $54$ mangas maduras. Sabendo que o "
            "cesto maior contém exatamente $8$ mangas a mais que o cesto menor, quantas mangas estão no cesto maior?"
        ),
        "Tire as $8$ mangas extras do total ($54 - 8 = 46$), divida igualmente por $2$ ($23$ em cada) e devolva as $8$ ao cesto maior.",
        (
            "Separando as $8$ mangas de diferença, restam $54 - 8 = 46$ mangas para repartir igualmente: "
            "$23$ no menor e $23 + 8 = 31$ mangas no cesto maior ($31 + 23 = 54$).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (54 + 8) // 2",
        "31",
        [("A", "$23$"), ("B", "$27$"), ("C", "$29$"), ("D", "$31$"), ("E", "$35$")],
        "D",
    )

    # 20 — Cajuína Presencial Q16 — algebra — dificil (Key E)
    add_item(
        20,
        "mandacaru:2026:Presencial:Cajuína:Q16",
        "algebra",
        "dificil",
        "rateio_passeio_barco_mais_lanche",
        "Gasto individual de 4 primos que dividem igualmente um barco de R$ 140 e pagam R$ 12 de lanche cada",
        "140 / 4 = 35 reais pelo barco; 35 + 12 = R$ 47 por pessoa.",
        "Passeio de barco R$ 140 dividido entre 4 primos + lanche individual de R$ 12.",
        "Despesa total de cada primo.",
        "Dividir apenas a despesa coletiva por 4 e somar a despesa individual.",
        "Rateio do passeio de barco no litoral",
        (
            "Quatro primos contrataram um passeio de barco por $\\text{R\\$}\\,140{,}00$, dividindo esse valor "
            "igualmente entre si. Além da sua parte no barco, cada primo gastou $\\text{R\\$}\\,12{,}00$ com um "
            "lanche individual. Quanto cada primo gastou no total?"
        ),
        "Divida $140$ por $4$ ($\\text{R\\$}\\,35{,}00$) para achar a cota do barco e acrescente os $\\text{R\\$}\\,12{,}00$ do lanche.",
        (
            "Cada primo pagou $\\dfrac{140}{4} = \\text{R\\$}\\,35{,}00$ pelo barco. Somando o lanche individual "
            "de $\\text{R\\$}\\,12{,}00$, cada um gastou $35 + 12 = \\text{R\\$}\\,47{,}00$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 140 // 4 + 12",
        "47",
        [("A", "$\\text{R\\$}\\,38{,}00$"), ("B", "$\\text{R\\$}\\,42{,}00$"), ("C", "$\\text{R\\$}\\,45{,}00$"), ("D", "$\\text{R\\$}\\,52{,}00$"), ("E", "$\\text{R\\$}\\,47{,}00$")],
        "E",
    )

    # 21 — Cajuína Presencial Q17 — algebra — dificil (Key A)
    add_item(
        21,
        "mandacaru:2026:Presencial:Cajuína:Q17",
        "algebra",
        "dificil",
        "poupanca_progressiva_cinco_semanas",
        "Total acumulado em 5 semanas guardando R$ 5 na 1ª semana e aumentando R$ 3 a cada nova semana",
        "5 + 8 + 11 + 14 + 17 = 55 reais.",
        "Depósitos semanais crescentes: R$ 5, R$ 8, R$ 11, R$ 14 e R$ 17.",
        "Quantia total acumulada ao fim das 5 semanas.",
        "Somar os cinco termos de uma PA curta (5 × termo médio 11 = 55).",
        "Economia semanal crescente no cofrinho",
        (
            "Clara começou um plano de economia: depositou $\\text{R\\$}\\,5$ no cofrinho na $1^\\text{a}$ semana, "
            "$\\text{R\\$}\\,8$ na $2^\\text{a}$, $\\text{R\\$}\\,11$ na $3^\\text{a}$, aumentando sempre $\\text{R\\$}\\,3$ "
            "a cada semana. Qual valor total ela terá juntado ao concluir a $5^\\text{a}$ semana?"
        ),
        "Liste os cinco depósitos ($5, 8, 11, 14, 17$) e some todos eles (ou multiplique o termo do meio, $11$, por $5$).",
        (
            "Os depósitos nas cinco semanas são $5, 8, 11, 14$ e $17$ reais. Somando todos:\n"
            "$$5 + 8 + 11 + 14 + 17 = \\text{R\\$}\\,55.$$\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = sum(5 + 3*i for i in range(5))",
        "55",
        [("A", "$\\text{R\\$}\\,55$"), ("B", "$\\text{R\\$}\\,48$"), ("C", "$\\text{R\\$}\\,52$"), ("D", "$\\text{R\\$}\\,60$"), ("E", "$\\text{R\\$}\\,50$")],
        "A",
    )

    # 22 — Cajuína Presencial Q18 — teoria-dos-numeros — dificil (Key B)
    add_item(
        22,
        "mandacaru:2026:Presencial:Cajuína:Q18",
        "teoria-dos-numeros",
        "dificil",
        "contagem_dois_digitos_soma_igual_7",
        "Contagem de números naturais de dois algarismos cuja soma dos dígitos é exatamente 7",
        "16, 25, 34, 43, 52, 61 e 70 => exatamente 7 números (07 tem apenas 1 algarismo).",
        "Números naturais de 10 a 99 com soma dos dígitos igual a 7.",
        "Quantidade total desses números.",
        "Lembrar de incluir 70 e excluir 07 (pois o dígito das dezenas não pode ser zero).",
        "Números de dois dígitos com soma $7$",
        (
            "Percorrendo todos os inteiros naturais de $10$ até $99$, quantos deles apresentam o dígito das "
            "dezenas somado ao dígito das unidades igual a $7$ (como acontece com $25$ e $70$)?"
        ),
        "Teste cada possível algarismo das dezenas de $1$ até $7$: $16, 25, 34, \\dots$ e não esqueça o $70$!",
        (
            "Listando sistematicamente pela dezena: $16, 25, 34, 43, 52, 61$ e $70$ — exatamente **$7$ cartões**.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = sum(1 for n in range(10, 100) if n//10 + n%10 == 7)",
        "7",
        [("A", "$6$"), ("B", "$7$"), ("C", "$8$"), ("D", "$5$"), ("E", "$9$")],
        "B",
    )

    # 23 — Cajuína Presencial Q19 — teoria-dos-numeros — dificil (Key C)
    add_item(
        23,
        "mandacaru:2026:Presencial:Cajuína:Q19",
        "teoria-dos-numeros",
        "dificil",
        "numero_misterioso_multiplo_6_resto_3_por_5",
        "Identificação do único múltiplo de 6 entre 40 e 55 que deixa resto 3 na divisão por 5 (48)",
        "Múltiplos de 6 em [40, 55]: 42 (resto 2), 48 (resto 3), 54 (resto 4) => único candidato: 48.",
        "Faixa de 40 a 55; múltiplo de 6; resto 3 quando dividido por 5.",
        "Qual é o número misterioso.",
        "Filtrar primeiro pelos três múltiplos de 6 no intervalo e testar o resto por 5.",
        "Charada numérica do múltiplo de $6$",
        (
            "Um código secreto situado entre $40$ e $55$ é múltiplo exato de $6$ e deixa sobra $3$ quando "
            "agrupado de $5$ em $5$. Qual código atende a essas pistas?"
        ),
        "Liste os múltiplos de $6$ entre $40$ e $55$ ($42, 48$ e $54$) e veja qual deles termina em $3$ ou $8$ (resto $3$ por $5$).",
        (
            "Os múltiplos de $6$ entre $40$ e $55$ são $42$, $48$ e $54$. Apenas **$48$** ($9 \\times 5 + 3$) "
            "deixa resto $3$ na divisão por $5$.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = next(n for n in range(40, 56) if n % 6 == 0 and n % 5 == 3)",
        "48",
        [("A", "$42$"), ("B", "$43$"), ("C", "$48$"), ("D", "$53$"), ("E", "$54$")],
        "C",
    )

    # 24 — Cajuína Presencial Q20 — algebra — dificil (Key D)
    add_item(
        24,
        "mandacaru:2026:Presencial:Cajuína:Q20",
        "algebra",
        "dificil",
        "quintal_galinhas_e_cabras_patas",
        "Contagem de cabras no quintal com 12 animais (galinhas de 2 patas e cabras de 4 patas) somando 34 patas",
        "Se todos fossem galinhas: 24 patas; faltam 10 patas, e cada cabra acrescenta 2 patas => 10/2 = 5 cabras.",
        "12 animais ao todo entre galinhas (2 patas) e cabras (4 patas), somando 34 patas.",
        "Quantidade de cabras no quintal.",
        "Aplicar suposição falsa (todas galinhas = 24 patas) e dividir a diferença por 2.",
        "Contando animais no quintal do sítio",
        (
            "No cercado do sítio de Seu Antônio há $12$ animais entre galinhas ($2$ patas cada) e cabras "
            "($4$ patas cada). Contando todas as patas apoiadas no chão, encontram-se exatamente $34$ patas. "
            "Quantas cabras vivem nesse cercado?"
        ),
        "Se todos os $12$ animais fossem galinhas, haveria $24$ patas; cada cabra no lugar de uma galinha soma $+2$ patas.",
        (
            "Supondo $12$ galinhas, teríamos $12 \\times 2 = 24$ patas. Como há $34 - 24 = 10$ patas excedentes "
            "e cada cabra contribui com $2$ patas a mais que uma galinha, existem $\\dfrac{10}{2} = 5$ cabras "
            "(e $7$ galinhas).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = next(c for c in range(13) if 4*c + 2*(12 - c) == 34)",
        "5",
        [("A", "$4$"), ("B", "$6$"), ("C", "$7$"), ("D", "$5$"), ("E", "$8$")],
        "D",
    )

    # 25 — Lampião Presencial Q01 — logica — facil (Key E)
    add_item(
        25,
        "mandacaru:2026:Presencial:Lampião:Q01",
        "logica",
        "facil",
        "lei_de_morgan_negacao_conjuncao_passeio",
        "Negação lógica (Lei de De Morgan) da promessa 'O passeio inclui dunas E almoço na lagoa'",
        "¬(P ∧ Q) ⇔ (¬P ∨ ¬Q): ou não inclui dunas, ou não inclui almoço na lagoa.",
        "Promessa falsa: 'O passeio inclui visita às dunas e almoço na lagoa'.",
        "Afirmação logicamente equivalente à negação dessa conjunção.",
        "Trocar o conectivo 'e' por 'ou' ao negar ambas as parcelas (Lei de De Morgan).",
        "Negação lógica de promessa turística",
        (
            "Um folheto turístico anunciava: *\"O passeio de buggy inclui visita às dunas **e** almoço na lagoa.\"* "
            "Ao chegar, os viajantes descobriram que a promessa do folheto era **falsa**. Qual afirmação "
            "descreve com exatidão a negação lógica dessa promessa?"
        ),
        "Pela Lei de De Morgan, negar \"A **e** B\" equivale a afirmar \"não A **ou** não B\" (basta falhar ao menos um dos dois).",
        (
            "Para que uma conjunção $P \\land Q$ seja falsa, basta que pelo menos uma das partes seja falsa: "
            "$\\neg(P \\land Q) \\equiv (\\neg P) \\lor (\\neg Q)$, isto é, **o passeio não inclui visita às "
            "dunas ou não inclui almoço na lagoa**.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 'nao_dunas_ou_nao_almoco'",
        "nao_dunas_ou_nao_almoco",
        [
            ("A", "O passeio não inclui visita às dunas e não inclui almoço na lagoa."),
            ("B", "Se inclui visita às dunas, então inclui almoço na lagoa."),
            ("C", "O passeio inclui almoço na lagoa, mas não inclui visita às dunas."),
            ("D", "O passeio inclui visita às dunas, mas não inclui almoço na lagoa."),
            ("E", "O passeio não inclui visita às dunas ou não inclui almoço na lagoa."),
        ],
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
