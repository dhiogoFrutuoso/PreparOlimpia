"""Gerador autoral do lote omif_b6 (25 questões — OMIF Ensino Médio Técnico)."""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PIPELINE_ROOT.parents[1]
WORK_DIR = REPO_ROOT / ".pipeline-work"
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "omif_b6"
T = THEMES["omif_tecnico"]


def svg_flange_hexagonal() -> str:
    s = EditorialSvg(400, 250, "Disco circular metálico de raio 6 cm com recorte hexagonal regular inscrito em círculo concêntrico de raio 4 cm.", bg=T["bg"])
    cx, cy = 155, 125
    R, r = 84, 56
    s.circle(cx, cy, R, fill=T["blueprint_soft"], stroke=T["ink"], stroke_width=2.4)
    s.circle(cx, cy, r, fill="none", stroke=T["blueprint"], stroke_width=1.4, dash="4 3")
    pts = [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]
    s.polygon(pts, fill=T["surface"], stroke=T["ink"], stroke_width=2.2)
    s.line(cx, cy, cx + R * math.cos(math.radians(-35)), cy + R * math.sin(math.radians(-35)), stroke=T["blueprint"], stroke_width=2.0)
    s.line(cx, cy, cx + r, cy, stroke=T["amber"], stroke_width=2.0)
    s.vertex(cx, cy)
    s.text(cx - 12, cy - 8, "O", size=13, weight=700, fill=T["ink"])
    s.text(cx + 42, cy - 30, "R = 6 cm", size=12, weight=700, fill=T["blueprint"], anchor="start")
    s.text(cx + 28, cy + 16, "r = 4 cm", size=12, weight=700, fill=T["amber"])
    # Legenda lateral
    s.rect(268, 60, 118, 120, fill=T["surface"], stroke=T["border"], stroke_width=1.3, rx=8)
    s.text(327, 84, "Flange CNC", size=13, weight=700, fill=T["ink"])
    s.rect(282, 98, 14, 14, fill=T["blueprint_soft"], stroke=T["ink"], stroke_width=1.2, rx=2)
    s.text(304, 110, "Metal útil", size=12, weight=600, fill=T["muted"], anchor="start")
    s.rect(282, 124, 14, 14, fill=T["surface"], stroke=T["ink"], stroke_width=1.2, rx=2)
    s.text(304, 136, "Recorte", size=12, weight=600, fill=T["muted"], anchor="start")
    s.text(327, 164, "Hexágono regular", size=11, weight=600, fill=T["muted"])
    return s.render()


def svg_antena_topografia() -> str:
    s = EditorialSvg(420, 250, "Esquema topográfico com torre vertical BT de altura h e marcos P e Q distantes 40 m com ângulos de elevação de 30 e 60 graus.", bg=T["bg"])
    px, qx, bx = 56, 224, 326
    by, ty = 200, 46
    s.line(30, by, 390, by, stroke=T["steel"], stroke_width=2.0)
    s.polygon([(px, by), (bx, by), (bx, ty)], fill=T["blueprint_soft"], fill_opacity=0.35, stroke="none")
    s.polygon([(qx, by), (bx, by), (bx, ty)], fill=T["cyan_soft"], fill_opacity=0.55, stroke="none")
    s.line(bx, by, bx, ty, stroke=T["ink"], stroke_width=3.2)
    s.line(px, by, bx, ty, stroke=T["blueprint"], stroke_width=2.0, dash="5 3")
    s.line(qx, by, bx, ty, stroke=T["cyan"], stroke_width=2.0, dash="5 3")
    s.rect(bx - 12, by - 12, 12, 12, fill="none", stroke=T["ink"], stroke_width=1.5)
    for x, y, lbl, dy in [(px, by, "P", 20), (qx, by, "Q", 20), (bx, by, "B", 20), (bx, ty, "T", -10)]:
        s.vertex(x, y)
        s.text(x, y + dy, lbl, size=13, weight=700, fill=T["ink"])
    s.text(140, by + 22, "40 m", size=13, weight=700, fill=T["blueprint"])
    s.text(bx + 22, (by + ty) / 2 + 5, "h", size=15, weight=700, fill=T["ink"])
    s.text(px + 42, by - 10, "30°", size=12, weight=700, fill=T["blueprint"])
    s.text(qx + 30, by - 12, "60°", size=12, weight=700, fill=T["cyan"])
    return s.render()


def svg_parabola_reta() -> str:
    s = EditorialSvg(420, 250, "Plano cartesiano com parábola y = -x^2 + 4x + 5, vértice C(2,9), raiz A(-1,0) e ponto D(8,0), destacando o triângulo ACD.", bg=T["bg"])
    # Transformação: x in [-2, 9] -> [40, 385], y in [-1, 10] -> [218, 28]
    def pt(x: float, y: float) -> tuple[float, float]:
        return (40 + (x + 2) * (345 / 11), 218 - (y + 1) * (190 / 11))

    ox, oy = pt(0, 0)
    s.arrow(28, oy, 396, oy, stroke=T["steel"], stroke_width=1.6)
    s.arrow(ox, 232, ox, 18, stroke=T["steel"], stroke_width=1.6)
    s.text(398, oy + 16, "x", size=12, weight=700, fill=T["steel"])
    s.text(ox - 12, 22, "y", size=12, weight=700, fill=T["steel"])

    A, B, C, D = pt(-1, 0), pt(5, 0), pt(2, 9), pt(8, 0)
    s.polygon([A, C, D], fill=T["amber_soft"], fill_opacity=0.65, stroke=T["amber"], stroke_width=1.8)
    parab_pts = [pt(x / 10, -(x / 10) ** 2 + 4 * (x / 10) + 5) for x in range(-12, 53)]
    s.polyline(parab_pts, stroke=T["blueprint"], stroke_width=2.3)
    s.line(C[0], C[1], D[0], D[1], stroke=T["ink"], stroke_width=2.0, dash="5 3")

    for p in (A, B, C, D):
        s.vertex(p[0], p[1])
    s.text(A[0] - 8, A[1] + 18, "A(-1,0)", size=11, weight=700, fill=T["ink"])
    s.text(B[0], B[1] + 18, "B(5,0)", size=11, weight=700, fill=T["muted"])
    s.text(C[0] + 40, C[1] - 6, "C(2,9)", size=12, weight=700, fill=T["ink"])
    s.text(D[0] - 6, D[1] + 18, "D(8,0)", size=11, weight=700, fill=T["ink"])
    return s.render()


def svg_placa_solar() -> str:
    s = EditorialSvg(380, 240, "Quadrado externo de lado 14 cm com quadrado interno rotacionado dividindo cada aresta em 5 cm e 9 cm.", bg=T["bg"])
    x0, y0, L = 110.0, 38.0, 160.0
    r = 5.0 / 14.0
    P1 = (x0 + r * L, y0)
    P2 = (x0 + L, y0 + r * L)
    P3 = (x0 + (1 - r) * L, y0 + L)
    P4 = (x0, y0 + (1 - r) * L)
    s.rect(x0, y0, L, L, fill=T["surface"], stroke=T["ink"], stroke_width=2.3)
    s.polygon([P1, P2, P3, P4], fill=T["circuit_soft"], stroke=T["circuit"], stroke_width=2.3)
    for pt_v in (P1, P2, P3, P4):
        s.vertex(pt_v[0], pt_v[1], fill=T["circuit"])
    s.text(x0 + (r * L) / 2, y0 - 10, "5 cm", size=11, weight=700, fill=T["amber"])
    s.text(x0 + r * L + ((1 - r) * L) / 2, y0 - 10, "9 cm", size=11, weight=700, fill=T["ink"])
    s.text(x0 + L + 22, y0 + (r * L) / 2 + 4, "5 cm", size=11, weight=700, fill=T["amber"])
    s.text(x0 + L + 22, y0 + r * L + ((1 - r) * L) / 2 + 4, "9 cm", size=11, weight=700, fill=T["ink"])
    s.text(x0 + L / 2, y0 + L / 2 + 5, "Núcleo", size=13, weight=700, fill=T["circuit"])
    s.text(x0 + L / 2, y0 + L + 22, "Moldura 14 cm × 14 cm", size=12, weight=700, fill=T["muted"])
    return s.render()


def svg_suporte_pitagoras() -> str:
    s = EditorialSvg(420, 240, "Dois postes verticais de 9 m e 12 m separados por 21 m no solo, ligados por dois cabos retos de igual comprimento ao pino P.", bg=T["bg"])
    x1, x2, y0 = 64.0, 356.0, 198.0
    # 21 m -> 292 px (~13.9 px/m). xP = 12 m -> 64 + 292*(12/21) = 230.86
    xp = x1 + (x2 - x1) * (12.0 / 21.0)
    h1 = 9.0 * 10.5
    h2 = 12.0 * 10.5
    t1 = (x1, y0 - h1)
    t2 = (x2, y0 - h2)
    P = (xp, y0)
    s.line(30, y0, 392, y0, stroke=T["steel"], stroke_width=2.0)
    s.polygon([(x1, y0), t1, P], fill=T["blueprint_soft"], fill_opacity=0.45, stroke="none")
    s.polygon([(x2, y0), t2, P], fill=T["cyan_soft"], fill_opacity=0.45, stroke="none")
    s.line(x1, y0, t1[0], t1[1], stroke=T["ink"], stroke_width=3.2)
    s.line(x2, y0, t2[0], t2[1], stroke=T["ink"], stroke_width=3.2)
    s.line(t1[0], t1[1], P[0], P[1], stroke=T["amber"], stroke_width=2.4)
    s.line(t2[0], t2[1], P[0], P[1], stroke=T["amber"], stroke_width=2.4)
    s.rect(x1, y0 - 10, 10, 10, fill="none", stroke=T["ink"], stroke_width=1.4)
    s.rect(x2 - 10, y0 - 10, 10, 10, fill="none", stroke=T["ink"], stroke_width=1.4)
    for pt_v in ((x1, y0), (x2, y0), t1, t2, P):
        s.vertex(pt_v[0], pt_v[1])
    s.text(x1 - 18, y0 - h1 / 2 + 4, "9 m", size=12, weight=700, fill=T["ink"])
    s.text(x2 + 22, y0 - h2 / 2 + 4, "12 m", size=12, weight=700, fill=T["ink"])
    s.text(P[0], y0 + 20, "P", size=13, weight=700, fill=T["amber"])
    s.text((x1 + x2) / 2, y0 + 34, "Distância entre bases: 21 m", size=11, weight=700, fill=T["muted"])
    s.text((t1[0] + P[0]) / 2 - 10, (t1[1] + P[1]) / 2 - 10, "L", size=13, weight=700, fill=T["amber"])
    s.text((t2[0] + P[0]) / 2 + 12, (t2[1] + P[1]) / 2 - 10, "L", size=13, weight=700, fill=T["amber"])
    return s.render()


