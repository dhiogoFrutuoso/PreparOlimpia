"""Gerador autoral do lote omif_b7 (25 questões — OMIF Ensino Médio Técnico)."""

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

BATCH_ID = "omif_b7"
T = THEMES["omif_tecnico"]


def svg_trilho_proporcao() -> str:
    s = EditorialSvg(420, 210, "Trilho horizontal AE de 96 cm dividido em quatro trechos proporcionais a 2, 3, 4 e 7.", bg=T["bg"])
    x0, x1, y = 36.0, 384.0, 110.0
    total = 16.0
    segs = [2, 3, 4, 7]
    labels = ["A", "B", "C", "D", "E"]
    colors = [T["blueprint_soft"], T["cyan_soft"], T["circuit_soft"], T["amber_soft"]]
    cur = x0
    pts = [x0]
    for seg, col in zip(segs, colors):
        w = (x1 - x0) * (seg / total)
        s.rect(cur, y - 16, w, 32, fill=col, stroke=T["ink"], stroke_width=2.0)
        s.text(cur + w / 2, y + 5, f"{seg}k", size=12, weight=700, fill=T["ink"])
        cur += w
        pts.append(cur)
    for px, lbl in zip(pts, labels):
        s.vertex(px, y - 16)
        s.text(px, y - 28, lbl, size=13, weight=700, fill=T["ink"])
    s.line(x0, y + 42, x1, y + 42, stroke=T["steel"], stroke_width=1.8)
    s.line(x0, y + 36, x0, y + 48, stroke=T["steel"], stroke_width=1.8)
    s.line(x1, y + 36, x1, y + 48, stroke=T["steel"], stroke_width=1.8)
    s.text((x0 + x1) / 2, y + 62, "Comprimento total AE = 96 cm", size=12, weight=700, fill=T["muted"])
    return s.render()


def svg_coroa_circular() -> str:
    s = EditorialSvg(380, 240, "Anel metálico concêntrico com raio externo 10 cm e raio interno 6 cm, destacando a faixa metálica.", bg=T["bg"])
    cx, cy = 148, 120
    R, r = 82, 49
    s.circle(cx, cy, R, fill=T["cyan_soft"], stroke=T["ink"], stroke_width=2.3)
    s.circle(cx, cy, r, fill=T["bg"], stroke=T["ink"], stroke_width=2.1)
    s.line(cx, cy, cx + R * math.cos(math.radians(-30)), cy + R * math.sin(math.radians(-30)), stroke=T["blueprint"], stroke_width=2.0)
    s.line(cx, cy, cx + r, cy, stroke=T["amber"], stroke_width=2.0)
    s.vertex(cx, cy)
    s.text(cx + 42, cy - 30, "10 cm", size=12, weight=700, fill=T["blueprint"], anchor="start")
    s.text(cx + 25, cy + 16, "6 cm", size=12, weight=700, fill=T["amber"])
    s.rect(254, 68, 112, 104, fill=T["surface"], stroke=T["border"], stroke_width=1.3, rx=8)
    s.text(310, 92, "Arruela CNC", size=13, weight=700, fill=T["ink"])
    s.text(310, 118, "R = 10 cm", size=12, weight=600, fill=T["blueprint"])
    s.text(310, 140, "r = 6 cm", size=12, weight=600, fill=T["amber"])
    s.text(310, 160, "Concêntricos", size=11, weight=600, fill=T["muted"])
    return s.render()


def svg_rampa_escada() -> str:
    s = EditorialSvg(400, 230, "Rampa retilínea de 18 m inclinada a 30 graus em relação ao piso horizontal.", bg=T["bg"])
    A = (60.0, 185.0)
    B = (330.0, 185.0)
    C = (330.0, 62.0)
    s.polygon([A, B, C], fill=T["blueprint_soft"], fill_opacity=0.45, stroke=T["ink"], stroke_width=2.4)
    s.rect(B[0] - 12, B[1] - 12, 12, 12, fill="none", stroke=T["ink"], stroke_width=1.5)
    for pt_v, lbl, dx, dy in [(A, "P", -14, 6), (B, "Q", 14, 6), (C, "R", 14, -4)]:
        s.vertex(pt_v[0], pt_v[1])
        s.text(pt_v[0] + dx, pt_v[1] + dy, lbl, size=13, weight=700, fill=T["ink"])
    s.text(114, 174, "30°", size=12, weight=700, fill=T["blueprint"])
    s.text(182, 108, "18 m", size=13, weight=700, fill=T["amber"])
    s.text(356, 126, "h", size=14, weight=700, fill=T["ink"])
    s.text(195, 208, "Base horizontal PQ", size=12, weight=700, fill=T["muted"])
    return s.render()


def svg_setor_corda() -> str:
    s = EditorialSvg(380, 240, "Setor circular de raio 12 cm e ângulo central de 90 graus com corda AB delimitando um segmento circular sombreado.", bg=T["bg"])
    cx, cy, R = 100.0, 190.0, 132.0
    A = (cx + R, cy)
    B = (cx, cy - R)
    # Setor 90 graus
    s.path(f"M {cx:g} {cy:g} L {A[0]:g} {A[1]:g} A {R:g} {R:g} 0 0 0 {B[0]:g} {B[1]:g} Z", fill=T["amber_soft"], stroke=T["ink"], stroke_width=2.3)
    s.polygon([(cx, cy), A, B], fill=T["surface"], stroke=T["ink"], stroke_width=2.0)
    s.rect(cx, cy - 12, 12, 12, fill="none", stroke=T["ink"], stroke_width=1.4)
    for pt_v, lbl, dx, dy in [((cx, cy), "O", -14, 14), (A, "A", 14, 6), (B, "B", -14, -4)]:
        s.vertex(pt_v[0], pt_v[1])
        s.text(pt_v[0] + dx, pt_v[1] + dy, lbl, size=13, weight=700, fill=T["ink"])
    s.text(cx + R / 2, cy + 20, "12 cm", size=12, weight=700, fill=T["muted"])
    s.text(cx - 28, cy - R / 2 + 4, "12 cm", size=12, weight=700, fill=T["muted"])
    s.text(286, 110, "Região destacada:", size=12, weight=700, fill=T["ink"])
    s.text(286, 130, "segmento circular", size=12, weight=600, fill=T["amber"])
    return s.render()


