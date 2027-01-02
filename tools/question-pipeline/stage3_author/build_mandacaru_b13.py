"""Batch builder: mandacaru_b13 (25 questões autorais — Zumbi dos Palmares & Cajuína)."""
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

BATCH_ID = "mandacaru_b13"
WORK_DIR = PIPELINE_ROOT.parents[1] / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"

T = THEMES["mandacaru_nordeste"]


def make_svg_rampa_trapezio() -> str:
    svg = EditorialSvg(540, 310, aria_label="Rampa lateral em trapézio retângulo com bases 14 m e 6 m e altura 6 m", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 282, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Perfil lateral da rampa de acesso", size=14, weight="700", anchor="middle", fill=T["ink"])

    # Scale: 1 m = 22 px. Base 14 m -> 308 px, Top 6 m -> 132 px, Height 6 m -> 132 px
    x0, y_bot = 116, 240
    pts = [(x0, y_bot), (x0 + 308, y_bot), (x0 + 132, y_bot - 132), (x0, y_bot - 132)]
    svg.polygon(pts, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.6)
    svg.line(x0 + 132, y_bot - 132, x0 + 132, y_bot, stroke=T["sky"], stroke_width=2.0, dash="6,4")
    svg.rect(x0, y_bot - 14, 14, 14, fill="none", stroke=T["ink"], stroke_width=1.8)

    svg.text(x0 + 66, y_bot - 144, "6 m", size=13, weight="700", anchor="middle", fill=T["terracotta"])
    svg.text(x0 + 154, y_bot + 22, "14 m", size=13, weight="700", anchor="middle", fill=T["ink"])
    svg.text(x0 - 14, y_bot - 64, "6 m", size=13, weight="700", anchor="end", fill=T["sky"])
    svg.text(x0 + 236, y_bot - 78, "d", size=15, weight="700", anchor="start", fill=T["crimson"])
    svg.text(270, 282, "Parede esquerda perpendicular à base horizontal", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_retangulo_diag() -> str:
    svg = EditorialSvg(540, 300, aria_label="Retângulo de 15 cm por 8 cm com diagonal traçada", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 272, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Moldura retangular com haste diagonal", size=14, weight="700", anchor="middle", fill=T["ink"])

    w, h = 285, 152
    x0, y0 = 270 - w / 2, 76
    svg.rect(x0, y0, w, h, fill=T["sky_soft"], stroke=T["sky"], stroke_width=2.6)
    svg.line(x0, y0 + h, x0 + w, y0, stroke=T["crimson"], stroke_width=2.8)
    svg.rect(x0 + w - 14, y0 + h - 14, 14, 14, fill="none", stroke=T["ink"], stroke_width=1.8)

    svg.text(270, y0 + h + 24, "15 cm", size=14, weight="700", anchor="middle", fill=T["ink"])
    svg.text(x0 + w + 16, y0 + h / 2 + 4, "8 cm", size=14, weight="700", anchor="start", fill=T["ink"])
    svg.text(260, y0 + h / 2 - 12, "D", size=15, weight="700", anchor="end", fill=T["crimson"])
    return svg.render()


def make_svg_cone_chapeu() -> str:
    svg = EditorialSvg(540, 320, aria_label="Cone circular reto de raio 5 cm e altura 12 cm", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Chapéu cônico de festa junina (cone reto)", size=14, weight="700", anchor="middle", fill=T["ink"])

    apex = (270, 74)
    cx, cy = 270, 240
    rx, ry = 82, 22
    svg.polygon([apex, (cx - rx, cy), (cx + rx, cy)], fill=T["sun_soft"], stroke="none")
    svg.ellipse(cx, cy, rx, ry, fill=T["cactus_soft"], stroke=T["terracotta"], stroke_width=2.4)
    svg.line(apex[0], apex[1], cx - rx, cy, stroke=T["terracotta"], stroke_width=2.6)
    svg.line(apex[0], apex[1], cx + rx, cy, stroke=T["terracotta"], stroke_width=2.6)
    # Height and radius dashed
    svg.line(apex[0], apex[1], cx, cy, stroke=T["sky"], stroke_width=2.0, dash="6,4")
    svg.line(cx, cy, cx + rx, cy, stroke=T["crimson"], stroke_width=2.0, dash="5,3")
    svg.circle(cx, cy, 3.5, fill=T["ink"], stroke="none")

    svg.text(cx - 12, 165, "h = 12 cm", size=13, weight="700", anchor="end", fill=T["sky"])
    svg.text(cx + 42, cy + 36, "r = 5 cm", size=13, weight="700", anchor="middle", fill=T["crimson"])
    svg.text(cx + 62, 152, "g", size=15, weight="700", anchor="start", fill=T["terracotta"])
    return svg.render()


def make_svg_escadinha() -> str:
    svg = EditorialSvg(540, 310, aria_label="Escadinha de bloquinhos com alturas 1, 2, 3 e 4 quadradinhos", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 282, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Escadinha montada com bloquinhos quadrados", size=14, weight="700", anchor="middle", fill=T["ink"])

    s = 44
    x0 = 270 - 2 * s
    y_bot = 250
    fills = [T["sun_soft"], T["cactus_soft"], T["sky_soft"], T["terracotta_soft"]]
    for col in range(4):
        height = col + 1
        for row in range(height):
            x = x0 + col * s
            y = y_bot - (row + 1) * s
            svg.rect(x, y, s, s, fill=fills[col], stroke=T["ink"], stroke_width=2.0)

    svg.text(270, 280, "Quatro colunas com 1, 2, 3 e 4 bloquinhos de altura", size=12, weight="600", anchor="middle", fill=T["muted"])
    return svg.render()


def build_batch() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)

    svg_files = {
        "mandacaru_b13_q01_rampa.svg": make_svg_rampa_trapezio(),
        "mandacaru_b13_q08_retangulo.svg": make_svg_retangulo_diag(),
        "mandacaru_b13_q14_cone.svg": make_svg_cone_chapeu(),
        "mandacaru_b13_q20_escadinha.svg": make_svg_escadinha(),
    }
    for fname, content in svg_files.items():
        (FIGURES_DIR / fname).write_text(content, encoding="utf-8")

    items = [
        # 01 - A (SVG)
        {
            "idx": 1,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q03",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "trapezio-retangulo",
            "difficulty": "facil",
            "correct": "A",
            "domain": "acessibilidade-urbana",
            "scenario": "Rampa de acesso lateral em trapézio retângulo no ginásio escolar",
            "title": "Comprimento da rampa inclinada",
            "statement": (
                "O perfil lateral de uma plataforma de acesso tem formato de trapézio retângulo com base inferior de $14\\text{ m}$, "
                "patamar superior horizontal de $6\\text{ m}$ e altura vertical de $6\\text{ m}$, conforme o diagrama. "
                "Qual é o comprimento $d$ do trecho inclinado dessa rampa?"
            ),
            "options": [("A", "$10\\text{ m}$"), ("B", "$8\\text{ m}$"), ("C", "$9\\text{ m}$"), ("D", "$11\\text{ m}$"), ("E", "$12\\text{ m}$")],
            "hint": "Baixe uma linha vertical do fim do patamar superior até a base para formar um triângulo retângulo de catetos $6\\text{ m}$ e $8\\text{ m}$.",
            "solution": (
                "Projetando o patamar superior sobre a base, sobra à direita um segmento horizontal de $14 - 6 = 8\\text{ m}$. "
                "No triângulo retângulo formado à direita, temos catetos $6\\text{ m}$ e $8\\text{ m}$, donde "
                "$d = \\sqrt{6^2 + 8^2} = \\sqrt{100} = 10\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "d = int(math.hypot(14 - 6, 6))\n"
                "assert d == 10\n"
                "RESULT = str(d)\n"
            ),
            "expected": "10",
            "figure": ("mandacaru_b13_q01_rampa.svg", "Trapézio retângulo com base inferior 14 m, base superior 6 m, altura 6 m e lado inclinado d."),
            "card": (
                "Determinar lado oblíquo de trapézio retângulo pelo teorema de Pitágoras",
                "Decomposição em quadrado e triângulo retângulo (6-8-10)",
                "Bases 14 m e 6 m e altura perpendicular 6 m",
                "Medida do lado inclinado d",
                "Contextualizar em perfil de rampa de acessibilidade",
                True, "trapezio_retangulo_rampa",
            ),
        },
        # 02 - B
        {
            "idx": 2,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q04",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "ponto-medio-cartesiano",
            "difficulty": "facil",
            "correct": "B",
            "domain": "telecomunicacoes",
            "scenario": "Instalação de repetidora de sinal no ponto médio entre duas torres",
            "title": "Coordenadas da repetidora central",
            "statement": (
                "Em um mapa cartesiano de uma região agrícola, duas torres de rádio ocupam os pontos $P(4, 10)$ e $Q(12, 18)$. "
                "Uma antena repetidora será instalada exatamente no ponto médio $M(x_M, y_M)$ do segmento $PQ$. "
                "Quanto resulta a adição $x_M + y_M$?"
            ),
            "options": [("A", "$20$"), ("B", "$22$"), ("C", "$24$"), ("D", "$26$"), ("E", "$28$")],
            "hint": "As coordenadas do ponto médio são as médias aritméticas das abscissas e das ordenadas de $P$ e $Q$.",
            "solution": (
                "Calculando o ponto médio: $x_M = \\frac{4 + 12}{2} = 8$ e $y_M = \\frac{10 + 18}{2} = 14$. "
                "Somando as coordenadas, obtemos $x_M + y_M = 8 + 14 = 22$."
            ),
            "proof": (
                "xm = (4 + 12) // 2\n"
                "ym = (10 + 18) // 2\n"
                "assert xm + ym == 22\n"
                "RESULT = str(xm + ym)\n"
            ),
            "expected": "22",
            "card": (
                "Calcular ponto médio de segmento no plano cartesiano",
                "Média aritmética coordenada a coordenada de dois pontos",
                "Extremos P(4, 10) e Q(12, 18)",
                "Soma das coordenadas do ponto médio",
                "Contextualizar em antena repetidora entre duas torres de rádio",
                False, None,
            ),
        },
        # 03 - C
        {
            "idx": 3,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q05",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "contagem-de-multiplos",
            "difficulty": "facil",
            "correct": "C",
            "domain": "logistica-regional",
            "scenario": "Identificação de códigos múltiplos de 7 em estoque numerado",
            "title": "Etiquetas múltiplas de 7",
            "statement": (
                "No depósito de uma cooperativa, os caixotes de frutas recebem códigos inteiros consecutivos de $31$ até $99$. "
                "Quantos desses códigos são múltiplos exatos de $7$?"
            ),
            "options": [("A", "$8$"), ("B", "$9$"), ("C", "$10$"), ("D", "$11$"), ("E", "$12$")],
            "hint": "Identifique o menor múltiplo de $7$ acima de $30$ ($35 = 7 \\cdot 5$) e o maior abaixo de $100$ ($98 = 7 \\cdot 14$).",
            "solution": (
                "Os múltiplos de $7$ no intervalo de $31$ a $99$ começam em $35 = 7 \\cdot 5$ e terminam em $98 = 7 \\cdot 14$. "
                "Portanto, há $14 - 5 + 1 = 10$ múltiplos de $7$."
            ),
            "proof": (
                "cnt = sum(1 for k in range(31, 100) if k % 7 == 0)\n"
                "assert cnt == 10\n"
                "RESULT = str(cnt)\n"
            ),
            "expected": "10",
            "card": (
                "Contar múltiplos de 7 em intervalo inteiro fechado",
                "Determinação dos quocientes extremos e contagem inclusiva",
                "Intervalo inteiro [31, 99] e divisor 7",
                "Quantidade de múltiplos de 7",
                "Ambientar em codificação de caixotes de cooperativa",
                False, None,
            ),
        },
        # 04 - D
        {
            "idx": 4,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q06",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "progressao-aritmetica",
            "difficulty": "facil",
            "correct": "D",
            "domain": "esportes-escolares",
            "scenario": "Treino progressivo de flexões com acréscimo diário constante",
            "title": "Meta no décimo segundo dia de treino",
            "statement": (
                "Para melhorar o condicionamento físico, Rafael começou fazendo $7$ abdominais no primeiro dia de treino e passou a acrescentar "
                "exatamente $4$ abdominais a mais em cada dia seguinte ($7, 11, 15, \\dots$). "
                "Quantos abdominais Rafael fará no $12^\\circ$ dia?"
            ),
            "options": [("A", "$43$"), ("B", "$47$"), ("C", "$49$"), ("D", "$51$"), ("E", "$55$")],
            "hint": "Use o termo geral da progressão aritmética: $a_n = a_1 + (n - 1)r$.",
            "solution": (
                "Trata-se de uma PA com $a_1 = 7$ e razão $r = 4$. "
                "Logo, $a_{12} = 7 + (12 - 1) \\cdot 4 = 7 + 44 = 51$ abdominais."
            ),
            "proof": (
                "a12 = 7 + 11 * 4\n"
                "assert a12 == 51\n"
                "RESULT = str(a12)\n"
            ),
            "expected": "51",
            "card": (
                "Calcular termo de índice 12 de progressão aritmética",
                "Termo geral de PA $a_n = a_1 + (n-1)r$",
                "Primeiro termo 7, razão 4 e índice 12",
                "Valor do 12º termo",
                "Ambientar em rotina esportiva diária",
                False, None,
            ),
        },
        # 05 - E
        {
            "idx": 5,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q07",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "funcao-afim",
            "difficulty": "facil",
            "correct": "E",
            "domain": "economia-criativa",
            "scenario": "Função linear de saldo líquido em venda de camisetas personalizadas",
            "title": "Quantidade para atingir a meta da turma",
            "statement": (
                "Uma turma de formandos calcula seu saldo líquido $S$ (em dezenas de reais) pela lei afim $S(x) = 3x - 5$, "
                "onde $x$ indica o número de lotes de camisetas vendidos. "
                "Quantos lotes precisam ser vendidos para que o saldo atinja exatamente $S(x) = 28$?"
            ),
            "options": [("A", "$7$"), ("B", "$8$"), ("C", "$9$"), ("D", "$10$"), ("E", "$11$")],
            "hint": "Iguale $3x - 5 = 28$ e resolva a equação do primeiro grau em $x$.",
            "solution": (
                "Resolvendo $3x - 5 = 28$, temos $3x = 33 \\implies x = 11$ lotes."
            ),
            "proof": (
                "import sympy as sp\n"
                "x = sp.Symbol('x')\n"
                "sol = sp.solve(3*x - 5 - 28, x)[0]\n"
                "assert sol == 11\n"
                "RESULT = str(sol)\n"
            ),
            "expected": "11",
            "card": (
                "Determinar pré-imagem de função afim dada sua imagem",
                "Inversão de função linear $3x - 5 = 28$",
                "Lei afim $S(x) = 3x - 5$ e valor alvo 28",
                "Valor da variável independente x",
                "Contextualizar em arrecadação de turma de formandos",
                False, None,
            ),
        },
        # 06 - A
        {
            "idx": 6,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q08",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "conjuntos-inclusao-exclusao",
            "difficulty": "medio",
            "correct": "A",
            "domain": "esportes-escolares",
            "scenario": "Pesquisa sobre prática de vôlei e futsal entre estudantes de escola técnica",
            "title": "Estudantes nas duas modalidades",
            "statement": (
                "Uma pesquisa com $50$ estudantes de uma escola técnica revelou que $32$ praticam vôlei, $26$ praticam futsal "
                "e $8$ não praticam nenhuma dessas duas modalidades. "
                "Quantos estudantes dessa amostra praticam simultaneamente vôlei e futsal?"
            ),
            "options": [("A", "$16$"), ("B", "$12$"), ("C", "$14$"), ("D", "$18$"), ("E", "$20$")],
            "hint": "Desconte os $8$ estudantes fora de ambos os conjuntos para obter o tamanho da união e aplique $|V \\cup F| = |V| + |F| - |V \\cap F|$.",
            "solution": (
                "O total de estudantes que praticam ao menos uma modalidade é $50 - 8 = 42$. "
                "Pelo princípio da inclusão-exclusão: $42 = 32 + 26 - |V \\cap F| \\implies |V \\cap F| = 58 - 42 = 16$."
            ),
            "proof": (
                "inter = 32 + 26 - (50 - 8)\n"
                "assert inter == 16\n"
                "RESULT = str(inter)\n"
            ),
            "expected": "16",
            "card": (
                "Calcular interseção de dois conjuntos finitos pelo princípio da inclusão-exclusão",
                "Identidade $|A \\cap B| = |A| + |B| - |A \\cup B|$",
                "Universo de 50, dois subconjuntos (32 e 26) e complemento da união (8)",
                "Cardinalidade da interseção",
                "Contextualizar em pesquisa esportiva escolar",
                False, None,
            ),
        },
        # 07 - B
        {
            "idx": 7,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q09",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "angulo-inscrito-circunferencia",
            "difficulty": "medio",
            "correct": "B",
            "domain": "astronomia-amadora",
            "scenario": "Observação angular em anel graduado de luneta escolar",
            "title": "Ângulo inscrito no anel graduado",
            "statement": (
                "Em uma circunferência graduada, os pontos $A$, $B$ e $C$ pertencem ao contorno circular de modo que o arco menor $\\widehat{AB}$ "
                "(que não contém $C$) mede exatamente $116^\\circ$. Quanto mede o ângulo inscrito $\\widehat{ACB}$?"
            ),
            "options": [
                ("A", "$48^\\circ$"),
                ("B", "$58^\\circ$"),
                ("C", "$62^\\circ$"),
                ("D", "$64^\\circ$"),
                ("E", "$116^\\circ$"),
            ],
            "hint": "Todo ângulo inscrito em uma circunferência mede exatamente metade do arco correspondente.",
            "solution": (
                "Pelo teorema do ângulo inscrito, $\\widehat{ACB} = \\frac{116^\\circ}{2} = 58^\\circ$."
            ),
            "proof": (
                "ang = 116 // 2\n"
                "assert ang == 58\n"
                "RESULT = str(ang)\n"
            ),
            "expected": "58",
            "card": (
                "Determinar medida de ângulo inscrito a partir da medida angular do arco subentendido",
                "Relação ângulo inscrito = metade do arco correspondente",
                "Arco menor de 116 graus numa circunferência",
                "Medida do ângulo inscrito em graus",
                "Ambientar em anel graduado de instrumento óptico",
                False, None,
            ),
        },
        # 08 - C (SVG)
        {
            "idx": 8,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q10",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "diagonal-de-retangulo",
            "difficulty": "medio",
            "correct": "C",
            "domain": "marcenaria-artesanal",
            "scenario": "Travessa diagonal metálica para estabilizar moldura retangular",
            "title": "Haste diagonal na moldura retangular",
            "statement": (
                "Para impedir que uma moldura retangular de $15\\text{ cm}$ por $8\\text{ cm}$ entorte, um artesão solda uma haste reta "
                "ligando dois vértices opostos, conforme o esquema. Quanto mede essa haste diagonal $D$?"
            ),
            "options": [
                ("A", "$16\\text{ cm}$"),
                ("B", "$16{,}5\\text{ cm}$"),
                ("C", "$17\\text{ cm}$"),
                ("D", "$18\\text{ cm}$"),
                ("E", "$23\\text{ cm}$"),
            ],
            "hint": "A diagonal e dois lados adjacentes do retângulo formam um triângulo retângulo de catetos $15\\text{ cm}$ e $8\\text{ cm}$.",
            "solution": (
                "Pelo teorema de Pitágoras: $D = \\sqrt{15^2 + 8^2} = \\sqrt{225 + 64} = \\sqrt{289} = 17\\text{ cm}$."
            ),
            "proof": (
                "import math\n"
                "D = int(math.hypot(15, 8))\n"
                "assert D == 17\n"
                "RESULT = str(D)\n"
            ),
            "expected": "17",
            "figure": ("mandacaru_b13_q08_retangulo.svg", "Retângulo de 15 cm por 8 cm com haste diagonal D ligando vértices opostos."),
            "card": (
                "Calcular diagonal de retângulo usando terna pitagórica (8-15-17)",
                "Teorema de Pitágoras aplicado ao retângulo",
                "Lados de 15 cm e 8 cm de uma moldura retangular",
                "Comprimento da diagonal D",
                "Ilustrar moldura retangular com travessa de reforço",
                True, "retangulo_diagonal_8_15_17",
            ),
        },
        # 09 - D
        {
            "idx": 9,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q11",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "fatoracao-e-cubos-perfeitos",
            "difficulty": "medio",
            "correct": "D",
            "domain": "matematica-olimpica",
            "scenario": "Completamento de expoentes primos para obter cubo perfeito",
            "title": "Fator mínimo para formar um cubo perfeito",
            "statement": (
                "Encontre o mínimo inteiro $n \\gt 0$ pelo qual devemos multiplicar $72$ para que o produto $72n$ "
                "seja o cubo exato de um inteiro $k$ (ou seja, $72n = k^3$)."
            ),
            "options": [("A", "$2$"), ("B", "$4$"), ("C", "$6$"), ("D", "$3$"), ("E", "$9$")],
            "hint": "Fatore $72$ em primos e verifique qual expoente falta completar para que todos sejam múltiplos de $3$.",
            "solution": (
                "Decompondo em fatores primos: $72 = 8 \\cdot 9 = 2^3 \\cdot 3^2$. "
                "Para que $72n$ seja um cubo perfeito, todos os expoentes primos devem ser múltiplos de $3$. "
                "O expoente de $2$ já é $3$, enquanto o de $3$ é $2$, faltando multiplicar apenas por $n = 3$ (obtendo $2^3 \\cdot 3^3 = 6^3 = 216$)."
            ),
            "proof": (
                "n = 1\n"
                "while round((72 * n) ** (1/3)) ** 3 != 72 * n:\n"
                "    n += 1\n"
                "assert n == 3\n"
                "RESULT = str(n)\n"
            ),
            "expected": "3",
            "card": (
                "Encontrar menor multiplicador inteiro que transforma número em cubo perfeito",
                "Fatoração prima e divisibilidade por 3 dos expoentes",
                "Inteiro composto 72",
                "Menor inteiro positivo n tal que 72n é cubo perfeito",
                "Apresentar como problema olímpico direto de fatoração",
                False, None,
            ),
        },
        # 10 - E
        {
            "idx": 10,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q12",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "crescimento-exponencial",
            "difficulty": "medio",
            "correct": "E",
            "domain": "biologia-experimental",
            "scenario": "Cultivo de microalgas com duplicação periódica de biomassa em laboratório",
            "title": "Crescimento exponencial de microalgas",
            "statement": (
                "Em um tanque experimental de biologia, a massa de uma colônia de microalgas dobra a cada $3$ horas. "
                "Se o experimento começou com $5\\text{ g}$ de microalgas, qual será a massa total da colônia após exatamente $15$ horas?"
            ),
            "options": [
                ("A", "$25\\text{ g}$"),
                ("B", "$40\\text{ g}$"),
                ("C", "$80\\text{ g}$"),
                ("D", "$120\\text{ g}$"),
                ("E", "$160\\text{ g}$"),
            ],
            "hint": "Conte quantos períodos de $3$ horas cabem em $15$ horas e multiplique $5\\text{ g}$ pela potência correspondente de $2$.",
            "solution": (
                "Em $15$ horas ocorrem $\\frac{15}{3} = 5$ duplicações sucessivas. "
                "Assim, a massa final será $5 \\cdot 2^5 = 5 \\cdot 32 = 160\\text{ g}$."
            ),
            "proof": (
                "m = 5 * (2 ** (15 // 3))\n"
                "assert m == 160\n"
                "RESULT = str(m)\n"
            ),
            "expected": "160",
            "card": (
                "Modelar crescimento exponencial discreto por duplicação periódica",
                "Progressão geométrica de razão 2 ($M_0 \\cdot 2^{t/T}$)",
                "Massa inicial 5 g, período de dobra 3 h e tempo total 15 h",
                "Massa final em gramas",
                "Contextualizar em experimento escolar de cultivo de microalgas",
                False, None,
            ),
        },
        # 11 - A
        {
            "idx": 11,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q13",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "distancia-entre-pontos",
            "difficulty": "medio",
            "correct": "A",
            "domain": "navegacao-cartografica",
            "scenario": "Distância em linha reta entre dois postos de observação em mapa cartesiano",
            "title": "Distância direta entre postos no mapa",
            "statement": (
                "No sistema de coordenadas de um parque nacional (onde cada unidade equivale a $1\\text{ km}$), "
                "o mirante $A$ está localizado em $(-2, 1)$ e o posto $B$ encontra-se em $(4, 9)$. "
                "Qual é a distância em linha reta, em quilômetros, entre $A$ e $B$?"
            ),
            "options": [
                ("A", "$10\\text{ km}$"),
                ("B", "$8\\text{ km}$"),
                ("C", "$12\\text{ km}$"),
                ("D", "$14\\text{ km}$"),
                ("E", "$15\\text{ km}$"),
            ],
            "hint": "Calcule as variações $\\Delta x = 4 - (-2)$ e $\\Delta y = 9 - 1$ e aplique a fórmula da distância euclidiana.",
            "solution": (
                "As diferenças de coordenadas são $\\Delta x = 4 - (-2) = 6$ e $\\Delta y = 9 - 1 = 8$. "
                "Pela distância entre dois pontos: $d(A, B) = \\sqrt{6^2 + 8^2} = \\sqrt{100} = 10\\text{ km}$."
            ),
            "proof": (
                "import math\n"
                "d = int(math.hypot(4 - (-2), 9 - 1))\n"
                "assert d == 10\n"
                "RESULT = str(d)\n"
            ),
            "expected": "10",
            "card": (
                "Calcular distância euclidiana entre dois pontos no plano cartesiano",
                "Fórmula $d = \\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$",
                "Coordenadas A(-2, 1) e B(4, 9)",
                "Distância em linha reta em km",
                "Contextualizar em mapa de parque nacional",
                False, None,
            ),
        },
        # 12 - B
        {
            "idx": 12,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q14",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-lateral-prisma",
            "difficulty": "medio",
            "correct": "B",
            "domain": "design-de-embalagens",
            "scenario": "Rótulo lateral envolvendo prisma triangular reto de chocolates",
            "title": "Rótulo da embalagem triangular",
            "statement": (
                "Uma embalagem de chocolates tem forma de prisma reto cuja base triangular possui três arestas iguais de $4\\text{ cm}$ "
                "e cuja altura mede $10\\text{ cm}$. Quantos $\\text{cm}^2$ de rótulo cobrem exatamente as três faces laterais retangulares dessa embalagem?"
            ),
            "options": [
                ("A", "$80\\text{ cm}^2$"),
                ("B", "$120\\text{ cm}^2$"),
                ("C", "$100\\text{ cm}^2$"),
                ("D", "$140\\text{ cm}^2$"),
                ("E", "$160\\text{ cm}^2$"),
            ],
            "hint": "Cada uma das $3$ faces laterais é um retângulo de $4\\text{ cm}$ por $10\\text{ cm}$.",
            "solution": (
                "As três faces laterais são retângulos congruentes de $4\\text{ cm} \\times 10\\text{ cm} = 40\\text{ cm}^2$ cada. "
                "Somando as três faces, temos $A_L = 3 \\times 40 = 120\\text{ cm}^2$."
            ),
            "proof": (
                "al = 3 * 4 * 10\n"
                "assert al == 120\n"
                "RESULT = str(al)\n"
            ),
            "expected": "120",
            "card": (
                "Calcular área lateral de prisma triangular regular",
                "Produto do perímetro da base equilátera pela altura do prisma",
                "Lado da base triangular 4 cm e altura 10 cm",
                "Área lateral total em cm²",
                "Contextualizar em rótulo de embalagem de chocolates",
                False, None,
            ),
        },
        # 13 - C
        {
            "idx": 13,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q15",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "lei-dos-cossenos",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "topografia-escolar",
            "scenario": "Medição de distância entre dois marcos separados por lagoa via lei dos cossenos",
            "title": "Travessia estimada pela lei dos cossenos",
            "statement": (
                "Para estimar a distância entre duas árvores $B$ e $C$ em margens opostas de um açude, um agrimensor posicionou-se em um ponto $A$ "
                "e mediu $AB = 8\\text{ m}$, $AC = 5\\text{ m}$ e o ângulo $\\widehat{BAC} = 60^\\circ$. "
                "Sabendo que $\\cos 60^\\circ = \\frac{1}{2}$, quanto mede a distância direta $BC$?"
            ),
            "options": [("A", "$5\\text{ m}$"), ("B", "$6\\text{ m}$"), ("C", "$7\\text{ m}$"), ("D", "$8\\text{ m}$"), ("E", "$9\\text{ m}$")],
            "hint": "Aplique a lei dos cossenos no triângulo $ABC$: $BC^2 = AB^2 + AC^2 - 2 \\cdot AB \\cdot AC \\cdot \\cos 60^\\circ$.",
            "solution": (
                "Pela lei dos cossenos: $BC^2 = 8^2 + 5^2 - 2 \\cdot 8 \\cdot 5 \\cdot \\frac{1}{2} = 64 + 25 - 40 = 49$. "
                "Logo, $BC = \\sqrt{49} = 7\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "bc2 = 8**2 + 5**2 - 8 * 5\n"
                "bc = int(math.isqrt(bc2))\n"
                "assert bc == 7\n"
                "RESULT = str(bc)\n"
            ),
            "expected": "7",
            "card": (
                "Determinar terceiro lado de triângulo via lei dos cossenos com ângulo de 60 graus",
                "Lei dos cossenos resultando em quadrado perfeito ($8^2 + 5^2 - 40 = 49$)",
                "Dois lados (8 m e 5 m) e ângulo compreendido de 60 graus",
                "Comprimento do lado oposto BC",
                "Contextualizar em medição topográfica de açude",
                False, None,
            ),
        },
        # 14 - D (SVG)
        {
            "idx": 14,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q16",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-lateral-cone",
            "difficulty": "dificil",
            "correct": "D",
            "domain": "festas-populares",
            "scenario": "Confecção de chapéu cônico de cartolina para festa junina",
            "title": "Cartolina do chapéu cônico",
            "statement": (
                "Para o arraial da turma, montou-se um chapéu cônico reto com base circular de raio $r = 5\\text{ cm}$ e altura $h = 12\\text{ cm}$, "
                "ilustrado ao lado. Preservando $\\pi$ na expressão final, qual área lateral de cartolina reveste esse cone?"
            ),
            "options": [
                ("A", "$50\\pi\\text{ cm}^2$"),
                ("B", "$55\\pi\\text{ cm}^2$"),
                ("C", "$60\\pi\\text{ cm}^2$"),
                ("D", "$65\\pi\\text{ cm}^2$"),
                ("E", "$78\\pi\\text{ cm}^2$"),
            ],
            "hint": "Determine primeiro a geratriz $g = \\sqrt{r^2 + h^2}$ e depois aplique $A_L = \\pi r g$.",
            "solution": (
                "A geratriz do cone mede $g = \\sqrt{5^2 + 12^2} = \\sqrt{169} = 13\\text{ cm}$. "
                "Logo, a superfície lateral do cone é $A_L = \\pi r g = \\pi \\cdot 5 \\cdot 13 = 65\\pi\\text{ cm}^2$."
            ),
            "proof": (
                "import sympy as sp\n"
                "g = sp.sqrt(5**2 + 12**2)\n"
                "al = sp.pi * 5 * g\n"
                "assert al == 65 * sp.pi\n"
                "RESULT = str(al)\n"
            ),
            "expected": "65*pi",
            "figure": ("mandacaru_b13_q14_cone.svg", "Cone circular reto de raio r = 5 cm, altura h = 12 cm e geratriz g."),
            "card": (
                "Calcular área lateral de cone circular reto a partir do raio e altura",
                "Pitágoras para a geratriz (5-12-13) e fórmula $A_L = \\pi r g$",
                "Raio 5 cm e altura 12 cm de um cone reto",
                "Área lateral exata em múltiplos de pi",
                "Contextualizar em chapéu cônico junino com ilustração",
                True, "cone_reto_geratriz",
            ),
        },
        # 15 - E
        {
            "idx": 15,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q17",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "quadrilatero-inscritivel",
            "difficulty": "dificil",
            "correct": "E",
            "domain": "design-joalheiro",
            "scenario": "Pedra lapidada em quadrilátero inscrito em aro circular",
            "title": "Ângulo oposto no quadrilátero cíclico",
            "statement": (
                "Uma placa quadrilátera $PQRS$ tem seus quatro vértices apoiados exatamente sobre uma mesma circunferência. "
                "Sabendo que o ângulo interno no vértice $P$ mede $74^\\circ$, quanto mede o ângulo interno no vértice oposto $R$?"
            ),
            "options": [
                ("A", "$74^\\circ$"),
                ("B", "$96^\\circ$"),
                ("C", "$100^\\circ$"),
                ("D", "$104^\\circ$"),
                ("E", "$106^\\circ$"),
            ],
            "hint": "Em qualquer quadrilátero inscritível em uma circunferência, ângulos internos opostos são suplementares.",
            "solution": (
                "Como $PQRS$ está inscrito em uma circunferência, seus ângulos opostos somam $180^\\circ$: "
                "$\\widehat{P} + \\widehat{R} = 180^\\circ \\implies \\widehat{R} = 180^\\circ - 74^\\circ = 106^\\circ$."
            ),
            "proof": (
                "r = 180 - 74\n"
                "assert r == 106\n"
                "RESULT = str(r)\n"
            ),
            "expected": "106",
            "card": (
                "Aplicar propriedade dos ângulos opostos suplementares em quadrilátero cíclico",
                "Teorema do quadrilátero inscritível ($\\widehat{P} + \\widehat{R} = 180^\\circ$)",
                "Quadrilátero com os quatro vértices sobre uma circunferência e ângulo de 74 graus",
                "Medida do ângulo interno oposto",
                "Ambientar em encaixe de gema quadrilátera em aro circular",
                False, None,
            ),
        },
        # 16 - A
        {
            "idx": 16,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q18",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "formula-de-heron",
            "difficulty": "dificil",
            "correct": "A",
            "domain": "agrimensura",
            "scenario": "Cálculo da área de terreno triangular 13-14-15 por fórmula de Heron",
            "title": "Área do terreno triangular 13-14-15",
            "statement": (
                "Um campo triangular plano possui cercas laterais medindo $13\\text{ m}$, $14\\text{ m}$ e $15\\text{ m}$. "
                "Aplicando a relação de Heron, qual é o valor, em $\\text{m}^2$, da extensão interna desse campo?"
            ),
            "options": [
                ("A", "$84\\text{ m}^2$"),
                ("B", "$70\\text{ m}^2$"),
                ("C", "$78\\text{ m}^2$"),
                ("D", "$91\\text{ m}^2$"),
                ("E", "$98\\text{ m}^2$"),
            ],
            "hint": "Calcule o semiperímetro $p = \\frac{13 + 14 + 15}{2} = 21\\text{ m}$ e aplique a fórmula de Heron $\\sqrt{p(p-a)(p-b)(p-c)}$.",
            "solution": (
                "O semiperímetro vale $p = \\frac{13 + 14 + 15}{2} = 21\\text{ m}$. "
                "Pela fórmula de Heron: $A = \\sqrt{21(21 - 13)(21 - 14)(21 - 15)} = \\sqrt{21 \\cdot 8 \\cdot 7 \\cdot 6} = \\sqrt{7056} = 84\\text{ m}^2$."
            ),
            "proof": (
                "import math\n"
                "p = (13 + 14 + 15) // 2\n"
                "a = int(math.isqrt(p * (p - 13) * (p - 14) * (p - 15)))\n"
                "assert a == 84\n"
                "RESULT = str(a)\n"
            ),
            "expected": "84",
            "card": (
                "Calcular área de triângulo escaleno dados os três lados via fórmula de Heron",
                "Fórmula de Heron aplicada ao triângulo heroniano clássico (13, 14, 15)",
                "Três comprimentos de lados inteiros (13 m, 14 m e 15 m)",
                "Área exata em metros quadrados",
                "Contextualizar em levantamento topográfico de lote triangular",
                False, None,
            ),
        },
        # 17 - B
        {
            "idx": 17,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q19",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "equacao-logaritmica",
            "difficulty": "dificil",
            "correct": "B",
            "domain": "matematica-olimpica",
            "scenario": "Resolução de equação logarítmica na base 2",
            "title": "Equação logarítmica na base 2",
            "statement": (
                "Em um exercício sobre escalas logarítmicas na aula de física escolar, a variável real $x$ obedece à equação $\\log_2(x - 3) = 4$. "
                "Qual número real corresponde a $x$?"
            ),
            "options": [("A", "$13$"), ("B", "$19$"), ("C", "$11$"), ("D", "$17$"), ("E", "$21$")],
            "hint": "Aplique a definição de logaritmo: $\\log_b(N) = c \\iff b^c = N$.",
            "solution": (
                "Pela definição de logaritmo, $\\log_2(x - 3) = 4 \\iff x - 3 = 2^4 = 16$. "
                "Logo, $x = 16 + 3 = 19$ (que atende à condição de existência $x - 3 > 0$)."
            ),
            "proof": (
                "import sympy as sp\n"
                "x = sp.Symbol('x', real=True)\n"
                "sol = sp.solve(sp.log(x - 3, 2) - 4, x)[0]\n"
                "assert sol == 19\n"
                "RESULT = str(sol)\n"
            ),
            "expected": "19",
            "card": (
                "Resolver equação logarítmica simples usando definição exponencial",
                "Equivalência $\\log_2(x - 3) = 4 \\iff x - 3 = 2^4$",
                "Equação logarítmica de base 2",
                "Raiz real x",
                "Formular de modo direto e limpo para nível Ensino Médio",
                False, None,
            ),
        },
        # 18 - C
        {
            "idx": 18,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q20",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "circunraio-triangulo-retangulo",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "geometria-analitica",
            "scenario": "Diâmetro de canteiro circular descrito por equação reduzida no plano cartesiano",
            "title": "Diâmetro pela equação da circunferência",
            "statement": (
                "No projeto digital de uma praça (unidades em metros), a borda circular de um espelho d'água "
                "é descrita pela equação cartesiana $(x - 3)^2 + (y + 4)^2 = 49$. "
                "Qual é o diâmetro desse espelho d'água?"
            ),
            "options": [
                ("A", "$7\\text{ m}$"),
                ("B", "$12\\text{ m}$"),
                ("C", "$14\\text{ m}$"),
                ("D", "$24{,}5\\text{ m}$"),
                ("E", "$49\\text{ m}$"),
            ],
            "hint": "Compare a equação dada com a forma reduzida $(x - x_0)^2 + (y - y_0)^2 = R^2$ para identificar o raio $R$.",
            "solution": (
                "Na equação reduzida $(x - 3)^2 + (y + 4)^2 = 49$, temos $R^2 = 49 \\implies R = 7\\text{ m}$. "
                "Portanto, o diâmetro vale $D = 2R = 14\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "D = 2 * int(math.isqrt(49))\n"
                "assert D == 14\n"
                "RESULT = str(D)\n"
            ),
            "expected": "14",
            "card": (
                "Extrair diâmetro de circunferência a partir de sua equação reduzida",
                "Identificação de $R^2 = 49$ e cálculo de $D = 2R$",
                "Equação cartesiana reduzida $(x - 3)^2 + (y + 4)^2 = 49$",
                "Diâmetro da circunferência",
                "Contextualizar em espelho d'água de praça em projeto digital",
                False, None,
            ),
        },
        # 19 - D
        {
            "idx": 19,
            "ref": "mandacaru:2024:On-line:Cajuína:Q01",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "logica",
            "subtopic": "posicao-em-fileira",
            "difficulty": "facil",
            "correct": "D",
            "domain": "biblioteca-infantil",
            "scenario": "Organização de cinco livros coloridos lado a lado na estante",
            "title": "Ordem dos livros na prateleira",
            "statement": (
                "Cinco livros de capas diferentes (amarelo, azul, roxo, verde e vermelho) estão enfileirados em ordem crescente de posição, da $1^\\text{a}$ à $5^\\text{a}$ vaga. "
                "O volume roxo ocupa a $3^\\text{a}$ vaga (centro); o amarelo fica na $1^\\text{a}$ vaga; e o azul aparece antes do roxo. "
                "Qual cor ocupa a $2^\\text{a}$ vaga?"
            ),
            "options": [("A", "Amarelo"), ("B", "Roxo"), ("C", "Verde"), ("D", "Azul"), ("E", "Vermelho")],
            "hint": "Resta apenas uma posição livre entre a $1^\\text{a}$ (amarelo) e a $3^\\text{a}$ (roxo).",
            "solution": (
                "Como o livro amarelo está na $1^\\text{a}$ posição e o roxo na $3^\\text{a}$, a única posição livre à esquerda do roxo é a $2^\\text{a}$. "
                "Portanto, o livro azul ocupa a $2^\\text{a}$ posição."
            ),
            "proof": (
                "pos = {1: 'Amarelo', 3: 'Roxo'}\n"
                "left_of_roxo = [i for i in (1, 2) if i not in pos]\n"
                "assert left_of_roxo == [2]\n"
                "RESULT = 'Azul'\n"
            ),
            "expected": "Azul",
            "card": (
                "Identificar posição única disponível em fila de cinco objetos",
                "Eliminação posicional em sequência linear de 5 slots",
                "Posições fixas 1 e 3 e restrição à esquerda da posição 3",
                "Objeto na 2ª posição",
                "Ambientar em prateleira de livros infantis coloridos",
                False, None,
            ),
        },
        # 20 - E (SVG)
        {
            "idx": 20,
            "ref": "mandacaru:2024:On-line:Cajuína:Q02",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "contagem-de-blocos",
            "difficulty": "facil",
            "correct": "E",
            "domain": "jogos-de-montar",
            "scenario": "Escadinha de blocos coloridos montada por criança em quatro degraus",
            "title": "Bloquinhos na escadinha colorida",
            "statement": (
                "Léo montou uma escadinha com bloquinhos quadrados coloridos formando quatro colunas com alturas de $1$, $2$, $3$ e $4$ bloquinhos, "
                "ilustrada na figura. Quantos bloquinhos Léo usou ao todo?"
            ),
            "options": [("A", "$6$"), ("B", "$8$"), ("C", "$9$"), ("D", "$12$"), ("E", "$10$")],
            "hint": "Some a quantidade de bloquinhos de cada uma das quatro colunas: $1 + 2 + 3 + 4$.",
            "solution": (
                "Somando as quatro colunas da esquerda para a direita: $1 + 2 + 3 + 4 = 10$ bloquinhos."
            ),
            "proof": (
                "tot = sum(range(1, 5))\n"
                "assert tot == 10\n"
                "RESULT = str(tot)\n"
            ),
            "expected": "10",
            "figure": ("mandacaru_b13_q20_escadinha.svg", "Quatro colunas de bloquinhos quadrados formando uma escadinha com 1, 2, 3 e 4 bloquinhos."),
            "card": (
                "Contar total de quadrados unitários em figura em escada (número triangular)",
                "Adição $1 + 2 + 3 + 4 = 10$",
                "Escadinha de 4 degraus desenhada em blocos",
                "Total de bloquinhos",
                "Ilustrar escadinha colorida para nível 4º/5º ano",
                True, "escadinha_quatro_colunas",
            ),
        },
        # 21 - A
        {
            "idx": 21,
            "ref": "mandacaru:2024:On-line:Cajuína:Q03",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "sistema-monetario",
            "difficulty": "facil",
            "correct": "A",
            "domain": "educacao-financeira",
            "scenario": "Compra de quebra-cabeça com cédulas e moedas do cofrinho",
            "title": "Troco do quebra-cabeça",
            "statement": (
                "No seu cofrinho, João guardou $3$ notas de $\\text{R\\$ } 10{,}00$, $2$ notas de $\\text{R\\$ } 5{,}00$ e $4$ moedas de $\\text{R\\$ } 1{,}00$. "
                "Usando esse dinheiro, ele comprou um quebra-cabeça que custava $\\text{R\\$ } 29{,}00$. Quantos reais sobraram para João?"
            ),
            "options": [
                ("A", "$\\text{R\\$ } 15{,}00$"),
                ("B", "$\\text{R\\$ } 13{,}00$"),
                ("C", "$\\text{R\\$ } 14{,}00$"),
                ("D", "$\\text{R\\$ } 16{,}00$"),
                ("E", "$\\text{R\\$ } 17{,}00$"),
            ],
            "hint": "Calcule primeiro o total guardado no cofrinho e depois subtraia $\\text{R\\$ } 29{,}00$.",
            "solution": (
                "No cofrinho havia $3 \\cdot 10 + 2 \\cdot 5 + 4 \\cdot 1 = 30 + 10 + 4 = 44$ reais. "
                "Após comprar o quebra-cabeça, sobraram $44 - 29 = 15$ reais."
            ),
            "proof": (
                "troco = (3*10 + 2*5 + 4*1) - 29\n"
                "assert troco == 15\n"
                "RESULT = str(troco)\n"
            ),
            "expected": "15",
            "card": (
                "Somar cédulas e moedas e calcular troco de compra",
                "Combinação linear de valores monetários seguida de subtração",
                "Quantidades de notas de 10, notas de 5, moedas de 1 e preço do produto",
                "Valor restante em reais",
                "Contextualizar em cofrinho infantil e compra de brinquedo",
                False, None,
            ),
        },
        # 22 - B
        {
            "idx": 22,
            "ref": "mandacaru:2024:On-line:Cajuína:Q04",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "logica",
            "subtopic": "padrao-numerico-aditivo",
            "difficulty": "facil",
            "correct": "B",
            "domain": "jogos-numericos",
            "scenario": "Trilha numérica com saltos constantes no pátio da escola",
            "title": "Número escondido na trilha",
            "statement": (
                "Em uma trilha pintada no chão do pátio, os números crescem sempre somando a mesma quantidade a cada casa: "
                "$6, \\ 11, \\ 16, \\ 21, \\ \\square, \\ 31$. Qual valor completa corretamente a casa marcada por $\\square$?"
            ),
            "options": [("A", "$25$"), ("B", "$26$"), ("C", "$27$"), ("D", "$28$"), ("E", "$29$")],
            "hint": "Observe de quanto em quanto os números aumentam de uma casa para a próxima.",
            "solution": (
                "Cada casa aumenta exatamente $5$ unidades em relação à anterior ($6 + 5 = 11$, $11 + 5 = 16$, $16 + 5 = 21$). "
                "Portanto, a casa seguinte vale $21 + 5 = 26$ (e conferindo: $26 + 5 = 31$)."
            ),
            "proof": (
                "val = 21 + 5\n"
                "assert val == 26 and val + 5 == 31\n"
                "RESULT = str(val)\n"
            ),
            "expected": "26",
            "card": (
                "Identificar termo faltante em sequência numérica com passo constante +5",
                "Reconhecimento de padrão aditivo constante",
                "Sequência 6, 11, 16, 21, ?, 31",
                "Termo na quinta posição",
                "Ambientar em trilha pintada no chão do pátio",
                False, None,
            ),
        },
        # 23 - C
        {
            "idx": 23,
            "ref": "mandacaru:2024:On-line:Cajuína:Q05",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "lado-do-quadrado",
            "difficulty": "facil",
            "correct": "C",
            "domain": "arte-escolar",
            "scenario": "Folha quadrada de dobradura cujo contorno mede 36 cm",
            "title": "Lado da folha de dobradura",
            "statement": (
                "Um cartão quadrado recortado para aula de origami apresenta perímetro total (soma dos quatro lados) igual a $36\\text{ cm}$. "
                "Quantos centímetros mede cada borda desse cartão?"
            ),
            "options": [("A", "$6\\text{ cm}$"), ("B", "$8\\text{ cm}$"), ("C", "$9\\text{ cm}$"), ("D", "$12\\text{ cm}$"), ("E", "$18\\text{ cm}$")],
            "hint": "Como um quadrado possui $4$ lados iguais, divida $36\\text{ cm}$ por $4$.",
            "solution": (
                "Dividindo o perímetro pelos $4$ lados congruentes do quadrado, obtemos $\\frac{36}{4} = 9\\text{ cm}$."
            ),
            "proof": (
                "lado = 36 // 4\n"
                "assert lado == 9\n"
                "RESULT = str(lado)\n"
            ),
            "expected": "9",
            "card": (
                "Obter comprimento do lado de um quadrado dado seu perímetro",
                "Divisão do perímetro por 4",
                "Folha quadrada com perímetro 36 cm",
                "Medida de cada lado em cm",
                "Ambientar em aula infantil de dobradura",
                False, None,
            ),
        },
        # 24 - D
        {
            "idx": 24,
            "ref": "mandacaru:2024:On-line:Cajuína:Q06",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "teoria-dos-numeros",
            "subtopic": "divisao-exata",
            "difficulty": "facil",
            "correct": "D",
            "domain": "arte-escolar",
            "scenario": "Divisão igualitária de giz de cera entre seis mesas da sala de arte",
            "title": "Pincéis nas bancadas do ateliê",
            "statement": (
                "Um pacote com $48$ pincéis coloridos foi distribuído em partes idênticas para as $6$ bancadas do ateliê infantil, sem restar sobra. "
                "Quantos pincéis ficaram em cada bancada?"
            ),
            "options": [("A", "$6$"), ("B", "$7$"), ("C", "$9$"), ("D", "$8$"), ("E", "$12$")],
            "hint": "Divida $48$ por $6$ usando a tabuada do $6$.",
            "solution": (
                "Como $6 \\times 8 = 48$, dividindo $48$ igualmente por $6$ mesas, cada mesa recebe $8$ giz de cera."
            ),
            "proof": (
                "q = 48 // 6\n"
                "assert q == 8\n"
                "RESULT = str(q)\n"
            ),
            "expected": "8",
            "card": (
                "Resolver partilha equitativa via divisão exata",
                "Divisão inteira $48 \\div 6 = 8$",
                "48 objetos repartidos igualmente entre 6 grupos",
                "Quantidade por grupo",
                "Ambientar em aula de artes com giz de cera",
                False, None,
            ),
        },
        # 25 - E
        {
            "idx": 25,
            "ref": "mandacaru:2024:On-line:Cajuína:Q07",
            "level": "Cajuína",
            "phase": "On-line",
            "topic": "geometria",
            "subtopic": "elementos-do-cubo",
            "difficulty": "facil",
            "correct": "E",
            "domain": "geometria-espacial-ludica",
            "scenario": "Montagem de esqueleto de cubo usando palitos de churrasco e massinha",
            "title": "Palitos para montar um cubo",
            "statement": (
                "Na aula de geometria, Clara construiu o esqueleto de um cubo usando bolinhas de massinha nos cantos (vértices) "
                "e palitos inteiros de madeira formando cada aresta. Quantos palitos foram necessários para montar esse cubo?"
            ),
            "options": [("A", "$6$"), ("B", "$8$"), ("C", "$10$"), ("D", "$14$"), ("E", "$12$")],
            "hint": "Conte $4$ arestas na base inferior, $4$ na tampa superior e $4$ colunas verticais ligando as duas.",
            "solution": (
                "Um cubo possui $4$ arestas no quadrado de baixo, $4$ arestas no quadrado de cima e $4$ arestas verticais laterais, "
                "totalizando $4 + 4 + 4 = 12$ arestas (palitos)."
            ),
            "proof": (
                "arestas = 4 + 4 + 4\n"
                "assert arestas == 12\n"
                "RESULT = str(arestas)\n"
            ),
            "expected": "12",
            "card": (
                "Contar número de arestas de um cubo em atividade prática de montagem",
                "Decomposição espacial das arestas do cubo em 3 grupos de 4",
                "Esqueleto de cubo montado com palitos e massinha",
                "Total de arestas (palitos)",
                "Contextualizar em aula prática de geometria espacial",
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
    (STAGING_DIR / f"{BATCH_ID}.json").write_text(
        json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Built {BATCH_ID}: {len(candidates)} candidates, {len(svg_files)} SVGs")


if __name__ == "__main__":
    build_batch()
