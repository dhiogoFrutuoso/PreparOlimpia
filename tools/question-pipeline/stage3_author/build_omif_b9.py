"""Gerador autoral do lote omif_b9 (25 questões — 20 objetivas + 5 dissertativas OMIF)."""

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

BATCH_ID = "omif_b9"
T = THEMES["omif_tecnico"]


def svg_chapa_dois_furos() -> str:
    s = EditorialSvg(420, 230, "Chapa retangular de 24 cm por 12 cm com dois furos circulares tangentes de raio 6 cm cada.", bg=T["bg"])
    x0, y0, w, h = 60.0, 48.0, 288.0, 144.0
    r = h / 2
    s.rect(x0, y0, w, h, fill=T["blueprint_soft"], stroke=T["ink"], stroke_width=2.3)
    s.circle(x0 + r, y0 + r, r, fill=T["bg"], stroke=T["blueprint"], stroke_width=2.1)
    s.circle(x0 + 3 * r, y0 + r, r, fill=T["bg"], stroke=T["blueprint"], stroke_width=2.1)
    s.line(x0 + r, y0 + r, x0 + 2 * r, y0 + r, stroke=T["amber"], stroke_width=2.0)
    s.vertex(x0 + r, y0 + r)
    s.vertex(x0 + 3 * r, y0 + r)
    s.text(x0 + 1.5 * r, y0 + r - 8, "6 cm", size=12, weight=700, fill=T["amber"])
    s.text(x0 + w / 2, y0 - 12, "24 cm", size=13, weight=700, fill=T["ink"])
    s.text(x0 - 24, y0 + h / 2 + 5, "12 cm", size=12, weight=700, fill=T["ink"])
    s.text(x0 + w / 2, y0 + h + 22, "Dois furos circulares tangentes", size=12, weight=600, fill=T["muted"])
    return s.render()


def svg_polias_correia() -> str:
    s = EditorialSvg(400, 230, "Duas polias circulares de raios 8 cm e 2 cm acopladas por engrenamento direto.", bg=T["bg"])
    c1 = (132.0, 118.0)
    r1 = 76.0
    r2 = 28.0
    c2 = (c1[0] + r1 + r2, 118.0)
    s.circle(c1[0], c1[1], r1, fill=T["cyan_soft"], stroke=T["ink"], stroke_width=2.3)
    s.circle(c2[0], c2[1], r2, fill=T["amber_soft"], stroke=T["ink"], stroke_width=2.3)
    s.line(c1[0], c1[1], c1[0] - r1 * 0.7, c1[1] - r1 * 0.7, stroke=T["blueprint"], stroke_width=2.0)
    s.line(c2[0], c2[1], c2[0] + r2, c2[1], stroke=T["amber"], stroke_width=2.0)
    s.vertex(c1[0], c1[1])
    s.vertex(c2[0], c2[1])
    s.text(c1[0], c1[1] + 22, "Polia A", size=12, weight=700, fill=T["ink"])
    s.text(c1[0] - 28, c1[1] - 32, "R = 8 cm", size=11, weight=700, fill=T["blueprint"])
    s.text(c2[0], c2[1] - 38, "Polia B", size=12, weight=700, fill=T["ink"])
    s.text(c2[0] + 18, c2[1] + 18, "r = 2 cm", size=11, weight=700, fill=T["amber"], anchor="start")
    s.rect(284, 68, 102, 96, fill=T["surface"], stroke=T["border"], stroke_width=1.3, rx=8)
    s.text(335, 96, "Sem deslize", size=12, weight=700, fill=T["ink"])
    s.text(335, 122, "A: 150 rpm", size=12, weight=600, fill=T["blueprint"])
    s.text(335, 146, "B: ? rpm", size=12, weight=700, fill=T["amber"])
    return s.render()


def svg_circulos_tangentes() -> str:
    s = EditorialSvg(400, 230, "Dois círculos tangentes externamente de raios 9 cm e 4 cm apoiados sobre uma reta tangente comum.", bg=T["bg"])
    y_base = 192.0
    # scale 11 px/cm
    r1, r2 = 72.0, 32.0  # ratio 9:4 -> 72:32 (8 px/cm)
    c1 = (116.0, y_base - r1)
    dx = math.sqrt((r1 + r2) ** 2 - (r1 - r2) ** 2)
    c2 = (c1[0] + dx, y_base - r2)
    s.line(30, y_base, 370, y_base, stroke=T["ink"], stroke_width=2.3)
    s.circle(c1[0], c1[1], r1, fill=T["blueprint_soft"], fill_opacity=0.5, stroke=T["ink"], stroke_width=2.2)
    s.circle(c2[0], c2[1], r2, fill=T["circuit_soft"], fill_opacity=0.55, stroke=T["ink"], stroke_width=2.2)
    s.line(c1[0], c1[1], c2[0], c2[1], stroke=T["amber"], stroke_width=2.0, dash="4 3")
    s.line(c1[0], c1[1], c1[0], y_base, stroke=T["blueprint"], stroke_width=1.8)
    s.line(c2[0], c2[1], c2[0], y_base, stroke=T["circuit"], stroke_width=1.8)
    for p, lbl, ox, oy in [(c1, "O1", -14, -6), (c2, "O2", 14, -8), ((c1[0], y_base), "P", 0, 18), ((c2[0], y_base), "Q", 0, 18)]:
        s.vertex(p[0], p[1])
        s.text(p[0] + ox, p[1] + oy, lbl, size=12, weight=700, fill=T["ink"])
    s.text(c1[0] - 26, y_base - r1 / 2, "9 cm", size=11, weight=700, fill=T["blueprint"])
    s.text(c2[0] + 24, y_base - r2 / 2, "4 cm", size=11, weight=700, fill=T["circuit"])
    s.text((c1[0] + c2[0]) / 2, y_base + 22, "PQ = ?", size=12, weight=700, fill=T["amber"])
    return s.render()


def svg_dobra_retangulo() -> str:
    s = EditorialSvg(400, 230, "Chapa retangular ABCD de 16 cm por 12 cm com diagonal AC e triângulo interno formado por corte paralelo.", bg=T["bg"])
    x0, y0, w, h = 76.0, 42.0, 240.0, 144.0
    s.rect(x0, y0, w, h, fill=T["surface"], stroke=T["ink"], stroke_width=2.3)
    # P on AB (bottom) at x0 + 90 -> 6 cm from A? Let's show diagonal BD and perpendicular from A to BD
    A = (x0, y0 + h)
    B = (x0 + w, y0 + h)
    C = (x0 + w, y0)
    D = (x0, y0)
    s.line(A[0], A[1], C[0], C[1], stroke=T["blueprint"], stroke_width=2.2)
    # Foot H of B on AC: AC = (w, -h), AB = (w, 0). t = (w^2)/(w^2+h^2)
    t = (w * w) / (w * w + h * h)
    H = (A[0] + t * w, A[1] - t * h)
    s.line(B[0], B[1], H[0], H[1], stroke=T["amber"], stroke_width=2.2, dash="5 3")
    for p, lbl, ox, oy in [(A, "A", -14, 10), (B, "B", 14, 10), (C, "C", 14, -4), (D, "D", -14, -4), (H, "H", -10, -10)]:
        s.vertex(p[0], p[1])
        s.text(p[0] + ox, p[1] + oy, lbl, size=12, weight=700, fill=T["ink"])
    s.text(x0 + w / 2, y0 + h + 22, "16 cm", size=12, weight=700, fill=T["ink"])
    s.text(x0 - 26, y0 + h / 2 + 4, "12 cm", size=12, weight=700, fill=T["ink"])
    s.text((B[0] + H[0]) / 2 + 16, (B[1] + H[1]) / 2 + 6, "BH", size=12, weight=700, fill=T["amber"])
    return s.render()


