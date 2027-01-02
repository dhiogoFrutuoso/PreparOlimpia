"""Gera o lote mandacaru_b6 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b6"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_canteiro_paralelogramo() -> str:
    """Ilustração contextualizada: paralelogramo com base 14 m, altura 6 m e lado oblíquo 7 m."""
    svg = EditorialSvg(
        390,
        220,
        aria_label="Canteiro em formato de paralelogramo com base inferior de 14 m, altura vertical tracejada de 6 m e borda lateral inclinada de 7 m",
        bg=T["bg"],
    )
    # Base 14 m -> 224 px (x=54..278, y=170); deslocamento horizontal topo +50 px, altura 96 px (y=74)
    pA, pB, pC, pD = (54.0, 170.0), (278.0, 170.0), (328.0, 74.0), (104.0, 74.0)
    svg.polygon([pA, pB, pC, pD], fill=T["cactus_soft"], stroke=T["cactus"], stroke_width=2.5)
    # Altura tracejada de D até base AB
    svg.line(pD[0], pD[1], pD[0], pA[1], stroke=T["crimson"], stroke_width=2.0, dash="5,4")
    ra = 10.0
    svg.line(pD[0] + ra, pA[1], pD[0] + ra, pA[1] - ra, stroke=T["crimson"], stroke_width=1.4)
    svg.line(pD[0], pA[1] - ra, pD[0] + ra, pA[1] - ra, stroke=T["crimson"], stroke_width=1.4)

    svg.text((pA[0] + pB[0]) / 2, pA[1] + 24, "base = 14 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pD[0] + 10, (pD[1] + pA[1]) / 2 + 4, "h = 6 m", size=13, weight=700, fill=T["crimson"])
    svg.text((pB[0] + pC[0]) / 2 + 16, (pB[1] + pC[1]) / 2 + 4, "7 m", size=13, weight=700, fill=T["muted"])

    fname = "mandacaru-b6-02-canteiro-paralelogramo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_angulo_externo_triangulo() -> str:
    """Ilustração contextualizada: triângulo com dois internos 48° e 67° e ângulo externo e no prolongamento."""
    svg = EditorialSvg(
        390,
        220,
        aria_label="Triângulo com dois ângulos internos medindo 48 graus e 67 graus, e base prolongada à direita exibindo o ângulo externo desconhecido e",
        bg=T["bg"],
    )
    pA, pB, pC = (64.0, 174.0), (242.0, 174.0), (176.0, 52.0)
    pExt = (336.0, 174.0)

    svg.polygon([pA, pB, pC], fill=T["sun_soft"], stroke=T["ink"], stroke_width=2.3)
    svg.line(pB[0], pB[1], pExt[0], pExt[1], stroke=T["terracotta"], stroke_width=2.6)

    svg.text(pA[0] + 34, pA[1] - 10, "48°", size=13, weight=700, fill=T["cactus"])
    svg.text(pC[0] - 4, pC[1] + 34, "67°", size=13, weight=700, fill=T["cactus"], anchor="middle")
    svg.text(pB[0] + 34, pB[1] - 14, "e = ?", size=14, weight=700, fill=T["crimson"])
    svg.text(195.0, 202.0, "Base prolongada em linha reta", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b6-08-angulo-externo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_cruz_cinco_quadrados() -> str:
    """Ilustração contextualizada: cruz simétrica formada por 5 quadrados congruentes de 4 cm de lado."""
    svg = EditorialSvg(
        320,
        260,
        aria_label="Figura em cruz simétrica formada por cinco quadrados iguais de 4 cm de lado, um no centro e quatro acoplados em cada borda",
        bg=T["bg"],
    )
    s = 54.0
    cx, cy = 160.0 - s / 2, 122.0 - s / 2
    coords = [(cx, cy), (cx - s, cy), (cx + s, cy), (cx, cy - s), (cx, cy + s)]
    for x, y in coords:
        svg.rect(x, y, s, s, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.4)

    svg.text(cx + s / 2, cy - s - 10, "4 cm", size=13, weight=700, fill=T["crimson"], anchor="middle")
    svg.text(cx + 2 * s + 12, cy + s / 2 + 4, "4 cm", size=13, weight=700, fill=T["crimson"])
    svg.text(160.0, 242.0, "5 quadrados congruentes de 4 cm", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b6-13-cruz-cinco-quadrados.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_hexagono_diagonais() -> str:
    """Ilustração contextualizada: hexágono convexo destacando os 6 vértices e 3 diagonais saindo de um vértice."""
    svg = EditorialSvg(
        320,
        240,
        aria_label="Hexágono convexo regular com seis vértices e três diagonais tracejadas partindo de um único vértice",
        bg=T["bg"],
    )
    cx, cy, R = 160.0, 114.0, 76.0
    pts = [
        (cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)))
        for a in range(0, 360, 60)
    ]
    svg.polygon(pts, fill=T["sky_soft"], stroke=T["ink"], stroke_width=2.3)
    # 3 diagonais partindo do vértice 0 (direita) até vértices 2, 3 e 4
    for idx in (2, 3, 4):
        svg.line(pts[0][0], pts[0][1], pts[idx][0], pts[idx][1], stroke=T["crimson"], stroke_width=1.8, dash="5,4")

    for x, y in pts:
        svg.circle(x, y, 4.0, fill=T["terracotta"], stroke="none")

    svg.text(cx, cy + R + 28, "Hexágono convexo (6 vértices)", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b6-20-hexagono-diagonais.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_02 = build_svg_canteiro_paralelogramo()
    fig_08 = build_svg_angulo_externo_triangulo()
    fig_13 = build_svg_cruz_cinco_quadrados()
    fig_20 = build_svg_hexagono_diagonais()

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

    # 01 — Luiz Gonzaga Presencial Q07 — algebra — facil (Key A)
    add_item(
        1,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q07",
        "algebra",
        "facil",
        "conversao_massa_quilogramas_gramas_tapioca",
        "Soma de massas em unidades mistas: 2 kg e 350 g mais 650 g de goma de tapioca totalizando 3 kg",
        "2350 g + 650 g = 3000 g = 3 kg.",
        "Um saco com 2 kg e 350 g e outro pacote com 650 g de goma de tapioca.",
        "Massa somada dos dois pacotes expressa em quilogramas.",
        "Agrupar 350 g + 650 g = 1.000 g = 1 kg para somar aos 2 kg.",
        "Pesagem de goma de tapioca na feira",
        (
            "Para preparar tapiocas na festa da escola, Dona Marta comprou um saco de goma pesando "
            "$2\\,\\text{kg}$ e $350\\,\\text{g}$ e outro pacotinho pesando $650\\,\\text{g}$. Juntando "
            "as duas embalagens, quantos quilogramas exatos de goma ela levou?"
        ),
        "Some primeiro as gramas ($350\\,\\text{g} + 650\\,\\text{g} = 1\\,000\\,\\text{g} = 1\\,\\text{kg}$) e junte aos $2\\,\\text{kg}$.",
        (
            "Somando as frações em gramas: $350 + 650 = 1\\,000\\,\\text{g} = 1\\,\\text{kg}$. "
            "Logo, o total comprado é $2 + 1 = 3\\,\\text{kg}$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (2350 + 650) // 1000",
        "3",
        [("A", "$3\\,\\text{kg}$"), ("B", "$2{,}9\\,\\text{kg}$"), ("C", "$3{,}1\\,\\text{kg}$"), ("D", "$2{,}8\\,\\text{kg}$"), ("E", "$3{,}5\\,\\text{kg}$")],
        "A",
    )

    # 02 — Luiz Gonzaga Presencial Q08 — geometria — medio (Key B, SVG)
    add_item(
        2,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q08",
        "geometria",
        "medio",
        "area_paralelogramo_horta_altura_vs_lado",
        "Área de uma horta em paralelogramo de base 14 m, altura perpendicular 6 m e lado inclinado 7 m",
        "Área = base × altura perpendicular = 14 × 6 = 84 m² (o lado oblíquo de 7 m não entra no cálculo da área).",
        "Paralelogramo com base 14 m, altura 6 m e borda lateral inclinada de 7 m.",
        "Área plantada em m².",
        "Selecionar a altura perpendicular (6 m) em vez do lado oblíquo distrator (7 m).",
        "Horta medicinal em formato de paralelogramo",
        (
            "Na horta comunitária escolar, o canteiro de ervas medicinais tem formato de paralelogramo com "
            "base de $14\\,\\text{m}$, altura perpendicular de $6\\,\\text{m}$ e borda inclinada de $7\\,\\text{m}$, "
            "segundo o esquema. Qual área de plantio esse canteiro oferece?"
        ),
        "A área de qualquer paralelogramo é $\\text{base} \\times \\text{altura perpendicular}$ — não multiplique pelo lado inclinado ($7\\,\\text{m}$).",
        (
            "Multiplicando a base pela altura perpendicular: $A = 14 \\times 6 = 84\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 14 * 6",
        "84",
        [("A", "$98\\,\\text{m}^2$"), ("B", "$84\\,\\text{m}^2$"), ("C", "$42\\,\\text{m}^2$"), ("D", "$72\\,\\text{m}^2$"), ("E", "$90\\,\\text{m}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_02,
            alt="Canteiro em paralelogramo com base 14 m, altura perpendicular 6 m e borda inclinada 7 m",
            caption="Canteiro de ervas em paralelogramo com base 14 m e altura 6 m.",
        ),
        figure_archetype="paralelogramo_area_distrator_inclinado",
    )

    # 03 — Luiz Gonzaga Presencial Q09 — algebra — medio (Key C)
    add_item(
        3,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q09",
        "algebra",
        "medio",
        "proporcionalidade_inversa_pintura_mural",
        "Tempo necessário para 6 pintores concluírem um mural que 4 pintores no mesmo ritmo terminam em 9 horas",
        "Trabalho total = 4 × 9 = 36 pintores-hora => com 6 pintores: 36 / 6 = 6 horas.",
        "4 pintores levam 9 horas; nova equipe com 6 pintores no mesmo ritmo.",
        "Número de horas gasto pela equipe maior.",
        "Reconhecer grandezas inversamente proporcionais (mais pintores → menos horas).",
        "Pintura coletiva de mural na escola",
        (
            "Quatro artistas locais trabalhando juntos no mesmo ritmo levam $9$ horas para concluir um grande "
            "mural de grafite no muro da escola. Se a equipe fosse reforçada para $6$ artistas com o mesmo "
            "ritmo individual, em quantas horas o mesmo mural ficaria pronto?"
        ),
        "Mais artistas trabalhando juntos reduzem o tempo: calcule o esforço total ($4 \\times 9 = 36$ horas-artista) e divida pelos $6$ artistas.",
        (
            "Sendo grandezas inversamente proporcionais, $4 \\times 9 = 6 \\times t \\implies 36 = 6t \\implies t = 6$ horas.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (4 * 9) // 6",
        "6",
        [("A", "$4\\,\\text{h}$"), ("B", "$5\\,\\text{h}$"), ("C", "$6\\,\\text{h}$"), ("D", "$7\\,\\text{h}$"), ("E", "$13{,}5\\,\\text{h}$")],
        "C",
    )

    # 04 — Luiz Gonzaga Presencial Q10 — algebra — medio (Key D)
    add_item(
        4,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q10",
        "algebra",
        "medio",
        "fracao_restante_estrada_caminhao_pipa",
        "Quilômetros restantes em uma estrada rural de 64 km após um caminhão-pipa percorrer 3/8 do percurso",
        "Faltam 5/8 de 64 km => (5 × 64) / 8 = 5 × 8 = 40 km.",
        "Estrada de 64 km; 3/8 já percorridos.",
        "Distância que ainda falta percorrer.",
        "Subtrair 3/8 de 1 (obtendo 5/8) antes de multiplicar por 64 km.",
        "Percurso restante do caminhão-pipa",
        (
            "Um caminhão-pipa segue por uma estrada rural de $64\\,\\text{km}$ rumo a uma comunidade do "
            "sertão e já completou $\\dfrac{3}{8}$ de toda a distância. Quantos quilômetros ainda faltam "
            "até o destino?"
        ),
        "Se já rodou $\\dfrac{3}{8}$, faltam $\\dfrac{5}{8}$ de $64\\,\\text{km}$; calcule primeiro $\\dfrac{1}{8}$ de $64$ ($8\\,\\text{km}$).",
        (
            "Cada oitavo da estrada equivale a $\\dfrac{64}{8} = 8\\,\\text{km}$. Como faltam $8 - 3 = 5$ "
            "oitavos, restam $5 \\times 8 = 40\\,\\text{km}$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 64 - (64 * 3 // 8)",
        "40",
        [("A", "$24\\,\\text{km}$"), ("B", "$32\\,\\text{km}$"), ("C", "$36\\,\\text{km}$"), ("D", "$40\\,\\text{km}$"), ("E", "$48\\,\\text{km}$")],
        "D",
    )

    # 05 — Luiz Gonzaga Presencial Q11 — logica — medio (Key E)
    add_item(
        5,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q11",
        "logica",
        "medio",
        "sequencia_quadrados_perfeitos_tampinhas",
        "Quantidade de tampinhas necessárias para montar o 9º quadrado cheio na sequência 1, 4, 9, 16, 25, ...",
        "A n-ésima figura é um quadrado n × n com n² tampinhas => para n = 9: 9² = 81 tampinhas.",
        "Cinco primeiras configurações quadradas usando 1, 4, 9, 16 e 25 tampinhas.",
        "Número de tampinhas na 9ª configuração.",
        "Identificar a lei quadrática n² na sequência visual.",
        "Mosaicos quadrados com tampinhas recicladas",
        (
            "Na oficina de reciclagem, Kauê monta quadrados preenchidos com tampinhas coloridas seguindo a "
            "sequência $1,\\; 4,\\; 9,\\; 16,\\; 25,\\; \\dots$ nas cinco primeiras figuras. Mantendo essa "
            "mesma regra de formação, quantas tampinhas comporão a $9^\\text{a}$ figura?"
        ),
        "Observe que cada figura corresponde ao quadrado de sua posição: $1^2, 2^2, 3^2, 4^2, 5^2, \\dots$",
        (
            "Na $n$-ésima figura utilizam-se $n^2$ tampinhas. Logo, na $9^\\text{a}$ figura serão necessárias "
            "$9^2 = 81$ tampinhas.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 9**2",
        "81",
        [("A", "$49$"), ("B", "$64$"), ("C", "$72$"), ("D", "$100$"), ("E", "$81$")],
        "E",
    )

    # 06 — Luiz Gonzaga Presencial Q12 — algebra — medio (Key A)
    add_item(
        6,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q12",
        "algebra",
        "medio",
        "consumo_combustivel_estrada_interior",
        "Litros de combustível gastos em 234 km por um automóvel com rendimento de 13 km/L",
        "234 / 13 = 18 litros.",
        "Rendimento rodoviário de 13 km/L e distância de 234 km.",
        "Consumo total de combustível em litros.",
        "Executar divisão exata 234 ÷ 13.",
        "Consumo de combustível na viagem ao sertão",
        (
            "Um automóvel econômico percorre em média $13\\,\\text{km}$ com cada litro de combustível na "
            "rodovia. Para completar uma viagem de $234\\,\\text{km}$ entre duas cidades do interior, "
            "quantos litros de combustível serão consumidos?"
        ),
        "Divida a distância total ($234\\,\\text{km}$) pelo rendimento por litro ($13\\,\\text{km/L}$).",
        (
            "Efetuando a divisão: $\\dfrac{234}{13} = 18$ litros (verificação: $13 \\times 18 = 130 + 104 = 234$).\n\n"
            "**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 234 // 13",
        "18",
        [("A", "$18\\,\\text{L}$"), ("B", "$16\\,\\text{L}$"), ("C", "$19\\,\\text{L}$"), ("D", "$21\\,\\text{L}$"), ("E", "$14\\,\\text{L}$")],
        "A",
    )

    # 07 — Luiz Gonzaga Presencial Q13 — algebra — medio (Key B)
    add_item(
        7,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q13",
        "algebra",
        "medio",
        "equacao_linear_peso_cacho_bananas",
        "Resolução de x + 3 = 2x - 1 para descobrir a massa de um cacho de bananas na feira",
        "x + 3 = 2x - 1 => 3 + 1 = 2x - x => x = 4 kg.",
        "Massa x de um cacho satisfazendo x + 3 = 2x - 1.",
        "Massa do cacho em quilogramas.",
        "Isolar a incógnita x em uma equação linear simples.",
        "Equilíbrio de massas na banca de frutas",
        (
            "Na banca de frutas, um cacho de bananas pesa $x$ quilogramas. Sabe-se que o peso desse cacho "
            "somado a $3\\,\\text{kg}$ de mamão equivale exatamente ao dobro do peso do cacho menos $1\\,\\text{kg}$ "
            "($x + 3 = 2x - 1$). Quantos quilogramas pesa esse cacho de bananas?"
        ),
        "Subtraia $x$ dos dois lados de $x + 3 = 2x - 1$ e depois some $1$ aos dois lados.",
        (
            "Resolvendo a equação: $x + 3 = 2x - 1 \\implies 3 + 1 = 2x - x \\implies x = 4\\,\\text{kg}$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 3 + 1",
        "4",
        [("A", "$2\\,\\text{kg}$"), ("B", "$4\\,\\text{kg}$"), ("C", "$5\\,\\text{kg}$"), ("D", "$3\\,\\text{kg}$"), ("E", "$6\\,\\text{kg}$")],
        "B",
    )

    # 08 — Luiz Gonzaga Presencial Q14 — geometria — medio (Key C, SVG)
    add_item(
        8,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q14",
        "geometria",
        "medio",
        "teorema_angulo_externo_triangulo_ponte",
        "Medida do ângulo externo e de um triângulo cujos dois ângulos internos não adjacentes medem 48° e 67°",
        "Teorema do Ângulo Externo: e = 48° + 67° = 115°.",
        "Triângulo com dois ângulos internos 48° e 67° e base prolongada formando ângulo externo e.",
        "Medida em graus do ângulo externo e.",
        "Aplicar diretamente e = α + β sem precisar calcular o terceiro ângulo interno (65°).",
        "Teorema do ângulo externo na treliça",
        (
            "Na estrutura triangular desenhada abaixo, dois ângulos internos medem $48^\\circ$ e $67^\\circ$, "
            "e a base foi prolongada em linha reta para a direita formando o ângulo externo $e$. Quantos "
            "graus mede esse ângulo $e$?"
        ),
        "Pelo Teorema do Ângulo Externo, qualquer ângulo externo de um triângulo é igual à soma dos dois ângulos internos não adjacentes a ele.",
        (
            "Somando os dois ângulos internos não adjacentes: $e = 48^\\circ + 67^\\circ = 115^\\circ$ "
            "(o terceiro interno mede $65^\\circ$, e $180^\\circ - 65^\\circ = 115^\\circ$).\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 48 + 67",
        "115",
        [("A", "$65^\\circ$"), ("B", "$105^\\circ$"), ("C", "$115^\\circ$"), ("D", "$125^\\circ$"), ("E", "$113^\\circ$")],
        "C",
        figure=QuestionFigure(
            url=fig_08,
            alt="Triângulo com ângulos internos 48 graus e 67 graus e ângulo externo e sobre a base prolongada",
            caption="Triângulo com internos 48° e 67° destacando o ângulo externo e.",
        ),
        figure_archetype="triangulo_angulo_externo",
    )

    # 09 — Luiz Gonzaga Presencial Q15 — geometria — dificil (Key D)
    add_item(
        9,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q15",
        "geometria",
        "dificil",
        "area_triangulo_obtusangulo_altura_externa",
        "Área de um triângulo obtusângulo com base de 12 cm e altura perpendicular externa de 7 cm",
        "A = (base × altura) / 2 = (12 × 7) / 2 = 42 cm².",
        "Triângulo obtusângulo de base 12 cm cuja altura perpendicular cai no prolongamento da base medindo 7 cm.",
        "Superfície do triângulo em cm².",
        "Reforçar que a fórmula (b × h)/2 continua válida mesmo quando a altura é externa ao triângulo.",
        "Triângulo obtusângulo com altura externa",
        (
            "Um recortado triangular obtusângulo de papel colorido possui base horizontal medindo $12\\,\\text{cm}$, "
            "e a altura perpendicular baixada do vértice superior até a reta da base cai fora do triângulo, "
            "medindo $7\\,\\text{cm}$. Qual superfície esse recorte triangular ocupa?"
        ),
        "Mesmo quando a altura cai no prolongamento externo da base, a fórmula da área permanece $\\dfrac{\\text{base} \\times \\text{altura}}{2}$.",
        (
            "Aplicando a fórmula da área triangular:\n"
            "$$A = \\frac{12 \\times 7}{2} = 6 \\times 7 = 42\\,\\text{cm}^2.$$\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (12 * 7) // 2",
        "42",
        [("A", "$28\\,\\text{cm}^2$"), ("B", "$36\\,\\text{cm}^2$"), ("C", "$84\\,\\text{cm}^2$"), ("D", "$42\\,\\text{cm}^2$"), ("E", "$48\\,\\text{cm}^2$")],
        "D",
    )

    # 10 — Luiz Gonzaga Presencial Q16 — algebra — dificil (Key E)
    add_item(
        10,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q16",
        "algebra",
        "dificil",
        "divisao_proporcional_coral_infantil",
        "Número de meninas em um coral de 45 crianças distribuídas na razão de 4 meninas para cada 5 meninos",
        "Cada bloco tem 4 + 5 = 9 crianças; 45 / 9 = 5 blocos => 5 × 4 = 20 meninas.",
        "Total de 45 integrantes; razão 4 meninas para 5 meninos.",
        "Quantidade de meninas no coral.",
        "Dividir 45 pela soma das partes (4 + 5 = 9) e multiplicar pelas 4 partes correspondentes às meninas.",
        "Proporção de vozes no coral escolar",
        (
            "O coral infantil de uma escola municipal reúne $45$ estudantes, distribuídos na proporção exata "
            "de $4$ meninas para cada $5$ meninos. Quantas meninas participam desse coral?"
        ),
        "Agrupe em blocos de $4 + 5 = 9$ estudantes: descubra quantos blocos cabem em $45$ e multiplique por $4$.",
        (
            "Dividindo $45$ em grupos proporcionais de $4 + 5 = 9$ integrantes, formam-se $\\dfrac{45}{9} = 5$ "
            "grupos. Logo, há $5 \\times 4 = 20$ meninas (e $25$ meninos).\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (45 // (4 + 5)) * 4",
        "20",
        [("A", "$15$"), ("B", "$18$"), ("C", "$22$"), ("D", "$25$"), ("E", "$20$")],
        "E",
    )

    # 11 — Luiz Gonzaga Presencial Q17 — combinatoria — dificil (Key A)
    add_item(
        11,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q17",
        "combinatoria",
        "dificil",
        "senhas_tres_digitos_pares_distintos",
        "Quantidade de códigos de 3 dígitos distintos formados apenas com os algarismos pares 2, 4, 6 e 8",
        "4 opções para o 1º dígito × 3 para o 2º × 2 para o 3º = 24 códigos.",
        "Conjunto de dígitos {2, 4, 6, 8}; códigos de 3 posições sem repetição.",
        "Total de códigos possíveis.",
        "Aplicar contagem decrescente 4 × 3 × 2 pela proibição de repetição.",
        "Códigos de três algarismos pares sem repetição",
        (
            "Para cadastrar armários da biblioteca, a bibliotecária cria códigos de $3$ algarismos **distintos** "
            "usando somente os dígitos pares $2$, $4$, $6$ e $8$. Quantos códigos diferentes podem ser gerados?"
        ),
        "Escolha $4$ opções para a $1^\\text{a}$ posição, $3$ restantes para a $2^\\text{a}$ e $2$ para a $3^\\text{a}$: multiplique $4 \\times 3 \\times 2$.",
        (
            "Sem repetir dígitos, há $4 \\times 3 \\times 2 = 24$ códigos distintos.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 4 * 3 * 2",
        "24",
        [("A", "$24$"), ("B", "$12$"), ("C", "$16$"), ("D", "$36$"), ("E", "$64$")],
        "A",
    )

    # 12 — Luiz Gonzaga Presencial Q18 — algebra — dificil (Key B)
    add_item(
        12,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q18",
        "algebra",
        "dificil",
        "lucro_liquido_venda_picoles_caja",
        "Lucro líquido ao vender 30 picolés de cajá por R$ 3,50 cada após gastar R$ 45,00 nos ingredientes",
        "Receita = 30 × 3,50 = R$ 105,00 => lucro líquido = 105 - 45 = R$ 60,00.",
        "Custo fixo R$ 45,00; venda de 30 picolés a R$ 3,50 cada.",
        "Lucro líquido final em reais.",
        "Calcular receita bruta (30 × 3,50 = 105) e subtrair o custo inicial (45).",
        "Lucro na venda de picolés de cajá",
        (
            "Seu Raimundo investiu $\\text{R\\$}\\,45{,}00$ em frutas e palitos para fabricar $30$ picolés "
            "caseiros de cajá. Na praça, ele vendeu todos os $30$ picolés por $\\text{R\\$}\\,3{,}50$ cada. "
            "Descontando o investimento inicial, qual foi o lucro líquido dele?"
        ),
        "Multiplique $30 \\times 3{,}50$ para descobrir quanto entrou no caixa ($\\text{R\\$}\\,105{,}00$) e subtraia os $\\text{R\\$}\\,45{,}00$ gastos.",
        (
            "O faturamento bruto foi $30 \\times 3{,}50 = \\text{R\\$}\\,105{,}00$. Subtraindo o gasto de "
            "$\\text{R\\$}\\,45{,}00$, o lucro líquido foi $105 - 45 = \\text{R\\$}\\,60{,}00$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = int(30 * 3.50) - 45",
        "60",
        [("A", "$\\text{R\\$}\\,55{,}00$"), ("B", "$\\text{R\\$}\\,60{,}00$"), ("C", "$\\text{R\\$}\\,65{,}00$"), ("D", "$\\text{R\\$}\\,75{,}00$"), ("E", "$\\text{R\\$}\\,105{,}00$")],
        "B",
    )

    # 13 — Luiz Gonzaga Presencial Q19 — geometria — dificil (Key C, SVG)
    add_item(
        13,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q19",
        "geometria",
        "dificil",
        "perimetro_cruz_cinco_quadrados_4cm",
        "Perímetro externo de uma cruz simétrica formada por 5 quadrados congruentes de 4 cm de lado",
        "Cada um dos 4 braços da cruz expõe exatamente 3 bordas externas de 4 cm => 4 × 3 = 12 segmentos => 12 × 4 = 48 cm.",
        "Cruz composta por 1 quadrado central e 4 quadrados acoplados em suas bordas, cada um com lado 4 cm.",
        "Comprimento total da borda externa da cruz.",
        "Contar apenas os 12 segmentos externos (evitando multiplicar 5 × 16 = 80 cm).",
        "Borda externa da cruz de azulejos",
        (
            "Cinco azulejos quadrados idênticos, cada um medindo $4\\,\\text{cm}$ de lado, foram colados "
            "formando a cruz simétrica ilustrada (um no centro e quatro acoplados em suas bordas). Quanto mede "
            "a extensão somada de todas as bordas externas dessa cruz?"
        ),
        "O quadrado do meio fica totalmente cercado; cada uma das $4$ pontas da cruz contribui com $3$ lados externos ($4 \\times 3 = 12$ segmentos de $4\\,\\text{cm}$).",
        (
            "Contando os segmentos externos ao redor das quatro pontas da cruz, há $4 \\times 3 = 12$ segmentos "
            "de $4\\,\\text{cm}$, totalizando $12 \\times 4 = 48\\,\\text{cm}$.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 12 * 4",
        "48",
        [("A", "$32\\,\\text{cm}$"), ("B", "$40\\,\\text{cm}$"), ("C", "$48\\,\\text{cm}$"), ("D", "$64\\,\\text{cm}$"), ("E", "$80\\,\\text{cm}$")],
        "C",
        figure=QuestionFigure(
            url=fig_13,
            alt="Cruz simétrica formada por cinco quadrados congruentes de 4 cm de lado",
            caption="Cruz montada com 5 quadrados idênticos de 4 cm de lado.",
        ),
        figure_archetype="cruz_cinco_quadrados_perimetro",
    )

    # 14 — Luiz Gonzaga Presencial Q20 — algebra — dificil (Key D)
    add_item(
        14,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q20",
        "algebra",
        "dificil",
        "partilha_proporcional_premio_feira_ciencias",
        "Divisão diretamente proporcional de R$ 240,00 em partes proporcionais a 3, 2 e 1 para o pódio da feira de ciências",
        "Total de partes = 3 + 2 + 1 = 6; cada parte = 240 / 6 = R$ 40 => 1º lugar recebe 3 × 40 = R$ 120,00.",
        "Prêmio de R$ 240,00 dividido proporcionalmente a 3 (1º), 2 (2º) e 1 (3º).",
        "Quantia recebida pelo 1º colocado.",
        "Dividir o prêmio pela soma dos pesos (6) e multiplicar por 3.",
        "Partilha proporcional na feira de ciências",
        (
            "Um prêmio de incentivo de $\\text{R\\$}\\,240{,}00$ será repartido entre os três melhores "
            "projetos da feira de ciências em partes proporcionais a $3$, $2$ e $1$ ($3$ partes para o $1^\\circ$ "
            "lugar, $2$ partes para o $2^\\circ$ e $1$ parte para o $3^\\circ$). Quanto recebe o projeto campeão?"
        ),
        "Some as cotas ($3 + 2 + 1 = 6$ partes iguais), descubra o valor de $1$ parte ($240 \\div 6$) e multiplique por $3$.",
        (
            "O prêmio é dividido em $3 + 2 + 1 = 6$ partes iguais de $\\dfrac{240}{6} = \\text{R\\$}\\,40{,}00$ cada. "
            "O projeto campeão recebe $3 \\times 40 = \\text{R\\$}\\,120{,}00$.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (240 // (3 + 2 + 1)) * 3",
        "120",
        [("A", "$\\text{R\\$}\\,80{,}00$"), ("B", "$\\text{R\\$}\\,90{,}00$"), ("C", "$\\text{R\\$}\\,100{,}00$"), ("D", "$\\text{R\\$}\\,120{,}00$"), ("E", "$\\text{R\\$}\\,140{,}00$")],
        "D",
    )

    # 15 — Zumbi dos Palmares Presencial Q01 — geometria — facil (Key E)
    add_item(
        15,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q01",
        "geometria",
        "facil",
        "angulos_complementares_esquadro_37",
        "Cálculo do ângulo complementar de 37° em um esquadro retangular dividido em dois setores",
        "90° - 37° = 53°.",
        "Dois ângulos complementares (soma 90°), sendo um deles 37°.",
        "Medida em graus do complemento.",
        "Distinguir complementar (90°) de suplementar (180°).",
        "Ângulo complementar no corte de madeira",
        (
            "Um marceneiro dividiu um canto reto ($90^\\circ$) de uma tábua de madeira em dois ângulos "
            "complementares. Se o primeiro corte formou um ângulo de $37^\\circ$, qual é a medida do outro ângulo?"
        ),
        "Ângulos complementares somam exatamente $90^\\circ$: subtraia $37^\\circ$ de $90^\\circ$.",
        (
            "Subtraindo de $90^\\circ$: $90^\\circ - 37^\\circ = 53^\\circ$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 90 - 37",
        "53",
        [("A", "$43^\\circ$"), ("B", "$63^\\circ$"), ("C", "$143^\\circ$"), ("D", "$57^\\circ$"), ("E", "$53^\\circ$")],
        "E",
    )

    # 16 — Zumbi dos Palmares Presencial Q02 — teoria-dos-numeros — facil (Key A)
    add_item(
        16,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q02",
        "teoria-dos-numeros",
        "facil",
        "mdc_corte_fitas_36_e_48",
        "Maior comprimento inteiro igual (MDC) para cortar dois rolos de fita de 36 m e 48 m sem sobras",
        "mdc(36, 48) = 12 m (rendendo 3 pedaços azuis e 4 amarelos).",
        "Dois rolos de fita medindo 36 m e 48 m cortados em pedaços iguais de maior tamanho possível.",
        "Comprimento máximo de cada pedaço em metros.",
        "Aplicar MDC de 36 e 48 (evitando divisores comuns menores como 6 ou 4).",
        "Corte sem sobras de fitas coloridas",
        (
            "Uma costureira tem um rolo de fita azul de $36\\,\\text{m}$ e um rolo de fita amarela de "
            "$48\\,\\text{m}$. Ela precisa cortar ambos os rolos em tiras do **maior comprimento possível**, "
            "todas exatamente do mesmo tamanho e sem sobras. Quanto medirá cada tira?"
        ),
        "Procure o máximo divisor comum $\\operatorname{mdc}(36, 48)$: ambos os números são múltiplos de $12$.",
        (
            "Como $36 = 12 \\times 3$ e $48 = 12 \\times 4$ (com $3$ e $4$ coprimos), o maior comprimento comum "
            "é $\\operatorname{mdc}(36, 48) = 12\\,\\text{m}$.\n\n**Alternativa correta:** A."
        ),
        "import math\nCORRECT_LABEL = 'A'\nRESULT = math.gcd(36, 48)",
        "12",
        [("A", "$12\\,\\text{m}$"), ("B", "$6\\,\\text{m}$"), ("C", "$8\\,\\text{m}$"), ("D", "$9\\,\\text{m}$"), ("E", "$18\\,\\text{m}$")],
        "A",
    )

    # 17 — Zumbi dos Palmares Presencial Q03 — logica — facil (Key B)
    add_item(
        17,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q03",
        "logica",
        "facil",
        "sequencia_soma_dois_anteriores_fibonacci",
        "Sétimo termo da sequência aditiva 2, 3, 5, 8, 13, 21, ... onde cada termo soma os dois precedentes",
        "13 + 21 = 34.",
        "Seis primeiros termos: 2, 3, 5, 8, 13, 21.",
        "Sétimo termo da sequência.",
        "Identificar a recorrência aditiva a_n = a_{n-1} + a_{n-2}.",
        "Sequência aditiva das pétalas",
        (
            "Em uma brincadeira matemática, cada número da sequência $2,\\; 3,\\; 5,\\; 8,\\; 13,\\; 21,\\; \\dots$ "
            "(a partir do terceiro) é formado somando os dois números imediatamente anteriores. Qual número "
            "ocupa a $7^\\text{a}$ posição dessa sequência?"
        ),
        "Some o $5^\\circ$ termo ($13$) com o $6^\\circ$ termo ($21$).",
        (
            "Somando os dois últimos termos exibidos: $13 + 21 = 34$.\n\n**Alternativa correta:** B."
        ),
        "seq = [2, 3]\nwhile len(seq) < 7:\n    seq.append(seq[-1] + seq[-2])\nCORRECT_LABEL = 'B'\nRESULT = seq[-1]",
        "34",
        [("A", "$29$"), ("B", "$34$"), ("C", "$31$"), ("D", "$35$"), ("E", "$36$")],
        "B",
    )

    # 18 — Zumbi dos Palmares Presencial Q04 — probabilidade-estatistica — facil (Key C)
    add_item(
        18,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q04",
        "probabilidade-estatistica",
        "facil",
        "mediana_precos_tapioca_cinco_barracas",
        "Cálculo da mediana dos preços de tapioca em cinco barracas da orla (R$ 9, R$ 14, R$ 11, R$ 16, R$ 12)",
        "Ordenados: 9, 11, 12, 14, 16 => elemento central (3º) = R$ 12,00.",
        "Cinco preços desordenados: 9, 14, 11, 16 e 12 reais.",
        "Mediana desses cinco preços.",
        "Ordenar primeiro o rol antes de escolher o valor central (evitando pegar 11 sem ordenar).",
        "Mediana dos preços de tapioca na orla",
        (
            "Uma pesquisa anotou o preço da tapioca simples em cinco barracas da orla: $\\text{R\\$}\\,9$, "
            "$\\text{R\\$}\\,14$, $\\text{R\\$}\\,11$, $\\text{R\\$}\\,16$ e $\\text{R\\$}\\,12$. "
            "Qual é a **mediana** dessa lista de preços?"
        ),
        "Ordene os cinco valores do menor para o maior ($9, 11, 12, 14, 16$) e pegue o valor exatamente no meio.",
        (
            "Colocando em ordem crescente: $9, 11, \\mathbf{12}, 14, 16$. O elemento central (mediana) é "
            "**$\\text{R\\$}\\,12{,}00$**.\n\n**Alternativa correta:** C."
        ),
        "vals = sorted([9, 14, 11, 16, 12])\nCORRECT_LABEL = 'C'\nRESULT = vals[len(vals)//2]",
        "12",
        [("A", "$\\text{R\\$}\\,11{,}00$"), ("B", "$\\text{R\\$}\\,13{,}00$"), ("C", "$\\text{R\\$}\\,12{,}00$"), ("D", "$\\text{R\\$}\\,14{,}00$"), ("E", "$\\text{R\\$}\\,12{,}40$")],
        "C",
    )

    # 19 — Zumbi dos Palmares Presencial Q05 — logica — facil (Key D)
    add_item(
        19,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q05",
        "logica",
        "facil",
        "silogismo_categorico_banda_municipal",
        "Dedução lógica direta (Modus Ponens / inclusão de conjuntos) sobre os integrantes da banda municipal",
        "Todo integrante da banda mora em Patos + Jonas é integrante da banda => Jonas mora em Patos.",
        "Premissa 1: todo integrante da banda municipal mora em Patos; Premissa 2: Jonas integra a banda municipal.",
        "Conclusão logicamente obrigatória.",
        "Aplicar inclusão de conjuntos sem cair na falácia da recíproca.",
        "Dedução lógica sobre a banda municipal",
        (
            "Considere verdadeiras as duas informações a seguir:\n"
            "1. *Todo integrante da banda municipal mora na cidade de Patos.*\n"
            "2. *Jonas é integrante da banda municipal.*\n\n"
            "Com base apenas nessas duas premissas, o que se conclui com certeza absoluta?"
        ),
        "Se o conjunto dos músicos da banda está totalmente contido no conjunto dos moradores de Patos, então qualquer membro da banda pertence aos moradores de Patos.",
        (
            "Pelo silogismo categórico, como todos os integrantes da banda moram em Patos e Jonas pertence à "
            "banda, concluímos obrigatoriamente que **Jonas mora na cidade de Patos**.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 'jonas_mora_em_patos'",
        "jonas_mora_em_patos",
        [
            ("A", "Todo morador da cidade de Patos integra a banda municipal."),
            ("B", "Jonas é o único músico da cidade de Patos."),
            ("C", "Quem mora fora de Patos pode integrar a banda municipal."),
            ("D", "Jonas mora na cidade de Patos."),
            ("E", "A maioria dos moradores de Patos toca na banda municipal."),
        ],
        "D",
    )

    # 20 — Zumbi dos Palmares Presencial Q06 — geometria — facil (Key E, SVG)
    add_item(
        20,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q06",
        "geometria",
        "facil",
        "diagonais_internas_hexagono_convexo",
        "Contagem total de diagonais de um hexágono convexo via fórmula n(n - 3)/2",
        "6 × (6 - 3) / 2 = 6 × 3 / 2 = 9 diagonais.",
        "Hexágono convexo (6 vértices) com 3 diagonais partindo de cada vértice.",
        "Número total de diagonais distintas no hexágono.",
        "Dividir 6 × 3 = 18 por 2 para não contar cada diagonal duas vezes.",
        "Diagonais internas de um hexágono",
        (
            "Como destacado na figura, de cada vértice de um **hexágono convexo** ($6$ vértices) partem "
            "exatamente $3$ diagonais internas. Evitando contar cada segmento duas vezes, quantas diagonais "
            "distintas existem no hexágono inteiro?"
        ),
        "Multiplique $6$ vértices por $3$ diagonais cada ($18$) e divida por $2$, pois cada diagonal liga $2$ vértices.",
        (
            "Aplicando $D = \\dfrac{n(n - 3)}{2}$ para $n = 6$: $D = \\dfrac{6 \\times 3}{2} = 9$ diagonais.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 6 * (6 - 3) // 2",
        "9",
        [("A", "$6$"), ("B", "$12$"), ("C", "$15$"), ("D", "$18$"), ("E", "$9$")],
        "E",
        figure=QuestionFigure(
            url=fig_20,
            alt="Hexágono convexo com seis vértices destacando as três diagonais partindo de um vértice",
            caption="Hexágono convexo mostrando as 3 diagonais traçadas a partir de um único vértice.",
        ),
        figure_archetype="hexagono_contagem_diagonais",
    )

    # 21 — Zumbi dos Palmares Presencial Q07 — algebra — facil (Key A)
    add_item(
        21,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q07",
        "algebra",
        "facil",
        "valor_numerico_expressao_sinal_negativo",
        "Avaliação da expressão algébrica 3a - 2b + 5 para a = 4 e b = -3",
        "3(4) - 2(-3) + 5 = 12 + 6 + 5 = 23.",
        "Expressão 3a - 2b + 5 avaliada em a = 4 e b = -3.",
        "Valor numérico resultante.",
        "Atenção à regra de sinais em -2 · (-3) = +6.",
        "Substituição numérica com variável negativa",
        (
            "Na tabela de avaliação de um campeonato escolar de cordel, cada equipe recebe o índice "
            "$P = 3a - 2b + 5$, onde $a$ contabiliza acertos e $b$ registra penalidades (assumindo valor "
            "negativo quando há bônus). Para uma equipe com $a = 4$ e $b = -3$, qual índice $P$ é registrado?"
        ),
        "Cuidado com o sinal negativo em $-2b$: como $b = -3$, temos $-2 \\times (-3) = +6$.",
        (
            "Substituindo os valores: $3(4) - 2(-3) + 5 = 12 + 6 + 5 = 23$.\n\n**Alternativa correta:** A."
        ),
        "a, b = 4, -3\nCORRECT_LABEL = 'A'\nRESULT = 3*a - 2*b + 5",
        "23",
        [("A", "$23$"), ("B", "$11$"), ("C", "$17$"), ("D", "$13$"), ("E", "$25$")],
        "A",
    )

    # 22 — Zumbi dos Palmares Presencial Q08 — probabilidade-estatistica — medio (Key B)
    add_item(
        22,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q08",
        "probabilidade-estatistica",
        "medio",
        "amplitude_chuvas_pluviometro_cariri",
        "Amplitude (máximo menos mínimo) dos registros mensais de chuva no Cariri: 40 mm, 95 mm, 65 mm e 80 mm",
        "Máximo = 95 mm, mínimo = 40 mm => amplitude = 95 - 40 = 55 mm.",
        "Quatro volumes mensais de chuva: 40 mm, 95 mm, 65 mm e 80 mm.",
        "Amplitude estatística dessa série.",
        "Identificar corretamente o maior e o menor valor e efetuar a diferença.",
        "Amplitude das chuvas no pluviômetro do Cariri",
        (
            "Durante a quadra chuvosa no Cariri, o pluviômetro de uma escola rural mediu os volumes mensais "
            "de $40\\,\\text{mm}$, $95\\,\\text{mm}$, $65\\,\\text{mm}$ e $80\\,\\text{mm}$. Qual foi a "
            "**amplitude** (afastamento do pico máximo em relação ao mínimo) registrada nesses quatro meses?"
        ),
        "Identifique o mês mais chuvoso ($95\\,\\text{mm}$) e o menos chuvoso ($40\\,\\text{mm}$) e faça a subtração.",
        (
            "O maior registro foi $95\\,\\text{mm}$ e o menor foi $40\\,\\text{mm}$. Logo, a amplitude vale "
            "$95 - 40 = 55\\,\\text{mm}$.\n\n**Alternativa correta:** B."
        ),
        "vals = [40, 95, 65, 80]\nCORRECT_LABEL = 'B'\nRESULT = max(vals) - min(vals)",
        "55",
        [("A", "$40\\,\\text{mm}$"), ("B", "$55\\,\\text{mm}$"), ("C", "$70\\,\\text{mm}$"), ("D", "$35\\,\\text{mm}$"), ("E", "$60\\,\\text{mm}$")],
        "B",
    )

    # 23 — Zumbi dos Palmares Presencial Q09 — algebra — medio (Key C)
    add_item(
        23,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q09",
        "algebra",
        "medio",
        "equacao_quadratica_incompleta_tres_ladrilhos",
        "Lado x de cada um de três ladrilhos quadrados congruentes cuja soma das áreas é 75 cm² (3x² = 75)",
        "3x² = 75 => x² = 25 => x = 5 cm (pois x > 0).",
        "Três ladrilhos quadrados de lado x cm somando área 75 cm².",
        "Medida positiva do lado x.",
        "Dividir 75 por 3 antes de extrair a raiz quadrada.",
        "Lado dos ladrilhos por equação do $2^\\circ$ grau",
        (
            "Três ladrilhos quadrados perfeitamente iguais, de lado $x\\,\\text{cm}$ cada, cobrem juntos uma "
            "superfície de $75\\,\\text{cm}^2$, satisfazendo $3x^2 = 75$. Quanto mede o lado $x$ de cada ladrilho?"
        ),
        "Divida primeiro $75$ por $3$ para achar a área de um único ladrilho ($x^2 = 25$) e depois extraia a raiz quadrada.",
        (
            "De $3x^2 = 75$, obtemos $x^2 = 25$. Como o lado é positivo, $x = \\sqrt{25} = 5\\,\\text{cm}$.\n\n"
            "**Alternativa correta:** C."
        ),
        "import math\nCORRECT_LABEL = 'C'\nRESULT = math.isqrt(75 // 3)",
        "5",
        [("A", "$3\\,\\text{cm}$"), ("B", "$4\\,\\text{cm}$"), ("C", "$5\\,\\text{cm}$"), ("D", "$6\\,\\text{cm}$"), ("E", "$25\\,\\text{cm}$")],
        "C",
    )

    # 24 — Zumbi dos Palmares Presencial Q10 — geometria — medio (Key D)
    add_item(
        24,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q10",
        "geometria",
        "medio",
        "area_esquadro_triangulo_retangulo_9_12_15",
        "Área de um esquadro triangular retângulo de catetos 9 cm e 12 cm e hipotenusa 15 cm",
        "Área = (cateto_1 × cateto_2) / 2 = (9 × 12) / 2 = 54 cm².",
        "Triângulo retângulo com lados 9 cm, 12 cm e 15 cm.",
        "Área da face do esquadro em cm².",
        "Usar os dois catetos perpendiculares (9 e 12) como base e altura, ignorando a hipotenusa (15).",
        "Flâmula triangular retangular de tecido",
        (
            "Uma flâmula triangular retangular confeccionada para a torcida escolar possui lados perpendiculares "
            "medindo $9\\,\\text{cm}$ e $12\\,\\text{cm}$, além da borda maior de $15\\,\\text{cm}$. Quanto mede "
            "a superfície de tecido de uma face dessa flâmula?"
        ),
        "Em todo triângulo retângulo, os dois catetos são perpendiculares entre si e servem diretamente como base e altura: faça $\\dfrac{9 \\times 12}{2}$.",
        (
            "Usando os catetos como base e altura: $A = \\dfrac{9 \\times 12}{2} = 9 \\times 6 = 54\\,\\text{cm}^2$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (9 * 12) // 2",
        "54",
        [("A", "$36\\,\\text{cm}^2$"), ("B", "$60\\,\\text{cm}^2$"), ("C", "$108\\,\\text{cm}^2$"), ("D", "$54\\,\\text{cm}^2$"), ("E", "$90\\,\\text{cm}^2$")],
        "D",
    )

    # 25 — Zumbi dos Palmares Presencial Q11 — logica — medio (Key E)
    add_item(
        25,
        "mandacaru:2026:Presencial:Zumbi dos Palmares:Q11",
        "logica",
        "medio",
        "posicoes_opostas_roda_ciranda_12_criancas",
        "Identificação da posição diametralmente oposta ao número 4 em uma roda circular igualmente espaçada de 12 crianças",
        "Em um círculo com 12 posições igualmente espaçadas, posições opostas diferem por 12/2 = 6 => 4 + 6 = 10.",
        "12 crianças numeradas de 1 a 12 em sentido horário ao redor de uma ciranda circular.",
        "Número da criança posicionada diretamente de frente para a de número 4.",
        "Somar metade do total de posições (12/2 = 6) à posição dada.",
        "Posições opostas na roda de ciranda",
        (
            "Em uma brincadeira de ciranda na praia de Itamaracá, $12$ participantes deram as mãos formando "
            "um círculo perfeitamente espaçado, numerados em ordem de $1$ a $12$ no sentido horário. Qual "
            "número está posicionado diametralmente em frente ao participante de número $4$?"
        ),
        "Em uma roda de $12$ pessoas (como as horas de um relógio), quem está exatamente em frente fica a meia volta de distância: some $\\dfrac{12}{2} = 6$.",
        (
            "Como há $12$ posições igualmente espaçadas, meia volta corresponde a $\\dfrac{12}{2} = 6$ posições. "
            "Logo, em frente ao número $4$ está o número $4 + 6 = 10$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 4 + 12 // 2",
        "10",
        [("A", "$8$"), ("B", "$9$"), ("C", "$11$"), ("D", "$12$"), ("E", "$10$")],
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
