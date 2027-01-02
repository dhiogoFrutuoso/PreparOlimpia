"""Gera o lote mandacaru_b1 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b1"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_canteiro_mandacaru() -> str:
    """Ilustração contextualizada: canteiro retangular 9 m x 5 m cercado de mandacarus."""
    svg = EditorialSvg(
        380,
        240,
        aria_label="Canteiro retangular de 9 metros de largura por 5 metros de altura cercado por arame, com pequenos cactos estilizados no interior",
        bg=T["bg"],
    )
    x0, y0, w, h = 74.0, 52.0, 232.0, 128.0
    svg.rect(x0, y0, w, h, rx=8, fill=T["cactus_soft"], stroke=T["terracotta"], stroke_width=2.6, dash="7,4")

    # Três cactos mandacaru estilizados dentro do canteiro
    for cx in (128.0, 190.0, 252.0):
        by = y0 + h - 22.0
        svg.rect(cx - 5, by - 48, 10, 48, rx=5, fill=T["cactus"], stroke="none")
        svg.rect(cx - 16, by - 34, 11, 7, rx=3, fill=T["cactus"], stroke="none")
        svg.rect(cx - 16, by - 44, 7, 14, rx=3, fill=T["cactus"], stroke="none")
        svg.rect(cx + 5, by - 28, 11, 7, rx=3, fill=T["cactus"], stroke="none")
        svg.rect(cx + 9, by - 38, 7, 14, rx=3, fill=T["cactus"], stroke="none")

    # Cotas
    svg.text(x0 + w / 2, y0 - 14, "9 m", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + w / 2, y0 + h + 24, "9 m", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 - 14, y0 + h / 2 + 5, "5 m", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(x0 + w + 14, y0 + h / 2 + 5, "5 m", size=14, weight=700, fill=T["ink"])

    fname = "mandacaru-b1-05-canteiro-retangular.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_painel_azulejos_L() -> str:
    """Ilustração contextualizada: malha 4x5 de azulejos de 10 cm com 7 azulejos pintados em L."""
    svg = EditorialSvg(
        340,
        250,
        aria_label="Painel retangular de 4 linhas por 5 colunas de azulejos quadrados de 10 cm de lado, com 7 azulejos pintados formando um L",
        bg=T["bg"],
    )
    x0, y0, cell = 75.0, 34.0, 38.0
    painted = {(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)}
    for r in range(4):
        for c in range(5):
            fill = T["terracotta"] if (r, c) in painted else T["surface"]
            svg.rect(
                x0 + c * cell,
                y0 + r * cell,
                cell,
                cell,
                fill=fill,
                stroke=T["border"],
                stroke_width=1.6,
            )

    svg.text(x0 + cell / 2, y0 - 10, "10 cm", size=12, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text(x0 - 10, y0 + cell / 2 + 4, "10 cm", size=12, weight=700, fill=T["terracotta"], anchor="end")
    svg.text(x0 + 2.5 * cell, y0 + 4 * cell + 28, "Painel 4 × 5 azulejos (7 pintados)", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b1-12-painel-azulejos.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_patio_em_L() -> str:
    """Ilustração contextualizada: pátio em formato de L (retângulo 10 m x 8 m sem canto 4 m x 4 m)."""
    svg = EditorialSvg(
        380,
        270,
        aria_label="Pátio em formato de L formado por um retângulo de 10 m por 8 m do qual foi removido um quadrado de 4 m por 4 m no canto superior direito",
        bg=T["bg"],
    )
    # Escala: 1 m = 20 px; base inferior em y = 215, esquerda em x = 85
    x0, y0 = 85.0, 55.0
    s = 20.0
    # Polígono L: (0,0) -> (6,0) -> (6,4) -> (10,4) -> (10,8) -> (0,8)
    pts = [
        (x0, y0),
        (x0 + 6 * s, y0),
        (x0 + 6 * s, y0 + 4 * s),
        (x0 + 10 * s, y0 + 4 * s),
        (x0 + 10 * s, y0 + 8 * s),
        (x0, y0 + 8 * s),
    ]
    # Canto removido 4x4 tracejado
    svg.rect(x0 + 6 * s, y0, 4 * s, 4 * s, fill=T["surface"], stroke=T["muted"], stroke_width=1.5, dash="5,4")
    svg.polygon(pts, fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.3)

    # Cotas
    svg.text(x0 - 14, y0 + 4 * s + 4, "8 m", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(x0 + 5 * s, y0 + 8 * s + 24, "10 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + 8 * s, y0 - 10, "4 m", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text(x0 + 10 * s + 12, y0 + 2 * s + 4, "4 m", size=12, weight=700, fill=T["muted"])
    svg.text(x0 + 3 * s, y0 - 10, "6 m", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + 10 * s + 12, y0 + 6 * s + 4, "4 m", size=12, weight=700, fill=T["ink"])

    fname = "mandacaru-b1-17-patio-formato-L.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_vela_jangada() -> str:
    """Ilustração contextualizada: vela triangular retangular de jangada (base 3 m, altura 4 m, hipotenusa ?)."""
    svg = EditorialSvg(
        340,
        260,
        aria_label="Vela de jangada em formato de triângulo retângulo com base horizontal de 3 metros, mastro vertical de 4 metros e costura diagonal desconhecida",
        bg=T["bg"],
    )
    # Triângulo: A(100, 198), B(220, 198), C(100, 38) -> escala 1 m = 40 px
    pA, pB, pC = (100.0, 198.0), (220.0, 198.0), (100.0, 38.0)

    # Casco estilizado da jangada abaixo da base
    svg.rect(72, 206, 184, 14, rx=6, fill=T["terracotta"], stroke=T["ink"], stroke_width=1.6)
    # Vela triangular
    svg.polygon([pA, pB, pC], fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.3)
    # Costura diagonal destacada
    svg.line(pB[0], pB[1], pC[0], pC[1], stroke=T["crimson"], stroke_width=3.0)

    # Ângulo reto em A
    ra = 13.0
    svg.line(pA[0] + ra, pA[1], pA[0] + ra, pA[1] - ra, stroke=T["ink"], stroke_width=1.5)
    svg.line(pA[0], pA[1] - ra, pA[0] + ra, pA[1] - ra, stroke=T["ink"], stroke_width=1.5)

    svg.text(pA[0] - 14, (pA[1] + pC[1]) / 2 + 4, "4 m", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text((pA[0] + pB[0]) / 2, pA[1] + 40, "base = 3 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((pB[0] + pC[0]) / 2 + 18, (pB[1] + pC[1]) / 2 - 6, "costura = ?", size=13, weight=700, fill=T["crimson"])

    fname = "mandacaru-b1-20-vela-jangada.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_05 = build_svg_canteiro_mandacaru()
    fig_12 = build_svg_painel_azulejos_L()
    fig_17 = build_svg_patio_em_L()
    fig_20 = build_svg_vela_jangada()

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

    # 01 — Cajuína Q01 — algebra — facil (Key A)
    add_item(
        1,
        "mandacaru:2026:On-line:Cajuína:Q01",
        "algebra",
        "facil",
        "feira_doce_caju_troco",
        "Cálculo de troco na compra de 6 potes de doce de caju a R$ 7 cada pagos com nota de R$ 50",
        "6 · 7 = 42 reais => troco = 50 - 42 = 8 reais.",
        "6 potes a R$ 7 cada; pagamento com cédula de R$ 50.",
        "Troco devolvido ao comprador.",
        "Combinar multiplicação e subtração em compra de feira.",
        "Troco na barraca de doce de caju",
        (
            "Na feira de Caruaru, Dona Iracema comprou $6$ potes de doce de caju caseiro, pagando $\\text{R\\$}\\,7$ "
            "por cada pote. Ao entregar uma cédula de $\\text{R\\$}\\,50$ ao feirante, quanto ela recebeu de troco?"
        ),
        "Multiplique $6 \\times 7$ para saber o gasto total e subtraia esse resultado de $50$.",
        (
            "Os $6$ potes custaram $6 \\times 7 = \\text{R\\$}\\,42$. Subtraindo de $\\text{R\\$}\\,50$, "
            "o troco foi $50 - 42 = \\text{R\\$}\\,8$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 50 - 6 * 7",
        "8",
        [("A", "$\\text{R\\$}\\,8$"), ("B", "$\\text{R\\$}\\,6$"), ("C", "$\\text{R\\$}\\,12$"), ("D", "$\\text{R\\$}\\,10$"), ("E", "$\\text{R\\$}\\,4$")],
        "A",
    )

    # 02 — Cajuína Q03 — algebra — facil (Key B)
    add_item(
        2,
        "mandacaru:2026:On-line:Cajuína:Q03",
        "algebra",
        "facil",
        "folhetos_cordel_distribuicao_bancas",
        "Divisão igualitária de 48 folhetos de cordel entre 6 bancas seguida de acréscimo de 5 folhetos por banca",
        "48 / 6 = 8 folhetos iniciais; 8 + 5 = 13 folhetos em cada banca.",
        "48 folhetos repartidos entre 6 bancas + 5 folhetos extras em cada banca.",
        "Total final de folhetos em cada banca.",
        "Encadear divisão exata e adição.",
        "Repartição de folhetos de cordel",
        (
            "Seu Expedito imprimiu $48$ folhetos de cordel e os repartiu igualmente entre $6$ bancas da praça. "
            "Mais tarde, ele entregou $5$ folhetos novos extras para cada uma dessas bancas. Com quantos folhetos "
            "cada banca ficou ao todo?"
        ),
        "Divida $48$ por $6$ para descobrir a cota inicial de cada banca e depois some $5$.",
        (
            "Inicialmente cada banca recebeu $\\dfrac{48}{6} = 8$ folhetos. Somando os $5$ extras, "
            "cada banca ficou com $8 + 5 = 13$ folhetos.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 48 // 6 + 5",
        "13",
        [("A", "$11$"), ("B", "$13$"), ("C", "$14$"), ("D", "$12$"), ("E", "$15$")],
        "B",
    )

    # 03 — Cajuína Q04 — logica — facil (Key C)
    add_item(
        3,
        "mandacaru:2026:On-line:Cajuína:Q04",
        "logica",
        "facil",
        "bandeirinhas_sao_joao_padrao_periodico",
        "Identificação da cor da 23ª bandeirinha em um cordão junino de ciclo 4 (verde, amarela, azul, vermelha)",
        "23 = 5·4 + 3 => 3ª cor do ciclo = azul.",
        "Padrão repetitivo de 4 cores: verde, amarela, azul, vermelha.",
        "Cor da 23ª bandeirinha.",
        "Usar resto da divisão por 4 para localizar posição em sequência periódica.",
        "Sequência de bandeirinhas no arraial",
        (
            "Para enfeitar o arraial de São João, uma turma pendurou bandeirinhas sempre nesta ordem repetitiva: "
            "*verde, amarela, azul, vermelha, verde, amarela, azul, vermelha...* Mantendo esse padrão sem falhas, "
            "de que cor será a $23^\\text{a}$ bandeirinha?"
        ),
        "O ciclo tem $4$ cores; divida $23$ por $4$ ($23 = 5 \\times 4 + 3$) e veja qual é a $3^\\text{a}$ cor do ciclo.",
        (
            "Como $23 = 5 \\times 4 + 3$, completam-se $5$ blocos inteiros de $4$ bandeirinhas e avança-se mais "
            "$3$ posições: 1ª verde, 2ª amarela e **3ª azul**.\n\n**Alternativa correta:** C."
        ),
        "cores = ['verde', 'amarela', 'azul', 'vermelha']\nCORRECT_LABEL = 'C'\nRESULT = cores[(23 - 1) % 4]",
        "azul",
        [("A", "Verde"), ("B", "Amarela"), ("C", "Azul"), ("D", "Vermelha"), ("E", "Laranja")],
        "C",
    )

    # 04 — Cajuína Q05 — combinatoria — facil (Key D)
    add_item(
        4,
        "mandacaru:2026:On-line:Cajuína:Q05",
        "combinatoria",
        "facil",
        "combos_tapioca_suco_orla",
        "Contagem de combinações distintas de 1 tapioca (3 recheios) com 1 suco regional (4 sabores)",
        "Princípio multiplicativo: 3 × 4 = 12 combinações.",
        "3 opções de recheio de tapioca e 4 opções de suco regional.",
        "Número de combos diferentes (1 tapioca + 1 suco).",
        "Aplicar princípio multiplicativo básico.",
        "Combinações de tapioca e suco na orla",
        (
            "Na barraca de tapioca da orla de Maceió, o cliente escolhe $1$ recheio entre $3$ opções "
            "(queijo coalho, carne de sol ou frango) e $1$ suco entre $4$ frutas regionais (caju, graviola, "
            "umbu ou cajá). Quantos combos diferentes de uma tapioca com um suco podem ser pedidos?"
        ),
        "Para cada um dos $3$ recheios de tapioca, há $4$ escolhas possíveis de suco: multiplique $3 \\times 4$.",
        (
            "Pelo Princípio Fundamental da Contagem, há $3 \\times 4 = 12$ combos distintos.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 3 * 4",
        "12",
        [("A", "$7$"), ("B", "$9$"), ("C", "$10$"), ("D", "$12$"), ("E", "$16$")],
        "D",
    )

    # 05 — Cajuína Q06 — geometria — facil (Key E, SVG)
    add_item(
        5,
        "mandacaru:2026:On-line:Cajuína:Q06",
        "geometria",
        "facil",
        "cerca_canteiro_retangular_mandacarus",
        "Cálculo do perímetro de um canteiro retangular de 9 m por 5 m para cercá-lo com uma volta de arame",
        "Perímetro = 2·(9 + 5) = 28 m.",
        "Canteiro retangular medindo 9 m de largura por 5 m de profundidade.",
        "Comprimento total de arame para dar uma volta completa.",
        "Somar os quatro lados do retângulo, evitando somar apenas dois lados (14 m).",
        "Cerca ao redor do canteiro de mandacarus",
        (
            "Vó Nair montou um canteiro retangular de mandacarus medindo $9\\,\\text{m}$ por $5\\,\\text{m}$, "
            "conforme o desenho. Para dar uma volta completa ao redor de todo o canteiro com um fio de arame, "
            "quantos metros de arame ela precisará?"
        ),
        "Um retângulo tem dois lados de $9\\,\\text{m}$ e dois lados de $5\\,\\text{m}$; some os quatro lados.",
        (
            "O contorno completo mede $9 + 5 + 9 + 5 = 28\\,\\text{m}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 2 * (9 + 5)",
        "28",
        [("A", "$14\\,\\text{m}$"), ("B", "$24\\,\\text{m}$"), ("C", "$30\\,\\text{m}$"), ("D", "$45\\,\\text{m}$"), ("E", "$28\\,\\text{m}$")],
        "E",
        figure=QuestionFigure(
            url=fig_05,
            alt="Canteiro retangular de 9 m por 5 m cercado de arame com três cactos mandacaru no interior",
            caption="Canteiro retangular de 9 m por 5 m no quintal de Vó Nair.",
        ),
        figure_archetype="retangulo_perimetro_canteiro",
    )

    # 06 — Cajuína Q07 — logica — facil (Key A)
    add_item(
        6,
        "mandacaru:2026:On-line:Cajuína:Q07",
        "logica",
        "facil",
        "fila_embarque_contagem_inclusiva",
        "Contagem total de pessoas em uma fila sabendo que há 4 pessoas à frente e 7 pessoas atrás de Caio",
        "4 (frente) + 1 (Caio) + 7 (atrás) = 12 pessoas.",
        "Posição relativa de Caio: 4 à frente e 7 atrás.",
        "Total de pessoas na fila.",
        "Não esquecer de incluir o próprio Caio na contagem.",
        "Contagem na fila para Olinda",
        (
            "Na fila para embarcar no ônibus rumo às ladeiras de Olinda, Caio contou exatamente $4$ passageiros "
            "à sua frente e $7$ passageiros atrás dele. Incluindo Caio, quantas pessoas formam essa fila?"
        ),
        "Some os $4$ da frente, os $7$ de trás e não se esqueça de somar $+1$ referente ao próprio Caio.",
        (
            "O total de passageiros na fila é $4 + 1 + 7 = 12$ pessoas.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 4 + 1 + 7",
        "12",
        [("A", "$12$"), ("B", "$11$"), ("C", "$10$"), ("D", "$13$"), ("E", "$14$")],
        "A",
    )

    # 07 — Cajuína Q08 — teoria-dos-numeros — facil (Key B)
    add_item(
        7,
        "mandacaru:2026:On-line:Cajuína:Q08",
        "teoria-dos-numeros",
        "facil",
        "divisao_com_resto_umbus_saquinhos",
        "Resto da divisão de 37 umbus em saquinhos completos de 5 unidades",
        "37 = 7·5 + 2 => sobram 2 umbus fora dos saquinhos.",
        "37 frutos colhidos distribuídos em saquinhos com 5 frutos cada.",
        "Quantidade de umbus que sobram sem completar um saquinho.",
        "Interpretar o resto da divisão euclidiana no contexto real.",
        "Colheita de umbus no sertão",
        (
            "Seu Zeca colheu $37$ umbus maduros no quintal e começou a guardá-los em saquinhos contendo "
            "exatamente $5$ frutos cada. Depois de encher o máximo de saquinhos completos, quantos umbus "
            "sobraram de fora?"
        ),
        "Divida $37$ por $5$: o maior múltiplo de $5$ abaixo de $37$ é $35$; veja quanto falta para chegar a $37$.",
        (
            "Como $37 = 7 \\times 5 + 2$, Seu Zeca enche $7$ saquinhos completos e sobram $2$ umbus.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 37 % 5",
        "2",
        [("A", "$1$"), ("B", "$2$"), ("C", "$3$"), ("D", "$4$"), ("E", "$0$")],
        "B",
    )

    # 08 — Cajuína Q09 — logica — facil (Key C)
    add_item(
        8,
        "mandacaru:2026:On-line:Cajuína:Q09",
        "logica",
        "facil",
        "calculo_horario_oficina_xilogravura",
        "Horário de término de uma oficina de xilogravura iniciada às 14h20 com duração de 1h55",
        "14h20 + 1h55 = 15h75 = 16h15.",
        "Início às 14h20 e duração de 1 hora e 55 minutos.",
        "Horário exato de encerramento.",
        "Converter corretamente 75 minutos em 1 hora e 15 minutos.",
        "Horário da oficina de xilogravura",
        (
            "Uma oficina infantil de xilogravura na praça de Sobral começou pontualmente às $14\\text{h}20$ "
            "e teve duração exata de $1$ hora e $55$ minutos. Em que horário essa oficina foi encerrada?"
        ),
        "Some $1$ hora a $14\\text{h}20$ (chegando a $15\\text{h}20$) e depois acrescente $55$ minutos, lembrando que $60$ minutos completam mais $1$ hora.",
        (
            "Partindo de $14\\text{h}20$, após $1$ hora são $15\\text{h}20$. Somando $40$ minutos chegamos a "
            "$16\\text{h}00$, e os $15$ minutos restantes levam a **$16\\text{h}15$**.\n\n**Alternativa correta:** C."
        ),
        "m = (14*60 + 20) + (60 + 55)\nCORRECT_LABEL = 'C'\nRESULT = f'{m//60}h{m%60:02d}'",
        "16h15",
        [("A", "$15\\text{h}75$"), ("B", "$16\\text{h}05$"), ("C", "$16\\text{h}15$"), ("D", "$16\\text{h}25$"), ("E", "$15\\text{h}55$")],
        "C",
    )

    # 09 — Cajuína Q10 — algebra — facil (Key D)
    add_item(
        9,
        "mandacaru:2026:On-line:Cajuína:Q10",
        "algebra",
        "facil",
        "colecao_miniaturas_barro_dobro_menos",
        "Cálculo de 2 × 18 - 7 em coleção de miniaturas de barro do Alto do Moura",
        "2 · 18 - 7 = 36 - 7 = 29 miniaturas.",
        "Mateus possui 18 miniaturas; Lúcia possui o dobro de Mateus menos 7.",
        "Quantidade de miniaturas de Lúcia.",
        "Traduzir relação verbal 'o dobro menos 7' em expressão numérica.",
        "Miniaturas de barro do Alto do Moura",
        (
            "Mateus coleciona $18$ miniaturas de barro feitas no Alto do Moura. Sua irmã Lúcia tem exatamente "
            "o dobro da coleção de Mateus, menos $7$ peças. Quantas miniaturas Lúcia possui?"
        ),
        "Calcule primeiro o dobro de $18$ ($36$) e depois subtraia $7$.",
        (
            "O dobro de $18$ é $36$; subtraindo $7$, Lúcia possui $36 - 7 = 29$ miniaturas.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 2 * 18 - 7",
        "29",
        [("A", "$22$"), ("B", "$25$"), ("C", "$27$"), ("D", "$29$"), ("E", "$31$")],
        "D",
    )

    # 10 — Cajuína Q11 — logica — medio (Key E)
    add_item(
        10,
        "mandacaru:2026:On-line:Cajuína:Q11",
        "logica",
        "medio",
        "balanca_equilibrada_rapaduras_mercado",
        "Equilíbrio em balança de dois pratos: 3 rapaduras iguais equivalem a 1 rapadura + 800 g",
        "3r = r + 800 => 2r = 800 => r = 400 g.",
        "Prato esquerdo com 3 rapaduras idênticas; prato direito com 1 rapadura e um peso de 800 g.",
        "Massa de uma única rapadura.",
        "Retirar 1 rapadura de cada prato preservando o equilíbrio.",
        "Balança de rapaduras no mercado",
        (
            "No Mercado de São José, uma balança antiga de pratos está em perfeito equilíbrio: no prato esquerdo "
            "há $3$ rapaduras idênticas, e no prato direito há $1$ rapadura igual a elas acompanhada de um peso "
            "de $800\\,\\text{g}$. Quantos gramas pesa cada rapadura?"
        ),
        "Retire mentalmente $1$ rapadura de cada prato mantendo o equilíbrio: restam $2$ rapaduras pesando juntas $800\\,\\text{g}$.",
        (
            "Removendo $1$ rapadura de ambos os pratos, concluímos que $2$ rapaduras equivalem a $800\\,\\text{g}$. "
            "Logo, cada rapadura pesa $\\dfrac{800}{2} = 400\\,\\text{g}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 800 // (3 - 1)",
        "400",
        [("A", "$200\\,\\text{g}$"), ("B", "$250\\,\\text{g}$"), ("C", "$300\\,\\text{g}$"), ("D", "$350\\,\\text{g}$"), ("E", "$400\\,\\text{g}$")],
        "E",
    )

    # 11 — Cajuína Q12 — teoria-dos-numeros — medio (Key A)
    add_item(
        11,
        "mandacaru:2026:On-line:Cajuína:Q12",
        "teoria-dos-numeros",
        "medio",
        "contagem_pares_intervalo_fichas_quermesse",
        "Contagem de fichas com numeração par situadas estritamente entre 11 e 29",
        "Pares em {12, 14, 16, 18, 20, 22, 24, 26, 28} => 9 fichas.",
        "Fichas numeradas de 11 a 29; seleção exclusiva das fichas pares.",
        "Total de fichas pares nesse intervalo.",
        "Enumerar ou usar fórmula de PA de razão 2 sobre os pares de 12 a 28.",
        "Fichas pares da pescaria junina",
        (
            "Na barraca de pescaria de uma escola, os peixinhos premiados recebem exclusivamente números "
            "**pares** situados entre $11$ e $29$. Quantos peixinhos premiados existem nessa faixa?"
        ),
        "Liste os pares começando em $12$ e terminando em $28$: $12, 14, 16, \\dots, 28$.",
        (
            "Os números pares entre $11$ e $29$ são $12, 14, 16, 18, 20, 22, 24, 26$ e $28$, "
            "totalizando $9$ peixinhos premiados.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = sum(1 for n in range(12, 29) if n % 2 == 0)",
        "9",
        [("A", "$9$"), ("B", "$8$"), ("C", "$10$"), ("D", "$7$"), ("E", "$11$")],
        "A",
    )

    # 12 — Cajuína Q13 — geometria — medio (Key B, SVG)
    add_item(
        12,
        "mandacaru:2026:On-line:Cajuína:Q13",
        "geometria",
        "medio",
        "area_azulejos_pintados_sao_luis",
        "Área pintada de 7 azulejos quadrados de 10 cm de lado dispostos em L em um painel 4×5",
        "Cada azulejo tem área 10 × 10 = 100 cm² => 7 azulejos cobrem 7 × 100 = 700 cm².",
        "Painel 4 × 5 de azulejos quadrados de 10 cm de lado com 7 peças pintadas formando um L.",
        "Superfície total pintada em cm².",
        "Multiplicar a contagem visual de quadradinhos pela área unitária (100 cm², não 10 cm²).",
        "Painel de azulejos no centro histórico",
        (
            "Inspirada nos casarões de São Luís, uma artista montou o painel $4 \\times 5$ ilustrado, usando "
            "peças cerâmicas quadradas medindo $10\\,\\text{cm}$ de lado e pintando $7$ delas de terracota em forma de L. "
            "Qual é a superfície total ocupada pelas peças pintadas?"
        ),
        "Cada azulejo quadrado mede $10 \\times 10 = 100\\,\\text{cm}^2$; multiplique pela quantidade de azulejos pintados.",
        (
            "Cada azulejo possui área de $10 \\times 10 = 100\\,\\text{cm}^2$. Como há $7$ azulejos pintados, "
            "a superfície total vale $7 \\times 100 = 700\\,\\text{cm}^2$.\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 7 * (10 * 10)",
        "700",
        [("A", "$70\\,\\text{cm}^2$"), ("B", "$700\\,\\text{cm}^2$"), ("C", "$280\\,\\text{cm}^2$"), ("D", "$600\\,\\text{cm}^2$"), ("E", "$800\\,\\text{cm}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_12,
            alt="Painel 4 por 5 de azulejos quadrados de 10 cm com 7 azulejos pintados formando um L",
            caption="Painel de azulejos quadrados de 10 cm de lado com 7 peças coloridas.",
        ),
        figure_archetype="malha_azulejos_area_pintada",
    )

    # 13 — Cajuína Q14 — geometria — medio (Key C)
    add_item(
        13,
        "mandacaru:2026:On-line:Cajuína:Q14",
        "geometria",
        "medio",
        "moldura_quadrada_perimetro_para_area",
        "Cálculo da área de uma placa quadrada sabendo que 64 cm de fita contornam exatamente seu perímetro",
        "Lado = 64 / 4 = 16 cm => área = 16² = 256 cm².",
        "Placa quadrada de contorno total (perímetro) igual a 64 cm.",
        "Superfície da placa em cm².",
        "Inverter o perímetro dividindo por 4 antes de elevar ao quadrado.",
        "Fita colorida na moldura quadrada",
        (
            "Uma artesã usou exatamente $64\\,\\text{cm}$ de fita rendada para contornar as quatro bordas de "
            "uma plaquinha quadrada, sem sobras nem dobras. Qual é a área interna dessa plaquinha?"
        ),
        "Divida o contorno total ($64\\,\\text{cm}$) por $4$ para descobrir o lado do quadrado e depois multiplique lado $\\times$ lado.",
        (
            "Cada lado da plaquinha quadrada mede $\\dfrac{64}{4} = 16\\,\\text{cm}$. Portanto, sua área vale "
            "$16 \\times 16 = 256\\,\\text{cm}^2$.\n\n**Alternativa correta:** C."
        ),
        "lado = 64 // 4\nCORRECT_LABEL = 'C'\nRESULT = lado * lado",
        "256",
        [("A", "$64\\,\\text{cm}^2$"), ("B", "$128\\,\\text{cm}^2$"), ("C", "$256\\,\\text{cm}^2$"), ("D", "$196\\,\\text{cm}^2$"), ("E", "$320\\,\\text{cm}^2$")],
        "C",
    )

    # 14 — Cajuína Q15 — algebra — medio (Key D)
    add_item(
        14,
        "mandacaru:2026:On-line:Cajuína:Q15",
        "algebra",
        "medio",
        "conversao_litros_mililitros_cajuina",
        "Número de copos de 250 mL servidos a partir de uma garrafa de 1,5 L de cajuína",
        "1,5 L = 1500 mL => 1500 / 250 = 6 copos.",
        "Garrafa com 1,5 L de cajuína e copos de 250 mL.",
        "Quantidade exata de copos cheios.",
        "Converter litros em mililitros (× 1000) antes de dividir.",
        "Servindo cajuína gelada na festa",
        (
            "No lanche após a gincana escolar em Teresina, uma garrafa de $1{,}5\\,\\text{L}$ de cajuína "
            "gelada será despejada integralmente em copos descartáveis de $250\\,\\text{mL}$. Quantos copos "
            "cheios serão servidos com essa garrafa?"
        ),
        "Lembre que $1\\,\\text{L} = 1\\,000\\,\\text{mL}$, logo $1{,}5\\,\\text{L} = 1\\,500\\,\\text{mL}$; divida por $250$.",
        (
            "Convertendo para mililitros, $1{,}5\\,\\text{L} = 1\\,500\\,\\text{mL}$. Dividindo pela capacidade "
            "de cada copo: $\\dfrac{1\\,500}{250} = 6$ copos.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 1500 // 250",
        "6",
        [("A", "$4$"), ("B", "$5$"), ("C", "$8$"), ("D", "$6$"), ("E", "$10$")],
        "D",
    )

    # 15 — Cajuína Q16 — teoria-dos-numeros — dificil (Key E)
    add_item(
        15,
        "mandacaru:2026:On-line:Cajuína:Q16",
        "teoria-dos-numeros",
        "dificil",
        "diferenca_maior_menor_tres_cartoes",
        "Diferença entre o maior e o menor número de três algarismos distintos formados com os cartões 2, 5 e 8",
        "Maior = 852; menor = 258 => 852 - 258 = 594.",
        "Três cartões numerados com 2, 5 e 8 usados uma única vez cada.",
        "Diferença entre o maior e o menor número de três dígitos possível.",
        "Ordenar os dígitos em ordem decrescente (852) e crescente (258) e executar a subtração com empréstimo.",
        "Cartões numéricos na gincana",
        (
            "Em uma brincadeira com fichas de madeira gravadas com $2$, $5$ e $8$, Kauã monta o maior código "
            "de três posições e Lara monta o menor código de três posições, empregando cada ficha exatamente "
            "uma vez. Ao subtrair o código de Lara do código de Kauã, que resultado surge?"
        ),
        "Para obter o maior número, ordene do maior para o menor ($852$); para o menor, ordene do menor para o maior ($258$).",
        (
            "O maior número formado é $852$ e o menor é $258$. Efetuando a subtração:\n"
            "$$852 - 258 = 594.$$\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 852 - 258",
        "594",
        [("A", "$584$"), ("B", "$604$"), ("C", "$596$"), ("D", "$549$"), ("E", "$594$")],
        "E",
    )

    # 16 — Cajuína Q17 — teoria-dos-numeros — dificil (Key A)
    add_item(
        16,
        "mandacaru:2026:On-line:Cajuína:Q17",
        "teoria-dos-numeros",
        "dificil",
        "multiplo_comum_castanhas_acima_30",
        "Menor múltiplo comum de 6 e 9 estritamente maior que 30 para embalar castanhas de caju",
        "mmc(6, 9) = 18; múltiplos de 18: 18, 36, 54... => primeiro acima de 30 é 36.",
        "Embalagens de 6 ou 9 castanhas sem sobras; estoque mínimo acima de 30 unidades.",
        "Menor quantidade acima de 30 divisível por 6 e por 9.",
        "Combinar o mínimo múltiplo comum (18) com a restrição adicional > 30.",
        "Embalando castanhas de caju",
        (
            "Dona Socorro quer separar mais de $30$ castanhas de caju em saquinhos de modo que não sobre "
            "nenhuma castanha, tanto se ela montar saquinhos com $6$ unidades quanto com $9$ unidades. Qual é "
            "o menor número de castanhas acima de $30$ que permite essas duas arrumações?"
        ),
        "Encontre primeiro o menor múltiplo comum de $6$ e $9$ ($18$) e depois pegue o múltiplo seguinte que ultrapasse $30$.",
        (
            "Os múltiplos comuns de $6$ e $9$ são os múltiplos de $\\operatorname{mmc}(6, 9) = 18$, isto é, "
            "$18, 36, 54, \\dots$ O menor deles acima de $30$ é **$36$**.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = next(n for n in range(31, 100) if n % 6 == 0 and n % 9 == 0)",
        "36",
        [("A", "$36$"), ("B", "$45$"), ("C", "$54$"), ("D", "$32$"), ("E", "$42$")],
        "A",
    )

    # 17 — Cajuína Q18 — geometria — dificil (Key B, SVG)
    add_item(
        17,
        "mandacaru:2026:On-line:Cajuína:Q18",
        "geometria",
        "dificil",
        "area_patio_em_L_subtracao_canto",
        "Cálculo da área de um pátio em L obtido retirando um quadrado 4 m × 4 m de um retângulo 10 m × 8 m",
        "Área do retângulo completo = 10 × 8 = 80 m²; canto removido = 4 × 4 = 16 m² => pátio = 80 - 16 = 64 m².",
        "Pátio em formato de L inscrito em retângulo 10 m × 8 m com recorte quadrado 4 m × 4 m no canto.",
        "Área útil do pátio em m².",
        "Usar subtração de áreas (ou decomposição em dois retângulos 6×8 + 4×4 = 48 + 16 = 64).",
        "Área livre de um terreno escolar recortado",
        (
            "O espaço de recreação mostrado no desenho ocupa um retângulo de $10\\,\\text{m}$ por $8\\,\\text{m}$, "
            "do qual foi isolado um canteiro quadrado de $4\\,\\text{m} \\times 4\\,\\text{m}$ em uma das esquinas. "
            "Quantos metros quadrados restam livres na região sombreada?"
        ),
        "Calcule a área do retângulo inteiro ($10 \\times 8 = 80\\,\\text{m}^2$) e subtraia a área do quadrado recortado ($4 \\times 4 = 16\\,\\text{m}^2$).",
        (
            "A área total do terreno retangular é $10 \\times 8 = 80\\,\\text{m}^2$. Retirando o canteiro "
            "quadrado de $4 \\times 4 = 16\\,\\text{m}^2$, o pátio mede $80 - 16 = 64\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 10 * 8 - 4 * 4",
        "64",
        [("A", "$56\\,\\text{m}^2$"), ("B", "$64\\,\\text{m}^2$"), ("C", "$68\\,\\text{m}^2$"), ("D", "$72\\,\\text{m}^2$"), ("E", "$80\\,\\text{m}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_17,
            alt="Pátio em formato de L com dimensões externas 10 m por 8 m e recorte quadrado 4 m por 4 m no canto",
            caption="Planta do pátio escolar em formato de L com canteiro quadrado de 4 m × 4 m.",
        ),
        figure_archetype="poligono_L_subtracao_areas",
    )

    # 18 — Cajuína Q19 — logica — dificil (Key C)
    add_item(
        18,
        "mandacaru:2026:On-line:Cajuína:Q19",
        "logica",
        "dificil",
        "ordenacao_tres_jangadas_cargas",
        "Dedução da carga de cada uma das três jangadas (Sol, Brisa, Maré) a partir de pistas de ordenação",
        "Maré não é 120 nem 180 => Maré = 150 kg; Sol > Brisa => Sol = 180 kg e Brisa = 120 kg.",
        "Três jangadas com cargas 120 kg, 150 kg e 180 kg; Sol > Brisa e Maré intermediária.",
        "Carga transportada pela jangada Sol.",
        "Fixar primeiro o elemento intermediário (Maré = 150 kg) para determinar os extremos.",
        "Cargas das jangadas em Ponta Negra",
        (
            "Na praia de Ponta Negra, três jangadas — *Sol*, *Brisa* e *Maré* — transportam cargas de "
            "$120\\,\\text{kg}$, $150\\,\\text{kg}$ e $180\\,\\text{kg}$, uma para cada barco. Sabe-se que "
            "*Maré* não leva nem a maior nem a menor carga, e que *Sol* carrega mais peso que *Brisa*. "
            "Quantos quilogramas transporta a jangada *Sol*?"
        ),
        "Como *Maré* não é a mais leve ($120$) nem a mais pesada ($180$), ela fica com $150\\,\\text{kg}$; depois compare *Sol* e *Brisa*.",
        (
            "A jangada *Maré* leva obrigatoriamente o valor intermediário, $150\\,\\text{kg}$. Restam $120\\,\\text{kg}$ "
            "e $180\\,\\text{kg}$ para *Brisa* e *Sol*; como *Sol* é mais pesada que *Brisa*, *Sol* transporta "
            "**$180\\,\\text{kg}$**.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 180",
        "180",
        [("A", "$120\\,\\text{kg}$"), ("B", "$150\\,\\text{kg}$"), ("C", "$180\\,\\text{kg}$"), ("D", "$160\\,\\text{kg}$"), ("E", "$140\\,\\text{kg}$")],
        "C",
    )

    # 19 — Cajuína Q20 — algebra — dificil (Key D)
    add_item(
        19,
        "mandacaru:2026:On-line:Cajuína:Q20",
        "algebra",
        "dificil",
        "cofrinho_moedas_1_real_e_50_centavos",
        "Determinação da quantidade de moedas de R$ 1,00 em um cofrinho com 14 moedas (de R$ 1 e R$ 0,50) somando R$ 10,50",
        "Se todas fossem de R$ 0,50, somariam R$ 7,00; faltam R$ 3,50, e cada troca por R$ 1 acrescenta R$ 0,50 => 3,50 / 0,50 = 7 moedas de R$ 1.",
        "14 moedas (apenas de R$ 1,00 e R$ 0,50) totalizando R$ 10,50.",
        "Número de moedas de R$ 1,00 no cofrinho.",
        "Resolver por suposição falsa (ou sistema simples) sem precisar de álgebra avançada.",
        "Moedas no cofrinho da festa junina",
        (
            "Para comprar doces na festa junina, Bia abriu seu cofrinho e encontrou exatamente $14$ moedas, "
            "sendo algumas de $\\text{R\\$}\\,1{,}00$ e as demais de $\\text{R\\$}\\,0{,}50$, totalizando "
            "$\\text{R\\$}\\,10{,}50$. Quantas moedas de $\\text{R\\$}\\,1{,}00$ havia no cofrinho?"
        ),
        "Imagine que todas as $14$ moedas fossem de $\\text{R\\$}\\,0{,}50$ (dando $\\text{R\\$}\\,7{,}00$): cada moeda trocada para $\\text{R\\$}\\,1{,}00$ aumenta o total em $\\text{R\\$}\\,0{,}50$.",
        (
            "Se as $14$ moedas fossem de $\\text{R\\$}\\,0{,}50$, o valor seria $\\text{R\\$}\\,7{,}00$. "
            "A diferença até $\\text{R\\$}\\,10{,}50$ é de $\\text{R\\$}\\,3{,}50$. Como cada moeda de $\\text{R\\$}\\,1{,}00$ "
            "acrescenta $\\text{R\\$}\\,0{,}50$ em relação à de cinquenta centavos, há $\\dfrac{3{,}50}{0{,}50} = 7$ "
            "moedas de $\\text{R\\$}\\,1{,}00$ (e $7$ de $\\text{R\\$}\\,0{,}50$).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = next(x for x in range(15) if x*100 + (14-x)*50 == 1050)",
        "7",
        [("A", "$5$"), ("B", "$6$"), ("C", "$8$"), ("D", "$7$"), ("E", "$9$")],
        "D",
    )

    # 20 — Lampião Q01 — geometria — facil (Key E, SVG)
    add_item(
        20,
        "mandacaru:2026:On-line:Lampião:Q01",
        "geometria",
        "facil",
        "vela_triangular_jangada_pitagoras_3_4_5",
        "Comprimento da borda inclinada (hipotenusa) de uma vela triangular retangular de jangada com base 3 m e mastro 4 m",
        "sqrt(3² + 4²) = sqrt(25) = 5 m.",
        "Vela em formato de triângulo retângulo de catetos 3 m e 4 m.",
        "Comprimento da costura diagonal (hipotenusa).",
        "Reconhecer o triângulo pitagórico 3-4-5 em contexto náutico nordestino.",
        "Costura diagonal na vela da jangada",
        (
            "Um pescador de Fortaleza vai reforçar com uma fita de lona a borda inclinada da vela de sua "
            "jangada, representada como um triângulo retângulo de base $3\\,\\text{m}$ e mastro vertical de "
            "$4\\,\\text{m}$. Quantos metros de fita de lona cobrem exatamente essa borda inclinada?"
        ),
        "Aplique o Teorema de Pitágoras aos catetos de $3\\,\\text{m}$ e $4\\,\\text{m}$.",
        (
            "Pelo Teorema de Pitágoras, a hipotenusa mede $\\sqrt{3^2 + 4^2} = \\sqrt{9 + 16} = 5\\,\\text{m}$.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.isqrt(3**2 + 4**2)",
        "5",
        [("A", "$4{,}5\\,\\text{m}$"), ("B", "$6\\,\\text{m}$"), ("C", "$7\\,\\text{m}$"), ("D", "$3{,}5\\,\\text{m}$"), ("E", "$5\\,\\text{m}$")],
        "E",
        figure=QuestionFigure(
            url=fig_20,
            alt="Vela triangular retangular de jangada com base 3 m, mastro vertical 4 m e borda inclinada desconhecida",
            caption="Esquema da vela triangular da jangada com catetos 3 m e 4 m.",
        ),
        figure_archetype="triangulo_retangulo_vela_jangada",
    )

    # 21 — Lampião Q02 — teoria-dos-numeros — facil (Key A)
    add_item(
        21,
        "mandacaru:2026:On-line:Lampião:Q02",
        "teoria-dos-numeros",
        "facil",
        "encontro_periodico_medicoes_acude_oros",
        "Intervalo até o próximo encontro de dois técnicos que visitam o açude de Orós a cada 8 dias e a cada 12 dias",
        "mmc(8, 12) = 24 dias.",
        "Periodicidades de visita: 8 dias e 12 dias, começando juntos hoje.",
        "Dias até a próxima coincidência.",
        "Calcular mmc(8, 12) evitando multiplicar 8 × 12 = 96.",
        "Vistorias periódicas no açude de Orós",
        (
            "Dois técnicos monitoram o nível da água no açude de Orós: um realiza medições a cada $8$ dias e "
            "o outro a cada $12$ dias. Se ambos realizaram a vistoria juntos hoje, após quantos dias suas "
            "visitas coincidirão novamente pela primeira vez?"
        ),
        "Encontre o mínimo múltiplo comum entre $8$ e $12$ listando os múltiplos de $12$: $12, 24, 36, \\dots$",
        (
            "Como $8 = 2^3$ e $12 = 2^2 \\cdot 3$, o mínimo múltiplo comum é $\\operatorname{mmc}(8, 12) = 2^3 \\cdot 3 = 24$ dias.\n\n"
            "**Alternativa correta:** A."
        ),
        "import math\nCORRECT_LABEL = 'A'\nRESULT = math.lcm(8, 12)",
        "24",
        [("A", "$24$ dias"), ("B", "$20$ dias"), ("C", "$36$ dias"), ("D", "$48$ dias"), ("E", "$16$ dias")],
        "A",
    )

    # 22 — Lampião Q03 — algebra — facil (Key B)
    add_item(
        22,
        "mandacaru:2026:On-line:Lampião:Q03",
        "algebra",
        "facil",
        "porcentagens_sucessivas_ingresso_frevo",
        "Preço final de um ingresso de R$ 40 após desconto de 25% seguido de acréscimo de 10%",
        "40 · 0,75 = 30; 30 · 1,10 = 33 reais.",
        "Valor inicial de R$ 40,00; redução de 25% e depois aumento de 10% sobre o novo preço.",
        "Valor final do ingresso em reais.",
        "Aplicar fatores multiplicativos sucessivos (0,75 e 1,10) em vez de subtrair porcentagens diretamente.",
        "Desconto e reajuste no Museu do Frevo",
        (
            "O ingresso de uma mostra cultural no Recife custava $\\text{R\\$}\\,40{,}00$ e recebeu um desconto "
            "promocional de $25\\%$. No mês seguinte, o valor promocional sofreu um reajuste de $10\\%$ para cima. "
            "Quanto passou a custar o bilhete após essas duas alterações?"
        ),
        "Calcule primeiro $25\\%$ de desconto sobre $\\text{R\\$}\\,40{,}00$ (chegando a $\\text{R\\$}\\,30{,}00$) e só então some $10\\%$ desse valor.",
        (
            "Com o desconto de $25\\%$ (um quarto de $40$, isto é, $10$), o ingresso cai para $\\text{R\\$}\\,30{,}00$. "
            "Acrescentando $10\\%$ de $30$ ($\\text{R\\$}\\,3{,}00$), chega-se a **$\\text{R\\$}\\,33{,}00$**.\n\n"
            "**Alternativa correta:** B."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'B'\nRESULT = int(40 * Fraction(3, 4) * Fraction(11, 10))",
        "33",
        [("A", "$\\text{R\\$}\\,34{,}00$"), ("B", "$\\text{R\\$}\\,33{,}00$"), ("C", "$\\text{R\\$}\\,32{,}00$"), ("D", "$\\text{R\\$}\\,35{,}00$"), ("E", "$\\text{R\\$}\\,31{,}50$")],
        "B",
    )

    # 23 — Lampião Q04 — geometria — facil (Key C)
    add_item(
        23,
        "mandacaru:2026:On-line:Lampião:Q04",
        "geometria",
        "facil",
        "perimetro_circunferencia_roda_gigante",
        "Percurso de uma cabine em uma volta completa de uma roda-gigante de raio 15 m (usando π ≈ 3,14)",
        "C = 2 · 3,14 · 15 = 30 · 3,14 = 94,2 m.",
        "Roda-gigante circular com raio R = 15 m e aproximação π = 3,14.",
        "Distância percorrida em uma volta completa.",
        "Aplicar C = 2πR sem confundir com πR² (área) nem com πR.",
        "Volta completa na roda-gigante junina",
        (
            "No parque de diversões montado para o São João de Campina Grande, uma roda-gigante circular tem "
            "raio de $15\\,\\text{m}$. Adotando $\\pi \\approx 3{,}14$, qual distância aproximada uma cabine "
            "percorre ao completar exatamente uma volta inteira?"
        ),
        "Use a fórmula do comprimento da circunferência $C = 2\\pi R$, multiplicando $2 \\times 3{,}14 \\times 15$.",
        (
            "O comprimento de uma volta completa é:\n"
            "$$C = 2\\pi R \\approx 2 \\times 3{,}14 \\times 15 = 30 \\times 3{,}14 = 94{,}2\\,\\text{m}.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = round(2 * 3.14 * 15, 1)",
        "94.2",
        [("A", "$47{,}1\\,\\text{m}$"), ("B", "$70{,}6\\,\\text{m}$"), ("C", "$94{,}2\\,\\text{m}$"), ("D", "$88{,}4\\,\\text{m}$"), ("E", "$105{,}0\\,\\text{m}$")],
        "C",
    )

    # 24 — Lampião Q05 — logica — facil (Key D)
    add_item(
        24,
        "mandacaru:2026:On-line:Lampião:Q05",
        "logica",
        "facil",
        "contrapositiva_regra_gincana_cordel",
        "Aplicação de Modus Tollens (contrapositiva) à regra condicional da gincana de cordel",
        "(P -> Q) e ¬Q implicam logicamente ¬P: não recebeu selo dourado => não concluiu a prova de cordel.",
        "Regra verdadeira 'Se conclui a prova de cordel, recebe selo dourado' e fato 'Grupo Sertão não recebeu selo dourado'.",
        "Conclusão logicamente obrigatória.",
        "Distinguir a contrapositiva válida das falácias da recíproca e da inversa.",
        "Dedução lógica nas regras da gincana",
        (
            "O regulamento oficial de uma gincana cultural garante: *\"Se uma equipe conclui a prova de "
            "cordel, então ela recebe o selo dourado.\"* Ao final do evento, constatou-se que a Equipe Sertão "
            "**não** recebeu o selo dourado. Qual afirmação decorre logicamente com certeza absoluta?"
        ),
        "Pela contrapositiva de \"se $P$, então $Q$\": se $Q$ não aconteceu, então $P$ certamente não pode ter acontecido.",
        (
            "Se a Equipe Sertão tivesse concluído a prova de cordel, teria obrigatoriamente recebido o selo "
            "dourado. Como não o recebeu, concluímos com certeza que ela **não concluiu a prova de cordel** "
            "(regra *Modus Tollens*).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 'nao_concluiu_prova_cordel'",
        "nao_concluiu_prova_cordel",
        [
            ("A", "A Equipe Sertão concluiu a prova de cordel, mas perdeu pontos."),
            ("B", "Nenhuma outra equipe recebeu o selo dourado."),
            ("C", "A Equipe Sertão venceu a prova de música regional."),
            ("D", "A Equipe Sertão não concluiu a prova de cordel."),
            ("E", "Quem recebe o selo dourado sempre concluiu a prova de cordel."),
        ],
        "D",
    )

    # 25 — Lampião Q06 — logica — facil (Key E)
    add_item(
        25,
        "mandacaru:2026:On-line:Lampião:Q06",
        "logica",
        "facil",
        "sequencia_recursiva_passos_xaxado",
        "Próximo termo da sequência 3, 7, 15, 31, 63, ... obedecendo à lei a_{n+1} = 2a_n + 1",
        "Diferenças 4, 8, 16, 32 (próxima = 64) ou 2·63 + 1 = 127 (termos 2^k - 1).",
        "Cinco primeiros termos da sequência: 3, 7, 15, 31, 63.",
        "Sexto termo da sequência.",
        "Identificar a lei recursiva (dobro mais 1) ou a forma fechada 2^{n+1} - 1.",
        "Ritmo crescente na sequência de compassos",
        (
            "Em um exercício rítmico de percussão, o mestre propôs a sequência numérica $3,\\; 7,\\; 15,\\; 31,\\; 63,\\; \\dots$, "
            "na qual cada novo número é obtido dobrando o anterior e somando $1$. Qual número ocupa a próxima "
            "posição dessa sequência?"
        ),
        "Dobre $63$ ($126$) e adicione $1$ (ou note que as diferenças entre termos vizinhos dobram: $4, 8, 16, 32, 64$).",
        (
            "Aplicando a regra recursiva ao termo $63$: $2 \\times 63 + 1 = 126 + 1 = 127$.\n\n"
            "**Alternativa correta:** E."
        ),
        "seq = [3]\nfor _ in range(5):\n    seq.append(2 * seq[-1] + 1)\nCORRECT_LABEL = 'E'\nRESULT = seq[-1]",
        "127",
        [("A", "$95$"), ("B", "$119$"), ("C", "$125$"), ("D", "$126$"), ("E", "$127$")],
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
