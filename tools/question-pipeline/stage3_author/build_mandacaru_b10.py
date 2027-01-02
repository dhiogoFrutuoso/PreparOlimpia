"""Batch builder: mandacaru_b10 (25 questões autorais — Zumbi dos Palmares & Cajuína)."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.schemas import (
    AbstractCard,
    AuthorQuestionPayload,
    QuestionFigure,
    QuestionOption,
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "mandacaru_b10"
WORK_DIR = PIPELINE_ROOT.parents[1] / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"

T = THEMES["mandacaru_nordeste"]


def make_svg_trapezio_salina() -> str:
    svg = EditorialSvg(540, 320, aria_label="Ilustração geométrica Mandacaru", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Painel coletor em formato de trapézio isósceles", size=14, weight="700", anchor="middle", fill=T["ink"])

    A = (108, 240)
    B = (432, 240)
    C = (342, 96)
    D = (198, 96)
    H_pt = (198, 240)

    svg.polygon([A, B, C, D], fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.6)
    svg.line(D[0], D[1], H_pt[0], H_pt[1], stroke=T["sky"], stroke_width=2.0, dash="6,4")
    svg.rect(H_pt[0], H_pt[1] - 14, 14, 14, fill="none", stroke=T["sky"], stroke_width=1.8)

    for pt in (A, B, C, D):
        svg.circle(pt[0], pt[1], 4, fill=T["ink"], stroke="none")

    svg.text(270, 82, "8 m", size=14, weight="700", anchor="middle", fill=T["terracotta"])
    svg.text(270, 266, "18 m", size=14, weight="700", anchor="middle", fill=T["terracotta"])
    svg.text(218, 174, "12 m", size=13, weight="700", anchor="start", fill=T["sky"])
    svg.text(132, 166, "L", size=14, weight="700", anchor="end", fill=T["crimson"])
    svg.text(408, 166, "L", size=14, weight="700", anchor="start", fill=T["crimson"])

    svg.text(270, 294, "Esquema ilustrativo fora de escala", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_semicirculo_renda() -> str:
    svg = EditorialSvg(540, 320, aria_label="Ilustração geométrica Mandacaru", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Quadrado central inscrito em arco semicircular", size=14, weight="700", anchor="middle", fill=T["ink"])

    cx, cy, R = 270, 245, 160
    path_d = f"M {cx - R} {cy} A {R} {R} 0 0 1 {cx + R} {cy} Z"
    svg.raw(f'<path d="{path_d}" fill="{T["sky_soft"]}" stroke="{T["sky"]}" stroke-width="2.6" />')

    s = 143.1
    x0 = cx - s / 2
    y0 = cy - s
    svg.rect(x0, y0, s, s, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.6)

    tr_x, tr_y = x0 + s, y0
    svg.line(cx, cy, tr_x, tr_y, stroke=T["crimson"], stroke_width=2.2, dash="6,4")
    svg.circle(cx, cy, 4.5, fill=T["ink"], stroke="none")
    svg.circle(tr_x, tr_y, 4.5, fill=T["crimson"], stroke="none")

    svg.text(cx, cy + 22, "O (centro)", size=12, weight="700", anchor="middle", fill=T["ink"])
    svg.text(cx + 42, cy - 66, "r = 10 cm", size=13, weight="700", anchor="start", fill=T["crimson"])
    svg.text(x0 - 16, cy - s / 2 + 4, "x", size=14, weight="700", anchor="end", fill=T["terracotta"])
    svg.text(cx, y0 - 12, "x", size=14, weight="700", anchor="middle", fill=T["terracotta"])

    svg.text(270, 294, "Base do quadrado apoiada sobre o diâmetro", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_mosaico_cajuina() -> str:
    svg = EditorialSvg(540, 320, aria_label="Ilustração geométrica Mandacaru", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Mosaico de ladrilhos pintados no pátio", size=14, weight="700", anchor="middle", fill=T["ink"])

    cell = 38
    gx = 270 - (7 * cell) / 2
    gy = 68

    painted = {
        (0, 3),
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 1), (2, 3), (2, 5),
        (3, 2), (3, 3), (3, 4),
        (4, 3),
    }

    for r in range(5):
        for c in range(7):
            x = gx + c * cell
            y = gy + r * cell
            fill = T["cactus"] if (r, c) in painted else T["surface"]
            svg.rect(x, y, cell, cell, fill=fill, stroke=T["border"], stroke_width=1.5)

    svg.text(270, 286, "Cada quadradinho verde representa 1 ladrilho pintado", size=12, weight="600", anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_retangulo_quadrados() -> str:
    svg = EditorialSvg(540, 300, aria_label="Faixa de três quadrados", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 272, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 42, "Faixa decorativa montada com 3 quadrados idênticos", size=14, weight="700", anchor="middle", fill=T["ink"])

    side = 110
    x0 = 270 - 1.5 * side
    y0 = 88
    fills = [T["sun_soft"], T["cactus_soft"], T["sky_soft"]]
    for i in range(3):
        svg.rect(x0 + i * side, y0, side, side, fill=fills[i], stroke=T["terracotta"], stroke_width=2.6)
        svg.text(x0 + (i + 0.5) * side, y0 + side / 2 + 5, f"Q{i+1}", size=15, weight="700", anchor="middle", fill=T["ink"])

    svg.line(x0, y0 + side + 22, x0 + 3 * side, y0 + side + 22, stroke=T["ink"], stroke_width=1.6)
    svg.line(x0, y0 + side + 16, x0, y0 + side + 28, stroke=T["ink"], stroke_width=1.6)
    svg.line(x0 + 3 * side, y0 + side + 16, x0 + 3 * side, y0 + side + 28, stroke=T["ink"], stroke_width=1.6)
    svg.text(270, y0 + side + 42, "Contorno externo completo = 40 cm", size=13, weight="700", anchor="middle", fill=T["crimson"])

    return svg.render()


def build_batch() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)

    svg_files = {
        "mandacaru_b10_q04_salina.svg": make_svg_trapezio_salina(),
        "mandacaru_b10_q09_semicirculo.svg": make_svg_semicirculo_renda(),
        "mandacaru_b10_q15_mosaico.svg": make_svg_mosaico_cajuina(),
        "mandacaru_b10_q20_faixa.svg": make_svg_retangulo_quadrados(),
    }
    for fname, content in svg_files.items():
        (FIGURES_DIR / fname).write_text(content, encoding="utf-8")

    items = [
        # 01 - A
        {
            "idx": 1,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q08",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "divisibilidade",
            "difficulty": "facil",
            "correct": "A",
            "domain": "cultura-nordestina",
            "scenario": "Embalagem de rapaduras artesanais em engenho do Brejo Paraibano",
            "title": "Caixas de rapadura no engenho",
            "statement": (
                "Um engenho artesanal no Brejo Paraibano embala rapaduras em lotes idênticos para feiras regionais. "
                "O mestre doceiro notou que o lote produzido ontem podia ser dividido em pilhas de $12$ barras, "
                "em caixas de $15$ barras ou em engradados de $20$ barras, sempre sem sobrar nenhuma unidade. "
                "Sabendo que a quantidade fabricada ficou entre $200$ e $260$ barras, quantas rapaduras compunham esse lote?"
            ),
            "options": [("A", "$240$"), ("B", "$210$"), ("C", "$225$"), ("D", "$250$"), ("E", "$255$")],
            "hint": "Calcule o mínimo múltiplo comum de $12$, $15$ e $20$ e verifique qual múltiplo pertence ao intervalo informado.",
            "solution": (
                "Como o lote é divisível simultaneamente por $12$, $15$ e $20$, sua quantidade é múltiplo de $\\operatorname{mmc}(12, 15, 20)$. "
                "Fatorando: $12 = 2^2 \\cdot 3$, $15 = 3 \\cdot 5$ e $20 = 2^2 \\cdot 5$, logo $\\operatorname{mmc}(12, 15, 20) = 60$. "
                "Os múltiplos de $60$ são $60, 120, 180, 240, 300, \\dots$. O único valor entre $200$ e $260$ é $240$."
            ),
            "proof": (
                "import math\n"
                "m = math.lcm(12, 15, 20)\n"
                "vals = [k for k in range(201, 260) if k % m == 0]\n"
                "assert vals == [240]\n"
                "print(vals[0])\n"
            ),
            "expected": "240",
            "card": (
                "Determinar múltiplo comum em intervalo numérico via MMC",
                "Fatoração prima e mínimo múltiplo comum de três inteiros",
                "Três divisores exatos e intervalo restrito para o total",
                "Inteiro exato no intervalo",
                "Contextualizar em produção de engenho no Brejo Paraibano",
                False, None,
            ),
        },
        # 02 - B
        {
            "idx": 2,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q09",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "algoritmo-da-divisao",
            "difficulty": "facil",
            "correct": "B",
            "domain": "cultura-nordestina",
            "scenario": "Catalogação de folhetos de cordel em biblioteca de Juazeiro do Norte",
            "title": "Restos na estante de cordéis",
            "statement": (
                "Ao arrumar uma estante de cordéis em Juazeiro do Norte, a bibliotecária observou que, "
                "separando os folhetos em pacotes de $9$ exemplares, restam exatamente $5$ folhetos avulsos. "
                "Se a biblioteca receber uma doação de mais $38$ folhetos e todo o acervo for novamente agrupado de $9$ em $9$, "
                "quantos folhetos ficarão fora do último pacote completo?"
            ),
            "options": [("A", "$5$"), ("B", "$7$"), ("C", "$4$"), ("D", "$2$"), ("E", "$1$")],
            "hint": "Some o resto inicial com o resto da divisão de $38$ por $9$ e reduza módulo $9$.",
            "solution": (
                "Seja $N$ a quantidade inicial de folhetos. Temos $N = 9q + 5$. "
                "Ao acrescentar $38$ exemplares, obtemos $N + 38 = 9q + 43 = 9q + 9 \\cdot 4 + 7 = 9(q + 4) + 7$. "
                "Portanto, restarão exatamente $7$ folhetos avulsos."
            ),
            "proof": (
                "r = (5 + 38) % 9\n"
                "assert r == 7\n"
                "print(r)\n"
            ),
            "expected": "7",
            "card": (
                "Calcular resto de soma usando aritmética modular básica",
                "Propriedade aditiva dos restos na divisão euclidiana",
                "Resto inicial na divisão por 9 e acréscimo fixo",
                "Novo resto após adição",
                "Ambientar em catalogação de folhetos de cordel",
                False, None,
            ),
        },
        # 03 - C
        {
            "idx": 3,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q10",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "divisores",
            "difficulty": "facil",
            "correct": "C",
            "domain": "agricultura-sustentavel",
            "scenario": "Distribuição de mudas de cajueiro em viveiro comunitário",
            "title": "Canteiros iguais no viveiro",
            "statement": (
                "Um viveiro comunitário dispõe de exatamente $180$ mudas de cajueiro para plantar em fileiras iguais, "
                "de modo que todas as fileiras recebam a mesma quantidade de mudas e nenhuma muda sobre. "
                "De quantas maneiras distintas pode ser escolhido o número de fileiras (incluindo $1$ única fileira com todas as mudas ou $180$ fileiras com $1$ muda cada)?"
            ),
            "options": [("A", "$12$"), ("B", "$15$"), ("C", "$18$"), ("D", "$20$"), ("E", "$24$")],
            "hint": "Fatore $180$ em números primos e aplique a fórmula da quantidade de divisores positivos.",
            "solution": (
                "O número de fileiras deve ser um divisor positivo de $180$. "
                "Fatorando em primos: $180 = 2^2 \\cdot 3^2 \\cdot 5^1$. "
                "A quantidade de divisores positivos é $(2 + 1)(2 + 1)(1 + 1) = 3 \\cdot 3 \\cdot 2 = 18$."
            ),
            "proof": (
                "import sympy as sp\n"
                "d = sp.divisor_count(180)\n"
                "assert d == 18\n"
                "print(d)\n"
            ),
            "expected": "18",
            "card": (
                "Contar divisores positivos via decomposição em fatores primos",
                "Fórmula multiplicativa do número de divisores positivos",
                "Inteiro composto de três fatores primos distintos",
                "Quantidade total de divisores positivos",
                "Aplicar à distribuição de mudas de cajueiro em fileiras iguais",
                False, None,
            ),
        },
        # 04 - D (SVG)
        {
            "idx": 4,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q11",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "trapezio-e-pitagoras",
            "difficulty": "medio",
            "correct": "D",
            "domain": "energia-solar",
            "scenario": "Moldura metálica de painel solar trapezoidal em salina nordestina",
            "title": "Moldura do painel trapezoidal",
            "statement": (
                "Uma usina solar instalada próxima às salinas montou um painel coletor em formato de trapézio isósceles, "
                "conforme representado na ilustração. A base menor mede $8\\text{ m}$, a base maior mede $18\\text{ m}$ "
                "e a altura do painel mede $12\\text{ m}$. Quantos metros de perfil metálico são necessários para contornar toda a borda desse painel?"
            ),
            "options": [("A", "$46\\text{ m}$"), ("B", "$48\\text{ m}$"), ("C", "$50\\text{ m}$"), ("D", "$52\\text{ m}$"), ("E", "$56\\text{ m}$")],
            "hint": "Baixe as alturas a partir da base menor para formar dois triângulos retângulos congruentes nas extremidades.",
            "solution": (
                "Traçando as duas alturas a partir dos vértices da base menor, a base maior fica dividida em um trecho central de $8\\text{ m}$ "
                "e duas projeções laterais iguais de $\\frac{18 - 8}{2} = 5\\text{ m}$. "
                "Em cada triângulo retângulo lateral, os catetos medem $5\\text{ m}$ e $12\\text{ m}$, logo cada lado oblíquo mede "
                "$L = \\sqrt{5^2 + 12^2} = \\sqrt{169} = 13\\text{ m}$. "
                "Assim, o contorno completo mede $8 + 18 + 13 + 13 = 52\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "proj = (18 - 8) / 2\n"
                "L = math.hypot(proj, 12)\n"
                "perim = int(8 + 18 + 2 * L)\n"
                "assert perim == 52\n"
                "print(perim)\n"
            ),
            "expected": "52",
            "figure": ("mandacaru_b10_q04_salina.svg", "Trapézio isósceles com base menor 8 m, base maior 18 m, altura 12 m e lados oblíquos L."),
            "card": (
                "Calcular perímetro de trapézio isósceles combinando simetria e Pitágoras",
                "Decomposição em retângulo e dois triângulos retângulos pitagóricos (5-12-13)",
                "Bases paralelas e altura de trapézio isósceles",
                "Comprimento total da borda",
                "Contextualizar em painel coletor solar em salina com diagrama colorido",
                True, "trapezio_isosceles_altura",
            ),
        },
        # 05 - E
        {
            "idx": 5,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q12",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "logica",
            "subtopic": "deducao-e-ordenacao",
            "difficulty": "medio",
            "correct": "E",
            "domain": "cultura-nordestina",
            "scenario": "Calendário de etapas do festival itinerante de violeiros no sertão",
            "title": "Roteiro do festival de violeiros",
            "statement": (
                "Quatro cidades nordestinas — Crato, Petrolina, Mossoró e Campina Grande — sediaram, cada uma em um mês diferente "
                "(abril, maio, junho e julho), as etapas de um circuito de violeiros. Sabe-se que:\n"
                "- A etapa de Crato ocorreu exatamente um mês antes da etapa de Petrolina;\n"
                "- Mossoró não sediou a etapa em abril nem em julho;\n"
                "- Campina Grande recebeu o circuito depois de Petrolina.\n\n"
                "Qual cidade sediou a etapa de junho?"
            ),
            "options": [
                ("A", "Crato"),
                ("B", "Petrolina"),
                ("C", "Campina Grande"),
                ("D", "Nenhuma das cidades citadas, pois faltam dados"),
                ("E", "Mossoró"),
            ],
            "hint": "Liste os pares consecutivos possíveis para Crato e Petrolina e teste a restrição de Campina Grande e Mossoró.",
            "solution": (
                "Como Campina Grande ocorreu após Petrolina, Petrolina não pode ter sido em julho. "
                "Logo, o par consecutivo (Crato, Petrolina) só pode ser (abril, maio) ou (maio, junho). "
                "Se fosse (maio, junho), Campina Grande ficaria obrigatoriamente em julho e sobraria abril para Mossoró, o que contraria a segunda pista. "
                "Portanto, Crato ocorreu em abril e Petrolina em maio. Como Mossoró não foi em julho, Mossoró sediou em junho e Campina Grande em julho."
            ),
            "proof": (
                "import itertools\n"
                "months = ['abr', 'mai', 'jun', 'jul']\n"
                "cities = ['Crato', 'Petrolina', 'Mossoro', 'Campina']\n"
                "sols = []\n"
                "for p in itertools.permutations(cities):\n"
                "    pos = {c: i for i, c in enumerate(p)}\n"
                "    if pos['Crato'] + 1 == pos['Petrolina'] and pos['Mossoro'] not in (0, 3) and pos['Campina'] > pos['Petrolina']:\n"
                "        sols.append(p[2])\n"
                "assert sols == ['Mossoro']\n"
                "print(sols[0])\n"
            ),
            "expected": "Mossoro",
            "card": (
                "Resolver ordenação temporal única por eliminação de casos",
                "Restrições de adjacência, exclusão de extremos e precedência linear",
                "Quatro elementos, quatro posições e três pistas lógicas",
                "Elemento atribuído à terceira posição",
                "Ambientar em circuito itinerante de violeiros em quatro cidades nordestinas",
                False, None,
            ),
        },
        # 06 - A
        {
            "idx": 6,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q13",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "relacoes-metricas-triangulo-retangulo",
            "difficulty": "medio",
            "correct": "A",
            "domain": "engenharia-estrutural",
            "scenario": "Escora perpendicular em treliça de palco junino",
            "title": "Escora perpendicular na treliça",
            "statement": (
                "Na montagem de um palco para quadrilhas juninas, uma treliça metálica forma um triângulo retângulo "
                "cujos catetos medem $9\\text{ dm}$ e $12\\text{ dm}$. Para reforçar a estrutura, o serralheiro soldará uma barra reta "
                "partindo do vértice do ângulo reto até encontrar perpendicularmente a barra maior (hipotenusa). "
                "Qual deve ser o comprimento dessa barra de reforço?"
            ),
            "options": [("A", "$7{,}2\\text{ dm}$"), ("B", "$6{,}8\\text{ dm}$"), ("C", "$7{,}5\\text{ dm}$"), ("D", "$8{,}0\\text{ dm}$"), ("E", "$8{,}4\\text{ dm}$")],
            "hint": "Determine primeiro a hipotenusa por Pitágoras e depois use a relação $a \\cdot h = b \\cdot c$.",
            "solution": (
                "Pelo teorema de Pitágoras, a hipotenusa mede $a = \\sqrt{9^2 + 12^2} = \\sqrt{225} = 15\\text{ dm}$. "
                "Igualando a área calculada de duas formas, $a \\cdot h = b \\cdot c$, obtemos $15h = 9 \\cdot 12 = 108$. "
                "Portanto, $h = \\frac{108}{15} = 7{,}2\\text{ dm}$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "import math\n"
                "a = int(math.hypot(9, 12))\n"
                "h = Fraction(9 * 12, a)\n"
                "assert h == Fraction(36, 5)\n"
                "print(f'{float(h):.1f}')\n"
            ),
            "expected": "7.2",
            "card": (
                "Determinar altura relativa à hipotenusa em triângulo retângulo",
                "Teorema de Pitágoras e relação métrica $ah = bc$",
                "Dois catetos inteiros de um triângulo retângulo",
                "Medida da altura relativa à hipotenusa",
                "Aplicar à escora de reforço de palco de quadrilha junina",
                False, None,
            ),
        },
        # 07 - B
        {
            "idx": 7,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q14",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "probabilidade-estatistica",
            "subtopic": "media-aritmetica",
            "difficulty": "medio",
            "correct": "B",
            "domain": "economia-criativa",
            "scenario": "Vendas diárias de peças de renda bilro em cooperativa cearense",
            "title": "A sexta peça da cooperativa",
            "statement": (
                "Uma cooperativa de rendeiras no litoral cearense registrou que a média aritmética dos preços das cinco primeiras peças "
                "vendidas em um sábado foi de $\\text{R\\$ } 84{,}00$. Após a venda da sexta peça do dia, a média aritmética das seis vendas "
                "subiu para $\\text{R\\$ } 91{,}00$. Por quanto foi vendida a sexta peça?"
            ),
            "options": [
                ("A", "$\\text{R\\$ } 118{,}00$"),
                ("B", "$\\text{R\\$ } 126{,}00$"),
                ("C", "$\\text{R\\$ } 130{,}00$"),
                ("D", "$\\text{R\\$ } 134{,}00$"),
                ("E", "$\\text{R\\$ } 142{,}00$"),
            ],
            "hint": "Compare a soma total arrecadada nas $6$ vendas com a soma das $5$ vendas iniciais.",
            "solution": (
                "A soma dos valores das $5$ primeiras peças é $5 \\times 84 = 420$ reais. "
                "Com a sexta peça, a soma das $6$ vendas passa a ser $6 \\times 91 = 546$ reais. "
                "Logo, a sexta peça custou $546 - 420 = 126$ reais."
            ),
            "proof": (
                "v6 = 6 * 91 - 5 * 84\n"
                "assert v6 == 126\n"
                "print(v6)\n"
            ),
            "expected": "126",
            "card": (
                "Determinar novo elemento adicionado a conjunto a partir da variação da média",
                "Definição de média aritmética e diferença de somas totais",
                "Média de 5 observações e nova média após a 6ª observação",
                "Valor da 6ª observação",
                "Contextualizar em cooperativa de renda bilro no litoral cearense",
                False, None,
            ),
        },
        # 08 - C
        {
            "idx": 8,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q15",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "congruencia-modulo-10",
            "difficulty": "medio",
            "correct": "C",
            "domain": "criptografia-escolar",
            "scenario": "Dígito verificador de cofre numérico em gincana de matemática",
            "title": "Dígito final do código da gincana",
            "statement": (
                "Para destravar o baú final de uma gincana matemática em Aracaju, a equipe precisa descobrir o algarismo das unidades "
                "do número inteiro $K = 7^{43} + 3^{41}$. Qual é esse algarismo?"
            ),
            "options": [("A", "$2$"), ("B", "$4$"), ("C", "$6$"), ("D", "$8$"), ("E", "$0$")],
            "hint": "Observe que os algarismos das unidades das potências de $7$ e de $3$ se repetem em ciclos de comprimento $4$.",
            "solution": (
                "As potências de $7$ terminam ciclicamente em $7, 9, 3, 1$ (período $4$). "
                "Como $43 = 4 \\cdot 10 + 3$, $7^{43}$ termina em $3$. "
                "Já as potências de $3$ terminam ciclicamente em $3, 9, 7, 1$ (período $4$). "
                "Como $41 = 4 \\cdot 10 + 1$, $3^{41}$ termina em $3$. "
                "Somando os algarismos finais, obtemos $3 + 3 = 6$."
            ),
            "proof": (
                "u = (pow(7, 43, 10) + pow(3, 41, 10)) % 10\n"
                "assert u == 6\n"
                "print(u)\n"
            ),
            "expected": "6",
            "card": (
                "Encontrar algarismo das unidades de soma de potências grandes",
                "Periodicidade de potências módulo 10",
                "Soma de duas potências com bases 7 e 3 e expoentes inteiros",
                "Algarismo das unidades da soma",
                "Enquadrar como desafio de dígito verificador em gincana de Aracaju",
                False, None,
            ),
        },
        # 09 - D (SVG)
        {
            "idx": 9,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q16",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "quadrado-inscrito-semicirculo",
            "difficulty": "dificil",
            "correct": "D",
            "domain": "artesanato-regional",
            "scenario": "Bandeira vitral semicircular em casarão histórico de São Luís",
            "title": "Vitral quadrado no arco semicircular",
            "statement": (
                "A bandeira de vidro sobre a porta de um casarão histórico tem formato de semicírculo de centro $O$ e raio $r = 10\\text{ cm}$. "
                "Em seu interior, um vitral quadrado de lado $x$ está inscrito com sua base apoiada sobre o diâmetro e seus dois vértices superiores "
                "tocando o arco circular, conforme ilustrado. Quanto mede a superfície ocupada por esse vitral quadrado?"
            ),
            "options": [
                ("A", "$50\\text{ cm}^2$"),
                ("B", "$64\\text{ cm}^2$"),
                ("C", "$72\\text{ cm}^2$"),
                ("D", "$80\\text{ cm}^2$"),
                ("E", "$90\\text{ cm}^2$"),
            ],
            "hint": "Ligue o centro $O$ a um vértice superior do quadrado e aplique o teorema de Pitágoras no triângulo retângulo formado.",
            "solution": (
                "Por simetria, o centro $O$ coincide com o ponto médio da base do quadrado. "
                "Ligando $O$ ao vértice superior direito do quadrado, formamos um triângulo retângulo de catetos $\\frac{x}{2}$ e $x$ "
                "e hipotenusa igual ao raio $r = 10\\text{ cm}$. "
                "Pelo teorema de Pitágoras: $x^2 + \\left(\\frac{x}{2}\\right)^2 = 10^2 \\implies \\frac{5}{4}x^2 = 100 \\implies x^2 = 80$. "
                "Como a superfície do quadrado é justamente $x^2$, obtemos $80\\text{ cm}^2$."
            ),
            "proof": (
                "import sympy as sp\n"
                "x = sp.Symbol('x', positive=True)\n"
                "sol = sp.solve(x**2 + (x/2)**2 - 10**2, x)[0]\n"
                "area = sp.simplify(sol**2)\n"
                "assert area == 80\n"
                "print(area)\n"
            ),
            "expected": "80",
            "figure": ("mandacaru_b10_q09_semicirculo.svg", "Semicírculo de centro O e raio r = 10 cm contendo quadrado inscrito de lado x apoiado no diâmetro."),
            "card": (
                "Determinar área de quadrado inscrito em semicírculo",
                "Simetria axial e teorema de Pitágoras ligando centro ao vértice superior",
                "Raio numérico do semicírculo e condição de inscrição",
                "Área do quadrado inscrito",
                "Contextualizar em vitral semicircular de casarão histórico",
                True, "quadrado_em_semicirculo",
            ),
        },
        # 10 - E
        {
            "idx": 10,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q17",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "circunferencias-tangentes",
            "difficulty": "dificil",
            "correct": "E",
            "domain": "mecanica-artesanal",
            "scenario": "Polias circulares tangentes apoiadas sobre bancada horizontal em oficina",
            "title": "Distância entre pontos de apoio das polias",
            "statement": (
                "Duas polias circulares planas, de raios $R = 9\\text{ cm}$ e $r = 4\\text{ cm}$, estão apoiadas sobre uma mesma bancada horizontal plana "
                "e encostam-se externamente uma na outra. Qual é a distância, medida ao longo da bancada, entre os dois pontos de contato das polias com o plano?"
            ),
            "options": [("A", "$10\\text{ cm}$"), ("B", "$10{,}5\\text{ cm}$"), ("C", "$11\\text{ cm}$"), ("D", "$11{,}5\\text{ cm}$"), ("E", "$12\\text{ cm}$")],
            "hint": "Forme um triângulo retângulo cuja hipotenusa liga os centros das polias ($R + r$) e um cateto é a diferença dos raios ($R - r$).",
            "solution": (
                "A distância entre os centros das polias tangentes externamente é $R + r = 9 + 4 = 13\\text{ cm}$. "
                "A diferença vertical entre os centros é $R - r = 9 - 4 = 5\\text{ cm}$. "
                "Chamando de $d$ a distância horizontal entre os pontos de tangência na bancada, temos pelo teorema de Pitágoras: "
                "$d^2 + (R - r)^2 = (R + r)^2 \\implies d^2 + 5^2 = 13^2 \\implies d^2 = 169 - 25 = 144 \\implies d = 12\\text{ cm}$."
            ),
            "proof": (
                "import math\n"
                "d = int(round(math.sqrt((9 + 4)**2 - (9 - 4)**2)))\n"
                "assert d == 12\n"
                "print(d)\n"
            ),
            "expected": "12",
            "card": (
                "Calcular segmento tangente comum externo a duas circunferências tangentes",
                "Teorema de Pitágoras aplicado ao trapézio retângulo dos raios ($d = 2\\sqrt{Rr}$)",
                "Dois raios quadrados perfeitos de circunferências tangentes externamente",
                "Distância entre os pontos de tangência na reta comum",
                "Ambientar em duas polias circulares sobre bancada horizontal",
                False, None,
            ),
        },
        # 11 - A
        {
            "idx": 11,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q18",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "logica",
            "subtopic": "invariantes-e-torneios",
            "difficulty": "dificil",
            "correct": "A",
            "domain": "esportes-escolares",
            "scenario": "Torneio interescolar de xadrez no Cariri cearense",
            "title": "Empates no torneio de xadrez",
            "statement": (
                "Cinco escolas do Cariri disputaram um torneio de xadrez no qual cada escola enfrentou cada uma das outras exatamente uma vez. "
                "O regulamento atribui $3$ pontos por vitória, $1$ ponto para cada equipe em caso de empate e $0$ ponto por derrota. "
                "Ao término da competição, somando-se as pontuações finais das cinco escolas, obteve-se um total de $26$ pontos. "
                "Quantas partidas desse torneio terminaram empatadas?"
            ),
            "options": [("A", "$4$"), ("B", "$2$"), ("C", "$3$"), ("D", "$5$"), ("E", "$6$")],
            "hint": "Calcule primeiro o total de partidas disputadas e observe quantos pontos cada resultado distribui na soma geral.",
            "solution": (
                "Com $5$ escolas jogando todos contra todos em turno único, o total de partidas é $\\binom{5}{2} = \\frac{5 \\cdot 4}{2} = 10$. "
                "Cada partida com vencedor distribui $3 + 0 = 3$ pontos na soma geral, enquanto cada empate distribui $1 + 1 = 2$ pontos. "
                "Sendo $e$ o número de empates, temos $3(10 - e) + 2e = 26 \\implies 30 - e = 26 \\implies e = 4$ empates."
            ),
            "proof": (
                "import math\n"
                "jogos = math.comb(5, 2)\n"
                "e = 3 * jogos - 26\n"
                "assert e == 4\n"
                "print(e)\n"
            ),
            "expected": "4",
            "card": (
                "Determinar número de empates em torneio pela contagem dupla de pontos",
                "Invariante de soma de pontos em grafo completo $K_5$",
                "Número de participantes, regra de pontuação (3/1/0) e soma global de pontos",
                "Quantidade de partidas empatadas",
                "Contextualizar em torneio interescolar de xadrez no Cariri",
                False, None,
            ),
        },
        # 12 - B
        {
            "idx": 12,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q19",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "hexagono-regular-e-areas",
            "difficulty": "dificil",
            "correct": "B",
            "domain": "arquitetura-historica",
            "scenario": "Rosácea hexagonal em igreja histórica de Olinda",
            "title": "Triângulo inscrito na rosácea hexagonal",
            "statement": (
                "Uma rosácea em formato de hexágono regular de lado $6\\text{ cm}$ teve três de seus vértices alternados ligados por segmentos retos, "
                "delimitando um triângulo equilátero interno colorido de azul. Qual é a medida da área desse triângulo azul?"
            ),
            "options": [
                ("A", "$18\\sqrt{3}\\text{ cm}^2$"),
                ("B", "$27\\sqrt{3}\\text{ cm}^2$"),
                ("C", "$36\\sqrt{3}\\text{ cm}^2$"),
                ("D", "$45\\sqrt{3}\\text{ cm}^2$"),
                ("E", "$54\\sqrt{3}\\text{ cm}^2$"),
            ],
            "hint": "O triângulo formado pelos vértices alternados ocupa exatamente metade da área do hexágono regular.",
            "solution": (
                "Um hexágono regular de lado $\\ell = 6\\text{ cm}$ pode ser dividido em $6$ triângulos equiláteros de lado $6\\text{ cm}$, "
                "totalizando área $A_{\\text{hex}} = 6 \\cdot \\frac{6^2\\sqrt{3}}{4} = 54\\sqrt{3}\\text{ cm}^2$. "
                "Cada um dos três triângulos externos cortados tem ângulo interno de $120^\\circ$ e área igual à de um dos triângulos equiláteros centrais. "
                "Logo, o triângulo inscrito tem exatamente metade da área do hexágono: $A_{\\text{tri}} = \\frac{54\\sqrt{3}}{2} = 27\\sqrt{3}\\text{ cm}^2$."
            ),
            "proof": (
                "import sympy as sp\n"
                "l = 6\n"
                "a_hex = 6 * (l**2 * sp.sqrt(3) / 4)\n"
                "a_tri = sp.simplify(a_hex / 2)\n"
                "assert a_tri == 27 * sp.sqrt(3)\n"
                "print(a_tri)\n"
            ),
            "expected": "27*sqrt(3)",
            "card": (
                "Calcular área de triângulo equilátero formado por vértices alternados de hexágono regular",
                "Decomposição em triângulos equiláteros congruentes e razão de áreas 1/2",
                "Comprimento do lado de um hexágono regular",
                "Área exata em função de raiz quadrada de 3",
                "Contextualizar em rosácea geométrica de arquitetura histórica",
                False, None,
            ),
        },
        # 13 - C
        {
            "idx": 13,
            "ref": "mandacaru:2025:On-line:Zumbi dos Palmares:Q20",
            "level": "Zumbi dos Palmares",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "volume-cilindro-e-esfera",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "recursos-hidricos",
            "scenario": "Teste de deslocamento de água em tanque cilíndrico de laboratório escolar",
            "title": "Elevação do nível na cisterna cilíndrica",
            "statement": (
                "Um reservatório cilíndrico reto, de raio interno igual a $8\\text{ dm}$, contém água suficiente para submergir completamente "
                "uma esfera metálica maciça de raio $6\\text{ dm}$ sem que haja transbordamento. "
                "Ao mergulhar totalmente essa esfera no reservatório, de quantos decímetros o nível da água se eleva?"
            ),
            "options": [("A", "$3{,}0\\text{ dm}$"), ("B", "$3{,}6\\text{ dm}$"), ("C", "$4{,}5\\text{ dm}$"), ("D", "$5{,}2\\text{ dm}$"), ("E", "$6{,}0\\text{ dm}$")],
            "hint": "Iguale o volume da esfera ao volume do cilindro correspondente à elevação $\\Delta h$ da água.",
            "solution": (
                "O volume deslocado de água coincide com o volume da esfera: "
                "$V_{\\text{esf}} = \\frac{4}{3}\\pi r^3 = \\frac{4}{3}\\pi \\cdot 6^3 = 288\\pi\\text{ dm}^3$. "
                "A área da base do reservatório cilíndrico é $A_b = \\pi R^2 = \\pi \\cdot 8^2 = 64\\pi\\text{ dm}^2$. "
                "Assim, a elevação do nível é $\\Delta h = \\frac{288\\pi}{64\\pi} = \\frac{9}{2} = 4{,}5\\text{ dm}$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "dh = Fraction(4 * 6**3, 3 * 8**2)\n"
                "assert dh == Fraction(9, 2)\n"
                "print(f'{float(dh):.1f}')\n"
            ),
            "expected": "4.5",
            "card": (
                "Calcular elevação do nível de líquido por imersão total de esfera em cilindro",
                "Princípio de Arquimedes para volume deslocado ($V_{\\text{esf}} = \\pi R^2 \\Delta h$)",
                "Raio interno do cilindro e raio da esfera maciça",
                "Variação de altura da coluna de água",
                "Ambientar em experimento com reservatório cilíndrico de laboratório",
                False, None,
            ),
        },
        # 14 - D
        {
            "idx": 14,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q01",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "contagem-em-fila",
            "difficulty": "facil",
            "correct": "D",
            "domain": "cotidiano-escolar",
            "scenario": "Fila de crianças no parquinho de Sobral para o escorregador",
            "title": "A fila do escorregador",
            "statement": (
                "Na hora do recreio em uma escola de Sobral, as crianças formaram uma fila indiana para brincar no escorregador. "
                "Contando da frente para trás, Ana é a $4^\\text{a}$ criança da fila; contando de trás para frente, ela é a $7^\\text{a}$. "
                "Quantas crianças estão nessa fila?"
            ),
            "options": [("A", "$8$"), ("B", "$9$"), ("C", "$11$"), ("D", "$10$"), ("E", "$12$")],
            "hint": "Cuidado para não contar Ana duas vezes ao somar as duas posições.",
            "solution": (
                "Há $3$ crianças na frente de Ana e $6$ crianças atrás dela. "
                "Somando com a própria Ana, temos $3 + 1 + 6 = 10$ crianças (ou simplesmente $4 + 7 - 1 = 10$)."
            ),
            "proof": (
                "total = 4 + 7 - 1\n"
                "assert total == 10\n"
                "print(total)\n"
            ),
            "expected": "10",
            "card": (
                "Calcular tamanho de fila linear a partir das posições direta e inversa de um elemento",
                "Princípio da inclusão-exclusão elementar em sequência linear",
                "Ordem a partir do início e ordem a partir do fim",
                "Quantidade total de elementos na fila",
                "Contextualizar em fila de recreio escolar em Sobral",
                False, None,
            ),
        },
        # 15 - E (SVG)
        {
            "idx": 15,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q02",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "contagem-em-malha",
            "difficulty": "facil",
            "correct": "E",
            "domain": "arte-escolar",
            "scenario": "Mosaico de cacto feito com ladrilhos pintados no pátio da escola",
            "title": "Ladrilhos do mosaico no pátio",
            "statement": (
                "Os estudantes do $5^\\circ$ ano pintaram um desenho de cacto no piso quadriculado do pátio escolar, "
                "como mostrado na figura abaixo. Quantos ladrilhos verdes foram pintados ao todo?"
            ),
            "options": [("A", "$10$"), ("B", "$11$"), ("C", "$12$"), ("D", "$14$"), ("E", "$13$")],
            "hint": "Conte os ladrilhos verdes linha por linha, de cima para baixo, e some os resultados.",
            "solution": (
                "Contando os quadradinhos verdes de cima para baixo por linha, temos: "
                "$1$ na primeira linha, $5$ na segunda, $3$ na terceira, $3$ na quarta e $1$ na quinta. "
                "Somando tudo: $1 + 5 + 3 + 3 + 1 = 13$ ladrilhos verdes."
            ),
            "proof": (
                "rows = [1, 5, 3, 3, 1]\n"
                "assert sum(rows) == 13\n"
                "print(sum(rows))\n"
            ),
            "expected": "13",
            "figure": ("mandacaru_b10_q15_mosaico.svg", "Malha quadriculada 5 por 7 contendo um mosaico simétrico em verde com 13 quadradinhos pintados."),
            "card": (
                "Contar área em unidades quadradas numa malha quadriculada",
                "Contagem organizada por linhas de células preenchidas",
                "Figura simétrica desenhada sobre malha 5x7",
                "Total de ladrilhos pintados",
                "Usar silhueta de cacto em mosaico de pátio escolar",
                True, "malha_mosaico_cacto",
            ),
        },
        # 16 - A
        {
            "idx": 16,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q03",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "padroes-periodicos",
            "difficulty": "facil",
            "correct": "A",
            "domain": "festas-populares",
            "scenario": "Varal de bandeirinhas coloridas na festa junina da escola",
            "title": "Cores no varal de bandeirinhas",
            "statement": (
                "Para enfeitar a quadra na festa junina, a turma pendurou um varal de bandeirinhas repetindo sempre a mesma ordem de cores: "
                "amarela, azul, vermelha, verde, amarela, azul, vermelha, verde, e assim por diante. "
                "De que cor será a $29^\\text{a}$ bandeirinha desse varal?"
            ),
            "options": [("A", "Amarela"), ("B", "Azul"), ("C", "Vermelha"), ("D", "Verde"), ("E", "Branca")],
            "hint": "O padrão se repete de $4$ em $4$ bandeirinhas. Divida $29$ por $4$ e observe o resto.",
            "solution": (
                "Cada ciclo completo possui $4$ bandeirinhas. "
                "Dividindo $29$ por $4$, encontramos $7$ ciclos completos e resto $1$ ($29 = 7 \\cdot 4 + 1$). "
                "O resto $1$ indica a primeira cor do ciclo, que é a amarela."
            ),
            "proof": (
                "cores = ['Amarela', 'Azul', 'Vermelha', 'Verde']\n"
                "ans = cores[(29 - 1) % 4]\n"
                "assert ans == 'Amarela'\n"
                "print(ans)\n"
            ),
            "expected": "Amarela",
            "card": (
                "Identificar termo distante em sequência periódica de cores",
                "Divisão com resto pelo comprimento do período",
                "Ciclo de 4 cores e índice do termo procurado",
                "Cor na posição solicitada",
                "Ambientar em varal de bandeirinhas juninas",
                False, None,
            ),
        },
        # 17 - B
        {
            "idx": 17,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q04",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "perimetro-retangulo",
            "difficulty": "facil",
            "correct": "B",
            "domain": "horta-escolar",
            "scenario": "Cerca de madeira ao redor da horta retangular da escola",
            "title": "Cercando a horta da turma",
            "statement": (
                "A horta escolar de formato retangular mede $14\\text{ m}$ de comprimento por $9\\text{ m}$ de largura. "
                "Para proteger as mudas de coentro e alface, a escola vai dar uma volta completa de tela ao redor dos quatro lados da horta. "
                "Quantos metros de tela serão usados?"
            ),
            "options": [("A", "$23\\text{ m}$"), ("B", "$46\\text{ m}$"), ("C", "$52\\text{ m}$"), ("D", "$63\\text{ m}$"), ("E", "$126\\text{ m}$")],
            "hint": "Um retângulo tem dois lados medindo $14\\text{ m}$ e dois lados medindo $9\\text{ m}$.",
            "solution": (
                "A volta completa corresponde à soma dos quatro lados da horta: "
                "$14 + 9 + 14 + 9 = 2 \\cdot (14 + 9) = 2 \\cdot 23 = 46\\text{ m}$."
            ),
            "proof": (
                "p = 2 * (14 + 9)\n"
                "assert p == 46\n"
                "print(p)\n"
            ),
            "expected": "46",
            "card": (
                "Calcular perímetro de retângulo em situação prática",
                "Soma dos quatro lados de um retângulo ($2(a+b)$)",
                "Comprimento e largura inteiros de uma horta retangular",
                "Comprimento da cerca ao redor",
                "Contextualizar em horta escolar de coentro e alface",
                False, None,
            ),
        },
        # 18 - C
        {
            "idx": 18,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q05",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "associacao-logica",
            "difficulty": "facil",
            "correct": "C",
            "domain": "culinaria-nordestina",
            "scenario": "Escolha de picolés de frutas regionais por três irmãos",
            "title": "Os picolés da praça",
            "statement": (
                "Três irmãos — Lucas, Bia e Pedro — compraram picolés de frutas diferentes na praça: um escolheu cajá, outro escolheu manga e o terceiro escolheu graviola. "
                "Sabemos que Lucas não gosta de manga nem de graviola, e que Bia não escolheu manga. "
                "Qual sabor Pedro escolheu?"
            ),
            "options": [("A", "Cajá"), ("B", "Graviola"), ("C", "Manga"), ("D", "Maracujá"), ("E", "Acerola")],
            "hint": "Descubra primeiro o sabor de Lucas eliminando os dois que ele não gosta.",
            "solution": (
                "Como Lucas não gosta de manga nem de graviola, ele obrigatoriamente escolheu cajá. "
                "Sobram manga e graviola para Bia e Pedro. Como Bia não escolheu manga, ela ficou com graviola. "
                "Logo, Pedro escolheu o picolé de manga."
            ),
            "proof": (
                "import itertools\n"
                "sabores = ['Caja', 'Manga', 'Graviola']\n"
                "sols = []\n"
                "for l, b, p in itertools.permutations(sabores):\n"
                "    if l not in ('Manga', 'Graviola') and b != 'Manga':\n"
                "        sols.append(p)\n"
                "assert sols == ['Manga']\n"
                "print(sols[0])\n"
            ),
            "expected": "Manga",
            "card": (
                "Associar três pessoas a três categorias distintas por eliminação",
                "Dedução lógica em tabela de correspondência 3x3",
                "Três pessoas, três sabores e duas pistas negativas",
                "Sabor associado à terceira pessoa",
                "Ambientar em escolha de picolés regionais (cajá, manga e graviola)",
                False, None,
            ),
        },
        # 19 - D
        {
            "idx": 19,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q06",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "proporcionalidade-direta",
            "difficulty": "facil",
            "correct": "D",
            "domain": "culinaria-nordestina",
            "scenario": "Compra de tapiocas recheadas na cantina da escola",
            "title": "Tapiocas da cantina",
            "statement": (
                "Na cantina da escola, $3$ tapiocas idênticas custam juntas $\\text{R\\$ } 18{,}00$. "
                "Mantendo exatamente o mesmo preço unitário, quanto pagará quem comprar $5$ dessas tapiocas?"
            ),
            "options": [
                ("A", "$\\text{R\\$ } 24{,}00$"),
                ("B", "$\\text{R\\$ } 25{,}00$"),
                ("C", "$\\text{R\\$ } 28{,}00$"),
                ("D", "$\\text{R\\$ } 30{,}00$"),
                ("E", "$\\text{R\\$ } 36{,}00$"),
            ],
            "hint": "Encontre primeiro o preço de $1$ única tapioca dividindo $18$ por $3$.",
            "solution": (
                "Cada tapioca custa $\\frac{18}{3} = 6$ reais. "
                "Portanto, $5$ tapiocas custam $5 \\times 6 = 30$ reais."
            ),
            "proof": (
                "preco = (18 // 3) * 5\n"
                "assert preco == 30\n"
                "print(preco)\n"
            ),
            "expected": "30",
            "card": (
                "Resolver problema de proporcionalidade direta via valor unitário",
                "Redução à unidade e multiplicação",
                "Preço total de 3 unidades iguais",
                "Preço total de 5 unidades",
                "Contextualizar na compra de tapiocas na cantina escolar",
                False, None,
            ),
        },
        # 20 - E (SVG)
        {
            "idx": 20,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q07",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "composicao-de-quadrados",
            "difficulty": "facil",
            "correct": "E",
            "domain": "artesanato-escolar",
            "scenario": "Faixa decorativa composta por três quadrados colados lado a lado",
            "title": "Faixa de três quadrados",
            "statement": (
                "Mariana colou $3$ quadrados de cartolina do mesmo tamanho lado a lado para fazer uma faixa retangular, "
                "conforme ilustrado abaixo. Sabendo que o contorno externo completo dessa faixa mede $40\\text{ cm}$, "
                "qual é a área total ocupada pelos três quadrados juntos?"
            ),
            "options": [
                ("A", "$45\\text{ cm}^2$"),
                ("B", "$50\\text{ cm}^2$"),
                ("C", "$60\\text{ cm}^2$"),
                ("D", "$64\\text{ cm}^2$"),
                ("E", "$75\\text{ cm}^2$"),
            ],
            "hint": "Conte quantos lados de quadrado aparecem na borda externa da faixa retangular.",
            "solution": (
                "Na borda externa da faixa aparecem $3$ lados em cima, $3$ lados embaixo, $1$ à esquerda e $1$ à direita, "
                "totalizando $8$ lados de quadrado. "
                "Logo, cada lado mede $\\frac{40}{8} = 5\\text{ cm}$. "
                "A área de um quadrado é $5 \\times 5 = 25\\text{ cm}^2$, e os $3$ quadrados juntos ocupam $3 \\times 25 = 75\\text{ cm}^2$."
            ),
            "proof": (
                "lado = 40 // 8\n"
                "area = 3 * lado * lado\n"
                "assert area == 75\n"
                "print(area)\n"
            ),
            "expected": "75",
            "figure": ("mandacaru_b10_q20_faixa.svg", "Três quadrados idênticos Q1, Q2 e Q3 alinhados lado a lado formando uma faixa retangular de contorno externo 40 cm."),
            "card": (
                "Determinar área total de composição de quadrados a partir do perímetro externo",
                "Contagem de segmentos externos na justaposição de polígonos",
                "Três quadrados congruentes alinhados e perímetro externo total",
                "Soma das áreas dos três quadrados",
                "Usar faixa decorativa de cartolina com diagrama colorido",
                True, "tres_quadrados_alinhados",
            ),
        },
        # 21 - A
        {
            "idx": 21,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q08",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "equacao-do-primeiro-grau",
            "difficulty": "medio",
            "correct": "A",
            "domain": "leitura-infantil",
            "scenario": "Feira de livros e gibis infantis em Teresina",
            "title": "Gibis e livro na feira",
            "statement": (
                "Em uma feira literária infantil em Teresina, $2$ gibis iguais e $1$ livro ilustrado custam juntos $\\text{R\\$ } 34{,}00$. "
                "Sabendo que o livro ilustrado custa $\\text{R\\$ } 10{,}00$ a mais do que cada gibi, qual é o preço de um gibi?"
            ),
            "options": [
                ("A", "$\\text{R\\$ } 8{,}00$"),
                ("B", "$\\text{R\\$ } 9{,}00$"),
                ("C", "$\\text{R\\$ } 10{,}00$"),
                ("D", "$\\text{R\\$ } 12{,}00$"),
                ("E", "$\\text{R\\$ } 14{,}00$"),
            ],
            "hint": "Retire os $\\text{R\\$ } 10{,}00$ extras do livro para descobrir quanto custariam $3$ gibis iguais.",
            "solution": (
                "Seja $g$ o preço de um gibi. O livro custa $g + 10$. "
                "Pelo enunciado: $2g + (g + 10) = 34 \\implies 3g + 10 = 34 \\implies 3g = 24 \\implies g = 8$. "
                "Assim, cada gibi custa $\\text{R\\$ } 8{,}00$."
            ),
            "proof": (
                "import sympy as sp\n"
                "g = sp.Symbol('g')\n"
                "sol = sp.solve(2*g + (g + 10) - 34, g)[0]\n"
                "assert sol == 8\n"
                "print(sol)\n"
            ),
            "expected": "8",
            "card": (
                "Modelar sistema linear elementar com diferença fixa entre dois itens",
                "Substituição algébrica em equação do 1º grau",
                "Custo total de 2 itens iguais mais 1 item mais caro e diferença de preço",
                "Preço unitário do item mais barato",
                "Ambientar em feira literária infantil em Teresina",
                False, None,
            ),
        },
        # 22 - B
        {
            "idx": 22,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q09",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "probabilidade-estatistica",
            "subtopic": "probabilidade-classica",
            "difficulty": "medio",
            "correct": "B",
            "domain": "jogos-escolares",
            "scenario": "Sorteio de bolinhas coloridas em gincana escolar",
            "title": "Sorteio na urna da gincana",
            "statement": (
                "Para sortear a ordem das equipes em uma gincana, a professora colocou dentro de uma caixa opaca "
                "$6$ bolinhas amarelas, $9$ bolinhas azuis e $5$ bolinhas verdes, todas do mesmo tamanho. "
                "Ao retirar uma bolinha ao acaso sem olhar, qual fração irredutível representa a chance de sair uma bolinha amarela?"
            ),
            "options": [
                ("A", "$\\dfrac{1}{4}$"),
                ("B", "$\\dfrac{3}{10}$"),
                ("C", "$\\dfrac{2}{5}$"),
                ("D", "$\\dfrac{3}{5}$"),
                ("E", "$\\dfrac{9}{20}$"),
            ],
            "hint": "Some todas as bolinhas da caixa para achar o total de casos possíveis e simplifique a fração final.",
            "solution": (
                "O total de bolinhas na caixa é $6 + 9 + 5 = 20$. "
                "Como há $6$ bolinhas amarelas, a probabilidade de sortear uma amarela é "
                "$\\frac{6}{20} = \\frac{3}{10}$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "p = Fraction(6, 6 + 9 + 5)\n"
                "assert p == Fraction(3, 10)\n"
                "print(p)\n"
            ),
            "expected": "3/10",
            "card": (
                "Calcular probabilidade clássica e expressar como fração irredutível",
                "Razão entre casos favoráveis e espaço amostral equiprovável",
                "Quantidades de bolinhas de três cores em uma urna",
                "Fração irredutível da probabilidade de uma cor específica",
                "Ambientar em sorteio de gincana escolar",
                False, None,
            ),
        },
        # 23 - C
        {
            "idx": 23,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q10",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "principio-multiplicativo",
            "difficulty": "medio",
            "correct": "C",
            "domain": "culinaria-nordestina",
            "scenario": "Combinação de sucos regionais e bolos no lanche escolar em Maceió",
            "title": "Combinações de lanche no recreio",
            "statement": (
                "Na lanchonete de uma escola em Maceió, Sofia quer montar um lanche escolhendo exatamente $1$ suco natural "
                "entre $4$ sabores (caju, acerola, goiaba ou umbu) e $1$ fatia de bolo entre $3$ opções (milho, macaxeira ou chocolate). "
                "De quantas maneiras diferentes Sofia pode montar seu lanche?"
            ),
            "options": [("A", "$7$"), ("B", "$9$"), ("C", "$12$"), ("D", "$14$"), ("E", "$16$")],
            "hint": "Para cada um dos $4$ sabores de suco, há $3$ escolhas possíveis de bolo.",
            "solution": (
                "Pelo princípio fundamental da contagem, basta multiplicar o número de opções de cada escolha independente: "
                "$4 \\times 3 = 12$ combinações diferentes."
            ),
            "proof": (
                "comb = 4 * 3\n"
                "assert comb == 12\n"
                "print(comb)\n"
            ),
            "expected": "12",
            "card": (
                "Contar pares ordenados via princípio fundamental da contagem",
                "Produto cartesiano de dois conjuntos independentes",
                "4 opções na primeira escolha e 3 na segunda",
                "Total de combinações distintas",
                "Contextualizar em lanche de sucos nordestinos e bolos em Maceió",
                False, None,
            ),
        },
        # 24 - D
        {
            "idx": 24,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q11",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "arranjos-simples",
            "difficulty": "medio",
            "correct": "D",
            "domain": "jogos-numericos",
            "scenario": "Cartões numerados com algarismos ímpares em oficina de matemática",
            "title": "Senhas com cartões ímpares",
            "statement": (
                "Em uma oficina de jogos matemáticos, cada aluno recebeu cinco cartões marcados com os algarismos "
                "$1$, $3$, $5$, $7$ e $9$. Escolhendo dois cartões distintos e colocando-os lado a lado, "
                "quantos números naturais diferentes de dois algarismos podem ser formados?"
            ),
            "options": [("A", "$10$"), ("B", "$15$"), ("C", "$16$"), ("D", "$20$"), ("E", "$25$")],
            "hint": "Há $5$ opções para o algarismo das dezenas e, sem repetir cartão, $4$ opções para as unidades.",
            "solution": (
                "Para o algarismo das dezenas podemos escolher qualquer um dos $5$ cartões. "
                "Como os algarismos devem ser distintos, restam $4$ cartões disponíveis para o algarismo das unidades. "
                "Logo, podem ser formados $5 \\times 4 = 20$ números distintos."
            ),
            "proof": (
                "import itertools\n"
                "nums = list(itertools.permutations([1, 3, 5, 7, 9], 2))\n"
                "assert len(nums) == 20\n"
                "print(len(nums))\n"
            ),
            "expected": "20",
            "card": (
                "Contar números de dois algarismos distintos a partir de conjunto de dígitos",
                "Arranjo simples $A_{5,2} = 5 \\cdot 4$",
                "Cinco dígitos não nulos distintos sem repetição",
                "Quantidade de numerais de dois dígitos",
                "Ambientar em oficina escolar com cartões de dígitos ímpares",
                False, None,
            ),
        },
        # 25 - E
        {
            "idx": 25,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q12",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "operacoes-inversas",
            "difficulty": "medio",
            "correct": "E",
            "domain": "transporte-escolar",
            "scenario": "Trajeto de ônibus escolar com embarques e desembarques em Natal",
            "title": "Passageiros no ônibus escolar",
            "statement": (
                "Um ônibus escolar saiu da garagem em Natal levando certo grupo de estudantes. "
                "Na primeira parada, subiram $9$ estudantes e desceram $4$. Na segunda parada, subiram $6$ estudantes e desceram $8$, "
                "passando o ônibus a seguir viagem com exatamente $27$ estudantes a bordo. "
                "Quantos estudantes estavam no ônibus antes da primeira parada?"
            ),
            "options": [("A", "$18$"), ("B", "$20$"), ("C", "$21$"), ("D", "$22$"), ("E", "$24$")],
            "hint": "Calcule o saldo líquido de estudantes que entraram e saíram nas duas paradas juntas.",
            "solution": (
                "Seja $x$ a quantidade inicial de estudantes. "
                "Após as duas paradas, temos $x + 9 - 4 + 6 - 8 = 27$, ou seja, $x + 3 = 27$. "
                "Subtraindo $3$ de ambos os lados, encontramos $x = 24$ estudantes."
            ),
            "proof": (
                "import sympy as sp\n"
                "x = sp.Symbol('x')\n"
                "sol = sp.solve(x + 9 - 4 + 6 - 8 - 27, x)[0]\n"
                "assert sol == 24\n"
                "print(sol)\n"
            ),
            "expected": "24",
            "card": (
                "Determinar estado inicial a partir de balanço de acréscimos e decréscimos",
                "Equação aditiva linear / operações inversas",
                "Duas etapas de entradas e saídas e quantidade final",
                "Quantidade inicial antes da primeira etapa",
                "Contextualizar em trajeto de ônibus escolar em Natal",
                False, None,
            ),
        },
    ]

    cards = []
    candidates = []
    for it in items:
        cid = f"{BATCH_ID}_q{it['idx']:02d}"
        skill, mech, given, asked, inv, req_fig, fig_arch = it["card"]
        cards.append(
            AbstractCard(
                officialRefId=it["ref"],
                olympiad="mandacaru",
                area="matematica",
                targetLevel=it["level"],
                targetPhase=it["phase"],
                targetType="multipla_escolha",
                topic=it["topic"],
                subtopic=it["subtopic"],
                difficulty=it["difficulty"],
                coreSkill=skill,
                mathematicalOrScientificMechanism=mech,
                givenStructure=given,
                askedStructure=asked,
                inversionDirective=inv,
                requiresFigure=req_fig,
                figureArchetype=fig_arch or "",
                visualStyle="ilustracao_contextualizada",
                abstractionProfile="contextualizado_cultural",
                sourceKind="metadata_only",
                createdAt=now_iso,
            ).model_dump()
        )

        fig_obj = None
        if "figure" in it:
            fname, alt = it["figure"]
            fig_obj = QuestionFigure(url=f"/figures/{fname}", alt=alt, caption="")

        payload = AuthorQuestionPayload(
            title=it["title"],
            statement=it["statement"],
            olympiad="mandacaru",
            level=it["level"],
            topic=it["topic"],
            subtopic=it["subtopic"],
            competency="",
            difficulty=it["difficulty"],
            type="multipla_escolha",
            options=[QuestionOption(label=l, text=t) for l, t in it["options"]],
            correctOption=it["correct"],
            hint=it["hint"],
            authorSolution=it["solution"],
            figure=fig_obj,
            isOriginal=True,
            sourceNote="Questão autoral PreparOlímpia.",
            published=True,
        )

        candidates.append(
            StagedCandidate(
                candidateId=cid,
                officialRefId=it["ref"],
                batchId=BATCH_ID,
                contextDomain=it["domain"],
                contextScenario=it["scenario"],
                question=payload,
                proofCode=it["proof"],
                proofExpectedAnswer=it["expected"],
                figureSpec={"file": it["figure"][0]} if "figure" in it else None,
                createdAt=now_iso,
            ).model_dump()
        )

    CARDS_PATH.write_text(json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8")
    (STAGING_DIR / "candidates.json").write_text(
        json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Built {BATCH_ID}: {len(candidates)} candidates, {len(svg_files)} SVGs")


if __name__ == "__main__":
    build_batch()
