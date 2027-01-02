"""Batch builder: mandacaru_b11 (25 questões autorais — Cajuína & Lampião)."""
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

BATCH_ID = "mandacaru_b11"
WORK_DIR = PIPELINE_ROOT.parents[1] / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"

T = THEMES["mandacaru_nordeste"]


def make_svg_patio_L() -> str:
    svg = EditorialSvg(540, 320, aria_label="Planta de pátio escolar em formato de L", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Planta do pátio em formato de L", size=14, weight="700", anchor="middle", fill=T["ink"])

    # Scale: 1 m = 22 px. Base 10 m -> 220 px, Left height 8 m -> 176 px.
    # Top horizontal = 4 m -> 88 px, Right vertical = 3 m -> 66 px.
    x0, y_bot = 155, 256
    pts = [
        (x0, y_bot),
        (x0 + 220, y_bot),
        (x0 + 220, y_bot - 66),
        (x0 + 88, y_bot - 66),
        (x0 + 88, y_bot - 176),
        (x0, y_bot - 176),
    ]
    svg.polygon(pts, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.6)
    # Dashed split line
    svg.line(x0 + 88, y_bot - 66, x0 + 88, y_bot, stroke=T["sky"], stroke_width=1.8, dash="5,4")

    svg.text(x0 + 110, y_bot + 22, "10 m", size=13, weight="700", anchor="middle", fill=T["ink"])
    svg.text(x0 - 16, y_bot - 88, "8 m", size=13, weight="700", anchor="end", fill=T["ink"])
    svg.text(x0 + 44, y_bot - 186, "4 m", size=13, weight="700", anchor="middle", fill=T["terracotta"])
    svg.text(x0 + 236, y_bot - 30, "3 m", size=13, weight="700", anchor="start", fill=T["terracotta"])
    svg.text(270, 294, "Todos os cantos formam ângulos retos", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_contagem_triangulos() -> str:
    svg = EditorialSvg(540, 320, aria_label="Triângulo subdividido por raios e travessa horizontal", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Armação triangular de bandeira festiva", size=14, weight="700", anchor="middle", fill=T["ink"])

    A = (270, 72)
    B = (120, 252)
    C = (420, 252)
    D = (220, 252)
    E = (320, 252)
    M1 = (195, 162)
    M2 = (345, 162)

    svg.polygon([A, B, C], fill=T["cactus_soft"], stroke=T["cactus"], stroke_width=2.6)
    svg.line(A[0], A[1], D[0], D[1], stroke=T["terracotta"], stroke_width=2.2)
    svg.line(A[0], A[1], E[0], E[1], stroke=T["terracotta"], stroke_width=2.2)
    svg.line(M1[0], M1[1], M2[0], M2[1], stroke=T["sky"], stroke_width=2.4)

    for pt in (A, B, C, D, E, M1, M2):
        svg.circle(pt[0], pt[1], 3.5, fill=T["ink"], stroke="none")

    svg.text(270, 286, "Conte todos os triângulos de qualquer tamanho presentes na armação", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_paralelas() -> str:
    svg = EditorialSvg(540, 300, aria_label="Quadrilátero de terreno escolar com três ângulos conhecidos", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 272, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Planta quadrilátera do mirante da escola", size=14, weight="700", anchor="middle", fill=T["ink"])

    pts = [(130, 232), (400, 232), (370, 96), (175, 118)]
    svg.polygon(pts, fill=T["sky_soft"], stroke=T["sky"], stroke_width=2.6)
    for pt in pts:
        svg.circle(pt[0], pt[1], 4, fill=T["ink"], stroke="none")

    svg.text(158, 218, "95°", size=13, weight="700", anchor="start", fill=T["terracotta"])
    svg.text(372, 218, "85°", size=13, weight="700", anchor="end", fill=T["terracotta"])
    svg.text(350, 122, "52°", size=13, weight="700", anchor="end", fill=T["crimson"])
    svg.text(194, 140, "α", size=16, weight="700", anchor="start", fill=T["cactus"])
    svg.text(270, 270, "A soma dos quatro ângulos internos de qualquer quadrilátero é 360°", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_quadrado_inscrito() -> str:
    svg = EditorialSvg(540, 320, aria_label="Quadrado interno ligando pontos médios de quadrado maior", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 40, "Mosaico de quadrados com vértices nos pontos médios", size=14, weight="700", anchor="middle", fill=T["ink"])

    s = 176
    x0 = 270 - s / 2
    y0 = 76
    svg.rect(x0, y0, s, s, fill=T["sky_soft"], stroke=T["sky"], stroke_width=2.6)

    mids = [
        (270, y0),
        (x0 + s, y0 + s / 2),
        (270, y0 + s),
        (x0, y0 + s / 2),
    ]
    svg.polygon(mids, fill=T["sun_soft"], stroke=T["terracotta"], stroke_width=2.6)
    for pt in mids:
        svg.circle(pt[0], pt[1], 4, fill=T["crimson"], stroke="none")

    svg.text(270, y0 + s + 24, "Lado do quadrado externo = 12 cm", size=13, weight="700", anchor="middle", fill=T["ink"])
    svg.text(270, y0 + s / 2 + 5, "Área ?", size=14, weight="700", anchor="middle", fill=T["terracotta"])
    return svg.render()


def build_batch() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)

    svg_files = {
        "mandacaru_b11_q01_patio_L.svg": make_svg_patio_L(),
        "mandacaru_b11_q08_triangulos.svg": make_svg_contagem_triangulos(),
        "mandacaru_b11_q14_paralelas.svg": make_svg_paralelas(),
        "mandacaru_b11_q20_quadrado.svg": make_svg_quadrado_inscrito(),
    }
    for fname, content in svg_files.items():
        (FIGURES_DIR / fname).write_text(content, encoding="utf-8")

    items = [
        # 01 - A (SVG)
        {
            "idx": 1,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q13",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-figura-composta",
            "difficulty": "medio",
            "correct": "A",
            "domain": "arquitetura-escolar",
            "scenario": "Piso de pátio escolar em formato de L em escola de Fortaleza",
            "title": "Piso do pátio em formato de L",
            "statement": (
                "O pátio coberto de uma escola infantil tem formato de letra L, com todos os cantos retos e as dimensões indicadas na planta. "
                "A escola vai revestir todo esse piso com manta emborrachada. Quantos metros quadrados de manta serão necessários?"
            ),
            "options": [
                ("A", "$50\\text{ m}^2$"),
                ("B", "$44\\text{ m}^2$"),
                ("C", "$54\\text{ m}^2$"),
                ("D", "$60\\text{ m}^2$"),
                ("E", "$80\\text{ m}^2$"),
            ],
            "hint": "Divida a figura em dois retângulos ao longo da linha tracejada e some as áreas de cada parte.",
            "solution": (
                "Separando pela linha vertical tracejada, o retângulo da esquerda mede $4\\text{ m}$ por $8\\text{ m}$, com área $4 \\times 8 = 32\\text{ m}^2$. "
                "O retângulo da direita tem largura $10 - 4 = 6\\text{ m}$ e altura $3\\text{ m}$, com área $6 \\times 3 = 18\\text{ m}^2$. "
                "Somando ambas as regiões, obtemos $32 + 18 = 50\\text{ m}^2$."
            ),
            "proof": (
                "area = 4 * 8 + (10 - 4) * 3\n"
                "assert area == 50\n"
                "RESULT = str(area)\n"
            ),
            "expected": "50",
            "figure": ("mandacaru_b11_q01_patio_L.svg", "Planta em L com base 10 m, altura esquerda 8 m, largura superior 4 m e altura direita 3 m."),
            "card": (
                "Calcular área de polígono ortogonal em L por decomposição em retângulos",
                "Aditividade de áreas de dois retângulos disjuntos",
                "Quatro dimensões ortogonais externas de um polígono em L",
                "Área total do piso",
                "Contextualizar em revestimento de pátio infantil com planta ilustrada",
                True, "poligono_L_decomposicao",
            ),
        },
        # 02 - B
        {
            "idx": 2,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q14",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "medidas-de-tempo",
            "difficulty": "medio",
            "correct": "B",
            "domain": "viagens-regionais",
            "scenario": "Horário de chegada de ônibus intermunicipal em Mossoró",
            "title": "Previsão de chegada do ônibus",
            "statement": (
                "Um micro-ônibus escolar partiu de uma excursão ao museu exatamente às $14\\text{h}35\\text{min}$. "
                "Sabendo que a viagem de retorno durou $2\\text{h}45\\text{min}$ sem paradas, a que horas o veículo chegou ao destino?"
            ),
            "options": [
                ("A", "$16\\text{h}80\\text{min}$"),
                ("B", "$17\\text{h}20\\text{min}$"),
                ("C", "$17\\text{h}10\\text{min}$"),
                ("D", "$17\\text{h}30\\text{min}$"),
                ("E", "$18\\text{h}15\\text{min}$"),
            ],
            "hint": "Some primeiro as horas e os minutos separadamente e lembre-se de converter $60$ minutos em $1$ hora extra.",
            "solution": (
                "Somando os minutos: $35 + 45 = 80\\text{ min} = 1\\text{h}20\\text{min}$. "
                "Adicionando às horas ($14 + 2 = 16\\text{h}$), obtemos $16\\text{h} + 1\\text{h}20\\text{min} = 17\\text{h}20\\text{min}$."
            ),
            "proof": (
                "mins = 14 * 60 + 35 + 2 * 60 + 45\n"
                "h, m = divmod(mins, 60)\n"
                "assert (h, m) == (17, 20)\n"
                "RESULT = f'{h}h{m:02d}min'\n"
            ),
            "expected": "17h20min",
            "card": (
                "Somar intervalos horários em sistema sexagesimal (base 60)",
                "Adição de horas e minutos com transporte de 60 minutos para 1 hora",
                "Horário de partida e duração da viagem",
                "Horário exato de chegada",
                "Contextualizar em excursão escolar ao museu",
                False, None,
            ),
        },
        # 03 - C
        {
            "idx": 3,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q15",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "soma-de-impares",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "jogos-numericos",
            "scenario": "Pontuação de alvos numerados com números ímpares em brincadeira de quermesse",
            "title": "Soma dos alvos ímpares",
            "statement": (
                "Em uma barraquinha de argolas, os pinos premiados exibem todos os números naturais ímpares maiores que $10$ e menores que $24$. "
                "Se um jogador acertar todos esses pinos premiados uma vez cada, qual será a soma total dos pontos marcados?"
            ),
            "options": [("A", "$102$"), ("B", "$112$"), ("C", "$119$"), ("D", "$126$"), ("E", "$136$")],
            "hint": "Liste os ímpares de $11$ até $23$ e agrupe os pares simétricos cuja soma vale $34$.",
            "solution": (
                "Os ímpares entre $10$ e $24$ são $11, 13, 15, 17, 19, 21$ e $23$ (sete números). "
                "Agrupando extremos: $(11 + 23) + (13 + 21) + (15 + 19) + 17 = 34 + 34 + 34 + 17 = 119$."
            ),
            "proof": (
                "s = sum(k for k in range(11, 24, 2))\n"
                "assert s == 119\n"
                "RESULT = str(s)\n"
            ),
            "expected": "119",
            "card": (
                "Somar progressão de números ímpares em intervalo aberto",
                "Pareamento simétrico de extremos em sequência aritmética",
                "Intervalo aberto (10, 24) restrito a inteiros ímpares",
                "Soma total dos termos",
                "Ambientar em pontuação de barraquinha de argolas",
                False, None,
            ),
        },
        # 04 - D
        {
            "idx": 4,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q16",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "contagem-de-algarismos",
            "difficulty": "dificil",
            "correct": "D",
            "domain": "leitura-infantil",
            "scenario": "Numeração de caderno de histórias ilustradas de 1 a 45",
            "title": "Quantas vezes aparece o dígito 3",
            "statement": (
                "Um livrinho de lendas nordestinas tem suas páginas numeradas sequencialmente de $1$ até $45$. "
                "Quantas vezes o dígito $3$ aparece escrito ao longo de toda a numeração dessas páginas?"
            ),
            "options": [("A", "$10$"), ("B", "$13$"), ("C", "$14$"), ("D", "$15$"), ("E", "$16$")],
            "hint": "Conte separadamente quantas vezes o $3$ aparece nas unidades e quantas vezes aparece nas dezenas (atenção ao $33$!).",
            "solution": (
                "Nas unidades, o dígito $3$ surge em $3, 13, 23, 33$ e $43$ ($5$ vezes). "
                "Nas dezenas, ele surge em todos os números de $30$ a $39$ ($10$ vezes). "
                "No total, o dígito $3$ aparece $5 + 10 = 15$ vezes."
            ),
            "proof": (
                "cnt = sum(str(n).count('3') for n in range(1, 46))\n"
                "assert cnt == 15\n"
                "RESULT = str(cnt)\n"
            ),
            "expected": "15",
            "card": (
                "Contar ocorrências de um algarismo específico em intervalo de páginas",
                "Decomposição posicional em dezenas e unidades sem omitir repetições",
                "Sequência inteira de 1 a 45 e dígito alvo 3",
                "Contagem total de ocorrências do dígito",
                "Contextualizar em livrinho de lendas nordestinas",
                False, None,
            ),
        },
        # 05 - E
        {
            "idx": 5,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q17",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "quadrado-em-faixas",
            "difficulty": "dificil",
            "correct": "E",
            "domain": "horta-escolar",
            "scenario": "Canteiro quadrado subdividido em quatro faixas paralelas iguais",
            "title": "Faixas do canteiro quadrado",
            "statement": (
                "Um lote agrícola de contorno quadrado foi subdividido em $4$ tiras paralelas congruentes, "
                "cada tira com $3\\text{ m}$ de largura e estendendo-se de uma extremidade à outra do terreno. "
                "Qual é a extensão total, em metros quadrados, desse lote?"
            ),
            "options": [
                ("A", "$48\\text{ m}^2$"),
                ("B", "$64\\text{ m}^2$"),
                ("C", "$96\\text{ m}^2$"),
                ("D", "$120\\text{ m}^2$"),
                ("E", "$144\\text{ m}^2$"),
            ],
            "hint": "Como as $4$ faixas formam um quadrado, a soma de suas larguras é igual ao lado do quadrado.",
            "solution": (
                "Juntando as $4$ faixas de $3\\text{ m}$ de largura, obtemos o lado do canteiro quadrado: $L = 4 \\times 3 = 12\\text{ m}$. "
                "Logo, a área do quadrado inteiro é $12 \\times 12 = 144\\text{ m}^2$."
            ),
            "proof": (
                "L = 4 * 3\n"
                "area = L * L\n"
                "assert area == 144\n"
                "RESULT = str(area)\n"
            ),
            "expected": "144",
            "card": (
                "Determinar área de quadrado a partir da largura de faixas paralelas congruentes",
                "Relação entre número de partições paralelas, lado e área do quadrado",
                "4 faixas retangulares idênticas de largura 3 m",
                "Área total do quadrado",
                "Ambientar em canteiro escolar dividido em quatro faixas",
                False, None,
            ),
        },
        # 06 - A
        {
            "idx": 6,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q18",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "planificacao-cubo",
            "difficulty": "dificil",
            "correct": "A",
            "domain": "artesanato-escolar",
            "scenario": "Caixa cúbica sem tampa desmontada em oficina de reciclagem",
            "title": "Papelão da caixa cúbica aberta",
            "statement": (
                "Na oficina de reciclagem, Mateus abriu completamente uma caixa de papelão cúbica que não tinha tampa superior, "
                "deixando apenas o fundo e as quatro laterais. Sabendo que cada face quadrada possui área de $16\\text{ cm}^2$, "
                "qual é a área total de papelão usada nessa caixa?"
            ),
            "options": [
                ("A", "$80\\text{ cm}^2$"),
                ("B", "$64\\text{ cm}^2$"),
                ("C", "$96\\text{ cm}^2$"),
                ("D", "$72\\text{ cm}^2$"),
                ("E", "$112\\text{ cm}^2$"),
            ],
            "hint": "Um cubo completo tem $6$ faces; sem a tampa superior, quantas faces quadradas permanecem?",
            "solution": (
                "Sem a tampa superior, a caixa cúbica possui $5$ faces quadradas (o fundo e as $4$ paredes laterais). "
                "Como cada face tem $16\\text{ cm}^2$, a área total de papelão é $5 \\times 16 = 80\\text{ cm}^2$."
            ),
            "proof": (
                "a = 5 * 16\n"
                "assert a == 80\n"
                "RESULT = str(a)\n"
            ),
            "expected": "80",
            "card": (
                "Calcular área superficial de cubo aberto (sem tampa)",
                "Contagem de faces na planificação de hexaedro sem face superior",
                "Área unitária de uma face quadrada",
                "Soma das áreas das 5 faces",
                "Contextualizar em oficina escolar de reciclagem",
                False, None,
            ),
        },
        # 07 - B
        {
            "idx": 7,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q19",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "permutacao-com-elemento-fixo",
            "difficulty": "dificil",
            "correct": "B",
            "domain": "cotidiano-escolar",
            "scenario": "Foto de quatro amigas sentadas em banco da praça com uma posição fixa",
            "title": "A foto no banco da praça",
            "statement": (
                "Quatro amigas — Lia, Nina, Rosa e Tati — vão posar para uma foto sentadas em fila no banco da praça. "
                "Ficou combinado que Lia ocupará obrigatoriamente a extremidade esquerda. "
                "Quantas disposições distintas existem para as quatro amigas nessa foto?"
            ),
            "options": [("A", "$4$"), ("B", "$6$"), ("C", "$8$"), ("D", "$12$"), ("E", "$24$")],
            "hint": "Como Lia já está fixa na ponta esquerda, basta contar as ordens possíveis para as outras $3$ amigas.",
            "solution": (
                "Fixada Lia na primeira posição, restam $3$ lugares para Nina, Rosa e Tati. "
                "Há $3$ escolhas para o segundo lugar, $2$ para o terceiro e $1$ para o último, "
                "totalizando $3 \\times 2 \\times 1 = 6$ organizações diferentes."
            ),
            "proof": (
                "import math\n"
                "ans = math.factorial(3)\n"
                "assert ans == 6\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "6",
            "card": (
                "Contar permutações lineares com um elemento fixo na extremidade",
                "Fatorial dos elementos livres ($3! = 6$)",
                "Quatro pessoas com uma posição obrigatoriamente fixada",
                "Total de ordenações válidas",
                "Ambientar em fotografia de quatro amigas no banco da praça",
                False, None,
            ),
        },
        # 08 - C (SVG)
        {
            "idx": 8,
            "ref": "mandacaru:2025:Presencial:Cajuína:Q20",
            "level": "Cajuína",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "contagem-de-triangulos",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "festas-populares",
            "scenario": "Armação de madeira de bandeira triangular subdividida por varetas",
            "title": "Triângulos na armação da bandeira",
            "statement": (
                "Para construir uma grande bandeira triangular de festa junina, o professor montou a armação desenhada na figura, "
                "usando duas varetas internas que descem do topo até a base e uma travessa horizontal no meio. "
                "Quantos triângulos diferentes (pequenos, médios ou grandes) podem ser enxergados nessa armação?"
            ),
            "options": [("A", "$6$"), ("B", "$9$"), ("C", "$12$"), ("D", "$15$"), ("E", "$18$")],
            "hint": "Conte primeiro quantos triângulos têm base apoiada na travessa do meio e depois quantos têm base na linha inferior.",
            "solution": (
                "Considerando apenas a parte superior (acima da travessa horizontal), há $3$ triângulos simples, $2$ formados por pares adjacentes e $1$ grande, "
                "somando $3 + 2 + 1 = 6$ triângulos. "
                "Considerando os triângulos que vão do topo até a base inferior, encontramos novamente $3 + 2 + 1 = 6$ triângulos. "
                "Ao todo, existem $6 + 6 = 12$ triângulos."
            ),
            "proof": (
                "import math\n"
                "total = 2 * math.comb(4, 2)\n"
                "assert total == 12\n"
                "RESULT = str(total)\n"
            ),
            "expected": "12",
            "figure": ("mandacaru_b11_q08_triangulos.svg", "Triângulo com duas varetas partindo do vértice superior até a base e uma travessa horizontal cortando-o ao meio."),
            "card": (
                "Contar sistematicamente triângulos em malha radial com dois níveis horizontais",
                "Combinação de pares de raios multiplicada pelo número de bases paralelas",
                "Triângulo com 2 cevianas internas e 1 segmento paralelo à base",
                "Quantidade total de triângulos contidos na figura",
                "Contextualizar em armação de bandeira junina com ilustração",
                True, "triangulo_cevianas_travessa",
            ),
        },
        # 09 - D
        {
            "idx": 9,
            "ref": "mandacaru:2025:Presencial:Lampião:Q01",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "deducao-rotulos-trocados",
            "difficulty": "facil",
            "correct": "D",
            "domain": "feiras-livres",
            "scenario": "Três caixas de frutas tropicais com etiquetas trocadas na feira",
            "title": "Etiquetas trocadas na barraca de frutas",
            "statement": (
                "Em uma barraca de feira há três caixas opacas com as etiquetas \"Caju\", \"Goiaba\" e \"Misto\" (contendo caju e goiaba), "
                "porém todas as três etiquetas foram coladas nos lugares errados. "
                "Um feirante retira uma única fruta da caixa etiquetada \"Misto\" e verifica que ela é um caju. "
                "O que realmente existe dentro da caixa etiquetada \"Goiaba\"?"
            ),
            "options": [
                ("A", "Apenas cajus"),
                ("B", "Apenas goiabas"),
                ("C", "Está vazia"),
                ("D", "Caju e goiaba misturados"),
                ("E", "Os dados não permitem concluir"),
            ],
            "hint": "Como a caixa \"Misto\" está com rótulo errado e saiu um caju, ela só pode conter exclusivamente cajus.",
            "solution": (
                "Como todas as etiquetas estão incorretas, a caixa \"Misto\" não pode ser mista; ao sair um caju, concluímos que ela contém somente cajus. "
                "Restam as etiquetas \"Caju\" e \"Goiaba\" para os conteúdos \"apenas goiabas\" e \"misto\". "
                "Como a caixa etiquetada \"Goiaba\" não pode conter apenas goiabas, ela contém obrigatoriamente caju e goiaba misturados."
            ),
            "proof": (
                "import itertools\n"
                "labels = ['Caju', 'Goiaba', 'Misto']\n"
                "sols = []\n"
                "for p in itertools.permutations(labels):\n"
                "    # p[i] is real content of labels[i]\n"
                "    if all(p[i] != labels[i] for i in range(3)) and p[2] == 'Caju':\n"
                "        sols.append(p[1])\n"
                "assert sols == ['Misto']\n"
                "RESULT = sols[0]\n"
            ),
            "expected": "Misto",
            "card": (
                "Deduzir conteúdo real de caixas sob condição de desarranjo total de rótulos",
                "Eliminação em desarranjo de 3 elementos com uma observação amostral",
                "Três caixas com todos os rótulos errados e uma fruta retirada da caixa Misto",
                "Conteúdo verdadeiro da caixa rotulada Goiaba",
                "Contextualizar em barraca de frutas regionais na feira livre",
                False, None,
            ),
        },
        # 10 - E
        {
            "idx": 10,
            "ref": "mandacaru:2025:Presencial:Lampião:Q02",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "principio-multiplicativo",
            "difficulty": "facil",
            "correct": "E",
            "domain": "culinaria-regional",
            "scenario": "Montagem de tigelas de açaí com tamanhos e acompanhamentos",
            "title": "Tigelas de açaí na praça",
            "statement": (
                "Uma açaiteria oferece $3$ tamanhos de tigela (pequena, média ou grande) e $5$ opções de acompanhamento "
                "(granola, paçoca, banana, tapioca ou leite em pó). "
                "Escolhendo exatamente um tamanho e um acompanhamento, quantos pedidos distintos um cliente pode fazer?"
            ),
            "options": [("A", "$8$"), ("B", "$10$"), ("C", "$12$"), ("D", "$14$"), ("E", "$15$")],
            "hint": "Multiplique o número de tamanhos disponíveis pelo número de acompanhamentos.",
            "solution": (
                "Pelo princípio multiplicativo, cada um dos $3$ tamanhos pode ser combinado com qualquer um dos $5$ acompanhamentos, "
                "resultando em $3 \\times 5 = 15$ pedidos diferentes."
            ),
            "proof": (
                "ans = 3 * 5\n"
                "assert ans == 15\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "15",
            "card": (
                "Aplicar princípio multiplicativo a duas escolhas independentes",
                "Contagem de pares ordenados ($3 \\times 5$)",
                "Três opções de tamanho e cinco opções de acompanhamento",
                "Número total de pedidos distintos",
                "Ambientar em açaiteria de praça",
                False, None,
            ),
        },
        # 11 - A
        {
            "idx": 11,
            "ref": "mandacaru:2025:Presencial:Lampião:Q03",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "menor-caminho-em-estados",
            "difficulty": "facil",
            "correct": "A",
            "domain": "jogos-de-tabuleiro",
            "scenario": "Salto de sapinho em degraus numerados de 1 a 7",
            "title": "Saltos do sapinho na escada",
            "statement": (
                "Os $7$ degraus de uma escadaria escolar estão numerados de $1$ até $7$, da base ao topo. "
                "Um gafanhoto pousa inicialmente no degrau $1$ e, em cada pulo (permanecendo sempre entre os degraus $1$ e $7$), "
                "escolhe entre avançar $3$ degraus para cima ou recuar $2$ degraus para baixo. "
                "Qual é o menor total de pulos para o gafanhoto alcançar o degrau $3$?"
            ),
            "options": [("A", "$4$"), ("B", "$2$"), ("C", "$3$"), ("D", "$5$"), ("E", "$6$")],
            "hint": "Acompanhe os degraus alcançáveis a cada passo a partir do degrau $1$: $1 \\to 4 \\to 2 \\to \\dots$",
            "solution": (
                "Partindo do degrau $1$, o único salto possível é subir $3$ degraus, chegando ao degrau $4$ ($1^\\circ$ salto). "
                "Do $4$, descendo $2$ chegamos ao $2$ ($2^\\circ$ salto); subindo $3$ chegamos ao $5$ ($3^\\circ$ salto); "
                "e descendo $2$ chegamos ao $3$ ($4^\\circ$ salto). "
                "O caminho alternativo $1 \\to 4 \\to 7 \\to 5 \\to 3$ também usa $4$ saltos. Logo, o mínimo é $4$."
            ),
            "proof": (
                "from collections import deque\n"
                "q = deque([(1, 0)])\n"
                "seen = {1}\n"
                "ans = None\n"
                "while q:\n"
                "    pos, d = q.popleft()\n"
                "    if pos == 3:\n"
                "        ans = d\n"
                "        break\n"
                "    for nxt in (pos + 3, pos - 2):\n"
                "        if 1 <= nxt <= 7 and nxt not in seen:\n"
                "            seen.add(nxt)\n"
                "            q.append((nxt, d + 1))\n"
                "assert ans == 4\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "4",
            "card": (
                "Encontrar caminho mínimo em grafo linear com passos +3 e -2",
                "Busca em largura sobre estados inteiros restritos ao intervalo [1, 7]",
                "Estado inicial 1, alvo 3, operações +3 e -2 dentro de 1 a 7",
                "Número mínimo de movimentos",
                "Ambientar em brincadeira de sapinho saltando em degraus",
                False, None,
            ),
        },
        # 12 - B
        {
            "idx": 12,
            "ref": "mandacaru:2025:Presencial:Lampião:Q04",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "soma-angulos-triangulo",
            "difficulty": "facil",
            "correct": "B",
            "domain": "azulejaria-artesanal",
            "scenario": "Ângulo interno de azulejo pentagonal regular em calçada artística",
            "title": "Ângulo do azulejo pentagonal",
            "statement": (
                "Uma calçada artística emprega peças cerâmicas em formato de pentágono regular (cinco lados e cinco ângulos internos idênticos). "
                "Sabendo que os cinco ângulos internos de um pentágono somam $540^\\circ$, quanto mede cada ângulo interno dessa peça?"
            ),
            "options": [
                ("A", "$96^\\circ$"),
                ("B", "$108^\\circ$"),
                ("C", "$112^\\circ$"),
                ("D", "$120^\\circ$"),
                ("E", "$135^\\circ$"),
            ],
            "hint": "Como todos os $5$ ângulos internos são iguais, divida $540^\\circ$ por $5$.",
            "solution": (
                "Dividindo a soma total dos ângulos internos igualmente pelos $5$ vértices do pentágono regular, "
                "obtemos $\\frac{540^\\circ}{5} = 108^\\circ$."
            ),
            "proof": (
                "ang = 540 // 5\n"
                "assert ang == 108\n"
                "RESULT = str(ang)\n"
            ),
            "expected": "108",
            "card": (
                "Calcular ângulo interno de pentágono regular",
                "Divisão equitativa da soma angular 540 graus por 5 vértices",
                "Pentágono regular com soma angular conhecida",
                "Medida de cada ângulo interno",
                "Contextualizar em peças cerâmicas de calçada artística",
                False, None,
            ),
        },
        # 13 - C
        {
            "idx": 13,
            "ref": "mandacaru:2025:Presencial:Lampião:Q05",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "combinacoes-de-pares",
            "difficulty": "facil",
            "correct": "C",
            "domain": "esportes-escolares",
            "scenario": "Cumprimentos entre integrantes de equipe de robótica estudantil",
            "title": "Cumprimentos na equipe de robótica",
            "statement": (
                "Ao vencer uma etapa regional de robótica, os $6$ estudantes de uma equipe comemoraram cumprimentando-se com um toque de mãos, "
                "de forma que cada par de integrantes trocou exatamente um cumprimento. "
                "Quantos toques de mãos aconteceram ao todo?"
            ),
            "options": [("A", "$10$"), ("B", "$12$"), ("C", "$15$"), ("D", "$18$"), ("E", "$30$")],
            "hint": "Cada um dos $6$ estudantes cumprimenta $5$ colegas, mas cada par é contado duas vezes se apenas multiplicarmos $6 \\times 5$.",
            "solution": (
                "O número de pares distintos entre $6$ pessoas é dado por $\\frac{6 \\times 5}{2} = 15$ cumprimentos."
            ),
            "proof": (
                "import math\n"
                "ans = math.comb(6, 2)\n"
                "assert ans == 15\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "15",
            "card": (
                "Contar subconjuntos de 2 elementos em grupo de 6 pessoas",
                "Combinação simples $C(6, 2) = 15$",
                "Grupo de 6 integrantes trocando cumprimentos aos pares",
                "Total de pares distintos",
                "Ambientar em comemoração de equipe escolar de robótica",
                False, None,
            ),
        },
        # 14 - D (SVG)
        {
            "idx": 14,
            "ref": "mandacaru:2025:Presencial:Lampião:Q06",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "retas-paralelas-e-transversal",
            "difficulty": "facil",
            "correct": "D",
            "domain": "arquitetura-escolar",
            "scenario": "Planta quadrilátera de mirante escolar com três ângulos internos medidos",
            "title": "Quarto ângulo do mirante quadrilátero",
            "statement": (
                "O piso de um mirante escolar tem formato de quadrilátero convexo cujos ângulos internos conhecidos medem "
                "$95^\\circ$, $85^\\circ$ e $52^\\circ$, conforme o desenho. "
                "Quanto mede o quarto ângulo interno $\\alpha$ desse mirante?"
            ),
            "options": [
                ("A", "$52^\\circ$"),
                ("B", "$118^\\circ$"),
                ("C", "$122^\\circ$"),
                ("D", "$128^\\circ$"),
                ("E", "$138^\\circ$"),
            ],
            "hint": "Em qualquer quadrilátero convexo, os quatro ângulos internos somam exatamente $360^\\circ$.",
            "solution": (
                "Somando os três ângulos dados: $95^\\circ + 85^\\circ + 52^\\circ = 232^\\circ$. "
                "Subtraindo de $360^\\circ$, encontramos $\\alpha = 360^\\circ - 232^\\circ = 128^\\circ$."
            ),
            "proof": (
                "alpha = 360 - (95 + 85 + 52)\n"
                "assert alpha == 128\n"
                "RESULT = str(alpha)\n"
            ),
            "expected": "128",
            "figure": ("mandacaru_b11_q14_paralelas.svg", "Quadrilátero convexo com ângulos internos de 95 graus, 85 graus, 52 graus e alfa."),
            "card": (
                "Determinar quarto ângulo interno de quadrilátero convexo",
                "Soma dos ângulos internos de quadrilátero igual a 360 graus",
                "Três ângulos internos dados em graus",
                "Medida do quarto ângulo interno",
                "Ambientar em mirante escolar quadrilátero com esquema ilustrado",
                True, "quadrilatero_soma_360",
            ),
        },
        # 15 - E
        {
            "idx": 15,
            "ref": "mandacaru:2025:Presencial:Lampião:Q07",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "conversao-unidades-area",
            "difficulty": "facil",
            "correct": "E",
            "domain": "artesanato-regional",
            "scenario": "Tapete de sisal tecido em oficina artesanal na Bahia",
            "title": "Área do tapete de sisal",
            "statement": (
                "Uma artesã teceu uma esteira retangular de fibra de sisal medindo $150\\text{ cm}$ por $80\\text{ cm}$. "
                "Convertendo o resultado para metros quadrados, quanto mede a superfície dessa esteira?"
            ),
            "options": [
                ("A", "$0{,}12\\text{ m}^2$"),
                ("B", "$0{,}80\\text{ m}^2$"),
                ("C", "$1{,}05\\text{ m}^2$"),
                ("D", "$12\\text{ m}^2$"),
                ("E", "$1{,}20\\text{ m}^2$"),
            ],
            "hint": "Converta primeiro cada medida de centímetros para metros dividindo por $100$.",
            "solution": (
                "Convertendo para metros: $150\\text{ cm} = 1{,}5\\text{ m}$ e $80\\text{ cm} = 0{,}8\\text{ m}$. "
                "Multiplicando as dimensões, obtemos $1{,}5 \\times 0{,}8 = 1{,}20\\text{ m}^2$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "a = Fraction(150, 100) * Fraction(80, 100)\n"
                "assert a == Fraction(6, 5)\n"
                "RESULT = f'{float(a):.2f}'\n"
            ),
            "expected": "1.20",
            "card": (
                "Calcular área de retângulo com conversão de centímetros para metros quadrados",
                "Mudança de unidade linear antes do produto de dimensões",
                "Comprimento e largura de um tapete em centímetros",
                "Área expressa em metros quadrados",
                "Contextualizar em tapete artesanal de sisal",
                False, None,
            ),
        },
        # 16 - A
        {
            "idx": 16,
            "ref": "mandacaru:2025:Presencial:Lampião:Q08",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "contagem-com-restricao",
            "difficulty": "medio",
            "correct": "A",
            "domain": "tecnologia-escolar",
            "scenario": "Configuração de código de 3 dígitos em armário escolar",
            "title": "Códigos do armário da sala",
            "statement": (
                "Para trancar seu armário na escola, Caio precisa criar um código de $3$ dígitos usando somente os algarismos "
                "$2$, $4$, $6$ e $8$ (podendo repetir dígitos). Por segurança, o primeiro dígito não pode ser $2$. "
                "Quantos códigos diferentes Caio pode escolher?"
            ),
            "options": [("A", "$48$"), ("B", "$36$"), ("C", "$42$"), ("D", "$60$"), ("E", "$64$")],
            "hint": "Conte quantas escolhas existem para o $1^\\circ$ dígito (excluindo o $2$) e para cada um dos outros dois dígitos.",
            "solution": (
                "Para o primeiro dígito há $3$ escolhas ($4, 6$ ou $8$). "
                "Para o segundo e para o terceiro dígitos, como repetições são permitidas, há $4$ escolhas em cada posição. "
                "Portanto, o total de códigos possíveis é $3 \\times 4 \\times 4 = 48$."
            ),
            "proof": (
                "import itertools\n"
                "codes = [c for c in itertools.product([2, 4, 6, 8], repeat=3) if c[0] != 2]\n"
                "assert len(codes) == 48\n"
                "RESULT = str(len(codes))\n"
            ),
            "expected": "48",
            "card": (
                "Contar sequências de 3 símbolos com repetição permitida e restrição na primeira posição",
                "Princípio multiplicativo com domínio restrito no primeiro dígito",
                "Conjunto de 4 dígitos permitidos e exclusão de 1 dígito na primeira casa",
                "Total de códigos válidos",
                "Contextualizar em cadeado de armário escolar",
                False, None,
            ),
        },
        # 17 - B
        {
            "idx": 17,
            "ref": "mandacaru:2025:Presencial:Lampião:Q09",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "subtracao-de-areas",
            "difficulty": "medio",
            "correct": "B",
            "domain": "marcenaria-escolar",
            "scenario": "Chapa retangular de madeira com canto triangular chanfrado",
            "title": "Chapa de madeira com canto chanfrado",
            "statement": (
                "Uma folha retangular de cartolina mede $18\\text{ cm}$ por $10\\text{ cm}$. "
                "Com uma tesoura, recortou-se um canto triangular reto cujos lados perpendiculares sobre as bordas da folha medem $6\\text{ cm}$ e $8\\text{ cm}$. "
                "Quantos centímetros quadrados permanecem na cartolina após esse recorte?"
            ),
            "options": [
                ("A", "$132\\text{ cm}^2$"),
                ("B", "$156\\text{ cm}^2$"),
                ("C", "$160\\text{ cm}^2$"),
                ("D", "$164\\text{ cm}^2$"),
                ("E", "$172\\text{ cm}^2$"),
            ],
            "hint": "Calcule a área original do retângulo e subtraia a área do triângulo retângulo removido.",
            "solution": (
                "A chapa retangular original tem área $18 \\times 10 = 180\\text{ cm}^2$. "
                "O triângulo retângulo removido tem área $\\frac{6 \\times 8}{2} = 24\\text{ cm}^2$. "
                "Logo, a área restante é $180 - 24 = 156\\text{ cm}^2$."
            ),
            "proof": (
                "rest = 18 * 10 - (6 * 8) // 2\n"
                "assert rest == 156\n"
                "RESULT = str(rest)\n"
            ),
            "expected": "156",
            "card": (
                "Determinar área remanescente após recorte triangular em retângulo",
                "Subtração entre área do retângulo e área do triângulo retângulo",
                "Dimensões da chapa retangular e catetos do canto removido",
                "Área final da peça",
                "Ambientar em corte de chapa de compensado em marcenaria",
                False, None,
            ),
        },
        # 18 - C
        {
            "idx": 18,
            "ref": "mandacaru:2025:Presencial:Lampião:Q10",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "diagonais-de-poligono",
            "difficulty": "medio",
            "correct": "C",
            "domain": "design-geometrico",
            "scenario": "Painel de fios esticados entre vértices de moldura eneagonal",
            "title": "Fios internos na moldura de 9 lados",
            "statement": (
                "Em uma exposição de arte geométrica, uma moldura de madeira em formato de polígono convexo de $9$ lados (eneágono) "
                "tem pregos fixados em todos os seus vértices. Um artista esticará um barbante colorido ligando cada par de vértices "
                "não consecutivos (ou seja, todas as diagonais do polígono). Quantos barbantes serão esticados?"
            ),
            "options": [("A", "$18$"), ("B", "$24$"), ("C", "$27$"), ("D", "$36$"), ("E", "$54$")],
            "hint": "De cada um dos $9$ vértices partem $9 - 3 = 6$ diagonais, lembrando que cada diagonal liga dois vértices.",
            "solution": (
                "Em um polígono convexo de $n = 9$ lados, o número total de diagonais é "
                "$d = \\frac{n(n - 3)}{2} = \\frac{9 \\cdot 6}{2} = 27$."
            ),
            "proof": (
                "n = 9\n"
                "d = n * (n - 3) // 2\n"
                "assert d == 27\n"
                "RESULT = str(d)\n"
            ),
            "expected": "27",
            "card": (
                "Calcular número total de diagonais de um eneágono convexo",
                "Fórmula $d = n(n-3)/2$ para $n=9$",
                "Polígono convexo de 9 lados com pregos nos vértices",
                "Total de diagonais",
                "Contextualizar em arte geométrica com barbantes em moldura de madeira",
                False, None,
            ),
        },
        # 19 - D
        {
            "idx": 19,
            "ref": "mandacaru:2025:Presencial:Lampião:Q11",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "mdc",
            "difficulty": "medio",
            "correct": "D",
            "domain": "festas-populares",
            "scenario": "Corte de fitas coloridas de cetim para enfeites de chapéu de palha",
            "title": "Barbantes cortados sem sobras",
            "statement": (
                "Para montar pipas em uma oficina escolar, um monitor tem dois novelos de barbante: "
                "um amarelo com $84\\text{ cm}$ e outro azul com $126\\text{ cm}$. "
                "Ele pretende repartir ambos os novelos em segmentos idênticos, escolhendo a maior medida exata possível sem desperdiçar nada. "
                "Quantos centímetros medirá cada segmento?"
            ),
            "options": [("A", "$14\\text{ cm}$"), ("B", "$21\\text{ cm}$"), ("C", "$28\\text{ cm}$"), ("D", "$42\\text{ cm}$"), ("E", "$63\\text{ cm}$")],
            "hint": "O maior comprimento comum sem sobras é o máximo divisor comum entre $84$ e $126$.",
            "solution": (
                "Fatorando os comprimentos: $84 = 2^2 \\cdot 3 \\cdot 7$ e $126 = 2 \\cdot 3^2 \\cdot 7$. "
                "O máximo divisor comum é $\\operatorname{mdc}(84, 126) = 2 \\cdot 3 \\cdot 7 = 42\\text{ cm}$."
            ),
            "proof": (
                "import math\n"
                "g = math.gcd(84, 126)\n"
                "assert g == 42\n"
                "RESULT = str(g)\n"
            ),
            "expected": "42",
            "card": (
                "Determinar maior medida comum de divisão exata via MDC",
                "Fatoração prima ou algoritmo de Euclides para MDC(84, 126)",
                "Dois comprimentos de fita em centímetros",
                "Maior comprimento igual possível sem sobras",
                "Ambientar em confecção de enfeites de chapéu de palha",
                False, None,
            ),
        },
        # 20 - E (SVG)
        {
            "idx": 20,
            "ref": "mandacaru:2025:Presencial:Lampião:Q12",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "quadrado-pontos-medios",
            "difficulty": "medio",
            "correct": "E",
            "domain": "azulejaria-regional",
            "scenario": "Ladrilho quadrado com quadrado interno apoiado nos pontos médios",
            "title": "Ladrilho dos pontos médios",
            "statement": (
                "Um ladrilho hidráulico quadrado tem lado de $12\\text{ cm}$. "
                "Unindo os pontos médios consecutivos de seus quatro lados, formou-se um quadrado interno pintado de amarelo. "
                "Na ilustração, qual valor representa a área desse quadrado interno?"
            ),
            "options": [
                ("A", "$36\\text{ cm}^2$"),
                ("B", "$48\\text{ cm}^2$"),
                ("C", "$54\\text{ cm}^2$"),
                ("D", "$64\\text{ cm}^2$"),
                ("E", "$72\\text{ cm}^2$"),
            ],
            "hint": "Os quatro triângulos retângulos azuis nos cantos têm, juntos, a mesma área que o quadrado interno amarelo.",
            "solution": (
                "O quadrado externo tem área $12 \\times 12 = 144\\text{ cm}^2$. "
                "Cada um dos $4$ triângulos retângulos nos cantos possui catetos de $6\\text{ cm}$ e área $\\frac{6 \\times 6}{2} = 18\\text{ cm}^2$, "
                "somando $4 \\times 18 = 72\\text{ cm}^2$. "
                "Subtraindo da área externa, o quadrado interno mede $144 - 72 = 72\\text{ cm}^2$."
            ),
            "proof": (
                "area_ext = 12 * 12\n"
                "area_int = area_ext - 4 * (6 * 6 // 2)\n"
                "assert area_int == 72\n"
                "RESULT = str(area_int)\n"
            ),
            "expected": "72",
            "figure": ("mandacaru_b11_q20_quadrado.svg", "Quadrado externo de lado 12 cm contendo quadrado interno amarelo com vértices nos pontos médios dos lados."),
            "card": (
                "Calcular área de quadrado formado pelos pontos médios dos lados de um quadrado maior",
                "Subtração dos quatro triângulos congruentes dos cantos (razão de área 1/2)",
                "Lado de 12 cm do quadrado externo",
                "Área do quadrado inscrito nos pontos médios",
                "Contextualizar em desenho de ladrilho hidráulico colorido",
                True, "quadrado_pontos_medios",
            ),
        },
        # 21 - A
        {
            "idx": 21,
            "ref": "mandacaru:2025:Presencial:Lampião:Q13",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "volume-paralelepipedo",
            "difficulty": "medio",
            "correct": "A",
            "domain": "esportes-aquaticos",
            "scenario": "Capacidade em litros de piscina retangular de clube comunitário",
            "title": "Volume da piscina do clube",
            "statement": (
                "A piscina retangular de um clube comunitário mede $10\\text{ m}$ de comprimento, $5\\text{ m}$ de largura e "
                "mantém profundidade constante de $1{,}6\\text{ m}$. Sabendo que cada metro cúbico comporta exatamente $1\\,000\\text{ L}$, "
                "qual volume total de água, em litros, preenche integralmente essa piscina?"
            ),
            "options": [
                ("A", "$80\\,000\\text{ L}$"),
                ("B", "$8\\,000\\text{ L}$"),
                ("C", "$64\\,000\\text{ L}$"),
                ("D", "$96\\,000\\text{ L}$"),
                ("E", "$160\\,000\\text{ L}$"),
            ],
            "hint": "Calcule o volume em metros cúbicos multiplicando as três dimensões e depois multiplique por $1\\,000$.",
            "solution": (
                "O volume da piscina em metros cúbicos é $V = 10 \\times 5 \\times 1{,}6 = 80\\text{ m}^3$. "
                "Convertendo para litros: $80 \\times 1\\,000 = 80\\,000\\text{ L}$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "vol_L = int(10 * 5 * Fraction(16, 10) * 1000)\n"
                "assert vol_L == 80000\n"
                "RESULT = str(vol_L)\n"
            ),
            "expected": "80000",
            "card": (
                "Calcular capacidade em litros de paralelepípedo retângulo",
                "Produto das três dimensões e conversão de metros cúbicos para litros",
                "Comprimento, largura e profundidade uniforme de uma piscina",
                "Volume total em litros",
                "Ambientar em piscina de clube comunitário",
                False, None,
            ),
        },
        # 22 - B
        {
            "idx": 22,
            "ref": "mandacaru:2025:Presencial:Lampião:Q14",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "triangulo-isosceles-angulos",
            "difficulty": "medio",
            "correct": "B",
            "domain": "arquitetura-regional",
            "scenario": "Empena triangular simétrica de telhado em casa de sertão",
            "title": "Inclinação do telhado simétrico",
            "statement": (
                "A fachada triangular de um telhado tem forma de triângulo isósceles, com os dois caimentos laterais de mesmo comprimento. "
                "Sabendo que o ângulo no ponto mais alto do telhado (oposto à base horizontal) mede $36^\\circ$, "
                "quanto mede cada um dos dois ângulos iguais junto à base?"
            ),
            "options": [
                ("A", "$54^\\circ$"),
                ("B", "$72^\\circ$"),
                ("C", "$68^\\circ$"),
                ("D", "$74^\\circ$"),
                ("E", "$144^\\circ$"),
            ],
            "hint": "Subtraia $36^\\circ$ de $180^\\circ$ e divida o resultado igualmente entre os dois ângulos da base.",
            "solution": (
                "Se cada ângulo da base mede $\\beta$, temos $2\\beta + 36^\\circ = 180^\\circ \\implies 2\\beta = 144^\\circ \\implies \\beta = 72^\\circ$."
            ),
            "proof": (
                "beta = (180 - 36) // 2\n"
                "assert beta == 72\n"
                "RESULT = str(beta)\n"
            ),
            "expected": "72",
            "card": (
                "Determinar ângulos da base de um triângulo isósceles dado o ângulo do vértice",
                "Simetria de ângulos da base e soma angular igual a 180 graus",
                "Ângulo do vértice igual a 36 graus",
                "Medida de cada ângulo da base",
                "Contextualizar em fachada triangular de telhado simétrico",
                False, None,
            ),
        },
        # 23 - C
        {
            "idx": 23,
            "ref": "mandacaru:2025:Presencial:Lampião:Q15",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-e-perimetro-retangulo",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "agricultura-familiar",
            "scenario": "Roçado retangular cujo comprimento é o triplo da largura",
            "title": "Cerca ao redor do roçado",
            "statement": (
                "Uma plantação retangular de mandioca possui o lado maior igual ao triplo do lado menor e ocupa exatamente $147\\text{ m}^2$. "
                "Qual é o perímetro completo dessa plantação?"
            ),
            "options": [("A", "$42\\text{ m}$"), ("B", "$49\\text{ m}$"), ("C", "$56\\text{ m}$"), ("D", "$63\\text{ m}$"), ("E", "$70\\text{ m}$")],
            "hint": "Chamando a largura de $x$, o comprimento é $3x$ e a área vale $3x^2 = 147$.",
            "solution": (
                "Sendo $x$ a largura, o comprimento vale $3x$. Pela área, temos $x \\cdot 3x = 147 \\implies 3x^2 = 147 \\implies x^2 = 49 \\implies x = 7\\text{ m}$. "
                "Assim, as dimensões são $7\\text{ m}$ e $21\\text{ m}$, e o contorno total mede $2 \\cdot (7 + 21) = 56\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "x = int(math.isqrt(147 // 3))\n"
                "perim = 2 * (x + 3 * x)\n"
                "assert perim == 56\n"
                "RESULT = str(perim)\n"
            ),
            "expected": "56",
            "card": (
                "Obter perímetro de retângulo a partir da área e da razão entre dimensões",
                "Equação quadrática pura ($3x^2 = A$) seguida de soma dos lados",
                "Razão 3:1 entre lados e área de 147 m²",
                "Perímetro total do retângulo",
                "Ambientar em roçado retangular de mandioca",
                False, None,
            ),
        },
        # 24 - D
        {
            "idx": 24,
            "ref": "mandacaru:2025:Presencial:Lampião:Q16",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-triangulo-em-paralelogramo",
            "difficulty": "dificil",
            "correct": "D",
            "domain": "cartografia-escolar",
            "scenario": "Cálculo da área real de praça a partir de planta em escala 1:200",
            "title": "Área real da praça na maquete",
            "statement": (
                "Na maquete arquitetônica de uma praça do Vale do São Francisco, construída na escala $1 : 200$ "
                "(cada $1\\text{ cm}$ na maquete corresponde a $200\\text{ cm}$ reais), o pátio central retangular "
                "mede $6\\text{ cm}$ por $9\\text{ cm}$. Qual é a área real desse pátio, expressa em metros quadrados?"
            ),
            "options": [
                ("A", "$108\\text{ m}^2$"),
                ("B", "$144\\text{ m}^2$"),
                ("C", "$180\\text{ m}^2$"),
                ("D", "$216\\text{ m}^2$"),
                ("E", "$270\\text{ m}^2$"),
            ],
            "hint": "Converta primeiro cada lado da maquete para metros reais (multiplicando por $200$ e dividindo por $100$) antes de multiplicar os dois lados.",
            "solution": (
                "Na escala $1 : 200$, cada $1\\text{ cm}$ equivale a $200\\text{ cm} = 2\\text{ m}$ reais. "
                "Assim, as dimensões reais do pátio são $6 \\times 2 = 12\\text{ m}$ e $9 \\times 2 = 18\\text{ m}$. "
                "A área real é $12 \\times 18 = 216\\text{ m}^2$."
            ),
            "proof": (
                "w = 6 * 200 // 100\n"
                "h = 9 * 200 // 100\n"
                "area = w * h\n"
                "assert area == 216\n"
                "RESULT = str(area)\n"
            ),
            "expected": "216",
            "card": (
                "Calcular área real a partir de dimensões em maquete e fator de escala linear",
                "Escalonamento quadrático de área ($A_{\\text{real}} = k^2 A_{\\text{maquete}}$)",
                "Escala 1:200 e retângulo de 6 cm por 9 cm na maquete",
                "Área real em metros quadrados",
                "Ambientar em maquete arquitetônica de praça do Vale do São Francisco",
                False, None,
            ),
        },
        # 25 - E
        {
            "idx": 25,
            "ref": "mandacaru:2025:Presencial:Lampião:Q17",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "coroa-circular",
            "difficulty": "dificil",
            "correct": "E",
            "domain": "esportes-escolares",
            "scenario": "Pista circular em formato de anel ao redor de jardim escolar",
            "title": "Pista em anel ao redor do jardim",
            "statement": (
                "Ao redor de um canteiro circular de raio $r = 6\\text{ m}$, a prefeitura construiu uma pista de caminhada em formato de coroa circular "
                "cujo contorno externo tem raio $R = 10\\text{ m}$ (compartilhando o mesmo centro do canteiro). "
                "Tomando $3{,}14$ como valor aproximado de $\\pi$, quantos metros quadrados mede a superfície dessa pista?"
            ),
            "options": [
                ("A", "$50{,}24\\text{ m}^2$"),
                ("B", "$113{,}04\\text{ m}^2$"),
                ("C", "$125{,}60\\text{ m}^2$"),
                ("D", "$188{,}40\\text{ m}^2$"),
                ("E", "$200{,}96\\text{ m}^2$"),
            ],
            "hint": "Subtraia a área do círculo interno ($\\pi r^2$) da área do círculo externo ($\\pi R^2$).",
            "solution": (
                "A área da coroa circular é dada por $A = \\pi(R^2 - r^2) = \\pi(10^2 - 6^2) = \\pi(100 - 36) = 64\\pi$. "
                "Usando $\\pi \\approx 3{,}14$, obtemos $64 \\times 3{,}14 = 200{,}96\\text{ m}^2$."
            ),
            "proof": (
                "from decimal import Decimal\n"
                "a = Decimal('3.14') * (10**2 - 6**2)\n"
                "assert a == Decimal('200.96')\n"
                "RESULT = str(a)\n"
            ),
            "expected": "200.96",
            "card": (
                "Calcular área aproximada de coroa circular com pi = 3,14",
                "Diferença entre áreas de dois círculos concêntricos ($\\pi(R^2 - r^2)$)",
                "Raio interno 6 m, raio externo 10 m e aproximação de pi",
                "Área da coroa circular em metros quadrados",
                "Ambientar em pista de caminhada circular ao redor de canteiro",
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
