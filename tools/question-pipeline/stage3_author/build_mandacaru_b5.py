"""Gera o lote mandacaru_b5 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b5"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_canteiro_quadrante() -> str:
    """Ilustração contextualizada: canteiro em setor circular de 90° (quadrante) com raio 8 m."""
    svg = EditorialSvg(
        320,
        240,
        aria_label="Canteiro em formato de um quarto de círculo (ângulo central de 90 graus) com raio de 8 metros",
        bg=T["bg"],
    )
    cx, cy, R = 95.0, 188.0, 136.0
    d = f"M {cx:.1f} {cy:.1f} L {cx + R:.1f} {cy:.1f} A {R:.1f} {R:.1f} 0 0 0 {cx:.1f} {cy - R:.1f} Z"
    svg.path(d, fill=T["cactus_soft"], stroke=T["cactus"], stroke_width=2.6)

    # Símbolo de 90°
    ra = 14.0
    svg.line(cx + ra, cy, cx + ra, cy - ra, stroke=T["ink"], stroke_width=1.5)
    svg.line(cx, cy - ra, cx + ra, cy - ra, stroke=T["ink"], stroke_width=1.5)

    svg.text(cx + R / 2, cy + 22, "R = 8 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(cx - 12, cy - R / 2 + 4, "R = 8 m", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(cx + 34, cy - 22, "90°", size=13, weight=700, fill=T["terracotta"])

    fname = "mandacaru-b5-02-canteiro-quadrante.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_torre_observacao_45() -> str:
    """Ilustração contextualizada: observador (olhos a 1,7 m) a 18 m de torre vendo topo sob ângulo de 45°."""
    svg = EditorialSvg(
        390,
        245,
        aria_label="Observador com olhos a 1,7 m do solo, posicionado a 18 metros da base de uma torre, mirando o topo sob ângulo de elevação de 45 graus",
        bg=T["bg"],
    )
    x0, y_solo = 68.0, 206.0
    y_olho = 180.0
    x_torre = 284.0
    y_topo = 44.0

    # Solo
    svg.line(34, y_solo, 356, y_solo, stroke=T["ink"], stroke_width=2.0)
    # Torre
    svg.rect(x_torre, y_topo, 24, y_solo - y_topo, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.2)
    # Linha horizontal dos olhos e linha de visada 45°
    svg.line(x0, y_olho, x_torre, y_olho, stroke=T["muted"], stroke_width=1.6, dash="5,4")
    svg.line(x0, y_olho, x_torre, y_topo, stroke=T["crimson"], stroke_width=2.3)
    # Observador
    svg.line(x0, y_solo, x0, y_olho, stroke=T["ink"], stroke_width=2.6)
    svg.circle(x0, y_olho - 4, 4.5, fill=T["ink"], stroke="none")

    svg.text(x0 + 42, y_olho - 8, "45°", size=13, weight=700, fill=T["crimson"])
    svg.text((x0 + x_torre) / 2, y_solo + 22, "distância = 18 m", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 - 10, (y_solo + y_olho) / 2 + 4, "1,7 m", size=11, weight=700, fill=T["ink"], anchor="end")
    svg.text(x_torre + 34, (y_topo + y_solo) / 2 + 4, "H = ?", size=13, weight=700, fill=T["crimson"])

    fname = "mandacaru-b5-07-torre-elevacao-45.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_praca_atalho_diagonal() -> str:
    """Ilustração contextualizada: praça retangular 15 m x 8 m com atalho diagonal destacado."""
    svg = EditorialSvg(
        380,
        230,
        aria_label="Praça retangular de 15 metros por 8 metros com um caminho diagonal reto ligando dois cantos opostos",
        bg=T["bg"],
    )
    x0, y0, w, h = 76.0, 46.0, 225.0, 120.0
    svg.rect(x0, y0, w, h, fill=T["cactus_soft"], stroke=T["ink"], stroke_width=2.2)
    svg.line(x0, y0 + h, x0 + w, y0, stroke=T["terracotta"], stroke_width=3.2, dash="8,4")

    svg.circle(x0, y0 + h, 4.2, fill=T["crimson"], stroke="none")
    svg.circle(x0 + w, y0, 4.2, fill=T["crimson"], stroke="none")

    svg.text(x0 + w / 2, y0 + h + 24, "15 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + w + 14, y0 + h / 2 + 4, "8 m", size=13, weight=700, fill=T["ink"])
    svg.text(x0 + w / 2 - 14, y0 + h / 2 - 14, "atalho", size=13, weight=700, fill=T["terracotta"], anchor="end")

    fname = "mandacaru-b5-11-praca-atalho-diagonal.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_esquina_suplementar() -> str:
    """Ilustração contextualizada: avenida horizontal com rua inclinada formando 68° e ângulo vizinho α."""
    svg = EditorialSvg(
        360,
        200,
        aria_label="Avenida reta horizontal encontrada por uma rua transversal que forma um ângulo agudo de 68 graus à direita e um ângulo obtuso desconhecido à esquerda",
        bg=T["bg"],
    )
    y0 = 150.0
    vx = 185.0
    svg.line(36, y0, 324, y0, stroke=T["ink"], stroke_width=3.2)
    # Rua subindo para a direita formando 68° com o lado direito da avenida
    ex = vx + 115 * math.cos(math.radians(68))
    ey = y0 - 115 * math.sin(math.radians(68))
    svg.line(vx, y0, ex, ey, stroke=T["terracotta"], stroke_width=3.2)
    svg.circle(vx, y0, 4.0, fill=T["crimson"], stroke="none")

    # Semicírculo indicativo
    r_arc = 34.0
    svg.path(f"M {vx - r_arc:.1f} {y0:.1f} A {r_arc:.1f} {r_arc:.1f} 0 0 1 {vx + r_arc:.1f} {y0:.1f}", fill="none", stroke=T["muted"], stroke_width=1.6, dash="4,3")

    svg.text(vx + 56, y0 - 16, "68°", size=14, weight=700, fill=T["cactus"])
    svg.text(vx - 54, y0 - 24, "α = ?", size=14, weight=700, fill=T["crimson"], anchor="end")
    svg.text(180, 180, "Avenida retilínea (ângulo raso = 180°)", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b5-20-esquina-suplementar.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_02 = build_svg_canteiro_quadrante()
    fig_07 = build_svg_torre_observacao_45()
    fig_11 = build_svg_praca_atalho_diagonal()
    fig_20 = build_svg_esquina_suplementar()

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

    # 01 — Lampião Presencial Q02 — teoria-dos-numeros — facil (Key A)
    add_item(
        1,
        "mandacaru:2026:Presencial:Lampião:Q02",
        "teoria-dos-numeros",
        "facil",
        "divisibilidade_por_4_senhas_festival",
        "Identificação do único número divisível por 4 entre cinco senhas de quatro dígitos pelo critério dos dois últimos algarismos",
        "36 = 4 × 9 é divisível por 4 => 3536 é múltiplo de 4; 18, 22, 14 e 26 deixam resto 2 por 4.",
        "Cinco senhas candidatas: 3536, 1318, 2422, 4714 e 5926.",
        "Qual senha é divisível exatamente por 4.",
        "Analisar apenas os dois algarismos finais (dezenas e unidades).",
        "Critério do $4$ nas senhas do festival",
        (
            "Na distribuição de ingressos de um festival cultural, um lote especial recebeu apenas senhas "
            "cujo número é divisível por $4$. Aplicando o critério dos dois últimos algarismos, qual das "
            "senhas abaixo pertence a esse lote?"
        ),
        "Como $100$ é múltiplo de $4$, basta verificar qual par de algarismos finais ($36, 18, 22, 14$ ou $26$) é divisível por $4$.",
        (
            "Entre os finais $36, 18, 22, 14$ e $26$, apenas $36 = 4 \\times 9$ é múltiplo de $4$. "
            "Logo, a senha correta é **$3\\,536$**.\n\n**Alternativa correta:** A."
        ),
        "cands = [3536, 1318, 2422, 4714, 5926]\nCORRECT_LABEL = 'A'\nRESULT = next(x for x in cands if x % 4 == 0)",
        "3536",
        [("A", "$3\\,536$"), ("B", "$1\\,318$"), ("C", "$2\\,422$"), ("D", "$4\\,714$"), ("E", "$5\\,926$")],
        "A",
    )

    # 02 — Lampião Presencial Q03 — geometria — facil (Key B, SVG)
    add_item(
        2,
        "mandacaru:2026:Presencial:Lampião:Q03",
        "geometria",
        "facil",
        "area_setor_circular_90_graus_canteiro",
        "Área de um canteiro em formato de quadrante circular (90°) de raio 8 m expressa em função de π",
        "A = (90/360) · π · 8² = (1/4) · 64π = 16π m².",
        "Setor circular de 90° (um quarto de círculo) com raio R = 8 m.",
        "Superfície do canteiro em termos de π.",
        "Tomar exatamente um quarto da área do disco completo πR².",
        "Canteiro em quadrante na esquina da praça",
        (
            "Na esquina de uma praça arborizada, foi construído um canteiro em formato de um quarto de "
            "círculo (ângulo central de $90^\\circ$) com raio de $8\\,\\text{m}$, segundo o desenho. "
            "Mantendo $\\pi$ indicado, quanto mede a superfície gramada desse canteiro?"
        ),
        "Calcule a área do círculo inteiro ($\\pi \\cdot 8^2 = 64\\pi$) e divida por $4$, pois $90^\\circ$ corresponde a $\\dfrac{1}{4}$ de volta.",
        (
            "A superfície do quadrante mede $\\dfrac{\\pi \\cdot 8^2}{4} = \\dfrac{64\\pi}{4} = 16\\pi\\,\\text{m}^2$.\n\n"
            "**Alternativa correta:** B."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'B'\nRESULT = str(sp.pi * 8**2 / 4)",
        "16*pi",
        [("A", "$8\\pi\\,\\text{m}^2$"), ("B", "$16\\pi\\,\\text{m}^2$"), ("C", "$32\\pi\\,\\text{m}^2$"), ("D", "$64\\pi\\,\\text{m}^2$"), ("E", "$12\\pi\\,\\text{m}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_02,
            alt="Setor circular de 90 graus com raio de 8 m representando um canteiro de esquina",
            caption="Canteiro em formato de um quarto de círculo com raio R = 8 m.",
        ),
        figure_archetype="setor_circular_quadrante_area",
    )

    # 03 — Lampião Presencial Q04 — algebra — facil (Key C)
    add_item(
        3,
        "mandacaru:2026:Presencial:Lampião:Q04",
        "algebra",
        "facil",
        "juros_simples_microcredito_artesao",
        "Cálculo dos juros simples pagos em 5 meses sobre um microcrédito de R$ 1.200,00 à taxa de 2% ao mês",
        "J = C · i · t = 1200 · 0,02 · 5 = 24 · 5 = R$ 120,00.",
        "Capital C = R$ 1.200,00, taxa simples i = 2% a.m., prazo t = 5 meses.",
        "Valor pago exclusivamente de juros.",
        "Aplicar J = C·i·t sem somar o capital principal (não confundir juros com montante).",
        "Microcrédito a juros simples na oficina",
        (
            "Para comprar novos teares, um artesão contratou um microcrédito de $\\text{R\\$}\\,1\\,200{,}00$ "
            "no regime de **juros simples**, à taxa de $2\\%$ ao mês, quitando tudo após $5$ meses. "
            "Quanto ele pagou exclusivamente de juros?"
        ),
        "Calcule $2\\%$ de $1\\,200$ ($\\text{R\\$}\\,24{,}00$ por mês) e multiplique pelos $5$ meses.",
        (
            "Pela fórmula $J = C \\cdot i \\cdot t$: $J = 1\\,200 \\times 0{,}02 \\times 5 = 24 \\times 5 = \\text{R\\$}\\,120{,}00$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (1200 * 2 * 5) // 100",
        "120",
        [("A", "$\\text{R\\$}\\,60{,}00$"), ("B", "$\\text{R\\$}\\,96{,}00$"), ("C", "$\\text{R\\$}\\,120{,}00$"), ("D", "$\\text{R\\$}\\,144{,}00$"), ("E", "$\\text{R\\$}\\,240{,}00$")],
        "C",
    )

    # 04 — Lampião Presencial Q05 — logica — facil (Key D)
    add_item(
        4,
        "mandacaru:2026:Presencial:Lampião:Q05",
        "logica",
        "facil",
        "equivalencia_contrapositiva_passeio_catamara",
        "Equivalência lógica por contrapositiva da regra 'Se chover forte, o passeio de catamarã será adiado'",
        "(P -> Q) ⇔ (¬Q -> ¬P): se o passeio não foi adiado, então não choveu forte.",
        "Proposição condicional: 'Se chover forte, o passeio de catamarã será adiado'.",
        "Frase logicamente equivalente à original.",
        "Inverter e negar ambas as cláusulas (evitando a recíproca e a inversa).",
        "Equivalência lógica no aviso do píer",
        (
            "Um cartaz no píer do Recife informa a seguinte regra: *\"Se chover forte, o passeio de catamarã "
            "será adiado.\"* Qual das frases abaixo é logicamente equivalente a esse aviso?"
        ),
        "A contrapositiva de \"se $P$, então $Q$\" é \"se não $Q$, então não $P$\" (inverta a ordem e negue as duas partes).",
        (
            "Aplicando a equivalência contrapositiva $(P \\to Q) \\equiv (\\neg Q \\to \\neg P)$, obtemos: "
            "**\"Se o passeio de catamarã não for adiado, então não choveu forte.\"**\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 'contrapositiva_catamara'",
        "contrapositiva_catamara",
        [
            ("A", "Se não chover forte, o passeio de catamarã não será adiado."),
            ("B", "Se o passeio de catamarã for adiado, então choveu forte."),
            ("C", "Choveu forte e o passeio de catamarã não foi adiado."),
            ("D", "Se o passeio de catamarã não for adiado, então não choveu forte."),
            ("E", "O passeio de catamarã só acontece quando chove forte."),
        ],
        "D",
    )

    # 05 — Lampião Presencial Q06 — geometria — facil (Key E)
    add_item(
        5,
        "mandacaru:2026:Presencial:Lampião:Q06",
        "geometria",
        "facil",
        "escala_cartografica_mapa_nordeste",
        "Distância real em quilômetros correspondente a 7 cm em um mapa de escala 1 : 500.000",
        "7 cm × 500.000 = 3.500.000 cm = 35.000 m = 35 km.",
        "Mapa rodoviário na escala 1 : 500.000; segmento medindo 7 cm entre duas cidades.",
        "Distância real em quilômetros.",
        "Converter corretamente 100.000 cm = 1 km (cortar 5 zeros).",
        "Escala cartográfica em mapa rodoviário",
        (
            "Em um mapa turístico do litoral nordestino desenhado na escala $1 : 500\\,000$, duas praias "
            "aparecem separadas por um segmento reto de $7\\,\\text{cm}$. Qual é a distância real, em "
            "quilômetros, entre essas duas praias?"
        ),
        "Na escala $1 : 500\\,000$, cada $1\\,\\text{cm}$ no papel equivale a $500\\,000\\,\\text{cm} = 5\\,\\text{km}$ na realidade.",
        (
            "Multiplicando $7 \\times 500\\,000 = 3\\,500\\,000\\,\\text{cm}$. Como $1\\,\\text{km} = 100\\,000\\,\\text{cm}$, "
            "basta dividir por $100\\,000$, obtendo $35\\,\\text{km}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (7 * 500000) // 100000",
        "35",
        [("A", "$3{,}5\\,\\text{km}$"), ("B", "$14\\,\\text{km}$"), ("C", "$70\\,\\text{km}$"), ("D", "$350\\,\\text{km}$"), ("E", "$35\\,\\text{km}$")],
        "E",
    )

    # 06 — Lampião Presencial Q07 — geometria — facil (Key A)
    add_item(
        6,
        "mandacaru:2026:Presencial:Lampião:Q07",
        "geometria",
        "facil",
        "angulo_ponteiros_relogio_quatro_horas",
        "Menor ângulo formado pelos ponteiros de um relógio analógico quando marca exatamente 04h00",
        "Cada marca de hora equivale a 360° / 12 = 30°; às 04h00 há 4 divisões => 4 × 30° = 120°.",
        "Relógio analógico marcando exatamente 04h00 (ponteiro menor no 4, maior no 12).",
        "Menor ângulo em graus entre os dois ponteiros.",
        "Multiplicar o número de intervalos horários (4) por 30°.",
        "Ângulo no relógio da torre às $04\\text{h}00$",
        (
            "No relógio analógico instalado na fachada de um museu histórico, às quatro horas em ponto o "
            "ponteiro pequeno aponta para o $4$ e o grande aponta para o $12$. Quantos graus mede a abertura "
            "menor entre os dois ponteiros?"
        ),
        "O mostrador de $360^\\circ$ é dividido em $12$ intervalos iguais de $30^\\circ$ cada; conte quantos intervalos separam o $12$ do $4$.",
        (
            "Cada hora no mostrador equivale a $\\dfrac{360^\\circ}{12} = 30^\\circ$. Entre o $12$ e o $4$ há "
            "$4$ intervalos, somando $4 \\times 30^\\circ = 120^\\circ$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = 4 * (360 // 12)",
        "120",
        [("A", "$120^\\circ$"), ("B", "$90^\\circ$"), ("C", "$100^\\circ$"), ("D", "$135^\\circ$"), ("E", "$150^\\circ$")],
        "A",
    )

    # 07 — Lampião Presencial Q08 — geometria — medio (Key B, SVG)
    add_item(
        7,
        "mandacaru:2026:Presencial:Lampião:Q08",
        "geometria",
        "medio",
        "altura_torre_observacao_angulo_45_mais_olho",
        "Altura total de uma torre vista sob ângulo de elevação de 45° a 18 m de distância por um observador com olhos a 1,7 m do solo",
        "tg(45°) = 1 => altura acima dos olhos = 18 m; somando a altura dos olhos (1,7 m) => H = 19,7 m.",
        "Distância horizontal 18 m, ângulo de elevação 45°, altura ocular do observador 1,7 m.",
        "Altura total H da torre em relação ao solo.",
        "Não esquecer de adicionar a altura dos olhos (1,7 m) ao cateto oposto (18 m).",
        "Medindo uma torre de vigia sob $45^\\circ$",
        (
            "Um guarda-vidas, cujos olhos ficam a $1{,}7\\,\\text{m}$ do chão, posiciona-se a $18\\,\\text{m}$ "
            "da base de uma torre de observação e mira seu ponto mais alto sob um ângulo de elevação de $45^\\circ$, "
            "conforme a ilustração. Quantos metros mede a elevação $H$ da torre desde a areia até o topo?"
        ),
        "Como $\\operatorname{tg} 45^\\circ = 1$, a parte da torre acima da linha dos olhos mede exatamente $18\\,\\text{m}$; lembre de somar $1{,}7\\,\\text{m}$.",
        (
            "No triângulo retângulo superior, $\\operatorname{tg} 45^\\circ = 1$, logo o trecho acima dos olhos "
            "mede $18\\,\\text{m}$. Somando a altura ocular do observador: $H = 18 + 1{,}7 = 19{,}7\\,\\text{m}$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = round(18 + 1.7, 1)",
        "19.7",
        [("A", "$18{,}0\\,\\text{m}$"), ("B", "$19{,}7\\,\\text{m}$"), ("C", "$16{,}3\\,\\text{m}$"), ("D", "$20{,}7\\,\\text{m}$"), ("E", "$19{,}0\\,\\text{m}$")],
        "B",
        figure=QuestionFigure(
            url=fig_07,
            alt="Observador com olhos a 1,7 m do solo a 18 m de distância de uma torre mirando o topo a 45 graus",
            caption="Esquema trigonométrico da visada a 45° com altura ocular de 1,7 m.",
        ),
        figure_archetype="trigonometria_elevacao_45_observador",
    )

    # 08 — Lampião Presencial Q09 — algebra — medio (Key C)
    add_item(
        8,
        "mandacaru:2026:Presencial:Lampião:Q09",
        "algebra",
        "medio",
        "crescimento_exponencial_perfil_cordel",
        "Tempo em meses para um canal de poesia popular crescer de 500 para 16.000 seguidores dobrando mensalmente",
        "500 · 2^t = 16000 => 2^t = 32 = 2^5 => t = 5 meses.",
        "Função exponencial N(t) = 500 · 2^t; meta N(t) = 16.000.",
        "Número de meses t necessários.",
        "Dividir 16.000 por 500 para isolar a potência de base 2 (32 = 2⁵).",
        "Crescimento exponencial de canal de cordel",
        (
            "Um canal educativo de cordel na internet iniciou com $500$ inscritos e vem dobrando seu total de "
            "inscritos a cada mês, segundo a lei $N(t) = 500 \\cdot 2^t$. Mantendo esse ritmo, após quantos "
            "meses o canal alcançará a marca de $16\\,000$ inscritos?"
        ),
        "Divida $16\\,000$ por $500$ para obter $2^t = 32$ e descubra qual potência de $2$ resulta em $32$.",
        (
            "Resolvendo $500 \\cdot 2^t = 16\\,000$, temos $2^t = \\dfrac{16\\,000}{500} = 32 = 2^5 \\implies t = 5$ meses.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = next(t for t in range(1, 15) if 500 * (2**t) == 16000)",
        "5",
        [("A", "$4$ meses"), ("B", "$6$ meses"), ("C", "$5$ meses"), ("D", "$8$ meses"), ("E", "$3$ meses")],
        "C",
    )

    # 09 — Lampião Presencial Q10 — geometria — medio (Key D)
    add_item(
        9,
        "mandacaru:2026:Presencial:Lampião:Q10",
        "geometria",
        "medio",
        "escala_quadratica_area_toalha_rendeira",
        "Consumo de linha em uma toalha circular com o triplo do raio de um modelo que usa 200 g de linha",
        "Triplicar o raio multiplica a área por 3² = 9 => 9 × 200 g = 1.800 g.",
        "Toalha modelo consome 200 g; nova toalha semelhante tem o triplo do raio com mesma densidade de pontos.",
        "Massa de linha necessária em gramas.",
        "Aplicar a razão quadrática das áreas (k² = 9), combatendo o erro linear (3 × 200 = 600 g).",
        "Escala de área na renda de bilro",
        (
            "Uma rendeira do Ceará gasta $200\\,\\text{g}$ de linha de algodão para tecer uma toalha circular "
            "pequena. Conservando a mesma trama e espessura de fios, quantos gramas de linha ela precisará para "
            "tecer uma toalha circular com o **triplo do raio** da primeira?"
        ),
        "Ao multiplicar o raio de um círculo por $3$, sua área fica multiplicada por $3^2 = 9$ (e não por $3$).",
        (
            "Como a área de um círculo é proporcional ao quadrado do raio ($A = \\pi R^2$), triplicar o raio "
            "multiplica a área — e o gasto de linha — por $3^2 = 9$: $9 \\times 200 = 1\\,800\\,\\text{g}$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 200 * (3**2)",
        "1800",
        [("A", "$600\\,\\text{g}$"), ("B", "$900\\,\\text{g}$"), ("C", "$1\\,200\\,\\text{g}$"), ("D", "$1\\,800\\,\\text{g}$"), ("E", "$1\\,600\\,\\text{g}$")],
        "D",
    )

    # 10 — Lampião Presencial Q11 — geometria — medio (Key E)
    add_item(
        10,
        "mandacaru:2026:Presencial:Lampião:Q11",
        "geometria",
        "medio",
        "volume_parcial_reservatorio_cubico",
        "Volume de água em um reservatório cúbico de aresta interna 3 m preenchido até dois terços de sua altura",
        "V_total = 3³ = 27 m³; (2/3) · 27 = 18 m³.",
        "Cubo de aresta interna 3 m com água ocupando 2/3 da altura.",
        "Volume de água armazenado em metros cúbicos.",
        "Calcular 3³ = 27 e tomar 2/3 desse volume.",
        "Volume de água no tanque cúbico",
        (
            "Um tanque de concreto em formato de cubo, com aresta interna medindo $3\\,\\text{m}$, está "
            "abastecido com água até atingir exatamente dois terços de sua altura interna. Quantos metros "
            "cúbicos de água estão armazenados nesse tanque?"
        ),
        "Calcule primeiro a capacidade total do cubo ($3^3 = 27\\,\\text{m}^3$) e depois tome $\\dfrac{2}{3}$ desse valor.",
        (
            "A capacidade total é $3^3 = 27\\,\\text{m}^3$. Com dois terços preenchidos, o volume de água vale "
            "$\\dfrac{2}{3} \\times 27 = 18\\,\\text{m}^3$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (3**3 * 2) // 3",
        "18",
        [("A", "$6\\,\\text{m}^3$"), ("B", "$9\\,\\text{m}^3$"), ("C", "$12\\,\\text{m}^3$"), ("D", "$24\\,\\text{m}^3$"), ("E", "$18\\,\\text{m}^3$")],
        "E",
    )

    # 11 — Lampião Presencial Q12 — geometria — medio (Key A, SVG)
    add_item(
        11,
        "mandacaru:2026:Presencial:Lampião:Q12",
        "geometria",
        "medio",
        "economia_atalho_diagonal_praca_15_8",
        "Economia de percurso ao atravessar na diagonal uma praça retangular de 15 m × 8 m em vez de contornar duas bordas",
        "Contorno = 15 + 8 = 23 m; diagonal = sqrt(15² + 8²) = 17 m => economia = 23 - 17 = 6 m.",
        "Praça retangular 15 m × 8 m com trilha diagonal reta entre dois cantos opostos.",
        "Quantos metros o pedestre economiza ao escolher o atalho diagonal.",
        "Reconhecer o terno pitagórico 8-15-17 e subtrair 17 da soma 15 + 8.",
        "Economia de passos no atalho da praça",
        (
            "Uma praça retangular mede $15\\,\\text{m}$ por $8\\,\\text{m}$ e dispõe de uma calçada diagonal "
            "ligando diretamente dois cantos opostos, como mostra a planta. Quantos metros um pedestre economiza "
            "ao usar o atalho diagonal em vez de caminhar pelas duas bordas perpendiculares?"
        ),
        "Calcule a diagonal por Pitágoras ($\\sqrt{15^2 + 8^2} = 17\\,\\text{m}$) e compare com o caminho pelas bordas ($15 + 8 = 23\\,\\text{m}$).",
        (
            "Pelas bordas, o trajeto mede $15 + 8 = 23\\,\\text{m}$. Pelo atalho diagonal, mede "
            "$\\sqrt{15^2 + 8^2} = \\sqrt{225 + 64} = \\sqrt{289} = 17\\,\\text{m}$. "
            "Logo, a economia é de $23 - 17 = 6\\,\\text{m}$.\n\n**Alternativa correta:** A."
        ),
        "import math\nd = math.isqrt(15**2 + 8**2)\nCORRECT_LABEL = 'A'\nRESULT = (15 + 8) - d",
        "6",
        [("A", "$6\\,\\text{m}$"), ("B", "$5\\,\\text{m}$"), ("C", "$7\\,\\text{m}$"), ("D", "$8\\,\\text{m}$"), ("E", "$17\\,\\text{m}$")],
        "A",
        figure=QuestionFigure(
            url=fig_11,
            alt="Praça retangular de 15 m por 8 m com trilha diagonal tracejada entre cantos opostos",
            caption="Planta da praça (15 m × 8 m) destacando o atalho diagonal.",
        ),
        figure_archetype="retangulo_diagonal_economia_pitagoras",
    )

    # 12 — Lampião Presencial Q13 — algebra — medio (Key B)
    add_item(
        12,
        "mandacaru:2026:Presencial:Lampião:Q13",
        "algebra",
        "medio",
        "relacoes_girard_soma_raizes_quadratica",
        "Cálculo direto da soma das duas raízes reais da equação quadrática 2x² - 14x + 15 = 0 via relações de Girard",
        "x₁ + x₂ = -b / a = -(-14) / 2 = 7 (Δ = 196 - 120 = 76 > 0 garante duas raízes reais).",
        "Equação do segundo grau 2x² - 14x + 15 = 0.",
        "Soma x₁ + x₂ de suas duas raízes reais.",
        "Aplicar S = -b/a sem precisar extrair √76 pela fórmula de Bhaskara.",
        "Soma das raízes sem usar Bhaskara",
        (
            "Na equação quadrática $2x^2 - 14x + 15 = 0$, o discriminante é positivo, garantindo duas raízes "
            "reais distintas $x_1$ e $x_2$. Aplicando as relações entre coeficientes e raízes, quanto vale "
            "$x_1 + x_2$?"
        ),
        "Na equação $ax^2 + bx + c = 0$, a soma das raízes vale sempre $-\\dfrac{b}{a}$; cuidado com o sinal de $b = -14$.",
        (
            "Pelas relações de Girard, $x_1 + x_2 = -\\dfrac{b}{a} = -\\dfrac{-14}{2} = 7$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = -(-14) // 2",
        "7",
        [("A", "$-7$"), ("B", "$7$"), ("C", "$14$"), ("D", "$\\dfrac{15}{2}$"), ("E", "$\\dfrac{7}{2}$")],
        "B",
    )

    # 13 — Lampião Presencial Q14 — teoria-dos-numeros — medio (Key C)
    add_item(
        13,
        "mandacaru:2026:Presencial:Lampião:Q14",
        "teoria-dos-numeros",
        "medio",
        "resto_produto_grande_modulo_5",
        "Determinação do resto do produto 2027 × 2029 na divisão por 5 usando aritmética de restos",
        "2027 ≡ 2 (mod 5) e 2029 ≡ 4 (mod 5) => 2027 × 2029 ≡ 2 × 4 = 8 ≡ 3 (mod 5).",
        "Produto de dois inteiros grandes: 2027 × 2029.",
        "Resto deixado na divisão por 5.",
        "Substituir cada fator pelo seu resto módulo 5 antes de multiplicar.",
        "Resto rápido de produto módulo $5$",
        (
            "Para descobrir o resto deixado por $2\\,027 \\times 2\\,029$ na divisão por $5$ sem armar a "
            "conta inteira, basta substituir cada fator pelo seu resto por $5$, multiplicar e reduzir "
            "novamente. Qual resto final resulta desse cálculo?"
        ),
        "Troque cada fator pelo seu resto na divisão por $5$ ($2\\,027 \\to 2$ e $2\\,029 \\to 4$), multiplique ($2 \\times 4 = 8$) e tome o resto de $8$ por $5$.",
        (
            "Como $2\\,027 \\equiv 2 \\pmod{5}$ e $2\\,029 \\equiv 4 \\pmod{5}$, o produto satisfaz "
            "$2\\,027 \\times 2\\,029 \\equiv 2 \\times 4 = 8 \\equiv 3 \\pmod{5}$.\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (2027 * 2029) % 5",
        "3",
        [("A", "$1$"), ("B", "$2$"), ("C", "$3$"), ("D", "$4$"), ("E", "$0$")],
        "C",
    )

    # 14 — Lampião Presencial Q15 — geometria — dificil (Key D)
    add_item(
        14,
        "mandacaru:2026:Presencial:Lampião:Q15",
        "geometria",
        "dificil",
        "distancia_cartesiana_dunas_lencois",
        "Distância euclidiana em linha reta entre dois pontos de coordenadas (1, 2) e (13, 7) no plano cartesiano",
        "Δx = 13 - 1 = 12, Δy = 7 - 2 = 5 => d = sqrt(12² + 5²) = 13 km.",
        "Coordenadas cartesianas A(1, 2) e B(13, 7) em quilômetros.",
        "Distância reta entre A e B.",
        "Reconhecer o triângulo pitagórico 5-12-13 nas variações de coordenadas.",
        "Distância entre marcos nos Lençóis Maranhenses",
        (
            "No mapa cartesiano de uma expedição pelos Lençóis Maranhenses (graduado em quilômetros), o "
            "ponto de apoio fica em $A(1, 2)$ e a lagoa principal fica em $B(13, 7)$. Qual afastamento direto "
            "separa o ponto de apoio da lagoa principal?"
        ),
        "Calcule $\\Delta x = 13 - 1 = 12$ e $\\Delta y = 7 - 2 = 5$, depois aplique $\\sqrt{12^2 + 5^2}$.",
        (
            "A distância euclidiana entre $A(1, 2)$ e $B(13, 7)$ vale:\n"
            "$$d = \\sqrt{(13 - 1)^2 + (7 - 2)^2} = \\sqrt{12^2 + 5^2} = \\sqrt{144 + 25} = \\sqrt{169} = 13\\,\\text{km}.$$\n\n"
            "**Alternativa correta:** D."
        ),
        "import math\nCORRECT_LABEL = 'D'\nRESULT = math.isqrt((13 - 1)**2 + (7 - 2)**2)",
        "13",
        [("A", "$11\\,\\text{km}$"), ("B", "$12\\,\\text{km}$"), ("C", "$15\\,\\text{km}$"), ("D", "$13\\,\\text{km}$"), ("E", "$17\\,\\text{km}$")],
        "D",
    )

    # 15 — Lampião Presencial Q16 — combinatoria — dificil (Key E)
    add_item(
        15,
        "mandacaru:2026:Presencial:Lampião:Q16",
        "combinatoria",
        "dificil",
        "combinacao_simples_comissao_arraial",
        "Número de comissões de 3 pessoas (sem distinção de cargos) escolhidas entre 7 voluntários da turma",
        "C(7, 3) = (7 × 6 × 5) / (3 × 2 × 1) = 35 comissões.",
        "7 voluntários disponíveis para formar comissão não ordenada de 3 integrantes.",
        "Total de comissões distintas possíveis.",
        "Dividir por 3! = 6 pois a ordem de escolha na comissão não altera o grupo.",
        "Comissão organizadora do arraial escolar",
        (
            "Sete estudantes se voluntariaram para organizar a barraca de comidas típicas da escola, mas a "
            "comissão terá exatamente $3$ integrantes, todos com a mesma função (sem cargos diferentes). "
            "Quantas comissões distintas podem ser formadas?"
        ),
        "Como a ordem dos escolhidos não importa, calcule a combinação $\\binom{7}{3} = \\dfrac{7 \\times 6 \\times 5}{3 \\times 2 \\times 1}$.",
        (
            "Aplicando combinação simples:\n"
            "$$\\binom{7}{3} = \\frac{7 \\times 6 \\times 5}{6} = 35\\text{ comissões.}$$\n\n**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.comb(7, 3)",
        "35",
        [("A", "$21$"), ("B", "$28$"), ("C", "$42$"), ("D", "$210$"), ("E", "$35$")],
        "E",
    )

    # 16 — Lampião Presencial Q17 — probabilidade-estatistica — dificil (Key A)
    add_item(
        16,
        "mandacaru:2026:Presencial:Lampião:Q17",
        "probabilidade-estatistica",
        "dificil",
        "probabilidade_uniao_multiplos_4_ou_5_ate_20",
        "Probabilidade de sortear um múltiplo de 4 ou de 5 dentre 20 fichas numeradas de 1 a 20 (descontando o 20 contado duas vezes)",
        "Múltiplos de 4: {4,8,12,16,20} (5); de 5: {5,10,15,20} (4); interseção {20} (1) => união = 5 + 4 - 1 = 8 => P = 8/20 = 2/5.",
        "20 fichas numeradas de 1 a 20; evento: múltiplo de 4 ou múltiplo de 5.",
        "Probabilidade exata da união dos dois eventos.",
        "Aplicar P(A ∪ B) = P(A) + P(B) - P(A ∩ B) para não contar a ficha 20 duas vezes.",
        "União de múltiplos no sorteio de fichas",
        (
            "Em um sorteio beneficente, há $20$ bilhetes identificados consecutivamente desde o código $1$ até "
            "o código $20$. Retirando-se um bilhete ao acaso, qual fração simplificada mede a chance de o "
            "código sorteado ser divisível por $4$ **ou** por $5$?"
        ),
        "Conte os múltiplos de $4$ ($5$ fichas) e os múltiplos de $5$ ($4$ fichas), mas lembre de descontar a ficha $20$ que aparece nas duas listas!",
        (
            "Os múltiplos de $4$ até $20$ são $5$ ($4, 8, 12, 16, 20$) e os de $5$ são $4$ ($5, 10, 15, 20$). "
            "Como $20$ é comum aos dois grupos, há $5 + 4 - 1 = 8$ fichas favoráveis. "
            "Logo, $P = \\dfrac{8}{20} = \\dfrac{2}{5}$.\n\n**Alternativa correta:** A."
        ),
        "from fractions import Fraction\nfav = sum(1 for n in range(1, 21) if n % 4 == 0 or n % 5 == 0)\nCORRECT_LABEL = 'A'\nRESULT = Fraction(fav, 20)",
        "2/5",
        [("A", "$\\dfrac{2}{5}$"), ("B", "$\\dfrac{9}{20}$"), ("C", "$\\dfrac{1}{2}$"), ("D", "$\\dfrac{7}{20}$"), ("E", "$\\dfrac{3}{10}$")],
        "A",
    )

    # 17 — Lampião Presencial Q18 — combinatoria — dificil (Key B)
    add_item(
        17,
        "mandacaru:2026:Presencial:Lampião:Q18",
        "combinatoria",
        "dificil",
        "arranjo_simples_podio_corrida_rustica",
        "Número de pódios distintos (1º, 2º e 3º lugares) possíveis em uma corrida escolar com 6 finalistas",
        "6 × 5 × 4 = 120 pódios distintos.",
        "6 finalistas disputando 3 posições ordenadas (ouro, prata e bronze).",
        "Total de configurações possíveis para o pódio.",
        "Distinguir arranjo (ordem importa: 120) de combinação (20).",
        "Pódio na corrida rústica escolar",
        (
            "Seis atletas classificaram-se para a bateria final de uma corrida rústica estudantil, na qual "
            "serão entregues medalhas distintas para o $1^\\circ$, o $2^\\circ$ e o $3^\\circ$ colocados. "
            "Sem empates, quantos pódios diferentes podem ser formados?"
        ),
        "Há $6$ possibilidades para o $1^\\circ$ lugar, $5$ para o $2^\\circ$ e $4$ para o $3^\\circ$: multiplique $6 \\times 5 \\times 4$.",
        (
            "Como a ordem das medalhas diferencia os pódios, temos o arranjo $A_{6,3} = 6 \\times 5 \\times 4 = 120$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 6 * 5 * 4",
        "120",
        [("A", "$20$"), ("B", "$120$"), ("C", "$60$"), ("D", "$180$"), ("E", "$216$")],
        "B",
    )

    # 18 — Lampião Presencial Q19 — probabilidade-estatistica — dificil (Key C)
    add_item(
        18,
        "mandacaru:2026:Presencial:Lampião:Q19",
        "probabilidade-estatistica",
        "dificil",
        "media_ponderada_concurso_poesia_pesos_2_3_5",
        "Nota final ponderada em concurso de poesia com notas 8,0 (peso 2), 7,0 (peso 3) e 9,0 (peso 5)",
        "(2·8 + 3·7 + 5·9) / (2 + 3 + 5) = (16 + 21 + 45) / 10 = 82 / 10 = 8,2.",
        "Três critérios avaliados: criatividade 8,0 (peso 2), métrica 7,0 (peso 3) e oralidade 9,0 (peso 5).",
        "Média ponderada final do poeta.",
        "Multiplicar cada nota pelo seu peso e dividir pela soma dos pesos (10).",
        "Média ponderada no concurso de poesia",
        (
            "Um concurso estudantil de declamação avalia três critérios com pesos diferentes: criatividade "
            "(peso $2$), métrica (peso $3$) e oralidade (peso $5$). Se uma concorrente recebeu notas $8{,}0$ "
            "em criatividade, $7{,}0$ em métrica e $9{,}0$ em oralidade, qual foi sua média ponderada final?"
        ),
        "Calcule $(2 \\times 8 + 3 \\times 7 + 5 \\times 9)$ e divida pela soma dos pesos ($2 + 3 + 5 = 10$).",
        (
            "Aplicando a média ponderada:\n"
            "$$M = \\frac{2(8{,}0) + 3(7{,}0) + 5(9{,}0)}{2 + 3 + 5} = \\frac{16 + 21 + 45}{10} = \\frac{82}{10} = 8{,}2.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'C'\nRESULT = Fraction(2*8 + 3*7 + 5*9, 10)",
        "41/5",
        [("A", "$8{,}0$"), ("B", "$8{,}1$"), ("C", "$8{,}2$"), ("D", "$8{,}4$"), ("E", "$8{,}5$")],
        "C",
    )

    # 19 — Lampião Presencial Q20 — geometria — dificil (Key D)
    add_item(
        19,
        "mandacaru:2026:Presencial:Lampião:Q20",
        "geometria",
        "dificil",
        "area_placa_triangular_equilatera_lado_8",
        "Área exata de uma placa de sinalização triangular equilátera de lado 8 cm em função de √3",
        "A = (L² √3) / 4 = (64 √3) / 4 = 16√3 cm².",
        "Triângulo equilátero com lado L = 8 cm.",
        "Área exata em função de √3.",
        "Aplicar (L²√3)/4 diretamente.",
        "Placa triangular equilátera de trilha",
        (
            "Na entrada de um parque ecológico, uma placa metálica triangular equilátera possui arestas "
            "medindo $8\\,\\text{cm}$ cada. Qual é a área exata da frente dessa placa?"
        ),
        "Use a fórmula da área do triângulo equilátero $A = \\dfrac{\\ell^2\\sqrt{3}}{4}$ com $\\ell = 8\\,\\text{cm}$.",
        (
            "Substituindo $\\ell = 8\\,\\text{cm}$:\n"
            "$$A = \\frac{8^2\\sqrt{3}}{4} = \\frac{64\\sqrt{3}}{4} = 16\\sqrt{3}\\,\\text{cm}^2.$$\n\n"
            "**Alternativa correta:** D."
        ),
        "import sympy as sp\nCORRECT_LABEL = 'D'\nRESULT = str(8**2 * sp.sqrt(3) / 4)",
        "16*sqrt(3)",
        [("A", "$8\\sqrt{3}\\,\\text{cm}^2$"), ("B", "$32\\sqrt{3}\\,\\text{cm}^2$"), ("C", "$12\\sqrt{3}\\,\\text{cm}^2$"), ("D", "$16\\sqrt{3}\\,\\text{cm}^2$"), ("E", "$24\\sqrt{3}\\,\\text{cm}^2$")],
        "D",
    )

    # 20 — Luiz Gonzaga Presencial Q01 — geometria — facil (Key E, SVG)
    add_item(
        20,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q01",
        "geometria",
        "facil",
        "angulos_suplementares_encontro_ruas",
        "Medida do ângulo obtuso α suplementar a 68° formado no encontro de uma rua com uma avenida retilínea",
        "α + 68° = 180° => α = 112°.",
        "Dois ângulos adjacentes sobre uma reta (ângulo raso 180°), sendo um deles 68°.",
        "Medida do ângulo suplementar α.",
        "Subtrair 68° de 180°.",
        "Ângulos suplementares no cruzamento da avenida",
        (
            "No mapa do bairro, uma rua transversal encontra uma avenida perfeitamente reta formando um ângulo "
            "agudo de $68^\\circ$ à direita, como ilustrado no esquema. Quanto mede o ângulo obtuso $\\alpha$ "
            "situado imediatamente à esquerda sobre a mesma avenida?"
        ),
        "Os dois ângulos juntos completam meia-volta ($180^\\circ$): faça $180^\\circ - 68^\\circ$.",
        (
            "Como os ângulos são suplementares, $\\alpha = 180^\\circ - 68^\\circ = 112^\\circ$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 180 - 68",
        "112",
        [("A", "$22^\\circ$"), ("B", "$102^\\circ$"), ("C", "$118^\\circ$"), ("D", "$122^\\circ$"), ("E", "$112^\\circ$")],
        "E",
        figure=QuestionFigure(
            url=fig_20,
            alt="Avenida horizontal encontrada por rua inclinada formando 68 graus à direita e ângulo obtuso α à esquerda",
            caption="Encontro entre a rua transversal e a avenida formando 68° e α.",
        ),
        figure_archetype="angulos_suplementares_reta",
    )

    # 21 — Luiz Gonzaga Presencial Q02 — geometria — facil (Key A)
    add_item(
        21,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q02",
        "geometria",
        "facil",
        "classificacao_angulo_obtuso_leque",
        "Identificação da única medida de abertura que classifica um ângulo obtuso (entre 90° e 180°)",
        "Obtuso: 90° < θ < 180° => apenas 125° atende (85° e 45° agudos, 90° reto, 180° raso).",
        "Cinco aberturas angulares de um leque: 125°, 85°, 90°, 180° e 45°.",
        "Qual abertura representa um ângulo obtuso.",
        "Distinguir ângulo obtuso de reto (90°) e raso (180°).",
        "Abertura obtusa de um leque de palha",
        (
            "Durante uma aula de Geometria usando leques de palha trançada, a professora pediu que os alunos "
            "abrissem seus leques formando um **ângulo obtuso**. Qual das aberturas abaixo atende corretamente "
            "a esse pedido?"
        ),
        "Um ângulo é classificado como obtuso quando mede estritamente mais que $90^\\circ$ e menos que $180^\\circ$.",
        (
            "Apenas **$125^\\circ$** está estritamente entre $90^\\circ$ e $180^\\circ$ ($45^\\circ$ e $85^\\circ$ "
            "são agudos; $90^\\circ$ é reto; $180^\\circ$ é raso).\n\n**Alternativa correta:** A."
        ),
        "cands = [125, 85, 90, 180, 45]\nCORRECT_LABEL = 'A'\nRESULT = next(x for x in cands if 90 < x < 180)",
        "125",
        [("A", "$125^\\circ$"), ("B", "$85^\\circ$"), ("C", "$90^\\circ$"), ("D", "$180^\\circ$"), ("E", "$45^\\circ$")],
        "A",
    )

    # 22 — Luiz Gonzaga Presencial Q03 — logica — facil (Key B)
    add_item(
        22,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q03",
        "logica",
        "facil",
        "progressao_aritmetica_passo_5_oitavo_termo",
        "Oitavo termo da sequência numérica 4, 9, 14, 19, 24, ... que cresce sempre 5 unidades",
        "a_8 = 4 + 7 × 5 = 4 + 35 = 39.",
        "Sequência começando em 4 com incremento constante +5.",
        "Valor que ocupa a 8ª posição.",
        "Estender os termos (29, 34, 39) ou aplicar 4 + 7 × 5.",
        "Salto constante na trilha numerada",
        (
            "Em uma trilha de pedras no jardim da escola, os números pintados crescem sempre de $5$ em $5$, "
            "começando por $4,\\; 9,\\; 14,\\; 19,\\; 24,\\; \\dots$ Qual número estará pintado na $8^\\text{a}$ pedra?"
        ),
        "Continue somando $+5$ a partir da $5^\\text{a}$ pedra ($24$): $6^\\text{a} \\to 29$, $7^\\text{a} \\to 34$, $8^\\text{a} \\to 39$.",
        (
            "Continuando a sequência: $24 + 5 = 29$ ($6^\\text{a}$), $29 + 5 = 34$ ($7^\\text{a}$) e "
            "$34 + 5 = 39$ ($8^\\text{a}$ pedra).\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 4 + 7 * 5",
        "39",
        [("A", "$34$"), ("B", "$39$"), ("C", "$44$"), ("D", "$36$"), ("E", "$40$")],
        "B",
    )

    # 23 — Luiz Gonzaga Presencial Q04 — probabilidade-estatistica — facil (Key C)
    add_item(
        23,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q04",
        "probabilidade-estatistica",
        "facil",
        "porcentagem_pesquisa_jogos_escola_200",
        "Cálculo de 35% dos 200 estudantes que escolheram queimada na votação da gincana escolar",
        "35% de 200 = 35 × 2 = 70 estudantes.",
        "Total de 200 estudantes votantes; preferência de 35% pela queimada.",
        "Número absoluto de estudantes que votaram em queimada.",
        "Interpretar 35% como 35 a cada 100 (logo 70 em 200).",
        "Votação esportiva na gincana escolar",
        (
            "Na votação da modalidade preferida para os jogos interclasses, participaram exatamente $200$ "
            "estudantes, e $35\\%$ deles escolheram **queimada**. Quantos estudantes votaram em queimada?"
        ),
        "$35\\%$ significa $35$ a cada $100$ estudantes; como são $200$ estudantes (o dobro de $100$), dobre $35$.",
        (
            "Calculando $35\\%$ de $200$: $\\dfrac{35}{100} \\times 200 = 35 \\times 2 = 70$ estudantes.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (35 * 200) // 100",
        "70",
        [("A", "$35$"), ("B", "$60$"), ("C", "$70$"), ("D", "$80$"), ("E", "$65$")],
        "C",
    )

    # 24 — Luiz Gonzaga Presencial Q05 — logica — facil (Key D)
    add_item(
        24,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q05",
        "logica",
        "facil",
        "operacoes_inversas_pontuacao_tabuleiro",
        "Cálculo reverso da pontuação inicial de Bruno após dobrar os pontos e perder 10, terminando com 36",
        "2x - 10 = 36 => 2x = 46 => x = 23 pontos iniciais.",
        "Sequência de operações: (início × 2) - 10 = 36.",
        "Pontuação inicial antes da 1ª rodada.",
        "Desfazer as operações na ordem inversa: somar 10 (46) e dividir por 2 (23).",
        "Desfazendo jogadas no tabuleiro",
        (
            "Em um jogo de perguntas sobre a cultura nordestina, Bruno dobrou sua pontuação inicial na "
            "$1^\\text{a}$ rodada e perdeu $10$ pontos na $2^\\text{a}$ rodada, ficando com $36$ pontos no placar. "
            "Com quantos pontos Bruno começou o jogo?"
        ),
        "Faça o caminho de volta a partir de $36$: some os $10$ pontos perdidos ($46$) e depois divida por $2$.",
        (
            "Invertendo as operações: antes de perder $10$ pontos ele tinha $36 + 10 = 46$ pontos; "
            "antes de dobrar, tinha $\\dfrac{46}{2} = 23$ pontos.\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (36 + 10) // 2",
        "23",
        [("A", "$13$"), ("B", "$18$"), ("C", "$28$"), ("D", "$23$"), ("E", "$26$")],
        "D",
    )

    # 25 — Luiz Gonzaga Presencial Q06 — geometria — facil (Key E)
    add_item(
        25,
        "mandacaru:2026:Presencial:Luiz Gonzaga:Q06",
        "geometria",
        "facil",
        "perimetro_paralelogramo_azulejo_11_7",
        "Perímetro de um ladrilho em formato de paralelogramo com lados adjacentes de 11 cm e 7 cm",
        "Lados opostos congruentes => 2 × (11 + 7) = 36 cm.",
        "Paralelogramo com dois lados medindo 11 cm e dois lados medindo 7 cm.",
        "Contorno completo (perímetro) do ladrilho.",
        "Usar a congruência dos lados opostos do paralelogramo.",
        "Contorno do ladrilho em paralelogramo",
        (
            "Um mosaico colorido usa peças em formato de **paralelogramo**, cujos lados adjacentes medem "
            "$11\\,\\text{cm}$ e $7\\,\\text{cm}$. Qual é a soma das quatro bordas de uma dessas peças?"
        ),
        "Em todo paralelogramo, lados opostos têm a mesma medida: some $11 + 7 + 11 + 7$.",
        (
            "O contorno completo vale $2 \\times (11 + 7) = 2 \\times 18 = 36\\,\\text{cm}$.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 2 * (11 + 7)",
        "36",
        [("A", "$18\\,\\text{cm}$"), ("B", "$29\\,\\text{cm}$"), ("C", "$32\\,\\text{cm}$"), ("D", "$40\\,\\text{cm}$"), ("E", "$36\\,\\text{cm}$")],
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
