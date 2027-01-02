"""Gera o lote obm_b10 (25 questões dissertativas da OBM + 2 SVGs formais)."""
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
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b10"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_patio_em_l() -> str:
    """Diagrama formal: pátio em formato de L (15 x 11 menos recorte 3 x 6) com diagonal interna até o canto reentrante."""
    svg = EditorialSvg(
        480,
        290,
        aria_label="Pátio poligonal em formato de L obtido de um retângulo 15 m por 11 m removendo um recorte de 3 m por 6 m no canto superior direito, com segmento diagonal da origem A até o vértice reentrante E",
        bg=T["bg"],
    )
    # Escala: 1 m = 20 px; origem A=(75, 245) -> x cresce à direita, y sobe
    ax, ay = 75.0, 245.0
    sc = 20.0

    def pt(mx: float, my: float) -> tuple[float, float]:
        return (ax + mx * sc, ay - my * sc)

    # Vértices do L: A(0,0), B(15,0), C(15,5), E(12,5), D(12,11), F(0,11)
    pA = pt(0, 0)
    pB = pt(15, 0)
    pC = pt(15, 5)
    pE = pt(12, 5)
    pD = pt(12, 11)
    pF = pt(0, 11)
    pG = pt(15, 11)  # canto recortado tracejado

    # Retângulo completo tracejado (canto recortado)
    svg.line(pD[0], pD[1], pG[0], pG[1], stroke=T["muted"], stroke_width=1.4, dash="5,4")
    svg.line(pC[0], pC[1], pG[0], pG[1], stroke=T["muted"], stroke_width=1.4, dash="5,4")

    # Polígono em L
    svg.polygon([pA, pB, pC, pE, pD, pF], fill=T["surface"], stroke=T["ink"], stroke_width=2.2)

    # Segmento diagonal AE e projeção vertical tracejada de E até H(12, 0)
    pH = pt(12, 0)
    svg.line(pE[0], pE[1], pH[0], pH[1], stroke=T["accent"], stroke_width=1.5, dash="4,4")
    svg.line(pA[0], pA[1], pE[0], pE[1], stroke=T["primary"], stroke_width=2.4)

    # Marca de ângulo reto em H
    s = 10.0
    svg.line(pH[0] - s, pH[1], pH[0] - s, pH[1] - s, stroke=T["accent"], stroke_width=1.3)
    svg.line(pH[0] - s, pH[1] - s, pH[0], pH[1] - s, stroke=T["accent"], stroke_width=1.3)

    # Pontos
    for p in [pA, pB, pC, pE, pD, pF, pH]:
        svg.circle(p[0], p[1], 3.5, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(pA[0] - 12, pA[1] + 6, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pB[0] + 10, pB[1] + 6, "B", size=14, weight=700, fill=T["ink"])
    svg.text(pC[0] + 10, pC[1] + 4, "C", size=14, weight=700, fill=T["ink"])
    svg.text(pE[0] - 10, pE[1] - 10, "E", size=14, weight=700, fill=T["primary"], anchor="end")
    svg.text(pD[0], pD[1] - 10, "D", size=14, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pF[0] - 12, pF[1] + 4, "F", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pH[0], pH[1] + 18, "H", size=12, weight=700, fill=T["accent"], anchor="middle")

    # Cotas
    svg.text(pA[0] - 18, (pA[1] + pF[1]) / 2 + 4, "11 m", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((pA[0] + pB[0]) / 2, pA[1] + 34, "AB = 15 m", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((pD[0] + pG[0]) / 2, pD[1] - 10, "3 m", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text(pG[0] + 12, (pG[1] + pC[1]) / 2 + 4, "6 m", size=12, weight=700, fill=T["muted"])
    svg.text(pC[0] + 12, (pC[1] + pB[1]) / 2 + 4, "5 m", size=12, weight=700, fill=T["ink"])
    svg.text((pA[0] + pE[0]) / 2 - 14, (pA[1] + pE[1]) / 2 - 8, "AE", size=13, weight=700, fill=T["primary"], anchor="end")

    fname = "obm-b10-07-patio-formato-l.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_trapezio_semicirculo() -> str:
    """Diagrama formal: trapézio ABCD inscrito em semicírculo de diâmetro AB = 20 e base superior CD = 12."""
    svg = EditorialSvg(
        480,
        260,
        aria_label="Semicircunferência de centro O e diâmetro AB = 20 cm com trapézio inscrito ABCD cuja base superior paralela mede CD = 12 cm",
        bg=T["bg"],
    )
    # O=(240, 210), raio R = 150 px (1 cm = 15 px)
    # A=(90, 210), B=(390, 210)
    # CD = 12 cm -> meia-corda = 6*15 = 90 px, altura h = 8*15 = 120 px
    # D=(150, 90), C=(330, 90)
    ox, oy, r = 240.0, 210.0, 150.0
    ax, ay = ox - r, oy
    bx, by = ox + r, oy
    dx, dy = ox - 90.0, oy - 120.0
    cx, cy = ox + 90.0, oy - 120.0
    mx, my = ox, dy
    hx, hy = cx, oy

    # Arco semicircular superior (A até B pelo topo)
    svg.path(
        f"M {ax:.1f} {ay:.1f} A {r:.1f} {r:.1f} 0 0 1 {bx:.1f} {by:.1f} Z",
        fill=T["surface"],
        stroke=T["ink"],
        stroke_width=2.0,
    )
    # Trapézio ABCD sombreado
    svg.polygon(
        [(ax, ay), (bx, by), (cx, cy), (dx, dy)],
        fill=T["primary_soft"],
        fill_opacity=0.8,
        stroke=T["primary"],
        stroke_width=2.2,
    )

    # Raio OC e altura CH (e OM)
    svg.line(ox, oy, cx, cy, stroke=T["ink"], stroke_width=1.6, dash="5,4")
    svg.line(ox, oy, mx, my, stroke=T["accent"], stroke_width=1.6, dash="4,4")
    svg.line(cx, cy, hx, hy, stroke=T["muted"], stroke_width=1.3, dash="4,4")

    # Marca de ângulo reto em M
    s = 10.0
    svg.line(mx + s, my, mx + s, my + s, stroke=T["accent"], stroke_width=1.3)
    svg.line(mx + s, my + s, mx, my + s, stroke=T["accent"], stroke_width=1.3)

    # Pontos
    for x, y in [(ax, ay), (bx, by), (cx, cy), (dx, dy), (ox, oy), (mx, my)]:
        svg.circle(x, y, 3.6, fill=T["ink"], stroke="none")

    # Rótulos
    svg.text(ax - 12, ay + 6, "A", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(bx + 12, by + 6, "B", size=14, weight=700, fill=T["ink"])
    svg.text(cx + 12, cy - 6, "C", size=14, weight=700, fill=T["primary"])
    svg.text(dx - 12, dy - 6, "D", size=14, weight=700, fill=T["primary"], anchor="end")
    svg.text(ox, oy + 20, "O", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text(mx, my - 12, "M", size=12, weight=700, fill=T["accent"], anchor="middle")

    # Cotas
    svg.text((dx + mx) / 2, dy - 10, "6", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text((mx + cx) / 2, cy - 10, "6", size=12, weight=700, fill=T["primary"], anchor="middle")
    svg.text(ox - 12, (oy + my) / 2 + 4, "h", size=13, weight=700, fill=T["accent"], anchor="end")
    svg.text((ox + cx) / 2 + 12, (oy + cy) / 2 + 8, "R = 10", size=12, weight=700, fill=T["ink"])
    svg.text(ox, oy + 40, "AB = 20 cm", size=13, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b10-20-trapezio-semicirculo.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_07 = build_svg_patio_em_l()
    fig_20 = build_svg_trapezio_semicirculo()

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
        phase = ref_id.split(":")[2]
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="obm",
                area="matematica",
                targetPhase=phase,
                targetLevel=level,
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

    # 01 — 2017 Universitário Q03 — combinatoria — dificil
    add_item(
        1,
        "obm:2017:Fase Única:Universitário:Q03",
        "combinatoria",
        "Universitário",
        "dificil",
        "numeros_catalan_triangulacoes_hexagono",
        "Contagem das triangulações de um hexágono convexo pelo número de Catalan C_4 e pela recorrência de Segner",
        "Avaliar C_4 = (1/5) C(8, 4) = 14 e conferir pela decomposição de Segner C_4 = C_0 C_3 + C_1 C_2 + C_2 C_1 + C_3 C_0.",
        "Triangulações de (n+2)-ágono convexo = C_n; para n = 4 (hexágono), C_4 = 70/5 = 14; Segner: 1·5 + 1·2 + 2·1 + 5·1 = 14.",
        "Hexágono convexo particionado em triângulos por diagonais que não se cruzam no interior.",
        "Valor de C_4 pela fórmula fechada e confirmação pela recorrência de Segner a partir de C_0..C_3.",
        "Conectar a fórmula fechada de Catalan à decomposição geométrica sobre uma aresta fixa do polígono.",
        "Números de Catalan e triangulações de um hexágono",
        (
            "O $n$-ésimo número de Catalan $C_n = \\dfrac{1}{n + 1}\\binom{2n}{n}$ conta o total de "
            "triangulações distintas de qualquer $(n + 2)$-ágono convexo por diagonais sem "
            "interseção interna (com $C_0 = 1$).\n\n"
            "a) Calcule $C_1, C_2, C_3$ e $C_4$ diretamente pela fórmula fechada, indicando quantas "
            "triangulações possui um hexágono convexo.\n"
            "b) Verifique o valor de $C_4$ usando a recorrência de Segner "
            "$C_4 = C_0 C_3 + C_1 C_2 + C_2 C_1 + C_3 C_0$, explicando seu significado geométrico "
            "ao fixar uma aresta do hexágono."
        ),
        "Fixando uma aresta $AB$ do hexágono, o triângulo que contém $AB$ pode escolher qualquer um dos $4$ demais vértices como terceiro vértice, dividindo o hexágono em dois polígonos menores independentes.",
        (
            "**a)** Pela fórmula fechada $C_n = \\dfrac{1}{n+1}\\binom{2n}{n}$:\n"
            "- $C_1 = \\dfrac{1}{2}\\binom{2}{1} = 1$ (triângulo);\n"
            "- $C_2 = \\dfrac{1}{3}\\binom{4}{2} = 2$ (quadrilátero);\n"
            "- $C_3 = \\dfrac{1}{4}\\binom{6}{3} = 5$ (pentágono);\n"
            "- $C_4 = \\dfrac{1}{5}\\binom{8}{4} = \\dfrac{70}{5} = 14$ (hexágono convexo).\n\n"
            "**b)** Pela recorrência de Segner:\n"
            "$$C_4 = C_0 C_3 + C_1 C_2 + C_2 C_1 + C_3 C_0 = 1(5) + 1(2) + 2(1) + 5(1) = 5 + 2 + 2 + 5 = 14.$$\n"
            "Geometricamente, fixada uma aresta $AB$, os $4$ vértices restantes podem completar o triângulo "
            "sobre $AB$ de $4$ modos, decompondo o restante do hexágono em pares de polígonos de lados "
            "$(2, 5)$, $(3, 4)$, $(4, 3)$ e $(5, 2)$.\n\n"
            "**Resposta:** a) $C_1 = 1, C_2 = 2, C_3 = 5, C_4 = 14$; b) Verificado ($14$)."
        ),
        "import math\nC = [math.comb(2*n, n) // (n + 1) for n in range(5)]\nsegner = sum(C[k] * C[3 - k] for k in range(4))\nassert segner == C[4]\nRESULT = (C[1:], segner)",
        "([1, 2, 5, 14], 14)",
    )

    # 02 — 2017 Universitário Q04 — teoria-dos-numeros — dificil
    add_item(
        2,
        "obm:2017:Fase Única:Universitário:Q04",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "lema_hensel_levantamento_mod25",
        "Levantamento de Hensel das raízes de x² + 1 ≡ 0 (mod 5) para o módulo 25",
        "Substituir x = 2 + 5t em x² + 1 ≡ 0 (mod 25) para achar t = 1 (x = 7) e obter a segunda raiz x = 18 por simetria.",
        "(2 + 5t)² + 1 = 5 + 20t + 25t² ≡ 5(1 + 4t) (mod 25) => 1 + 4t ≡ 0 (mod 5) => t = 1 => x = 7; simétrica: 25 - 7 = 18.",
        "Congruência polinomial x² + 1 ≡ 0 (mod 25) a partir da raiz inicial x_1 = 2 (mod 5).",
        "Todas as soluções de x² + 1 ≡ 0 em {0, 1, ..., 24} via levantamento de Hensel.",
        "Exigir derivação do passo linear de Hensel em vez de busca bruta de 0 a 24.",
        "Levantamento de Hensel para $x^2 + 1 \\equiv 0 \\pmod{25}$",
        (
            "Partindo da solução modular $x_1 = 2$ para $x^2 + 1 \\equiv 0 \\pmod 5$, aplica-se o "
            "levantamento de Hensel ao módulo $25$.\n\n"
            "a) Escrevendo $x = 2 + 5t$, encontre o único $t \\in \\{0, 1, 2, 3, 4\\}$ que satisfaz "
            "$x^2 + 1 \\equiv 0 \\pmod{25}$.\n"
            "b) Explorando a simetria $x \\leftrightarrow -x$, liste integralmente as soluções em $\\{0, 1, \\dots, 24\\}$."
        ),
        "Expanda $(2 + 5t)^2 + 1 = 5 + 20t + 25t^2$, descarte o termo $25t^2 \\equiv 0 \\pmod{25}$ e divida a congruência resultante por $5$.",
        (
            "**a)** Substituindo $x = 2 + 5t$ em $x^2 + 1 \\equiv 0 \\pmod{25}$:\n"
            "$$(2 + 5t)^2 + 1 = 5 + 20t + 25t^2 \\equiv 5 + 20t \\pmod{25}.$$\n"
            "Impondo $5 + 20t \\equiv 0 \\pmod{25}$ e dividindo por $5$:\n"
            "$$1 + 4t \\equiv 0 \\pmod 5 \\implies 4t \\equiv 4 \\pmod 5 \\implies t \\equiv 1 \\pmod 5.$$\n"
            "Logo $t = 1$, produzindo $x = 2 + 5(1) = 7$ (conferência: $7^2 + 1 = 50 = 2 \\cdot 25$).\n\n"
            "**b)** Como $x_1 = 3 \\equiv -2 \\pmod 5$ levanta para $-7 \\equiv 18 \\pmod{25}$ "
            "(e $18^2 + 1 = 325 = 13 \\cdot 25$), as soluções completas em $\\{0, \\dots, 24\\}$ são $7$ e $18$.\n\n"
            "**Resposta:** a) $t = 1$ ($x = 7$); b) $x \\in \\{7, 18\\}$."
        ),
        "sols = [x for x in range(25) if (x*x + 1) % 25 == 0]\nRESULT = sols",
        "[7, 18]",
    )

    # 03 — 2017 Universitário Q05 — algebra — dificil
    add_item(
        3,
        "obm:2017:Fase Única:Universitário:Q05",
        "algebra",
        "Universitário",
        "dificil",
        "integral_ciclica_exponencial_cosseno",
        "Avaliação exata de ∫_0^π e^x cos(x) dx por integração por partes cíclica dupla",
        "Aplicar integração por partes duas vezes para recuperar a integral original com sinal oposto e isolar I.",
        "I = [e^x sen x]_0^π - ∫ e^x sen x dx = -[ -e^x cos x ]_0^π - I => 2I = -e^π - 1 => I = -(e^π + 1)/2.",
        "Integral definida I = ∫_0^π e^x cos(x) dx.",
        "Primitiva de e^x cos(x) por partes cíclica e valor exato de I em termos de e^π.",
        "Evitar tabelas de primitivas derivando o fechamento cíclico de duas integrações por partes.",
        "Integração por partes cíclica de $e^x \\cos x$",
        (
            "Considere a integral definida $I = \\displaystyle\\int_{0}^{\\pi} e^x \\cos x\\,dx$.\n\n"
            "a) Aplicando integração por partes duas vezes consecutivas, determine uma primitiva "
            "$F(x)$ de $e^x \\cos x$ (confirmando por derivação que $F'(x) = e^x \\cos x$).\n"
            "b) Avalie $I$ exatamente em função da constante $e^\\pi$."
        ),
        "Escolha sempre $u = \\cos x$ (ou $\\operatorname{sen} x$) e $dv = e^x\\,dx$ nas duas integrações por partes para que a integral original reapareça com sinal negativo no lado direito.",
        (
            "**a)** Integrando $\\int e^x \\cos x\\,dx$ por partes com $u = \\cos x$ e $dv = e^x\\,dx$:\n"
            "$$J = \\int e^x \\cos x\\,dx = e^x \\cos x + \\int e^x \\operatorname{sen} x\\,dx.$$\n"
            "Aplicando partes novamente em $\\int e^x \\operatorname{sen} x\\,dx$ ($u = \\operatorname{sen} x$, $dv = e^x\\,dx$):\n"
            "$$J = e^x \\cos x + e^x \\operatorname{sen} x - \\int e^x \\cos x\\,dx = e^x(\\cos x + \\operatorname{sen} x) - J.$$\n"
            "Logo, $2J = e^x(\\cos x + \\operatorname{sen} x) \\implies F(x) = \\dfrac{e^x(\\cos x + \\operatorname{sen} x)}{2}$. "
            "Derivando: $F'(x) = \\frac{1}{2}e^x(\\cos x + \\operatorname{sen} x - \\operatorname{sen} x + \\cos x) = e^x \\cos x$.\n\n"
            "**b)** Aplicando os limites de $0$ a $\\pi$:\n"
            "$$I = F(\\pi) - F(0) = \\frac{e^\\pi(-1 + 0)}{2} - \\frac{e^0(1 + 0)}{2} = -\\frac{e^\\pi + 1}{2}.$$\n\n"
            "**Resposta:** a) $F(x) = \\dfrac{e^x(\\cos x + \\operatorname{sen} x)}{2}$; b) $I = -\\dfrac{e^\\pi + 1}{2}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nI = sp.integrate(sp.exp(x)*sp.cos(x), (x, 0, sp.pi))\nRESULT = sp.simplify(I + (sp.exp(sp.pi) + 1)/2) == 0",
        "True",
    )

    # 04 — 2017 Universitário Q06 — teoria-dos-numeros — dificil
    add_item(
        4,
        "obm:2017:Fase Única:Universitário:Q06",
        "teoria-dos-numeros",
        "Universitário",
        "dificil",
        "teorema_gauss_soma_totiente_24",
        "Verificação do Teorema de Gauss Σ_{d|n} φ(d) = n para n = 24 e interpretação por frações irredutíveis",
        "Calcular φ(d) para os 8 divisores positivos de 24 e conectar a soma à partição das frações k/24 (1 <= k <= 24).",
        "Divisores de 24: 1,2,3,4,6,8,12,24 => φ = 1,1,2,2,2,4,4,8 => soma = 24; cada fração k/24 reduzida tem denominador d | 24 e exatamente φ(d) numeradores coprimos.",
        "Função totiente de Euler φ e o inteiro n = 24.",
        "Tabela de φ(d) para todos os divisores positivos de 24, confirmação da soma 24 e justificativa via frações simplificadas k/24.",
        "Associar a identidade aritmética de Gauss à bijeção combinatória com frações em (0, 1].",
        "Identidade de Gauss $\\sum_{d \\mid 24} \\varphi(d) = 24$ e frações",
        (
            "O Teorema de Gauss estabelece $\\displaystyle\\sum_{d \\mid n} \\varphi(d) = n$ para qualquer "
            "inteiro estritamente positivo $n$, onde $\\varphi$ designa o indicador de Euler.\n\n"
            "a) Liste todos os oito divisores positivos de $24$, avalie $\\varphi(d)$ para cada um deles "
            "e confirme diretamente que a soma resulta em $24$.\n"
            "b) Explique a prova geral dessa identidade classificando as $24$ frações "
            "$\\dfrac{1}{24}, \\dfrac{2}{24}, \\dots, \\dfrac{24}{24}$ segundo seus denominadores após simplificação."
        ),
        "Ao simplificar cada fração $k/24$ até torná-la irredutível $a/d$, o novo denominador $d$ é um divisor de $24$, e para um $d$ fixo há exatamente $\\varphi(d)$ numeradores $a \\in \\{1, \\dots, d\\}$ coprimos com $d$.",
        (
            "**a)** Os divisores positivos de $24$ e seus respectivos valores de $\\varphi(d)$ são:\n"
            "$\\varphi(1) = 1$, $\\varphi(2) = 1$, $\\varphi(3) = 2$, $\\varphi(4) = 2$, "
            "$\\varphi(6) = 2$, $\\varphi(8) = 4$, $\\varphi(12) = 4$ e $\\varphi(24) = 8$.\n"
            "Somando: $1 + 1 + 2 + 2 + 2 + 4 + 4 + 8 = 24$.\n\n"
            "**b)** Considere as $24$ frações $\\dfrac{k}{24}$ ($1 \\le k \\le 24$). Escrevendo cada uma "
            "na forma irredutível $\\dfrac{a}{d}$ (com $1 \\le a \\le d$ e $\\operatorname{mdc}(a, d) = 1$), "
            "o denominador $d$ percorre os divisores positivos de $24$. Para cada divisor $d$ fixado, existem "
            "exatamente $\\varphi(d)$ frações irredutíveis com denominador $d$ em $(0, 1]$ — e todas "
            "surgem multiplicando numerador e denominador por $24/d$. Logo, o total de frações é "
            "$\\sum_{d \\mid 24} \\varphi(d) = 24$.\n\n"
            "**Resposta:** a) $1+1+2+2+2+4+4+8 = 24$; b) Justificado por partição de frações irredutíveis."
        ),
        "import sympy as sp\nvals = [int(sp.totient(d)) for d in sp.divisors(24)]\nRESULT = (vals, sum(vals))",
        "([1, 1, 2, 2, 2, 4, 4, 8], 24)",
    )

    # 05 — 2007 3ª Fase Geral Q01 — Nível 2 — combinatoria — medio
    add_item(
        5,
        "obm:2007:3ª Fase:Geral:Q01",
        "combinatoria",
        "Nível 2",
        "medio",
        "casas_pombos_pares_soma_11",
        "Partição de {1,...,10} em 5 pares de soma 11 e garantia de par somando 11 em seleções de 6 elementos",
        "Agrupar {1,10}, {2,9}, {3,8}, {4,7}, {5,6} como 5 casas e aplicar o Princípio das Casas dos Pombos a 6 escolhas.",
        "5 pares disjuntos de soma 11 => entre 6 elementos distintos de {1..10}, pelo menos dois caem no mesmo par => soma = 11. Com 5 elementos, {1,2,3,4,5} evita soma 11.",
        "Conjunto {1, 2, ..., 10} e subconjuntos de tamanho 6.",
        "Prova de que toda seleção de 6 elementos contém dois números com soma 11, e contraexemplo para 5 elementos.",
        "Exigir particionamento explícito em pares complementares.",
        "Pares complementares de soma 11 em seleções",
        (
            "Sobre os dez primeiros naturais positivos $\\{1, 2, \\dots, 10\\}$, realiza-se uma seleção "
            "arbitrária de $6$ números distintos.\n\n"
            "a) Demonstre que dois números dessa seleção obrigatoriamente totalizam $11$.\n"
            "b) Exiba uma escolha explícita de $5$ números nesse intervalo sem nenhum par de soma $11$."
        ),
        "Agrupe os elementos de $M$ em cinco pares disjuntos cuja soma vale $11$: $\\{1, 10\\}, \\{2, 9\\}, \\dots, \\{5, 6\\}$.",
        (
            "**a)** Particione $M$ em $5$ pares disjuntos cuja soma é $11$:\n"
            "$$\\{1, 10\\}, \\quad \\{2, 9\\}, \\quad \\{3, 8\\}, \\quad \\{4, 7\\}, \\quad \\{5, 6\\}.$$\n"
            "Ao selecionar $6$ elementos distintos de $M$ (*pombos*) pertencentes a esses $5$ pares (*casas*), "
            "o Princípio das Casas dos Pombos garante que ao menos $2$ elementos escolhidos pertencem "
            "ao mesmo par; logo, a soma desses dois elementos é $11$.\n\n"
            "**b)** Escolhendo apenas um elemento de cada par — por exemplo, $S = \\{1, 2, 3, 4, 5\\}$ —, "
            "a maior soma entre dois elementos distintos é $4 + 5 = 9 < 11$, logo nenhum par soma $11$.\n\n"
            "**Resposta:** a) Demonstrado; b) Por exemplo, $\\{1, 2, 3, 4, 5\\}$."
        ),
        "S = [1, 2, 3, 4, 5]\nno11 = all(a + b != 11 for i, a in enumerate(S) for b in S[i+1:])\nRESULT = (len(S), no11)",
        "(5, True)",
    )

    # 06 — 2007 3ª Fase Geral Q02 — Nível 3 — geometria — medio
    add_item(
        6,
        "obm:2007:3ª Fase:Geral:Q02",
        "geometria",
        "Nível 3",
        "medio",
        "distancia_ponto_reta_circunferencia_tangente",
        "Distância do ponto P(4, 3) à reta 3x - 4y + 10 = 0 e equação da circunferência tangente centrada em P",
        "Aplicar d(P, r) = |ax_0 + by_0 + c|/sqrt(a² + b²) e usar esse raio na equação reduzida da circunferência.",
        "d = |3(4) - 4(3) + 10| / sqrt(9 + 16) = 10/5 = 2; equação da circunferência tangente: (x - 4)² + (y - 3)² = 4.",
        "Ponto P(4, 3) e reta r: 3x - 4y + 10 = 0 no plano cartesiano.",
        "Distância d(P, r), equação reduzida da circunferência centrada em P tangente a r, e coordenadas do ponto de tangência.",
        "Combinar distância ponto-reta com vetor normal (3, -4) para localizar o pé da perpendicular.",
        "Distância ponto-reta e circunferência tangente",
        (
            "No plano cartesiano, considere o ponto $P(4, 3)$ e a reta $r$ de equação $3x - 4y + 10 = 0$.\n\n"
            "a) Calcule a distância perpendicular $d$ do ponto $P$ à reta $r$ e escreva a equação reduzida "
            "da circunferência centrada em $P$ que tangencia $r$.\n"
            "b) Determine as coordenadas do ponto de tangência $T$ sobre a reta $r$."
        ),
        "Use $d = \\dfrac{|3x_0 - 4y_0 + 10|}{\\sqrt{3^2 + (-4)^2}}$; em (b), o ponto $T$ está na reta perpendicular a $r$ que passa por $P$, com vetor diretor normal $(3, -4)$.",
        (
            "**a)** Pela fórmula da distância de ponto a reta:\n"
            "$$d = \\frac{|3(4) - 4(3) + 10|}{\\sqrt{3^2 + (-4)^2}} = \\frac{|12 - 12 + 10|}{5} = \\frac{10}{5} = 2.$$\n"
            "Logo, a circunferência centrada em $P(4, 3)$ e tangente a $r$ tem raio $R = 2$ e equação:\n"
            "$$(x - 4)^2 + (y - 3)^2 = 4.$$\n\n"
            "**b)** A reta perpendicular a $r$ por $P$ tem equação paramétrica $(x, y) = (4 + 3t,\\; 3 - 4t)$. "
            "Substituindo em $3x - 4y + 10 = 0$:\n"
            "$$3(4 + 3t) - 4(3 - 4t) + 10 = 0 \\implies 25t + 10 = 0 \\implies t = -\\frac{2}{5}.$$\n"
            "Logo, $T = \\left(4 - \\dfrac{6}{5},\\; 3 + \\dfrac{8}{5}\\right) = \\left(\\dfrac{14}{5},\\; \\dfrac{23}{5}\\right)$.\n\n"
            "**Resposta:** a) $d = 2$ e $(x - 4)^2 + (y - 3)^2 = 4$; b) $T\\!\\left(\\dfrac{14}{5},\\; \\dfrac{23}{5}\\right)$."
        ),
        "from fractions import Fraction\nd = abs(3*4 - 4*3 + 10) // 5\nt = Fraction(-10, 25)\nT = (4 + 3*t, 3 - 4*t)\nassert 3*T[0] - 4*T[1] + 10 == 0 and (T[0]-4)**2 + (T[1]-3)**2 == d**2\nRESULT = (d, T)",
        "(2, (Fraction(14, 5), Fraction(23, 5)))",
    )

    # 07 — 2007 3ª Fase Geral Q03 — Nível 1 — geometria — dificil (SVG)
    add_item(
        7,
        "obm:2007:3ª Fase:Geral:Q03",
        "geometria",
        "Nível 1",
        "dificil",
        "patio_poligonal_em_l_perimetro_diagonal",
        "Perímetro, área e diagonal interna de um pátio em formato de L (15 m × 11 m sem recorte 3 m × 6 m)",
        "Usar projeção de degraus para o perímetro, subtração de retângulos para área e Pitágoras 5-12-13 para a diagonal AE.",
        "Perímetro = 2(15 + 11) = 52 m; Área = 15·11 - 3·6 = 147 m²; E = (12, 5) => AE = sqrt(12² + 5²) = 13 m.",
        "Polígono ortogonal em L de dimensões externas 15 m × 11 m com recorte retangular de 3 m × 6 m no canto superior direito.",
        "Perímetro, área do pátio e distância em linha reta AE do canto inferior esquerdo A ao vértice reentrante E.",
        "Combinar invariância do perímetro em recorte retangular com terna pitagórica 5-12-13.",
        "Perímetro, área e diagonal em pátio em formato de L",
        (
            "O desenho representa a planta de um pátio poligonal $ABCEDF$ obtido a partir de um retângulo "
            "de $15\\,\\text{m}$ por $11\\,\\text{m}$ após a retirada de um recorte retangular de $3\\,\\text{m}$ "
            "por $6\\,\\text{m}$ no canto superior direito.\n\n"
            "a) Obtenha o contorno externo (perímetro) e a superfície coberta por esse pátio em L.\n"
            "b) Estendendo uma trena esticada em linha reta do canto $A$ até o vértice reentrante $E$, "
            "determine o comprimento exato do segmento $AE$."
        ),
        "Em (a), projete os dois lados do recorte para fora e observe que o perímetro coincide com o do retângulo $15 \\times 11$. Em (b), forme o triângulo retângulo $AHE$ com catetos $AH = 15 - 3 = 12$ e $EH = 11 - 6 = 5$.",
        (
            "**a)** As dimensões dos seis lados do pátio são $AB = 15$, $BC = 11 - 6 = 5$, $CE = 3$, "
            "$ED = 6$, $DF = 15 - 3 = 12$ e $FA = 11$ (em metros). Logo:\n"
            "- **Perímetro:** $15 + 5 + 3 + 6 + 12 + 11 = 52\\,\\text{m}$ (igual a $2(15 + 11)$);\n"
            "- **Área:** $15 \\times 11 - 3 \\times 6 = 165 - 18 = 147\\,\\text{m}^2$.\n\n"
            "**b)** Baixando a perpendicular $EH$ sobre $AB$, obtemos o triângulo retângulo $AHE$ de "
            "catetos $AH = 15 - 3 = 12\\,\\text{m}$ e $EH = BC = 5\\,\\text{m}$. Pelo Teorema de Pitágoras:\n"
            "$$AE = \\sqrt{12^2 + 5^2} = \\sqrt{144 + 25} = \\sqrt{169} = 13\\,\\text{m}.$$\n\n"
            "**Resposta:** a) Perímetro $52\\,\\text{m}$ e área $147\\,\\text{m}^2$; b) $AE = 13\\,\\text{m}$."
        ),
        "import math\nperim = 15 + 5 + 3 + 6 + 12 + 11\narea = 15*11 - 3*6\nae = math.isqrt(12**2 + 5**2)\nRESULT = (perim, area, ae)",
        "(52, 147, 13)",
        figure=QuestionFigure(
            url=fig_07,
            alt="Pátio poligonal em L (15 m por 11 m com recorte 3 m por 6 m) e diagonal AE",
            caption="Planta do pátio em L com recorte 3 m × 6 m e segmento interno AE.",
        ),
        figure_archetype="poligono_ortogonal_l_pitagoras",
    )

    # 08 — 2007 3ª Fase Geral Q04 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        8,
        "obm:2007:3ª Fase:Geral:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "palindromos_quatro_digitos_divisibilidade_33",
        "Divisibilidade universal por 11 de palíndromos de 4 dígitos e contagem dos múltiplos de 33",
        "Expandir abba = 11(91a + 10b) e impor 3 | (a + b) para contar múltiplos de 33.",
        "abba = 1001a + 110b = 11(91a + 10b) => sempre múltiplo de 11; múltiplo de 33 <=> 3 | (2a + 2b) <=> 3 | (a + b). Contagem: 30 palíndromos múltiplos de 33 dentre os 90.",
        "Números palíndromos de quatro dígitos abba (1 <= a <= 9, 0 <= b <= 9).",
        "Prova de que todo palíndromo de quatro dígitos é múltiplo de 11 e contagem dos múltiplos de 33.",
        "Combinar expansão decimal algébrica com contagem modular de resíduos módulo 3.",
        "Palíndromos de quatro dígitos e múltiplos de 33",
        (
            "Um número natural de quatro algarismos diz-se *capicua* (ou palíndromo) quando sua leitura "
            "é idêntica nos dois sentidos, possuindo a estrutura decimal $\\overline{abba}$ "
            "($1 \\le a \\le 9$ e $0 \\le b \\le 9$).\n\n"
            "a) Expandindo $\\overline{abba}$ em base $10$, prove que todo palíndromo de quatro algarismos "
            "é divisível por $11$.\n"
            "b) Dentre os $90$ palíndromos de quatro algarismos, quantos são divisíveis por $33$?"
        ),
        "Escreva $\\overline{abba} = 1001a + 110b$ e coloque $11$ em evidência; para ser múltiplo de $33 = 3 \\cdot 11$, basta que a soma dos dígitos $2a + 2b$ seja múltipla de $3$.",
        (
            "**a)** Na base decimal:\n"
            "$$\\overline{abba} = 1000a + 100b + 10b + a = 1001a + 110b = 11(91a + 10b).$$\n"
            "Como $91a + 10b$ é inteiro, $11$ divide todo palíndromo de quatro algarismos.\n\n"
            "**b)** Como $\\operatorname{mdc}(3, 11) = 1$ e $11 \\mid \\overline{abba}$ sempre, temos "
            "$33 \\mid \\overline{abba} \\iff 3 \\mid (2a + 2b) \\iff 3 \\mid (a + b)$. "
            "Separando pelos restos de $a \\in \\{1, \\dots, 9\\}$ módulo $3$:\n"
            "- $a \\in \\{3, 6, 9\\}$ ($3$ opções): $b \\in \\{0, 3, 6, 9\\}$ ($4$ opções) $\\implies 3 \\times 4 = 12$;\n"
            "- $a \\in \\{1, 4, 7\\}$ ($3$ opções): $b \\in \\{2, 5, 8\\}$ ($3$ opções) $\\implies 3 \\times 3 = 9$;\n"
            "- $a \\in \\{2, 5, 8\\}$ ($3$ opções): $b \\in \\{1, 4, 7\\}$ ($3$ opções) $\\implies 3 \\times 3 = 9$.\n"
            "Total: $12 + 9 + 9 = 30$ palíndromos múltiplos de $33$.\n\n"
            "**Resposta:** a) Demonstrado; b) $30$ palíndromos."
        ),
        "pals = [int(f'{a}{b}{b}{a}') for a in range(1, 10) for b in range(10)]\nRESULT = (all(p % 11 == 0 for p in pals), sum(1 for p in pals if p % 33 == 0))",
        "(True, 30)",
    )

    # 09 — 2007 3ª Fase Geral Q05 — Nível 3 — geometria — dificil
    add_item(
        9,
        "obm:2007:3ª Fase:Geral:Q05",
        "geometria",
        "Nível 3",
        "dificil",
        "elipse_focos_excentricidade_corda_focal",
        "Parâmetros geométricos, focos, excentricidade e corda focal perpendicular (latus rectum) da elipse x²/25 + y²/9 = 1",
        "Extrair a = 5, b = 3, calcular c = sqrt(a² - b²) = 4, e = 4/5 e comprimento da corda focal 2b²/a = 18/5.",
        "a = 5, b = 3 => c = 4 => focos (±4, 0), e = 4/5; em x = 4, y² = 9(1 - 16/25) = 81/25 => y = ±9/5 => corda focal = 18/5 = 3,6.",
        "Elipse de equação reduzida x²/25 + y²/9 = 1 no plano cartesiano.",
        "Coordenadas dos focos, excentricidade e comprimento da corda vertical que passa pelo foco direito.",
        "Conectar a relação fundamental a² = b² + c² ao cálculo direto do latus rectum.",
        "Focos, excentricidade e corda focal de uma elipse",
        (
            "Considere a curva elíptica $\\mathcal{E}$ dada pela equação canônica:\n"
            "$$\\frac{x^2}{25} + \\frac{y^2}{9} = 1.$$\n\n"
            "a) Determine os semieixos $a$ e $b$, as coordenadas dos dois focos $F_1$ e $F_2$, e a "
            "excentricidade $e = \\dfrac{c}{a}$ dessa elipse.\n"
            "b) Uma reta vertical passa pelo foco direito $F_2$ e corta $\\mathcal{E}$ nos pontos $P$ e $Q$. "
            "Calcule o comprimento exato da corda focal $PQ$."
        ),
        "Identifique $a^2 = 25$ e $b^2 = 9$, use $c^2 = a^2 - b^2$ para localizar os focos $(\\pm c, 0)$, e substitua $x = c$ na equação da elipse para encontrar as ordenadas de $P$ e $Q$.",
        (
            "**a)** Da equação reduzida, $a^2 = 25 \\implies a = 5$ (eixo maior sobre $Ox$) e $b^2 = 9 \\implies b = 3$. "
            "A semidistância focal vale:\n"
            "$$c = \\sqrt{a^2 - b^2} = \\sqrt{25 - 9} = \\sqrt{16} = 4.$$\n"
            "Logo, os focos são $F_1(-4, 0)$ e $F_2(4, 0)$, e a excentricidade é $e = \\dfrac{c}{a} = \\dfrac{4}{5} = 0{,}8$.\n\n"
            "**b)** Substituindo $x = 4$ na equação da elipse:\n"
            "$$\\frac{16}{25} + \\frac{y^2}{9} = 1 \\implies \\frac{y^2}{9} = \\frac{9}{25} \\implies y = \\pm\\frac{9}{5}.$$\n"
            "Portanto, $P\\!\\left(4, \\frac{9}{5}\\right)$ e $Q\\!\\left(4, -\\frac{9}{5}\\right)$, "
            "dando comprimento $PQ = \\dfrac{9}{5} - \\left(-\\dfrac{9}{5}\\right) = \\dfrac{18}{5} = 3{,}6$.\n\n"
            "**Resposta:** a) $a = 5, b = 3$, focos $(\\pm 4, 0)$, $e = \\dfrac{4}{5}$; b) $PQ = \\dfrac{18}{5}$."
        ),
        "from fractions import Fraction\nimport math\na, b = 5, 3\nc = math.isqrt(a*a - b*b)\ne = Fraction(c, a)\npq = Fraction(2 * b * b, a)\nRESULT = (c, e, pq)",
        "(4, Fraction(4, 5), Fraction(18, 5))",
    )

    # 10 — 2007 3ª Fase Geral Q06 — Nível 1 — geometria — dificil
    add_item(
        10,
        "obm:2007:3ª Fase:Geral:Q06",
        "geometria",
        "Nível 1",
        "dificil",
        "paralelepipedo_diagonal_espacial_superficie",
        "Diagonal espacial e superfície total de uma caixa paralelepipédica de dimensões 3 cm, 4 cm e 12 cm",
        "Aplicar Pitágoras em duas etapas (base 3-4-5 e espaço 5-12-13) e somar as áreas das seis faces.",
        "Diagonal da base = 5 cm; diagonal espacial = sqrt(5² + 12²) = 13 cm; superfície total = 2(12 + 36 + 48) = 192 cm².",
        "Paralelepípedo reto-retângulo com arestas 3 cm, 4 cm e 12 cm.",
        "Maior comprimento de haste rígida que cabe na caixa (diagonal espacial) e superfície externa total.",
        "Conectar duas ternas pitagóricas encadeadas (3-4-5 e 5-12-13) no espaço tridimensional.",
        "Diagonal espacial e superfície de um paralelepípedo 3-4-12",
        (
            "Uma embalagem sólida retangular mede $3\\,\\text{cm} \\times 4\\,\\text{cm} \\times 12\\,\\text{cm}$.\n\n"
            "a) Calcule primeiro a diagonal da face menor ($3 \\times 4$) e, em seguida, a diagonal interna "
            "máxima que liga dois vértices opostos da embalagem.\n"
            "b) Determine a superfície externa total das seis faces retangulares."
        ),
        "A diagonal da face $3 \\times 4$ mede $\\sqrt{3^2 + 4^2} = 5\\,\\text{cm}$; ela forma um triângulo retângulo com a aresta vertical de $12\\,\\text{cm}$ cuja hipotenusa é a diagonal espacial.",
        (
            "**a)** Na face de dimensões $3\\,\\text{cm} \\times 4\\,\\text{cm}$, a diagonal da base mede:\n"
            "$$d_b = \\sqrt{3^2 + 4^2} = \\sqrt{25} = 5\\,\\text{cm}.$$\n"
            "Como a aresta de $12\\,\\text{cm}$ é perpendicular ao plano da base, a diagonal espacial $D$ satisfaz:\n"
            "$$D = \\sqrt{d_b^2 + 12^2} = \\sqrt{5^2 + 12^2} = \\sqrt{169} = 13\\,\\text{cm}.$$\n\n"
            "**b)** Somando os três pares de faces congruentes:\n"
            "$$S = 2(3 \\cdot 4 + 3 \\cdot 12 + 4 \\cdot 12) = 2(12 + 36 + 48) = 2 \\cdot 96 = 192\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $13\\,\\text{cm}$; b) $192\\,\\text{cm}^2$."
        ),
        "import math\nD = math.isqrt(3**2 + 4**2 + 12**2)\nS = 2*(3*4 + 3*12 + 4*12)\nRESULT = (D, S)",
        "(13, 192)",
    )

    # 11 — 2006 3ª Fase Nível 1 Q01 — Nível 1 — teoria-dos-numeros — medio
    add_item(
        11,
        "obm:2006:3ª Fase:Nível 1:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "numeros_triangulares_soma_quadrado_perfeito",
        "Identidade T_n + T_{n-1} = n² para números triangulares consecutivos e avaliação em n = 20",
        "Somar algebricamente n(n+1)/2 + (n-1)n/2 e verificar geometricamente como dois triângulos formam um quadrado.",
        "T_n + T_{n-1} = [n(n+1) + n(n-1)]/2 = 2n²/2 = n²; para n = 20: T_20 = 210, T_19 = 190 => soma = 400 = 20² e diferença = 20.",
        "Sequência de números triangulares T_n = 1 + 2 + ... + n = n(n + 1)/2.",
        "Demonstração algébrica de T_n + T_{n-1} = n² e valores de T_20 + T_19 e T_20 - T_19.",
        "Mostrar a equivalência entre soma de triangulares consecutivos e quadrados perfeitos.",
        "Soma de números triangulares consecutivos",
        (
            "Define-se o $n$-ésimo *número triangular* por $T_n = 1 + 2 + \\dots + n = \\dfrac{n(n + 1)}{2}$ "
            "(assim $T_1 = 1, T_2 = 3, T_3 = 6, T_4 = 10, \\dots$).\n\n"
            "a) Prove algebricamente que somar dois termos triangulares adjacentes produz sempre "
            "um quadrado perfeito: $T_{n-1} + T_n = n^2$ para todo $n \\ge 2$.\n"
            "b) Calcule os valores de $T_{20} + T_{19}$ e $T_{20} - T_{19}$ sem somar os termos um a um."
        ),
        "Escreva $T_{n-1} = \\dfrac{(n-1)n}{2}$ e $T_n = \\dfrac{n(n+1)}{2}$, coloque $\\dfrac{n}{2}$ em evidência e simplifique.",
        (
            "**a)** Para todo $n \\ge 2$:\n"
            "$$T_{n-1} + T_n = \\frac{(n - 1)n}{2} + \\frac{n(n + 1)}{2} = \\frac{n\\bigl((n - 1) + (n + 1)\\bigr)}{2} = \\frac{n(2n)}{2} = n^2.$$\n\n"
            "**b)** Aplicando o item (a) para $n = 20$, temos $T_{20} + T_{19} = 20^2 = 400$. "
            "Já pela definição $T_{20} = (1 + 2 + \\dots + 19) + 20 = T_{19} + 20$, segue imediatamente "
            "$T_{20} - T_{19} = 20$.\n\n"
            "**Resposta:** a) Demonstrado; b) $T_{20} + T_{19} = 400$ e $T_{20} - T_{19} = 20$."
        ),
        "T = lambda n: n*(n+1)//2\nRESULT = (T(20) + T(19), T(20) - T(19))",
        "(400, 20)",
    )

    # 12 — 2006 3ª Fase Nível 1 Q02 — Nível 1 — teoria-dos-numeros — medio
    add_item(
        12,
        "obm:2006:3ª Fase:Nível 1:Q02",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "criterio_divisibilidade_45_quatro_digitos",
        "Determinação de todos os números de quatro dígitos da forma 3a5b divisíveis por 45",
        "Combinar os critérios coprimos de divisibilidade por 5 (b ∈ {0, 5}) e por 9 (9 | 8 + a + b).",
        "45 = 5·9 com mdc(5,9) = 1 => b ∈ {0, 5}; se b=0 => 8+a mult 9 => a=1 (3150); se b=5 => 13+a mult 9 => a=5 (3555).",
        "Número decimal de quatro algarismos 3a5b com dígitos desconhecidos a, b ∈ {0,...,9}.",
        "Todos os valores possíveis de 3a5b que são múltiplos de 45 e soma deles.",
        "Decompor 45 = 5 × 9 em fatores coprimos para separar os critérios.",
        "Múltiplos de 45 da forma $\\overline{3a5b}$",
        (
            "Uma etiqueta numérica de quatro casas decimais possui o formato $\\overline{3a5b}$, em que "
            "$a$ e $b$ designam algarismos decimais de $0$ até $9$.\n\n"
            "a) Fatorando $45 = 5 \\times 9$ (coprimos), identifique todas as etiquetas $\\overline{3a5b}$ "
            "divisíveis por $45$.\n"
            "b) Some os valores válidos encontrados no item anterior."
        ),
        "Para ser múltiplo de $5$, o dígito das unidades $b$ só pode ser $0$ ou $5$; em cada caso, escolha $a$ de modo que $3 + a + 5 + b$ seja múltiplo de $9$.",
        (
            "**a)** Como $45 = 5 \\times 9$ e $\\operatorname{mdc}(5, 9) = 1$, o número deve ser simultaneamente "
            "divisível por $5$ e por $9$.\n"
            "- Divisibilidade por $5 \\implies b \\in \\{0, 5\\}$.\n"
            "- Divisibilidade por $9 \\implies 9 \\mid (3 + a + 5 + b) = 8 + a + b$.\n\n"
            "Testando os dois casos:\n"
            "- Se $b = 0$: $8 + a$ múltiplo de $9$ ($0 \\le a \\le 9$) $\\implies a = 1 \\implies 3150$.\n"
            "- Se $b = 5$: $13 + a$ múltiplo de $9$ ($0 \\le a \\le 9$) $\\implies a = 5 \\implies 3555$.\n\n"
            "**b)** A soma dos dois números é $3150 + 3555 = 6705$.\n\n"
            "**Resposta:** a) $3150$ e $3555$; b) $6705$."
        ),
        "sols = [int(f'3{a}5{b}') for a in range(10) for b in range(10) if int(f'3{a}5{b}') % 45 == 0]\nRESULT = (sols, sum(sols))",
        "([3150, 3555], 6705)",
    )

    # 13 — 2006 3ª Fase Nível 1 Q03 — Nível 1 — geometria — dificil
    add_item(
        13,
        "obm:2006:3ª Fase:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "dificil",
        "triangulo_inscrito_vertices_alternados_hexagono",
        "Razão 1/2 entre o triângulo equilátero formado por três vértices alternados de um hexágono regular e o hexágono",
        "Decompor o hexágono em 6 triângulos equiláteros ou dobrar os 3 triângulos periféricos para dentro.",
        "Hexágono de lado 8 tem área 6·(64√3/4) = 96√3 cm²; cada um dos 3 triângulos externos tem mesma área que 1 dos 6 equiláteros centrais (16√3) => ΔACE tem área 48√3 = metade do hexágono.",
        "Hexágono regular ABCDEF de lado 8 cm e triângulo interno ACE formado por vértices alternados.",
        "Justificativa geométrica de que [ACE] = (1/2)[ABCDEF] e cálculo exato das duas áreas em função de √3.",
        "Mostrar por dobramento/simetria que os três triângulos periféricos cobrem exatamente ΔACE.",
        "Triângulo de vértices alternados em hexágono regular",
        (
            "Em um hexágono regular $ABCDEF$ cujas arestas medem $8\\,\\text{cm}$, traçam-se as diagonais "
            "$AC$, $CE$ e $EA$, formando o triângulo equilátero interno $ACE$.\n\n"
            "a) Mostre geometricamente (por simetria ou decomposição) que a superfície de $\\triangle ACE$ "
            "corresponde exatamente a $50\\%$ da superfície do hexágono $ABCDEF$.\n"
            "b) Calcule os valores exatos das áreas do hexágono $ABCDEF$ e do triângulo $ACE$."
        ),
        "Ligue o centro $O$ do hexágono aos seis vértices: cada losango como $OABC$ é dividido ao meio pela diagonal $AC$, logo $[ABC] = [AOC]$.",
        (
            "**a)** Ligando o centro $O$ do hexágono aos vértices $A, B, C, D, E, F$, o hexágono fica "
            "decomposto em três losangos congruentes: $OABC$, $OCDE$ e $OEFA$. "
            "Em cada losango, a diagonal menor ($AC$, $CE$ e $EA$) reparte o losango em dois triângulos "
            "congruentes — um externo ($\\triangle ABC, \\triangle CDE, \\triangle EFA$) e um interno "
            "($\\triangle AOC, \\triangle COE, \\triangle EOA$). Somando os três internos, obtemos "
            "$[ACE] = \\dfrac{1}{2}[ABCDEF]$.\n\n"
            "**b)** O hexágono equivale a $6$ triângulos equiláteros de lado $8\\,\\text{cm}$:\n"
            "$$[ABCDEF] = 6 \\cdot \\frac{8^2\\sqrt{3}}{4} = 6 \\cdot 16\\sqrt{3} = 96\\sqrt{3}\\,\\text{cm}^2.$$\n"
            "Logo, $[ACE] = \\dfrac{1}{2}(96\\sqrt{3}) = 48\\sqrt{3}\\,\\text{cm}^2$.\n\n"
            "**Resposta:** a) Demonstrado; b) $[ABCDEF] = 96\\sqrt{3}\\,\\text{cm}^2$ e $[ACE] = 48\\sqrt{3}\\,\\text{cm}^2$."
        ),
        "import sympy as sp\na_hex = 6 * (8**2 * sp.sqrt(3) / 4)\na_tri = a_hex / 2\nRESULT = (str(a_hex), str(a_tri))",
        "('96*sqrt(3)', '48*sqrt(3)')",
    )

    # 14 — 2006 3ª Fase Nível 1 Q04 — Nível 1 — geometria — dificil
    add_item(
        14,
        "obm:2006:3ª Fase:Nível 1:Q04",
        "geometria",
        "Nível 1",
        "dificil",
        "angulos_pentagrama_estrela_cinco_pontas",
        "Determinação dos ângulos das cinco pontas de um pentagrama regular formado pelo prolongamento de um pentágono regular",
        "Calcular ângulo interno (108°) e externo (72°) do pentágono regular e deduzir o vértice isósceles 180° - 144° = 36°.",
        "Pentágono regular: ângulo interno = 108°, externo = 72°; cada ponta é triângulo isósceles com base 72° e 72° => ponta = 36°; soma das 5 pontas = 5·36° = 180°.",
        "Estrela de cinco pontas (pentagrama regular) obtida prolongando os lados de um pentágono regular.",
        "Abertura de cada ângulo interno do pentágono, abertura de cada uma das cinco pontas e soma total das cinco pontas.",
        "Relacionar ângulos externos do pentágono aos ângulos da base de cada triângulo isósceles periférico.",
        "Ângulos das pontas de uma estrela pentagonal regular",
        (
            "Prolongando os cinco lados de um pentágono regular até que se cruzem dois a dois, obtém-se "
            "uma estrela regular de cinco pontas (pentagrama).\n\n"
            "a) Calcule a abertura de cada ângulo interno e de cada ângulo externo do pentágono regular central.\n"
            "b) Analisando os triângulos isósceles formados nas pontas, determine a abertura de cada ponta "
            "estrelada e o total obtido somando as cinco pontas."
        ),
        "Os dois ângulos da base de cada ponta coincidem com os ângulos externos do pentágono regular ($360^\\circ / 5 = 72^\\circ$).",
        (
            "**a)** Em um pentágono regular, cada ângulo externo mede $\\dfrac{360^\\circ}{5} = 72^\\circ$, "
            "e cada ângulo interno suplementar mede $180^\\circ - 72^\\circ = 108^\\circ$.\n\n"
            "**b)** Cada ponta da estrela é um triângulo apoiado em um lado do pentágono, cujos dois "
            "ângulos adjacentes à base são exatamente ângulos externos do pentágono ($72^\\circ$ cada). "
            "Logo, o ângulo agudo no vértice de cada ponta vale:\n"
            "$$180^\\circ - (72^\\circ + 72^\\circ) = 36^\\circ.$$\n"
            "Somando as cinco pontas congruentes: $5 \\times 36^\\circ = 180^\\circ$.\n\n"
            "**Resposta:** a) Interno $108^\\circ$ e externo $72^\\circ$; b) Cada ponta $36^\\circ$, soma $180^\\circ$."
        ),
        "ext = 360 // 5\nintr = 180 - ext\ntip = 180 - 2*ext\nRESULT = (intr, ext, tip, 5*tip)",
        "(108, 72, 36, 180)",
    )

    # 15 — 2006 3ª Fase Nível 1 Q05 — Nível 1 — geometria — dificil
    add_item(
        15,
        "obm:2006:3ª Fase:Nível 1:Q05",
        "geometria",
        "Nível 1",
        "dificil",
        "moldura_retangular_largura_uniforme",
        "Dimensões externas, área da borda e acréscimo percentual em uma moldura de 2 cm ao redor de uma tela 16 cm × 10 cm",
        "Somar 2 vezes a largura da moldura a cada dimensão (20 × 14) e comparar a área da borda com a tela interna.",
        "Dimensões externas = (16+4) × (10+4) = 20 × 14 = 280 cm²; tela = 160 cm²; moldura = 120 cm²; aumento percentual = 120/160 = 75%.",
        "Tela retangular 16 cm × 10 cm contornada por moldura de largura constante 2 cm nos quatro lados.",
        "Dimensões externas do conjunto, área exclusiva da moldura e percentual de acréscimo de área em relação à tela.",
        "Evitar o erro clássico de somar a largura da moldura apenas uma vez por dimensão.",
        "Área e acréscimo percentual de uma moldura retangular",
        (
            "Uma gravura retangular de $16\\,\\text{cm}$ de largura por $10\\,\\text{cm}$ de altura é "
            "emoldurada por uma borda de madeira de largura uniforme igual a $2\\,\\text{cm}$ ao longo "
            "de todos os quatro lados.\n\n"
            "a) Determine as dimensões externas do quadro emoldurado e a área ocupada exclusivamente pela moldura.\n"
            "b) Em quantos por cento a área total do conjunto (gravura + moldura) supera a área original da gravura?"
        ),
        "A moldura acrescenta $2\\,\\text{cm}$ à esquerda e $2\\,\\text{cm}$ à direita (total $+4\\,\\text{cm}$ na largura), e o mesmo acréscimo de $+4\\,\\text{cm}$ na altura.",
        (
            "**a)** Como a moldura de $2\\,\\text{cm}$ contorna os dois extremos de cada dimensão, "
            "as medidas externas tornam-se:\n"
            "- Largura externa: $16 + 2 + 2 = 20\\,\\text{cm}$;\n"
            "- Altura externa: $10 + 2 + 2 = 14\\,\\text{cm}$.\n"
            "A área total vale $20 \\times 14 = 280\\,\\text{cm}^2$ e a área da gravura vale $16 \\times 10 = 160\\,\\text{cm}^2$. "
            "Logo, a área exclusiva da moldura é $280 - 160 = 120\\,\\text{cm}^2$.\n\n"
            "**b)** O aumento percentual em relação à área da gravura vale:\n"
            "$$\\frac{120}{160} \\times 100\\% = \\frac{3}{4} \\times 100\\% = 75\\%.$$\n\n"
            "**Resposta:** a) $20\\,\\text{cm} \\times 14\\,\\text{cm}$ e moldura de $120\\,\\text{cm}^2$; b) $75\\%$."
        ),
        "w_ext, h_ext = 16 + 4, 10 + 4\na_orig, a_ext = 16*10, w_ext*h_ext\nborder = a_ext - a_orig\npct = border * 100 // a_orig\nRESULT = ((w_ext, h_ext), border, pct)",
        "((20, 14), 120, 75)",
    )

    # 16 — 2006 3ª Fase Nível 2 Q01 — Nível 2 — combinatoria — medio
    add_item(
        16,
        "obm:2006:3ª Fase:Nível 2:Q01",
        "combinatoria",
        "Nível 2",
        "medio",
        "permutacoes_circulares_bloco_adjacente",
        "Permutações circulares de 6 convidados em uma mesa redonda com e sem restrição de adjacência",
        "Aplicar PC_6 = 5! = 120 e agrupar o par adjacente em um bloco com 2 ordens internas: 2 · PC_5 = 48.",
        "Total circular = (6-1)! = 120; com Clara e Davi juntos: 5 blocos em círculo => 4! = 24, vezes 2 ordens internas = 48.",
        "Mesa circular com 6 assentos igualmente espaçados (disposições obtidas por rotação consideradas idênticas).",
        "Total de disposições distintas e total em que dois convidados específicos ficam lado a lado.",
        "Destacar a eliminação de simetria rotacional e o fator 2 de permutação interna do bloco.",
        "Permutações circulares com par adjacente em mesa redonda",
        (
            "Seis pessoas — incluindo Clara e Davi — ocupam seis cadeiras igualmente espaçadas em torno "
            "de um tampo circular, considerando-se equivalentes duas disposições que diferem apenas por uma rotação.\n\n"
            "a) Quantas disposições circulares distintas existem sem restrições?\n"
            "b) Em quantas dessas disposições Clara e Davi ficam sentados lado a lado?"
        ),
        "Em (a), fixe um convidado como referência e permute os outros $5$. Em (b), trate o par (Clara, Davi) como um único bloco móvel entre $5$ blocos no círculo, multiplicando por $2$ pelas duas ordens internas.",
        (
            "**a)** Fixando uma pessoa como ponto de referência para eliminar as $6$ rotações equivalentes, "
            "permutamos livremente os demais $5$ convidados:\n"
            "$$PC_6 = (6 - 1)! = 5! = 120.$$\n\n"
            "**b)** Agrupando Clara e Davi em um único bloco inseparável, passamos a dispor $5$ elementos "
            "em círculo, o que fornece $(5 - 1)! = 4! = 24$ arranjos circulares. Como Clara e Davi podem "
            "trocar de posição entre si dentro do bloco ($2$ maneiras), o total é:\n"
            "$$2 \\times 4! = 2 \\times 24 = 48.$$\n\n"
            "**Resposta:** a) $120$; b) $48$."
        ),
        "import math\nRESULT = (math.factorial(5), 2 * math.factorial(4))",
        "(120, 48)",
    )

    # 17 — 2006 3ª Fase Nível 2 Q02 — Nível 2 — geometria — medio
    add_item(
        17,
        "obm:2006:3ª Fase:Nível 2:Q02",
        "geometria",
        "Nível 2",
        "medio",
        "teorema_tales_feixe_paralelas",
        "Determinação de segmentos proporcionais em um feixe de três retas paralelas cortado por duas transversais",
        "Aplicar o Teorema de Tales (x + 1)/(x + 5) = 6/9 = 2/3 para isolar x = 7.",
        "(x + 1)/(x + 5) = 6/9 = 2/3 => 3x + 3 = 2x + 10 => x = 7 => segmentos 8 cm e 12 cm (soma 20 cm).",
        "Três retas paralelas cortadas por duas transversais com segmentos (x + 1) e (x + 5) em uma e 6 e 9 na outra.",
        "Valor de x e comprimentos exatos dos dois segmentos determinados sobre a primeira transversal.",
        "Simplificar a razão 6/9 = 2/3 antes de resolver a equação linear.",
        "Segmentos proporcionais pelo Teorema de Tales",
        (
            "Um feixe de três retas paralelas $r \\parallel s \\parallel t$ é interceptado por duas retas "
            "transversais $u$ e $v$. Entre as paralelas, a transversal $u$ determina segmentos consecutivos "
            "de medidas $(x + 1)\\,\\text{cm}$ e $(x + 5)\\,\\text{cm}$, enquanto a transversal $v$ determina "
            "os segmentos correspondentes de medidas $6\\,\\text{cm}$ e $9\\,\\text{cm}$.\n\n"
            "a) Aplicando o Teorema de Tales, encontre a incógnita $x$.\n"
            "b) Informe as medidas de cada segmento sobre a transversal $u$ e o comprimento total entre $r$ e $t$ ao longo de $u$."
        ),
        "Monte a proporção $\\dfrac{x + 1}{x + 5} = \\dfrac{6}{9}$, simplifique $\\dfrac{6}{9} = \\dfrac{2}{3}$ e multiplique em cruz.",
        (
            "**a)** Pelo Teorema de Tales, os segmentos correspondentes são proporcionais:\n"
            "$$\\frac{x + 1}{x + 5} = \\frac{6}{9} = \\frac{2}{3} \\implies 3(x + 1) = 2(x + 5) \\implies 3x + 3 = 2x + 10 \\implies x = 7.$$\n\n"
            "**b)** Substituindo $x = 7$, os segmentos sobre $u$ medem $7 + 1 = 8\\,\\text{cm}$ e "
            "$7 + 5 = 12\\,\\text{cm}$ (note que $8/12 = 2/3 = 6/9$), totalizando $8 + 12 = 20\\,\\text{cm}$ entre $r$ e $t$.\n\n"
            "**Resposta:** a) $x = 7$; b) $8\\,\\text{cm}$, $12\\,\\text{cm}$ e total $20\\,\\text{cm}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nval = int(sp.solve(sp.Eq((x + 1)/(x + 5), sp.Rational(6, 9)), x)[0])\nRESULT = (val, val + 1, val + 5, 2*val + 6)",
        "(7, 8, 12, 20)",
    )

    # 18 — 2006 3ª Fase Nível 2 Q03 — Nível 2 — teoria-dos-numeros — dificil
    add_item(
        18,
        "obm:2006:3ª Fase:Nível 2:Q03",
        "teoria-dos-numeros",
        "Nível 2",
        "dificil",
        "representacao_binaria_soma_potencias_2",
        "Conversão de 173 para a base binária e prova da identidade 1 + 2 + 4 + ... + 2^7 = 2^8 - 1",
        "Decompor 173 em potências decrescentes de 2 (ou divisões sucessivas) e aplicar soma telescópica/PG.",
        "173 = 128 + 32 + 8 + 4 + 1 = (10101101)_2 (cinco bits 1); soma de 2^0..2^7 = 2^8 - 1 = 255.",
        "Inteiro decimal 173 e soma das oito primeiras potências de 2.",
        "Escrita binária de 173, contagem de algarismos 1, e maior inteiro representável com 8 bits.",
        "Relacionar representação binária única à soma geométrica de base 2.",
        "Representação binária de $173$ e limite de 8 bits",
        (
            "a) Escreva o número decimal $173$ na base $2$ (sistema binário), registrando explicitamente "
            "as potências de $2$ somadas, e informe quantos algarismos `1` aparecem nessa escrita.\n"
            "b) Justificando pela soma de progressão geométrica, mostre qual valor máximo inteiro "
            "pode ser codificado usando exatamente $8$ bits (de $2^0$ até $2^7$)."
        ),
        "Subtraia sucessivamente a maior potência de $2$ que cabe no resto: $173 - 128 = 45$, $45 - 32 = 13$, e assim por diante.",
        (
            "**a)** Subtraindo as maiores potências de $2$ sucessivamente:\n"
            "$$173 = 128 + 32 + 8 + 4 + 1 = 2^7 + 2^5 + 2^3 + 2^2 + 2^0.$$\n"
            "Preenchendo com zeros as potências ausentes ($2^6, 2^4, 2^1$), obtemos:\n"
            "$$173_{10} = (10101101)_2,$$\n"
            "com exatamente **$5$ algarismos `1`**.\n\n"
            "**b)** O maior inteiro de $8$ bits ocorre quando todos os dígitos valem `1`, isto é, "
            "$(11111111)_2 = 2^0 + 2^1 + \\dots + 2^7$. Pela fórmula da soma de PG de razão $2$:\n"
            "$$1 \\cdot \\frac{2^8 - 1}{2 - 1} = 2^8 - 1 = 256 - 1 = 255.$$\n\n"
            "**Resposta:** a) $(10101101)_2$ com $5$ dígitos `1`; b) $255$."
        ),
        "b = bin(173)[2:]\nRESULT = (b, b.count('1'), sum(2**k for k in range(8)))",
        "('10101101', 5, 255)",
    )

    # 19 — 2006 3ª Fase Nível 2 Q04 — Nível 2 — probabilidade-estatistica — dificil
    add_item(
        19,
        "obm:2006:3ª Fase:Nível 2:Q04",
        "probabilidade-estatistica",
        "Nível 2",
        "dificil",
        "probabilidade_coincidencia_estacoes_ano",
        "Probabilidade de coincidência de estação de nascimento entre três estudantes sob equiprobabilidade das quatro estações",
        "Calcular o evento complementar (três estações distintas: 4·3·2 / 4³ = 3/8) e subtrair de 1.",
        "Espaço amostral = 4³ = 64; todas distintas = 4·3·2 = 24 => P(distintas) = 24/64 = 3/8 => P(ao menos dois na mesma) = 5/8.",
        "Três pessoas cujas estações de nascimento são escolhidas independente e equiprovavelmente entre as 4 estações.",
        "Probabilidade de as três nascerem em estações distintas e probabilidade de ao menos duas compartilharem a mesma estação.",
        "Introduzir a estrutura do Paradoxo do Aniversário em escala exata e acessível.",
        "Coincidência de estações de nascimento entre três pessoas",
        (
            "Suponha que, para cada pessoa, o nascimento ocorra de modo independente e com igual "
            "probabilidade em qualquer uma das $4$ estações do ano (primavera, verão, outono ou inverno). "
            "Reúnem-se ao acaso $3$ estudantes.\n\n"
            "a) Qual é a probabilidade de que os $3$ estudantes tenham nascido em estações todas distintas?\n"
            "b) Deduzindo pelo evento complementar, qual é a probabilidade de que pelo menos $2$ deles "
            "tenham nascido na mesma estação?"
        ),
        "Há $4^3 = 64$ triplas equiprováveis de estações; para que sejam todas distintas, a $1^\\text{a}$ pessoa tem $4$ opções, a $2^\\text{a}$ tem $3$ e a $3^\\text{a}$ tem $2$.",
        (
            "**a)** O espaço amostral possui $4 \\times 4 \\times 4 = 64$ resultados igualmente prováveis. "
            "Para que os três nasçam em estações distintas, há $4 \\times 3 \\times 2 = 24$ triplas favoráveis:\n"
            "$$P(\\text{todas distintas}) = \\frac{24}{64} = \\frac{3}{8}.$$\n\n"
            "**b)** O evento \"pelo menos dois na mesma estação\" é o complementar de \"todas distintas\":\n"
            "$$P(\\text{coincidência}) = 1 - \\frac{3}{8} = \\frac{5}{8}.$$\n\n"
            "**Resposta:** a) $\\dfrac{3}{8}$; b) $\\dfrac{5}{8}$."
        ),
        "from fractions import Fraction\np_dist = Fraction(4*3*2, 4**3)\nRESULT = (p_dist, 1 - p_dist)",
        "(Fraction(3, 8), Fraction(5, 8))",
    )

    # 20 — 2006 3ª Fase Nível 2 Q05 — Nível 2 — geometria — dificil (SVG)
    add_item(
        20,
        "obm:2006:3ª Fase:Nível 2:Q05",
        "geometria",
        "Nível 2",
        "dificil",
        "trapezio_inscrito_semicirculo_altura_area",
        "Altura, área e lado oblíquo de um trapézio inscrito em semicírculo de diâmetro 20 cm com base superior 12 cm",
        "Usar raio OC = 10 cm e meia-corda MC = 6 cm para achar altura h = 8 cm, área 128 cm² e lado BC = 4√5 cm.",
        "R = 10, MC = 6 => h = OM = sqrt(10² - 6²) = 8 cm; área = (20+12)·8/2 = 128 cm²; projeção HB = 10 - 6 = 4 => BC = sqrt(8² + 4²) = sqrt(80) = 4√5 cm.",
        "Semicírculo de diâmetro AB = 20 cm com trapézio inscrito ABCD (CD || AB, CD = 12 cm).",
        "Altura h do trapézio, sua área e o comprimento exato do lado oblíquo BC.",
        "Combinar corda em circunferência com Pitágoras no triângulo retângulo lateral CHB.",
        "Trapézio inscrito em semicírculo de diâmetro 20 cm",
        (
            "O esquema exibe um trapézio isósceles $ABCD$ contido no arco semicircular centrado em $O$ de "
            "diâmetro $AB = 20\\,\\text{cm}$, cuja base superior paralela mede $CD = 12\\,\\text{cm}$, "
            "sendo $M$ o bissector de $CD$.\n\n"
            "a) No triângulo retângulo $OMC$, calcule a altura $h = OM$ e a superfície interna desse quadrilátero.\n"
            "b) Obtenha o comprimento exato do lado inclinado $BC$."
        ),
        "Como o diâmetro mede $20\\,\\text{cm}$, o raio $OC$ vale $10\\,\\text{cm}$ e $MC = 6\\,\\text{cm}$. Em (b), baixe a altura $CH = 8\\,\\text{cm}$ sobre $AB$ e observe que $HB = OB - OH = 10 - 6 = 4\\,\\text{cm}$.",
        (
            "**a)** O raio da semicircunferência vale $R = OC = 10\\,\\text{cm}$. Como $OM \\perp CD$ e "
            "$MC = \\dfrac{12}{2} = 6\\,\\text{cm}$, pelo Teorema de Pitágoras em $\\triangle OMC$:\n"
            "$$h = OM = \\sqrt{10^2 - 6^2} = \\sqrt{100 - 36} = \\sqrt{64} = 8\\,\\text{cm}.$$\n"
            "Logo, a área do trapézio vale:\n"
            "$$\\text{Área} = \\frac{20 + 12}{2} \\times 8 = 16 \\times 8 = 128\\,\\text{cm}^2.$$\n\n"
            "**b)** Baixando a perpendicular $CH$ sobre $AB$, temos $OH = MC = 6\\,\\text{cm}$, logo "
            "$HB = OB - OH = 10 - 6 = 4\\,\\text{cm}$ e $CH = h = 8\\,\\text{cm}$. No triângulo retângulo $CHB$:\n"
            "$$BC = \\sqrt{8^2 + 4^2} = \\sqrt{64 + 16} = \\sqrt{80} = 4\\sqrt{5}\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $h = 8\\,\\text{cm}$ e área $128\\,\\text{cm}^2$; b) $BC = 4\\sqrt{5}\\,\\text{cm}$."
        ),
        "import math, sympy as sp\nh = math.isqrt(10**2 - 6**2)\narea = (20 + 12) * h // 2\nbc = sp.sqrt(h**2 + (10 - 6)**2)\nRESULT = (h, area, str(bc))",
        "(8, 128, '4*sqrt(5)')",
        figure=QuestionFigure(
            url=fig_20,
            alt="Semicircunferência de diâmetro AB = 20 cm com trapézio inscrito ABCD de base superior CD = 12 cm",
            caption="Trapézio ABCD inscrito no semicírculo de diâmetro AB = 20 cm (CD = 12 cm).",
        ),
        figure_archetype="trapezio_inscrito_semicirculo",
    )

    # 21 — 2006 3ª Fase Nível 2 Q06 — Nível 2 — algebra — dificil
    add_item(
        21,
        "obm:2006:3ª Fase:Nível 2:Q06",
        "algebra",
        "Nível 2",
        "dificil",
        "sistema_simetrico_quadratico_soma_diferenca",
        "Resolução completa em R² do sistema simétrico x² + y² = 34 e xy = 15 via (x + y)² e (x - y)²",
        "Obter |x + y| = 8 e |x - y| = 2 a partir das identidades quadráticas e combinar os quatro sinais.",
        "(x+y)² = 34 + 30 = 64 => x+y = ±8; (x-y)² = 34 - 30 = 4 => x-y = ±2 => quatro soluções: (5,3), (3,5), (-5,-3), (-3,-5).",
        "Sistema simétrico não linear x² + y² = 34 e xy = 15 sobre os números reais.",
        "Todos os pares reais (x, y) que satisfazem o sistema utilizando as identidades de soma e diferença ao quadrado.",
        "Evitar equação biquadrada direta explorando a dupla simetria de (x + y)² e (x - y)².",
        "Sistema simétrico não linear por soma e diferença",
        (
            "Resolva em $\\mathbb{R}^2$ o sistema simétrico:\n"
            "$$\\begin{cases} x^2 + y^2 = 34 \\\\ xy = 15 \\end{cases}$$\n\n"
            "a) Calcule os valores de $(x + y)^2$ e $(x - y)^2$ sem isolar $y = 15/x$.\n"
            "b) Combinando os sinais possíveis para $x + y$ e $x - y$, exiba todas as quatro soluções reais $(x, y)$."
        ),
        "Some e subtraia $2xy = 30$ da primeira equação para encontrar $(x + y)^2 = 64$ e $(x - y)^2 = 4$, depois resolva os quatro sistemas lineares $2 \\times 2$.",
        (
            "**a)** Usando as identidades do quadrado da soma e da diferença:\n"
            "$$(x + y)^2 = x^2 + y^2 + 2xy = 34 + 30 = 64 \\implies x + y = \\pm 8,$$\n"
            "$$(x - y)^2 = x^2 + y^2 - 2xy = 34 - 30 = 4 \\implies x - y = \\pm 2.$$\n\n"
            "**b)** Combinando as quatro escolhas de sinais $(x + y,\\; x - y) \\in \\{(8,2), (8,-2), (-8,2), (-8,-2)\\}$:\n"
            "- $x + y = 8, x - y = 2 \\implies (5, 3)$;\n"
            "- $x + y = 8, x - y = -2 \\implies (3, 5)$;\n"
            "- $x + y = -8, x - y = 2 \\implies (-3, -5)$;\n"
            "- $x + y = -8, x - y = -2 \\implies (-5, -3)$.\n\n"
            "**Resposta:** a) $64$ e $4$; b) $(5, 3), (3, 5), (-3, -5), (-5, -3)$."
        ),
        "import sympy as sp\nx, y = sp.symbols('x y', real=True)\nsols = sorted((int(s[x]), int(s[y])) for s in sp.solve([x**2 + y**2 - 34, x*y - 15], [x, y], dict=True))\nRESULT = sols",
        "[(-5, -3), (-3, -5), (3, 5), (5, 3)]",
    )

    # 22 — 2006 3ª Fase Nível 3 Q01 — Nível 3 — geometria — medio
    add_item(
        22,
        "obm:2006:3ª Fase:Nível 3:Q01",
        "geometria",
        "Nível 3",
        "medio",
        "ortogonalidade_circuncentro_triangulo_retangulo",
        "Verificação de ortogonalidade via produto escalar em ΔABC e determinação do circuncentro e circunraio",
        "Calcular o produto escalar BA·BC = 0 para provar ∠B = 90° e obter o circuncentro como ponto médio da hipotenusa AC.",
        "A(2,1), B(8,5), C(4,11) => BA = (-6,-4), BC = (-4,6) => BA·BC = 24 - 24 = 0 => ∠B = 90°; circuncentro M = (3,6), raio R = MA = sqrt(26).",
        "Três vértices no plano cartesiano: A(2, 1), B(8, 5) e C(4, 11).",
        "Prova de que ΔABC é retângulo em B via produto escalar, coordenadas do circuncentro e raio do círculo circunscrito.",
        "Explorar a propriedade do circuncentro no ponto médio da hipotenusa em geometria analítica.",
        "Ortogonalidade vetorial e circuncentro de triângulo retângulo",
        (
            "Três pontos no plano cartesiano localizam-se em $P(2, 1)$, $Q(8, 5)$ e $R(4, 11)$.\n\n"
            "a) Avaliando o produto interno $\\overrightarrow{QP} \\cdot \\overrightarrow{QR}$, prove que "
            "os segmentos $QP$ e $QR$ formam um ângulo reto em $Q$.\n"
            "b) Deduzindo do item anterior, obtenha o centro $M$ e o raio exato $R_{\\text{circ}}$ do "
            "círculo que passa simultaneamente por $P$, $Q$ e $R$."
        ),
        "Como o triângulo é retângulo em $B$, a hipotenusa $AC$ é um diâmetro da circunferência circunscrita, de modo que o circuncentro $M$ é o ponto médio de $AC$ e $R = \\dfrac{AC}{2}$.",
        (
            "**a)** Formando os vetores a partir de $B(8, 5)$:\n"
            "$$\\overrightarrow{BA} = (2 - 8,\\; 1 - 5) = (-6, -4), \\qquad \\overrightarrow{BC} = (4 - 8,\\; 11 - 5) = (-4, 6).$$\n"
            "Seu produto escalar vale $(-6)(-4) + (-4)(6) = 24 - 24 = 0$, provando que $\\angle B = 90^\\circ$.\n\n"
            "**b)** Em todo triângulo retângulo, o circuncentro coincide com o ponto médio da hipotenusa $AC$:\n"
            "$$M = \\left(\\frac{2 + 4}{2},\\; \\frac{1 + 11}{2}\\right) = (3, 6).$$\n"
            "O raio circunscrito é a distância de $M(3, 6)$ a $A(2, 1)$:\n"
            "$$R = \\sqrt{(3 - 2)^2 + (6 - 1)^2} = \\sqrt{1 + 25} = \\sqrt{26}.$$\n\n"
            "**Resposta:** a) Demonstrado ($\\overrightarrow{BA} \\cdot \\overrightarrow{BC} = 0$); b) $M(3, 6)$ e $R = \\sqrt{26}$."
        ),
        "import sympy as sp\nA, B, C = (2, 1), (8, 5), (4, 11)\nba = (A[0]-B[0], A[1]-B[1])\nbc = (C[0]-B[0], C[1]-B[1])\nassert ba[0]*bc[0] + ba[1]*bc[1] == 0\nM = ((A[0]+C[0])//2, (A[1]+C[1])//2)\nR = sp.sqrt((M[0]-A[0])**2 + (M[1]-A[1])**2)\nRESULT = (M, str(R))",
        "((3, 6), 'sqrt(26)')",
    )

    # 23 — 2006 3ª Fase Nível 3 Q02 — Nível 3 — geometria — medio
    add_item(
        23,
        "obm:2006:3ª Fase:Nível 3:Q02",
        "geometria",
        "Nível 3",
        "medio",
        "tronco_piramide_quadrangular_volume_apotema",
        "Volume e apótema lateral de um tronco de pirâmide quadrangular regular de bases 4 cm e 10 cm e altura 6 cm",
        "Aplicar V = (h/3)(B + sqrt(Bb) + b) e calcular o apótema da face trapezoidal por Pitágoras.",
        "B = 100, b = 16, sqrt(Bb) = 40 => V = (6/3)(100 + 40 + 16) = 312 cm³; projeção lateral = (10-4)/2 = 3 => apótema g = sqrt(6² + 3²) = 3√5 cm.",
        "Tronco de pirâmide quadrangular regular com bases quadradas de lados 10 cm e 4 cm e altura 6 cm.",
        "Volume exato V do tronco de pirâmide e apótema g de cada face lateral trapezoidal.",
        "Conectar a média geométrica das bases na fórmula do volume ao cálculo métrico da face lateral.",
        "Volume e apótema de um tronco de pirâmide quadrangular",
        (
            "Um pedestal em forma de tronco de pirâmide quadrangular regular possui base inferior "
            "quadrada de aresta $10\\,\\text{cm}$, base superior quadrada de aresta $4\\,\\text{cm}$ "
            "e altura vertical $h = 6\\,\\text{cm}$.\n\n"
            "a) Empregando a fórmula do tronco $V = \\dfrac{h}{3}\\bigl(B + \\sqrt{Bb} + b\\bigr)$, "
            "calcule o volume exato $V$ desse pedestal.\n"
            "b) Determine o apótema (altura) $g$ de cada uma das quatro faces laterais trapezoidais."
        ),
        "As áreas das bases são $B = 100\\,\\text{cm}^2$ e $b = 16\\,\\text{cm}^2$; em (b), a projeção horizontal do apótema lateral mede metade da diferença entre as arestas das bases ($\\frac{10 - 4}{2} = 3\\,\\text{cm}$).",
        (
            "**a)** Com $B = 10^2 = 100\\,\\text{cm}^2$, $b = 4^2 = 16\\,\\text{cm}^2$ e $\\sqrt{Bb} = 40\\,\\text{cm}^2$:\n"
            "$$V = \\frac{6}{3}(100 + 40 + 16) = 2 \\times 156 = 312\\,\\text{cm}^3.$$\n\n"
            "**b)** A diferença entre os apótemas das bases é $\\dfrac{10}{2} - \\dfrac{4}{2} = 5 - 2 = 3\\,\\text{cm}$. "
            "Pelo Teorema de Pitágoras com a altura $h = 6\\,\\text{cm}$:\n"
            "$$g = \\sqrt{6^2 + 3^2} = \\sqrt{36 + 9} = \\sqrt{45} = 3\\sqrt{5}\\,\\text{cm}.$$\n\n"
            "**Resposta:** a) $V = 312\\,\\text{cm}^3$; b) $g = 3\\sqrt{5}\\,\\text{cm}$."
        ),
        "import sympy as sp\nV = (6 // 3) * (100 + 40 + 16)\ng = sp.sqrt(6**2 + 3**2)\nRESULT = (V, str(g))",
        "(312, '3*sqrt(5)')",
    )

    # 24 — 2006 3ª Fase Nível 3 Q03 — Nível 3 — algebra — dificil
    add_item(
        24,
        "obm:2006:3ª Fase:Nível 3:Q03",
        "algebra",
        "Nível 3",
        "dificil",
        "soma_coeficientes_grau_par_polinomio",
        "Extração da soma dos coeficientes de grau par de P(x) = (2x - 1)⁶ usando P(1) e P(-1)",
        "Avaliar P(1) = a_0 + a_1 + ... + a_6 e P(-1) = a_0 - a_1 + ... + a_6 e tomar a semissoma.",
        "P(1) = 1⁶ = 1; P(-1) = (-3)⁶ = 729 => soma dos coeficientes de potências pares = (1 + 729)/2 = 365; ímpares = (1 - 729)/2 = -364.",
        "Polinômio P(x) = (2x - 1)⁶ = a_0 + a_1 x + ... + a_6 x⁶.",
        "Valores de P(1) e P(-1), soma dos coeficientes de índices pares e soma dos coeficientes de índices ímpares.",
        "Evitar expansão binomial completa pelo filtro de paridade em x = ±1.",
        "Filtro de paridade para coeficientes de $(2x - 1)^6$",
        (
            "Considere a expansão polinomial $P(x) = (2x - 1)^6 = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + a_4 x^4 + a_5 x^5 + a_6 x^6$.\n\n"
            "a) Sem expandir o binômio termo a termo, calcule $P(1)$ e $P(-1)$.\n"
            "b) Combinando $P(1)$ e $P(-1)$, calcule o somatório dos coeficientes de potências pares "
            "($a_0 + a_2 + a_4 + a_6$) e o somatório dos coeficientes de potências ímpares ($a_1 + a_3 + a_5$)."
        ),
        "Note que $P(1) = (a_0 + a_2 + a_4 + a_6) + (a_1 + a_3 + a_5)$ e $P(-1) = (a_0 + a_2 + a_4 + a_6) - (a_1 + a_3 + a_5)$.",
        (
            "**a)** Substituindo diretamente na forma fatorada:\n"
            "- $P(1) = (2(1) - 1)^6 = 1^6 = 1$;\n"
            "- $P(-1) = (2(-1) - 1)^6 = (-3)^6 = 729$.\n\n"
            "**b)** Chamando $S_{\\text{par}} = a_0 + a_2 + a_4 + a_6$ e $S_{\\text{ímpar}} = a_1 + a_3 + a_5$, temos "
            "$P(1) = S_{\\text{par}} + S_{\\text{ímpar}}$ e $P(-1) = S_{\\text{par}} - S_{\\text{ímpar}}$. "
            "Somando e subtraindo as duas igualdades:\n"
            "$$S_{\\text{par}} = \\frac{P(1) + P(-1)}{2} = \\frac{1 + 729}{2} = 365,$$\n"
            "$$S_{\\text{ímpar}} = \\frac{P(1) - P(-1)}{2} = \\frac{1 - 729}{2} = -364.$$\n\n"
            "**Resposta:** a) $P(1) = 1$ e $P(-1) = 729$; b) Grau par: $365$; grau ímpar: $-364$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\npoly = sp.Poly((2*x - 1)**6, x)\ncoeffs = list(reversed(poly.all_coeffs()))\ns_even = sum(coeffs[0::2])\ns_odd = sum(coeffs[1::2])\nRESULT = (int(s_even), int(s_odd))",
        "(365, -364)",
    )

    # 25 — 2006 3ª Fase Nível 3 Q04 — Nível 3 — teoria-dos-numeros — dificil
    add_item(
        25,
        "obm:2006:3ª Fase:Nível 3:Q04",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "divisibilidade_13_soma_potencias_70",
        "Demonstração de que 13 divide 2⁷⁰ + 3⁷⁰ usando pequenas ordens multiplicativas módulo 13",
        "Reduzir 2⁶ = 64 ≡ -1 (mod 13) e 3³ = 27 ≡ 1 (mod 13) para cancelar os resíduos de 2⁷⁰ e 3⁷⁰.",
        "2⁷⁰ = (2⁶)¹¹·2⁴ ≡ (-1)¹¹·16 ≡ -3 (mod 13); 3⁷⁰ = (3³)²³·3¹ ≡ 1²³·3 = 3 (mod 13) => soma ≡ 0 (mod 13).",
        "Soma de grandes potências 2⁷⁰ + 3⁷⁰ analisada módulo 13.",
        "Congruências reduzidas de 2⁶ e 3³ módulo 13 e prova de divisibilidade de 2⁷⁰ + 3⁷⁰ por 13.",
        "Explorar potências curtas 2⁶ ≡ -1 e 3³ ≡ 1 em vez de aplicar apenas o ciclo de Fermat de comprimento 12.",
        "Divisibilidade de $2^{70} + 3^{70}$ por 13 via ordens curtas",
        (
            "a) Verifique que $2^6 \\equiv -1 \\pmod{13}$ e $3^3 \\equiv 1 \\pmod{13}$.\n"
            "b) Empregando essas duas congruências curtas, demonstre que o número $2^{70} + 3^{70}$ "
            "é divisível por $13$."
        ),
        "Escreva $70 = 6 \\cdot 11 + 4$ para a potência de $2$ e $70 = 3 \\cdot 23 + 1$ para a potência de $3$.",
        (
            "**a)** Calculando diretamente:\n"
            "- $2^6 = 64 = 5 \\cdot 13 - 1 \\equiv -1 \\pmod{13}$;\n"
            "- $3^3 = 27 = 2 \\cdot 13 + 1 \\equiv 1 \\pmod{13}$.\n\n"
            "**b)** Decompondo o expoente $70$ segundo cada ordem:\n"
            "$$2^{70} = (2^6)^{11} \\cdot 2^4 \\equiv (-1)^{11} \\cdot 16 = -16 \\equiv -3 \\pmod{13},$$\n"
            "$$3^{70} = (3^3)^{23} \\cdot 3^1 \\equiv 1^{23} \\cdot 3 = 3 \\pmod{13}.$$\n"
            "Somando as duas congruências:\n"
            "$$2^{70} + 3^{70} \\equiv -3 + 3 = 0 \\pmod{13},$$\n"
            "provando que $13 \\mid (2^{70} + 3^{70})$.\n\n"
            "**Resposta:** a) e b) Demonstrados."
        ),
        "RESULT = (pow(2, 6, 13) == 12, pow(3, 3, 13) == 1, (pow(2, 70, 13) + pow(3, 70, 13)) % 13 == 0)",
        "(True, True, True)",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões dissertativas geradas.")


if __name__ == "__main__":
    main()
