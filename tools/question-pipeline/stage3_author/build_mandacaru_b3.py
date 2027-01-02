"""Gera o lote mandacaru_b3 (25 questões objetivas da Mandacaru de Matemática + 4 SVGs contextualizados)."""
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

BATCH_ID = "mandacaru_b3"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["mandacaru_nordeste"]


def build_svg_bandeira_triangulo() -> str:
    """Ilustração contextualizada: estandarte retangular 16 cm x 10 cm com triângulo dourado interno."""
    svg = EditorialSvg(
        380,
        240,
        aria_label="Estandarte retangular de 16 cm de largura por 10 cm de altura contendo um triângulo dourado que liga toda a base inferior ao ponto médio da borda superior",
        bg=T["bg"],
    )
    x0, y0, w, h = 74.0, 46.0, 232.0, 145.0
    svg.rect(x0, y0, w, h, fill=T["sky_soft"], stroke=T["ink"], stroke_width=2.2)
    svg.polygon(
        [(x0, y0 + h), (x0 + w, y0 + h), (x0 + w / 2, y0)],
        fill=T["sun"],
        fill_opacity=0.82,
        stroke=T["terracotta"],
        stroke_width=2.4,
    )
    svg.circle(x0 + w / 2, y0, 3.8, fill=T["crimson"], stroke="none")

    svg.text(x0 + w / 2, y0 + h + 24, "16 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 - 14, y0 + h / 2 + 4, "10 cm", size=13, weight=700, fill=T["ink"], anchor="end")
    svg.text(x0 + w / 2, y0 - 12, "ponto médio", size=12, weight=700, fill=T["crimson"], anchor="middle")

    fname = "mandacaru-b3-02-estandarte-triangulo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_escada_olinda() -> str:
    """Ilustração contextualizada: perfil de escada de 3 degraus com base 12 m e altura 9 m."""
    svg = EditorialSvg(
        380,
        250,
        aria_label="Perfil lateral de escadaria com três degraus, medindo 12 metros na base inferior e 9 metros na parede vertical direita",
        bg=T["bg"],
    )
    # Base em y = 198, x de 68 a 308 (240 px = 12 m -> 20 px/m), altura 9 m = 150 px (50 px por degrau)
    x0, y0 = 68.0, 198.0
    dx, dy = 80.0, 50.0
    pts = [
        (x0, y0),
        (x0 + 3 * dx, y0),
        (x0 + 3 * dx, y0 - 3 * dy),
        (x0 + 2 * dx, y0 - 3 * dy),
        (x0 + 2 * dx, y0 - 2 * dy),
        (x0 + dx, y0 - 2 * dy),
        (x0 + dx, y0 - dy),
        (x0, y0 - dy),
    ]
    svg.polygon(pts, fill=T["terracotta_soft"], stroke=T["terracotta"], stroke_width=2.5)

    svg.text(x0 + 1.5 * dx, y0 + 24, "base = 12 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(x0 + 3 * dx + 14, y0 - 1.5 * dy + 4, "9 m", size=13, weight=700, fill=T["ink"])
    svg.text(x0 + 1.1 * dx, y0 - 2.35 * dy, "3 degraus", size=12, weight=700, fill=T["terracotta"], anchor="end")

    fname = "mandacaru-b3-05-escadaria-perimetro.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_cerca_paralelas() -> str:
    """Ilustração contextualizada: duas ripas paralelas r // s cortadas por travessa diagonal com 52° e θ."""
    svg = EditorialSvg(
        380,
        220,
        aria_label="Duas tábuas horizontais paralelas r e s atravessadas por uma ripa inclinada formando ângulo agudo de 52 graus na tábua superior e ângulo obtuso desconhecido na tábua inferior",
        bg=T["bg"],
    )
    y1, y2 = 66.0, 154.0
    svg.line(48, y1, 332, y1, stroke=T["terracotta"], stroke_width=4.0)
    svg.line(48, y2, 332, y2, stroke=T["terracotta"], stroke_width=4.0)
    # Transversal passando por (215, y1) e (145, y2)
    svg.line(250, 22, 110, 198, stroke=T["ink"], stroke_width=2.8)

    svg.text(340, y1 + 4, "r", size=14, weight=700, fill=T["terracotta"])
    svg.text(340, y2 + 4, "s", size=14, weight=700, fill=T["terracotta"])
    svg.text(244, y1 - 12, "52°", size=13, weight=700, fill=T["cactus"])
    svg.text(196, y2 - 14, "θ = ?", size=14, weight=700, fill=T["crimson"])
    svg.text(190, 206, "r // s (tábuas paralelas)", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "mandacaru-b3-08-cerca-paralelas.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_balao_losango() -> str:
    """Ilustração contextualizada: enfeite junino em losango com diagonais 18 cm e 12 cm."""
    svg = EditorialSvg(
        340,
        250,
        aria_label="Enfeite junino em formato de losango com diagonal horizontal de 18 cm e diagonal vertical de 12 cm",
        bg=T["bg"],
    )
    cx, cy = 170.0, 120.0
    rx, ry = 108.0, 72.0
    pts = [(cx - rx, cy), (cx, cy - ry), (cx + rx, cy), (cx, cy + ry)]
    svg.polygon(pts, fill=T["sun_soft"], stroke=T["crimson"], stroke_width=2.5)
    svg.line(cx - rx, cy, cx + rx, cy, stroke=T["terracotta"], stroke_width=1.6, dash="5,4")
    svg.line(cx, cy - ry, cx, cy + ry, stroke=T["terracotta"], stroke_width=1.6, dash="5,4")

    svg.text(cx + rx / 2, cy - 8, "D = 18 cm", size=12, weight=700, fill=T["terracotta"], anchor="middle")
    svg.text(cx + 10, cy + ry / 2 + 4, "d = 12 cm", size=12, weight=700, fill=T["crimson"])
    svg.text(cx, cy + ry + 28, "Diagonais perpendiculares", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "mandacaru-b3-21-enfeite-losango.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_02 = build_svg_bandeira_triangulo()
    fig_05 = build_svg_escada_olinda()
    fig_08 = build_svg_cerca_paralelas()
    fig_21 = build_svg_balao_losango()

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

    # 01 — Luiz Gonzaga Q12 — logica — medio (Key A)
    add_item(
        1,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q12",
        "logica",
        "medio",
        "quadrado_magico_3x3_soma_15",
        "Determinação do elemento faltante na última linha de um quadrado mágico 3×3 cuja soma constante é 15",
        "Soma mágica = 8 + 1 + 6 = 15; última linha 4 + 9 + x = 15 => x = 2.",
        "Quadrado mágico 3×3 com primeira linha (8, 1, 6) e terceira linha (4, 9, x).",
        "Valor de x que completa a terceira linha.",
        "Identificar primeiro a soma constante pela linha completa e aplicá-la à terceira linha.",
        "Peça oculta no quadrado mágico",
        (
            "Na exposição escolar, um painel traz uma tabela $3 \\times 3$ em que as somas horizontais, "
            "verticais e diagonais são idênticas. A fileira de cima exibe $8$, $1$ e $6$, enquanto a "
            "fileira de baixo exibe $4$, $9$ e $x$. Qual inteiro ocupa o lugar de $x$?"
        ),
        "Some a linha superior ($8 + 1 + 6 = 15$) para descobrir a soma mágica e descubra quanto falta a $4 + 9$ para atingir $15$.",
        (
            "A soma constante do quadrado mágico vale $8 + 1 + 6 = 15$. Na linha inferior, "
            "$4 + 9 + x = 15 \\implies 13 + x = 15 \\implies x = 2$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (8 + 1 + 6) - (4 + 9)",
        "2",
        [("A", "$2$"), ("B", "$3$"), ("C", "$5$"), ("D", "$7$"), ("E", "$1$")],
        "A",
    )

    # 02 — Luiz Gonzaga Q13 — geometria — medio (Key B, SVG)
    add_item(
        2,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q13",
        "geometria",
        "medio",
        "estandarte_retangular_triangulo_dourado",
        "Área do triângulo dourado inscrito em um estandarte retangular de 16 cm × 10 cm",
        "Base = 16 cm, altura = 10 cm => área = (16 × 10)/2 = 80 cm² (exatamente metade do retângulo).",
        "Retângulo 16 cm × 10 cm com triângulo de base 16 cm e vértice superior no ponto médio da borda oposta.",
        "Área da região triangular dourada em cm².",
        "Reconhecer que a altura do triângulo coincide com a altura do retângulo (10 cm).",
        "Triângulo dourado no estandarte junino",
        (
            "Para abrir o desfile da quadrilha, os estudantes confeccionaram o estandarte retangular de "
            "$16\\,\\text{cm}$ por $10\\,\\text{cm}$ mostrado no desenho, aplicando um tecido triangular dourado "
            "da base inferior inteira até o ponto médio da borda de cima. Quantos centímetros quadrados mede "
            "a região pintada de dourado?"
        ),
        "O triângulo tem base $16\\,\\text{cm}$ e altura igual à altura do retângulo ($10\\,\\text{cm}$); aplique $\\dfrac{\\text{base} \\times \\text{altura}}{2}$.",
        (
            "A superfície do triângulo vale $\\dfrac{16 \\times 10}{2} = 80\\,\\text{cm}^2$ "
            "(exatamente metade da área do estandarte retangular).\n\n**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (16 * 10) // 2",
        "80",
        [("A", "$64\\,\\text{cm}^2$"), ("B", "$80\\,\\text{cm}^2$"), ("C", "$96\\,\\text{cm}^2$"), ("D", "$160\\,\\text{cm}^2$"), ("E", "$72\\,\\text{cm}^2$")],
        "B",
        figure=QuestionFigure(
            url=fig_02,
            alt="Estandarte retangular de 16 cm por 10 cm com triângulo dourado da base ao ponto médio superior",
            caption="Estandarte retangular de 16 cm × 10 cm com aplique triangular dourado.",
        ),
        figure_archetype="retangulo_triangulo_inscrito_metade",
    )

    # 03 — Luiz Gonzaga Q14 — logica — medio (Key C)
    add_item(
        3,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q14",
        "logica",
        "medio",
        "transferencia_figurinhas_album_fauna",
        "Equilíbrio após doação: Pedro tinha o triplo de figurinhas de Marina e, ao doar 14 para ela, ficaram iguais",
        "3m - 14 = m + 14 => 2m = 28 => m = 14 figurinhas inicialmente.",
        "Pedro = 3·Marina; transferência de 14 figurinhas iguala as coleções.",
        "Quantidade inicial de figurinhas de Marina.",
        "Perceber que uma transferência de 14 reduz a diferença entre ambos em 28.",
        "Troca de figurinhas da fauna da caatinga",
        (
            "Pedro possuía o triplo de figurinhas da fauna da caatinga que sua prima Marina. Depois que Pedro "
            "deu $14$ de suas figurinhas para Marina, os dois passaram a ter exatamente a mesma quantidade. "
            "Quantas figurinhas Marina tinha no começo?"
        ),
        "Se Marina tinha $m$ e Pedro $3m$, após a doação vale $3m - 14 = m + 14$.",
        (
            "Igualando as novas coleções: $3m - 14 = m + 14 \\implies 2m = 28 \\implies m = 14$ figurinhas "
            "(Pedro tinha $42$, e ambos ficaram com $28$).\n\n**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = (14 * 2) // (3 - 1)",
        "14",
        [("A", "$7$"), ("B", "$12$"), ("C", "$14$"), ("D", "$21$"), ("E", "$28$")],
        "C",
    )

    # 04 — Luiz Gonzaga Q15 — probabilidade-estatistica — medio (Key D)
    add_item(
        4,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q15",
        "probabilidade-estatistica",
        "medio",
        "meta_media_aritmetica_quinta_prova",
        "Nota necessária na 5ª etapa de uma gincana para atingir média 8,0 partindo das notas 7, 9, 8 e 6",
        "Soma alvo = 5 × 8 = 40; soma atual = 7 + 9 + 8 + 6 = 30 => nota necessária = 40 - 30 = 10.",
        "Quatro notas já obtidas (7, 9, 8, 6) e média desejada de 8,0 ao fim de 5 provas.",
        "Nota exigida na 5ª prova.",
        "Converter média alvo em soma total (5 × 8 = 40) antes de subtrair a soma parcial.",
        "Meta de média na gincana cultural",
        (
            "Nas quatro primeiras rodadas de uma gincana escolar, a Equipe Cariri conquistou as notas $7$, "
            "$9$, $8$ e $6$. Para encerrar a competição com média aritmética exata de $8{,}0$ nas cinco rodadas, "
            "qual nota a equipe precisa tirar na $5^\\text{a}$ rodada?"
        ),
        "Para média $8{,}0$ em $5$ rodadas, a soma das cinco notas precisa ser $5 \\times 8 = 40$; subtraia $7 + 9 + 8 + 6$.",
        (
            "A soma necessária nas cinco rodadas é $5 \\times 8 = 40$ pontos. Como a equipe já somou "
            "$7 + 9 + 8 + 6 = 30$ pontos, precisa tirar $40 - 30 = 10$ na última rodada.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 5 * 8 - (7 + 9 + 8 + 6)",
        "10",
        [("A", "$8{,}0$"), ("B", "$8{,}5$"), ("C", "$9{,}0$"), ("D", "$10{,}0$"), ("E", "$9{,}5$")],
        "D",
    )

    # 05 — Luiz Gonzaga Q16 — geometria — dificil (Key E, SVG)
    add_item(
        5,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q16",
        "geometria",
        "dificil",
        "perimetro_escadaria_invariancia_projecoes",
        "Perímetro do perfil de uma escada de 3 degraus com base total 12 m e altura total 9 m",
        "A soma dos pisos horizontais equivale à base (12 m) e a soma dos espelhos verticais equivale à altura (9 m) => P = 2·(12 + 9) = 42 m.",
        "Perfil lateral de escadaria com 3 degraus, base 12 m e parede direita de 9 m.",
        "Comprimento total do contorno externo (perímetro) da figura.",
        "Projetar os degraus sobre os lados opostos do retângulo envolvente 12 m × 9 m.",
        "Contorno da escadaria na ladeira",
        (
            "O perfil lateral da escadaria representada no esquema possui $3$ degraus, estendendo-se por "
            "$12\\,\\text{m}$ na base horizontal e subindo $9\\,\\text{m}$ na vertical do lado direito. "
            "Quanto mede o contorno externo completo (perímetro) dessa figura?"
        ),
        "Os trechos horizontais dos degraus somam exatamente $12\\,\\text{m}$, e os trechos verticais somam exatamente $9\\,\\text{m}$, igualando o perímetro de um retângulo $12 \\times 9$.",
        (
            "Projetando os degraus, a soma dos segmentos horizontais superiores vale $12\\,\\text{m}$ e a "
            "soma dos segmentos verticais esquerdos vale $9\\,\\text{m}$. Logo, o perímetro completo mede "
            "$12 + 9 + 12 + 9 = 42\\,\\text{m}$.\n\n**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = 2 * (12 + 9)",
        "42",
        [("A", "$21\\,\\text{m}$"), ("B", "$33\\,\\text{m}$"), ("C", "$36\\,\\text{m}$"), ("D", "$39\\,\\text{m}$"), ("E", "$42\\,\\text{m}$")],
        "E",
        figure=QuestionFigure(
            url=fig_05,
            alt="Perfil lateral de escada de 3 degraus com base 12 m e altura vertical 9 m",
            caption="Perfil de escadaria com base 12 m e elevação total de 9 m.",
        ),
        figure_archetype="escada_perimetro_projecao",
    )

    # 06 — Luiz Gonzaga Q17 — logica — dificil (Key A)
    add_item(
        6,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q17",
        "logica",
        "dificil",
        "subida_escorregamento_caranguejo_mangue",
        "Dia em que um caranguejo atinge o topo de um tronco de 230 cm subindo 50 cm de dia e escorregando 20 cm à noite",
        "Avanço líquido = 30 cm/dia; após 6 dias está em 180 cm; durante o 7º dia sobe +50 cm e atinge 230 cm sem escorregar.",
        "Tronco vertical de 230 cm; subida diurna de 50 cm e recuo noturno de 20 cm.",
        "Em qual dia o caranguejo chega ao topo pela primeira vez.",
        "Evitar dividir 230/30 diretamente, pois no último dia o topo é alcançado antes do recuo noturno.",
        "Escalada do caranguejo no manguezal",
        (
            "Um caranguejo tenta escalar um tronco úmido de $230\\,\\text{cm}$ de altura no manguezal. "
            "Durante o dia ele consegue subir $50\\,\\text{cm}$, mas durante a noite escorrega $20\\,\\text{cm}$ "
            "para baixo. Partindo do chão no $1^\\circ$ dia, em qual dia ele alcançará o topo do tronco pela primeira vez?"
        ),
        "O ganho líquido por ciclo completo (dia + noite) é $30\\,\\text{cm}$; veja em que altura ele acorda no início do $7^\\circ$ dia antes de subir $+50\\,\\text{cm}$.",
        (
            "Ao fim de cada dia completo ele avança $50 - 20 = 30\\,\\text{cm}$. Depois de $6$ dias completos "
            "ele está a $6 \\times 30 = 180\\,\\text{cm}$. Na manhã do **$7^\\circ$ dia**, sobe $50\\,\\text{cm}$ "
            "e atinge $180 + 50 = 230\\,\\text{cm}$, chegando ao topo.\n\n**Alternativa correta:** A."
        ),
        "h, d = 0, 0\nwhile True:\n    d += 1\n    h += 50\n    if h >= 230:\n        break\n    h -= 20\nCORRECT_LABEL = 'A'\nRESULT = d",
        "7",
        [("A", "$7^\\circ$ dia"), ("B", "$8^\\circ$ dia"), ("C", "$6^\\circ$ dia"), ("D", "$9^\\circ$ dia"), ("E", "$5^\\circ$ dia")],
        "A",
    )

    # 07 — Luiz Gonzaga Q18 — geometria — dificil (Key B)
    add_item(
        7,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q18",
        "geometria",
        "dificil",
        "revestimento_salao_ladrilhos_50cm",
        "Quantidade de ladrilhos quadrados de 50 cm necessários para revestir um salão retangular de 6 m × 4 m",
        "6 m = 12 ladrilhos de 0,5 m; 4 m = 8 ladrilhos de 0,5 m => 12 × 8 = 96 ladrilhos.",
        "Salão 6 m × 4 m e ladrilhos quadrados de 50 cm (0,5 m) de lado.",
        "Número total de ladrilhos necessários sem desperdício.",
        "Converter 50 cm em 0,5 m (4 peças por metro quadrado) e multiplicar por 24 m².",
        "Ladrilhamento do salão comunitário",
        (
            "A diretoria vai revestir integralmente um pátio retangular de $6\\,\\text{m}$ por $4\\,\\text{m}$ "
            "empregando placas quadradas de granilite com $50\\,\\text{cm}$ de aresta, assentadas lado a lado "
            "sem frestas. Quantas placas de granilite cobrem toda essa superfície?"
        ),
        "Cada metro comporta $2$ lajotas de $50\\,\\text{cm}$, logo cada metro quadrado ($1\\,\\text{m} \\times 1\\,\\text{m}$) usa $4$ lajotas.",
        (
            "Como $50\\,\\text{cm} = 0{,}5\\,\\text{m}$, cabem $\\dfrac{6}{0{,}5} = 12$ lajotas no comprimento "
            "e $\\dfrac{4}{0{,}5} = 8$ lajotas na largura, totalizando $12 \\times 8 = 96$ lajotas.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (600 // 50) * (400 // 50)",
        "96",
        [("A", "$48$"), ("B", "$96$"), ("C", "$72$"), ("D", "$120$"), ("E", "$64$")],
        "B",
    )

    # 08 — Luiz Gonzaga Q19 — geometria — dificil (Key C, SVG)
    add_item(
        8,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q19",
        "geometria",
        "dificil",
        "angulos_paralelas_cerca_madeira",
        "Cálculo do ângulo obtuso θ em duas tábuas paralelas r // s cortadas por transversal com ângulo agudo de 52°",
        "Ângulo correspondente agudo na reta s mede 52°; sendo θ suplementar, θ = 180° - 52° = 128°.",
        "Retas paralelas r // s com transversal formando 52° em r e ângulo obtuso suplementar θ em s.",
        "Medida em graus do ângulo θ.",
        "Aplicar suplementaridade de ângulos em retas paralelas cortadas por transversal.",
        "Inclinação da travessa na cerca de madeira",
        (
            "Em um portão de fazenda, duas tábuas horizontais paralelas $r \\parallel s$ são reforçadas por "
            "uma ripa diagonal que forma um ângulo agudo de $52^\\circ$ com a tábua superior, conforme ilustrado. "
            "Quanto mede o ângulo obtuso $\\theta$ assinalado sobre a tábua inferior?"
        ),
        "Em retas paralelas cortadas por uma transversal, os ângulos agudos valem $52^\\circ$ e os ângulos obtusos são suplementares ($180^\\circ - 52^\\circ$).",
        (
            "Como $r \\parallel s$, o ângulo agudo correspondente na tábua inferior também mede $52^\\circ$. "
            "Sendo $\\theta$ suplementar a ele, temos $\\theta = 180^\\circ - 52^\\circ = 128^\\circ$.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 180 - 52",
        "128",
        [("A", "$52^\\circ$"), ("B", "$118^\\circ$"), ("C", "$128^\\circ$"), ("D", "$132^\\circ$"), ("E", "$138^\\circ$")],
        "C",
        figure=QuestionFigure(
            url=fig_08,
            alt="Duas tábuas horizontais paralelas r e s atravessadas por ripa inclinada com ângulo de 52 graus em cima e ângulo obtuso desconhecido embaixo",
            caption="Tábuas paralelas r e s com travessa diagonal formando 52° e θ.",
        ),
        figure_archetype="retas_paralelas_transversal_suplementar",
    )

    # 09 — Luiz Gonzaga Q20 — logica — dificil (Key D)
    add_item(
        9,
        "mandacaru:2026:On-line:Luiz Gonzaga:Q20",
        "logica",
        "dificil",
        "crescimento_mudas_caju_umbu_triplo",
        "Semanas até que uma muda de caju (38 cm) tenha exatamente o triplo da altura de uma muda de umbu (10 cm), ambas crescendo 1 cm/semana",
        "38 + t = 3(10 + t) => 38 + t = 30 + 3t => 2t = 8 => t = 4 semanas (42 cm e 14 cm).",
        "Muda de caju com 38 cm e muda de umbu com 10 cm, ambas crescendo 1 cm por semana.",
        "Número de semanas até a altura da muda de caju igualar o triplo da de umbu.",
        "Usar a diferença constante de 28 cm entre as alturas.",
        "Crescimento simultâneo no viveiro escolar",
        (
            "No viveiro da horta escolar, uma muda de caju está com $38\\,\\text{cm}$ de altura e uma muda "
            "de umbu está com $10\\,\\text{cm}$. Sabendo que ambas crescem exatamente $1\\,\\text{cm}$ por "
            "semana, após quantas semanas a muda de caju terá o triplo da altura da muda de umbu?"
        ),
        "A diferença entre as duas alturas permanece sempre $38 - 10 = 28\\,\\text{cm}$; quando uma for o triplo da outra, essa diferença valerá o dobro da menor.",
        (
            "Passadas $t$ semanas, temos $38 + t = 3(10 + t) \\implies 38 + t = 30 + 3t \\implies 2t = 8 \\implies t = 4$ semanas "
            "(alturas finais de $42\\,\\text{cm}$ e $14\\,\\text{cm}$).\n\n**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = next(t for t in range(1, 30) if 38 + t == 3 * (10 + t))",
        "4",
        [("A", "$2$ semanas"), ("B", "$3$ semanas"), ("C", "$5$ semanas"), ("D", "$4$ semanas"), ("E", "$6$ semanas")],
        "D",
    )

    # 10 — Zumbi dos Palmares Q01 — algebra — facil (Key E)
    add_item(
        10,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q01",
        "algebra",
        "facil",
        "funcao_afim_aluguel_bicicleta_aracaju",
        "Cálculo do número de horas de aluguel de bicicleta com taxa fixa de R$ 12 e R$ 8/hora totalizando R$ 52",
        "12 + 8h = 52 => 8h = 40 => h = 5 horas.",
        "Tarifa fixa R$ 12,00 + R$ 8,00 por hora; valor pago R$ 52,00.",
        "Duração do passeio em horas.",
        "Descontar primeiro a taxa fixa antes de dividir pelo valor horário.",
        "Passeio de bicicleta na orla de Aracaju",
        (
            "Um quiosque na orla de Atalaia, em Aracaju, aluga bicicletas cobrando $\\text{R\\$}\\,12{,}00$ de "
            "entrada fixa somados a $\\text{R\\$}\\,8{,}00$ por hora pedalada. Se um turista pagou "
            "exatamente $\\text{R\\$}\\,52{,}00$ ao devolver a bicicleta, por quantas horas ele pedalou?"
        ),
        "Subtraia a taxa fixa ($12$) do total pago ($52$) e divida o restante por $8$.",
        (
            "Montando a equação $12 + 8h = 52$, obtemos $8h = 40 \\implies h = 5$ horas.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = (52 - 12) // 8",
        "5",
        [("A", "$3$ horas"), ("B", "$4$ horas"), ("C", "$6$ horas"), ("D", "$7$ horas"), ("E", "$5$ horas")],
        "E",
    )

    # 11 — Zumbi dos Palmares Q02 — algebra — facil (Key A)
    add_item(
        11,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q02",
        "algebra",
        "facil",
        "potenciacao_expressao_fracionaria_simples",
        "Avaliação da expressão com potências (2⁴ + 3²) / 5",
        "2⁴ = 16, 3² = 9 => (16 + 9) / 5 = 25 / 5 = 5.",
        "Expressão numérica (2⁴ + 3²) / 5.",
        "Quociente exato da expressão.",
        "Calcular corretamente 2⁴ = 16 (evitando confundir com 2 × 4 = 8).",
        "Cálculo rápido com potências naturais",
        (
            "Em uma etapa relâmpago de cálculo mental, a equipe precisa simplificar a fração "
            "$\\dfrac{2^4 + 3^2}{5}$ sem usar calculadora. Qual número inteiro resulta dessa expressão?"
        ),
        "Calcule $2^4 = 2 \\times 2 \\times 2 \\times 2 = 16$ e $3^2 = 9$, some e divida por $5$.",
        (
            "Substituindo as potências: $\\dfrac{16 + 9}{5} = \\dfrac{25}{5} = 5$.\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (2**4 + 3**2) // 5",
        "5",
        [("A", "$5$"), ("B", "$3$"), ("C", "$4$"), ("D", "$6$"), ("E", "$7$")],
        "A",
    )

    # 12 — Zumbi dos Palmares Q03 — algebra — facil (Key B)
    add_item(
        12,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q03",
        "algebra",
        "facil",
        "notacao_cientifica_distancia_recife_salvador",
        "Conversão de 800 km em metros expressa em notação científica (8 × 10⁵ m)",
        "800 km = 800.000 m = 8 × 10⁵ m.",
        "Distância rodoviária aproximada de 800 km entre Recife e Salvador.",
        "Mesma distância em metros escrita em notação científica.",
        "Combinar fator 10³ (km → m) com 8 × 10² para obter 8 × 10⁵.",
        "Notação científica na rodovia do litoral",
        (
            "A distância rodoviária aproximada entre Recife e Salvador é de $800\\,\\text{km}$. "
            "Convertendo essa medida para **metros** e escrevendo-a em notação científica, obtém-se:"
        ),
        "Multiplique $800$ por $1\\,000$ ($800\\,000\\,\\text{m}$) e conte quantos zeros acompanham o algarismo $8$.",
        (
            "Como $1\\,\\text{km} = 1\\,000\\,\\text{m}$, temos $800\\,\\text{km} = 800\\,000\\,\\text{m} = 8 \\times 10^5\\,\\text{m}$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = 800 * 1000",
        "800000",
        [
            ("A", "$8 \\times 10^4\\,\\text{m}$"),
            ("B", "$8 \\times 10^5\\,\\text{m}$"),
            ("C", "$8 \\times 10^6\\,\\text{m}$"),
            ("D", "$8 \\times 10^3\\,\\text{m}$"),
            ("E", "$80 \\times 10^5\\,\\text{m}$"),
        ],
        "B",
    )

    # 13 — Zumbi dos Palmares Q04 — logica — facil (Key C)
    add_item(
        13,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q04",
        "logica",
        "facil",
        "negacao_quantificador_universal_barcos",
        "Negação lógica correta da afirmação universal 'Todos os barcos voltaram antes do pôr do sol'",
        "¬(∀x P(x)) ⇔ ∃x ¬P(x): pelo menos um barco não voltou antes do pôr do sol.",
        "Afirmação falsa: 'Todos os barcos voltaram antes do pôr do sol'.",
        "Conclusão logicamente equivalente à falsidade dessa frase.",
        "Evitar o erro comum de negar 'todos' usando 'nenhum'.",
        "Negação lógica na colônia de pescadores",
        (
            "Ao conferir o cais no fim da tarde, o vigia anunciou: *\"Todos os barcos voltaram antes do pôr do sol.\"* "
            "Mais tarde, descobriu-se que a frase do vigia era **falsa**. Qual afirmação é necessariamente verdadeira?"
        ),
        "Para refutar \"todos fizeram $X$\", não é preciso que *nenhum* tenha feito: basta existir *ao menos um* que não fez $X$.",
        (
            "A negação lógica de uma proposição universal (\"todo $A$ é $B$\") é uma proposição existencial "
            "(\"pelo menos um $A$ não é $B$\"). Logo, **pelo menos um barco não voltou antes do pôr do sol**.\n\n"
            "**Alternativa correta:** C."
        ),
        "CORRECT_LABEL = 'C'\nRESULT = 'pelo_menos_um_nao_voltou'",
        "pelo_menos_um_nao_voltou",
        [
            ("A", "Nenhum barco voltou antes do pôr do sol."),
            ("B", "A maioria dos barcos não voltou antes do pôr do sol."),
            ("C", "Pelo menos um barco não voltou antes do pôr do sol."),
            ("D", "Exatamente um barco voltou após o pôr do sol."),
            ("E", "Todos os barcos voltaram depois do pôr do sol."),
        ],
        "C",
    )

    # 14 — Zumbi dos Palmares Q05 — geometria — facil (Key D)
    add_item(
        14,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q05",
        "geometria",
        "facil",
        "soma_angulos_internos_pentagono_pipa",
        "Soma dos ângulos internos de uma pipa pentagonal convexa via (n - 2)·180°",
        "(5 - 2) × 180° = 3 × 180° = 540°.",
        "Pipa de papel em formato de pentágono convexo (5 lados).",
        "Soma das medidas dos cinco ângulos internos.",
        "Decompor o pentágono em 3 triângulos a partir de um vértice.",
        "Soma angular da pipa pentagonal",
        (
            "Uma pipa artesanal confeccionada para o festival dos ventos em Jericoacoara tem contorno "
            "convexo de **cinco lados** (pentágono). Quantos graus totalizam os cinco ângulos internos dessa pipa quando somados?"
        ),
        "A partir de um vértice, um pentágono pode ser repartido em $5 - 2 = 3$ triângulos; multiplique $3 \\times 180^\\circ$.",
        (
            "Pela fórmula $S_i = (n - 2) \\cdot 180^\\circ$, com $n = 5$, obtemos $3 \\times 180^\\circ = 540^\\circ$.\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = (5 - 2) * 180",
        "540",
        [("A", "$360^\\circ$"), ("B", "$450^\\circ$"), ("C", "$720^\\circ$"), ("D", "$540^\\circ$"), ("E", "$600^\\circ$")],
        "D",
    )

    # 15 — Zumbi dos Palmares Q06 — probabilidade-estatistica — facil (Key E)
    add_item(
        15,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q06",
        "probabilidade-estatistica",
        "facil",
        "media_temperaturas_tardes_mossoro",
        "Média aritmética de cinco temperaturas vespertinas em Mossoró (32, 34, 35, 33 e 36 °C)",
        "(32 + 34 + 35 + 33 + 36) / 5 = 170 / 5 = 34 °C.",
        "Cinco temperaturas registradas: 32, 34, 35, 33 e 36 °C.",
        "Média aritmética dessas cinco medições.",
        "Perceber a simetria em torno de 34 °C (-2, 0, +1, -1, +2).",
        "Temperaturas vespertinas em Mossoró",
        (
            "Em cinco tardes seguidas de setembro, um termômetro em Mossoró marcou $32^\\circ\\text{C}$, "
            "$34^\\circ\\text{C}$, $35^\\circ\\text{C}$, $33^\\circ\\text{C}$ e $36^\\circ\\text{C}$. "
            "Qual foi a temperatura média registrada nesse período?"
        ),
        "Some as cinco temperaturas ($170$) e divida por $5$ (ou note que os desvios em torno de $34$ se anulam: $-2, 0, +1, -1, +2$).",
        (
            "A média aritmética vale $\\dfrac{32 + 34 + 35 + 33 + 36}{5} = \\dfrac{170}{5} = 34^\\circ\\text{C}$.\n\n"
            "**Alternativa correta:** E."
        ),
        "vals = [32, 34, 35, 33, 36]\nCORRECT_LABEL = 'E'\nRESULT = sum(vals) // len(vals)",
        "34",
        [("A", "$33^\\circ\\text{C}$"), ("B", "$33{,}5^\\circ\\text{C}$"), ("C", "$34{,}5^\\circ\\text{C}$"), ("D", "$35^\\circ\\text{C}$"), ("E", "$34^\\circ\\text{C}$")],
        "E",
    )

    # 16 — Zumbi dos Palmares Q07 — geometria — facil (Key A)
    add_item(
        16,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q07",
        "geometria",
        "facil",
        "diametro_bambole_conversao_metros",
        "Conversão do raio de 45 cm de um aro circular para seu diâmetro em metros (0,90 m)",
        "Diâmetro = 2 × 45 cm = 90 cm = 0,90 m.",
        "Aro circular com raio de 45 cm.",
        "Medida do diâmetro expressa em metros.",
        "Dobrar o raio para achar o diâmetro e dividir por 100 para converter cm em m.",
        "Diâmetro do aro de ginástica em metros",
        (
            "Para uma apresentação cultural escolar, os alunos utilizaram aros circulares de raio igual a "
            "$45\\,\\text{cm}$. Qual é a medida do **diâmetro** de cada aro expressa em metros?"
        ),
        "O diâmetro é o dobro do raio ($2 \\times 45 = 90\\,\\text{cm}$); divida por $100$ para passar de centímetros para metros.",
        (
            "O diâmetro mede $2 \\times 45 = 90\\,\\text{cm} = \\dfrac{90}{100}\\,\\text{m} = 0{,}90\\,\\text{m}$.\n\n"
            "**Alternativa correta:** A."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'A'\nRESULT = Fraction(2 * 45, 100)",
        "9/10",
        [("A", "$0{,}90\\,\\text{m}$"), ("B", "$0{,}45\\,\\text{m}$"), ("C", "$9{,}0\\,\\text{m}$"), ("D", "$1{,}80\\,\\text{m}$"), ("E", "$0{,}85\\,\\text{m}$")],
        "A",
    )

    # 17 — Zumbi dos Palmares Q08 — logica — facil (Key B)
    add_item(
        17,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q08",
        "logica",
        "facil",
        "sequencia_ciclica_letras_manda",
        "Determinação da 42ª letra na repetição contínua do bloco de cinco letras M-A-N-D-A",
        "42 = 8·5 + 2 => 2ª letra do bloco M-A-N-D-A = A.",
        "Bloco periódico M-A-N-D-A repetido indefinidamente.",
        "Letra que ocupa a 42ª posição.",
        "Calcular o resto de 42 na divisão por 5.",
        "Fita decorativa com letras repetidas",
        (
            "Uma faixa estampada para a olimpíada escolar repete continuamente o bloco de cinco letras "
            "`M-A-N-D-A-M-A-N-D-A-...` sem espaços. Qual letra ocupará a $42^\\text{a}$ posição dessa faixa?"
        ),
        "Como o bloco possui $5$ letras, divida $42$ por $5$: o resto ($2$) indica a posição dentro de `M-A-N-D-A`.",
        (
            "Dividindo $42$ por $5$, temos $42 = 8 \\times 5 + 2$. A $2^\\text{a}$ letra do bloco `M-A-N-D-A` "
            "é **A**.\n\n**Alternativa correta:** B."
        ),
        "bloco = 'MANDA'\nCORRECT_LABEL = 'B'\nRESULT = bloco[(42 - 1) % 5]",
        "A",
        [("A", "M"), ("B", "A"), ("C", "N"), ("D", "D"), ("E", "C")],
        "B",
    )

    # 18 — Zumbi dos Palmares Q09 — probabilidade-estatistica — facil (Key C)
    add_item(
        18,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q09",
        "probabilidade-estatistica",
        "facil",
        "moda_pontuacoes_maracatu",
        "Identificação da moda no conjunto de sete notas de um grupo de maracatu (6, 8, 9, 8, 7, 8, 10)",
        "Frequências: 6(1), 7(1), 8(3), 9(1), 10(1) => moda = 8.",
        "Sete pontuações: 6, 8, 9, 8, 7, 8 e 10.",
        "Moda estatística do conjunto.",
        "Distinguir moda (valor de maior frequência) de média e amplitude.",
        "Moda das pontuações no maracatu",
        (
            "Os sete jurados de uma mostra de maracatu atribuíram a uma agremiação as notas $6$, $8$, $9$, "
            "$8$, $7$, $8$ e $10$. Qual valor representa a **moda** desse conjunto de notas?"
        ),
        "A moda é o valor que aparece com maior frequência no conjunto de dados.",
        (
            "A nota $8$ aparece $3$ vezes, enquanto todas as outras ($6, 7, 9, 10$) aparecem apenas $1$ vez. "
            "Logo, a moda é **$8$**.\n\n**Alternativa correta:** C."
        ),
        "from collections import Counter\nvals = [6, 8, 9, 8, 7, 8, 10]\nCORRECT_LABEL = 'C'\nRESULT = Counter(vals).most_common(1)[0][0]",
        "8",
        [("A", "$7$"), ("B", "$9$"), ("C", "$8$"), ("D", "$10$"), ("E", "$6$")],
        "C",
    )

    # 19 — Zumbi dos Palmares Q10 — logica — facil (Key D)
    add_item(
        19,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q10",
        "logica",
        "facil",
        "palindromo_hodometro_van_turistica",
        "Quilometragem até o próximo número palíndromo no painel de uma van após exibir 14.841 km",
        "Próximo palíndromo após 14841 é 14941 => diferença = 14941 - 14841 = 100 km.",
        "Hodômetro exibindo o palíndromo 14.841 km.",
        "Distância em quilômetros até o palíndromo imediatamente seguinte.",
        "Incrementar o dígito central das centenas (8 -> 9) preservando a simetria 14_41.",
        "Próximo palíndromo no painel da van",
        (
            "Durante um passeio pela Rota do Sol, o marcador de quilometragem de uma van turística exibiu "
            "$14\\,841\\,\\text{km}$, um número palíndromo (lê-se igual nos dois sentidos). Quantos quilômetros "
            "a van precisará rodar para que o marcador exiba o próximo número palíndromo?"
        ),
        "Mantendo as extremidades simétricas `14_41`, basta aumentar o dígito central de $8$ para $9$, obtendo $14\\,941$.",
        (
            "O menor palíndromo estritamente maior que $14\\,841$ é $14\\,941$. Subtraindo, a van precisará "
            "rodar $14\\,941 - 14\\,841 = 100\\,\\text{km}$.\n\n**Alternativa correta:** D."
        ),
        "nxt = next(n for n in range(14842, 16000) if str(n) == str(n)[::-1])\nCORRECT_LABEL = 'D'\nRESULT = nxt - 14841",
        "100",
        [("A", "$90\\,\\text{km}$"), ("B", "$110\\,\\text{km}$"), ("C", "$101\\,\\text{km}$"), ("D", "$100\\,\\text{km}$"), ("E", "$111\\,\\text{km}$")],
        "D",
    )

    # 20 — Zumbi dos Palmares Q11 — logica — medio (Key E)
    add_item(
        20,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q11",
        "logica",
        "medio",
        "casa_dos_pombos_aniversarios_25_alunos",
        "Aplicação do Princípio da Casa dos Pombos para 25 estudantes distribuídos nos 12 meses do ano",
        "Se cada um dos 12 meses tivesse no máximo 2 alunos, caberiam só 24; com 25 alunos, pelo menos um mês tem 3.",
        "Turma com 25 estudantes e 12 meses no calendário.",
        "Número mínimo garantido de estudantes nascidos em um mesmo mês.",
        "Usar ceil(25 / 12) = 3 pelo Princípio da Casa dos Pombos generalizado.",
        "Aniversariantes do mesmo mês na turma",
        (
            "Em uma oficina de música com $25$ estudantes, o professor observou as datas de nascimento de "
            "toda a turma. Independentemente de quais sejam as datas, pode-se garantir com certeza absoluta "
            "que existe pelo menos um mês do ano com, no mínimo, quantos aniversariantes?"
        ),
        "Se todos os $12$ meses tivessem no máximo $2$ aniversariantes, haveria no máximo $12 \\times 2 = 24$ estudantes; onde entra o $25^\\circ$?",
        (
            "Pelo Princípio da Casa dos Pombos, distribuindo $25$ pessoas em $12$ meses, como "
            "$25 = 2 \\times 12 + 1$, ao menos um mês reunirá no mínimo $2 + 1 = 3$ aniversariantes.\n\n"
            "**Alternativa correta:** E."
        ),
        "import math\nCORRECT_LABEL = 'E'\nRESULT = math.ceil(25 / 12)",
        "3",
        [("A", "$1$"), ("B", "$2$"), ("C", "$4$"), ("D", "$5$"), ("E", "$3$")],
        "E",
    )

    # 21 — Zumbi dos Palmares Q12 — geometria — medio (Key A, SVG)
    add_item(
        21,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q12",
        "geometria",
        "medio",
        "area_enfeite_junino_losango_18_12",
        "Área de um enfeite junino em formato de losango com diagonais perpendiculares de 18 cm e 12 cm",
        "Área = (D · d) / 2 = (18 · 12) / 2 = 108 cm².",
        "Losango com diagonal maior D = 18 cm e diagonal menor d = 12 cm.",
        "Superfície da face do enfeite em cm².",
        "Aplicar (D × d) / 2 sem esquecer a divisão por 2.",
        "Papel colorido no enfeite em losango",
        (
            "Para enfeitar a quadrilha escolar, os alunos cortaram uma bandeirinha em losango cujos eixos "
            "internos ortogonais medem $D = 18\\,\\text{cm}$ e $d = 12\\,\\text{cm}$, segundo o desenho. "
            "Quantos centímetros quadrados de papel colorido cobrem essa face?"
        ),
        "A área de um losango é metade do produto de suas diagonais: $A = \\dfrac{D \\cdot d}{2}$.",
        (
            "Calculando a área do losango:\n"
            "$$A = \\frac{18 \\times 12}{2} = 9 \\times 12 = 108\\,\\text{cm}^2.$$\n\n**Alternativa correta:** A."
        ),
        "CORRECT_LABEL = 'A'\nRESULT = (18 * 12) // 2",
        "108",
        [("A", "$108\\,\\text{cm}^2$"), ("B", "$216\\,\\text{cm}^2$"), ("C", "$96\\,\\text{cm}^2$"), ("D", "$60\\,\\text{cm}^2$"), ("E", "$120\\,\\text{cm}^2$")],
        "A",
        figure=QuestionFigure(
            url=fig_21,
            alt="Enfeite em formato de losango com diagonais perpendiculares D = 18 cm e d = 12 cm",
            caption="Enfeite junino em formato de losango com diagonais 18 cm e 12 cm.",
        ),
        figure_archetype="losango_area_diagonais",
    )

    # 22 — Zumbi dos Palmares Q13 — logica — medio (Key B)
    add_item(
        22,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q13",
        "logica",
        "medio",
        "apertos_de_mao_encontro_seis_professores",
        "Contagem de cumprimentos entre pares distintos em um encontro com 6 professores",
        "C(6, 2) = 6 × 5 / 2 = 15 apertos de mão.",
        "6 professores cumprimentando cada colega exatamente uma vez.",
        "Total de apertos de mão realizados.",
        "Dividir 6 × 5 por 2 para não contar cada par duas vezes.",
        "Cumprimentos na abertura da oficina",
        (
            "Antes de iniciar uma oficina de robótica no Nordeste, $6$ professores cumprimentaram-se trocando "
            "exatamente um aperto de mão entre cada par distinto de colegas. Quantos apertos de mão ocorreram "
            "ao todo?"
        ),
        "Cada um dos $6$ professores cumprimenta $5$ colegas, mas cada aperto envolve $2$ pessoas: calcule $\\dfrac{6 \\times 5}{2}$.",
        (
            "O número de pares distintos escolhidos entre $6$ pessoas é:\n"
            "$$\\binom{6}{2} = \\frac{6 \\times 5}{2} = 15\\text{ apertos de mão.}$$\n\n**Alternativa correta:** B."
        ),
        "import math\nCORRECT_LABEL = 'B'\nRESULT = math.comb(6, 2)",
        "15",
        [("A", "$12$"), ("B", "$15$"), ("C", "$18$"), ("D", "$30$"), ("E", "$21$")],
        "B",
    )

    # 23 — Zumbi dos Palmares Q14 — logica — medio (Key C)
    add_item(
        23,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q14",
        "logica",
        "medio",
        "senha_cadeado_tres_digitos_relacoes",
        "Dedução da senha de 3 dígitos (634) a partir das relações centena = 2·dezena, unidade = dezena + 1 e soma = 13",
        "2d + d + (d + 1) = 13 => 4d = 12 => d = 3 => centena = 6, unidade = 4 => senha 634.",
        "Código de 3 dígitos: centena = 2d, dezena = d, unidade = d + 1, soma dos três dígitos = 13.",
        "Senha exata de três algarismos.",
        "Expressar todos os três dígitos em função do dígito central d.",
        "Decifrando a senha do baú de livros",
        (
            "Para abrir o baú de livros da biblioteca, os alunos descobriram três pistas sobre a senha de "
            "$3$ dígitos: o algarismo das centenas equivale ao dobro do das dezenas, o das unidades excede em "
            "$1$ o das dezenas, e ao somar os três algarismos obtém-se $13$. Qual é a senha do baú?"
        ),
        "Chame o dígito das dezenas de $d$: então as centenas valem $2d$, as unidades valem $d + 1$ e $2d + d + (d + 1) = 13$.",
        (
            "Resolvendo $2d + d + (d + 1) = 13$, temos $4d + 1 = 13 \\implies 4d = 12 \\implies d = 3$. "
            "Logo, centenas $= 6$, dezenas $= 3$ e unidades $= 4$, formando a senha **$634$**.\n\n"
            "**Alternativa correta:** C."
        ),
        "d = (13 - 1) // 4\nCORRECT_LABEL = 'C'\nRESULT = f'{2*d}{d}{d+1}'",
        "634",
        [("A", "$423$"), ("B", "$845$"), ("C", "$634$"), ("D", "$643$"), ("E", "$436$")],
        "C",
    )

    # 24 — Zumbi dos Palmares Q15 — algebra — medio (Key D)
    add_item(
        24,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q15",
        "algebra",
        "medio",
        "sistema_ingressos_cinema_sao_luiz",
        "Número de ingressos inteiros comprados por 12 amigos no Cinema São Luiz (inteira R$ 20, meia R$ 10, total R$ 170)",
        "20x + 10(12 - x) = 170 => 10x + 120 = 170 => 10x = 50 => x = 5 inteiras.",
        "12 ingressos ao todo (R$ 20 inteira, R$ 10 meia); gasto total de R$ 170.",
        "Quantidade de entradas inteiras adquiridas.",
        "Montar sistema linear simples de 2 variáveis ou usar o método da diferença unitária (R$ 10).",
        "Ingressos no Cinema São Luiz",
        (
            "Um grupo de $12$ amigos foi assistir a um filme brasileiro no histórico Cinema São Luiz, no Recife. "
            "A entrada inteira custava $\\text{R\\$}\\,20$ e a meia-entrada custava $\\text{R\\$}\\,10$, e o grupo "
            "gastou $\\text{R\\$}\\,170$ na bilheteria. Quantas entradas **inteiras** eles compraram?"
        ),
        "Se todos os $12$ tivessem pago meia-entrada ($12 \\times 10 = \\text{R\\$}\\,120$), faltariam $\\text{R\\$}\\,50$ para $\\text{R\\$}\\,170$; cada inteira acrescenta $\\text{R\\$}\\,10$.",
        (
            "Chamando de $x$ as inteiras e $12 - x$ as meias:\n"
            "$$20x + 10(12 - x) = 170 \\implies 10x + 120 = 170 \\implies 10x = 50 \\implies x = 5.$$\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = next(x for x in range(13) if 20*x + 10*(12-x) == 170)",
        "5",
        [("A", "$4$"), ("B", "$6$"), ("C", "$7$"), ("D", "$5$"), ("E", "$8$")],
        "D",
    )

    # 25 — Zumbi dos Palmares Q16 — logica — dificil (Key E)
    add_item(
        25,
        "mandacaru:2026:On-line:Zumbi dos Palmares:Q16",
        "logica",
        "dificil",
        "equivalencia_trocas_artesanato_proporcoes",
        "Encadeamento de trocas equivalentes: 2 chapéus = 3 sandálias e 2 sandálias = 5 redes => 4 chapéus = 15 redes",
        "4 chapéus = 2 × (2 chapéus) = 2 × (3 sandálias) = 6 sandálias = 3 × (2 sandálias) = 3 × 5 = 15 redes.",
        "Taxas de troca: 2 chapéus de palha <-> 3 pares de sandálias; 2 pares de sandálias <-> 5 redes pequenas.",
        "Quantas redes pequenas equivalem a 4 chapéus de palha.",
        "Escalar os pares intermediários até um múltiplo comum de sandálias (6).",
        "Feira de trocas artesanais no sertão",
        (
            "Em uma feira solidária de escambo no interior, $2$ chapéus de palha equivalem exatamente a "
            "$3$ pares de sandálias de couro, e $2$ pares de sandálias de couro equivalem exatamente a $5$ redes "
            "infantis. Mantendo essas equivalências, $4$ chapéus de palha podem ser trocados por quantas redes infantis?"
        ),
        "Primeiro descubra quantos pares de sandálias valem $4$ chapéus ($6$ pares) e depois converta esses $6$ pares em redes.",
        (
            "Dobrando a primeira troca, $4$ chapéus equivalem a $6$ pares de sandálias. Como cada $2$ pares de "
            "sandálias valem $5$ redes, $6$ pares ($3$ grupos de $2$) equivalem a $3 \\times 5 = 15$ redes infantis.\n\n"
            "**Alternativa correta:** E."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'E'\nRESULT = int(4 * Fraction(3, 2) * Fraction(5, 2))",
        "15",
        [("A", "$10$"), ("B", "$12$"), ("C", "$18$"), ("D", "$20$"), ("E", "$15$")],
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
