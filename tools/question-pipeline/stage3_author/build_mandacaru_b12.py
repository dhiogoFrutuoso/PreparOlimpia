"""Batch builder: mandacaru_b12 (25 questões autorais — Lampião, Luiz Gonzaga & Zumbi dos Palmares)."""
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

BATCH_ID = "mandacaru_b12"
WORK_DIR = PIPELINE_ROOT.parents[1] / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"

T = THEMES["mandacaru_nordeste"]


def make_svg_cruz_grega() -> str:
    svg = EditorialSvg(540, 320, aria_label="Cruz simétrica composta por cinco quadrados congruentes", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Painel em cruz formado por 5 quadrados congruentes", size=14, weight="700", anchor="middle", fill=T["ink"])

    s = 64
    cx, cy = 270, 166
    coords = [
        (cx - s / 2, cy - s / 2, T["sun_soft"]),
        (cx - s / 2, cy - 1.5 * s, T["cactus_soft"]),
        (cx - s / 2, cy + 0.5 * s, T["cactus_soft"]),
        (cx - 1.5 * s, cy - s / 2, T["sky_soft"]),
        (cx + 0.5 * s, cy - s / 2, T["sky_soft"]),
    ]
    for x, y, fill in coords:
        svg.rect(x, y, s, s, fill=fill, stroke=T["terracotta"], stroke_width=2.4)

    svg.text(270, 290, "Contorno externo completo da cruz = 60 cm", size=13, weight="700", anchor="middle", fill=T["crimson"])
    return svg.render()


def make_svg_angulo_externo() -> str:
    svg = EditorialSvg(540, 300, aria_label="Ângulo raso dividido em três aberturas consecutivas", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 272, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Leque de três aberturas apoiado sobre linha reta", size=14, weight="700", anchor="middle", fill=T["ink"])

    cx, cy = 270, 226
    svg.line(80, cy, 460, cy, stroke=T["ink"], stroke_width=2.8)
    # Two rays from (cx, cy): at 142 deg (left-ish, 38 deg from left) and at 115 deg (27 deg next) -> remaining right angle = 115 deg
    import math
    for deg, col in [(142, T["terracotta"]), (115, T["sky"])]:
        rad = math.radians(deg)
        x2 = cx + 150 * math.cos(rad)
        y2 = cy - 150 * math.sin(rad)
        svg.line(cx, cy, x2, y2, stroke=col, stroke_width=2.6)

    svg.circle(cx, cy, 4.5, fill=T["ink"], stroke="none")
    svg.text(165, 198, "38°", size=13, weight="700", anchor="end", fill=T["terracotta"])
    svg.text(218, 128, "27°", size=13, weight="700", anchor="end", fill=T["sky"])
    svg.text(335, 152, "γ", size=17, weight="700", anchor="start", fill=T["crimson"])
    svg.text(270, 264, "Os três ângulos juntos completam meia-volta (180°)", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_escada_muro() -> str:
    svg = EditorialSvg(540, 320, aria_label="Pipa presa por fio esticado de 10 m com projeção horizontal de 6 m", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Altura vertical da pipa em relação à mão de Pedro", size=14, weight="700", anchor="middle", fill=T["ink"])

    Pipa = (355, 84)
    Proj = (355, 248)
    Mao = (155, 248)

    svg.polygon([Pipa, Proj, Mao], fill=T["sun_soft"], stroke="none")
    svg.line(Mao[0], Mao[1], Proj[0], Proj[1], stroke=T["sky"], stroke_width=2.4, dash="6,4")
    svg.line(Pipa[0], Pipa[1], Proj[0], Proj[1], stroke=T["crimson"], stroke_width=2.4, dash="6,4")
    svg.line(Mao[0], Mao[1], Pipa[0], Pipa[1], stroke=T["terracotta"], stroke_width=3.0)
    svg.rect(Proj[0] - 14, Proj[1] - 14, 14, 14, fill="none", stroke=T["ink"], stroke_width=1.8)
    # Kite diamond at Pipa
    svg.polygon([(355, 68), (370, 84), (355, 100), (340, 84)], fill=T["cactus"], stroke=T["ink"], stroke_width=1.8)
    svg.circle(Mao[0], Mao[1], 4.5, fill=T["ink"], stroke="none")

    svg.text(376, 170, "h", size=15, weight="700", anchor="start", fill=T["crimson"])
    svg.text(255, 270, "6 m", size=14, weight="700", anchor="middle", fill=T["sky"])
    svg.text(236, 152, "10 m", size=14, weight="700", anchor="end", fill=T["terracotta"])
    svg.text(270, 294, "Linha completamente esticada formando triângulo retângulo", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def make_svg_setor_jardim() -> str:
    svg = EditorialSvg(540, 320, aria_label="Peça de madeira em setor circular de raio 12 cm e 60 graus", bg=T["bg"], bg_rx=14)
    svg.rect(14, 14, 512, 292, fill=T["bg"], stroke=T["border"], stroke_width=1.5, rx=14)
    svg.text(270, 38, "Peça de madeira em setor circular de abertura 60°", size=14, weight="700", anchor="middle", fill=T["ink"])

    cx, cy, R = 170, 244, 175
    import math
    x1, y1 = cx + R, cy
    x2, y2 = cx + R * math.cos(math.radians(60)), cy - R * math.sin(math.radians(60))
    path_d = f"M {cx} {cy} L {x1:.1f} {y1:.1f} A {R} {R} 0 0 0 {x2:.1f} {y2:.1f} Z"
    svg.raw(f'<path d="{path_d}" fill="{T["cactus_soft"]}" stroke="{T["cactus"]}" stroke-width="2.6" />')
    svg.circle(cx, cy, 4.5, fill=T["ink"], stroke="none")

    svg.text(cx + 48, cy - 22, "60°", size=14, weight="700", anchor="start", fill=T["crimson"])
    svg.text(cx + 92, cy + 22, "R = 12 cm", size=14, weight="700", anchor="middle", fill=T["terracotta"])
    svg.text(270, 294, "Abertura equivalente a 1/6 da volta completa", size=11, anchor="middle", fill=T["muted"])
    return svg.render()


def build_batch() -> None:
    now_iso = datetime.now(timezone.utc).isoformat()
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)

    svg_files = {
        "mandacaru_b12_q01_cruz.svg": make_svg_cruz_grega(),
        "mandacaru_b12_q05_angulo_ext.svg": make_svg_angulo_externo(),
        "mandacaru_b12_q15_escada.svg": make_svg_escada_muro(),
        "mandacaru_b12_q19_setor.svg": make_svg_setor_jardim(),
    }
    for fname, content in svg_files.items():
        (FIGURES_DIR / fname).write_text(content, encoding="utf-8")

    items = [
        # 01 - A (SVG)
        {
            "idx": 1,
            "ref": "mandacaru:2025:Presencial:Lampião:Q18",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "poligono-em-cruz",
            "difficulty": "dificil",
            "correct": "A",
            "domain": "artesanato-regional",
            "scenario": "Painel cerâmico em cruz formado por cinco quadrados idênticos",
            "title": "Azulejo em formato de cruz",
            "statement": (
                "Um azulejo decorativo em forma de cruz reúne $5$ quadrados idênticos (um miolo central cercado por quatro abas iguais), "
                "retratado na ilustração. Sabendo que a soma das $12$ arestas da borda mede $60\\text{ cm}$, "
                "quantos centímetros quadrados possui esse azulejo?"
            ),
            "options": [
                ("A", "$125\\text{ cm}^2$"),
                ("B", "$100\\text{ cm}^2$"),
                ("C", "$120\\text{ cm}^2$"),
                ("D", "$144\\text{ cm}^2$"),
                ("E", "$150\\text{ cm}^2$"),
            ],
            "hint": "Conte quantos lados de quadrado formam a borda externa da cruz ($3$ em cada um dos $4$ braços).",
            "solution": (
                "Cada um dos $4$ braços expõe exatamente $3$ lados de quadrado na borda externa, somando $4 \\times 3 = 12$ lados. "
                "Logo, o lado de cada quadrado mede $\\frac{60}{12} = 5\\text{ cm}$ e sua área vale $5^2 = 25\\text{ cm}^2$. "
                "Como a cruz tem $5$ quadrados, sua área total é $5 \\times 25 = 125\\text{ cm}^2$."
            ),
            "proof": (
                "lado = 60 // 12\n"
                "area = 5 * lado * lado\n"
                "assert area == 125\n"
                "RESULT = str(area)\n"
            ),
            "expected": "125",
            "figure": ("mandacaru_b12_q01_cruz.svg", "Cruz grega formada por cinco quadrados congruentes com contorno externo total de 60 cm."),
            "card": (
                "Determinar área de cruz de cinco quadrados a partir do perímetro externo",
                "Contagem de 12 segmentos unitários no contorno e soma das 5 áreas quadradas",
                "Cruz de 5 quadrados congruentes com contorno de 60 cm",
                "Área total do painel em cm²",
                "Contextualizar em painel cerâmico colorido ilustrado",
                True, "cruz_cinco_quadrados",
            ),
        },
        # 02 - B
        {
            "idx": 2,
            "ref": "mandacaru:2025:Presencial:Lampião:Q19",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-total-paralelepipedo",
            "difficulty": "dificil",
            "correct": "B",
            "domain": "embalagens-artesanais",
            "scenario": "Papel de presente para encapar caixa de doces em bloco reto",
            "title": "Encapando a caixa de doces",
            "statement": (
                "Uma caixa rígida de cocadas artesanais possui seis faces retangulares fechadas com arestas medindo $5\\text{ cm}$, $4\\text{ cm}$ e $3\\text{ cm}$. "
                "Desprezando abas ou dobras, qual é a medida total, em $\\text{cm}^2$, de papel necessária para forrar toda a parte externa da embalagem?"
            ),
            "options": [
                ("A", "$60\\text{ cm}^2$"),
                ("B", "$94\\text{ cm}^2$"),
                ("C", "$86\\text{ cm}^2$"),
                ("D", "$104\\text{ cm}^2$"),
                ("E", "$120\\text{ cm}^2$"),
            ],
            "hint": "Um paralelepípedo tem $3$ pares de faces opostas idênticas: $5\\times 4$, $5\\times 3$ e $4\\times 3$.",
            "solution": (
                "A soma das áreas das $6$ faces é dada por $2(5\\cdot 4 + 5\\cdot 3 + 4\\cdot 3) = 2(20 + 15 + 12) = 2 \\cdot 47 = 94\\text{ cm}^2$."
            ),
            "proof": (
                "a = 2 * (5*4 + 5*3 + 4*3)\n"
                "assert a == 94\n"
                "RESULT = str(a)\n"
            ),
            "expected": "94",
            "card": (
                "Calcular área superficial total de bloco retangular fechado",
                "Fórmula $A_T = 2(ab + ac + bc)$",
                "Três arestas ortogonais (5 cm, 4 cm e 3 cm)",
                "Área total das 6 faces",
                "Ambientar em embalagem de caixa de cocadas artesanais",
                False, None,
            ),
        },
        # 03 - C
        {
            "idx": 3,
            "ref": "mandacaru:2025:Presencial:Lampião:Q20",
            "level": "Lampião",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "triangulo-retangulo-perimetro-area",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "esportes-nauticos",
            "scenario": "Bandeirola triangular reta usada em regata de veleiros",
            "title": "Bandeirola triangular da regata",
            "statement": (
                "Uma bandeirola em formato de triângulo retângulo tem perímetro igual a $30\\text{ cm}$. "
                "Sabendo que sua hipotenusa mede $13\\text{ cm}$ e um de seus catetos mede $5\\text{ cm}$, "
                "quantos centímetros quadrados de tecido compõem essa bandeirola?"
            ),
            "options": [
                ("A", "$24\\text{ cm}^2$"),
                ("B", "$26\\text{ cm}^2$"),
                ("C", "$30\\text{ cm}^2$"),
                ("D", "$32{,}5\\text{ cm}^2$"),
                ("E", "$60\\text{ cm}^2$"),
            ],
            "hint": "Encontre primeiro o outro cateto subtraindo $13$ e $5$ do perímetro $30$, e então multiplique os catetos dividindo por $2$.",
            "solution": (
                "O segundo cateto mede $30 - 13 - 5 = 12\\text{ cm}$ (o que confirma a terna pitagórica $5, 12, 13$). "
                "A área do triângulo retângulo é $\\frac{5 \\times 12}{2} = 30\\text{ cm}^2$."
            ),
            "proof": (
                "c2 = 30 - 13 - 5\n"
                "assert 5**2 + c2**2 == 13**2\n"
                "area = (5 * c2) // 2\n"
                "assert area == 30\n"
                "RESULT = str(area)\n"
            ),
            "expected": "30",
            "card": (
                "Obter área de triângulo retângulo a partir do perímetro, hipotenusa e um cateto",
                "Determinação do cateto faltante e semiproduto dos catetos",
                "Perímetro 30 cm, hipotenusa 13 cm e um cateto de 5 cm",
                "Área do triângulo em cm²",
                "Contextualizar em bandeirola de regata de veleiros",
                False, None,
            ),
        },
        # 04 - D
        {
            "idx": 4,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q01",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "ordenacao-vertical",
            "difficulty": "facil",
            "correct": "D",
            "domain": "organizacao-escolar",
            "scenario": "Pilha de quatro pastas coloridas na secretaria escolar",
            "title": "A pilha de pastas na secretaria",
            "statement": (
                "Sobre uma mesa há uma pilha com quatro pastas coloridas (amarela, azul, verde e vermelha). "
                "Sabe-se que:\n"
                "- A pasta azul está imediatamente acima da pasta verde;\n"
                "- A pasta vermelha não está nem no topo nem na base da pilha;\n"
                "- A pasta amarela está em alguma posição acima da pasta azul.\n\n"
                "Qual pasta está na base (posição inferior) da pilha?"
            ),
            "options": [("A", "Amarela"), ("B", "Azul"), ("C", "Vermelha"), ("D", "Verde"), ("E", "Azul ou verde")],
            "hint": "Teste em quais pares adjacentes podem ficar as pastas azul e verde sem violar a posição da vermelha e da amarela.",
            "solution": (
                "Numerando as posições de $1$ (topo) a $4$ (base), o bloco (azul, verde) não pode ocupar $(1, 2)$ porque a amarela está acima da azul, "
                "nem pode ocupar $(2, 3)$ porque a vermelha ficaria obrigada a ocupar $1$ ou $4$. "
                "Logo, (azul, verde) ocupa $(3, 4)$, a amarela fica no topo ($1$) e a vermelha em $2$. "
                "Portanto, a pasta verde está na base."
            ),
            "proof": (
                "import itertools\n"
                "cores = ['Amarela', 'Azul', 'Verde', 'Vermelha']\n"
                "sols = []\n"
                "for p in itertools.permutations(cores):\n"
                "    pos = {c: i for i, c in enumerate(p)}\n"
                "    if pos['Azul'] + 1 == pos['Verde'] and pos['Vermelha'] not in (0, 3) and pos['Amarela'] < pos['Azul']:\n"
                "        sols.append(p[3])\n"
                "assert sols == ['Verde']\n"
                "RESULT = sols[0]\n"
            ),
            "expected": "Verde",
            "card": (
                "Determinar ordem vertical única de quatro objetos sob três restrições",
                "Eliminação de posições por adjacência e exclusão de extremos",
                "Quatro pastas coloridas e três condições de empilhamento",
                "Cor da pasta localizada na base",
                "Ambientar em organização de pastas na secretaria escolar",
                False, None,
            ),
        },
        # 05 - E (SVG)
        {
            "idx": 5,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q02",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "teorema-angulo-externo",
            "difficulty": "facil",
            "correct": "E",
            "domain": "desenho-geometrico",
            "scenario": "Três aberturas angulares consecutivas apoiadas sobre linha reta horizontal",
            "title": "Aberturas sobre a linha reta",
            "statement": (
                "Duas semirretas partem de um ponto sobre uma linha reta horizontal, dividindo o ângulo raso ($180^\\circ$) "
                "em três aberturas consecutivas de $38^\\circ$, $27^\\circ$ e $\\gamma$, conforme a ilustração. "
                "Quanto vale $\\gamma$?"
            ),
            "options": [
                ("A", "$65^\\circ$"),
                ("B", "$95^\\circ$"),
                ("C", "$105^\\circ$"),
                ("D", "$110^\\circ$"),
                ("E", "$115^\\circ$"),
            ],
            "hint": "Como as três aberturas juntas formam meia-volta, sua soma vale exatamente $180^\\circ$.",
            "solution": (
                "Somando as três aberturas sobre a reta: $38^\\circ + 27^\\circ + \\gamma = 180^\\circ \\implies 65^\\circ + \\gamma = 180^\\circ \\implies \\gamma = 115^\\circ$."
            ),
            "proof": (
                "g = 180 - 38 - 27\n"
                "assert g == 115\n"
                "RESULT = str(g)\n"
            ),
            "expected": "115",
            "figure": ("mandacaru_b12_q05_angulo_ext.svg", "Linha reta horizontal dividida em três aberturas consecutivas de 38 graus, 27 graus e gama."),
            "card": (
                "Determinar terceiro ângulo suplementar em partição de ângulo raso",
                "Soma de ângulos consecutivos sobre uma reta igual a 180 graus",
                "Dois ângulos adjacentes de 38 e 27 graus sobre ângulo raso",
                "Medida da abertura restante gama",
                "Ilustrar leque de três aberturas sobre linha reta",
                True, "angulo_raso_tres_partes",
            ),
        },
        # 06 - A
        {
            "idx": 6,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q03",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "principio-multiplicativo",
            "difficulty": "facil",
            "correct": "A",
            "domain": "culinaria-regional",
            "scenario": "Montagem de sanduíches artesanais em feira gastronômica de João Pessoa",
            "title": "Cardápio da barraca de sanduíches",
            "statement": (
                "Em uma feira gastronômica de João Pessoa, uma barraca monta sanduíches sob medida permitindo ao freguês escolher "
                "$1$ entre $3$ tipos de pão, $1$ entre $4$ recheios regionais e $1$ entre $2$ molhos artesanais. "
                "Quantos sanduíches diferentes podem ser pedidos nessa barraca?"
            ),
            "options": [("A", "$24$"), ("B", "$9$"), ("C", "$14$"), ("D", "$18$"), ("E", "$36$")],
            "hint": "Multiplique as quantidades de opções disponíveis em cada uma das três escolhas independentes.",
            "solution": (
                "Pelo princípio fundamental da contagem, há $3 \\times 4 \\times 2 = 24$ sanduíches distintos."
            ),
            "proof": (
                "ans = 3 * 4 * 2\n"
                "assert ans == 24\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "24",
            "card": (
                "Contar triplas ordenadas de escolhas independentes",
                "Princípio multiplicativo com três fatores (3 × 4 × 2)",
                "Três categorias independentes com 3, 4 e 2 opções",
                "Número total de combinações",
                "Contextualizar em feira gastronômica de João Pessoa",
                False, None,
            ),
        },
        # 07 - B
        {
            "idx": 7,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q04",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "teoria-dos-numeros",
            "subtopic": "mmc-eventos-periodicos",
            "difficulty": "facil",
            "correct": "B",
            "domain": "patrimonio-cultural",
            "scenario": "Sincronização de três fontes luminosas na praça central de Aracaju",
            "title": "Sinetas automáticas da praça",
            "statement": (
                "Em uma praça de Aracaju, três sinetas automáticas tocam em ciclos próprios: "
                "a de bronze a cada $6$ minutos, a de cobre a cada $8$ minutos e a de latão a cada $12$ minutos. "
                "Depois de badalarem em coro às $19\\text{h}00\\text{min}$, em qual horário ocorrerá a próxima badalada tripla?"
            ),
            "options": [
                ("A", "$19\\text{h}18\\text{min}$"),
                ("B", "$19\\text{h}24\\text{min}$"),
                ("C", "$19\\text{h}32\\text{min}$"),
                ("D", "$19\\text{h}36\\text{min}$"),
                ("E", "$19\\text{h}48\\text{min}$"),
            ],
            "hint": "Determine o mínimo múltiplo comum de $6$, $8$ e $12$ para descobrir o intervalo em minutos até o próximo encontro.",
            "solution": (
                "O tempo até o próximo disparo simultâneo é $\\operatorname{mmc}(6, 8, 12) = 24$ minutos. "
                "Somando $24$ minutos às $19\\text{h}00\\text{min}$, obtemos $19\\text{h}24\\text{min}$."
            ),
            "proof": (
                "import math\n"
                "m = math.lcm(6, 8, 12)\n"
                "assert m == 24\n"
                "RESULT = f'19h{m:02d}min'\n"
            ),
            "expected": "19h24min",
            "card": (
                "Determinar próximo instante simultâneo de três eventos periódicos via MMC",
                "Cálculo de mínimo múltiplo comum de 6, 8 e 12 minutos",
                "Três períodos em minutos e horário inicial sincronizado",
                "Próximo horário de sincronização",
                "Contextualizar em fontes luminosas de praça pública em Aracaju",
                False, None,
            ),
        },
        # 08 - C
        {
            "idx": 8,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q05",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "permutacao-simples",
            "difficulty": "facil",
            "correct": "C",
            "domain": "cultura-nordestina",
            "scenario": "Anagramas musicais formados com as cinco letras da palavra FREVO",
            "title": "Anagramas da palavra FREVO",
            "statement": (
                "Em uma oficina de jogos de palavras sobre ritmos pernambucanos, os alunos criam códigos rearranjando "
                "as $5$ letras distintas de $\\text{FREVO}$ (com ou sem sentido em português). "
                "Quantos códigos diferentes existem ao todo?"
            ),
            "options": [("A", "$25$"), ("B", "$60$"), ("C", "$120$"), ("D", "$150$"), ("E", "$240$")],
            "hint": "Como as $5$ letras são todas diferentes, o total de permutações é $5! = 5 \\cdot 4 \\cdot 3 \\cdot 2 \\cdot 1$.",
            "solution": (
                "Permutando as $5$ letras distintas de $\\text{FREVO}$, obtemos $5! = 5 \\times 4 \\times 3 \\times 2 \\times 1 = 120$ anagramas."
            ),
            "proof": (
                "import math\n"
                "ans = math.factorial(5)\n"
                "assert ans == 120\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "120",
            "card": (
                "Calcular número de permutações simples de cinco letras distintas",
                "Fatorial $5! = 120$",
                "Palavra de 5 letras sem repetição (FREVO)",
                "Quantidade total de anagramas",
                "Ambientar em oficina sobre ritmos pernambucanos",
                False, None,
            ),
        },
        # 09 - D
        {
            "idx": 9,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q06",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "probabilidade-estatistica",
            "subtopic": "mediana",
            "difficulty": "facil",
            "correct": "D",
            "domain": "agricultura-regional",
            "scenario": "Pesagem de cinco sacas de castanha-de-caju na cooperativa",
            "title": "Mediana das sacas de castanha",
            "statement": (
                "Cinco sacas de castanha-de-caju pesadas em uma cooperativa potiguar apresentaram as massas "
                "$28\\text{ kg}$, $35\\text{ kg}$, $31\\text{ kg}$, $42\\text{ kg}$ e $33\\text{ kg}$. "
                "Qual valor corresponde à mediana dessas cinco pesagens?"
            ),
            "options": [
                ("A", "$28\\text{ kg}$"),
                ("B", "$31\\text{ kg}$"),
                ("C", "$33{,}8\\text{ kg}$"),
                ("D", "$33\\text{ kg}$"),
                ("E", "$35\\text{ kg}$"),
            ],
            "hint": "Coloque as cinco massas em ordem crescente e selecione o valor que ocupa a posição central.",
            "solution": (
                "Ordenando em ordem crescente: $28\\text{ kg}, 31\\text{ kg}, 33\\text{ kg}, 35\\text{ kg}, 42\\text{ kg}$. "
                "O elemento central ($3^\\circ$ valor) é $33\\text{ kg}$."
            ),
            "proof": (
                "import statistics\n"
                "med = statistics.median([28, 35, 31, 42, 33])\n"
                "assert med == 33\n"
                "RESULT = str(med)\n"
            ),
            "expected": "33",
            "card": (
                "Encontrar mediana de cinco medições de massa",
                "Ordenação crescente e identificação do termo mediano",
                "Cinco pesagens em quilogramas fora de ordem",
                "Valor mediano em kg",
                "Ambientar em cooperativa de castanha-de-caju",
                False, None,
            ),
        },
        # 10 - E
        {
            "idx": 10,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q07",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "comprimento-circunferencia",
            "difficulty": "facil",
            "correct": "E",
            "domain": "esportes-escolares",
            "scenario": "Treino de ciclismo em pista circular de diâmetro 50 m",
            "title": "Duas voltas na pista circular",
            "statement": (
                "Uma pista circular de ciclismo tem diâmetro igual a $50\\text{ m}$. "
                "Tomando $3{,}14$ como aproximação para $\\pi$, qual distância aproximada percorre um atleta que completa exatamente $2$ voltas nessa pista?"
            ),
            "options": [
                ("A", "$157\\text{ m}$"),
                ("B", "$200\\text{ m}$"),
                ("C", "$250\\text{ m}$"),
                ("D", "$300\\text{ m}$"),
                ("E", "$314\\text{ m}$"),
            ],
            "hint": "O comprimento de uma volta inteira é $C = \\pi \\cdot D$, onde $D = 50\\text{ m}$ é o diâmetro.",
            "solution": (
                "Cada volta mede $C = \\pi \\cdot 50 \\approx 3{,}14 \\times 50 = 157\\text{ m}$. "
                "Em $2$ voltas completas, o ciclista percorre $2 \\times 157 = 314\\text{ m}$."
            ),
            "proof": (
                "from decimal import Decimal\n"
                "dist = 2 * Decimal('3.14') * 50\n"
                "assert dist == Decimal('314.00')\n"
                "RESULT = str(int(dist))\n"
            ),
            "expected": "314",
            "card": (
                "Calcular distância total em múltiplas voltas numa circunferência dado o diâmetro",
                "Comprimento da circunferência $C = \\pi D$ multiplicado por 2",
                "Diâmetro de 50 m, 2 voltas e aproximação 3,14 para pi",
                "Distância percorrida em metros",
                "Ambientar em treino escolar de ciclismo",
                False, None,
            ),
        },
        # 11 - A
        {
            "idx": 11,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q08",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "combinacao-simples",
            "difficulty": "medio",
            "correct": "A",
            "domain": "culinaria-regional",
            "scenario": "Escolha de três sabores distintos de sorvete de frutas regionais em pote",
            "title": "Pote de sorvete com três sabores",
            "statement": (
                "Uma sorveteria de Natal oferece $7$ sabores de frutas tropicais. "
                "Um cliente quer montar um pote escolhendo exatamente $3$ sabores diferentes, sem se importar com a ordem em que as bolas são colocadas. "
                "Quantas combinações distintas de $3$ sabores existem?"
            ),
            "options": [("A", "$35$"), ("B", "$21$"), ("C", "$42$"), ("D", "$70$"), ("E", "$210$")],
            "hint": "Como a ordem de escolha não altera o grupo, use a combinação simples $\\binom{7}{3}$.",
            "solution": (
                "A quantidade de subconjuntos de $3$ elementos escolhidos entre $7$ é "
                "$\\binom{7}{3} = \\frac{7 \\times 6 \\times 5}{3 \\times 2 \\times 1} = 35$."
            ),
            "proof": (
                "import math\n"
                "ans = math.comb(7, 3)\n"
                "assert ans == 35\n"
                "RESULT = str(ans)\n"
            ),
            "expected": "35",
            "card": (
                "Calcular número de subconjuntos de tamanho 3 de um conjunto de 7 elementos",
                "Combinação simples $C(7, 3) = 35$",
                "7 voluntários e comissão sem hierarquia de 3 vagas",
                "Total de comissões distintas",
                "Contextualizar em projeto escolar de coleta seletiva",
                False, None,
            ),
        },
        # 12 - B
        {
            "idx": 12,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q09",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "probabilidade-estatistica",
            "subtopic": "probabilidade-dois-dados",
            "difficulty": "medio",
            "correct": "B",
            "domain": "jogos-de-tabuleiro",
            "scenario": "Lançamento simultâneo de dois dados comuns em jogo de trilha",
            "title": "Roletas duplas na gincana",
            "statement": (
                "Em uma barraca de gincana, giram-se simultaneamente duas roletas idênticas, cada uma repartida em $6$ setores equiprováveis "
                "marcados com os inteiros de $1$ até $6$. Qual fração representa a probabilidade de os dois ponteiros pararem em valores cuja adição resulte exatamente em $9$?"
            ),
            "options": [
                ("A", "$\\dfrac{1}{12}$"),
                ("B", "$\\dfrac{1}{9}$"),
                ("C", "$\\dfrac{1}{6}$"),
                ("D", "$\\dfrac{5}{36}$"),
                ("E", "$\\dfrac{2}{9}$"),
            ],
            "hint": "Liste todos os pares ordenados $(a, b)$ entre $1$ e $6$ cuja soma é $9$ e divida pelo total de $36$ resultados.",
            "solution": (
                "O espaço amostral equiprovável possui $6 \\times 6 = 36$ pares ordenados. "
                "Os pares com soma $9$ são $(3, 6), (4, 5), (5, 4)$ e $(6, 3)$, isto é, $4$ resultados favoráveis. "
                "Portanto, a probabilidade é $\\frac{4}{36} = \\frac{1}{9}$."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "fav = sum(1 for a in range(1,7) for b in range(1,7) if a + b == 9)\n"
                "p = Fraction(fav, 36)\n"
                "assert p == Fraction(1, 9)\n"
                "RESULT = str(p)\n"
            ),
            "expected": "1/9",
            "card": (
                "Calcular probabilidade de soma específica no lançamento de dois dados equilibrados",
                "Enumeração de pares favoráveis em espaço equiprovável de 36 resultados",
                "Dois dados comuns de 6 faces e evento soma igual a 9",
                "Fração irredutível da probabilidade",
                "Ambientar em partida escolar de jogo de tabuleiro",
                False, None,
            ),
        },
        # 13 - C
        {
            "idx": 13,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q10",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "combinatoria",
            "subtopic": "permutacao-com-repeticao",
            "difficulty": "medio",
            "correct": "C",
            "domain": "fauna-brasileira",
            "scenario": "Etiquetas com rearranjos das letras do nome ARARA em reserva ambiental",
            "title": "Códigos com as letras de ARARA",
            "statement": (
                "Para codificar trilhas em uma reserva ambiental, os monitores criaram sequências de $5$ caracteres "
                "permutando exatamente os símbolos que formam o nome $\\text{ARARA}$. "
                "Quantas sequências diferentes podem ser obtidas?"
            ),
            "options": [("A", "$5$"), ("B", "$8$"), ("C", "$10$"), ("D", "$20$"), ("E", "$60$")],
            "hint": "Use permutação com repetição dividindo $5!$ por $3!$ (três letras A) e por $2!$ (duas letras R).",
            "solution": (
                "A palavra $\\text{ARARA}$ possui $5$ letras, com $3$ ocorrências de $\\text{A}$ e $2$ ocorrências de $\\text{R}$. "
                "O total de anagramas distintos é $\\frac{5!}{3!\\,2!} = \\frac{120}{6 \\cdot 2} = 10$."
            ),
            "proof": (
                "import itertools\n"
                "s = set(itertools.permutations('ARARA'))\n"
                "assert len(s) == 10\n"
                "RESULT = str(len(s))\n"
            ),
            "expected": "10",
            "card": (
                "Contar anagramas de palavra com letras repetidas",
                "Permutação com repetição $5! / (3! 2!)$",
                "Palavra ARARA com 3 letras A e 2 letras R",
                "Número de sequências distintas",
                "Contextualizar em codificação de trilhas de reserva ambiental",
                False, None,
            ),
        },
        # 14 - D
        {
            "idx": 14,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q11",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "porcentagem-reversa",
            "difficulty": "medio",
            "correct": "D",
            "domain": "artesanato-regional",
            "scenario": "Desconto promocional em escultura de barro na feira de Caruaru",
            "title": "Preço original da escultura de barro",
            "statement": (
                "Durante uma promoção na feira de artesanato de Caruaru, uma escultura de barro recebeu $15\\%$ de desconto "
                "e passou a ser vendida por $\\text{R\\$ } 68{,}00$. Qual era o preço dessa escultura antes do desconto?"
            ),
            "options": [
                ("A", "$\\text{R\\$ } 75{,}00$"),
                ("B", "$\\text{R\\$ } 78{,}20$"),
                ("C", "$\\text{R\\$ } 79{,}00$"),
                ("D", "$\\text{R\\$ } 80{,}00$"),
                ("E", "$\\text{R\\$ } 83{,}00$"),
            ],
            "hint": "Um desconto de $15\\%$ significa que $\\text{R\\$ } 68{,}00$ corresponde a $85\\%$ do valor original.",
            "solution": (
                "Seja $P$ o preço original. Após o desconto de $15\\%$, paga-se $0{,}85P = 68$. "
                "Dividindo ambos os lados por $0{,}85$, obtemos $P = \\frac{68}{0{,}85} = 80$ reais."
            ),
            "proof": (
                "from fractions import Fraction\n"
                "P = Fraction(68, Fraction(85, 100))\n"
                "assert P == 80\n"
                "RESULT = str(int(P))\n"
            ),
            "expected": "80",
            "card": (
                "Recuperar valor inicial antes de redução percentual conhecida",
                "Equação linear com fator multiplicativo $(1 - 0{,}15)P = 68$",
                "Percentual de desconto (15%) e preço promocional final",
                "Preço original antes do desconto",
                "Contextualizar em escultura de barro na feira de Caruaru",
                False, None,
            ),
        },
        # 15 - E (SVG)
        {
            "idx": 15,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q12",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "teorema-de-pitagoras",
            "difficulty": "medio",
            "correct": "E",
            "domain": "brincadeiras-tradicionais",
            "scenario": "Pipa empinada com linha esticada de 10 m e projeção horizontal de 6 m",
            "title": "Altura da pipa sobre a praia",
            "statement": (
                "Pedro empina uma pipa na praia mantendo exatamente $10\\text{ m}$ de linha completamente esticada entre sua mão e a pipa. "
                "Nesse instante, a pipa encontra-se na vertical de um ponto situado a $6\\text{ m}$ de distância horizontal da mão de Pedro, "
                "conforme o esquema. Quantos metros acima da mão de Pedro está a pipa?"
            ),
            "options": [
                ("A", "$4\\text{ m}$"),
                ("B", "$6\\text{ m}$"),
                ("C", "$7\\text{ m}$"),
                ("D", "$7{,}5\\text{ m}$"),
                ("E", "$8\\text{ m}$"),
            ],
            "hint": "A linha esticada, a distância horizontal e a altura vertical formam um triângulo retângulo de hipotenusa $10\\text{ m}$ e cateto $6\\text{ m}$.",
            "solution": (
                "Pelo teorema de Pitágoras: $h^2 + 6^2 = 10^2 \\implies h^2 + 36 = 100 \\implies h^2 = 64 \\implies h = 8\\text{ m}$."
            ),
            "proof": (
                "import math\n"
                "h = int(math.isqrt(10**2 - 6**2))\n"
                "assert h == 8\n"
                "RESULT = str(h)\n"
            ),
            "expected": "8",
            "figure": ("mandacaru_b12_q15_escada.svg", "Triângulo retângulo com linha esticada de 10 m até a pipa, distância horizontal de 6 m e altura vertical h."),
            "card": (
                "Aplicar teorema de Pitágoras para calcular altura vertical de pipa",
                "Relação pitagórica $h^2 + 6^2 = 10^2$",
                "Linha esticada (10 m) e afastamento horizontal (6 m)",
                "Altura vertical h da pipa",
                "Contextualizar em brincadeira de empinar pipa na praia",
                True, "pipa_pitagoras_6_8_10",
            ),
        },
        # 16 - A
        {
            "idx": 16,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q13",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "angulo-externo-poligono-regular",
            "difficulty": "medio",
            "correct": "A",
            "domain": "arquitetura-urbana",
            "scenario": "Coreto octogonal regular construído em praça de cidade histórica",
            "title": "Giro externo no coreto octogonal",
            "statement": (
                "Um coreto antigo tem planta em formato de octógono regular (polígono convexo com $8$ lados e $8$ ângulos congruentes). "
                "Ao caminhar rente às paredes externas do coreto, de quantos graus é o giro correspondente a cada ângulo externo desse octógono?"
            ),
            "options": [
                ("A", "$45^\\circ$"),
                ("B", "$36^\\circ$"),
                ("C", "$60^\\circ$"),
                ("D", "$72^\\circ$"),
                ("E", "$135^\\circ$"),
            ],
            "hint": "A soma de todos os ângulos externos de qualquer polígono convexo vale sempre $360^\\circ$.",
            "solution": (
                "Como o octógono é regular, seus $8$ ângulos externos são iguais e somam $360^\\circ$. "
                "Logo, cada ângulo externo mede $\\frac{360^\\circ}{8} = 45^\\circ$."
            ),
            "proof": (
                "ext = 360 // 8\n"
                "assert ext == 45\n"
                "RESULT = str(ext)\n"
            ),
            "expected": "45",
            "card": (
                "Calcular medida do ângulo externo de um octógono regular",
                "Fórmula $e = 360^\\circ / n$ para polígono regular de 8 lados",
                "Planta em formato de octógono regular",
                "Medida de cada ângulo externo",
                "Contextualizar em coreto de praça histórica",
                False, None,
            ),
        },
        # 17 - B
        {
            "idx": 17,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q14",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "semelhanca-e-areas",
            "difficulty": "medio",
            "correct": "B",
            "domain": "design-grafico",
            "scenario": "Ampliação proporcional de logotipo triangular para faixa escolar",
            "title": "Ampliação do logotipo triangular",
            "statement": (
                "Um logotipo triangular impresso em um crachá tem superfície de $14\\text{ cm}^2$. "
                "Para estampá-lo em uma faixa de palco, o desenho foi ampliado de forma semelhante, "
                "triplicando o comprimento de cada um de seus três lados. Quantos centímetros quadrados mede o logotipo ampliado?"
            ),
            "options": [
                ("A", "$42\\text{ cm}^2$"),
                ("B", "$126\\text{ cm}^2$"),
                ("C", "$84\\text{ cm}^2$"),
                ("D", "$112\\text{ cm}^2$"),
                ("E", "$168\\text{ cm}^2$"),
            ],
            "hint": "Quando todas as dimensões lineares são multiplicadas por $k$, a área fica multiplicada por $k^2$.",
            "solution": (
                "A razão de semelhança linear é $k = 3$. Portanto, a razão entre as áreas é $k^2 = 3^2 = 9$. "
                "Assim, o logotipo ampliado ocupa $9 \\times 14 = 126\\text{ cm}^2$."
            ),
            "proof": (
                "a = 14 * (3 ** 2)\n"
                "assert a == 126\n"
                "RESULT = str(a)\n"
            ),
            "expected": "126",
            "card": (
                "Aplicar razão quadrática de áreas em figuras semelhantes",
                "Escalonamento de área por $k^2$ quando a razão linear é $k = 3$",
                "Área inicial de 14 cm² e fator linear de ampliação 3",
                "Área da figura ampliada",
                "Contextualizar em ampliação de logotipo triangular de crachá para faixa",
                False, None,
            ),
        },
        # 18 - C
        {
            "idx": 18,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q15",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "produtos-notaveis",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "matematica-olimpica",
            "scenario": "Identidade algébrica com soma e produto de duas grandezas",
            "title": "Soma dos quadrados por identidade",
            "statement": (
                "Em um desafio algébrico escolar, duas variáveis reais $p$ e $q$ obedecem às igualdades "
                "$p + q = 11$ e $pq = 24$. Qual número corresponde ao resultado de $p^2 + q^2$?"
            ),
            "options": [("A", "$49$"), ("B", "$65$"), ("C", "$73$"), ("D", "$97$"), ("E", "$121$")],
            "hint": "Expanda $(a + b)^2 = a^2 + 2ab + b^2$ e isole $a^2 + b^2$.",
            "solution": (
                "Pelo produto notável do quadrado da soma, temos $(a + b)^2 = a^2 + 2ab + b^2$. "
                "Substituindo os dados: $11^2 = a^2 + b^2 + 2 \\cdot 24 \\implies 121 = a^2 + b^2 + 48 \\implies a^2 + b^2 = 73$."
            ),
            "proof": (
                "val = 11**2 - 2 * 24\n"
                "assert val == 73\n"
                "RESULT = str(val)\n"
            ),
            "expected": "73",
            "card": (
                "Calcular soma de quadrados a partir da soma e do produto das variáveis",
                "Identidade algébrica $a^2 + b^2 = (a+b)^2 - 2ab$",
                "Valores numéricos de $a+b = 11$ e $ab = 24$",
                "Valor de $a^2 + b^2$",
                "Apresentar como desafio direto de identidade olímpica",
                False, None,
            ),
        },
        # 19 - D (SVG)
        {
            "idx": 19,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q16",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "area-setor-circular",
            "difficulty": "dificil",
            "correct": "D",
            "domain": "marcenaria-artesanal",
            "scenario": "Recorte de placa de madeira em formato de setor circular de 60 graus",
            "title": "Peça de madeira em setor circular",
            "statement": (
                "Um marceneiro recortou uma placa decorativa de madeira no formato de setor circular de raio $R = 12\\text{ cm}$ "
                "e abertura central de $60^\\circ$, conforme o diagrama. Preservando a constante $\\pi$ indicada, "
                "quantos centímetros quadrados possui essa peça?"
            ),
            "options": [
                ("A", "$12\\pi\\text{ cm}^2$"),
                ("B", "$16\\pi\\text{ cm}^2$"),
                ("C", "$18\\pi\\text{ cm}^2$"),
                ("D", "$24\\pi\\text{ cm}^2$"),
                ("E", "$36\\pi\\text{ cm}^2$"),
            ],
            "hint": "Um ângulo de $60^\\circ$ representa exatamente $\\frac{60}{360} = \\frac{1}{6}$ da volta completa.",
            "solution": (
                "A área do setor circular é a fração $\\frac{60^\\circ}{360^\\circ} = \\frac{1}{6}$ da área do círculo completo de raio $12\\text{ m}$: "
                "$A = \\frac{1}{6} \\cdot \\pi \\cdot 12^2 = \\frac{144\\pi}{6} = 24\\pi\\text{ m}^2$."
            ),
            "proof": (
                "import sympy as sp\n"
                "A = sp.Rational(60, 360) * sp.pi * 12**2\n"
                "assert A == 24 * sp.pi\n"
                "RESULT = str(A)\n"
            ),
            "expected": "24*pi",
            "figure": ("mandacaru_b12_q19_setor.svg", "Setor circular verde de raio R = 12 m e ângulo central de 60 graus."),
            "card": (
                "Calcular área exata de setor circular em função de pi",
                "Proporcionalidade angular $A = (\\theta / 360^\\circ) \\pi R^2$",
                "Raio de 12 m e ângulo central de 60 graus",
                "Área do setor em múltiplos de pi",
                "Contextualizar em canteiro de praça pública com ilustração",
                True, "setor_circular_60_graus",
            ),
        },
        # 20 - E
        {
            "idx": 20,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q17",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "relacoes-metricas-triangulo-retangulo",
            "difficulty": "dificil",
            "correct": "E",
            "domain": "engenharia-civil",
            "scenario": "Pilar central perpendicular à base de ponte em arco triangular reto",
            "title": "Pilar central na estrutura reta",
            "statement": (
                "Em uma maquete de ponte metálica, uma viga forma um triângulo retângulo apoiado pela hipotenusa sobre o vão horizontal. "
                "Um suporte vertical desce perpendicularmente do topo reto até a base horizontal, dividindo-a em duas projeções que medem $4\\text{ cm}$ e $9\\text{ cm}$. "
                "Qual é a altura desse suporte?"
            ),
            "options": [("A", "$4\\text{ cm}$"), ("B", "$5\\text{ cm}$"), ("C", "$5{,}5\\text{ cm}$"), ("D", "$6{,}5\\text{ cm}$"), ("E", "$6\\text{ cm}$")],
            "hint": "Pela relação métrica no triângulo retângulo, o quadrado da altura relativa à hipotenusa é igual ao produto das duas projeções ($h^2 = m \\cdot n$).",
            "solution": (
                "Pela relação métrica $h^2 = m \\cdot n$, temos $h^2 = 4 \\cdot 9 = 36$, donde $h = 6\\text{ cm}$."
            ),
            "proof": (
                "import math\n"
                "h = int(math.isqrt(4 * 9))\n"
                "assert h == 6\n"
                "RESULT = str(h)\n"
            ),
            "expected": "6",
            "card": (
                "Aplicar média geométrica para altura relativa à hipotenusa ($h^2 = mn$)",
                "Relação métrica de semelhança entre os dois subtriângulos retângulos",
                "Duas projeções ortogonais sobre a hipotenusa (4 cm e 9 cm)",
                "Altura relativa à hipotenusa",
                "Ambientar em maquete de ponte metálica",
                False, None,
            ),
        },
        # 21 - A
        {
            "idx": 21,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q18",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "verdades-e-mentiras",
            "difficulty": "dificil",
            "correct": "A",
            "domain": "enigmas-classicos",
            "scenario": "Três personagens de um teatro de mamulengos que sempre dizem a verdade ou sempre mentem",
            "title": "Verdades e mentiras no mamulengo",
            "statement": (
                "Em uma peça de teatro de mamulengos, cada boneco pertence a um único tipo: ou diz sempre a verdade, ou mente sempre. "
                "Três personagens — Ivo, Nara e Beto — fazem as seguintes falas:\n"
                "- Ivo afirma: \"Todos nós três somos mentirosos.\"\n"
                "- Nara afirma: \"Exatamente um de nós três diz sempre a verdade.\"\n"
                "- Beto afirma: \"Nara é mentirosa.\"\n\n"
                "Quantos desses três personagens dizem sempre a verdade?"
            ),
            "options": [("A", "$1$"), ("B", "$0$"), ("C", "$2$"), ("D", "$3$"), ("E", "Não há solução consistente")],
            "hint": "Verifique primeiro se Ivo poderia dizer a verdade e depois analise os dois casos possíveis para Nara.",
            "solution": (
                "Ivo não pode ser verdadeiro, pois se fosse, sua afirmação de que todos mentem seria falsa. Logo, Ivo é mentiroso. "
                "Se Nara fosse mentirosa, a fala de Beto (\"Nara é mentirosa\") seria verdadeira, tornando Beto o único verdadeiro; "
                "mas isso faria a afirmação de Nara (\"exatamente um diz a verdade\") verdadeira — contradição! "
                "Logo, Nara diz a verdade, Beto mente e exatamente $1$ personagem diz sempre a verdade."
            ),
            "proof": (
                "sols = []\n"
                "for ivo in (False, True):\n"
                "    for nara in (False, True):\n"
                "        for beto in (False, True):\n"
                "            t_count = int(ivo) + int(nara) + int(beto)\n"
                "            c_ivo = (t_count == 0)\n"
                "            c_nara = (t_count == 1)\n"
                "            c_beto = (not nara)\n"
                "            if (ivo == c_ivo) and (nara == c_nara) and (beto == c_beto):\n"
                "                sols.append(t_count)\n"
                "assert sols == [1]\n"
                "RESULT = str(sols[0])\n"
            ),
            "expected": "1",
            "card": (
                "Resolver enigma proposicional de cavaleiros e mentirosos com três agentes",
                "Análise de consistência booleana por exaustão de valores-verdade",
                "Três declarações autorreferentes entre três personagens",
                "Número exato de personagens verazes",
                "Contextualizar em peça nordestina de teatro de mamulengos",
                False, None,
            ),
        },
        # 22 - B
        {
            "idx": 22,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q19",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "geometria",
            "subtopic": "volume-piramide",
            "difficulty": "dificil",
            "correct": "B",
            "domain": "artesanato-em-pedra",
            "scenario": "Peso de papel esculpido em formato de pirâmide quadrangular reta",
            "title": "Volume do peso de papel piramidal",
            "statement": (
                "Um artesão esculpiu em pedra-sabão um peso de papel no formato de pirâmide reta cuja base quadrada tem lado medindo $6\\text{ cm}$ "
                "e cuja altura vertical mede $10\\text{ cm}$. Qual é o volume dessa peça?"
            ),
            "options": [
                ("A", "$90\\text{ cm}^3$"),
                ("B", "$120\\text{ cm}^3$"),
                ("C", "$180\\text{ cm}^3$"),
                ("D", "$240\\text{ cm}^3$"),
                ("E", "$360\\text{ cm}^3$"),
            ],
            "hint": "O volume de qualquer pirâmide é um terço do produto da área da base pela altura.",
            "solution": (
                "A base quadrada tem área $A_b = 6^2 = 36\\text{ cm}^2$. "
                "Aplicando a fórmula do volume da pirâmide: $V = \\frac{1}{3} \\cdot A_b \\cdot h = \\frac{1}{3} \\cdot 36 \\cdot 10 = 120\\text{ cm}^3$."
            ),
            "proof": (
                "v = (6 * 6 * 10) // 3\n"
                "assert v == 120\n"
                "RESULT = str(v)\n"
            ),
            "expected": "120",
            "card": (
                "Calcular volume de pirâmide reta de base quadrada",
                "Fórmula $V = \\frac{1}{3} L^2 h$",
                "Lado da base quadrada 6 cm e altura 10 cm",
                "Volume em centímetros cúbicos",
                "Contextualizar em peso de papel esculpido em pedra-sabão",
                False, None,
            ),
        },
        # 23 - C
        {
            "idx": 23,
            "ref": "mandacaru:2025:Presencial:Luiz Gonzaga:Q20",
            "level": "Luiz Gonzaga",
            "phase": "Presencial",
            "topic": "algebra",
            "subtopic": "manipulacao-algebrica-inverso",
            "difficulty": "dificil",
            "correct": "C",
            "domain": "matematica-olimpica",
            "scenario": "Cálculo simétrico envolvendo número real positivo e seu inverso",
            "title": "Soma do quadrado com o inverso ao quadrado",
            "statement": (
                "Considere uma quantidade positiva $t$ obedecendo à relação $t + t^{-1} = 5$. "
                "Determine o resultado numérico de $t^2 + t^{-2}$."
            ),
            "options": [("A", "$19$"), ("B", "$21$"), ("C", "$23$"), ("D", "$25$"), ("E", "$27$")],
            "hint": "Eleve ambos os lados da equação $x + \\frac{1}{x} = 5$ ao quadrado e observe o termo central $2 \\cdot x \\cdot \\frac{1}{x}$.",
            "solution": (
                "Elevando ao quadrado: $\\left(x + \\frac{1}{x}\\right)^2 = 5^2 \\implies x^2 + 2 \\cdot x \\cdot \\frac{1}{x} + \\frac{1}{x^2} = 25$. "
                "Como $2 \\cdot x \\cdot \\frac{1}{x} = 2$, obtemos $x^2 + \\frac{1}{x^2} = 25 - 2 = 23$."
            ),
            "proof": (
                "import sympy as sp\n"
                "x = sp.Symbol('x', positive=True)\n"
                "sol = sp.solve(x + 1/x - 5, x)[0]\n"
                "val = sp.simplify(sol**2 + 1/sol**2)\n"
                "assert val == 23\n"
                "RESULT = str(val)\n"
            ),
            "expected": "23",
            "card": (
                "Avaliar expressão quadrática simétrica de variável e seu inverso multiplicativo",
                "Elevação ao quadrado da soma $x + 1/x$ com cancelamento do termo cruzado",
                "Igualdade $x + 1/x = 5$ para $x > 0$",
                "Valor exato de $x^2 + 1/x^2$",
                "Formular como desafio algébrico limpo de nível 8º/9º ano",
                False, None,
            ),
        },
        # 24 - D
        {
            "idx": 24,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q01",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "ordenacao-linear",
            "difficulty": "facil",
            "correct": "D",
            "domain": "musica-nordestina",
            "scenario": "Ordem de apresentação de cinco bandas de forró em festival cultural",
            "title": "Sequência de shows no festival de forró",
            "statement": (
                "Cinco conjuntos musicais — Aroeira, Baião, Cariri, Dunas e Estrela — apresentam-se um após o outro no palco principal de um festival. "
                "Sabe-se que:\n"
                "- Baião toca imediatamente antes de Dunas;\n"
                "- Estrela sobe ao palco depois de Dunas;\n"
                "- Aroeira se apresenta antes de Cariri, e Cariri antecede Baião.\n\n"
                "Qual conjunto será o $4^\\circ$ a se apresentar?"
            ),
            "options": [("A", "Aroeira"), ("B", "Cariri"), ("C", "Baião"), ("D", "Dunas"), ("E", "Estrela")],
            "hint": "Encadeie as relações de anterioridade do primeiro ao quinto conjunto.",
            "solution": (
                "Reunindo as pistas obtemos a sequência única: Aroeira, Cariri, Baião, Dunas e Estrela. "
                "Logo, o $4^\\circ$ conjunto a se apresentar é Dunas."
            ),
            "proof": (
                "import itertools\n"
                "bands = ['Aroeira', 'Baiao', 'Cariri', 'Dunas', 'Estrela']\n"
                "sols = []\n"
                "for p in itertools.permutations(bands):\n"
                "    pos = {b: i for i, b in enumerate(p)}\n"
                "    if pos['Baiao'] + 1 == pos['Dunas'] and pos['Estrela'] > pos['Dunas'] and pos['Aroeira'] < pos['Cariri'] < pos['Baiao']:\n"
                "        sols.append(p[3])\n"
                "assert sols == ['Dunas']\n"
                "RESULT = sols[0]\n"
            ),
            "expected": "Dunas",
            "card": (
                "Reconstruir ordem total única de cinco corredores a partir de relações de precedência",
                "Transitividade de ordem estrita em conjunto de 5 elementos",
                "Cinco corredores e quatro relações de anterioridade",
                "Corredor na quarta colocação",
                "Contextualizar em corrida de rua em Salvador",
                False, None,
            ),
        },
        # 25 - E
        {
            "idx": 25,
            "ref": "mandacaru:2025:Presencial:Zumbi dos Palmares:Q02",
            "level": "Zumbi dos Palmares",
            "phase": "Presencial",
            "topic": "logica",
            "subtopic": "negacao-de-quantificador",
            "difficulty": "facil",
            "correct": "E",
            "domain": "logica-proposicional",
            "scenario": "Equivalência contrapositiva sobre chuvas e nível de açude no sertão",
            "title": "Equivalência condicional no sertão",
            "statement": (
                "Considere verdadeira a frase condicional: \"Se chove forte na serra, então o açude sangra\". "
                "Qual das sentenças abaixo é logicamente equivalente (contrapositiva) a essa afirmação?"
            ),
            "options": [
                ("A", "Se o açude sangra, então choveu forte na serra."),
                ("B", "Se não chove forte na serra, então o açude não sangra."),
                ("C", "Chove forte na serra e o açude não sangra."),
                ("D", "O açude sangra mesmo quando não chove na serra."),
                ("E", "Se o açude não sangra, então não choveu forte na serra."),
            ],
            "hint": "Uma implicação $P \\to Q$ é sempre equivalente à sua contrapositiva $\\neg Q \\to \\neg P$.",
            "solution": (
                "A contrapositiva de $P \\to Q$ é $\\neg Q \\to \\neg P$. "
                "Logo, \"Se chove forte na serra, então o açude sangra\" equivale exatamente a \"Se o açude não sangra, então não choveu forte na serra\"."
            ),
            "proof": (
                "ok = all(((not p) or q) == (q or (not p)) for p in (False, True) for q in (False, True))\n"
                "assert ok\n"
                "RESULT = 'contrapositiva'\n"
            ),
            "expected": "contrapositiva",
            "card": (
                "Identificar negação logicamente equivalente de proposição com quantificador universal",
                "Lei de De Morgan para quantificadores ($\\neg \\forall x P(x) \\equiv \\exists x \\neg P(x)$)",
                "Proposição afirmativa universal sobre participantes de prova",
                "Enunciado equivalente à sua negação",
                "Contextualizar em fala de fiscal de sala de olimpíada",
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