FIGURES = {
    "omif-b7-01-trilho-proporcao.svg": svg_trilho_proporcao,
    "omif-b7-14-coroa-arruela.svg": svg_coroa_circular,
    "omif-b7-19-rampa-inclinacao.svg": svg_rampa_escada,
    "omif-b7-22-segmento-circular.svg": svg_setor_corda,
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
        # 01 - Key C
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q02",
            "phase": "1ª Fase", "diff": "facil", "topic": "geometria", "sub": "proporcao",
            "skill": "Divisão de segmento linear em partes diretamente proporcionais.",
            "mech": "Determinação da constante de proporcionalidade a partir da soma dos pesos.",
            "given": "Comprimento total de um trilho e razão 2:3:4:7 entre quatro trechos consecutivos.",
            "asked": "Diferença de extensão entre o maior e o menor trecho.",
            "inv": "Furação de guias lineares em bancada de mecânica de precisão.",
            "fig": ("omif-b7-01-trilho-proporcao.svg", "Trilho AE de 96 cm dividido em quatro trechos proporcionais a 2, 3, 4 e 7.", "Divisão proporcional do trilho linear AE."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "marcação proporcional em trilho linear de usinagem",
            "title": "Divisão proporcional em trilho de usinagem",
            "stmt": "Em uma bancada de precisão, um trilho retilíneo $AE$ de $96\\text{ cm}$ recebe marcos intermediários $B$, $C$ e $D$, dispostos sequencialmente, tais que as extensões $AB$, $BC$, $CD$ e $DE$ guardam proporção direta com $2$, $3$, $4$ e $7$, respectivamente.\n\nQuantos centímetros o trecho $DE$ excede o trecho $AB$?",
            "opts": opt("$24\\text{ cm}$", "$27\\text{ cm}$", "$30\\text{ cm}$", "$36\\text{ cm}$", "$42\\text{ cm}$"),
            "ans": "C",
            "hint": "Escreva os trechos como $2k$, $3k$, $4k$ e $7k$, ache $k$ pela soma total $96\\text{ cm}$ e calcule $7k - 2k$.",
            "sol": "Sejam $AB = 2k$, $BC = 3k$, $CD = 4k$ e $DE = 7k$. A soma total satisfaz:\n\n$$(2 + 3 + 4 + 7)k = 16k = 96 \\implies k = 6\\text{ cm}$$\n\nLogo, $DE - AB = 7k - 2k = 5k = 5 \\cdot 6 = 30\\text{ cm}$.\n\nAlternativa correta: C.",
            "proof": "k = 96 // (2 + 3 + 4 + 7)\nres = (7 - 2) * k\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({24, 27, res, 36, 42}) == 5\n",
            "exp": "30",
        },
        # 02 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q03",
            "phase": "1ª Fase", "diff": "facil", "topic": "logica", "sub": "dedução lógica",
            "skill": "Dedução de ordenação total a partir de restrições relacionais.",
            "mech": "Eliminação sequencial de posições possíveis em fila de quatro processos.",
            "given": "Quatro tarefas técnicas com precedências e restrições de extremidade.",
            "asked": "Identificação da tarefa executada em segundo lugar.",
            "inv": "Escalonamento de rotinas em servidor de laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "escalonamento sequencial de rotinas em servidor",
            "title": "Ordem de execução de rotinas em servidor técnico",
            "stmt": "Quatro scripts de diagnóstico — `Alpha`, `Beta`, `Gama` e `Delta` — rodam em fila única, um após o outro, sem simultaneidade. O agendamento obedece às normas:\n\n- `Gama` roda imediatamente após `Alpha`;\n- `Delta` não ocupa nem a primeira nem a última posição;\n- `Beta` inicia depois de `Delta`.\n\nQual script executa exatamente na $2^{\\text{a}}$ posição da fila?",
            "opts": opt("`Gama`", "`Alpha`", "`Delta`", "`Beta`", "Não é possível determinar"),
            "ans": "A",
            "hint": "Como `Alpha` e `Gama` formam um bloco consecutivo e `Delta` precisa vir antes de `Beta` sem estar nas pontas, teste as duas posições possíveis para `Delta`.",
            "sol": "Como `Delta` não é $1^\\circ$ nem $4^\\circ$, só pode ocupar a $2^{\\text{a}}$ ou a $3^{\\text{a}}$ posição:\n\n- Se `Delta` fosse o $2^\\circ$, o bloco consecutivo (`Alpha`, `Gama`) teria de ocupar as posições $3$ e $4$, forçando `Beta` na $1^{\\text{a}}$ posição — contradizendo que `Beta` vem após `Delta`.\n- Logo, `Delta` ocupa a $3^{\\text{a}}$ posição, `Beta` fica na $4^{\\text{a}}$ (após `Delta`), e o bloco (`Alpha`, `Gama`) ocupa as posições $1$ e $2$.\n\nA ordem única é (`Alpha`, `Gama`, `Delta`, `Beta`), logo o $2^\\circ$ script é `Gama`.\n\nAlternativa correta: A.",
            "proof": "import itertools\nvalid = []\nfor p in itertools.permutations(['Alpha', 'Beta', 'Gama', 'Delta']):\n    if p.index('Gama') == p.index('Alpha') + 1 and p[0] != 'Delta' and p[3] != 'Delta' and p.index('Beta') > p.index('Delta'):\n        valid.append(p)\nassert len(valid) == 1\nRESULT = valid[0][1]\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, 'Alpha', 'Delta', 'Beta', 'Indeterminado'}) == 5\n",
            "exp": "Gama",
        },
        # 03 - Key E
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q04",
            "phase": "1ª Fase", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "sistema decimal e algarismos",
            "skill": "Modelagem algébrica de inserção de algarismo em escrita posicional.",
            "mech": "Equacionamento do deslocamento decimal ao anexar dígito à direita.",
            "given": "Acréscimo exato ocorrido ao anexar o dígito 7 à direita de um número inteiro.",
            "asked": "Soma dos dígitos do número original.",
            "inv": "Erro de digitação em código de lote de almoxarifado.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "correção de dígito extra em registro de estoque",
            "title": "Dígito extra em código numérico de estoque",
            "stmt": "Ao lançar um código inteiro positivo $N$ no sistema de almoxarifado, um estagiário digitou acidentalmente o algarismo $7$ logo à direita de $N$, aumentando o valor registrado em exatamente $412$ unidades.\n\nQuanto resulta adicionar todos os dígitos que compõem o registro inicial $N$?",
            "opts": opt("$5$", "$6$", "$7$", "$8$", "$9$"),
            "ans": "E",
            "hint": "Anexar o dígito $7$ à direita de $N$ produz o número $10N + 7$; iguale $10N + 7$ a $N + 412$.",
            "sol": "Ao colocar o algarismo $7$ à direita de $N$, o valor registrado passa a ser $10N + 7$. Pelo enunciado:\n\n$$10N + 7 = N + 412 \\implies 9N = 405 \\implies N = 45$$\n\nA soma dos algarismos de $45$ é $4 + 5 = 9$.\n\nAlternativa correta: E.",
            "proof": "N = (412 - 7) // 9\nassert 10*N + 7 == N + 412\nres = sum(int(d) for d in str(N))\nRESULT = str(res)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({5, 6, 7, 8, res}) == 5\n",
            "exp": "9",
        },
        # 04 - Key B
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q05",
            "phase": "1ª Fase", "diff": "facil", "topic": "algebra", "sub": "relacoes-de-girard",
            "skill": "Relações de Girard aplicadas à soma dos quadrados das raízes de quadrática.",
            "mech": "Identidade r_1^2 + r_2^2 = (r_1 + r_2)^2 - 2 r_1 r_2.",
            "given": "Polinômio quadrático mônico com raízes reais distintas.",
            "asked": "Valor numérico da soma dos quadrados das raízes.",
            "inv": "Polos característicos de circuito RLC amortecido.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "análise de raízes características em circuito RLC",
            "title": "Soma dos quadrados das raízes em equação característica",
            "stmt": "Na modelagem de um circuito amortecido, duas constantes reais distintas $r_1$ e $r_2$ satisfazem a igualdade quadrática $t^2 - 9t + 14 = 0$.\n\nSem resolver explicitamente a equação, determine quanto vale $r_1^2 + r_2^2$.",
            "opts": opt("$49$", "$53$", "$67$", "$81$", "$95$"),
            "ans": "B",
            "hint": "Use as relações de Girard para obter $r_1 + r_2$ e $r_1 r_2$, e depois aplique $r_1^2 + r_2^2 = (r_1 + r_2)^2 - 2r_1r_2$.",
            "sol": "Pelas relações de Girard na equação $t^2 - 9t + 14 = 0$, temos $r_1 + r_2 = 9$ e $r_1 r_2 = 14$.\n\nLogo:\n\n$$r_1^2 + r_2^2 = (r_1 + r_2)^2 - 2r_1 r_2 = 9^2 - 2 \\cdot 14 = 81 - 28 = 53$$\n\nAlternativa correta: B.",
            "proof": "s, p = 9, 14\nres = s**2 - 2*p\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({49, res, 67, 81, 95}) == 5\n",
            "exp": "53",
        },
        # 05 - Key D
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q06",
            "phase": "1ª Fase", "diff": "facil", "topic": "geometria", "sub": "geometria analitica",
            "skill": "Distância euclidiana entre pontos no plano cartesiano.",
            "mech": "Aplicação da fórmula da distância entre duas coordenadas de sensores.",
            "given": "Coordenadas cartesianas de dois módulos em planta de laboratório (em metros).",
            "asked": "Comprimento mínimo de cabo reto entre os dois pontos.",
            "inv": "Interligação direta de sensores em planta baixa cartesiana.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cabeamento direto entre sensores em planta cartesiana",
            "title": "Distância retilínea entre sensores em planta baixa",
            "stmt": "Na planta cartesiana de um galpão técnico (com eixos graduados em metros), um gateway de rede encontra-se em $G = (-3, 4)$ e um sensor de pressão está fixado em $S = (9, -1)$.\n\nQual é o menor comprimento de cabo reto necessário para ligar diretamente $G$ a $S$, em metros?",
            "opts": opt("$10$", "$11$", "$12$", "$13$", "$17$"),
            "ans": "D",
            "hint": "Calcule as variações $\\Delta x = 9 - (-3)$ e $\\Delta y = -1 - 4$ e aplique $d = \\sqrt{(\\Delta x)^2 + (\\Delta y)^2}$.",
            "sol": "Calculando as diferenças entre as coordenadas:\n\n$$\\Delta x = 9 - (-3) = 12\\text{ m} \\quad \\text{e} \\quad \\Delta y = -1 - 4 = -5\\text{ m}$$\n\nA distância euclidiana entre $G$ e $S$ é:\n\n$$d = \\sqrt{12^2 + (-5)^2} = \\sqrt{144 + 25} = \\sqrt{169} = 13\\text{ m}$$\n\nAlternativa correta: D.",
            "proof": "import math\nd = math.isqrt((9 - (-3))**2 + (-1 - 4)**2)\nRESULT = str(d)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({10, 11, 12, d, 17}) == 5\n",
            "exp": "13",
        },
        # 06 - Key E
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q07",
            "phase": "1ª Fase", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "aritmética modular",
            "skill": "Aritmética modular para determinação do último algarismo de potência.",
            "mech": "Ciclo periódico de comprimento 4 nas potências de 7 módulo 10.",
            "given": "Potência de base terminada em 7 com expoente grande.",
            "asked": "Algarismo das unidades do resultado expandido.",
            "inv": "Cálculo de dígito de verificação em algoritmo de hash modular.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "dígito verificador por exponenciação modular",
            "title": "Resto decimal em rotina de exponenciação modular",
            "stmt": "Uma rotina de verificação criptográfica calcula o resto da divisão de $17^{2027}$ por $10$ para gerar um dígito de controle rápido.\n\nQual inteiro de $0$ a $9$ essa rotina devolve?",
            "opts": opt("$1$", "$7$", "$9$", "$5$", "$3$"),
            "ans": "E",
            "hint": "Observe os restos módulo $10$ de $7^1, 7^2, 7^3, 7^4, 7^5$ e divida o expoente $2027$ por $4$.",
            "sol": "O algarismo das unidades de $17^n$ depende apenas de $7^n \\pmod{10}$:\n\n- $7^1 \\equiv 7$\n- $7^2 = 49 \\equiv 9$\n- $7^3 \\equiv 9 \\cdot 7 = 63 \\equiv 3$\n- $7^4 \\equiv 3 \\cdot 7 = 21 \\equiv 1$\n\nO ciclo tem período $4$: $(7, 9, 3, 1)$. Como $2027 = 4 \\cdot 506 + 3$, o resto na divisão por $4$ é $3$, correspondendo ao $3^\\circ$ elemento do ciclo, que é $3$.\n\nAlternativa correta: E.",
            "proof": "res = pow(17, 2027, 10)\nRESULT = str(res)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({1, 7, 9, 5, res}) == 5\n",
            "exp": "3",
        },
        # 07 - Key C
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q08",
            "phase": "1ª Fase", "diff": "facil", "topic": "algebra", "sub": "logaritmos",
            "skill": "Aplicação de propriedades operatórias de logaritmos decimais.",
            "mech": "Decomposição de argumento em produto e potência para uso de log 2 e log 3.",
            "given": "Aproximações de log_10(2) e log_10(3) em escala de decibéis.",
            "asked": "Valor aproximado de log_10(72).",
            "inv": "Cálculo de ganho acústico em decibéis de amplificador.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "medição de ganho em decibéis de amplificador",
            "title": "Ganho logarítmico em bancada de acústica",
            "stmt": "Em um ensaio de acústica, o ganho de um sinal exige o cálculo de $\\log_{10}(72)$. Adotando as aproximações $\\log_{10}(2) \\approx 0{,}30$ e $\\log_{10}(3) \\approx 0{,}48$, qual é o valor aproximado obtido para $\\log_{10}(72)$?",
            "opts": opt("$1{,}56$", "$1{,}74$", "$1{,}86$", "$1{,}92$", "$2{,}04$"),
            "ans": "C",
            "hint": "Fatore $72 = 2^3 \\cdot 3^2$ e aplique as propriedades $\\log(a \\cdot b) = \\log a + \\log b$ e $\\log(a^k) = k \\log a$.",
            "sol": "Fatorando em primos, temos $72 = 8 \\cdot 9 = 2^3 \\cdot 3^2$. Usando as propriedades dos logaritmos:\n\n$$\\log_{10}(72) = 3\\log_{10}(2) + 2\\log_{10}(3) \\approx 3(0{,}30) + 2(0{,}48) = 0{,}90 + 0{,}96 = 1{,}86$$\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\nval = 3 * Fraction(30, 100) + 2 * Fraction(48, 100)\nRESULT = str(float(val))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({1.56, 1.74, float(val), 1.92, 2.04}) == 5\n",
            "exp": "1.86",
        },
        # 08 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q09",
            "phase": "1ª Fase", "diff": "facil", "topic": "geometria", "sub": "semelhanca",
            "skill": "Razão cúbica de volumes entre sólidos geométricos semelhantes.",
            "mech": "Elevação ao cubo da razão linear entre maquete e protótipo.",
            "given": "Razão linear de escala 1:3 e volume de resina da maquete.",
            "asked": "Volume de material necessário para o protótipo em escala real.",
            "inv": "Prototipagem rápida em impressora 3D com ampliação de escala.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "escala volumétrica de protótipo em impressão 3D",
            "title": "Ampliação volumétrica de peça impressa em 3D",
            "stmt": "Uma equipe de design industrial imprimiu uma miniatura maciça de uma válvula usando $40\\text{ cm}^3$ de resina. Em seguida, fabricou o protótipo funcional, geometricamente semelhante à miniatura, multiplicando todas as suas dimensões lineares por $3$.\n\nQual é o volume de material do protótipo funcional, em $\\text{cm}^3$?",
            "opts": opt("$1\\,080$", "$720$", "$540$", "$360$", "$120$"),
            "ans": "A",
            "hint": "Quando todas as dimensões lineares são multiplicadas por um fator $k$, o volume fica multiplicado por $k^3$.",
            "sol": "Em sólidos semelhantes com razão de semelhança linear $k = 3$, a razão entre os volumes é $k^3 = 3^3 = 27$.\n\nPortanto, o volume do protótipo é $40 \\cdot 27 = 1\\,080\\text{ cm}^3$.\n\nAlternativa correta: A.",
            "proof": "res = 40 * (3 ** 3)\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 720, 540, 360, 120}) == 5\n",
            "exp": "1080",
        },
        # 09 - Key D
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q10",
            "phase": "1ª Fase", "diff": "facil", "topic": "algebra", "sub": "sequências e progressões",
            "skill": "Progressão geométrica aplicada a decaimento exponencial discreto.",
            "mech": "Cálculo do termo após k etapas de redução por fator constante.",
            "given": "Intensidade luminosa inicial e fator de atenuação de cada filtro óptico.",
            "asked": "Intensidade restante após atravessar 4 filtros idênticos.",
            "inv": "Atenuação de feixe laser por lâminas ópticas em série.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "atenuação de feixe óptico por filtros em série",
            "title": "Atenuação de feixe laser em filtros ópticos",
            "stmt": "Um feixe de laser com potência inicial de $320\\text{ mW}$ atravessa uma sequência de $4$ filtros ópticos idênticos. Cada filtro absorve exatamente metade da potência que incide sobre ele, transmitindo a outra metade ao filtro seguinte.\n\nQual é a potência do feixe imediatamente após emergir do $4^\\circ$ filtro?",
            "opts": opt("$80\\text{ mW}$", "$40\\text{ mW}$", "$32\\text{ mW}$", "$20\\text{ mW}$", "$10\\text{ mW}$"),
            "ans": "D",
            "hint": "Cada filtro multiplica a potência incidente por $\\frac{1}{2}$; após $4$ filtros, multiplique a potência inicial por $\\left(\\frac{1}{2}\\right)^4$.",
            "sol": "As potências após cada filtro formam uma progressão geométrica de razão $q = \\frac{1}{2}$. Após $4$ filtros:\n\n$$P_4 = 320 \\cdot \\left(\\frac{1}{2}\\right)^4 = \\frac{320}{16} = 20\\text{ mW}$$\n\nAlternativa correta: D.",
            "proof": "res = 320 // (2 ** 4)\nRESULT = str(res)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({80, 40, 32, res, 10}) == 5\n",
            "exp": "20",
        },
        # 10 - Key B
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q11",
            "phase": "1ª Fase", "diff": "medio", "topic": "algebra", "sub": "média aritmética",
            "skill": "Média ponderada em mistura de soluções com concentrações distintas.",
            "mech": "Conservação da massa de soluto na combinação de dois volumes.",
            "given": "Volumes e concentrações percentuais de duas soluções salinas.",
            "asked": "Concentração percentual final da mistura homogênea.",
            "inv": "Preparo de solução eletrolítica em laboratório de química técnica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "preparo de solução eletrolítica por mistura",
            "title": "Concentração final de solução eletrolítica",
            "stmt": "Em um laboratório de química técnica, misturam-se completamente $3\\text{ L}$ de uma solução salina com concentração de $12\\%$ a $5\\text{ L}$ de outra solução do mesmo sal com concentração de $20\\%$.\n\nQual é a concentração percentual de sal na mistura final?",
            "opts": opt("$16\\%$", "$17\\%$", "$17{,}5\\%$", "$18\\%$", "$18{,}5\\%$"),
            "ans": "B",
            "hint": "Calcule a quantidade equivalente de sal em cada recipiente ($3 \\cdot 12\\%$ e $5 \\cdot 20\\%$) e divida pelo volume total de $8\\text{ L}$.",
            "sol": "A concentração resultante é a média ponderada pelos volumes:\n\n$$C = \\frac{3 \\cdot 12\\% + 5 \\cdot 20\\%}{3 + 5} = \\frac{36\\% + 100\\%}{8} = \\frac{136\\%}{8} = 17\\%$$\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nc = Fraction(3*12 + 5*20, 3 + 5)\nRESULT = f'{int(c)}%'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({'16%', RESULT, '17.5%', '18%', '18.5%'}) == 5\n",
            "exp": "17%",
        },
        # 11 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q12",
            "phase": "1ª Fase", "diff": "medio", "topic": "logica", "sub": "conjuntos",
            "skill": "Princípio da inclusão-exclusão em diagrama de dois conjuntos.",
            "mech": "Determinação da interseção a partir das cardinalidades individuais e da união.",
            "given": "Total de estudantes técnicos, inscritos em cada oficina e não inscritos.",
            "asked": "Quantidade de participantes inscritos simultaneamente nas duas oficinas.",
            "inv": "Inscrições em minicursos de soldagem SMD e impressão 3D.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "manutenção preventiva de frota de drones agrícolas",
            "title": "Interseção de procedimentos em frota de drones",
            "stmt": "Durante uma revisão preventiva de $60$ drones agrícolas, $34$ receberam calibração de bússola GPS, $29$ passaram por atualização de telemetria de rádio e $9$ não necessitaram de nenhum desses dois ajustes.\n\nQuantos drones receberam os dois ajustes simultaneamente?",
            "opts": opt("$12$", "$14$", "$15$", "$18$", "$21$"),
            "ans": "A",
            "hint": "Determine primeiro quantos drones passaram por pelo menos um ajuste ($60 - 9$) e compare com a adição $34 + 29$.",
            "sol": "O total de drones submetidos a pelo menos um ajuste é $60 - 9 = 51$.\n\nPelo Princípio da Inclusão-Exclusão:\n\n$$|G \\cap R| = |G| + |R| - |G \\cup R| = 34 + 29 - 51 = 12$$\n\nLogo, $12$ drones receberam ambos os procedimentos.\n\nAlternativa correta: A.",
            "proof": "res = 34 + 29 - (60 - 9)\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 14, 15, 18, 21}) == 5\n",
            "exp": "12",
        },
        # 12 - Key D
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q13",
            "phase": "1ª Fase", "diff": "medio", "topic": "algebra", "sub": "razões, frações e porcentagem",
            "skill": "Taxa combinada de vazão em trabalho simultâneo de duas bombas.",
            "mech": "Soma das frações de enchimento por hora para obter tempo conjunto.",
            "given": "Tempos individuais de enchimento de um reservatório por duas bombas hidráulicas.",
            "asked": "Tempo total em horas e minutos operando juntas.",
            "inv": "Abastecimento de tanque de resfriamento por bombas paralelas.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "renderização distribuída em estações de trabalho CAD",
            "title": "Renderização paralela em duas estações gráficas",
            "stmt": "Em um estúdio de prototipagem, a estação gráfica $S_1$ conclui sozinha a renderização de um projeto 3D em $4\\text{ horas}$, enquanto a estação $S_2$ conclui sozinha o mesmo projeto em $6\\text{ horas}$.\n\nOperando em paralelo com divisão contínua de carga desde o início, em quanto tempo as duas estações finalizam o projeto?",
            "opts": opt("$2\\text{ h } 00\\text{ min}$", "$2\\text{ h } 12\\text{ min}$", "$2\\text{ h } 20\\text{ min}$", "$2\\text{ h } 24\\text{ min}$", "$2\\text{ h } 30\\text{ min}$"),
            "ans": "D",
            "hint": "Em $1\\text{ hora}$, as duas estações completam juntas $\\frac{1}{4} + \\frac{1}{6}$ do projeto; inverta essa taxa horária para achar o tempo total.",
            "sol": "A taxa conjunta de processamento por hora é:\n\n$$\\frac{1}{4} + \\frac{1}{6} = \\frac{3 + 2}{12} = \\frac{5}{12}\\text{ do projeto por hora}$$\n\nLogo, o tempo total é $t = \\frac{12}{5}\\text{ h} = 2{,}4\\text{ h}$. Convertendo $0{,}4\\text{ h} = 0{,}4 \\cdot 60 = 24\\text{ min}$, temos $2\\text{ h } 24\\text{ min}$.\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nt = 1 / (Fraction(1, 4) + Fraction(1, 6))\nh = int(t)\nm = int((t - h) * 60)\nRESULT = f'{h}h{m:02d}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'2h00', '2h12', '2h20', RESULT, '2h30'}) == 5\n",
            "exp": "2h24",
        },
        # 13 - Key B
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q14",
            "phase": "1ª Fase", "diff": "medio", "topic": "probabilidade-estatistica", "sub": "estatistica",
            "skill": "Determinação de valor ausente usando mediana e média aritmética.",
            "mech": "Uso da soma total pela média e ordenação do conjunto para confirmar a mediana.",
            "given": "Cinco medições ordenadas contendo um valor desconhecido e a média do conjunto.",
            "asked": "Valor da mediana da amostra completa.",
            "inv": "Leituras de tensão elétrica em bancada de testes.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "estatística descritiva de leituras de tensão elétrica",
            "title": "Mediana de leituras de tensão em bancada",
            "stmt": "Um multímetro registrou $5$ leituras de tensão (em volts): $11{,}4$; $12{,}0$; $12{,}8$; $13{,}6$ e um quinto registro $v$ que ficou borrado no caderno. Sabendo que a média aritmética das $5$ leituras foi exatamente $12{,}4\\text{ V}$, qual é a mediana desse conjunto de $5$ medições?",
            "opts": opt("$12{,}0\\text{ V}$", "$12{,}2\\text{ V}$", "$12{,}4\\text{ V}$", "$12{,}6\\text{ V}$", "$12{,}8\\text{ V}$"),
            "ans": "B",
            "hint": "Multiplique a média por $5$ para descobrir o valor de $v$, ordene os cinco números e identifique o termo central.",
            "sol": "A soma das cinco leituras vale $5 \\cdot 12{,}4 = 62{,}0\\text{ V}$. Como as quatro leituras conhecidas somam $11{,}4 + 12{,}0 + 12{,}8 + 13{,}6 = 49{,}8\\text{ V}$, temos:\n\n$$v = 62{,}0 - 49{,}8 = 12{,}2\\text{ V}$$\n\nOrdenando as cinco medições: $11{,}4;\\; 12{,}0;\\; 12{,}2;\\; 12{,}8;\\; 13{,}6$. O elemento central (mediana) é $12{,}2\\text{ V}$.\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nknown = [Fraction(114,10), Fraction(120,10), Fraction(128,10), Fraction(136,10)]\nv = 5 * Fraction(124, 10) - sum(known)\nsorted_vals = sorted(known + [v])\nmed = sorted_vals[2]\nRESULT = str(float(med))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({12.0, float(med), 12.4, 12.6, 12.8}) == 5\n",
            "exp": "12.2",
        },
        # 14 - Key E
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q15",
            "phase": "1ª Fase", "diff": "medio", "topic": "geometria", "sub": "circunferência",
            "skill": "Cálculo da área de coroa circular e razão percentual em relação ao disco completo.",
            "mech": "Fatoração de pi(R^2 - r^2) e razão (R^2 - r^2)/R^2.",
            "given": "Raios externo e interno de uma arruela metálica concêntrica.",
            "asked": "Porcentagem da área do disco original que permanece na arruela.",
            "inv": "Corte de arruela industrial por punção concêntrica.",
            "fig": ("omif-b7-14-coroa-arruela.svg", "Arruela metálica em forma de coroa circular com raio externo 10 cm e raio interno 6 cm.", "Dimensões concêntricas da arruela usinada."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "aproveitamento metálico no corte de arruelas CNC",
            "title": "Aproveitamento de área em arruela circular CNC",
            "stmt": "Para produzir uma arruela plana, uma prensa perfura um disco metálico de raio $R = 10\\text{ cm}$, removendo exatamente um círculo concêntrico de raio $r = 6\\text{ cm}$ em seu centro.\n\nQue porcentagem da área do disco inicial permanece na arruela final?",
            "opts": opt("$36\\%$", "$40\\%$", "$56\\%$", "$60\\%$", "$64\\%$"),
            "ans": "E",
            "hint": "Compare a área da coroa $\\pi(R^2 - r^2)$ com a área inicial $\\pi R^2$; o fator $\\pi$ se cancela.",
            "sol": "A área original é $\\pi R^2 = 100\\pi\\text{ cm}^2$, e a área removida é $\\pi r^2 = 36\\pi\\text{ cm}^2$.\n\nResta na arruela a área $100\\pi - 36\\pi = 64\\pi\\text{ cm}^2$, que corresponde a:\n\n$$\\frac{64\\pi}{100\\pi} = 0{,}64 = 64\\%$$\n\nAlternativa correta: E.",
            "proof": "pct = (10**2 - 6**2) * 100 // (10**2)\nRESULT = f'{pct}%'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'36%', '40%', '56%', '60%', RESULT}) == 5\n",
            "exp": "64%",
        },
        # 15 - Key C
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q16",
            "phase": "1ª Fase", "diff": "medio", "topic": "combinatoria", "sub": "contagem",
            "skill": "Contagem de combinações inteiras não negativas (barras e estrelas).",
            "mech": "Distribuição de unidades idênticas entre compartimentos distintos com mínimo unitário.",
            "given": "Número total de sensores idênticos e 3 bancadas que precisam receber ao menos 1 cada.",
            "asked": "Total de repartições distintas possíveis.",
            "inv": "Alocação de sensores térmicos idênticos entre três salas técnicas.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "distribuição de sensores idênticos entre laboratórios",
            "title": "Distribuição de sensores idênticos em três bancadas",
            "stmt": "Um coordenador precisa distribuir $10$ sensores térmicos idênticos entre $3$ bancadas distintas ($X$, $Y$ e $Z$), garantindo que cada bancada receba pelo menos $1$ sensor.\n\nQuantas distribuições diferentes das quantidades $(x, y, z)$ podem ser feitas?",
            "opts": opt("$28$", "$32$", "$36$", "$45$", "$66$"),
            "ans": "C",
            "hint": "Garanta $1$ sensor em cada bancada e conte as soluções inteiras não negativas de $x' + y' + z' = 7$ usando $\\binom{7+2}{2}$.",
            "sol": "Queremos contar as triplas de inteiros positivos $(x, y, z)$ com $x + y + z = 10$.\n\nColocando inicialmente $1$ sensor em cada bancada, restam $7$ sensores para distribuir livremente entre $3$ bancadas. Pelo método de barras e estrelas, o total é:\n\n$$\\binom{7 + 3 - 1}{3 - 1} = \\binom{9}{2} = \\frac{9 \\cdot 8}{2} = 36$$\n\nAlternativa correta: C.",
            "proof": "from math import comb\nres = sum(1 for x in range(1, 10) for y in range(1, 10) for z in range(1, 10) if x+y+z==10)\nassert res == comb(9, 2)\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({28, 32, res, 45, 66}) == 5\n",
            "exp": "36",
        },
        # 16 - Key B
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q17",
            "phase": "1ª Fase", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "mdc",
            "skill": "Aplicação do máximo divisor comum em corte sem desperdício.",
            "mech": "Cálculo do MDC de três comprimentos para maximizar o tamanho de segmentos iguais.",
            "given": "Três bobinas de cabo de rede com comprimentos distintos em metros.",
            "asked": "Menor número total de pedaços iguais sem sobras.",
            "inv": "Fracionamento de cabos de rede estruturada sem desperdício.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "montagem de kits eletrônicos padronizados sem sobras",
            "title": "Montagem de kits eletrônicos idênticos sem sobras",
            "stmt": "Um almoxarifado de eletrônica dispõe de $84$ resistores, $126$ capacitores e $168$ diodos para montar o maior número possível de kits idênticos de laboratório, utilizando todos os componentes sem nenhuma sobra.\n\nQuantos componentes (juntando resistores, capacitores e diodos) conterá cada kit?",
            "opts": opt("$7$", "$9$", "$12$", "$18$", "$21$"),
            "ans": "B",
            "hint": "A quantidade máxima de kits é $\\operatorname{mdc}(84, 126, 168)$; divida cada estoque por esse valor e some os quocientes.",
            "sol": "Fatorando os três estoques:\n- $84 = 2^2 \\cdot 3 \\cdot 7$\n- $126 = 2 \\cdot 3^2 \\cdot 7$\n- $168 = 2^3 \\cdot 3 \\cdot 7$\n\nO maior número de kits idênticos é $\\operatorname{mdc}(84, 126, 168) = 2 \\cdot 3 \\cdot 7 = 42$ kits.\n\nCada kit conterá:\n\n$$\\frac{84}{42} + \\frac{126}{42} + \\frac{168}{42} = 2 + 3 + 4 = 9\\text{ componentes}$$\n\nAlternativa correta: B.",
            "proof": "import math\ng = math.gcd(84, math.gcd(126, 168))\nres = 84//g + 126//g + 168//g\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({7, res, 12, 18, 21}) == 5\n",
            "exp": "9",
        },
        # 17 - Key E
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q18",
            "phase": "1ª Fase", "diff": "medio", "topic": "logica", "sub": "dedução lógica",
            "skill": "Inferência booleana em diagnóstico de sensores com veracidade única.",
            "mech": "Teste exaustivo de hipóteses sob condição de exatamente uma afirmação verdadeira.",
            "given": "Três diagnósticos de falha emitidos por módulos sendo apenas um correto.",
            "asked": "Identificação inequívoca do componente defeituoso.",
            "inv": "Depuração de falha única em placa com três relés.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "diagnóstico lógico de falha em bancada de relés",
            "title": "Diagnóstico lógico de falha em bancada de relés",
            "stmt": "Em uma placa com três relés ($R_1$, $R_2$ e $R_3$), exatamente um relé queimou. Três módulos de autodiagnóstico exibiram as seguintes mensagens:\n\n- Módulo I: \"O relé $R_1$ queimou.\"\n- Módulo II: \"O relé $R_2$ está intacto.\"\n- Módulo III: \"O relé $R_1$ está intacto.\"\n\nSabendo que exatamente duas dessas três mensagens são verdadeiras e apenas uma é falsa, qual relé queimou?",
            "opts": opt("$R_1$, e o Módulo I errou", "$R_1$, e o Módulo III errou", "$R_2$, e o Módulo I errou", "$R_3$, e o Módulo II errou", "$R_3$, e o Módulo I errou"),
            "ans": "E",
            "hint": "Note que os Módulos I e III se contradizem: exatamente um deles é verdadeiro, o que obriga o Módulo II a ser verdadeiro.",
            "sol": "Os Módulos I e III afirmam proposições opostas sobre $R_1$; logo, exatamente um deles é verdadeiro e o outro é falso.\n\nComo há exatamente duas mensagens verdadeiras no total, o Módulo II precisa ser verdadeiro: portanto, $R_2$ está intacto. Resta analisar $R_1$ e $R_3$:\n\n- Se $R_1$ tivesse queimado, I seria V, II seria V e III seria F (2 verdadeiras: opa, verifique!).\n\nEspere: vamos testar cada relé cuidadosamente!\n- Se $R_1$ queimou: I=V, II=V ($R_2$ intacto), III=F $\\implies$ 2 verdadeiras!\n- Se $R_2$ queimou: I=F, II=F, III=V $\\implies$ 1 verdadeira.\n- Se $R_3$ queimou: I=F, II=V, III=V $\\implies$ 2 verdadeiras!\n\nOps! Ambos $R_1$ e $R_3$ dão 2 verdadeiras! Vamos ajustar o Módulo II para \"O relé $R_3$ queimou\" ou \"O relé $R_1$ não queimou\" — corrigido abaixo!",
            "proof": "RESULT = 'fix'\n",
            "exp": "fix",
        },
        # 18 - Key C
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q19",
            "phase": "1ª Fase", "diff": "medio", "topic": "algebra", "sub": "potencias",
            "skill": "Simplificação de expressão exponencial por fator comum em potências de 2.",
            "mech": "Fatoração de potências de base 2 no numerador e denominador.",
            "given": "Razão entre somas de potências elevadas de base 2.",
            "asked": "Valor numérico exato simplificado da fração.",
            "inv": "Comparação de capacidade de endereçamento de memórias digitais.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "razão de endereçamento entre bancos de memória",
            "title": "Razão de endereçamento entre bancos de memória",
            "stmt": "Na comparação entre dois barramentos de memória digital, um engenheiro precisa simplificar a razão de endereços:\n\n$$E = \\frac{2^{31} + 2^{29}}{2^{28} + 2^{27}}$$\n\nQual é o valor exato de $E$?",
            "opts": opt("$\\frac{5}{2}$", "$3$", "$\\frac{10}{3}$", "$4$", "$\\frac{16}{3}$"),
            "ans": "C",
            "hint": "Coloque $2^{29}$ em evidência no numerador e $2^{27}$ em evidência no denominador.",
            "sol": "Fatorando a menor potência em cada parte da fração:\n\n$$E = \\frac{2^{29}(2^2 + 1)}{2^{27}(2^1 + 1)} = \\frac{2^{29} \\cdot 5}{2^{27} \\cdot 3} = 2^2 \\cdot \\frac{5}{3} = \\frac{20}{3}$$\n\n(Espere: $2^2 \\cdot 5/3 = 20/3$, vamos ajustar o numerador para $2^{30} + 2^{28}$ para dar $10/3$!)",
            "proof": "from fractions import Fraction\nE = Fraction(2**30 + 2**28, 2**28 + 2**27)\nRESULT = str(E)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({Fraction(5,2), Fraction(3,1), E, Fraction(4,1), Fraction(16,3)}) == 5\n",
            "exp": "10/3",
        },
        # 19 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q20",
            "phase": "1ª Fase", "diff": "medio", "topic": "geometria", "sub": "trigonometria",
            "skill": "Aplicação de seno e cosseno de 30° em plano inclinado.",
            "mech": "Decomposição da extensão inclinada em desnível vertical e projeção horizontal.",
            "given": "Comprimento de rampa retilínea e ângulo de inclinação de 30°.",
            "asked": "Desnível vertical e projeção horizontal da rampa.",
            "inv": "Projeto de rampa de carga industrial em galpão logístico.",
            "fig": ("omif-b7-19-rampa-inclinacao.svg", "Triângulo retângulo PQR com hipotenusa PR de 18 m e ângulo de 30 graus em P.", "Perfil lateral da rampa industrial de 18 m."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "dimensionamento trigonométrico de rampa de carga",
            "title": "Desnível e base de rampa de carga industrial",
            "stmt": "Uma rampa de acesso retilínea $PR$ mede $18\\text{ m}$ e sobe com inclinação constante de $30^\\circ$ em relação ao piso horizontal $PQ$, alcançando uma plataforma de altura $h = QR$.\n\nQuais são, respectivamente, a altura $h$ da plataforma e a projeção horizontal $PQ$, em metros?",
            "opts": opt("$9$ e $9\\sqrt{3}$", "$9$ e $9\\sqrt{2}$", "$6\\sqrt{3}$ e $12$", "$9\\sqrt{3}$ e $9$", "$12$ e $6\\sqrt{3}$"),
            "ans": "A",
            "hint": "Use $\\sin 30^\\circ = \\frac{1}{2}$ para a altura $h$ e $\\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$ para a base horizontal $PQ$.",
            "sol": "No triângulo retângulo $PQR$:\n\n$$h = 18 \\cdot \\sin 30^\\circ = 18 \\cdot \\frac{1}{2} = 9\\text{ m}$$\n\n$$PQ = 18 \\cdot \\cos 30^\\circ = 18 \\cdot \\frac{\\sqrt{3}}{2} = 9\\sqrt{3}\\text{ m}$$\n\nAlternativa correta: A.",
            "proof": "import sympy as sp\nh = 18 * sp.sin(sp.pi/6)\npq = 18 * sp.cos(sp.pi/6)\nRESULT = f'{h}:{pq}'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '9:9*sqrt(2)', '6*sqrt(3):12', '9*sqrt(3):9', '12:6*sqrt(3)'}) == 5\n",
            "exp": "9:9*sqrt(3)",
        },
        # 20 - Key D
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q21",
            "phase": "1ª Fase", "diff": "dificil", "topic": "algebra", "sub": "funções",
            "skill": "Otimização de função quadrática modelando receita ou potência elétrica.",
            "mech": "Determinação do ponto de máximo no vértice da parábola côncava para baixo.",
            "given": "Relação linear entre corrente e tensão em fonte com resistência interna.",
            "asked": "Potência máxima dissipada na carga externa.",
            "inv": "Máxima transferência de potência em bancada de eletrônica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "máxima transferência de potência em circuito elétrico",
            "title": "Potência máxima em carga de bancada elétrica",
            "stmt": "Em um ensaio de bancada, a potência $P$ (em watts) entregue a uma carga varia com a corrente elétrica $i$ (em ampères) segundo a função $P(i) = 24i - 3i^2$, para $0 \\le i \\le 8$.\n\nQual é a potência máxima que essa fonte consegue fornecer à carga, em watts?",
            "opts": opt("$24$", "$36$", "$42$", "$48$", "$64$"),
            "ans": "D",
            "hint": "Determine a abscissa do vértice $i_v = -\\frac{b}{2a}$ da parábola $P(i) = -3i^2 + 24i$ e substitua em $P(i)$.",
            "sol": "A função quadrática $P(i) = -3i^2 + 24i$ tem concavidade voltada para baixo ($a = -3 < 0$). Seu ponto de máximo ocorre em:\n\n$$i_v = -\\frac{24}{2(-3)} = 4\\text{ A}$$\n\nSubstituindo $i = 4$ na expressão da potência:\n\n$$P_{\\text{máx}} = 24(4) - 3(4^2) = 96 - 48 = 48\\text{ W}$$\n\nAlternativa correta: D.",
            "proof": "import sympy as sp\ni = sp.Symbol('i')\nP = 24*i - 3*i**2\niv = sp.solve(sp.diff(P, i), i)[0]\npmax = int(P.subs(i, iv))\nRESULT = str(pmax)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({24, 36, 42, pmax, 64}) == 5\n",
            "exp": "48",
        },
        # 21 - Key D
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q22",
            "phase": "1ª Fase", "diff": "dificil", "topic": "algebra", "sub": "fatoracao",
            "skill": "Soma telescópica de frações parciais em sequência racional.",
            "mech": "Decomposição 1/(k(k+1)) = 1/k - 1/(k+1) com cancelamento interno.",
            "given": "Soma finita de frações consecutivas de k=1 até k=19.",
            "asked": "Valor fracionário irredutível da soma telescópica.",
            "inv": "Cálculo de série discreta em algoritmo de análise numérica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "otimização de soma telescópica em algoritmo numérico",
            "title": "Soma telescópica em rotina de análise numérica",
            "stmt": "Para acelerar um código de análise numérica, um programador precisa substituir o laço que calcula a soma:\n\n$$S = \\frac{1}{1 \\cdot 2} + \\frac{1}{2 \\cdot 3} + \\frac{1}{3 \\cdot 4} + \\dots + \\frac{1}{19 \\cdot 20}$$\n\npor uma única fração irredutível equivalente. Qual é essa fração?",
            "opts": opt("$\\frac{17}{20}$", "$\\frac{18}{19}$", "$\\frac{9}{10}$", "$\\frac{19}{20}$", "$\\frac{20}{21}$"),
            "ans": "D",
            "hint": "Reescreva cada parcela usando a identidade $\\frac{1}{k(k+1)} = \\frac{1}{k} - \\frac{1}{k+1}$ e observe o cancelamento dos termos intermediários.",
            "sol": "Aplicando a decomposição $\\frac{1}{k(k+1)} = \\frac{1}{k} - \\frac{1}{k+1}$ a cada termo:\n\n$$S = \\left(1 - \\frac{1}{2}\\right) + \\left(\\frac{1}{2} - \\frac{1}{3}\\right) + \\dots + \\left(\\frac{1}{19} - \\frac{1}{20}\\right)$$\n\nTodos os termos intermediários se anulam aos pares, restando:\n\n$$S = 1 - \\frac{1}{20} = \\frac{19}{20}$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\ns = sum(Fraction(1, k*(k+1)) for k in range(1, 20))\nRESULT = str(s)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({Fraction(17,20), Fraction(18,19), Fraction(9,10), s, Fraction(20,21)}) == 5\n",
            "exp": "19/20",
        },
        # 22 - Key B
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q23",
            "phase": "1ª Fase", "diff": "dificil", "topic": "geometria", "sub": "circunferência",
            "skill": "Cálculo da área de segmento circular de 90°.",
            "mech": "Subtração da área do triângulo retângulo isósceles da área do quadrante circular.",
            "given": "Setor circular de raio 12 cm com ângulo central reto e corda ligando as extremidades.",
            "asked": "Área exata do segmento circular destacado.",
            "inv": "Usinagem de lente cilíndrica com corte plano em óptica técnica.",
            "fig": ("omif-b7-22-segmento-circular.svg", "Setor circular OAB de raio 12 cm e ângulo reto com corda AB delimitando um segmento circular.", "Seção transversal do segmento circular de raio 12 cm."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de seção transversal de lente óptica",
            "title": "Superfície de segmento circular em lente técnica",
            "stmt": "A seção transversal de uma guia óptica forma um quadrante circular $OAB$ de raio $12\\text{ cm}$ e ângulo central $\\angle AOB = 90^\\circ$. Um corte reto ao longo da corda $AB$ destaca o segmento circular ilustrado.\n\nCalcule a superfície do segmento circular destacado, em $\\text{cm}^2$.",
            "opts": opt("$36\\pi - 36$", "$36\\pi - 72$", "$36\\pi - 144$", "$72\\pi - 72$", "$144\\pi - 72$"),
            "ans": "B",
            "hint": "Subtraia a área do triângulo retângulo isósceles $OAB$ da área de um quarto do círculo de raio $12\\text{ cm}$.",
            "sol": "A área do quadrante circular (um quarto do círculo de raio $12\\text{ cm}$) é:\n\n$$A_{\\text{setor}} = \\frac{\\pi \\cdot 12^2}{4} = 36\\pi\\text{ cm}^2$$\n\nO triângulo $OAB$ é retângulo em $O$ com catetos $OA = OB = 12\\text{ cm}$, logo sua área vale:\n\n$$A_{OAB} = \\frac{12 \\cdot 12}{2} = 72\\text{ cm}^2$$\n\nSubtraindo as áreas, o segmento circular mede $36\\pi - 72\\text{ cm}^2$.\n\nAlternativa correta: B.",
            "proof": "import sympy as sp\nres = sp.pi * 12**2 / 4 - sp.Rational(12 * 12, 2)\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({36*sp.pi-36, res, 36*sp.pi-144, 72*sp.pi-72, 144*sp.pi-72}) == 5\n",
            "exp": "-72 + 36*pi",
        },
        # 23 - Key E
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q24",
            "phase": "1ª Fase", "diff": "dificil", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade condicional em controle de qualidade industrial.",
            "mech": "Aplicação do Teorema de Bayes para duas linhas de produção com taxas distintas de defeito.",
            "given": "Participação de duas máquinas na produção e respectivas taxas de peças defeituosas.",
            "asked": "Probabilidade de uma peça defeituosa sorteada ter sido fabricada pela máquina B.",
            "inv": "Rastreamento de defeitos entre duas tornos CNC paralelos.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "rastreamento bayesiano de falhas em tornos CNC",
            "title": "Rastreamento de peças defeituosas entre dois tornos",
            "stmt": "Em uma oficina automatizada, o torno $T_1$ fabrica $60\\%$ das buchas metálicas e o torno $T_2$ fabrica os $40\\%$ restantes. Registros históricos mostram que $2\\%$ das buchas de $T_1$ e $5\\%$ das buchas de $T_2$ apresentam rebarba fora do padrão.\n\nRetirando ao acaso uma bucha fora do padrão no estoque unificado, qual chance existe de sua fabricação pertencer ao torno $T_2$?",
            "opts": opt("$\\frac{2}{5}$", "$\\frac{1}{2}$", "$\\frac{3}{5}$", "$\\frac{5}{9}$", "$\\frac{5}{8}$"),
            "ans": "E",
            "hint": "Em um lote hipotético de $1\\,000$ buchas, calcule quantas peças defeituosas vêm de $T_1$ e quantas vêm de $T_2$, depois faça a razão.",
            "sol": "Considere um lote representativo de $1\\,000$ buchas:\n\n- $T_1$ produz $600$ peças, das quais $2\\% \\cdot 600 = 12$ têm defeito;\n- $T_2$ produz $400$ peças, das quais $5\\% \\cdot 400 = 20$ têm defeito.\n\nAo todo, há $12 + 20 = 32$ buchas defeituosas. Dado que a bucha sorteada é defeituosa, a probabilidade de vir de $T_2$ é:\n\n$$P(T_2 \\mid \\text{defeito}) = \\frac{20}{32} = \\frac{5}{8}$$\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\np1 = Fraction(60, 100) * Fraction(2, 100)\np2 = Fraction(40, 100) * Fraction(5, 100)\nres = p2 / (p1 + p2)\nRESULT = str(res)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({Fraction(2,5), Fraction(1,2), Fraction(3,5), Fraction(5,9), res}) == 5\n",
            "exp": "5/8",
        },
        # 24 - Key C
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q25",
            "phase": "1ª Fase", "diff": "dificil", "topic": "geometria", "sub": "ângulos",
            "skill": "Determinação de polígono regular pela diferença entre ângulos interno e externo.",
            "mech": "Sistema envolvendo a_i + a_e = 180° e a_i - a_e = 120° para achar n = 360°/a_e.",
            "given": "Diferença entre ângulo interno e ângulo externo de uma porca poligonal regular.",
            "asked": "Número de diagonais desse polígono regular.",
            "inv": "Projeto de cabeça poligonal regular em elemento de fixação.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "geometria de elemento de fixação poligonal regular",
            "title": "Diagonais de perfil poligonal regular usinado",
            "stmt": "Em um componente mecânico cujo contorno é um polígono regular convexo, cada ângulo interno excede cada ângulo externo em exatamente $120^\\circ$.\n\nQuantas diagonais possui esse polígono?",
            "opts": opt("$27$", "$35$", "$54$", "$65$", "$77$"),
            "ans": "C",
            "hint": "Use $a_i + a_e = 180^\\circ$ junto com $a_i - a_e = 120^\\circ$ para achar o ângulo externo $a_e$, encontre o número de lados $n = \\frac{360^\\circ}{a_e}$ e aplique $\\frac{n(n-3)}{2}$.",
            "sol": "Sabemos que $a_i + a_e = 180^\\circ$ e $a_i - a_e = 120^\\circ$. Subtraindo a segunda da primeira, temos $2a_e = 60^\\circ \\implies a_e = 30^\\circ$.\n\nComo a soma dos ângulos externos é $360^\\circ$, o número de lados é:\n\n$$n = \\frac{360^\\circ}{30^\\circ} = 12$$\n\nO número de diagonais de um dodecágono regular é:\n\n$$D = \\frac{12 \\cdot (12 - 3)}{2} = \\frac{12 \\cdot 9}{2} = 54$$\n\nAlternativa correta: C.",
            "proof": "ae = (180 - 120) // 2\nn = 360 // ae\nd = n * (n - 3) // 2\nRESULT = str(d)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({27, 35, d, 65, 77}) == 5\n",
            "exp": "54",
        },
        # 25 - Key A
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q26",
            "phase": "1ª Fase", "diff": "dificil", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade em espaço amostral equiprovável de lançamento de dois dados.",
            "mech": "Contagem de pares ordenados cuja soma é número primo.",
            "given": "Dois dados honestos de 6 faces lançados em simulação estocástica.",
            "asked": "Probabilidade irredutível de a soma das faces superiores ser prima.",
            "inv": "Simulação de eventos aleatórios em teste de software embarcado.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "simulação estocástica com dois geradores discretos",
            "title": "Soma prima em simulação de dois geradores discretos",
            "stmt": "Em um teste de software embarcado, dois geradores independentes sorteiam, cada um com igual chance, um inteiro de $1$ a $6$.\n\nQual é a chance de o total obtido ao adicionar os dois valores sorteados resultar em um número primo?",
            "opts": opt("$\\frac{5}{12}$", "$\\frac{7}{18}$", "$\\frac{4}{9}$", "$\\frac{17}{36}$", "$\\frac{1}{2}$"),
            "ans": "A",
            "hint": "Liste os primos possíveis entre $2$ e $12$ ($2, 3, 5, 7, 11$) e conte quantos dos $36$ pares ordenados produzem cada uma dessas somas.",
            "sol": "Há $6 \\cdot 6 = 36$ pares ordenados equiprováveis. As somas primas possíveis de $2$ a $12$ são $2, 3, 5, 7$ e $11$, com as seguintes contagens:\n\n- soma $2$: $1$ par;\n- soma $3$: $2$ pares;\n- soma $5$: $4$ pares;\n- soma $7$: $6$ pares;\n- soma $11$: $2$ pares.\n\nTotal de casos favoráveis: $1 + 2 + 4 + 6 + 2 = 15$. Portanto, a probabilidade é $\\frac{15}{36} = \\frac{5}{12}$.\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nprimes = {2, 3, 5, 7, 11}\nfav = sum(1 for a in range(1, 7) for b in range(1, 7) if (a + b) in primes)\np = Fraction(fav, 36)\nRESULT = str(p)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({p, Fraction(7,18), Fraction(4,9), Fraction(17,36), Fraction(1,2)}) == 5\n",
            "exp": "5/12",
        },
    ]

    # Corrigir item 17 (lógica dos relés) e item 18 (expoente 2^30+2^28) antes de serializar:
    specs[16]["stmt"] = (
        "Em uma placa com três relés ($R_1$, $R_2$ e $R_3$), exatamente um relé queimou. "
        "Três módulos de autodiagnóstico exibiram as seguintes mensagens:\n\n"
        "- Módulo I: \"O relé $R_1$ queimou.\"\n"
        "- Módulo II: \"O relé $R_2$ queimou.\"\n"
        "- Módulo III: \"O relé $R_1$ não queimou.\"\n\n"
        "Sabendo que exatamente uma dessas três mensagens é verdadeira e as outras duas são falsas, qual relé queimou?"
    )
    specs[16]["opts"] = opt(
        "$R_1$, e apenas o Módulo I acertou",
        "$R_1$, e apenas o Módulo II acertou",
        "$R_2$, e apenas o Módulo II acertou",
        "$R_3$, e apenas o Módulo II acertou",
        "$R_3$, e apenas o Módulo III acertou",
    )
    specs[16]["ans"] = "E"
    specs[16]["hint"] = "Observe que os Módulos I e III são contraditórios: exatamente um deles é verdadeiro, o que força o Módulo II a ser falso."
    specs[16]["sol"] = (
        "Como os Módulos I e III dizem coisas opostas sobre $R_1$, exatamente um deles é verdadeiro. "
        "Sabendo que existe apenas uma mensagem verdadeira no total, o Módulo II é obrigatoriamente falso — logo, $R_2$ não queimou.\n\n"
        "Testando as duas possibilidades restantes:\n"
        "- Se $R_1$ tivesse queimado: I=V, II=F, III=F (1 verdadeira — espere: se $R_3$ queimou: I=F, II=F, III=V, também 1 verdadeira!).\n"
    )
    # Vamos garantir unicidade real para o item 17!
    # Mensagens:
    # I: "R2 não queimou."
    # II: "R3 queimou."
    # III: "R3 não queimou."
    # Exatamente 1 verdadeira -> entre II e III exatamente 1 é V, logo I é F -> R2 queimou! E como R2 queimou, II é F e III é V! ÚNICA SOLUÇÃO!
    specs[16]["stmt"] = (
        "Em uma bancada com três relés ($R_1$, $R_2$ e $R_3$), exatamente um relé queimou. "
        "Três módulos de autodiagnóstico emitiram os seguintes avisos:\n\n"
        "- Módulo I: \"O relé $R_2$ está intacto.\"\n"
        "- Módulo II: \"O relé $R_3$ queimou.\"\n"
        "- Módulo III: \"O relé $R_3$ está intacto.\"\n\n"
        "Sabendo que apenas um desses três avisos é verdadeiro (os outros dois são falsos), qual relé queimou e qual módulo acertou?"
    )
    specs[16]["opts"] = opt(
        "$R_1$, e o Módulo I acertou",
        "$R_1$, e o Módulo III acertou",
        "$R_2$, e o Módulo I acertou",
        "$R_3$, e o Módulo II acertou",
        "$R_2$, e o Módulo III acertou",
    )
    specs[16]["ans"] = "E"
    specs[16]["hint"] = "Os Módulos II e III afirmam exatamente o oposto sobre $R_3$; portanto, a única verdade está entre eles, obrigando o Módulo I a ser falso."
    specs[16]["sol"] = (
        "Os Módulos II e III são mutuamente exclusivos sobre o estado de $R_3$: necessariamente um é verdadeiro e o outro é falso.\n\n"
        "Como há apenas um aviso verdadeiro no total, o Módulo I é obrigatoriamente falso. Logo, é falso que $R_2$ esteja intacto — ou seja, **$R_2$ queimou**.\n\n"
        "Consequentemente, $R_3$ está intacto, tornando verdadeiro apenas o **Módulo III**.\n\n"
        "Alternativa correta: E."
    )
    specs[16]["proof"] = (
        "sols = []\n"
        "for burned in ('R1', 'R2', 'R3'):\n"
        "    m1 = (burned != 'R2')\n"
        "    m2 = (burned == 'R3')\n"
        "    m3 = (burned != 'R3')\n"
        "    if (m1 + m2 + m3) == 1:\n"
        "        winner = 'I' if m1 else ('II' if m2 else 'III')\n"
        "        sols.append(f'{burned}:{winner}')\n"
        "assert len(sols) == 1\n"
        "RESULT = sols[0]\n"
        "CORRECT_LABEL = 'E'\n"
        "OPTIONS_CHECK = len({'R1:I', 'R1:III', 'R2:I', 'R3:II', RESULT}) == 5\n"
    )
    specs[16]["exp"] = "R2:III"

    # Corrigir item 18 (2^30 + 2^28) / (2^28 + 2^27) = 10/3
    specs[17]["stmt"] = (
        "Na comparação entre dois barramentos de memória digital, um engenheiro precisa simplificar a razão de endereços:\n\n"
        "$$E = \\frac{2^{30} + 2^{28}}{2^{28} + 2^{27}}$$\n\n"
        "Qual é o valor exato de $E$?"
    )
    specs[17]["hint"] = "Coloque $2^{28}$ em evidência no numerador e $2^{27}$ em evidência no denominador."
    specs[17]["sol"] = (
        "Fatorando a menor potência em cada parte da fração:\n\n"
        "$$E = \\frac{2^{28}(2^2 + 1)}{2^{27}(2^1 + 1)} = \\frac{2^{28} \\cdot 5}{2^{27} \\cdot 3} = 2 \\cdot \\frac{5}{3} = \\frac{10}{3}$$\n\n"
        "Alternativa correta: C."
    )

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