FIGURES = {
    "omif-b9-02-chapa-dois-furos.svg": svg_chapa_dois_furos,
    "omif-b9-07-polias-acopladas.svg": svg_polias_correia,
    "omif-b9-10-rolos-tangentes.svg": svg_circulos_tangentes,
    "omif-b9-18-chapa-diagonal.svg": svg_dobra_retangulo,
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
        # 01 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q17",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "padroes",
            "skill": "Determinação de dígito em posição elevada de cadeia periódica concatenada.",
            "mech": "Divisão euclidiana pelo período de 6 dígitos repetidos.",
            "given": "Sequência periódica infinita gerada pela repetição do bloco 204819.",
            "asked": "Algarismo localizado na 2027ª posição da cadeia.",
            "inv": "Fluxo periódico de bits decimais em sinal de teste.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "transmissão periódica de sequência decimal de teste",
            "title": "Dígito em posição avançada de fluxo periódico",
            "stmt": "Um gerador de teste transmite indefinidamente o bloco de seis algarismos `204819`, formando a cadeia contínua `204819204819204819...`.\n\nQual algarismo ocupa exatamente a $2\\,027^{\\text{a}}$ posição dessa cadeia?",
            "opts": opt("$2$", "$0$", "$4$", "$1$", "$9$"),
            "ans": "D",
            "hint": "Divida $2\\,027$ por $6$ e use o resto para localizar a posição dentro do bloco `204819`.",
            "sol": "Como o bloco se repete a cada $6$ posições, dividimos $2\\,027$ por $6$:\n\n$$2\\,027 = 6 \\cdot 337 + 5$$\n\nO resto $5$ indica que a $2\\,027^{\\text{a}}$ posição coincide com o $5^\\circ$ algarismo do bloco `204819`, que é `1`.\n\nAlternativa correta: D.",
            "proof": "blk = '204819'\nres = blk[(2027 - 1) % len(blk)]\nRESULT = res\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'2', '0', '4', res, '9'}) == 5\n",
            "exp": "1",
        },
        # 02 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q18",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "geometria", "sub": "áreas",
            "skill": "Área remanescente de chapa retangular após perfuração de dois círculos tangentes.",
            "mech": "Subtração de 2*pi*r^2 da área do retângulo 4r x 2r.",
            "given": "Chapa retangular de 24 cm por 12 cm com dois furos circulares máximos tangentes.",
            "asked": "Superfície metálica restante em forma exata.",
            "inv": "Estampagem de dois furos tangentes em chapa retangular.",
            "fig": ("omif-b9-02-chapa-dois-furos.svg", "Chapa retangular de 24 cm por 12 cm com dois furos circulares tangentes de raio 6 cm.", "Estampagem de dois furos circulares na chapa."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "estampagem de furos circulares em chapa retangular",
            "title": "Chapa retangular com dois furos circulares tangentes",
            "stmt": "Em uma estamparia, uma placa metálica de $24\\text{ cm} \\times 12\\text{ cm}$ recebe dois recortes circulares idênticos de raio $6\\text{ cm}$ que se tocam no meio e encostam exatamente nas bordas da placa, conforme o desenho técnico.\n\nQual é a superfície metálica remanescente na placa, em $\\text{cm}^2$?",
            "opts": opt("$288 - 36\\pi$", "$288 - 72\\pi$", "$288 - 108\\pi$", "$288 - 144\\pi$", "$144 - 36\\pi$"),
            "ans": "B",
            "hint": "Subtraia da área do retângulo ($24 \\cdot 12$) o dobro da área de um círculo de raio $6\\text{ cm}$.",
            "sol": "A área original da chapa é $24 \\cdot 12 = 288\\text{ cm}^2$.\n\nCada furo circular de raio $6\\text{ cm}$ remove $\\pi \\cdot 6^2 = 36\\pi\\text{ cm}^2$, logo os dois furos removem $72\\pi\\text{ cm}^2$.\n\nRestam $288 - 72\\pi\\text{ cm}^2$ de metal.\n\nAlternativa correta: B.",
            "proof": "import sympy as sp\nres = 24 * 12 - 2 * sp.pi * 6**2\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({288-36*sp.pi, res, 288-108*sp.pi, 288-144*sp.pi, 144-36*sp.pi}) == 5\n",
            "exp": "288 - 72*pi",
        },
        # 03 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q19",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "algebra", "sub": "logaritmos",
            "skill": "Resolução de equação exponencial via logaritmo em decaimento de carga.",
            "mech": "Isolamento de potência de 2 em modelo de descarga de capacitor.",
            "given": "Lei de decaimento Q(t) = 800 * 2^(-t/5) e meta de carga residual 25 mC.",
            "asked": "Instante t em segundos em que a carga atinge 25 mC.",
            "inv": "Descarga exponencial de capacitor em bancada de eletrônica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "descarga exponencial de capacitor em bancada",
            "title": "Tempo de descarga em capacitor de bancada",
            "stmt": "A carga elétrica $Q(t)$ (em milicoulombs) armazenada em um capacitor em descarga varia com o tempo $t$ (em segundos) segundo o modelo $Q(t) = 800 \\cdot 2^{-t/5}$.\n\nApós quantos segundos a carga armazenada cai exatamente para $25\\text{ mC}$?",
            "opts": opt("$10$", "$15$", "$20$", "$22$", "$25$"),
            "ans": "E",
            "hint": "Divida $800$ por $25$ para obter uma potência exata de $2$ e iguale os expoentes.",
            "sol": "Igualando $Q(t) = 25$:\n\n$$800 \\cdot 2^{-t/5} = 25 \\implies 2^{-t/5} = \\frac{25}{800} = \\frac{1}{32} = 2^{-5}$$\n\nIgualando os expoentes, temos $-\\frac{t}{5} = -5 \\implies t = 25\\text{ s}$.\n\nAlternativa correta: E.",
            "proof": "import sympy as sp\nt = sp.Symbol('t')\nsol = int(sp.solve(sp.Eq(800 * 2**(-t/5), 25), t)[0])\nRESULT = str(sol)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({10, 15, 20, 22, sol}) == 5\n",
            "exp": "25",
        },
        # 04 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q20",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "algebra", "sub": "equações",
            "skill": "Modelagem de diluição de solução por adição de solvente puro.",
            "mech": "Conservação da massa de soluto alterando o volume total do reservatório.",
            "given": "Volume inicial 12 L a 30% de etanol e concentração alvo de 20%.",
            "asked": "Volume de água pura a acrescentar.",
            "inv": "Ajuste de concentração de líquido de arrefecimento técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "diluição de fluido de arrefecimento em oficina",
            "title": "Diluição de fluido de arrefecimento em oficina",
            "stmt": "Um técnico dispõe de $12\\text{ L}$ de fluido de arrefecimento contendo $30\\%$ de aditivo concentrado e $70\\%$ de água desmineralizada. Para adequar a mistura a um motor, ele precisa reduzir a concentração do aditivo para exatamente $20\\%$ acrescentando apenas água desmineralizada.\n\nQuantos litros de água desmineralizada devem ser adicionados?",
            "opts": opt("$6$", "$5$", "$4$", "$8$", "$9$"),
            "ans": "A",
            "hint": "A quantidade de aditivo puro permanece fixa em $30\\%$ de $12\\text{ L}$ ($3{,}6\\text{ L}$); determine qual volume total faz $3{,}6\\text{ L}$ representar $20\\%$.",
            "sol": "O volume de aditivo puro no recipiente é $0{,}30 \\cdot 12 = 3{,}6\\text{ L}$ e não muda ao adicionar água.\n\nSe acrescentarmos $x$ litros de água, o volume total passa a $12 + x$, devendo satisfazer:\n\n$$\\frac{3{,}6}{12 + x} = 0{,}20 \\implies 12 + x = \\frac{3{,}6}{0{,}20} = 18 \\implies x = 6\\text{ L}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nx = Fraction(36, 10) / Fraction(2, 10) - 12\nRESULT = str(int(x))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({int(x), 5, 4, 8, 9}) == 5\n",
            "exp": "6",
        },
        # 05 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q21",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "teoria-dos-numeros", "sub": "aritmética modular",
            "skill": "Teorema Chinês dos Restos em nível elementar para congruências simultâneas.",
            "mech": "Busca do menor inteiro positivo com restos 2 (mod 5) e 4 (mod 7).",
            "given": "Sincronização de dois ciclos de manutenção com defasagens conhecidas.",
            "asked": "Menor número positivo de dias satisfazendo simultaneamente ambas as condições.",
            "inv": "Alinhamento de duas rotinas periódicas de calibração industrial.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "sincronização modular de rotinas de calibração",
            "title": "Sincronização modular de ciclos de calibração",
            "stmt": "O contador de ciclos $n$ (inteiro positivo) de uma máquina CNC aciona um alerta simultâneo quando deixa resto $2$ na divisão por $5$ e resto $4$ na divisão por $7$.\n\nDetermine o menor inteiro positivo $n$ capaz de acionar esse alerta.",
            "opts": opt("$17$", "$22$", "$32$", "$37$", "$42$"),
            "ans": "C",
            "hint": "Liste os inteiros da forma $7k + 4$ ($4, 11, 18, 25, 32, \\dots$) até encontrar o primeiro que termina em $2$ ou $7$.",
            "sol": "Os inteiros positivos com resto $4$ módulo $7$ são: $4, 11, 18, 25, 32, \\dots$\n\nTestando o resto na divisão por $5$:\n- $4 \\equiv 4$, $11 \\equiv 1$, $18 \\equiv 3$, $25 \\equiv 0$, $32 \\equiv 2 \\pmod{5}$.\n\nPortanto, o menor inteiro positivo é $n = 32$.\n\nAlternativa correta: C.",
            "proof": "res = next(n for n in range(1, 100) if n % 5 == 2 and n % 7 == 4)\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({17, 22, res, 37, 42}) == 5\n",
            "exp": "32",
        },
        # 06 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q22",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "combinatoria", "sub": "invariantes e jogos",
            "skill": "Invariante de paridade em processo iterativo de remoção e inserção.",
            "mech": "Análise da paridade da quantidade de itens de um tipo a cada operação.",
            "given": "Urna com 17 fichas azuis e 14 vermelhas e regra de substituição em pares.",
            "asked": "Cor garantida da última ficha remanescente.",
            "inv": "Simulação de invariante em fila de estados binários.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "invariante de paridade em protocolo de redução de tokens",
            "title": "Invariante de paridade na redução de tokens",
            "stmt": "Um simulador armazena $17$ tokens azuis e $14$ tokens vermelhos. A cada passo, o algoritmo remove dois tokens quaisquer e devolve apenas um, conforme a regra:\n\n- se os dois removidos tiverem a **mesma cor**, devolve $1$ token **vermelho**;\n- se tiverem **cores diferentes**, devolve $1$ token **azul**.\n\nO processo termina quando resta exatamente $1$ token no simulador. O que se pode afirmar com certeza sobre esse último token?",
            "opts": opt("Será necessariamente vermelho", "Será necessariamente azul", "Depende da ordem das retiradas", "O processo nunca termina", "Restarão sempre dois tokens"),
            "ans": "B",
            "hint": "Observe o que acontece com a quantidade $A$ de tokens azuis em cada um dos três casos possíveis (AA, VV ou AV): a paridade de $A$ nunca muda!",
            "sol": "Analisemos a variação do número $A$ de tokens azuis em cada passo:\n\n- Remove $2$ azuis e devolve $1$ vermelho: $A \\to A - 2$ (paridade preservada);\n- Remove $2$ vermelhos e devolve $1$ vermelho: $A \\to A$ (paridade preservada);\n- Remove $1$ azul e $1$ vermelho e devolve $1$ azul: $A \\to A$ (paridade preservada).\n\nComo a cada passo o total de tokens diminui em $1$, o processo termina após $30$ passos com $1$ único token. Como inicialmente $A = 17$ é ímpar e a paridade de $A$ é invariante, ao final só podemos ter $A = 1$ (e não $A = 0$). Logo, o último token será necessariamente azul.\n\nAlternativa correta: B.",
            "proof": "A_parity = 17 % 2\nassert A_parity == 1\nRESULT = 'azul'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({'vermelho', RESULT, 'depende', 'nunca', 'dois'}) == 5\n",
            "exp": "azul",
        },
        # 07 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q23",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "proporcao",
            "skill": "Transmissão rotacional entre polias acopladas sem deslizamento.",
            "mech": "Conservação da velocidade tangencial: f_1 * R_1 = f_2 * R_2.",
            "given": "Polia motora de raio 8 cm a 150 rpm acoplada à polia movida de raio 2 cm.",
            "asked": "Frequência de rotação da polia menor em rpm.",
            "inv": "Acoplamento mecânico de polias em transmissão industrial.",
            "fig": ("omif-b9-07-polias-acopladas.svg", "Duas polias acopladas de raios 8 cm (150 rpm) e 2 cm (rpm desconhecida).", "Transmissão direta sem deslizamento entre polias A e B."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "transmissão mecânica entre polias acopladas",
            "title": "Rotação de polias acopladas sem deslizamento",
            "stmt": "Em um mecanismo de transmissão industrial, a polia motora $A$ de raio $R = 8\\text{ cm}$ gira a $150\\text{ rpm}$ e aciona, por contato direto sem deslizamento, a polia movida $B$ de raio $r = 2\\text{ cm}$.\n\nQual é a frequência de rotação da polia $B$, em rotações por minuto (rpm)?",
            "opts": opt("$37{,}5$", "$300$", "$450$", "$500$", "$600$"),
            "ans": "E",
            "hint": "Sem deslizamento, o produto raio $\\times$ frequência é o mesmo nas duas polias: $R \\cdot f_A = r \\cdot f_B$.",
            "sol": "Como não há deslizamento no ponto de contato, os comprimentos percorridos por minuto são iguais:\n\n$$2\\pi R f_A = 2\\pi r f_B \\implies R f_A = r f_B$$\n\nSubstituindo os dados: $8 \\cdot 150 = 2 \\cdot f_B \\implies f_B = \\frac{1\\,200}{2} = 600\\text{ rpm}$.\n\nAlternativa correta: E.",
            "proof": "fb = (8 * 150) // 2\nRESULT = str(fb)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({37.5, 300, 450, 500, fb}) == 5\n",
            "exp": "600",
        },
        # 08 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q24",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "circunferência",
            "skill": "Comprimento de arco circular e conversão entre graus e radianos.",
            "mech": "Fórmula L = (theta/360) * 2*pi*R para setor de 120°.",
            "given": "Braço robótico de raio 15 cm varrendo arco de 120°.",
            "asked": "Distância percorrida pela ponta do braço em centímetros.",
            "inv": "Trajetória circular de atuador robótico em bancada.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "trajetória angular de braço robótico articulado",
            "title": "Arco percorrido pela ponta de um braço robótico",
            "stmt": "A haste rígida de um braço robótico mede $15\\text{ cm}$ a partir de seu pivô fixo e executa um giro contínuo de $120^\\circ$ no plano horizontal.\n\nQual distância exata a extremidade livre da haste percorre ao longo desse giro, em centímetros?",
            "opts": opt("$10\\pi$", "$12\\pi$", "$15\\pi$", "$20\\pi$", "$30\\pi$"),
            "ans": "A",
            "hint": "Um giro de $120^\\circ$ corresponde a $\\frac{120}{360} = \\frac{1}{3}$ de uma circunferência completa de comprimento $2\\pi R$.",
            "sol": "O comprimento do arco circular é:\n\n$$L = \\frac{120^\\circ}{360^\\circ} \\cdot 2\\pi R = \\frac{1}{3} \\cdot 2\\pi \\cdot 15 = 10\\pi\\text{ cm}$$\n\nAlternativa correta: A.",
            "proof": "import sympy as sp\nL = sp.Rational(120, 360) * 2 * sp.pi * 15\nRESULT = str(L)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({L, 12*sp.pi, 15*sp.pi, 20*sp.pi, 30*sp.pi}) == 5\n",
            "exp": "10*pi",
        },
        # 09 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q25",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "polígonos",
            "skill": "Área de triângulo equilátero circunscrito a circunferência de raio conhecido.",
            "mech": "Relação entre apótema (inraio r = h/3) e lado L = 2*r*sqrt(3).",
            "given": "Tubulação circular de raio 4 cm alojada tangencialmente dentro de calha triangular equilátera.",
            "asked": "Superfície da seção triangular equilátera externa.",
            "inv": "Alojamento de tubo cilíndrico em canaleta triangular equilátera.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "seção triangular equilátera circunscrita a tubulação",
            "title": "Seção triangular equilátera em torno de tubulação",
            "stmt": "Um tubo cilíndrico de raio externo $r = 4\\text{ cm}$ encaixa-se perfeitamente no interior de uma calha cuja seção transversal é um triângulo equilátero tangente aos três lados do tubo (ou seja, a circunferência está inscrita no triângulo).\n\nQuanto mede a superfície da seção triangular da calha, em $\\text{cm}^2$?",
            "opts": opt("$24\\sqrt{3}$", "$32\\sqrt{3}$", "$36\\sqrt{3}$", "$48\\sqrt{3}$", "$64\\sqrt{3}$"),
            "ans": "D",
            "hint": "No triângulo equilátero, a altura é $h = 3r$; a partir de $h = \\frac{L\\sqrt{3}}{2}$, encontre o lado $L$ e calcule a área $\\frac{L \\cdot h}{2}$.",
            "sol": "No triângulo equilátero, o incentro divide a altura na razão $2:1$, logo $h = 3r = 3 \\cdot 4 = 12\\text{ cm}$.\n\nComo $h = \\frac{L\\sqrt{3}}{2}$, obtemos:\n\n$$L = \\frac{2h}{\\sqrt{3}} = \\frac{24}{\\sqrt{3}} = 8\\sqrt{3}\\text{ cm}$$\n\nA área da seção triangular vale:\n\n$$A = \\frac{L \\cdot h}{2} = \\frac{8\\sqrt{3} \\cdot 12}{2} = 48\\sqrt{3}\\text{ cm}^2$$\n\nAlternativa correta: D.",
            "proof": "import sympy as sp\nr = 4\nh = 3 * r\nL = 2 * h / sp.sqrt(3)\nA = sp.simplify(L * h / 2)\nRESULT = str(A)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({24*sp.sqrt(3), 32*sp.sqrt(3), 36*sp.sqrt(3), A, 64*sp.sqrt(3)}) == 5\n",
            "exp": "48*sqrt(3)",
        },
        # 10 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q26",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "teorema-de-pitagoras",
            "skill": "Distância entre pontos de tangência de dois círculos tangentes externamente sobre reta comum.",
            "mech": "Fórmula PQ = 2*sqrt(R*r) obtida pelo Teorema de Pitágoras no trapézio retângulo.",
            "given": "Dois rolos cilíndricos de raios 9 cm e 4 cm encostados entre si sobre bancada plana.",
            "asked": "Distância entre os dois pontos de contato com a bancada.",
            "inv": "Apoio simultâneo de dois cilindros metálicos sobre mesa plana.",
            "fig": ("omif-b9-10-rolos-tangentes.svg", "Dois círculos tangentes externamente de raios 9 cm e 4 cm apoiados nos pontos P e Q de uma reta horizontal.", "Dois rolos cilíndricos tangentes sobre bancada plana."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "contato de dois rolos cilíndricos tangentes em bancada",
            "title": "Distância de contato entre dois rolos cilíndricos",
            "stmt": "Dois rolos cilíndricos metálicos de raios $9\\text{ cm}$ e $4\\text{ cm}$ repousam sobre uma bancada horizontal, encostando-se lateralmente um no outro (tangentes externamente) e tocando a bancada nos pontos $P$ e $Q$, como mostra o perfil.\n\nQual é a distância $PQ$ entre os pontos de apoio na bancada, em centímetros?",
            "opts": opt("$10$", "$11$", "$12$", "$13$", "$14$"),
            "ans": "C",
            "hint": "Forme um triângulo retângulo com hipotenusa $O_1O_2 = 9 + 4 = 13\\text{ cm}$ e cateto vertical $9 - 4 = 5\\text{ cm}$; o outro cateto é $PQ$.",
            "sol": "A distância entre os centros é a soma dos raios: $O_1O_2 = 9 + 4 = 13\\text{ cm}$.\n\nTraçando por $O_2$ uma paralela à bancada até o raio vertical $O_1P$, formamos um triângulo retângulo de hipotenusa $13\\text{ cm}$ e cateto vertical $9 - 4 = 5\\text{ cm}$. Logo:\n\n$$PQ = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\text{ cm}$$\n\nAlternativa correta: C.",
            "proof": "import math\npq = math.isqrt((9 + 4)**2 - (9 - 4)**2)\nRESULT = str(pq)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({10, 11, pq, 13, 14}) == 5\n",
            "exp": "12",
        },
        # 11 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q27",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "algebra", "sub": "notacao-cientifica",
            "skill": "Operações com notação científica e ordens de grandeza em eletrônica.",
            "mech": "Divisão de potências de 10 convertendo microsegundos e gigahertz.",
            "given": "Frequência de clock de 2,5 GHz e janela de tempo de 40 microssegundos.",
            "asked": "Total de ciclos executados em notação científica.",
            "inv": "Contagem de ciclos de clock em microprocessador de bancada.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de ciclos de clock em notação científica",
            "title": "Ciclos de clock de processador em microssegundos",
            "stmt": "Um processador embarcado opera à frequência constante de $2{,}5\\text{ GHz}$ ($2{,}5 \\times 10^9$ ciclos por segundo). Durante uma interrupção de hardware que dura exatamente $40\\text{ }\\mu\\text{s}$ ($40 \\times 10^{-6}$ segundos), quantos ciclos de clock o processador executa?",
            "opts": opt("$1{,}0 \\times 10^5$", "$1{,}0 \\times 10^4$", "$2{,}5 \\times 10^5$", "$4{,}0 \\times 10^5$", "$1{,}0 \\times 10^6$"),
            "ans": "A",
            "hint": "Multiplique $(2{,}5 \\times 10^9) \\cdot (4{,}0 \\times 10^{-5})$, somando os expoentes de $10$.",
            "sol": "Convertendo $40 \\times 10^{-6}\\text{ s} = 4{,}0 \\times 10^{-5}\\text{ s}$, o total de ciclos é:\n\n$$N = (2{,}5 \\times 10^9) \\cdot (4{,}0 \\times 10^{-5}) = 10{,}0 \\times 10^4 = 1{,}0 \\times 10^5\\text{ ciclos}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nn = Fraction(25, 10) * 10**9 * Fraction(40, 10**6)\nRESULT = str(int(n))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({int(n), 10**4, 250000, 400000, 10**6}) == 5\n",
            "exp": "100000",
        },
        # 12 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q28",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "algebra", "sub": "funções",
            "skill": "Composição e inversão de função afim em conversão de escalas.",
            "mech": "Determinação de f^-1(y) a partir de calibração linear de sensor.",
            "given": "Função afim V(T) = 0,04T + 1,2 relacionando temperatura e tensão.",
            "asked": "Temperatura correspondente à leitura de 3,0 V no voltímetro.",
            "inv": "Calibração linear de termopar em laboratório de instrumentação.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "calibração afim de sensor térmico de tensão",
            "title": "Inversão de curva linear em sensor térmico",
            "stmt": "Em um laboratório de instrumentação, um transdutor converte temperatura $T$ (em $^\\circ\\text{C}$) em tensão elétrica $V$ (em volts) pela relação linear $V(T) = 0{,}04T + 1{,}2$.\n\nSe o voltímetro acusar exatamente $3{,}0\\text{ V}$, qual temperatura o transdutor está medindo?",
            "opts": opt("$35^\\circ\\text{C}$", "$40^\\circ\\text{C}$", "$42^\\circ\\text{C}$", "$45^\\circ\\text{C}$", "$50^\\circ\\text{C}$"),
            "ans": "D",
            "hint": "Substitua $V = 3{,}0$ na equação $0{,}04T + 1{,}2 = 3{,}0$ e isole $T$.",
            "sol": "Resolvendo para $T$ quando $V = 3{,}0\\text{ V}$:\n\n$$0{,}04T + 1{,}2 = 3{,}0 \\implies 0{,}04T = 1{,}8 \\implies T = \\frac{1{,}8}{0{,}04} = \\frac{180}{4} = 45^\\circ\\text{C}$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nT = (Fraction(30, 10) - Fraction(12, 10)) / Fraction(4, 100)\nRESULT = str(int(T))\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({35, 40, 42, int(T), 50}) == 5\n",
            "exp": "45",
        },
        # 13 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q29",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "algebra", "sub": "funções",
            "skill": "Avaliação de função periódica definida por partes em sinal triangular.",
            "mech": "Redução do instante pelo período de 8 ms seguida de avaliação no ramo decrescente.",
            "given": "Onda triangular periódica de período 8 ms definida linearmente em [0,4] e [4,8].",
            "asked": "Amplitude do sinal no instante t = 53 ms.",
            "inv": "Leitura de amplitude em gerador de onda triangular de bancada.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "leitura de onda triangular periódica em osciloscópio",
            "title": "Amplitude instantânea em onda triangular periódica",
            "stmt": "Um gerador de funções emite uma onda triangular periódica $w(t)$ (em volts) cujo ciclo completo dura exatamente $8\\text{ ms}$, repetindo-se indefinidamente. No primeiro ciclo ($0 \\le t \\le 8$), o sinal é descrito por:\n\n- $w(t) = 1{,}5t$, para $0 \\le t \\le 4$;\n- $w(t) = 12 - 1{,}5t$, para $4 < t \\le 8$.\n\nQual é a amplitude $w(53)$ registrada no osciloscópio no instante $t = 53\\text{ ms}$?",
            "opts": opt("$3{,}0\\text{ V}$", "$4{,}5\\text{ V}$", "$5{,}0\\text{ V}$", "$6{,}0\\text{ V}$", "$7{,}5\\text{ V}$"),
            "ans": "B",
            "hint": "Encontre o resto da divisão de $53$ pelo período $8$ e avalie $w(t)$ no ramo correspondente do primeiro ciclo.",
            "sol": "Como o período é $8\\text{ ms}$, dividimos $53$ por $8$: $53 = 6 \\cdot 8 + 5$. Assim, $w(53) = w(5)$.\n\nComo $5 \\in (4, 8]$, utilizamos o segundo ramo:\n\n$$w(5) = 12 - 1{,}5 \\cdot 5 = 12 - 7{,}5 = 4{,}5\\text{ V}$$\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nr = 53 % 8\nval = Fraction(3,2)*r if r <= 4 else 12 - Fraction(3,2)*r\nRESULT = str(float(val))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({3.0, float(val), 5.0, 6.0, 7.5}) == 5\n",
            "exp": "4.5",
        },
        # 14 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q30",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "combinatoria", "sub": "grafos e tabuleiros",
            "skill": "Coloração de tabuleiro e contagem máxima de peças sem ataque em grade.",
            "mech": "Restrição de no máximo uma peça por bloco 2x2 em malha 6x6.",
            "given": "Malha quadrada 6x6 de células térmicas com limitação de no máximo 1 sensor por subbloco 2x2.",
            "asked": "Quantidade máxima de sensores que podem ser instalados na malha.",
            "inv": "Alocação espaçada de sensores de calor em matriz 6x6.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "posicionamento máximo de sensores em grade 6x6",
            "title": "Alocação máxima de sensores em matriz 6 por 6",
            "stmt": "Em uma placa quadrada dividida em uma grade $6 \\times 6$ de células idênticas, um engenheiro quer instalar sensores (no máximo $1$ por célula) respeitando a restrição de que **nenhum** subquadrado $2 \\times 2$ da grade contenha mais do que $1$ sensor.\n\nQual é a quantidade máxima de sensores que pode ser instalada nessa placa?",
            "opts": opt("$6$", "$8$", "$12$", "$16$", "$9$"),
            "ans": "E",
            "hint": "Particione a grade $6 \\times 6$ em $9$ subquadrados $2 \\times 2$ disjuntos; cada um comporta no máximo $1$ sensor.",
            "sol": "A grade $6 \\times 6$ pode ser particionada perfeitamente em $3 \\times 3 = 9$ subquadrados $2 \\times 2$ disjuntos. Como cada subquadrado $2 \\times 2$ admite no máximo $1$ sensor, o total não pode ultrapassar $9$.\n\nEsse máximo é atingível colocando sensores exatamente nas células de linha ímpar e coluna ímpar: $(1,1), (1,3), (1,5), (3,1), (3,3), (3,5), (5,1), (5,3), (5,5)$, onde qualquer bloco $2 \\times 2$ da grade contém exatamente $1$ sensor.\n\nAlternativa correta: E.",
            "proof": "pts = [(r, c) for r in (1,3,5) for c in (1,3,5)]\nfor r in range(1, 6):\n    for c in range(1, 6):\n        cnt = sum((rr, cc) in pts for rr in (r, r+1) for cc in (c, c+1))\n        assert cnt <= 1\nRESULT = str(len(pts))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({6, 8, 12, 16, len(pts)}) == 5\n",
            "exp": "9",
        },
        # 15 - DISSERTATIVA
        {
            "ref": "omif:2018:2ª Fase:Ensino Médio Técnico:Q01",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "propriedades dos inteiros",
            "skill": "Fatoração algébrica de equação diofantina simétrica xy - 2x - 2y = 5.",
            "mech": "Técnica de Simon (x - 2)(y - 2) = 9 para enumerar todas as soluções inteiras positivas.",
            "given": "Equação diofantina xy - 2x - 2y = 5 com x e y inteiros positivos.",
            "asked": "(a) Fatorar a equação na forma (x-2)(y-2)=k; (b) Determinar todos os pares (x,y) positivos.",
            "inv": "Dimensionamento discreto de malha retangular de LEDs com borda fixa.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "equação diofantina no dimensionamento de matriz de LEDs",
            "title": "Dimensionamento discreto em matriz de LEDs",
            "stmt": "No projeto de uma matriz retangular com $x$ linhas e $y$ colunas de LEDs ($x, y \\in \\mathbb{Z}_{>0}$), a relação entre o total de LEDs e o circuito de borda impõe a equação $xy - 2x - 2y = 5$.\n\n(a) Adicione uma constante adequada aos dois membros para reescrever a equação na forma fatorada $(x - 2)(y - 2) = k$, indicando o valor de $k$.\n\n(b) Encontre todas as duplas inteiras positivas $(x, y)$ que atendem a essa relação.",
            "opts": [],
            "ans": "",
            "hint": "Somando $4$ aos dois lados de $xy - 2x - 2y = 5$, o lado esquerdo fatora-se exatamente como $(x - 2)(y - 2)$.",
            "sol": "**(a)** Somando $4$ a ambos os membros:\n\n$$xy - 2x - 2y + 4 = 5 + 4 \\implies (x - 2)(y - 2) = 9$$\n\nLogo, $k = 9$.\n\n**(b)** Como $x, y \\ge 1$, temos $x - 2 \\ge -1$ e $y - 2 \\ge -1$. Os pares de divisores de $9$ que respeitam esse limite são apenas os positivos: $(1, 9)$, $(3, 3)$ e $(9, 1)$ (pois $(-1, -9)$ daria $y = -7 < 1$).\n\nSomando $2$ a cada fator, obtemos exatamente $3$ pares ordenados:\n- $(x, y) = (3, 11)$;\n- $(x, y) = (5, 5)$;\n- $(x, y) = (11, 3)$.\n\nConclusão: (a) $(x - 2)(y - 2) = 9$; (b) $(3, 11)$, $(5, 5)$ e $(11, 3)$.",
            "proof": "sols = sorted((x, y) for x in range(1, 30) for y in range(1, 30) if x*y - 2*x - 2*y == 5)\nRESULT = f'k=9:n={len(sols)}:{sols}'\n",
            "exp": "k=9:n=3:[(3, 11), (5, 5), (11, 3)]",
        },
        # 16 - DISSERTATIVA
        {
            "ref": "omif:2018:2ª Fase:Ensino Médio Técnico:Q02",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "medio", "topic": "combinatoria", "sub": "otimização discreta",
            "skill": "Otimização discreta e pesagem binária em balança de dois pratos.",
            "mech": "Representação em base 3 (ou estratégia de divisão em três terços) para identificar objeto mais pesado.",
            "given": "9 rolamentos idênticos em aparência, sendo exatamente 1 mais pesado, e balança de dois pratos.",
            "asked": "(a) Descrever procedimento que identifica o rolamento pesado em apenas 2 pesagens; (b) Explicar por que 1 pesagem nunca basta.",
            "inv": "Controle de massa em lote de rolamentos industriais.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "detecção de rolamento defeituoso em balança de pratos",
            "title": "Detecção de rolamento pesado em duas pesagens",
            "stmt": "Em um controle de qualidade mecânico, há $9$ rolamentos visualmente idênticos: $8$ têm massa padrão exata e $1$ apresenta excesso de massa. Dispõe-se apenas de um comparador mecânico de pratos duplos, sem massas de referência.\n\n(a) Descreva um algoritmo determinístico que garanta identificar o rolamento mais pesado utilizando no máximo $2$ pesagens.\n\n(b) Justifique por que é impossível garantir a identificação em apenas $1$ pesagem.",
            "opts": [],
            "ans": "",
            "hint": "Em cada pesagem, uma balança de dois pratos produz $3$ desfechos possíveis (esquerda desce, direita desce ou equilíbrio), permitindo dividir o lote em $3$ grupos iguais.",
            "sol": "**(a)** Divida os $9$ rolamentos em $3$ grupos de $3$: $G_1, G_2, G_3$.\n\n1. **1ª pesagem:** coloque $G_1$ no prato esquerdo e $G_2$ no prato direito.\n   - Se $G_1$ descer, o pesado está em $G_1$;\n   - Se $G_2$ descer, o pesado está em $G_2$;\n   - Se equilibrarem, o pesado está em $G_3$.\n\n2. **2ª pesagem:** pegue o grupo de $3$ rolamentos selecionado ($A, B, C$) e coloque $A$ no prato esquerdo e $B$ no direito.\n   - Se $A$ descer, é $A$; se $B$ descer, é $B$; se equilibrarem, é $C$.\n\n**(b)** Uma única pesagem tem apenas $3$ resultados possíveis (prato esquerdo mais pesado, prato direito mais pesado ou equilíbrio). Pelo Princípio da Casa dos Pombos, $3$ desfechos não conseguem distinguir univocamente $9$ candidatos possíveis ($3^1 = 3 < 9$), pois pelo menos um desfecho corresponderá a mais de um rolamento.\n\nConclusão: (a) partição em $3$ grupos de $3$ garante $2$ pesagens; (b) $3^1 < 9$ torna $1$ pesagem impossível.",
            "proof": "ok = (3**1 < 9 <= 3**2)\nRESULT = f'min_weighings=2:ok={ok}'\n",
            "exp": "min_weighings=2:ok=True",
        },
        # 17 - DISSERTATIVA
        {
            "ref": "omif:2018:2ª Fase:Ensino Médio Técnico:Q03",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "combinatoria", "sub": "contagem",
            "skill": "Contagem de triângulos formados por vértices de polígono e restrição de lados comuns.",
            "mech": "Combinação C(8,3) para total de triângulos e exclusão dos casos com lados compartilhados.",
            "given": "Octógono regular com 8 vértices para triangulação de sensor.",
            "asked": "(a) Total de triângulos distintos com vértices no octógono; (b) Quantos deles não compartilham nenhum lado com o octógono.",
            "inv": "Conexão de três antenas em torre de base octogonal.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "contagem combinatória de enlaces triangulares em octógono",
            "title": "Triângulos sem lados comuns em base octogonal",
            "stmt": "Oito antenas de recepção estão fixadas exatamente nos vértices de um octógono regular.\n\n(a) Quantos triângulos distintos podem ser formados escolhendo $3$ dessas $8$ antenas como vértices?\n\n(b) Dentre os triângulos contados no item (a), quantos **não** possuem nenhum lado coincidindo com algum dos $8$ lados do octógono? Justifique sua contagem.",
            "opts": [],
            "ans": "",
            "hint": "Para o item (b), desconte do total os triângulos que compartilham exatamente $2$ lados do octógono (vértices consecutivos) e os que compartilham exatamente $1$ lado.",
            "sol": "**(a)** Como não há $3$ vértices colineares em um polígono convexo, qualquer escolha de $3$ vértices forma um triângulo:\n\n$$\\binom{8}{3} = \\frac{8 \\cdot 7 \\cdot 6}{6} = 56\\text{ triângulos}$$\n\n**(b)** Subtraímos os triângulos que compartilham ao menos um lado do octógono:\n\n- **Exatamente 2 lados do octógono:** formados por $3$ vértices consecutivos. Há $8$ escolhas (uma para cada vértice central).\n- **Exatamente 1 lado do octógono:** escolhemos $1$ dos $8$ lados ($2$ vértices adjacentes); o terceiro vértice não pode ser nenhum dos $2$ extremos nem seus $2$ vizinhos imediatos, restando $8 - 4 = 4$ opções por lado. Logo, $8 \\cdot 4 = 32$ triângulos.\n\nAssim, os triângulos sem nenhum lado comum ao octógono são $56 - 8 - 32 = 16$.\n\nConclusão: (a) $56$; (b) $16$.",
            "proof": "from math import comb\nimport itertools\ntotal = comb(8, 3)\nno_edge = 0\nfor tri in itertools.combinations(range(8), 3):\n    edges = {(tri[0], tri[1]), (tri[1], tri[2]), (tri[0], tri[2])}\n    if all((b - a) % 8 not in (1, 7) for a, b in edges):\n        no_edge += 1\nRESULT = f'{total}:{no_edge}'\n",
            "exp": "56:16",
        },
        # 18 - DISSERTATIVA
        {
            "ref": "omif:2018:2ª Fase:Ensino Médio Técnico:Q04",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "geometria", "sub": "retângulos",
            "skill": "Relações métricas e projeção ortogonal sobre diagonal de retângulo.",
            "mech": "Cálculo da diagonal por Pitágoras e da distância do vértice à diagonal via área.",
            "given": "Chapa retangular ABCD de 16 cm por 12 cm com diagonal AC e perpendicular BH.",
            "asked": "(a) Medida da diagonal AC e da distância BH; (b) Medida da projeção AH e razão entre áreas dos triângulos ABH e CBH.",
            "inv": "Traçagem ortogonal em chapa retangular de caldeiraria.",
            "fig": ("omif-b9-18-chapa-diagonal.svg", "Retângulo ABCD de 16 cm por 12 cm com diagonal AC e segmento BH perpendicular a AC.", "Traçagem da diagonal AC e da perpendicular BH na chapa."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "projeção ortogonal sobre diagonal de chapa retangular",
            "title": "Projeção ortogonal sobre diagonal de chapa retangular",
            "stmt": "Em uma chapa metálica retangular $ABCD$ de base $AB = 16\\text{ cm}$ e altura $BC = 12\\text{ cm}$, traça-se a diagonal $AC$ e, saindo do canto $B$, o segmento $BH$ perpendicular a $AC$ (com $H$ sobre $AC$).\n\n(a) Calcule o comprimento da diagonal $AC$ e da perpendicular $BH$, em centímetros.\n\n(b) Obtenha o comprimento do trecho $AH$ e a razão irredutível entre a superfície de $ABH$ e a superfície de $CBH$.",
            "opts": [],
            "ans": "",
            "hint": "No triângulo retângulo $ABC$, use $AC \\cdot BH = AB \\cdot BC$ para obter $BH$ e $AB^2 = AC \\cdot AH$ para obter $AH$.",
            "sol": "**(a)** No triângulo retângulo $ABC$, pelo Teorema de Pitágoras:\n\n$$AC = \\sqrt{16^2 + 12^2} = \\sqrt{256 + 144} = 20\\text{ cm}$$\n\nIgualando a área de $ABC$ de duas maneiras ($\\frac{AB \\cdot BC}{2} = \\frac{AC \\cdot BH}{2}$):\n\n$$BH = \\frac{16 \\cdot 12}{20} = 9{,}6\\text{ cm}$$\n\n**(b)** Pela relação métrica $AB^2 = AC \\cdot AH$, temos:\n\n$$AH = \\frac{16^2}{20} = \\frac{256}{20} = 12{,}8\\text{ cm}$$\n\nLogo $HC = 20 - 12{,}8 = 7{,}2\\text{ cm}$. Como os triângulos $ABH$ e $CBH$ compartilham a mesma altura $BH$, a razão entre suas áreas é a razão entre suas bases:\n\n$$\\frac{\\text{Área}(ABH)}{\\text{Área}(CBH)} = \\frac{AH}{HC} = \\frac{12{,}8}{7{,}2} = \\frac{16}{9}$$\n\nConclusão: (a) $AC = 20\\text{ cm}$ e $BH = 9{,}6\\text{ cm}$; (b) $AH = 12{,}8\\text{ cm}$ e razão $\\frac{16}{9}$.",
            "proof": "from fractions import Fraction\nac = 20\nbh = Fraction(16*12, ac)\nah = Fraction(16**2, ac)\nhc = ac - ah\nratio = ah / hc\nRESULT = f'{ac}:{float(bh)}:{float(ah)}:{ratio}'\n",
            "exp": "20:9.6:12.8:16/9",
        },
        # 19 - DISSERTATIVA
        {
            "ref": "omif:2018:2ª Fase:Ensino Médio Técnico:Q05",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "geometria", "sub": "geometria espacial",
            "skill": "Modelagem polinomial de volume de caixa obtida por recorte de cantos quadrados.",
            "mech": "Função cúbica V(x) = x(24 - 2x)(18 - 2x) avaliada em cortes inteiros.",
            "given": "Chapa retangular de 24 cm por 18 cm com recortes quadrados de lado x nos quatro cantos.",
            "asked": "(a) Expressão do volume V(x) e domínio válido; (b) Comparação dos volumes para x = 3 cm e x = 4 cm.",
            "inv": "Dobradura de bandeja metálica de eletrônica a partir de chapa plana.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "modelagem de volume de caixa dobrada em chapa plana",
            "title": "Volume de caixa dobrada a partir de chapa retangular",
            "stmt": "Para montar uma caixa aberta de proteção para circuito impresso, retira-se um recorte quadrangular de aresta $x$ (em centímetros) nas quatro extremidades de uma placa de alumínio medindo $24\\text{ cm} \\times 18\\text{ cm}$, dobrando em seguida as quatro abas laterais a $90^\\circ$.\n\n(a) Escreva a expressão do volume $V(x)$ da caixa montada e determine o intervalo de valores reais possíveis para $x$.\n\n(b) Calcule $V(3)$ e $V(4)$ (em $\\text{cm}^3$) e indique qual dos dois cortes fornece maior capacidade interna.",
            "opts": [],
            "ans": "",
            "hint": "Após remover quadrados de lado $x$ nos cantos, as dimensões da base passam a ser $24 - 2x$ e $18 - 2x$, e a altura da caixa será $x$.",
            "sol": "**(a)** A caixa resultante é um paralelepípedo reto de dimensões $(24 - 2x)$, $(18 - 2x)$ e altura $x$. Logo:\n\n$$V(x) = x(24 - 2x)(18 - 2x)$$\n\nPara que todas as dimensões sejam estritamente positivas, precisamos de $x > 0$ e $18 - 2x > 0 \\implies 0 < x < 9$.\n\n**(b)** Avaliando para $x = 3$ e $x = 4$:\n- $V(3) = 3 \\cdot (24 - 6) \\cdot (18 - 6) = 3 \\cdot 18 \\cdot 12 = 648\\text{ cm}^3$;\n- $V(4) = 4 \\cdot (24 - 8) \\cdot (18 - 8) = 4 \\cdot 16 \\cdot 10 = 640\\text{ cm}^3$.\n\nLogo, o corte de $x = 3\\text{ cm}$ produz maior volume ($648\\text{ cm}^3 > 640\\text{ cm}^3$).\n\nConclusão: (a) $V(x) = x(24 - 2x)(18 - 2x)$ com $0 < x < 9$; (b) $V(3) = 648\\text{ cm}^3$ supera $V(4) = 640\\text{ cm}^3$.",
            "proof": "v = lambda x: x * (24 - 2*x) * (18 - 2*x)\nv3, v4 = v(3), v4 if False else v(4)\nRESULT = f'{v3}:{v4}:{v3 > v4}'\n",
            "exp": "648:640:True",
        },
        # 20 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q01",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "facil", "topic": "probabilidade-estatistica", "sub": "eventos-independentes",
            "skill": "Probabilidade em eventos binários independentes repetidos.",
            "mech": "Regra do produto para 3 testes consecutivos bem-sucedidos.",
            "given": "Taxa de aprovação individual de 0,9 em teste de estanqueidade para 3 peças independentes.",
            "asked": "Probabilidade percentual de todas as 3 peças serem aprovadas.",
            "inv": "Teste de estanqueidade em lote de válvulas hidráulicas.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "teste independente de estanqueidade em válvulas",
            "title": "Aprovação conjunta em teste de estanqueidade",
            "stmt": "Em uma linha de inspeção hidráulica, cada válvula passa de forma independente por um teste de estanqueidade com taxa de aprovação de $90\\%$.\n\nSelecionando $3$ válvulas independentes, qual é a probabilidade de todas as $3$ serem aprovadas?",
            "opts": opt("$70{,}0\\%$", "$72{,}0\\%$", "$72{,}9\\%$", "$81{,}0\\%$", "$90{,}0\\%$"),
            "ans": "C",
            "hint": "Como os testes são independentes, multiplique $0{,}9 \\cdot 0{,}9 \\cdot 0{,}9$.",
            "sol": "Pela independência dos eventos:\n\n$$P = (0{,}9)^3 = 0{,}729 = 72{,}9\\%$$\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\np = Fraction(9, 10) ** 3 * 100\nRESULT = f'{float(p):.1f}%'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({'70.0%', '72.0%', RESULT, '81.0%', '90.0%'}) == 5\n",
            "exp": "72.9%",
        },
        # 21 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q02",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "facil", "topic": "geometria", "sub": "trigonometria",
            "skill": "Semelhança de triângulos por projeção solar simultânea.",
            "mech": "Igualdade da razão altura/sombra no mesmo instante.",
            "given": "Haste padrão de 1,5 m projetando sombra de 0,9 m e poste projetando sombra de 5,4 m.",
            "asked": "Altura real do poste de iluminação.",
            "inv": "Medição indireta de altura de poste solar no pátio técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "medição indireta de poste por semelhança de sombras",
            "title": "Altura de poste por medição de sombras simultâneas",
            "stmt": "No mesmo instante em um pátio plano, uma haste vertical de calibração de $1{,}5\\text{ m}$ projeta uma sombra de $0{,}9\\text{ m}$, enquanto um poste vertical de iluminação projeta uma sombra de $5{,}4\\text{ m}$.\n\nQual é a altura do poste de iluminação, em metros?",
            "opts": opt("$6{,}0$", "$7{,}2$", "$7{,}5$", "$8{,}4$", "$9{,}0$"),
            "ans": "E",
            "hint": "Use a proporção direta entre alturas e sombras: $\\frac{H}{5{,}4} = \\frac{1{,}5}{0{,}9}$.",
            "sol": "Por semelhança de triângulos retângulos:\n\n$$\\frac{H}{5{,}4} = \\frac{1{,}5}{0{,}9} \\implies H = 1{,}5 \\cdot \\frac{5{,}4}{0{,}9} = 1{,}5 \\cdot 6 = 9{,}0\\text{ m}$$\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nH = Fraction(15, 10) * Fraction(54, 9)\nRESULT = str(float(H))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({6.0, 7.2, 7.5, 8.4, float(H)}) == 5\n",
            "exp": "9.0",
        },
        # 22 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q03",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "facil", "topic": "combinatoria", "sub": "princípio fundamental da contagem",
            "skill": "Contagem de códigos alfanuméricos com dígitos distintos.",
            "mech": "Arranjo simples de 3 dígitos escolhidos de 6 algarismos.",
            "given": "PIN de 3 dígitos distintos escolhido dentre {1, 2, 3, 5, 7, 9}.",
            "asked": "Total de códigos PIN distintos possíveis.",
            "inv": "Cadastro de senhas numéricas em cadeado eletrônico de armário.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "criação de códigos PIN em armário eletrônico",
            "title": "Códigos PIN sem repetição em armário eletrônico",
            "stmt": "O teclado de um armário eletrônico aceita apenas os $6$ dígitos $\\{1, 2, 3, 5, 7, 9\\}$. Um técnico configura um código PIN de $3$ dígitos todos distintos entre si.\n\nQuantos códigos PIN diferentes podem ser cadastrados?",
            "opts": opt("$120$", "$90$", "$150$", "$180$", "$216$"),
            "ans": "A",
            "hint": "Há $6$ escolhas para o $1^\\circ$ dígito, $5$ para o $2^\\circ$ e $4$ para o $3^\\circ$.",
            "sol": "Pelo Princípio Fundamental da Contagem sem repetição:\n\n$$6 \\cdot 5 \\cdot 4 = 120\\text{ códigos distintos}$$\n\nAlternativa correta: A.",
            "proof": "res = 6 * 5 * 4\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 90, 150, 180, 216}) == 5\n",
            "exp": "120",
        },
        # 23 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q04",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "facil", "topic": "geometria", "sub": "volumes",
            "skill": "Conservação de volume na fundição de esferas metálicas em cilindro.",
            "mech": "Equação 4/3 * pi * r^3 * N = pi * R^2 * H.",
            "given": "Esferas de aço de raio 3 cm fundidas em cilindro de raio 6 cm e altura 9 cm.",
            "asked": "Quantidade exata de esferas necessárias para preencher o molde cilíndrico.",
            "inv": "Fundição de esferas de aço em molde cilíndrico de metalurgia.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "fundição de esferas metálicas em molde cilíndrico",
            "title": "Fundição de esferas de aço em molde cilíndrico",
            "stmt": "Em uma oficina de metalurgia, esferas maciças de alumínio de raio $r = 3\\text{ cm}$ são derretidas sem perda de volume para preencher completamente um molde tubular vertical cujo raio interno mede $6\\text{ cm}$ e cuja altura interna mede $9\\text{ cm}$.\n\nQuantas esferas são necessárias para encher exatamente o molde?",
            "opts": opt("$6$", "$7$", "$8$", "$9$", "$12$"),
            "ans": "D",
            "hint": "Divida o volume do cilindro ($\\pi R^2 H$) pelo volume de uma esfera ($\\frac{4}{3}\\pi r^3$).",
            "sol": "O volume do molde cilíndrico é $V_{\\text{cil}} = \\pi \\cdot 6^2 \\cdot 9 = 324\\pi\\text{ cm}^3$.\n\nCada esfera possui volume $V_{\\text{esf}} = \\frac{4}{3}\\pi \\cdot 3^3 = 36\\pi\\text{ cm}^3$.\n\nLogo, a quantidade de esferas necessária é:\n\n$$N = \\frac{324\\pi}{36\\pi} = 9\\text{ esferas}$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nv_cil = 6**2 * 9\nv_esf = Fraction(4, 3) * 3**3\nn = int(v_cil / v_esf)\nRESULT = str(n)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({6, 7, 8, n, 12}) == 5\n",
            "exp": "9",
        },
        # 24 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q05",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "medio", "topic": "geometria", "sub": "trigonometria",
            "skill": "Aplicação da Lei dos Cossenos em triângulo com ângulo de 60°.",
            "mech": "Cálculo do terceiro lado a^2 = b^2 + c^2 - 2bc cos(60°).",
            "given": "Duas hastes de 7 m e 8 m articuladas sob abertura de 60°.",
            "asked": "Distância reta entre as extremidades livres das hastes.",
            "inv": "Abertura angular de braços articulados em guindaste técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "distância entre extremidades de braços articulados",
            "title": "Afastamento entre extremidades de hastes articuladas",
            "stmt": "Duas hastes rígidas de um equipamento topográfico, medindo $7\\text{ m}$ e $8\\text{ m}$, partem de uma mesma articulação formando entre si um ângulo de $60^\\circ$.\n\nQual é a distância reta entre as extremidades livres dessas duas hastes, em metros?",
            "opts": opt("$\\sqrt{53}$", "$\\sqrt{57}$", "$\\sqrt{61}$", "$8$", "$\\sqrt{73}$"),
            "ans": "B",
            "hint": "Aplique a Lei dos Cossenos: $d^2 = 7^2 + 8^2 - 2 \\cdot 7 \\cdot 8 \\cdot \\cos 60^\\circ$, lembrando que $\\cos 60^\\circ = \\frac{1}{2}$.",
            "sol": "Pela Lei dos Cossenos:\n\n$$d^2 = 7^2 + 8^2 - 2 \\cdot 7 \\cdot 8 \\cdot \\frac{1}{2} = 49 + 64 - 56 = 57$$\n\nPortanto, $d = \\sqrt{57}\\text{ m}$.\n\nAlternativa correta: B.",
            "proof": "import sympy as sp\nd2 = 7**2 + 8**2 - 2 * 7 * 8 * sp.Rational(1, 2)\nd = sp.sqrt(d2)\nRESULT = str(d)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({sp.sqrt(53), d, sp.sqrt(61), sp.Integer(8), sp.sqrt(73)}) == 5\n",
            "exp": "sqrt(57)",
        },
        # 25 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:Simulado:Ensino Médio Técnico:Q06",
            "phase": "Simulado", "type": "multipla_escolha", "diff": "medio", "topic": "algebra", "sub": "polinomios",
            "skill": "Teorema do Resto para polinômio cúbico dividido por fator linear.",
            "mech": "Avaliação direta de P(2) para obter o resto da divisão por (x - 2).",
            "given": "Polinômio P(x) = 2x^3 - 5x^2 + 4x - 7.",
            "asked": "Resto exato da divisão de P(x) por (x - 2).",
            "inv": "Verificação de polinômio gerador em rotina de código corretor.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "avaliação de resto polinomial em rotina de código",
            "title": "Resto polinomial em rotina de código corretor",
            "stmt": "Em uma rotina de código corretor, utiliza-se o polinômio cúbico $P(x) = 2x^3 - 5x^2 + 4x - 7$.\n\nAo efetuar a divisão polinomial de $P(x)$ pelo binômio $(x - 2)$, que constante numérica aparece como resto?",
            "opts": opt("$-7$", "$-5$", "$-3$", "$1$", "$5$"),
            "ans": "C",
            "hint": "Pelo Teorema do Resto, o resto da divisão de $P(x)$ por $x - 2$ é simplesmente $P(2)$.",
            "sol": "Aplicando o Teorema do Resto, avaliamos $P(2)$:\n\n$$P(2) = 2(2^3) - 5(2^2) + 4(2) - 7 = 16 - 20 + 8 - 7 = -3$$\n\nAlternativa correta: C.",
            "proof": "p2 = 2*(2**3) - 5*(2**2) + 4*2 - 7\nRESULT = str(p2)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({-7, -5, p2, 1, 5}) == 5\n",
            "exp": "-3",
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
                "targetType": spc["type"],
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
                    "type": spc["type"],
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