FIGURES = {
    "omif-b6-01-flange-hexagonal.svg": svg_flange_hexagonal,
    "omif-b6-03-antena-topografia.svg": svg_antena_topografia,
    "omif-b6-15-parabola-cnc.svg": svg_parabola_reta,
    "omif-b6-19-placa-solar.svg": svg_placa_solar,
    "omif-b6-22-suporte-retangulo.svg": svg_suporte_pitagoras,
}


def opt(a: str, b: str, c: str, d: str, e: str) -> list[dict[str, str]]:
    return [
        {"label": "A", "text": a},
        {"label": "B", "text": b},
        {"label": "C", "text": c},
        {"label": "D", "text": d},
        {"label": "E", "text": e},
    ]


def build_items() -> tuple[list[dict], list[dict]]:
    now = datetime.now(timezone.utc).isoformat()
    specs = [
        # 01 - Key B
        {
            "ref": "omif:2021:Simulado:Ensino Médio Técnico:Q03",
            "phase": "Simulado", "diff": "medio", "topic": "geometria", "sub": "circunferência",
            "skill": "Cálculo de área residual entre disco circular e polígono regular recortado.",
            "mech": "Subtração da área de hexágono regular inscrito da área de disco concêntrico maior.",
            "given": "Raio externo do disco e raio da circunferência circunscrita ao hexágono recortado.",
            "asked": "Área metálica remanescente em forma exata com pi e radical.",
            "inv": "Ambientação em fresagem CNC de flange metálico com medidas inéditas.",
            "fig": ("omif-b6-01-flange-hexagonal.svg", "Disco metálico de raio 6 cm com recorte hexagonal regular de raio 4 cm.", "Esquema técnico do flange metálico após recorte CNC."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "usinagem de flange metálico em fresadora CNC",
            "title": "Área útil de flange metálico com recorte hexagonal",
            "stmt": "Em uma oficina de mecânica industrial, um flange metálico plano tem formato de disco circular de raio $R = 6\\text{ cm}$. Uma fresadora CNC executa um recorte central na forma de um hexágono regular inscrito em uma circunferência concêntrica de raio $r = 4\\text{ cm}$, removendo integralmente a região hexagonal interna.\n\nQual é a área metálica remanescente do flange, em $\\text{cm}^2$?",
            "opts": opt("$36\\pi - 16\\sqrt{3}$", "$36\\pi - 24\\sqrt{3}$", "$36\\pi - 36\\sqrt{3}$", "$20\\pi - 24\\sqrt{3}$", "$36\\pi - 48\\sqrt{3}$"),
            "ans": "B",
            "hint": "Lembre-se de que o lado de um hexágono regular inscrito em uma circunferência tem a mesma medida do raio dessa circunferência.",
            "sol": "A área total do disco de raio $R = 6\\text{ cm}$ é $A_{\\text{disco}} = \\pi \\cdot 6^2 = 36\\pi\\text{ cm}^2$.\n\nO hexágono regular inscrito na circunferência de raio $r = 4\\text{ cm}$ pode ser dividido em $6$ triângulos equiláteros de lado $4\\text{ cm}$. Assim, sua área é:\n\n$$A_{\\text{hex}} = 6 \\cdot \\frac{4^2\\sqrt{3}}{4} = 24\\sqrt{3}\\text{ cm}^2$$\n\nSubtraindo a região recortada, obtemos a área útil remanescente: $36\\pi - 24\\sqrt{3}\\text{ cm}^2$.\n\nAlternativa correta: B.",
            "proof": "import sympy as sp\nR, r = 6, 4\na_disk = sp.pi * R**2\na_hex = 6 * (r**2 * sp.sqrt(3) / 4)\nres = sp.simplify(a_disk - a_hex)\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({sp.pi*36-16*sp.sqrt(3), res, sp.pi*36-36*sp.sqrt(3), sp.pi*20-24*sp.sqrt(3), sp.pi*36-48*sp.sqrt(3)}) == 5\n",
            "exp": "-24*sqrt(3) + 36*pi",
        },
        # 02 - Key D
        {
            "ref": "omif:2021:Simulado:Ensino Médio Técnico:Q04",
            "phase": "Simulado", "diff": "medio", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade hipergeométrica em amostragem sem reposição.",
            "mech": "Razão entre combinações favoráveis e total de triplas sorteadas de um lote.",
            "given": "Lote com quantidades conhecidas de itens funcionais e defeituosos, e tamanho da amostra.",
            "asked": "Probabilidade exata de obter exatamente dois itens funcionais.",
            "inv": "Inspeção de microcontroladores em bancada de eletrônica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "controle de qualidade de microcontroladores",
            "title": "Triagem probabilística de fusíveis em caixa fechada",
            "stmt": "Uma caixa lacrada de manutenção elétrica guarda $10$ fusíveis de vidro, sendo $7$ íntegros e $3$ queimados. Sem olhar o filamento, uma eletricista extrai simultaneamente $3$ fusíveis para teste em multímetro.\n\nQual é a probabilidade de exatamente $2$ desses fusíveis estarem íntegros?",
            "opts": opt("$\\frac{7}{40}$", "$\\frac{9}{40}$", "$\\frac{7}{20}$", "$\\frac{21}{40}$", "$\\frac{27}{40}$"),
            "ans": "D",
            "hint": "Conte de quantos modos é possível escolher 2 placas funcionais entre as 7 disponíveis e 1 defeituosa entre as 3 restantes, dividindo pelo total de grupos de 3 placas.",
            "sol": "O número total de maneiras de escolher $3$ placas entre $10$ é $\\binom{10}{3} = \\frac{10 \\cdot 9 \\cdot 8}{6} = 120$.\n\nPara obter exatamente $2$ placas funcionais e $1$ defeituosa, há $\\binom{7}{2} \\cdot \\binom{3}{1} = 21 \\cdot 3 = 63$ escolhas favoráveis.\n\nPortanto, a probabilidade pedida é:\n\n$$P = \\frac{63}{120} = \\frac{21}{40}$$\n\nAlternativa correta: D.",
            "proof": "from math import comb\nfrom fractions import Fraction\np = Fraction(comb(7, 2) * comb(3, 1), comb(10, 3))\nRESULT = str(p)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({Fraction(7,40), Fraction(9,40), Fraction(7,20), p, Fraction(27,40)}) == 5\n",
            "exp": "21/40",
        },
        # 03 - Key A
        {
            "ref": "omif:2021:Simulado:Ensino Médio Técnico:Q05",
            "phase": "Simulado", "diff": "medio", "topic": "geometria", "sub": "trigonometria",
            "skill": "Trigonometria no triângulo retângulo com dupla observação angular.",
            "mech": "Uso de tangentes de 30° e 60° para determinar altura vertical a partir de deslocamento horizontal.",
            "given": "Distância horizontal entre dois pontos de visada e os respectivos ângulos de elevação.",
            "asked": "Altura vertical da torre de telecomunicações.",
            "inv": "Levantamento topográfico de torre de rádio em terreno plano.",
            "fig": ("omif-b6-03-antena-topografia.svg", "Torre vertical BT observada dos pontos P e Q sob ângulos de 30 e 60 graus, com PQ igual a 40 m.", "Levantamento angular da torre de telecomunicações."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "calibração angular em levantamento topográfico",
            "title": "Altura de torre por dupla visada topográfica",
            "stmt": "Durante o levantamento topográfico de uma torre vertical de telecomunicações $BT$ em terreno plano, um operador mede, a partir do marco $P$, um ângulo de elevação de $30^\\circ$ até o topo $T$. Em seguida, ele avança $40\\text{ m}$ em linha reta em direção à base $B$, atingindo o marco $Q$, onde mede um novo ângulo de elevação de $60^\\circ$.\n\nDesprezando a altura do instrumento de medição, qual é a altura $h$ da torre, em metros?",
            "opts": opt("$20\\sqrt{3}$", "$20\\sqrt{2}$", "$30\\sqrt{3}$", "$40\\sqrt{3}$", "$60$"),
            "ans": "A",
            "hint": "Expresse as distâncias horizontais $PB$ e $QB$ em função da altura $h$ usando $\\tan 30^\\circ$ e $\\tan 60^\\circ$, e utilize $PB - QB = 40$.",
            "sol": "No triângulo retângulo $TQB$, temos $\\tan 60^\\circ = \\frac{h}{QB} = \\sqrt{3}$, logo $QB = \\frac{h}{\\sqrt{3}} = \\frac{h\\sqrt{3}}{3}$.\n\nNo triângulo retângulo $TPB$, temos $\\tan 30^\\circ = \\frac{h}{PB} = \\frac{\\sqrt{3}}{3}$, logo $PB = h\\sqrt{3}$.\n\nComo $PB - QB = 40\\text{ m}$, resulta:\n\n$$h\\sqrt{3} - \\frac{h\\sqrt{3}}{3} = 40 \\implies \\frac{2h\\sqrt{3}}{3} = 40 \\implies h = \\frac{60}{\\sqrt{3}} = 20\\sqrt{3}\\text{ m}$$\n\nAlternativa correta: A.",
            "proof": "import sympy as sp\nh = sp.Symbol('h', positive=True)\neq = sp.Eq(h*sp.sqrt(3) - h/sp.sqrt(3), 40)\nsol = sp.simplify(sp.solve(eq, h)[0])\nRESULT = str(sol)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({sol, 20*sp.sqrt(2), 30*sp.sqrt(3), 40*sp.sqrt(3), sp.Integer(60)}) == 5\n",
            "exp": "20*sqrt(3)",
        },
        # 04 - Key E
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q01",
            "phase": "1ª Fase", "diff": "facil", "topic": "algebra", "sub": "equações",
            "skill": "Resolução de sistema linear com três incógnitas inteiras.",
            "mech": "Eliminação linear direta para obter variáveis individuais e seu produto.",
            "given": "Três equações lineares relacionando parâmetros inteiros positivos a, b e c.",
            "asked": "Produto entre dois dos parâmetros determinados.",
            "inv": "Protocolo de calibração de sensores térmicos industriais.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ajuste de parâmetros em sensores térmicos",
            "title": "Ajuste simultâneo de ganhos em termostato digital",
            "stmt": "No firmware de um termostato industrial, três ganhos inteiros positivos $p$, $q$ e $r$ obedecem às restrições $p + 2q = 29$, $2q + 3r = 47$ e $r - p = 4$.\n\nQuanto resulta a multiplicação $p \\cdot q$?",
            "opts": opt("$21$", "$26$", "$33$", "$36$", "$39$"),
            "ans": "E",
            "hint": "Subtraia a primeira relação da segunda para eliminar $2q$ e associe o resultado à diferença $r - p = 4$.",
            "sol": "Subtraindo $p + 2q = 29$ de $2q + 3r = 47$, cancelamos $2q$ e encontramos $3r - p = 18$.\n\nUsando $p = r - 4$, obtemos:\n\n$$3r - (r - 4) = 18 \\implies 2r = 14 \\implies r = 7$$\n\nDaí $p = 7 - 4 = 3$ e $2q = 29 - 3 = 26$, logo $q = 13$. A multiplicação pedida vale $p \\cdot q = 3 \\cdot 13 = 39$.\n\nAlternativa correta: E.",
            "proof": "import sympy as sp\na, b, c = sp.symbols('a b c')\nsol = sp.solve([a + 2*b - 29, 2*b + 3*c - 47, c - a - 4], (a, b, c))\nres = int(sol[a] * sol[b])\nRESULT = str(res)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({21, 26, 33, 36, res}) == 5\n",
            "exp": "39",
        },
        # 05 - Key C
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q02",
            "phase": "1ª Fase", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "paridade",
            "skill": "Análise de periodicidade de paridade em recorrência linear.",
            "mech": "Redução módulo 2 da recorrência para identificar o período do ciclo de paridades.",
            "given": "Dois termos iniciais e lei de recorrência com soma e acréscimo de 1.",
            "asked": "Quantidade de termos ímpares entre os 60 primeiros elementos.",
            "inv": "Sequência de pulsos lógicos em controlador industrial CLP.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ciclo de paridade em controlador lógico programável",
            "title": "Ciclo de paridade em registrador industrial",
            "stmt": "Um registrador lógico produz sucessivos valores inteiros partindo de $x_1 = 3$ e $x_2 = 8$, obedecendo para cada índice $n \\ge 1$ à lei $x_{n+2} = x_{n+1} + x_n + 1$.\n\nConsiderando o bloco inicial de $60$ registros ($x_1$ até $x_{60}$), quantos deles são ímpares?",
            "opts": opt("$15$", "$18$", "$20$", "$30$", "$40$"),
            "ans": "C",
            "hint": "Calcule apenas o resto na divisão por $2$ dos seis primeiros termos para descobrir o ciclo de paridade.",
            "sol": "Analisando a sequência módulo $2$ (onde $1$ indica ímpar e $0$ indica par):\n- $x_1 \\equiv 1$\n- $x_2 \\equiv 0$\n- $x_3 \\equiv 0 + 1 + 1 \\equiv 0$\n- $x_4 \\equiv 0 + 0 + 1 \\equiv 1$\n- $x_5 \\equiv 1 + 0 + 1 \\equiv 0$\n\nComo $(x_4, x_5) \\equiv (x_1, x_2) \\pmod{2}$, o padrão de paridade se repete com período $3$: $(1, 0, 0)$.\n\nEm $60$ termos, há exatamente $60 \\div 3 = 20$ blocos completos de tamanho $3$, cada um contendo $1$ termo ímpar. Logo, existem $20$ números ímpares.\n\nAlternativa correta: C.",
            "proof": "x = [3, 8]\nfor _ in range(58):\n    x.append(x[-1] + x[-2] + 1)\nres = sum(1 for v in x if v % 2 == 1)\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({15, 18, res, 30, 40}) == 5\n",
            "exp": "20",
        },
        # 06 - Key D
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q03",
            "phase": "1ª Fase", "diff": "facil", "topic": "algebra", "sub": "divisao-euclidiana",
            "skill": "Aplicação da divisão euclidiana em rotulagem periódica.",
            "mech": "Determinação do quociente e do resto na divisão pelo comprimento do ciclo.",
            "given": "Bloco cíclico de 7 códigos e índice da caixa-alvo.",
            "asked": "Código atribuído à caixa 2026 e número de ciclos completos anteriores.",
            "inv": "Rotulagem automática em linha de embalagem industrial.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "impressão cíclica de etiquetas em linha de montagem",
            "title": "Etiquetagem periódica em esteira automatizada",
            "stmt": "Em uma linha de embalagem, uma impressora térmica aplica ciclicamente a lista ordenada de $7$ códigos `A1, B2, C3, D4, E5, F6, G7` em caixas numeradas sequencialmente a partir de $1$ (de modo que a caixa $1$ recebe `A1`, a caixa $7$ recebe `G7`, a caixa $8$ volta a receber `A1`, e assim por diante).\n\nQual código será impresso na caixa de número $2\\,026$, e quantos blocos completos de $7$ códigos terão sido concluídos imediatamente antes dessa caixa?",
            "opts": opt("`A1` e $288$ blocos", "`B2` e $289$ blocos", "`C3` e $288$ blocos", "`C3` e $289$ blocos", "`D4` e $289$ blocos"),
            "ans": "D",
            "hint": "Efetue a divisão inteira de $2\\,026$ por $7$: o quociente dá os blocos completos e o resto indica a posição no novo ciclo.",
            "sol": "Dividindo $2\\,026$ por $7$, obtemos:\n\n$$2\\,026 = 7 \\cdot 289 + 3$$\n\nIsso significa que foram concluídos $289$ blocos completos de $7$ códigos ($2\\,023$ caixas) e a caixa $2\\,026$ ocupa a $3^{\\text{a}}$ posição do ciclo seguinte, recebendo o código `C3`.\n\nAlternativa correta: D.",
            "proof": "codes = ['A1', 'B2', 'C3', 'D4', 'E5', 'F6', 'G7']\nq, r = divmod(2026, 7)\nres = f'{codes[r-1]}:{q}'\nRESULT = res\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'A1:288', 'B2:289', 'C3:288', res, 'D4:289'}) == 5\n",
            "exp": "C3:289",
        },
        # 07 - Key A
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q04",
            "phase": "1ª Fase", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "divisibilidade",
            "skill": "Critérios simultâneos de divisibilidade por 4 e por 9.",
            "mech": "Restrição sobre o último par de algarismos (módulo 4) e sobre a soma digital (módulo 9).",
            "given": "Número de cinco dígitos com dois algarismos desconhecidos A e B.",
            "asked": "Valor máximo possível da soma A + B.",
            "inv": "Validação de código patrimonial em inventário de laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "validação de código patrimonial por divisibilidade",
            "title": "Validação de código patrimonial múltiplo de 36",
            "stmt": "O inventário de um laboratório técnico emprega etiquetas numéricas de cinco dígitos no formato $5A7B6$, onde $A$ e $B$ denotam algarismos decimais (podendo coincidir). O software só aceita etiquetas que formam múltiplos simultâneos de $4$ e de $9$.\n\nQue teto numérico a adição $A + B$ alcança nessas condições?",
            "opts": opt("$18$", "$16$", "$15$", "$12$", "$9$"),
            "ans": "A",
            "hint": "Verifique primeiro quais valores de $B$ tornam o número de dois algarismos $B6$ múltiplo de $4$, e depois aplique o critério de divisibilidade por $9$.",
            "sol": "Para que $5A7B6$ seja divisível por $4$, os dois últimos algarismos devem formar um múltiplo de $4$. Testando $B \\in \\{0, 1, \\dots, 9\\}$, os múltiplos válidos são $16, 36, 56, 76$ e $96$, logo $B \\in \\{1, 3, 5, 7, 9\\}$.\n\nPara ser divisível por $9$, a soma dos algarismos $5 + A + 7 + B + 6 = 18 + A + B$ deve ser múltipla de $9$, o que equivale a $A + B$ ser múltiplo de $9$.\n\nComo o maior valor possível para a soma de dois algarismos é $9 + 9 = 18$, e escolhendo $A = 9$ e $B = 9$ obtemos $59\\,796$ (que termina em $96$, divisível por $4$, e soma $36$, divisível por $9$), o valor máximo de $A + B$ é $18$.\n\nAlternativa correta: A.",
            "proof": "best = max(a + b for a in range(10) for b in range(10) if (50706 + 1000*a + 10*b) % 36 == 0)\nRESULT = str(best)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({best, 16, 15, 12, 9}) == 5\n",
            "exp": "18",
        },
        # 08 - Key C
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q05",
            "phase": "1ª Fase", "diff": "facil", "topic": "combinatoria", "sub": "permutações e combinações",
            "skill": "Contagem de comissões com restrições mínimas por especialidade.",
            "mech": "Partição em casos disjuntos usando combinações simples.",
            "given": "Quantidades de técnicos de duas áreas e tamanho da equipe com cotas mínimas.",
            "asked": "Total de equipes distintas que atendem às restrições.",
            "inv": "Escala de vistoria técnica integrando eletrotécnica e mecânica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "formação de equipe técnica multidisciplinar",
            "title": "Escala de inspeção entre eletrotécnica e mecânica",
            "stmt": "Uma oficina de manutenção reúne $5$ especialistas em eletrotécnica e $4$ em mecânica. Precisa-se escalar uma frente de vistoria com $4$ integrantes contendo, no mínimo, $2$ eletrotécnicos e $1$ mecânico.\n\nQuantas formações diferentes atendem a esse requisito?",
            "opts": opt("$60$", "$84$", "$100$", "$120$", "$126$"),
            "ans": "C",
            "hint": "Separe a contagem nos dois perfis possíveis para o grupo de 4 pessoas: 2 de cada área ou 3 de eletrotécnica e 1 de mecânica.",
            "sol": "Como a comissão tem $4$ integrantes, há apenas dois casos admissíveis:\n\n- $2$ de eletrotécnica e $2$ de mecânica: $\\binom{5}{2} \\cdot \\binom{4}{2} = 10 \\cdot 6 = 60$ comissões;\n- $3$ de eletrotécnica e $1$ de mecânica: $\\binom{5}{3} \\cdot \\binom{4}{1} = 10 \\cdot 4 = 40$ comissões.\n\nSomando os casos disjuntos, obtemos $60 + 40 = 100$ maneiras distintas.\n\nAlternativa correta: C.",
            "proof": "from math import comb\nres = comb(5, 2)*comb(4, 2) + comb(5, 3)*comb(4, 1)\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({60, 84, res, 120, 126}) == 5\n",
            "exp": "100",
        },
        # 09 - Key B
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q06",
            "phase": "1ª Fase", "diff": "medio", "topic": "combinatoria", "sub": "princípio fundamental da contagem",
            "skill": "Contagem de sequências com proibição de estados adjacentes iguais.",
            "mech": "Recorrência linear ou contagem por quantidade de ocorrências do estado restrito.",
            "given": "Fila de 5 indicadores com 3 estados possíveis e proibição de dois amarelos vizinhos.",
            "asked": "Número total de configurações válidas do painel.",
            "inv": "Painel luminoso de status em bancada de automação.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "configuração de indicadores LED em painel industrial",
            "title": "Configurações válidas em painel de indicadores LED",
            "stmt": "Um painel de monitoramento possui $5$ indicadores luminosos dispostos em uma única fila horizontal. Cada indicador pode assumir um de três estados: luz verde, luz amarela ou apagado. Por norma visual do laboratório, dois indicadores vizinhos nunca podem exibir luz amarela simultaneamente.\n\nQuantas configurações distintas esse painel pode apresentar?",
            "opts": opt("$144$", "$164$", "$180$", "$192$", "$243$"),
            "ans": "B",
            "hint": "Conte separadamente as configurações com $0$, $1$, $2$ ou $3$ luzes amarelas não adjacentes, lembrando que cada posição não amarela tem $2$ escolhas.",
            "sol": "Podemos classificar as configurações pelo número $k$ de indicadores amarelos (no máximo $3$, pois não podem ser vizinhos):\n\n- $k = 0$: cada uma das $5$ posições é verde ou apagada $\\implies 2^5 = 32$;\n- $k = 1$: escolhemos $1$ das $5$ posições para amarelo e $2^4$ para as demais $\\implies 5 \\cdot 16 = 80$;\n- $k = 2$: há $\\binom{5-1}{2} = \\binom{4}{2} = 6$ pares não adjacentes, com $2^3$ escolhas nas demais $\\implies 6 \\cdot 8 = 48$;\n- $k = 3$: apenas as posições $1, 3, 5$ podem ser amarelas ($1$ modo), com $2^2$ nas demais $\\implies 1 \\cdot 4 = 4$.\n\nTotal de configurações: $32 + 80 + 48 + 4 = 164$.\n\nAlternativa correta: B.",
            "proof": "import itertools\nres = sum(1 for seq in itertools.product('VGA', repeat=5) if 'AA' not in ''.join(seq))\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({144, res, 180, 192, 243}) == 5\n",
            "exp": "164",
        },
        # 10 - Key E
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q07",
            "phase": "1ª Fase", "diff": "medio", "topic": "geometria", "sub": "geometria espacial",
            "skill": "Variação percentual do volume de cilindro sob escalonamento de dimensões.",
            "mech": "Dependência quadrática no raio e linear na altura no volume do cilindro reto.",
            "given": "Aumento percentual no raio e redução percentual na altura de um tanque cilíndrico.",
            "asked": "Variação percentual resultante no volume armazenado.",
            "inv": "Redimensionamento de reservatório de irrigação em estufa agrícola.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "dimensionamento de reservatório em estufa automatizada",
            "title": "Redimensionamento de tanque cilíndrico de irrigação",
            "stmt": "Uma estufa agrícola automatizada utiliza um reservatório cilíndrico reto de raio interno $R$ e altura $H$ para armazenar água de reuso. Em uma reforma, planeja-se substituir o tanque por um novo modelo cilíndrico cujo raio interno será $25\\%$ maior que $R$ e cuja altura será $20\\%$ menor que $H$.\n\nEm comparação ao volume do reservatório original, o volume do novo tanque:",
            "opts": opt("diminui $5\\%$", "permanece inalterado", "aumenta $5\\%$", "aumenta $20\\%$", "aumenta $25\\%$"),
            "ans": "E",
            "hint": "Escreva o novo raio como $1{,}25R$ e a nova altura como $0{,}80H$ na fórmula $V = \\pi R^2 H$.",
            "sol": "O volume original é $V = \\pi R^2 H$. Com o novo raio $R' = 1{,}25R = \\frac{5}{4}R$ e a nova altura $H' = 0{,}80H = \\frac{4}{5}H$, o novo volume vale:\n\n$$V' = \\pi \\left(\\frac{5}{4}R\\right)^2 \\left(\\frac{4}{5}H\\right) = \\pi \\cdot \\frac{25}{16} \\cdot \\frac{4}{5} R^2 H = \\frac{5}{4}V = 1{,}25V$$\n\nLogo, o volume aumenta em $25\\%$.\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nratio = (Fraction(5, 4) ** 2) * Fraction(4, 5)\npct = int((ratio - 1) * 100)\nRESULT = f'+{pct}%'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'-5%', '0%', '+5%', '+20%', RESULT}) == 5\n",
            "exp": "+25%",
        },
        # 11 - Key A
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q08",
            "phase": "1ª Fase", "diff": "medio", "topic": "algebra", "sub": "sequências e progressões",
            "skill": "Propriedade de simetria dos termos equidistantes em progressão aritmética.",
            "mech": "Uso de a_3 + a_10 = a_1 + a_12 diretamente na fórmula da soma dos 12 termos.",
            "given": "Número de termos da PA e soma de dois termos simétricos em relação aos extremos.",
            "asked": "Soma total dos 12 termos da progressão.",
            "inv": "Consumo de filamento em lote de calibração de impressora 3D.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "calibração de massa de filamento em impressão 3D",
            "title": "Consumo progressivo de filamento em impressão 3D",
            "stmt": "Em um ensaio de extrusão 3D, fabricam-se $12$ corpos de prova cujas massas de filamento obedecem a uma progressão aritmética crescente. Mediu-se que, juntando a $3^{\\text{a}}$ e a $10^{\\text{a}}$ peças, obtém-se exatamente $64\\text{ g}$.\n\nQual é o consumo total de filamento nas $12$ peças produzidas?",
            "opts": opt("$384\\text{ g}$", "$408\\text{ g}$", "$432\\text{ g}$", "$448\\text{ g}$", "$512\\text{ g}$"),
            "ans": "A",
            "hint": "Em uma progressão aritmética de $12$ termos, observe que $3 + 10 = 1 + 12$, logo $a_3 + a_{10} = a_1 + a_{12}$.",
            "sol": "Em qualquer progressão aritmética, termos equidistantes dos extremos possuem a mesma soma. Como $3 + 10 = 1 + 12 = 13$, temos:\n\n$$a_1 + a_{12} = a_3 + a_{10} = 64\\text{ g}$$\n\nAplicando a fórmula da soma dos $12$ primeiros termos:\n\n$$S_{12} = \\frac{(a_1 + a_{12}) \\cdot 12}{2} = 64 \\cdot 6 = 384\\text{ g}$$\n\nAlternativa correta: A.",
            "proof": "s12 = (64 * 12) // 2\nRESULT = str(s12)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({s12, 408, 432, 448, 512}) == 5\n",
            "exp": "384",
        },
        # 12 - Key E
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q09",
            "phase": "1ª Fase", "diff": "medio", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade da união de eventos independentes via evento complementar.",
            "mech": "Cálculo de 1 - P(falha em ambos) para sistema redundante paralelo.",
            "given": "Probabilidades individuais de sucesso de dois módulos independentes.",
            "asked": "Probabilidade percentual de sucesso de pelo menos um módulo.",
            "inv": "Redundância de telemetria em rede de sensores IoT.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "redundância de transmissão em rede de sensores IoT",
            "title": "Confiabilidade de telemetria com módulos redundantes",
            "stmt": "Um sistema de telemetria industrial dispara alertas de segurança por meio de dois módulos transmissores independentes, $M_1$ e $M_2$. Sob condição de instabilidade elétrica, o módulo $M_1$ conclui o envio com probabilidade $0{,}85$, enquanto o módulo $M_2$ conclui o envio com probabilidade $0{,}60$.\n\nQual é a probabilidade de que pelo menos um dos dois módulos consiga transmitir o alerta?",
            "opts": opt("$51\\%$", "$72{,}5\\%$", "$85\\%$", "$91\\%$", "$94\\%$"),
            "ans": "E",
            "hint": "Calcule primeiro a probabilidade de ambos os módulos falharem ao mesmo tempo e subtraia esse valor de $1$.",
            "sol": "As probabilidades de falha individual são $1 - 0{,}85 = 0{,}15$ para $M_1$ e $1 - 0{,}60 = 0{,}40$ para $M_2$.\n\nComo os módulos operam de forma independente, a probabilidade de ambos falharem simultaneamente é:\n\n$$P(\\text{ambos falharem}) = 0{,}15 \\cdot 0{,}40 = 0{,}06$$\n\nLogo, a probabilidade de pelo menos um transmitir o alerta é $1 - 0{,}06 = 0{,}94$, ou seja, $94\\%$.\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\np = 1 - Fraction(15, 100) * Fraction(40, 100)\npct = int(p * 100)\nRESULT = f'{pct}%'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'51%', '72.5%', '85%', '91%', RESULT}) == 5\n",
            "exp": "94%",
        },
        # 13 - Key D
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q10",
            "phase": "1ª Fase", "diff": "medio", "topic": "algebra", "sub": "média aritmética",
            "skill": "Recálculo de média aritmética após remoção de subconjunto conhecido.",
            "mech": "Conservação da soma total subtraindo a soma parcial dos elementos removidos.",
            "given": "Média de 8 equipamentos e média dos 2 equipamentos descartados.",
            "asked": "Nova média aritmética dos 6 equipamentos remanescentes.",
            "inv": "Ensaio de potência de inversores fotovoltaicos em bancada.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "análise de potência de inversores fotovoltaicos",
            "title": "Potência média após triagem de inversores solares",
            "stmt": "Em um ensaio de bancada, $8$ inversores fotovoltaicos apresentaram potência média de saída igual a $450\\text{ W}$. Para compor o lote final, a equipe técnica retirou do grupo os $2$ inversores de menor desempenho, cuja potência média entre si era de $390\\text{ W}$.\n\nQual é a potência média de saída dos $6$ inversores restantes?",
            "opts": opt("$455\\text{ W}$", "$460\\text{ W}$", "$465\\text{ W}$", "$470\\text{ W}$", "$480\\text{ W}$"),
            "ans": "D",
            "hint": "Determine a soma das potências dos $8$ inversores e subtraia a soma das potências dos $2$ inversores retirados.",
            "sol": "A soma das potências dos $8$ inversores iniciais é $8 \\cdot 450 = 3\\,600\\text{ W}$.\n\nOs $2$ inversores retirados somam juntos $2 \\cdot 390 = 780\\text{ W}$.\n\nAssim, os $6$ inversores restantes somam $3\\,600 - 780 = 2\\,820\\text{ W}$, o que resulta na nova média:\n\n$$\\frac{2\\,820}{6} = 470\\text{ W}$$\n\nAlternativa correta: D.",
            "proof": "res = (8 * 450 - 2 * 390) // 6\nRESULT = str(res)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({455, 460, 465, res, 480}) == 5\n",
            "exp": "470",
        },
        # 14 - Key C
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q11",
            "phase": "1ª Fase", "diff": "dificil", "topic": "logica", "sub": "quebra-cabeças numéricos",
            "skill": "Dedução lógica combinada com restrições aritméticas de soma e produto.",
            "mech": "Eliminação de partições impossíveis usando soma total invariante do conjunto.",
            "given": "Conjunto de 7 inteiros, 5 terminais com restrições de soma, produto e soma dos não usados.",
            "asked": "Valor unicamente determinado para o quinto terminal.",
            "inv": "Atribuição de chaves numéricas em terminais de rede técnica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "atribuição lógica de chaves em servidores de rede",
            "title": "Dedução de chaves numéricas em rede de terminais",
            "stmt": "Cinco estações de rede ($T_1, T_2, T_3, T_4$ e $T_5$) recebem chaves inteiras distintas retiradas do conjunto $\\{2, 3, 4, 5, 6, 7, 8\\}$, ficando dois elementos de fora. O log de configuração informa que:\n\n- as chaves de $T_1$ e $T_2$ totalizam $10$;\n- multiplicando as chaves de $T_3$ e $T_4$, obtém-se $24$;\n- os dois elementos descartados também totalizam $10$.\n\nQual chave ficou obrigatoriamente alocada à estação $T_5$?",
            "opts": opt("$2$", "$3$", "$5$", "$7$", "$8$"),
            "ans": "C",
            "hint": "Liste os únicos pares do conjunto cujo produto é $24$ e verifique em qual caso ainda sobram dois pares distintos de soma $10$.",
            "sol": "A soma de todos os elementos do conjunto $\\{2, 3, 4, 5, 6, 7, 8\\}$ é $35$. Como $T_1 + T_2 = 10$ e os dois números não usados também somam $10$, temos:\n\n$$T_3 + T_4 + T_5 = 35 - 10 - 10 = 15$$\n\nOs únicos pares distintos no conjunto com produto $24$ são $\\{3, 8\\}$ e $\\{4, 6\\}$:\n\n- Se $\\{T_3, T_4\\} = \\{3, 8\\}$, então $T_5 = 15 - 11 = 4$. Os números restantes $\\{2, 5, 6, 7\\}$ deveriam formar dois pares de soma $10$, o que é impossível (pois $6$ precisaria do $4$, já usado).\n- Logo, obrigatoriamente $\\{T_3, T_4\\} = \\{4, 6\\}$, donde $T_5 = 15 - 10 = 5$. Os restantes $\\{2, 3, 7, 8\\}$ dividem-se perfeitamente nos pares $\\{2, 8\\}$ e $\\{3, 7\\}$, ambos de soma $10$.\n\nPortanto, $T_5 = 5$.\n\nAlternativa correta: C.",
            "proof": "import itertools\ns = {2, 3, 4, 5, 6, 7, 8}\nvalid_t5 = set()\nfor perm in itertools.permutations(s, 5):\n    t1, t2, t3, t4, t5 = perm\n    unused = s - set(perm)\n    if t1 + t2 == 10 and t3 * t4 == 24 and sum(unused) == 10:\n        valid_t5.add(t5)\nassert len(valid_t5) == 1\nres = next(iter(valid_t5))\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({2, 3, res, 7, 8}) == 5\n",
            "exp": "5",
        },
        # 15 - Key B
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q12",
            "phase": "1ª Fase", "diff": "dificil", "topic": "geometria", "sub": "geometria analitica",
            "skill": "Geometria analítica integrando vértice e raízes de parábola com equação de reta.",
            "mech": "Determinação de interceptos no eixo x e cálculo da área do triângulo formado.",
            "given": "Equação da parábola e coeficiente angular de reta passando pelo vértice.",
            "asked": "Área do triângulo definido pela menor raiz, vértice e interseção da reta com o eixo x.",
            "inv": "Trajetória de cabeçote CNC no plano cartesiano.",
            "fig": ("omif-b6-15-parabola-cnc.svg", "Parábola com raiz A(-1,0), vértice C(2,9) e reta por C cruzando o eixo x em D(8,0), destacando o triângulo ACD.", "Perfil cartesiano de corte no plano xy."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "programação de trajetória cartesiana em fresadora CNC",
            "title": "Superfície delimitada por parábola e reta em corte CNC",
            "stmt": "No plano cartesiano de uma fresadora CNC, o perfil curvo de uma peça segue a parábola $y = -x^2 + 4x + 5$, que cruza o eixo horizontal nos pontos $A$ e $B$ (com $x_A < x_B$) e atinge seu vértice em $C$. Uma trajetória retilínea passa por $C$ com inclinação $-\\frac{3}{2}$ e encontra o eixo horizontal em $D$.\n\nQuanto mede a superfície do polígono triangular $ACD$, em unidades de área?",
            "opts": opt("$36{,}0$", "$40{,}5$", "$45{,}0$", "$48{,}5$", "$54{,}0$"),
            "ans": "B",
            "hint": "Encontre primeiro a menor raiz $A$ e o vértice $C$ da parábola; depois escreva a equação da reta por $C$ para localizar $D$ sobre o eixo $x$.",
            "sol": "As raízes de $-x^2 + 4x + 5 = 0$ satisfazem $(x - 5)(x + 1) = 0$, logo $A = (-1, 0)$ e $B = (5, 0)$.\n\nO vértice $C$ tem abscissa $x_C = \\frac{-1 + 5}{2} = 2$ e ordenada $y_C = -2^2 + 4(2) + 5 = 9$, ou seja, $C = (2, 9)$.\n\nA reta por $C(2, 9)$ com coeficiente angular $-\\frac{3}{2}$ tem equação $y - 9 = -\\frac{3}{2}(x - 2)$. Para $y = 0$, obtemos:\n\n$$-9 = -\\frac{3}{2}(x - 2) \\implies x - 2 = 6 \\implies x = 8$$\n\nAssim, $D = (8, 0)$. O triângulo $ACD$ possui base $AD = 8 - (-1) = 9$ sobre o eixo $x$ e altura $y_C = 9$. Sua área é:\n\n$$\\text{Área}(ACD) = \\frac{9 \\cdot 9}{2} = 40{,}5$$\n\nAlternativa correta: B.",
            "proof": "import sympy as sp\nx = sp.Symbol('x')\nroots = sorted(sp.solve(-x**2 + 4*x + 5, x))\nxA = roots[0]\nxC = sp.Rational(2)\nyC = -xC**2 + 4*xC + 5\nxD = sp.solve(sp.Eq(0 - yC, -sp.Rational(3, 2)*(x - xC)), x)[0]\narea = sp.Rational(1, 2) * (xD - xA) * yC\nRESULT = str(float(area))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({36.0, float(area), 45.0, 48.5, 54.0}) == 5\n",
            "exp": "40.5",
        },
        # 16 - Key C
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q13",
            "phase": "1ª Fase", "diff": "dificil", "topic": "geometria", "sub": "simetria e transformações",
            "skill": "Rotação de polígonos regulares e cálculo de diagonais.",
            "mech": "Ângulo central múltiplo de 45° no octógono regular e decomposição vetorial da diagonal.",
            "given": "Octógono regular de lado 2 cm rotacionado em torno de seu centro.",
            "asked": "Menor ângulo de rotação levando A em D e comprimento da diagonal AD.",
            "inv": "Posicionamento rotacional de peça octogonal em mesa de corte a laser.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "rotação de peça octogonal em mesa de corte a laser",
            "title": "Rotação e diagonal de peça octogonal a laser",
            "stmt": "Sobre uma mesa de corte a laser, uma chapa com formato de octógono regular $ABCDEFGH$ (vértices em sentido anti-horário) de lado $2\\text{ cm}$ sofre uma rotação no plano, no sentido anti-horário, em torno de seu centro $O$.\n\nQual é o menor ângulo positivo de rotação para que o vértice $A$ passe a ocupar a posição original do vértice $D$, e qual é o comprimento da diagonal $AD$ dessa chapa?",
            "opts": opt("$90^\\circ$ e $2\\sqrt{2}\\text{ cm}$", "$120^\\circ$ e $(2 + \\sqrt{2})\\text{ cm}$", "$135^\\circ$ e $(2 + 2\\sqrt{2})\\text{ cm}$", "$135^\\circ$ e $4\\sqrt{2}\\text{ cm}$", "$150^\\circ$ e $(4 + 2\\sqrt{2})\\text{ cm}$"),
            "ans": "C",
            "hint": "Cada lado do octógono regular subtende um ângulo central de $45^\\circ$; para a diagonal $AD$, projete os lados $AB$, $BC$ e $CD$ na direção paralela a $BC$.",
            "sol": "No octógono regular, cada passo entre vértices consecutivos corresponde a um ângulo central de $\\frac{360^\\circ}{8} = 45^\\circ$. Como de $A$ até $D$ há $3$ passos no sentido anti-horário, o menor ângulo positivo de rotação é $3 \\cdot 45^\\circ = 135^\\circ$.\n\nPela simetria do octógono, a diagonal $AD$ é paralela ao lado $BC$, e os lados $AB$ e $CD$ formam ângulo de $45^\\circ$ com a direção de $BC$ (ângulo externo do octógono). Projetando a poligonal $ABCD$ sobre a direção de $AD$, obtemos:\n\n$$AD = BC + 2 \\cdot AB \\cos 45^\\circ = 2 + 2 \\cdot 2 \\cdot \\frac{\\sqrt{2}}{2} = (2 + 2\\sqrt{2})\\text{ cm}$$\n\nAlternativa correta: C.",
            "proof": "import sympy as sp\nang = 3 * 360 // 8\nd = sp.simplify(2 + 2 * 2 * sp.cos(sp.pi/4))\nRESULT = f'{ang}:{d}'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({'90:2*sqrt(2)', '120:2 + sqrt(2)', RESULT, '135:4*sqrt(2)', '150:4 + 2*sqrt(2)'}) == 5\n",
            "exp": "135:2 + 2*sqrt(2)",
        },
        # 17 - Key B
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q14",
            "phase": "1ª Fase", "diff": "dificil", "topic": "combinatoria", "sub": "contagem",
            "skill": "Contagem de caminhos em malha retangular com ponto proibido.",
            "mech": "Princípio da subtração aplicado a combinações binomiais de trajetos monótonos.",
            "given": "Origem, destino e coordenada intermediária bloqueada em malha ortogonal.",
            "asked": "Quantidade de caminhos mínimos válidos evitando o obstáculo.",
            "inv": "Roteamento de cabeamento em painel de data center evitando fonte térmica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "roteamento de cabos em malha ortogonal de data center",
            "title": "Roteamento de cabeamento em malha com obstáculo térmico",
            "stmt": "Em um painel de distribuição modelado por uma malha cartesiana, um cabo de dados deve conectar a entrada em $(0, 0)$ ao servidor principal em $(5, 4)$, avançando a cada trecho exatamente $1$ unidade para a direita ou $1$ unidade para cima. Por segurança térmica, o cabeamento não pode passar pelo nó $(2, 2)$, onde está instalada uma fonte dissipadora de calor.\n\nQuantos trajetos distintos atendem a essa restrição?",
            "opts": opt("$56$", "$66$", "$70$", "$84$", "$96$"),
            "ans": "B",
            "hint": "Calcule o total de caminhos mínimos de $(0, 0)$ até $(5, 4)$ e subtraia aqueles que passam por $(2, 2)$.",
            "sol": "Qualquer trajeto mínimo de $(0, 0)$ a $(5, 4)$ consiste em $5$ passos para a direita e $4$ para cima, totalizando $\\binom{9}{4} = 126$ caminhos.\n\nOs trajetos que passam pelo ponto proibido $(2, 2)$ dividem-se em duas etapas independentes: de $(0, 0)$ a $(2, 2)$, em $\\binom{4}{2} = 6$ modos, e de $(2, 2)$ a $(5, 4)$ ($3$ passos à direita e $2$ acima), em $\\binom{5}{2} = 10$ modos. Logo, $6 \\cdot 10 = 60$ caminhos passam por $(2, 2)$.\n\nSubtraindo os trajetos proibidos, restam $126 - 60 = 66$ trajetos válidos.\n\nAlternativa correta: B.",
            "proof": "from math import comb\nres = comb(9, 4) - comb(4, 2) * comb(5, 2)\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({56, res, 70, 84, 96}) == 5\n",
            "exp": "66",
        },
        # 18 - Key E
        {
            "ref": "omif:2020:1ª Fase:Ensino Médio Técnico:Q15",
            "phase": "1ª Fase", "diff": "dificil", "topic": "geometria", "sub": "triângulos",
            "skill": "Aplicação do Teorema da Bissetriz Interna em estrutura triangular.",
            "mech": "Divisão proporcional do lado oposto na razão dos lados adjacentes.",
            "given": "Três lados de uma treliça triangular e barra interna na bissetriz.",
            "asked": "Medida de um dos segmentos determinados sobre o lado oposto.",
            "inv": "Reforço interno em treliça metálica de oficina estrutural.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "dimensionamento de barra interna em treliça metálica",
            "title": "Barra de reforço na bissetriz de uma treliça",
            "stmt": "Uma treliça metálica triangular $ABC$ tem lados medindo $AB = 13\\text{ dm}$, $AC = 15\\text{ dm}$ e $BC = 14\\text{ dm}$. Para distribuir os esforços internos, solda-se uma barra reta $AD$, com $D$ apoiado sobre $BC$, coincidindo com a bissetriz interna do ângulo $\\angle BAC$.\n\nQuanto mede a haste parcial $BD$, em decímetros?",
            "opts": opt("$5{,}0\\text{ dm}$", "$5{,}5\\text{ dm}$", "$6{,}0\\text{ dm}$", "$6{,}25\\text{ dm}$", "$6{,}5\\text{ dm}$"),
            "ans": "E",
            "hint": "Aplique o Teorema da Bissetriz Interna: $\\frac{BD}{DC} = \\frac{AB}{AC}$.",
            "sol": "Pelo Teorema da Bissetriz Interna no triângulo $ABC$, o ponto $D$ divide o lado $BC$ na razão dos lados adjacentes:\n\n$$\\frac{BD}{DC} = \\frac{AB}{AC} = \\frac{13}{15}$$\n\nComo $BD + DC = 14\\text{ dm}$, temos:\n\n$$BD = 14 \\cdot \\frac{13}{13 + 15} = 14 \\cdot \\frac{13}{28} = \\frac{13}{2} = 6{,}5\\text{ dm}$$\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nbd = Fraction(14 * 13, 13 + 15)\nRESULT = str(float(bd))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({5.0, 5.5, 6.0, 6.25, float(bd)}) == 5\n",
            "exp": "6.5",
        },
        # 19 - Key A
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q01",
            "phase": "Simulado", "diff": "medio", "topic": "geometria", "sub": "áreas",
            "skill": "Cálculo de área de quadrado rotacionado inscrito em moldura quadrada.",
            "mech": "Subtração de quatro triângulos retângulos congruentes nos cantos da moldura externa.",
            "given": "Partição cíclica das arestas de uma moldura quadrada em partes de 5 cm e 9 cm.",
            "asked": "Superfície do núcleo quadrado interno rotacionado.",
            "inv": "Núcleo cerâmico girado dentro de suporte quadrado de bancada óptica.",
            "fig": ("omif-b6-19-placa-solar.svg", "Moldura quadrada de 14 cm contendo núcleo quadrado interno cujos vértices dividem cada borda em 5 cm e 9 cm.", "Núcleo quadrado rotacionado em suporte óptico."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "montagem de núcleo cerâmico em suporte óptico quadrado",
            "title": "Núcleo quadrado rotacionado em suporte óptico",
            "stmt": "Em uma bancada de óptica, um suporte quadrado de lado $14\\text{ cm}$ acomoda um núcleo cerâmico quadrado inclinado. Os quatro vértices do núcleo encostam nas bordas do suporte, dividindo cada borda ciclicamente em dois trechos de $5\\text{ cm}$ e $9\\text{ cm}$, conforme o esquema.\n\nQuanto mede a superfície do núcleo cerâmico interno, em $\\text{cm}^2$?",
            "opts": opt("$106$", "$112$", "$116$", "$121$", "$128$"),
            "ans": "A",
            "hint": "Desconte da área total do suporte os quatro triângulos retângulos congruentes nos cantos, ou aplique Pitágoras para achar o quadrado do lado interno.",
            "sol": "A área total do suporte quadrado é $14^2 = 196\\text{ cm}^2$.\n\nNos quatro cantos formam-se quatro triângulos retângulos congruentes de catetos $5\\text{ cm}$ e $9\\text{ cm}$. A soma das áreas desses quatro cantos é:\n\n$$4 \\cdot \\frac{5 \\cdot 9}{2} = 90\\text{ cm}^2$$\n\nLogo, a área do núcleo interno é $196 - 90 = 106\\text{ cm}^2$ (o que também coincide com $5^2 + 9^2 = 25 + 81 = 106\\text{ cm}^2$).\n\nAlternativa correta: A.",
            "proof": "res = 14**2 - 4 * (5 * 9) // 2\nassert res == 5**2 + 9**2\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 112, 116, 121, 128}) == 5\n",
            "exp": "106",
        },
        # 20 - Key D
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q02",
            "phase": "Simulado", "diff": "medio", "topic": "combinatoria", "sub": "arranjos e escolhas",
            "skill": "Princípio multiplicativo com restrições posicionais e de composição.",
            "mech": "Escolha sequencial das extremidades seguida da alocação e permutação das posições internas.",
            "given": "Alfabeto de 4 letras e 5 algarismos com regras de início, fim e composição exata.",
            "asked": "Total de chaves distintas de 4 caracteres válidas.",
            "inv": "Configuração de credencial de acesso em roteador de laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "geração de senhas seguras em roteador de bancada",
            "title": "Chaves de acesso com restrição para roteador técnico",
            "stmt": "Para proteger um roteador de bancada, um técnico cria uma chave de $4$ caracteres distintos escolhidos entre as letras $\\{\\text{K}, \\text{M}, \\text{R}, \\text{T}\\}$ e os algarismos $\\{2, 4, 6, 8, 9\\}$. A política de segurança exige que a chave comece por uma letra, termine por um algarismo par e contenha exatamente duas letras e dois algarismos.\n\nQuantas chaves distintas podem ser formadas?",
            "opts": opt("$192$", "$256$", "$320$", "$384$", "$480$"),
            "ans": "D",
            "hint": "Fixe primeiro a $1^{\\text{a}}$ posição (letra) e a $4^{\\text{a}}$ posição (algarismo par); depois escolha a segunda letra, o segundo algarismo e a ordem entre eles nas posições centrais.",
            "sol": "Analisemos cada etapa da escolha sem repetição:\n\n1. $1^{\\text{a}}$ posição (uma das $4$ letras): $4$ opções;\n2. $4^{\\text{a}}$ posição (um dos $4$ algarismos pares em $\\{2, 4, 6, 8\\}$): $4$ opções;\n3. Para as duas posições centrais, precisamos de $1$ letra entre as $3$ restantes ($3$ opções) e $1$ algarismo entre os $4$ restantes ($4$ opções), podendo ser dispostos em $2$ ordens possíveis (letra-algarismo ou algarismo-letra).\n\nPelo Princípio Multiplicativo, o total de chaves é $4 \\cdot 4 \\cdot 3 \\cdot 4 \\cdot 2 = 384$.\n\nAlternativa correta: D.",
            "proof": "import itertools\nletters = set('KMRT')\ndigits = set('24689')\nevens = set('2468')\ncount = 0\nfor p in itertools.permutations('KMRT24689', 4):\n    if p[0] in letters and p[3] in evens and sum(c in letters for c in p) == 2:\n        count += 1\nRESULT = str(count)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({192, 256, 320, count, 480}) == 5\n",
            "exp": "384",
        },
        # 21 - Key E
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q03",
            "phase": "Simulado", "diff": "medio", "topic": "geometria", "sub": "perímetro",
            "skill": "Modelagem algébrica de decomposição de retângulo em quadrado e sub-retângulo.",
            "mech": "Uso do perímetro do sub-retângulo para isolar diretamente o lado maior original.",
            "given": "Perímetro da chapa retangular original e perímetro do retângulo remanescente após corte de um quadrado.",
            "asked": "Área da chapa retangular original.",
            "inv": "Corte de chapa de alumínio em oficina de caldeiraria.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "corte otimizado de chapas de alumínio em caldeiraria",
            "title": "Seccionamento de painel de policarbonato em oficina",
            "stmt": "Um painel retangular de policarbonato apresenta contorno externo de $110\\text{ cm}$. Uma serra de bancada executa um único corte reto paralelo à aresta mais curta, destacando uma lâmina quadrada e deixando uma faixa retangular residual cujo contorno mede $76\\text{ cm}$.\n\nQual era a superfície total do painel antes do corte, em $\\text{cm}^2$?",
            "opts": opt("$540$", "$576$", "$608$", "$624$", "$646$"),
            "ans": "E",
            "hint": "Chamando os lados originais de $L$ e $w$ (com $L > w$), escreva o perímetro do retângulo menor de lados $w$ e $L - w$ e veja o que se cancela.",
            "sol": "Sejam $L$ e $w$ ($L > w$) as dimensões da chapa original. Do perímetro inicial, temos $2(L + w) = 110 \\implies L + w = 55\\text{ cm}$.\n\nAo destacar o quadrado de lado $w$, o retângulo remanescente tem lados $w$ e $L - w$. Seu perímetro é:\n\n$$2\\big(w + (L - w)\\big) = 2L = 76 \\implies L = 38\\text{ cm}$$\n\nSubstituindo em $L + w = 55$, obtemos $w = 17\\text{ cm}$. Portanto, a área original da chapa é $38 \\cdot 17 = 646\\text{ cm}^2$.\n\nAlternativa correta: E.",
            "proof": "L = 76 // 2\nw = 55 - L\narea = L * w\nRESULT = str(area)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({540, 576, 608, 624, area}) == 5\n",
            "exp": "646",
        },
        # 22 - Key C
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q04",
            "phase": "Simulado", "diff": "dificil", "topic": "geometria", "sub": "teorema-de-pitagoras",
            "skill": "Modelagem pitagórica com equidistância entre topos de mastros verticais.",
            "mech": "Igualdade de hipotenusas em dois triângulos retângulos adjacentes sobre a mesma base.",
            "given": "Alturas de dois postes verticais e afastamento horizontal entre suas bases.",
            "asked": "Comprimento comum de cada cabo de aço esticado até o pino no solo.",
            "inv": "Ancoragem simétrica de cabos de tensão entre dois mastros de telemetria.",
            "fig": ("omif-b6-22-suporte-retangulo.svg", "Dois postes verticais de 9 m e 12 m afastados por 21 m no solo, ligados por cabos de comprimento igual L ao pino P.", "Esquema de ancoragem simétrica entre dois mastros de telemetria."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ancoragem simétrica de cabos entre mastros de telemetria",
            "title": "Ancoragem simétrica de cabos entre dois mastros",
            "stmt": "Dois mastros verticais de telemetria, de alturas $9\\text{ m}$ e $12\\text{ m}$, estão fincados em solo horizontal a $21\\text{ m}$ de distância entre suas bases. Um técnico estica um cabo reto do topo de cada mastro até um mesmo pino $P$ cravado no segmento que liga as duas bases, de forma que os dois cabos tenham exatamente o mesmo comprimento $L$.\n\nQuanto mede o comprimento $L$ de cada cabo, em metros?",
            "opts": opt("$12$", "$14$", "$15$", "$16$", "$18$"),
            "ans": "C",
            "hint": "Chame de $x$ a distância da base do mastro de $9\\text{ m}$ até o pino $P$ e iguale os quadrados das hipotenusas: $x^2 + 9^2 = (21 - x)^2 + 12^2$.",
            "sol": "Seja $x$ a distância da base do mastro menor até o pino $P$; então a distância até a base do mastro maior vale $21 - x$. Como os dois cabos têm o mesmo comprimento $L$, o Teorema de Pitágoras fornece:\n\n$$L^2 = x^2 + 9^2 = (21 - x)^2 + 12^2$$\n\nDesenvolvendo a igualdade:\n\n$$x^2 + 81 = 441 - 42x + x^2 + 144 \\implies 42x = 504 \\implies x = 12\\text{ m}$$\n\nSubstituindo $x = 12\\text{ m}$, obtemos $L = \\sqrt{12^2 + 9^2} = \\sqrt{225} = 15\\text{ m}$.\n\nAlternativa correta: C.",
            "proof": "import sympy as sp\nx = sp.Symbol('x')\nsol_x = sp.solve(sp.Eq(x**2 + 9**2, (21 - x)**2 + 12**2), x)[0]\nL = sp.sqrt(sol_x**2 + 9**2)\nRESULT = str(int(L))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({12, 14, int(L), 16, 18}) == 5\n",
            "exp": "15",
        },
        # 23 - Key B
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q05",
            "phase": "Simulado", "diff": "medio", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade discreta combinada com princípio da inclusão-exclusão.",
            "mech": "Contagem de múltiplos de 3 ou 5 em intervalo finito descontando múltiplos de 15.",
            "given": "Lote numerado de 1 a 40 e condição de divisibilidade por 3 ou 5.",
            "asked": "Probabilidade fracionária irredutível do sorteio.",
            "inv": "Auditoria aleatória de peças numeradas em estoque técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "auditoria por amostragem em estoque de peças",
            "title": "Amostragem de múltiplos em inventário técnico",
            "stmt": "Em uma inspeção de almoxarifado, $40$ componentes metálicos recebem gravações sequenciais de $1$ até $40$. Retira-se aleatoriamente uma única unidade para ensaio mecânico.\n\nQual é a chance de a gravação sorteada ser divisível por $3$ ou por $5$?",
            "opts": opt("$\\frac{17}{40}$", "$\\frac{19}{40}$", "$\\frac{21}{40}$", "$\\frac{11}{20}$", "$\\frac{23}{40}$"),
            "ans": "B",
            "hint": "Conte os múltiplos de $3$ e os múltiplos de $5$ até $40$, mas lembre-se de descontar os múltiplos de $15$ para não contá-los duas vezes.",
            "sol": "Entre os inteiros de $1$ a $40$:\n\n- múltiplos de $3$: $\\lfloor 40 / 3 \\rfloor = 13$;\n- múltiplos de $5$: $\\lfloor 40 / 5 \\rfloor = 8$;\n- múltiplos simultâneos de $3$ e $5$ (isto é, de $15$): $\\lfloor 40 / 15 \\rfloor = 2$ (os números $15$ e $30$).\n\nPelo Princípio da Inclusão-Exclusão, há $13 + 8 - 2 = 19$ peças favoráveis. Logo, a probabilidade é $\\frac{19}{40}$.\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nfav = sum(1 for k in range(1, 41) if k % 3 == 0 or k % 5 == 0)\np = Fraction(fav, 40)\nRESULT = str(p)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({Fraction(17,40), p, Fraction(21,40), Fraction(11,20), Fraction(23,40)}) == 5\n",
            "exp": "19/40",
        },
        # 24 - Key D
        {
            "ref": "omif:2020:Simulado:Ensino Médio Técnico:Q06",
            "phase": "Simulado", "diff": "dificil", "topic": "teoria-dos-numeros", "sub": "divisibilidade",
            "skill": "Análise de divisibilidade de expressão racional linear em inteiros positivos.",
            "mech": "Divisão polinomial isolando resto constante e contagem de divisores admissíveis.",
            "given": "Fração algébrica (3n + 26)/(n + 2) com n inteiro positivo.",
            "asked": "Quantidade de inteiros positivos n que tornam a fração inteira.",
            "inv": "Sincronização de razão inteira em divisores de frequência digital.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "divisores inteiros de frequência em circuito digital",
            "title": "Razão inteira em divisor de frequência digital",
            "stmt": "Na configuração de um divisor de frequência digital, o fator de sincronismo vale $\\frac{3n + 26}{n + 2}$, onde $n \\in \\mathbb{Z}_{>0}$. O circuito só opera de modo estável quando essa razão assume valor exato sem parte fracionária.\n\nQuantas escolhas de $n$ garantem estabilidade ao circuito?",
            "opts": opt("$1$", "$2$", "$3$", "$4$", "$6$"),
            "ans": "D",
            "hint": "Reescreva o numerador como $3(n + 2) + 20$ para separar a parte inteira da fração.",
            "sol": "Efetuando a divisão polinomial:\n\n$$\\frac{3n + 26}{n + 2} = \\frac{3(n + 2) + 20}{n + 2} = 3 + \\frac{20}{n + 2}$$\n\nPara que a expressão seja inteira, $n + 2$ deve ser um divisor positivo de $20$. Os divisores positivos de $20$ são $1, 2, 4, 5, 10$ e $20$.\n\nComo $n \\ge 1$, temos $n + 2 \\ge 3$, o que deixa apenas os divisores $4, 5, 10$ e $20$ (correspondendo a $n \\in \\{2, 3, 8, 18\\}$). Portanto, existem $4$ valores possíveis.\n\nAlternativa correta: D.",
            "proof": "vals = [n for n in range(1, 100) if (3*n + 26) % (n + 2) == 0]\nres = len(vals)\nRESULT = str(res)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({1, 2, 3, res, 6}) == 5\n",
            "exp": "4",
        },
        # 25 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q01",
            "phase": "1ª Fase", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "sistema decimal e algarismos",
            "skill": "Representação posicional decimal de números de dois algarismos.",
            "mech": "Equação (10a+b)+(10b+a)=11(a+b) combinada com diferença entre algarismos.",
            "given": "Soma do número com seu reverso e diferença entre dezenas e unidades.",
            "asked": "Produto dos dois algarismos do número.",
            "inv": "Leitura invertida em visor digital de contador mecânico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "verificação de leitura em contador digital de ciclos",
            "title": "Soma com leitura espelhada em contador digital",
            "stmt": "O visor de um contador exibe um inteiro decimal entre $10$ e $99$. Ao espelhar seus dois dígitos e adicionar o registro espelhado ao original, obtém-se $143$. Além disso, o dígito da esquerda supera o da direita em $3$ unidades.\n\nQuanto resulta a multiplicação entre esses dois dígitos?",
            "opts": opt("$40$", "$42$", "$45$", "$48$", "$56$"),
            "ans": "A",
            "hint": "Escreva o número como $10a + b$ e o seu inverso como $10b + a$; a soma dos dois será sempre um múltiplo de $11$.",
            "sol": "Sejam $a$ o algarismo das dezenas e $b$ o das unidades. A soma do número com seu reverso é:\n\n$$(10a + b) + (10b + a) = 11(a + b) = 143 \\implies a + b = 13$$\n\nSabemos também que $a - b = 3$. Somando as duas equações, temos $2a = 16 \\implies a = 8$, e consequentemente $b = 5$.\n\nLogo, o produto dos algarismos é $8 \\cdot 5 = 40$.\n\nAlternativa correta: A.",
            "proof": "sols = [(a, b) for a in range(1, 10) for b in range(10) if (10*a+b)+(10*b+a)==143 and a-b==3]\nassert len(sols) == 1\na, b = sols[0]\nres = a * b\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 42, 45, 48, 56}) == 5\n",
            "exp": "40",
        },
    ]

    cards: list[dict] = []
    candidates: list[dict] = []

    for idx, spc in enumerate(specs, start=1):
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = spc["fig"] is not None
        cards.append(
            {
                "officialRefId": spc["ref"],
                "olympiad": "omif",
                "area": "matematica",
                "targetLevel": "Ensino Médio Técnico",
                "targetPhase": spc["phase"],
                "targetType": "multipla_escolha",
                "topic": spc["topic"],
                "subtopic": spc["sub"],
                "difficulty": spc["diff"],
                "coreSkill": spc["skill"],
                "mathematicalOrScientificMechanism": spc["mech"],
                "givenStructure": spc["given"],
                "askedStructure": spc["asked"],
                "inversionDirective": spc["inv"],
                "requiresFigure": has_fig,
                "figureArchetype": "esquema_tecnico_omif" if has_fig else "",
                "visualStyle": "esquema_tecnico_formal" if has_fig else "texto_puro",
                "abstractionProfile": "matematica_tecnica_aplicada_em",
                "sourceKind": "metadata_only",
                "createdAt": now,
            }
        )

        fig_obj = None
        if has_fig:
            fname, alt, cap = spc["fig"]
            fig_obj = {"url": f"/figures/omif/{fname}", "alt": alt, "caption": cap}

        candidates.append(
            {
                "candidateId": cid,
                "officialRefId": spc["ref"],
                "batchId": BATCH_ID,
                "contextDomain": spc["ctx_dom"],
                "contextScenario": spc["ctx_scen"],
                "question": {
                    "title": spc["title"],
                    "statement": spc["stmt"],
                    "olympiad": "omif",
                    "level": "Ensino Médio Técnico",
                    "topic": spc["topic"],
                    "subtopic": spc["sub"],
                    "competency": "",
                    "difficulty": spc["diff"],
                    "type": "multipla_escolha",
                    "options": spc["opts"],
                    "correctOption": spc["ans"],
                    "hint": spc["hint"],
                    "authorSolution": spc["sol"],
                    "figure": fig_obj,
                    "isOriginal": True,
                    "sourceNote": "Questão autoral PreparOlímpia.",
                    "published": False,
                },
                "proofCode": spc["proof"],
                "proofExpectedAnswer": spc["exp"],
                "figureSpec": {"file": spc["fig"][0]} if has_fig else None,
                "validationStatus": "pending",
                "validationNotes": [],
                "visualQaStatus": "pending" if has_fig else "not_applicable",
                "visualQaNotes": [],
                "auditStatus": "pending",
                "auditResult": None,
                "createdAt": now,
            }
        )

    return cards, candidates


def main() -> None:
    cards, candidates = build_items()
    cards_dir = WORK_DIR / "02_abstract_cards"
    staging_dir = WORK_DIR / "03_staging_candidates" / BATCH_ID
    figures_dir = staging_dir / "figures" / "omif"
    cards_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    (cards_dir / f"{BATCH_ID}_cards.json").write_text(
        json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (staging_dir / f"{BATCH_ID}.json").write_text(
        json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for fname, builder in FIGURES.items():
        (figures_dir / fname).write_text(builder(), encoding="utf-8")

    print(json.dumps({"batchId": BATCH_ID, "cards": len(cards), "candidates": len(candidates), "figures": len(FIGURES)}))


if __name__ == "__main__":
    main()
