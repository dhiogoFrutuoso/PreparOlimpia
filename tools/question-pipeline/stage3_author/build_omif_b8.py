"""Gerador autoral do lote omif_b8 (25 questões — 20 objetivas + 5 dissertativas OMIF)."""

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

BATCH_ID = "omif_b8"
T = THEMES["omif_tecnico"]


def svg_quadrado_circulo() -> str:
    s = EditorialSvg(380, 240, "Circunferência de raio 5 cm inscrita em quadrado de lado 10 cm e círculo menor tangente no canto.", bg=T["bg"])
    cx, cy, R = 155.0, 120.0, 78.0
    # Quadrado inscrito na circunferência de raio R = 10 cm -> lado = 10*sqrt(2)
    s.circle(cx, cy, R, fill=T["blueprint_soft"], fill_opacity=0.4, stroke=T["ink"], stroke_width=2.3)
    d = R / math.sqrt(2)
    pts = [(cx - d, cy - d), (cx + d, cy - d), (cx + d, cy + d), (cx - d, cy + d)]
    s.polygon(pts, fill=T["surface"], stroke=T["blueprint"], stroke_width=2.2)
    s.line(cx - d, cy - d, cx + d, cy + d, stroke=T["amber"], stroke_width=2.0, dash="5 3")
    s.vertex(cx, cy)
    for p in pts:
        s.vertex(p[0], p[1], fill=T["blueprint"])
    s.text(cx + 16, cy - 10, "d = 20 cm", size=12, weight=700, fill=T["amber"], anchor="start")
    s.text(cx, cy + d + 20, "L", size=13, weight=700, fill=T["blueprint"])
    s.rect(256, 66, 112, 108, fill=T["surface"], stroke=T["border"], stroke_width=1.3, rx=8)
    s.text(312, 92, "Fresa Circular", size=12, weight=700, fill=T["ink"])
    s.text(312, 118, "Raio R = 10 cm", size=11, weight=600, fill=T["muted"])
    s.text(312, 140, "Quadrado", size=11, weight=600, fill=T["blueprint"])
    s.text(312, 158, "inscrito", size=11, weight=600, fill=T["blueprint"])
    return s.render()


def svg_corda_distancia() -> str:
    s = EditorialSvg(400, 240, "Circunferência de centro O e raio 13 cm com corda AB distante 5 cm do centro.", bg=T["bg"])
    cx, cy, R = 165.0, 120.0, 84.0
    # d = 5/13 * R
    d = (5.0 / 13.0) * R
    half_c = math.sqrt(R * R - d * d)
    A = (cx - half_c, cy + d)
    B = (cx + half_c, cy + d)
    M = (cx, cy + d)
    s.circle(cx, cy, R, fill=T["cyan_soft"], fill_opacity=0.35, stroke=T["ink"], stroke_width=2.3)
    s.line(A[0], A[1], B[0], B[1], stroke=T["ink"], stroke_width=2.5)
    s.line(cx, cy, M[0], M[1], stroke=T["amber"], stroke_width=2.0, dash="4 3")
    s.line(cx, cy, B[0], B[1], stroke=T["blueprint"], stroke_width=2.0)
    s.rect(M[0], M[1] - 10, 10, 10, fill="none", stroke=T["amber"], stroke_width=1.4)
    for p, lbl, dx, dy in [((cx, cy), "O", -14, -6), (A, "A", -14, 14), (B, "B", 14, 14), (M, "M", 0, 18)]:
        s.vertex(p[0], p[1])
        s.text(p[0] + dx, p[1] + dy, lbl, size=12, weight=700, fill=T["ink"])
    s.text(cx - 24, cy + d / 2 + 4, "5 cm", size=11, weight=700, fill=T["amber"])
    s.text(cx + half_c / 2 + 12, cy + d / 2 - 8, "13 cm", size=11, weight=700, fill=T["blueprint"])
    s.rect(274, 72, 112, 94, fill=T["surface"], stroke=T["border"], stroke_width=1.3, rx=8)
    s.text(330, 98, "Duto Circular", size=12, weight=700, fill=T["ink"])
    s.text(330, 122, "OM ⊥ AB", size=12, weight=700, fill=T["amber"])
    s.text(330, 146, "OB = 13 cm", size=11, weight=600, fill=T["blueprint"])
    return s.render()


def svg_chapa_otimizacao() -> str:
    s = EditorialSvg(420, 230, "Chapa retangular com dois compartimentos internos adjacentes cercados por 120 m de tela total.", bg=T["bg"])
    x0, y0, w, h = 64.0, 48.0, 292.0, 124.0
    s.rect(x0, y0, w, h, fill=T["circuit_soft"], fill_opacity=0.45, stroke=T["ink"], stroke_width=2.4)
    s.line(x0 + w / 2, y0, x0 + w / 2, y0 + h, stroke=T["circuit"], stroke_width=2.4)
    s.text(x0 + w / 4, y0 + h / 2 + 5, "Baia 1", size=13, weight=700, fill=T["ink"])
    s.text(x0 + 3 * w / 4, y0 + h / 2 + 5, "Baia 2", size=13, weight=700, fill=T["ink"])
    s.text(x0 - 20, y0 + h / 2 + 4, "x", size=14, weight=700, fill=T["blueprint"])
    s.text(x0 + w / 2 + 12, y0 + h / 2 + 24, "x", size=13, weight=700, fill=T["circuit"])
    s.text(x0 + w + 18, y0 + h / 2 + 4, "x", size=14, weight=700, fill=T["blueprint"])
    s.text(x0 + w / 2, y0 - 12, "y (comprimento total)", size=12, weight=700, fill=T["ink"])
    s.text(x0 + w / 2, y0 + h + 24, "Tela disponível: 3x + 2y = 120 m", size=12, weight=700, fill=T["muted"])
    return s.render()


def svg_triangulo_escada() -> str:
    s = EditorialSvg(380, 230, "Triângulo retângulo com cateto vertical 8 m, base horizontal 6 m e hipotenusa desconhecida.", bg=T["bg"])
    A = (86.0, 185.0)
    B = (240.0, 185.0)
    C = (86.0, 48.0)
    s.polygon([A, B, C], fill=T["amber_soft"], fill_opacity=0.45, stroke=T["ink"], stroke_width=2.4)
    s.rect(A[0], A[1] - 12, 12, 12, fill="none", stroke=T["ink"], stroke_width=1.4)
    for p, lbl, dx, dy in [(A, "B", -14, 14), (B, "C", 14, 14), (C, "A", -14, -4)]:
        s.vertex(p[0], p[1])
        s.text(p[0] + dx, p[1] + dy, lbl, size=13, weight=700, fill=T["ink"])
    s.text(56, 118, "8 m", size=13, weight=700, fill=T["ink"])
    s.text(163, 206, "6 m", size=13, weight=700, fill=T["ink"])
    s.text(184, 108, "AC = ?", size=13, weight=700, fill=T["amber"])
    s.text(308, 120, "Escora diagonal", size=12, weight=700, fill=T["muted"])
    return s.render()


