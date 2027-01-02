"""Gerador autoral do lote final omif_b10 (8 questões — fechamento 100% da OMIF)."""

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

BATCH_ID = "omif_b10"
T = THEMES["omif_tecnico"]


def svg_semicirculo_triangulo() -> str:
    s = EditorialSvg(400, 230, "Semicírculo de diâmetro AB = 26 cm contendo triângulo retângulo ABC inscrito com cateto AC = 10 cm.", bg=T["bg"])
    cx, cy, R = 200.0, 182.0, 130.0
    A = (cx - R, cy)
    B = (cx + R, cy)
    # AC = 10, AB = 26 -> BC = 24. Projection of C on AB: x_C = A_x + (10^2/26)*scale, scale = 260/26 = 10 px/cm
    # AH = 100/26 = 3.846 cm -> 38.46 px; CH = 10*24/26 = 9.231 cm -> 92.31 px
    C = (A[0] + 38.46, cy - 92.31)
    s.path(f"M {A[0]:g} {A[1]:g} A {R:g} {R:g} 0 0 1 {B[0]:g} {B[1]:g} Z", fill=T["blueprint_soft"], fill_opacity=0.4, stroke=T["ink"], stroke_width=2.3)
    s.polygon([A, B, C], fill=T["amber_soft"], fill_opacity=0.7, stroke=T["amber"], stroke_width=2.2)
    for p, lbl, ox, oy in [(A, "A", -14, 14), (B, "B", 14, 14), (C, "C", -12, -10)]:
        s.vertex(p[0], p[1])
        s.text(p[0] + ox, p[1] + oy, lbl, size=13, weight=700, fill=T["ink"])
    s.text(cx, cy + 24, "Diâmetro AB = 26 cm", size=12, weight=700, fill=T["ink"])
    s.text(A[0] + 2, C[1] + 44, "10 cm", size=11, weight=700, fill=T["amber"])
    s.text(cx + 38, C[1] + 32, "24 cm", size=11, weight=700, fill=T["amber"])
    return s.render()


def svg_grafo_coloracao() -> str:
    s = EditorialSvg(400, 230, "Grafo de 4 servidores A, B, C e D formando um quadrado com diagonal AC para coloração de canais.", bg=T["bg"])
    A = (110.0, 62.0)
    B = (270.0, 62.0)
    C = (270.0, 174.0)
    D = (110.0, 174.0)
    for u, v in [(A, B), (B, C), (C, D), (D, A), (A, C)]:
        s.line(u[0], u[1], v[0], v[1], stroke=T["ink"], stroke_width=2.3)
    for p, lbl, col in [(A, "A", T["blueprint_soft"]), (B, "B", T["cyan_soft"]), (C, "C", T["amber_soft"]), (D, "D", T["circuit_soft"])]:
        s.circle(p[0], p[1], 20, fill=col, stroke=T["ink"], stroke_width=2.2)
        s.text(p[0], p[1] + 5, lbl, size=14, weight=700, fill=T["ink"])
    s.text(190, 210, "Vizinhos ligados devem usar canais distintos (4 canais)", size=11, weight=700, fill=T["muted"])
    return s.render()