FIGURES = {
    "omif-b8-01-quadrado-inscrito.svg": svg_quadrado_circulo,
    "omif-b8-04-corda-duto.svg": svg_corda_distancia,
    "omif-b8-08-baias-otimizacao.svg": svg_chapa_otimizacao,
    "omif-b8-16-escora-pitagoras.svg": svg_triangulo_escada,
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
        # 01 - Key A (multipla_escolha)
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q27",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "circunferência",
            "skill": "Aproveitamento de área de quadrado inscrito em disco circular.",
            "mech": "Diagonal do quadrado igual ao diâmetro do disco para calcular sobra circular.",
            "given": "Disco circular de raio 10 cm fresado até o maior quadrado inscrito.",
            "asked": "Superfície descartada em cm^2.",
            "inv": "Usinagem de tarugo cilíndrico em seção quadrada máxima.",
            "fig": ("omif-b8-01-quadrado-inscrito.svg", "Disco de raio 10 cm contendo quadrado inscrito de diagonal 20 cm.", "Corte quadrado máximo inscrito em disco de raio 10 cm."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "usinagem de seção quadrada em tarugo circular",
            "title": "Apara circular na usinagem de bloco quadrado",
            "stmt": "Partindo de uma chapa circular de latão com $10\\text{ cm}$ de raio, uma fresadora recorta o maior bloco quadrado possível inteiramente contido na chapa (inscrito na borda circular).\n\nQuanto mede a superfície total das quatro aparas metálicas descartadas, em $\\text{cm}^2$?",
            "opts": opt("$100\\pi - 200$", "$100\\pi - 100\\sqrt{2}$", "$100\\pi - 100$", "$200\\pi - 200$", "$50\\pi - 100$"),
            "ans": "A",
            "hint": "A diagonal do quadrado inscrito coincide com o diâmetro do disco ($20\\text{ cm}$), e a área de um quadrado de diagonal $d$ vale $\\frac{d^2}{2}$.",
            "sol": "A área do disco é $A_{\\text{disco}} = \\pi \\cdot 10^2 = 100\\pi\\text{ cm}^2$.\n\nA diagonal do quadrado inscrito mede $d = 2R = 20\\text{ cm}$. Logo, a área do quadrado é:\n\n$$A_{\\text{quad}} = \\frac{d^2}{2} = \\frac{20^2}{2} = 200\\text{ cm}^2$$\n\nSubtraindo, as quatro aparas totalizam $100\\pi - 200\\text{ cm}^2$.\n\nAlternativa correta: A.",
            "proof": "import sympy as sp\nres = sp.pi * 10**2 - sp.Rational(20**2, 2)\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 100*sp.pi-100*sp.sqrt(2), 100*sp.pi-100, 200*sp.pi-200, 50*sp.pi-100}) == 5\n",
            "exp": "-200 + 100*pi",
        },
        # 02 - Key D (multipla_escolha)
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q28",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "logica", "sub": "otimização discreta",
            "skill": "Otimização discreta com princípio da casa dos pombos.",
            "mech": "Cálculo do pior caso antes de garantir quantidade mínima de uma mesma cor.",
            "given": "Gaveta com resistores de 4 códigos de cor em quantidades conhecidas.",
            "asked": "Menor retirada às cegas que assegura 4 unidades de uma mesma cor.",
            "inv": "Retirada no escuro em organizador de bancada eletrônica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "princípio das gavetas em estoque de conectores",
            "title": "Saque mínimo garantido de crachás RFID por setor",
            "stmt": "Uma gaveta da recepção guarda crachás RFID sem visor externo, distribuídos por setor de acesso: $10$ do Almoxarifado, $8$ da Oficina, $6$ do Laboratório e $2$ da Diretoria. Sacando crachás às cegas para leitura, quantos crachás devem ser retirados, no mínimo, para assegurar com certeza absoluta pelo menos $4$ crachás vinculados ao mesmo setor?",
            "opts": opt("$10$", "$11$", "$13$", "$12$", "$14$"),
            "ans": "D",
            "hint": "Some o maior número possível de crachás que podem sair sem atingir $4$ de nenhum setor (esgotando os $2$ da Diretoria e parando em $3$ nos demais) e acrescente $1$.",
            "sol": "No cenário mais desfavorável sem alcançar $4$ crachás de um mesmo setor, retiram-se:\n\n- $3$ do Almoxarifado;\n- $3$ da Oficina;\n- $3$ do Laboratório;\n- $2$ da Diretoria (todos os disponíveis).\n\nIsso totaliza $3 + 3 + 3 + 2 = 11$ crachás. O $12^\\circ$ saque obrigatoriamente completa $4$ unidades de um dos três primeiros setores.\n\nAlternativa correta: D.",
            "proof": "worst = min(10, 3) + min(8, 3) + min(6, 3) + min(2, 3)\nres = worst + 1\nRESULT = str(res)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({10, 11, 13, res, 14}) == 5\n",
            "exp": "12",
        },
        # 03 - Key B (multipla_escolha)
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q29",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "algebra", "sub": "modelagem algébrica",
            "skill": "Modelagem de velocidade média harmônica em percurso de ida e volta.",
            "mech": "Uso de v_m = 2 v_1 v_2 / (v_1 + v_2) independente da distância.",
            "given": "Velocidades constantes distintas na ida e no retorno de um veículo autônomo.",
            "asked": "Velocidade escalar média no trajeto completo.",
            "inv": "Ciclo de transporte de robô AGV em corredor industrial.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "velocidade média de robô autônomo em corredor fabril",
            "title": "Velocidade média de robô autônomo em ida e volta",
            "stmt": "Um veículo guiado automaticamente (AGV) percorre um corredor retilíneo carregado a $12\\text{ km/h}$ na ida e retorna vazio pelo mesmo trajeto a $20\\text{ km/h}$.\n\nQual é a velocidade escalar média do AGV no percurso completo de ida e volta?",
            "opts": opt("$14{,}5\\text{ km/h}$", "$15{,}0\\text{ km/h}$", "$16{,}0\\text{ km/h}$", "$16{,}5\\text{ km/h}$", "$17{,}2\\text{ km/h}$"),
            "ans": "B",
            "hint": "A velocidade média em trechos de igual distância é a média harmônica: $v_m = \\frac{2 v_1 v_2}{v_1 + v_2}$.",
            "sol": "Sendo $d$ a extensão do corredor, o tempo total é $t = \\frac{d}{12} + \\frac{d}{20} = \\frac{8d}{60} = \\frac{2d}{15}\\text{ h}$.\n\nDividindo a distância total $2d$ pelo tempo total:\n\n$$v_m = \\frac{2d}{2d/15} = 15{,}0\\text{ km/h}$$\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nvm = Fraction(2 * 12 * 20, 12 + 20)\nRESULT = str(float(vm))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({14.5, float(vm), 16.0, 16.5, 17.2}) == 5\n",
            "exp": "15.0",
        },
        # 04 - Key E (multipla_escolha)
        {
            "ref": "omif:2019:1ª Fase:Ensino Médio Técnico:Q30",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "dificil", "topic": "geometria", "sub": "circunferência",
            "skill": "Relação pitagórica entre raio, distância ao centro e comprimento de corda.",
            "mech": "Meia corda igual a sqrt(R^2 - d^2) pela perpendicularidade do raio bissetor.",
            "given": "Raio interno de tubulação circular e afastamento de uma divisória plana ao centro.",
            "asked": "Largura total da divisória (comprimento da corda).",
            "inv": "Instalação de chapa divisória interna em duto cilíndrico.",
            "fig": ("omif-b8-04-corda-duto.svg", "Seção circular de raio 13 cm com corda AB a 5 cm do centro O.", "Seção transversal do duto com divisória plana AB."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de corda em seção transversal de duto",
            "title": "Largura de chapa divisória em duto circular",
            "stmt": "Na seção circular de um duto metálico de centro $O$ e raio interno $13\\text{ cm}$, instala-se uma chapa plana retilínea $AB$ cuja distância perpendicular ao centro $O$ mede $OM = 5\\text{ cm}$.\n\nQuanto mede a largura total da chapa $AB$, em centímetros?",
            "opts": opt("$12$", "$16$", "$18$", "$20$", "$24$"),
            "ans": "E",
            "hint": "O triângulo $OMB$ é retângulo em $M$, com hipotenusa $OB = 13\\text{ cm}$ e cateto $OM = 5\\text{ cm}$; lembre-se de dobrar $MB$ para achar $AB$.",
            "sol": "A perpendicular traçada do centro $O$ à corda $AB$ encontra-a em seu ponto médio $M$. Aplicando Pitágoras ao triângulo retângulo $OMB$:\n\n$$MB = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\text{ cm}$$\n\nLogo, a largura total da chapa é $AB = 2 \\cdot MB = 24\\text{ cm}$.\n\nAlternativa correta: E.",
            "proof": "import math\nmb = math.isqrt(13**2 - 5**2)\nab = 2 * mb\nRESULT = str(ab)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({12, 16, 18, 20, ab}) == 5\n",
            "exp": "24",
        },
        # 05 - DISSERTATIVA
        {
            "ref": "omif:2019:2ª Fase:Ensino Médio Técnico:Q01",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "padroes",
            "skill": "Análise de soma de progressão aritmética e restos em matriz espiral ou linha.",
            "mech": "Fórmula fechada para o último termo de cada linha triangular e localização de inteiro.",
            "given": "Distribuição de inteiros positivos em linhas onde a linha k contém k elementos.",
            "asked": "(a) Último termo da linha 12; (b) Linha e posição do código 100.",
            "inv": "Indexação triangular de pacotes de dados em buffer de memória.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "endereçamento triangular em buffer de pacotes",
            "title": "Endereçamento triangular de pacotes em buffer",
            "stmt": "Um buffer de memória organiza pacotes numerados consecutivamente a partir de $1$ em faixas sucessivas: a faixa $1$ guarda $1$ pacote ($1$), a faixa $2$ guarda $2$ pacotes ($2, 3$), a faixa $3$ guarda $3$ pacotes ($4, 5, 6$), e assim sucessivamente, alocando exatamente $k$ pacotes em ordem crescente na $k$-ésima faixa.\n\n(a) Determine o maior número armazenado na faixa $12$.\n\n(b) Identifique em qual faixa e em qual posição (da esquerda para a direita) fica armazenado o pacote de número $100$. Justifique.",
            "opts": [],
            "ans": "",
            "hint": "O último número da linha $k$ é o $k$-ésimo número triangular $T_k = \\frac{k(k+1)}{2}$.",
            "sol": "**(a)** Até o final da linha $k$, o total acumulado de pacotes é a soma dos $k$ primeiros inteiros positivos:\n\n$$T_k = 1 + 2 + \\dots + k = \\frac{k(k+1)}{2}$$\n\nPara $k = 12$, o maior número da linha $12$ é $T_{12} = \\frac{12 \\cdot 13}{2} = 78$.\n\n**(b)** Buscamos o menor inteiro $k$ tal que $T_k \\ge 100$:\n- $T_{13} = \\frac{13 \\cdot 14}{2} = 91 < 100$;\n- $T_{14} = \\frac{14 \\cdot 15}{2} = 105 \\ge 100$.\n\nPortanto, o pacote $100$ está na **linha $14$**. Como a linha $14$ inicia no número $91 + 1 = 92$, a posição de $100$ nessa linha é $100 - 91 = 9$ (ou seja, $9^{\\text{a}}$ posição da esquerda para a direita).\n\nConclusão: (a) $78$; (b) linha $14$, $9^{\\text{a}}$ posição.",
            "proof": "t12 = 12 * 13 // 2\nt13 = 13 * 14 // 2\nt14 = 14 * 15 // 2\nassert t13 < 100 <= t14\npos = 100 - t13\nRESULT = f'{t12}:L14:P{pos}'\n",
            "exp": "78:L14:P9",
        },
        # 06 - DISSERTATIVA
        {
            "ref": "omif:2019:2ª Fase:Ensino Médio Técnico:Q02",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "medio", "topic": "geometria", "sub": "geometria espacial",
            "skill": "Semelhança de cones circulares retos e volume de tronco de cone.",
            "mech": "Proporção linear de raios por semelhança e relação cúbica dos volumes.",
            "given": "Funil cônico de altura 18 cm e raio 9 cm preenchido até dois terços da altura.",
            "asked": "(a) Raio da superfície líquida; (b) Razão entre o volume preenchido e a capacidade total.",
            "inv": "Calibração de nível de fluído em funil cônico de laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "calibração volumétrica de funil cônico industrial",
            "title": "Nível e razão volumétrica em funil cônico",
            "stmt": "Um funil industrial tem formato de cone circular reto invertido (bico voltado para baixo) com profundidade interna $H = 18\\text{ cm}$ e raio da borda superior $R = 9\\text{ cm}$. Um fluido refrigerante é despejado até atingir altura $h = 12\\text{ cm}$, medida verticalmente desde o bico inferior.\n\n(a) Calcule o raio $r$ da superfície circular livre do fluido.\n\n(b) Determine a fração irredutível da capacidade total do funil que está ocupada pelo fluido, e o volume ocupado em termos de $\\pi$. Justifique.",
            "opts": [],
            "ans": "",
            "hint": "O cone formado pelo fluido é semelhante ao funil completo com razão linear $k = \\frac{h}{H} = \\frac{12}{18} = \\frac{2}{3}$.",
            "sol": "**(a)** Por semelhança de triângulos na seção meridiana do cone:\n\n$$\\frac{r}{R} = \\frac{h}{H} \\implies \\frac{r}{9} = \\frac{12}{18} = \\frac{2}{3} \\implies r = 6\\text{ cm}$$\n\n**(b)** Como a razão de semelhança linear é $k = \\frac{2}{3}$, a razão entre o volume preenchido e a capacidade total é:\n\n$$k^3 = \\left(\\frac{2}{3}\\right)^3 = \\frac{8}{27}$$\n\nO volume ocupado pelo fluido é:\n\n$$V_{\\text{fluido}} = \\frac{1}{3}\\pi r^2 h = \\frac{1}{3}\\pi \\cdot 6^2 \\cdot 12 = 144\\pi\\text{ cm}^3$$\n\nConclusão: (a) $r = 6\\text{ cm}$; (b) fração $\\frac{8}{27}$ e volume $144\\pi\\text{ cm}^3$.",
            "proof": "from fractions import Fraction\nr = Fraction(12, 18) * 9\nratio = Fraction(12, 18) ** 3\nvol_pi = Fraction(1, 3) * (r**2) * 12\nRESULT = f'{int(r)}:{ratio}:{int(vol_pi)}pi'\n",
            "exp": "6:8/27:144pi",
        },
        # 07 - DISSERTATIVA
        {
            "ref": "omif:2019:2ª Fase:Ensino Médio Técnico:Q03",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "combinatoria", "sub": "grafos e tabuleiros",
            "skill": "Teoria dos grafos básica: soma dos graus (lema do aperto de mãos) e contagem de arestas.",
            "mech": "Uso de sum deg(v) = 2|E| para validar existência de rede e contar enlaces.",
            "given": "Rede local de servidores com graus prescritos por nó.",
            "asked": "(a) Total de cabos em rede regular de 8 nós de grau 3; (b) Prova de impossibilidade de 7 nós todos de grau 3.",
            "inv": "Topologia física de enlaces em cluster de servidores técnicos.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "projeto de topologia de enlaces em cluster de servidores",
            "title": "Viabilidade topológica em cluster de servidores",
            "stmt": "Na montagem de um cluster de servidores, cada cabo de fibra liga exatamente dois servidores distintos, sem conexões duplas entre o mesmo par.\n\n(a) Se o cluster possuir $8$ servidores e cada servidor estiver conectado diretamente a exatamente $3$ outros servidores, quantos cabos de fibra serão necessários ao todo? Exiba um exemplo de conexão válida.\n\n(b) Demonstre que é matematicamente impossível montar um cluster com $7$ servidores em que cada um esteja conectado diretamente a exatamente $3$ outros servidores.",
            "opts": [],
            "ans": "",
            "hint": "Some a quantidade de extremidades de cabos em todos os servidores e lembre-se de que cada cabo possui exatamente $2$ extremidades.",
            "sol": "**(a)** Pelo Lema do Aperto de Mãos, a soma dos graus de todos os vértices é igual ao dobro do número de arestas (cabos): $2|E| = \\sum \\deg(v)$.\n\nCom $8$ servidores de grau $3$, temos $2|E| = 8 \\cdot 3 = 24 \\implies |E| = 12$ cabos.\n\nUm exemplo válido é dispor os $8$ servidores nos vértices de um cubo (as $12$ arestas do cubo conectam cada vértice a exatamente $3$ vizinhos).\n\n**(b)** Suponha por absurdo que existisse tal rede com $7$ servidores de grau $3$. A soma das extremidades de cabos seria $7 \\cdot 3 = 21$. Contudo, cada cabo contribui com exatamente $2$ extremidades, logo a soma deve ser obrigatoriamente um número par ($2|E|$). Como $21$ é ímpar, chegamos a uma contradição — a topologia é impossível.\n\nConclusão: (a) $12$ cabos; (b) impossível por paridade da soma dos graus.",
            "proof": "edges_8 = (8 * 3) // 2\nimpossible_7 = ((7 * 3) % 2 != 0)\nRESULT = f'{edges_8}:{impossible_7}'\n",
            "exp": "12:True",
        },
        # 08 - DISSERTATIVA
        {
            "ref": "omif:2019:2ª Fase:Ensino Médio Técnico:Q04",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "geometria", "sub": "áreas",
            "skill": "Otimização quadrática de área retangular com divisória interna sob perímetro fixo.",
            "mech": "Expressão da área A(x) = x(60 - 1.5x) a partir da restrição 3x + 2y = 120.",
            "given": "120 m de tela metálica para cercar duas baias retangulares contíguas iguais.",
            "asked": "(a) Área em função da largura x; (b) Dimensões ótimas e área máxima combinada.",
            "inv": "Cercamento de duas baias de testes de robótica externa.",
            "fig": ("omif-b8-08-baias-otimizacao.svg", "Retângulo dividido ao meio por uma parede interna paralela aos lados de medida x, com 3x + 2y = 120 m.", "Esquema das duas baias contíguas cercadas com 120 m de tela."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "otimização de área cercada para pista de robótica",
            "title": "Área máxima de duas baias de testes com tela fixa",
            "stmt": "Para delimitar duas baias retangulares contíguas de testes de robótica (como na figura, compartilhando uma divisória interna de comprimento $x$), uma escola técnica dispõe de exatamente $120\\text{ m}$ de tela metálica para erguer os três trechos verticais de medida $x$ e os dois trechos horizontais de medida total $y$.\n\n(a) Escreva a área total $A(x)$ das duas baias apenas em função de $x$, indicando o domínio válido.\n\n(b) Determine as dimensões $x$ e $y$ que maximizam a área total e calcule essa área máxima, em $\\text{m}^2$.",
            "opts": [],
            "ans": "",
            "hint": "Isole $y = \\frac{120 - 3x}{2}$ na restrição $3x + 2y = 120$, substitua em $A = x \\cdot y$ e ache o vértice da parábola resultante.",
            "sol": "**(a)** Da restrição de tela, $3x + 2y = 120 \\implies y = 60 - \\frac{3}{2}x$. Como $x > 0$ e $y > 0$, temos $0 < x < 40$. A área total vale:\n\n$$A(x) = x\\left(60 - \\frac{3}{2}x\\right) = -\\frac{3}{2}x^2 + 60x$$\n\n**(b)** A parábola tem concavidade para baixo ($a = -\\frac{3}{2} < 0$), atingindo seu máximo no vértice:\n\n$$x_v = -\\frac{60}{2 \\cdot (-3/2)} = \\frac{60}{3} = 20\\text{ m}$$\n\nSubstituindo, $y = 60 - \\frac{3}{2}(20) = 30\\text{ m}$, e a área máxima é:\n\n$$A_{\\text{máx}} = 20 \\cdot 30 = 600\\text{ m}^2$$\n\nConclusão: (a) $A(x) = -\\frac{3}{2}x^2 + 60x$ ($0 < x < 40$); (b) $x = 20\\text{ m}$, $y = 30\\text{ m}$ e $A_{\\text{máx}} = 600\\text{ m}^2$.",
            "proof": "import sympy as sp\nx = sp.Symbol('x')\nA = x * (60 - sp.Rational(3, 2)*x)\nxv = sp.solve(sp.diff(A, x), x)[0]\nyv = 60 - sp.Rational(3, 2)*xv\namax = A.subs(x, xv)\nRESULT = f'{xv}:{yv}:{amax}'\n",
            "exp": "20:30:600",
        },
        # 09 - DISSERTATIVA
        {
            "ref": "omif:2019:2ª Fase:Ensino Médio Técnico:Q05",
            "phase": "2ª Fase", "type": "dissertativa", "diff": "dificil", "topic": "geometria", "sub": "circunferência",
            "skill": "Propriedades angulares de cordas subtendendo arco semicircular.",
            "mech": "Ortogonalidade inscrita em semicírculo associada a trigonometria de 30 graus.",
            "given": "Corda máxima de aro circular de 10 cm de raio e ponto periférico sob abertura de 30 graus.",
            "asked": "Justificativa do ângulo reto, medidas das duas cordas menores e superfície do polígono.",
            "inv": "Calibração óptica em anel periférico de sensores.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "calibração angular em anel circular de sensores",
            "title": "Geometria de fotodiodo em aro circular de calibração",
            "stmt": "Em um aro circular de calibração óptica de centro $O$ e raio $10\\text{ cm}$, os pontos $A$ e $B$ são diametralmente opostos. Um fotodiodo $C$ é fixado sobre a borda do aro formando abertura angular $\\angle CAB = 30^\\circ$.\n\n(a) Justifique por que $\\angle ACB = 90^\\circ$ e determine as medidas exatas das cordas $BC$ e $AC$, em centímetros.\n\n(b) Calcule a superfície exata do polígono triangular $ABC$, em $\\text{cm}^2$.",
            "opts": [],
            "ans": "",
            "hint": "O ângulo inscrito que subtende um diâmetro mede metade do arco de $180^\\circ$; depois use as razões do triângulo $30^\\circ\\text{--}60^\\circ\\text{--}90^\\circ$.",
            "sol": "**(a)** Como $AB$ é diâmetro, o arco $AB$ mede $180^\\circ$. Pelo teorema do ângulo inscrito, $\\angle ACB = \\frac{180^\\circ}{2} = 90^\\circ$, logo o triângulo $ABC$ é retângulo em $C$ com hipotenusa $AB = 2 \\cdot 10 = 20\\text{ cm}$.\n\nComo $\\angle CAB = 30^\\circ$:\n\n$$BC = AB \\cdot \\sin 30^\\circ = 20 \\cdot \\frac{1}{2} = 10\\text{ cm}$$\n\n$$AC = AB \\cdot \\cos 30^\\circ = 20 \\cdot \\frac{\\sqrt{3}}{2} = 10\\sqrt{3}\\text{ cm}$$\n\n**(b)** A área do triângulo retângulo $ABC$ é:\n\n$$\\text{Área}(ABC) = \\frac{BC \\cdot AC}{2} = \\frac{10 \\cdot 10\\sqrt{3}}{2} = 50\\sqrt{3}\\text{ cm}^2$$\n\nConclusão: (a) $BC = 10\\text{ cm}$ e $AC = 10\\sqrt{3}\\text{ cm}$; (b) $50\\sqrt{3}\\text{ cm}^2$.",
            "proof": "import sympy as sp\nbc = 20 * sp.sin(sp.pi/6)\nac = 20 * sp.cos(sp.pi/6)\narea = sp.simplify(bc * ac / 2)\nRESULT = f'{bc}:{ac}:{area}'\n",
            "exp": "10:10*sqrt(3):50*sqrt(3)",
        },
        # 10 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q01",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "algebra", "sub": "média aritmética",
            "skill": "Média ponderada de notas técnicas com pesos distintos.",
            "mech": "Cálculo da nota necessária na avaliação final para atingir média-alvo.",
            "given": "Pesos 2, 3 e 5 de três avaliações e notas das duas primeiras.",
            "asked": "Nota mínima na terceira avaliação para média ponderada 7,0.",
            "inv": "Avaliação de desempenho em disciplina técnica de laboratório.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo de nota mínima em módulo de laboratório",
            "title": "Nota mínima em avaliação ponderada de laboratório",
            "stmt": "Em um curso técnico, a média final de uma disciplina é a média ponderada de três etapas: teoria (peso $2$), prática de bancada (peso $3$) e projeto integrador (peso $5$). Uma estudante obteve $6{,}0$ na teoria e $7{,}0$ na prática.\n\nQual é a menor nota que ela precisa obter no projeto integrador para alcançar média final igual a $7{,}3$?",
            "opts": opt("$7{,}4$", "$7{,}6$", "$8{,}0$", "$8{,}2$", "$8{,}5$"),
            "ans": "C",
            "hint": "Como a soma dos pesos é $10$, a soma ponderada total precisa atingir $73$; subtraia $2 \\cdot 6{,}0 + 3 \\cdot 7{,}0$ e divida por $5$.",
            "sol": "A soma dos pesos é $2 + 3 + 5 = 10$. Para atingir média $7{,}3$, é necessário:\n\n$$\\frac{2(6{,}0) + 3(7{,}0) + 5x}{10} = 7{,}3 \\implies 12 + 21 + 5x = 73 \\implies 5x = 40 \\implies x = 8{,}0$$\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\nx = (Fraction(73, 1) - (2*6 + 3*7)) / 5\nRESULT = str(float(x))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({7.4, 7.6, float(x), 8.2, 8.5}) == 5\n",
            "exp": "8.0",
        },
        # 11 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q02",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "geometria", "sub": "geometria espacial",
            "skill": "Cálculo de área total de superfície de paralelepípedo sem tampa.",
            "mech": "Soma da base retangular com as quatro faces laterais.",
            "given": "Dimensões internas de uma caixa metálica aberta no topo.",
            "asked": "Superfície total de chapa metálica necessária.",
            "inv": "Fabricação de bandeja retangular de aço galvanizado.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "fabricação de bandeja metálica sem tampa",
            "title": "Chapa metálica para bandeja retangular sem tampa",
            "stmt": "Em uma oficina de funilaria, fabrica-se uma bandeja retangular aberta na face superior (sem tampa) com base de $40\\text{ cm}$ por $25\\text{ cm}$ e altura lateral de $10\\text{ cm}$.\n\nDesprezando dobras e perdas de corte, quantos $\\text{cm}^2$ de chapa metálica compõem essa bandeja?",
            "opts": opt("$2\\,300$", "$2\\,500$", "$2\\,800$", "$3\\,300$", "$10\\,000$"),
            "ans": "A",
            "hint": "Some a área do fundo ($40 \\cdot 25$) com as áreas das quatro paredes laterais: $2(40 \\cdot 10 + 25 \\cdot 10)$.",
            "sol": "A bandeja possui $1$ fundo e $4$ paredes laterais:\n\n- Fundo: $40 \\cdot 25 = 1\\,000\\text{ cm}^2$;\n- Duas laterais maiores: $2 \\cdot (40 \\cdot 10) = 800\\text{ cm}^2$;\n- Duas laterais menores: $2 \\cdot (25 \\cdot 10) = 500\\text{ cm}^2$.\n\nTotal de chapa: $1\\,000 + 800 + 500 = 2\\,300\\text{ cm}^2$.\n\nAlternativa correta: A.",
            "proof": "area = 40*25 + 2*(40*10 + 25*10)\nRESULT = str(area)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({area, 2500, 2800, 3300, 10000}) == 5\n",
            "exp": "2300",
        },
        # 12 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q03",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "sistema decimal e algarismos",
            "skill": "Dedução de dígitos em criptoaritmética simples.",
            "mech": "Análise posicional de soma vertical de inteiros com letras distintas.",
            "given": "Equação posicional AB + BA = 132 com A > B e A - B = 4.",
            "asked": "Valor do inteiro de dois dígitos AB.",
            "inv": "Decodificação de par de bytes decimais em barramento serial.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "decodificação de par decimal em barramento serial",
            "title": "Decodificação de código decimal em barramento",
            "stmt": "Em um protocolo didático, $X$ e $Y$ representam dígitos decimais distintos tais que o inteiro de dois dígitos $XY$ somado ao seu reverso $YX$ produz $132$. Sabe-se ainda que $X$ supera $Y$ em exatamente $4$ unidades.\n\nQual é o inteiro representado por $XY$?",
            "opts": opt("$62$", "$73$", "$75$", "$82$", "$84$"),
            "ans": "E",
            "hint": "Escreva $(10X + Y) + (10Y + X) = 11(X + Y) = 132$ para achar $X + Y$, e combine com $X - Y = 4$.",
            "sol": "Temos $11(X + Y) = 132 \\implies X + Y = 12$.\n\nComo $X - Y = 4$, somando as duas equações obtemos $2X = 16 \\implies X = 8$, e logo $Y = 4$. Assim, o código $XY$ é $84$.\n\nAlternativa correta: E.",
            "proof": "sols = [10*x+y for x in range(1,10) for y in range(10) if (10*x+y)+(10*y+x)==132 and x-y==4]\nassert len(sols) == 1\nRESULT = str(sols[0])\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({62, 73, 75, 82, sols[0]}) == 5\n",
            "exp": "84",
        },
        # 13 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q04",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "combinatoria", "sub": "permutações e combinações",
            "skill": "Permutação com bloco obrigatório de elementos adjacentes.",
            "mech": "Agrupamento de dois itens inseparáveis como bloco único com 2 ordens internas.",
            "given": "Fila de 5 equipamentos onde dois módulos específicos devem ficar lado a lado.",
            "asked": "Total de arranjos lineares válidos.",
            "inv": "Disposição em rack técnico de 5 módulos de instrumentação.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "organização de módulos adjacentes em rack técnico",
            "title": "Disposição de módulos inseparáveis em rack",
            "stmt": "Cinco módulos distintos de instrumentação — osciloscópio, fonte, gerador, multímetro e analisador — serão alinhados em uma prateleira horizontal. Por causa de um cabo curto de sincronismo, o osciloscópio e o gerador precisam ficar obrigatoriamente lado a lado.\n\nQuantos alinhamentos diferentes respeitam essa exigência?",
            "opts": opt("$24$", "$48$", "$60$", "$96$", "$120$"),
            "ans": "B",
            "hint": "Trate o par (osciloscópio, gerador) como um único bloco: permute $4$ blocos e multiplique por $2$ pelas trocas internas do par.",
            "sol": "Agrupando osciloscópio e gerador em um único bloco, passamos a ter $4$ elementos para permutar em fila, o que dá $4! = 24$ ordens.\n\nDentro do bloco, os dois equipamentos podem trocar de lado entre si de $2! = 2$ formas. Logo, há $24 \\cdot 2 = 48$ alinhamentos possíveis.\n\nAlternativa correta: B.",
            "proof": "import math\nres = math.factorial(4) * 2\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({24, res, 60, 96, 120}) == 5\n",
            "exp": "48",
        },
        # 14 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q05",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "algebra", "sub": "proporcao",
            "skill": "Regra de três composta com grandezas diretas e inversas.",
            "mech": "Proporcionalidade entre número de impressoras, horas diárias e peças produzidas.",
            "given": "Produção de 6 impressoras em 4 dias operando 5 horas por dia.",
            "asked": "Dias necessários para 8 impressoras operando 6 horas por dia atingirem produção dobrada.",
            "inv": "Planejamento de produção em fazenda de impressoras 3D.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "monitoramento de consumo elétrico em estufa hidropônica",
            "title": "Consumo elétrico de bombas em estufa hidropônica",
            "stmt": "Em uma estufa hidropônica, $6$ bombas de recirculação idênticas, ligadas $5\\text{ horas}$ por dia, consomem $300\\text{ kWh}$ de energia elétrica ao longo de $4\\text{ dias}$.\n\nMantendo o mesmo consumo horário por bomba, após quantos dias $8$ dessas bombas, ligadas $6\\text{ horas}$ por dia, registrarão um gasto acumulado de $600\\text{ kWh}$?",
            "opts": opt("$3$", "$4$", "$4{,}5$", "$5$", "$6$"),
            "ans": "D",
            "hint": "Determine o gasto por hora de uma única bomba ($\\frac{300}{6 \\cdot 5 \\cdot 4}$) e divida $600\\text{ kWh}$ pelo gasto diário de $8$ bombas operando $6\\text{ h}$.",
            "sol": "No primeiro regime, somam-se $6 \\cdot 5 \\cdot 4 = 120\\text{ horas-bomba}$ para $300\\text{ kWh}$, logo cada bomba consome $\\frac{300}{120} = 2{,}5\\text{ kWh}$ por hora.\n\nPara atingir $600\\text{ kWh}$, são necessárias $\\frac{600}{2{,}5} = 240\\text{ horas-bomba}$. Como $8$ bombas operando $6\\text{ h/dia}$ consomem $48\\text{ horas-bomba/dia}$, o tempo necessário é:\n\n$$d = \\frac{240}{48} = 5\\text{ dias}$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nrate = Fraction(300, 6 * 5 * 4)\ndays = Fraction(600, rate * 8 * 6)\nRESULT = str(int(days))\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({3, 4, 4.5, int(days), 6}) == 5\n",
            "exp": "5",
        },
        # 15 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q06",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "combinatoria", "sub": "princípio fundamental da contagem",
            "skill": "Princípio multiplicativo em roteamento por etapas sequenciais.",
            "mech": "Produto das opções de enlace em três saltos de rede.",
            "given": "Quantidades de rotas entre servidor A, roteador B, switch C e terminal D.",
            "asked": "Total de caminhos distintos de A até D passando por B e C.",
            "inv": "Roteamento em topologia de rede local em estágios.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "caminhos de roteamento entre equipamentos de rede",
            "title": "Rotas distintas entre servidor e terminal de rede",
            "stmt": "Na topologia de um campus técnico, existem $4$ enlaces independentes ligando o servidor $A$ ao roteador $B$, $3$ enlaces ligando $B$ ao switch $C$, e $5$ enlaces ligando $C$ ao terminal $D$.\n\nQuantos caminhos distintos um pacote de dados pode percorrer de $A$ até $D$, passando obrigatoriamente por $B$ e por $C$ nessa sequência?",
            "opts": opt("$12$", "$35$", "$60$", "$72$", "$120$"),
            "ans": "C",
            "hint": "Multiplique o número de enlaces disponíveis em cada um dos três trechos consecutivos.",
            "sol": "Como as escolhas em cada salto são independentes, pelo Princípio Fundamental da Contagem existem:\n\n$$4 \\cdot 3 \\cdot 5 = 60\\text{ caminhos distintos}$$\n\nAlternativa correta: C.",
            "proof": "res = 4 * 3 * 5\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({12, 35, res, 72, 120}) == 5\n",
            "exp": "60",
        },
        # 16 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q07",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "geometria", "sub": "teorema-de-pitagoras",
            "skill": "Aplicação direta do Teorema de Pitágoras com terna 6-8-10.",
            "mech": "Cálculo da hipotenusa de escora estrutural a partir de catetos ortogonais.",
            "given": "Altura vertical de parede 8 m e afastamento horizontal da base 6 m.",
            "asked": "Extensão da escora diagonal de aço.",
            "inv": "Travamento diagonal de andaime metálico em obra técnica.",
            "fig": ("omif-b8-16-escora-pitagoras.svg", "Triângulo retângulo ABC com altura vertical AB de 8 m e base horizontal BC de 6 m.", "Esquema da escora diagonal AC no andaime."),
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "dimensionamento de escora diagonal em andaime",
            "title": "Comprimento de escora diagonal em andaime",
            "stmt": "Para estabilizar uma estrutura vertical de $8\\text{ m}$ de altura apoiada perpendicularmente em solo plano, instala-se uma escora retilínea de aço $AC$ ligando o topo $A$ a um ponto de ancoragem $C$ situado a $6\\text{ m}$ da base $B$.\n\nQuantos metros mede a escora diagonal $AC$?",
            "opts": opt("$7$", "$8{,}5$", "$9$", "$9{,}5$", "$10$"),
            "ans": "E",
            "hint": "O triângulo $ABC$ é retângulo em $B$; aplique $AC^2 = AB^2 + BC^2$.",
            "sol": "Pelo Teorema de Pitágoras:\n\n$$AC = \\sqrt{8^2 + 6^2} = \\sqrt{64 + 36} = \\sqrt{100} = 10\\text{ m}$$\n\nAlternativa correta: E.",
            "proof": "import math\nac = math.isqrt(8**2 + 6**2)\nRESULT = str(ac)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({7, 8.5, 9, 9.5, ac}) == 5\n",
            "exp": "10",
        },
        # 17 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q08",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "geometria", "sub": "desigualdades",
            "skill": "Aplicação da desigualdade triangular para determinar comprimentos inteiros admissíveis.",
            "mech": "Restrição |a - b| < c < a + b para formação de triângulo não degenerado.",
            "given": "Duas barras rígidas de 7 dm e 11 dm para fechar um quadro triangular.",
            "asked": "Quantidade de medidas inteiras possíveis para a terceira barra.",
            "inv": "Seleção de barra de fechamento em serralheria técnica.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "montagem de quadro triangular em serralheria",
            "title": "Medidas inteiras válidas em quadro triangular",
            "stmt": "Em uma serralheria, duas barras metálicas rígidas de $7\\text{ dm}$ e $11\\text{ dm}$ serão soldadas nas extremidades junto a uma terceira barra de medida inteira $L$ (em decímetros) para formar um triângulo rígido não degenerado.\n\nQuantos valores inteiros distintos $L$ pode assumir?",
            "opts": opt("$13$", "$14$", "$15$", "$17$", "$18$"),
            "ans": "A",
            "hint": "Pela desigualdade triangular, $L$ deve satisfazer $11 - 7 < L < 11 + 7$.",
            "sol": "Para que as três barras formem um triângulo, é necessário e suficiente que:\n\n$$11 - 7 < L < 11 + 7 \\implies 4 < L < 18$$\n\nOs inteiros estritamente entre $4$ e $18$ vão de $5$ até $17$, totalizando $17 - 5 + 1 = 13$ valores possíveis.\n\nAlternativa correta: A.",
            "proof": "vals = [L for L in range(1, 30) if 7 + 11 > L and 7 + L > 11 and 11 + L > 7]\nres = len(vals)\nRESULT = str(res)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({res, 14, 15, 17, 18}) == 5\n",
            "exp": "13",
        },
        # 18 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q09",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "algebra", "sub": "razões, frações e porcentagem",
            "skill": "Aumentos e descontos percentuais sucessivos sobre valor base.",
            "mech": "Composição multiplicativa (1 + 0,20)(1 - 0,20) = 0,96.",
            "given": "Preço de componente eletrônico após reajuste positivo de 20% e desconto posterior de 20%.",
            "asked": "Variação percentual líquida em relação ao valor inicial.",
            "inv": "Orçamento de insumos em compras de laboratório técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "variação percentual em cotação de componentes",
            "title": "Reajuste e desconto sucessivos em cotação técnica",
            "stmt": "O preço unitário de um sensor óptico sofreu um aumento de $20\\%$ em janeiro e, em fevereiro, recebeu um desconto promocional de $20\\%$ sobre o novo valor.\n\nComparando o preço de fevereiro com o preço original anterior a janeiro, houve:",
            "opts": opt("aumento de $4\\%$", "aumento de $2\\%$", "manutenção do preço original", "redução de $4\\%$", "redução de $6\\%$"),
            "ans": "D",
            "hint": "Multiplique o preço original $P$ por $1{,}20$ e depois por $0{,}80$.",
            "sol": "Chamando o preço original de $P$, após o aumento de $20\\%$ ele passa a $1{,}20P$. Com o desconto posterior de $20\\%$, torna-se:\n\n$$1{,}20P \\cdot 0{,}80 = 0{,}96P$$\n\nIsso representa uma redução líquida de $4\\%$ em relação ao preço original.\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nf = Fraction(120, 100) * Fraction(80, 100)\ndelta = int((f - 1) * 100)\nRESULT = f'{delta}%'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'+4%', '+2%', '0%', RESULT, '-6%'}) == 5\n",
            "exp": "-4%",
        },
        # 19 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q10",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "facil", "topic": "teoria-dos-numeros", "sub": "divisibilidade",
            "skill": "Resto de potência em aritmética modular por redução de base.",
            "mech": "Redução da base módulo 7 para simplificar congruência.",
            "given": "Expressão 15^40 na aritmética módulo 7.",
            "asked": "Resto exato na divisão por 7.",
            "inv": "Agendamento cíclico semanal de backup automatizado.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "cálculo modular de ciclo semanal de backup",
            "title": "Resto modular em ciclo semanal de servidor",
            "stmt": "Um algoritmo de escalonamento calcula o resto da divisão de $15^{40} + 3$ por $7$ para definir o dia da semana de uma rotina de manutenção.\n\nQual resto esse cálculo produz?",
            "opts": opt("$1$", "$4$", "$3$", "$5$", "$6$"),
            "ans": "B",
            "hint": "Note que $15 = 2 \\cdot 7 + 1$, portanto $15 \\equiv 1 \\pmod{7}$, o que simplifica imediatamente $15^{40} \\pmod{7}$.",
            "sol": "Como $15 = 14 + 1 \\equiv 1 \\pmod{7}$, temos:\n\n$$15^{40} + 3 \\equiv 1^{40} + 3 = 1 + 3 = 4 \\pmod{7}$$\n\nPortanto, o resto na divisão por $7$ é $4$.\n\nAlternativa correta: B.",
            "proof": "res = (pow(15, 40, 7) + 3) % 7\nRESULT = str(res)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({1, res, 3, 5, 6}) == 5\n",
            "exp": "4",
        },
        # 20 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q11",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "combinatoria", "sub": "permutações e combinações",
            "skill": "Contagem de anagramas de código técnico com repetição de símbolos.",
            "mech": "Permutação com elementos repetidos n! / (a! b!).",
            "given": "Sequência de 6 sinais composta por 3 pulsos 'H', 2 pulsos 'L' e 1 pulso 'X'.",
            "asked": "Total de palavras de controle distintas possíveis.",
            "inv": "Codificação de quadros de sinalização em barramento digital.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "codificação de pulsos em barramento digital",
            "title": "Palavras de controle em barramento de sinais",
            "stmt": "Um barramento digital transmite quadros de $6$ símbolos contendo exatamente três sinais `H`, dois sinais `L` e um sinal `X`, em qualquer ordem.\n\nQuantos quadros distintos de $6$ símbolos podem ser transmitidos?",
            "opts": opt("$30$", "$45$", "$60$", "$90$", "$120$"),
            "ans": "C",
            "hint": "Use a fórmula de permutação com repetição: $\\frac{6!}{3! \\cdot 2! \\cdot 1!}$.",
            "sol": "O total de permutações de $6$ símbolos com repetições de $3$ e $2$ elementos idênticos é:\n\n$$\\frac{6!}{3! \\cdot 2! \\cdot 1!} = \\frac{720}{6 \\cdot 2} = 60$$\n\nAlternativa correta: C.",
            "proof": "import math\nres = math.factorial(6) // (math.factorial(3) * math.factorial(2))\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({30, 45, res, 90, 120}) == 5\n",
            "exp": "60",
        },
        # 21 - Key A (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q12",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "geometria", "sub": "trigonometria",
            "skill": "Relação fundamental da trigonometria para ângulo agudo.",
            "mech": "Uso de sen^2 + cos^2 = 1 para obter cosseno e tangente a partir do seno.",
            "given": "Seno de um ângulo agudo de inclinação igual a 5/13.",
            "asked": "Valor exato da tangente desse ângulo.",
            "inv": "Inclinação de painel solar ajustável em telhado técnico.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "ajuste de inclinação trigonométrica de painel solar",
            "title": "Tangente de inclinação em suporte fotovoltaico",
            "stmt": "O suporte articulado de um painel fotovoltaico forma um ângulo agudo $\\theta$ com a laje horizontal tal que $\\sin \\theta = \\frac{5}{13}$.\n\nDetermine a razão fracionária correspondente a $\\tan \\theta$.",
            "opts": opt("$\\frac{5}{12}$", "$\\frac{12}{13}$", "$\\frac{12}{5}$", "$\\frac{5}{8}$", "$\\frac{8}{13}$"),
            "ans": "A",
            "hint": "Use $\\cos \\theta = \\sqrt{1 - \\sin^2 \\theta}$ (pois $\\theta$ é agudo) e depois calcule $\\tan \\theta = \\frac{\\sin \\theta}{\\cos \\theta}$.",
            "sol": "Como $\\theta$ é agudo, $\\cos \\theta > 0$ e:\n\n$$\\cos \\theta = \\sqrt{1 - \\left(\\frac{5}{13}\\right)^2} = \\sqrt{1 - \\frac{25}{169}} = \\sqrt{\\frac{144}{169}} = \\frac{12}{13}$$\n\nPortanto:\n\n$$\\tan \\theta = \\frac{\\sin \\theta}{\\cos \\theta} = \\frac{5/13}{12/13} = \\frac{5}{12}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nsin_t = Fraction(5, 13)\ncos_t = Fraction(12, 13)\nassert sin_t**2 + cos_t**2 == 1\ntan_t = sin_t / cos_t\nRESULT = str(tan_t)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({tan_t, Fraction(12,13), Fraction(12,5), Fraction(5,8), Fraction(8,13)}) == 5\n",
            "exp": "5/12",
        },
        # 22 - Key E (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q13",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "geometria", "sub": "unidades-de-medida",
            "skill": "Conversão de volume entre metros cúbicos e litros em reservatório prismático.",
            "mech": "Cálculo de volume em m^3 e multiplicação por 1000 para obter litros.",
            "given": "Tanque retangular com dimensões em metros preenchido até 80% da altura.",
            "asked": "Volume de água armazenado em litros.",
            "inv": "Cisterna técnica de captação pluvial em oficina.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "medição de volume em cisterna técnica de água pluvial",
            "title": "Capacidade em litros de cisterna técnica",
            "stmt": "Uma cisterna retangular de captação pluvial possui medidas internas de $2{,}5\\text{ m}$ de comprimento, $2{,}0\\text{ m}$ de largura e $1{,}5\\text{ m}$ de altura. Após uma chuva intensa, o nível da água atingiu exatamente $80\\%$ da altura interna.\n\nQuantos litros de água ficaram armazenados na cisterna?",
            "opts": opt("$4\\,800$", "$5\\,000$", "$5\\,400$", "$5\\,600$", "$6\\,000$"),
            "ans": "E",
            "hint": "Calcule o volume total em $\\text{m}^3$, multiplique por $0{,}80$ e lembre-se de que $1\\text{ m}^3 = 1\\,000\\text{ L}$.",
            "sol": "O volume total da cisterna é $V_{\\text{total}} = 2{,}5 \\cdot 2{,}0 \\cdot 1{,}5 = 7{,}5\\text{ m}^3$.\n\nCom $80\\%$ de preenchimento, o volume de água é:\n\n$$V_{\\text{água}} = 0{,}80 \\cdot 7{,}5 = 6{,}0\\text{ m}^3 = 6\\,000\\text{ L}$$\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nv_m3 = Fraction(25,10) * 2 * Fraction(15,10) * Fraction(8,10)\nliters = int(v_m3 * 1000)\nRESULT = str(liters)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({4800, 5000, 5400, 5600, liters}) == 5\n",
            "exp": "6000",
        },
        # 23 - Key D (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q14",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "divisores",
            "skill": "Contagem de divisores positivos pares a partir da fatoração prima.",
            "mech": "Restrição do expoente do fator 2 ser ao menos 1 na fórmula de divisores.",
            "given": "Inteiro 360 fatorado em primos.",
            "asked": "Quantidade de divisores positivos de 360 que são pares.",
            "inv": "Partições simétricas de ciclos em motor de passo de 360 pulsos.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "divisores pares de pulsos em motor de passo",
            "title": "Divisores pares em controle de motor de passo",
            "stmt": "Um motor de passo completa uma volta exata em $360$ micropulsos. Para programar paradas simétricas com número par de micropulsos por passo, um técnico precisa contabilizar quantos divisores positivos de $360$ deixam resto zero na divisão por $2$.\n\nIndique essa contagem.",
            "opts": opt("$12$", "$15$", "$16$", "$18$", "$24$"),
            "ans": "D",
            "hint": "Fatore $360 = 2^3 \\cdot 3^2 \\cdot 5^1$: um divisor par deve usar expoente $1, 2$ ou $3$ no fator $2$, enquanto os demais expoentes variam livremente.",
            "sol": "A fatoração prima é $360 = 2^3 \\cdot 3^2 \\cdot 5^1$.\n\nTodo divisor positivo de $360$ tem a forma $2^a \\cdot 3^b \\cdot 5^c$, com $0 \\le a \\le 3$, $0 \\le b \\le 2$ e $0 \\le c \\le 1$. Para que seja par, exigimos $a \\in \\{1, 2, 3\\}$ ($3$ escolhas), enquanto $b$ tem $3$ escolhas e $c$ tem $2$ escolhas.\n\nPortanto, há $3 \\cdot 3 \\cdot 2 = 18$ divisores positivos pares.\n\nAlternativa correta: D.",
            "proof": "res = sum(1 for d in range(1, 361) if 360 % d == 0 and d % 2 == 0)\nRESULT = str(res)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({12, 15, 16, res, 24}) == 5\n",
            "exp": "18",
        },
        # 24 - Key B (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q15",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "probabilidade-estatistica", "sub": "probabilidade",
            "skill": "Probabilidade de escolha de par de mesma categoria sem reposição.",
            "mech": "Soma de combinações homogêneas dividida pelo total de pares.",
            "given": "Caixa com 5 cabos HDMI e 4 cabos USB-C, retirada simultânea de 2 cabos.",
            "asked": "Probabilidade de ambos os cabos retirados serem do mesmo tipo.",
            "inv": "Seleção aleatória de cabos em maleta de manutenção audiovisual.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "sorteio de cabos de mesmo padrão em maleta técnica",
            "title": "Retirada de dois cabos de mesmo padrão",
            "stmt": "Em uma mochila de manutenção técnica há $5$ cabos HDMI e $4$ cabos USB-C, todos enrolados de modo idêntico. Retirando $2$ cabos simultaneamente sem olhar, qual é a chance de ambos pertencerem ao mesmo padrão?",
            "opts": opt("$\\frac{5}{12}$", "$\\frac{4}{9}$", "$\\frac{1}{2}$", "$\\frac{5}{9}$", "$\\frac{7}{12}$"),
            "ans": "B",
            "hint": "Some $\\binom{5}{2}$ (dois HDMI) com $\\binom{4}{2}$ (dois USB-C) e divida por $\\binom{9}{2}$.",
            "sol": "O total de pares possíveis dentre $9$ cabos é $\\binom{9}{2} = 36$.\n\nOs pares do mesmo padrão são:\n- dois HDMI: $\\binom{5}{2} = 10$;\n- dois USB-C: $\\binom{4}{2} = 6$.\n\nLogo, a probabilidade é $\\frac{10 + 6}{36} = \\frac{16}{36} = \\frac{4}{9}$.\n\nAlternativa correta: B.",
            "proof": "from math import comb\nfrom fractions import Fraction\np = Fraction(comb(5, 2) + comb(4, 2), comb(9, 2))\nRESULT = str(p)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({Fraction(5,12), p, Fraction(1,2), Fraction(5,9), Fraction(7,12)}) == 5\n",
            "exp": "4/9",
        },
        # 25 - Key C (multipla_escolha)
        {
            "ref": "omif:2018:1ª Fase:Ensino Médio Técnico:Q16",
            "phase": "1ª Fase", "type": "multipla_escolha", "diff": "medio", "topic": "teoria-dos-numeros", "sub": "sistema decimal e algarismos",
            "skill": "Apuração posicional da frequência de certo símbolo decimal num bloco contínuo.",
            "mech": "Separação analítica entre casa decimal inferior e casa decimal superior até cem.",
            "given": "Rotulagem unitária crescente de 1 até 100 em compartimentos técnicos.",
            "asked": "Frequência acumulada do símbolo sete nas gravações.",
            "inv": "Produção de plaquetas metálicas para organizador de oficina.",
            "fig": None,
            "ctx_dom": "omif_tecnico_aplicado", "ctx_scen": "contagem de dígitos em etiquetagem de gaveteiro",
            "title": "Frequência do algarismo 4 em manual técnico",
            "stmt": "Um manual de operação de torneamento CNC possui $150$ páginas paginadas continuamente de $1$ até $150$.\n\nQual é o total de aparições do dígito $4$ na paginação completa desse manual?",
            "opts": opt("$25$", "$30$", "$35$", "$36$", "$40$"),
            "ans": "C",
            "hint": "Conte separadamente as aparições do $4$ na ordem das unidades ($4, 14, \\dots, 144$) e na ordem das dezenas ($40\\text{--}49$ e $140\\text{--}149$).",
            "sol": "Separando por ordem posicional entre $1$ e $150$:\n\n- Ordem das unidades ($4, 14, 24, \\dots, 144$): $15$ ocorrências;\n- Ordem das dezenas ($40$ a $49$, e $140$ a $149$): $10 + 10 = 20$ ocorrências;\n- Ordem das centenas: nenhuma (vai só até $150$).\n\nSomando as posições, o algarismo $4$ figura $15 + 20 = 35$ vezes.\n\nAlternativa correta: C.",
            "proof": "res = sum(str(k).count('4') for k in range(1, 151))\nRESULT = str(res)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({25, 30, res, 36, 40}) == 5\n",
            "exp": "35",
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