FIGURES = {
    "omif-b10-03-semicirculo-inscrito.svg": svg_semicirculo_triangulo,
    "omif-b10-04-grafo-canais.svg": svg_grafo_coloracao,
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
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q07",
            "phase": "Simulado", "diff": "medio", "topic": "algebra", "sub": "proporcao",
            "skill": "Divisão de mistura em razão dada e recomposição após retirada parcial.",
            "mech": "Equacionamento linear de liga metálica bronze (cobre e estanho) em razão 7:3.",
            "given": "Liga de 50 kg na proporção 7:3 de cobre para estanho e adição de estanho puro.",
            "asked": "Massa de estanho a adicionar para nova proporção 7:5.",
            "inv": "Ajuste de composição em fundição de liga metálica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ajuste de proporção de liga metálica em fundição",
            "title": "Ajuste de composição em liga de cobre e estanho",
            "stmt": "Em uma fundição técnica, um cadinho contém $50\\text{ kg}$ de liga composta apenas por cobre e estanho na razão de $7$ partes de cobre para $3$ partes de estanho. Deseja-se acrescentar apenas estanho puro até que a razão entre cobre e estanho passe a ser $7$ para $5$.\n\nQuantos quilogramas de estanho puro precisam ser fundidos ao cadinho?",
            "opts": opt("$8$", "$10$", "$12$", "$15$", "$20$"),
            "ans": "B",
            "hint": "Calcule as massas iniciais de cobre ($35\\text{ kg}$) e estanho ($15\\text{ kg}$); como o cobre permanece em $35\\text{ kg}$, veja quanto estanho corresponde à razão $7:5$.",
            "sol": "Dividindo $50\\text{ kg}$ em $7 + 3 = 10$ partes de $5\\text{ kg}$, temos inicialmente $35\\text{ kg}$ de cobre e $15\\text{ kg}$ de estanho.\n\nMantendo os $35\\text{ kg}$ de cobre ($7$ partes de $5\\text{ kg}$), a nova razão $7:5$ exige $5 \\cdot 5 = 25\\text{ kg}$ de estanho.\n\nPortanto, devem ser adicionados $25 - 15 = 10\\text{ kg}$ de estanho puro.\n\nAlternativa correta: B.",
            "proof": "cu = 50 * 7 // 10\nsn = 50 * 3 // 10\nnew_sn = cu * 5 // 7\nadd = new_sn - sn\nRESULT = str(add)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({8, add, 12, 15, 20}) == 5\n",
            "exp": "10",
        },
        # 02 - Key E
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q08",
            "phase": "Simulado", "diff": "medio", "topic": "algebra", "sub": "sequências e progressões",
            "skill": "Soma de progressão geométrica finita em escala binária.",
            "mech": "Fórmula S_n = a_1 (q^n - 1)/(q - 1) com razão 2.",
            "given": "Sequência de pacotes que dobra a cada segundo durante 8 segundos a partir de 3 KB.",
            "asked": "Volume acumulado transmitido ao final dos 8 segundos.",
            "inv": "Janela de crescimento exponencial (slow start) em protocolo de rede.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "crescimento exponencial de janela em protocolo TCP",
            "title": "Volume acumulado em janela exponencial de rede",
            "stmt": "Durante a fase inicial de um protocolo de rede, um roteador envia $3\\text{ KB}$ no $1^\\circ$ segundo e, em cada segundo seguinte, dobra o volume enviado no segundo anterior, mantendo esse padrão até concluir o $8^\\circ$ segundo.\n\nQual é o volume acumulado transmitido ao término dos $8$ segundos, em KB?",
            "opts": opt("$381$", "$384$", "$510$", "$762$", "$765$"),
            "ans": "E",
            "hint": "Some a progressão geométrica $3 + 6 + 12 + \\dots + 3 \\cdot 2^7 = 3(2^8 - 1)$.",
            "sol": "Trata-se de uma progressão geométrica com $a_1 = 3$, razão $q = 2$ e $n = 8$ termos:\n\n$$S_8 = 3 \\cdot \\frac{2^8 - 1}{2 - 1} = 3 \\cdot (256 - 1) = 3 \\cdot 255 = 765\\text{ KB}$$\n\nAlternativa correta: E.",
            "proof": "s8 = sum(3 * (2**k) for k in range(8))\nRESULT = str(s8)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({381, 384, 510, 762, s8}) == 5\n",
            "exp": "765",
        },
        # 03 - Key A
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q09",
            "phase": "Simulado", "diff": "medio", "topic": "geometria", "sub": "circunferência",
            "skill": "Diferença entre área de semicírculo e triângulo retângulo inscrito.",
            "mech": "Pitágoras na terna 10-24-26 para obter o segundo cateto e subtrair do semicírculo.",
            "given": "Semicírculo de diâmetro 26 cm contendo triângulo inscrito com lado AC = 10 cm.",
            "asked": "Superfície livre do semicírculo fora do triângulo.",
            "inv": "Recorte triangular em visor semicircular de painel.",
            "fig": ("omif-b10-03-semicirculo-inscrito.svg", "Semicírculo de diâmetro AB = 26 cm com triângulo retângulo ABC inscrito de catetos 10 cm e 24 cm.", "Recorte triangular inscrito em visor semicircular."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de área livre em visor semicircular de painel",
            "title": "Área remanescente em visor semicircular com recorte",
            "stmt": "Em um visor semicircular de acrílico de diâmetro $AB = 26\\text{ cm}$, recorta-se uma abertura triangular $ABC$ com o vértice $C$ sobre o arco semicircular e lado $AC = 10\\text{ cm}$.\n\nQual é a superfície de acrílico que resta no visor fora do triângulo $ABC$, em $\\text{cm}^2$?",
            "opts": opt("$84{,}5\\pi - 120$", "$84{,}5\\pi - 130$", "$169\\pi - 120$", "$84{,}5\\pi - 240$", "$169\\pi - 240$"),
            "ans": "A",
            "hint": "Como $AB$ é diâmetro, $\\angle ACB = 90^\\circ$; use Pitágoras para achar $BC = 24\\text{ cm}$ e subtraia a área de $ABC$ da metade do círculo de raio $13\\text{ cm}$.",
            "sol": "O raio do semicírculo é $R = 13\\text{ cm}$, logo sua área vale $\\frac{\\pi \\cdot 13^2}{2} = \\frac{169\\pi}{2} = 84{,}5\\pi\\text{ cm}^2$.\n\nComo $C$ está sobre a semicircunferência de diâmetro $AB$, o triângulo $ABC$ é retângulo em $C$, dando:\n\n$$BC = \\sqrt{26^2 - 10^2} = \\sqrt{676 - 100} = \\sqrt{576} = 24\\text{ cm}$$\n\nA área do triângulo é $\\frac{10 \\cdot 24}{2} = 120\\text{ cm}^2$. Subtraindo, restam $84{,}5\\pi - 120\\text{ cm}^2$.\n\nAlternativa correta: A.",
            "proof": "import sympy as sp\nsemi = sp.Rational(169, 2) * sp.pi\ntri = sp.Rational(10 * 24, 2)\nres = semi - tri\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, sp.Rational(169,2)*sp.pi-130, 169*sp.pi-120, sp.Rational(169,2)*sp.pi-240, 169*sp.pi-240}) == 5\n",
            "exp": "-120 + 169*pi/2",
        },
        # 04 - Key D
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q10",
            "phase": "Simulado", "diff": "medio", "topic": "combinatoria", "sub": "grafos e tabuleiros",
            "skill": "Polinômio cromático elementar em grafo de 4 vértices com diagonal.",
            "mech": "Escolha sequencial de cores para vértices conectados sem interferência de canal.",
            "given": "Grafo com 4 torres (A, B, C, D) ligadas em ciclo ABCD mais enlace diagonal AC, com 4 canais.",
            "asked": "Total de alocações válidas de canais sem interferência entre vizinhos.",
            "inv": "Atribuição de frequências de rádio sem interferência em 4 torres.",
            "fig": ("omif-b10-04-grafo-canais.svg", "Grafo com 4 nós A, B, C, D formando ciclo quadrado mais diagonal AC para atribuição de 4 canais.", "Mapa de enlaces entre as quatro torres de rádio."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "alocação cromática de frequências em torres de rádio",
            "title": "Alocação de frequências sem interferência em torres",
            "stmt": "Quatro torres de rádio ($A, B, C$ e $D$) estão interligadas segundo o mapa de enlaces ilustrado (arestas $AB, BC, CD, DA$ e a diagonal $AC$). Dispõe-se de $4$ canais distintos de frequência, e duas torres ligadas diretamente por uma aresta não podem operar no mesmo canal.\n\nDe quantos modos distintos é possível atribuir canais às $4$ torres sem interferência?",
            "opts": opt("$24$", "$36$", "$42$", "$48$", "$72$"),
            "ans": "D",
            "hint": "Escolha primeiro os canais de $A$ ($4$ opções) e de $C$ ($3$ opções, pois $AC$ é aresta); depois escolha independentemente $B$ e $D$, cada um ligado tanto a $A$ quanto a $C$.",
            "sol": "Atribuindo os canais em ordem:\n\n1. Torre $A$: $4$ escolhas;\n2. Torre $C$ (ligada a $A$): $3$ escolhas;\n3. Torre $B$ (ligada a $A$ e $C$, que têm canais distintos): $4 - 2 = 2$ escolhas;\n4. Torre $D$ (ligada apenas a $A$ e $C$, independente de $B$): $4 - 2 = 2$ escolhas.\n\nPelo Princípio Multiplicativo, existem $4 \\cdot 3 \\cdot 2 \\cdot 2 = 48$ alocações válidas.\n\nAlternativa correta: D.",
            "proof": "import itertools\nedges = [(0,1),(1,2),(2,3),(3,0),(0,2)]\ncnt = sum(1 for col in itertools.product(range(4), repeat=4) if all(col[u]!=col[v] for u,v in edges))\nRESULT = str(cnt)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({24, 36, 42, cnt, 72}) == 5\n",
            "exp": "48",
        },
        # 05 - Key C
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q11",
            "phase": "Simulado", "diff": "medio", "topic": "algebra", "sub": "exponencial",
            "skill": "Modelagem exponencial de crescimento bacteriano em biorreator técnico.",
            "mech": "Uso de N(t) = N_0 * 3^(t/20) para achar tempo de crescimento por fator 27.",
            "given": "Cultura de microrganismos que triplica a cada 20 minutos em biorreator.",
            "asked": "Tempo total em minutos para atingir 27 vezes a população inicial.",
            "inv": "Monitoramento de cultivo em biorreator de biotecnologia.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "crescimento exponencial em biorreator de laboratório",
            "title": "Crescimento exponencial em biorreator técnico",
            "stmt": "Em um biorreator de biotecnologia, a biomassa de uma cultura triplica a cada $20\\text{ minutos}$ em condições controladas.\n\nPartindo de uma amostra inicial de $2\\text{ g}$, após quantos minutos a biomassa atingirá exatamente $54\\text{ g}$?",
            "opts": opt("$40$", "$50$", "$60$", "$80$", "$90$"),
            "ans": "C",
            "hint": "Note que $\\frac{54}{2} = 27 = 3^3$, o que corresponde a $3$ intervalos completos de $20\\text{ minutos}$.",
            "sol": "A lei de crescimento é $M(t) = 2 \\cdot 3^{t/20}$. Igualando a $54\\text{ g}$:\n\n$$2 \\cdot 3^{t/20} = 54 \\implies 3^{t/20} = 27 = 3^3 \\implies \\frac{t}{20} = 3 \\implies t = 60\\text{ minutos}$$\n\nAlternativa correta: C.",
            "proof": "import sympy as sp\nt = sp.Symbol('t')\nsol = int(sp.solve(sp.Eq(2 * 3**(t/20), 54), t)[0])\nRESULT = str(sol)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({40, 50, sol, 80, 90}) == 5\n",
            "exp": "60",
        },
        # 06 - Key A
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q12",
            "phase": "Simulado", "diff": "dificil", "topic": "algebra", "sub": "modelagem algébrica",
            "skill": "Modelagem de sistema linear de custo fixo e variável entre dois planos.",
            "mech": "Ponto de equilíbrio onde duas funções afins de custo se igualam.",
            "given": "Duas tarifas de energia/serviço em nuvem com taxas fixas e custos por hora distintos.",
            "asked": "Quantidade de horas mensais em que ambos os planos custam exatamente o mesmo.",
            "inv": "Comparação de tarifação de servidor em nuvem para laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ponto de equilíbrio entre planos de computação em nuvem",
            "title": "Ponto de equilíbrio entre planos de servidor em nuvem",
            "stmt": "Para hospedar simulações numéricas, um laboratório analisa dois planos mensais de computação em nuvem:\n\n- Plano I: taxa fixa de R$ 120,00 mais R$ 4,50 por hora de uso;\n- Plano II: taxa fixa de R$ 210,00 mais R$ 2,00 por hora de uso.\n\nA partir de quantas horas mensais de processamento os dois planos passam a ter exatamente o mesmo custo total?",
            "opts": opt("$36$", "$32$", "$40$", "$44$", "$48$"),
            "ans": "A",
            "hint": "Iguale $120 + 4{,}5h = 210 + 2{,}0h$ e resolva para $h$.",
            "sol": "Igualando as funções de custo:\n\n$$120 + 4{,}5h = 210 + 2{,}0h \\implies 2{,}5h = 90 \\implies h = \\frac{90}{2{,}5} = 36\\text{ horas}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nh = Fraction(210 - 120, Fraction(45,10) - 2)\nRESULT = str(int(h))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({int(h), 32, 40, 44, 48}) == 5\n",
            "exp": "36",
        },
        # 07 - Key C
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q13",
            "phase": "Simulado", "diff": "dificil", "topic": "algebra", "sub": "notacao-cientifica",
            "skill": "Comparação de ordens de grandeza e taxa de transferência em notação científica.",
            "mech": "Divisão de volume de dados em gigabytes por largura de banda em megabytes por segundo.",
            "given": "Arquivo de 4,8 x 10^10 bytes transferido à taxa de 6,0 x 10^7 bytes/s.",
            "asked": "Tempo de transferência em segundos.",
            "inv": "Transferência de backup de telemetria em rede local gigabit.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de tempo de backup em notação científica",
            "title": "Tempo de transferência de backup em rede técnica",
            "stmt": "Um servidor de telemetria transfere um pacote de backup de $4{,}8 \\times 10^{10}\\text{ bytes}$ por um enlace estável cuja taxa efetiva é $6{,}0 \\times 10^{7}\\text{ bytes/s}$.\n\nQuantos segundos dura exatamente essa transferência?",
            "opts": opt("$80$", "$480$", "$800$", "$1\\,200$", "$8\\,000$"),
            "ans": "C",
            "hint": "Divida $\\frac{4{,}8 \\times 10^{10}}{6{,}0 \\times 10^{7}}$ separando os coeficientes decimais e subtraindo os expoentes de $10$.",
            "sol": "Dividindo o volume total pela taxa de transmissão:\n\n$$t = \\frac{4{,}8 \\times 10^{10}}{6{,}0 \\times 10^{7}} = 0{,}8 \\times 10^{3} = 800\\text{ segundos}$$\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\nt = (Fraction(48, 10) * 10**10) / (6 * 10**7)\nRESULT = str(int(t))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({80, 480, int(t), 1200, 8000}) == 5\n",
            "exp": "800",
        },
        # 08 - Key B
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q14",
            "phase": "Simulado", "diff": "dificil", "topic": "algebra", "sub": "juros",
            "skill": "Depreciação percentual composta em equipamento industrial ao longo de dois anos.",
            "mech": "Aplicação sucessiva de fator (1 - i)^2 sobre valor de aquisição de torno CNC.",
            "given": "Valor inicial R$ 40.000,00 e taxa anual de desvalorização composta de 15% por 2 anos.",
            "asked": "Valor contábil residual ao término do biênio.",
            "inv": "Avaliação patrimonial de torno CNC em oficina técnica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "depreciação composta de torno CNC em inventário",
            "title": "Depreciação composta anual de torno CNC",
            "stmt": "Uma oficina adquiriu um torno CNC por R$ 40.000,00. Para fins de inventário, a contabilidade aplica sobre esse equipamento uma depreciação anual composta de $15\\%$, incidindo a cada ano sobre o valor remanescente do ano anterior.\n\nQual será o valor contábil desse torno exatamente $2$ anos após a compra?",
            "opts": opt("R$ 28.000,00", "R$ 28.900,00", "R$ 29.400,00", "R$ 30.000,00", "R$ 34.000,00"),
            "ans": "B",
            "hint": "Cada ano multiplica o valor remanescente por $1 - 0{,}15 = 0{,}85$; após $2$ anos, calcule $40\\,000 \\cdot (0{,}85)^2$.",
            "sol": "Com depreciação anual de $15\\%$, o equipamento mantém $85\\%$ ($0{,}85$) de seu valor ao final de cada ano. Após $2$ anos:\n\n$$V_2 = 40\\,000 \\cdot (0{,}85)^2 = 40\\,000 \\cdot 0{,}7225 = 28\\,900$$\n\nLogo, o valor contábil será R$ 28.900,00.\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nv2 = int(40000 * Fraction(85, 100)**2)\nRESULT = str(v2)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({28000, v2, 29400, 30000, 34000}) == 5\n",
            "exp": "28900",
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
