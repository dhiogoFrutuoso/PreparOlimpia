"""Constrói o Lote `cactus_b2` (25 questões inéditas + 25 Fichas Abstratas + 7 SVGs coloridos) em staging.

Slots cobertos: 26 a 50 da fila pendente da Olimpíada Cactus (`Nível 2` 2023 Q10–Q20 e 2022 Q01–Q15).
Balanceamento exato de gabarito: 5A, 5B, 5C, 5D, 5E (20% cada), com alternativas numéricas em ordem crescente.
Identidade visual: `cactus_escolar` (ilustrações coloridas e nítidas para todos os 7 problemas geométricos).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager, WORK_DIR
from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "cactus_b2"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 7 Ilustrações SVG Temáticas (`cactus_escolar`) ----------

def build_svg_mastro_pitagoras() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400, height=244, bg=th["bg"], bg_rx=12,
        aria_label="Esquema ilustrado de um mastro vertical de 8 m preso por um cabo inclinado até uma estaca no chão a 15 m da base.",
    )
    sky = svg.linear_gradient("skyCac", [("0%", "#e0f2fe", None), ("100%", "#f8fafc", None)])
    tri_fill = svg.linear_gradient("triCac", [("0%", "#dbeafe", 0.75), ("100%", "#bfdbfe", 0.85)])
    svg.rect(12, 12, 376, 182, fill=sky, stroke="#cbd5e1", stroke_width=1.4, rx=10)
    # Solo verde
    svg.rect(12, 180, 376, 14, fill="#86efac", stroke="#15803d", stroke_width=1.4, rx=3)
    # Triângulo retângulo: base B=(82, 180), topo A=(82, 60) [8m -> 120px? 1m=14px -> 8m=112px, 15m=210px]
    bx, by = 82, 180
    ax, ay = bx, by - 112
    cx, cy = bx + 210, by
    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill=tri_fill, stroke="#1e3a8a", stroke_width=2.4)
    # Mastro e bandeira estilizada
    svg.line(bx, by, ax, ay - 6, stroke="#0f2452", stroke_width=4.0)
    svg.polygon([(ax, ay - 6), (ax + 34, ay + 4), (ax, ay + 15)], fill="#f59e0b", stroke="#b45309", stroke_width=1.6)
    # Cabo inclinado em destaque coral
    svg.line(ax, ay, cx, cy, stroke="#ea580c", stroke_width=3.2)
    # Ângulo reto
    svg.rect(bx, by - 13, 13, 13, fill="none", stroke="#0f2452", stroke_width=1.8)
    svg.vertex(ax, ay, fill="#ea580c", r=4.2)
    svg.vertex(cx, cy, fill="#ea580c", r=4.2)
    svg.vertex(bx, by, fill="#0f2452", r=4.0)
    # Rótulos limpos
    svg.text(bx - 24, (ay + by) / 2 + 4, "8 m", size=14, weight=700, fill="#0f2452")
    svg.text((bx + cx) / 2, by + 26, "15 m", size=14, weight=700, fill="#15803d")
    svg.badge((ax + cx) / 2 + 18, (ay + cy) / 2 - 16, "cabo = ?", w=78, h=22, fill="#ffedd5", stroke="#ea580c", text_fill="#9a3412", size=13, weight=700)
    svg.badge(200, 226, "Mastro perpendicular ao solo", w=210, h=22, fill=th["blue_soft"], stroke=th["blue"], text_fill="#1e3a8a", size=12, weight=700)
    return svg.render()


def build_svg_praca_circular() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=380, height=244, bg=th["bg"], bg_rx=12,
        aria_label="Ilustração de uma praça circular de jardim com raio medindo 5 m destacado do centro até a borda.",
    )
    lawn = svg.radial_gradient("pracaLawn", [("0%", "#dcfce7", None), ("65%", "#4ade80", None), ("100%", "#16a34a", None)])
    shadow = svg.add_soft_shadow("pracaSh", dy=2, blur=4, opacity=0.16)
    cx, cy, r = 190, 108, 76
    svg.circle(cx, cy, r + 7, fill="#e2e8f0", stroke="#94a3b8", stroke_width=1.6)
    svg.circle(cx, cy, r, fill=lawn, stroke="#14532d", stroke_width=2.6, extra=f'filter="{shadow}"')
    # Flores de lavanda decorativas ao redor
    for fx, fy in [(cx - 42, cy - 30), (cx + 26, cy - 44), (cx - 46, cy + 32), (cx + 38, cy + 36), (cx - 4, cy + 48)]:
        svg.circle(fx, fy, 7, fill="#a78bfa", stroke="#6d28d9", stroke_width=1.4)
        svg.circle(fx, fy, 2.8, fill="#fef08a")
    # Raio em destaque
    svg.line(cx, cy, cx + r, cy, stroke="#b45309", stroke_width=2.8, dash="6,4")
    svg.vertex(cx, cy, fill="#0f2452", r=4.2)
    svg.vertex(cx + r, cy, fill="#b45309", r=4.0)
    svg.badge(cx + r / 2, cy - 18, "r = 5 m", w=68, h=22, fill="#fef3c7", stroke="#d97706", text_fill="#92400e", size=13, weight=700)
    svg.badge(190, 220, "Canteiro circular · raio = 5 m (use π = 3,14)", w=292, h=22, fill=th["violet_soft"], stroke=th["violet"], text_fill="#5b21b6", size=12, weight=700)
    return svg.render()


def build_svg_planta_palco() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400, height=244, bg=th["bg"], bg_rx=12,
        aria_label="Planta baixa colorida de um pátio escolar de 24 m por 16 m contendo um palco quadrado de lado 9 m no canto superior esquerdo.",
    )
    svg.rect(52, 26, 288, 160, fill="#f1f5f9", stroke="#0f2452", stroke_width=2.5, rx=4)
    # Palco quadrado 9m x 9m (escala 1m = 10px -> 90x90)
    stage_g = svg.linear_gradient("stageG", [("0%", "#fde68a", None), ("100%", "#f59e0b", None)])
    svg.rect(52, 26, 90, 90, fill=stage_g, stroke="#92400e", stroke_width=2.4)
    svg.text(97, 75, "Palco", size=14, weight=700, fill="#78350f")
    # Área de plateia / leitura
    svg.rect(142, 26, 198, 160, fill="#dbeafe", fill_opacity=0.6, stroke="#2563eb", stroke_width=1.6, dash="4,3")
    svg.text(241, 110, "Área de plateia", size=13, weight=600, fill="#1e40af")
    # Cotas sem sobrepor
    svg.text(97, 18, "9 m", size=13, weight=700, fill="#92400e")
    svg.text(32, 74, "9 m", size=13, weight=700, fill="#92400e")
    svg.text(196, 204, "24 m", size=13, weight=700, fill="#0f2452")
    svg.text(360, 110, "16 m", size=13, weight=700, fill="#0f2452")
    svg.badge(200, 226, "Planta do espaço cultural · setor quadrado do palco", w=314, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_terreno_cerca() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400, height=236, bg=th["bg"], bg_rx=12,
        aria_label="Esquema colorido de um pomar retangular de 28 m de comprimento por 17 m de largura cercado por grade em todo o contorno.",
    )
    field_g = svg.linear_gradient("fieldG", [("0%", "#dcfce7", None), ("100%", "#86efac", None)])
    x0, y0, w, h = 74, 34, 252, 136
    svg.rect(x0, y0, w, h, fill=field_g, stroke="#ea580c", stroke_width=3.2, dash="8,4", rx=4)
    # Pequenas árvores frutíferas
    for tx, ty in [(126, 76), (200, 76), (274, 76), (160, 132), (240, 132)]:
        svg.circle(tx, ty, 13, fill="#22c55e", stroke="#15803d", stroke_width=1.6)
        svg.circle(tx + 4, ty - 3, 3, fill="#f97316")
    svg.text(x0 + w / 2, y0 - 12, "28 m", size=14, weight=700, fill="#0f2452")
    svg.text(x0 + w / 2, y0 + h + 20, "28 m", size=14, weight=700, fill="#0f2452")
    svg.text(x0 - 28, y0 + h / 2 + 5, "17 m", size=14, weight=700, fill="#0f2452")
    svg.text(x0 + w + 28, y0 + h / 2 + 5, "17 m", size=14, weight=700, fill="#0f2452")
    svg.badge(200, 214, "Contorno da cerca metálica em todo o pomar", w=290, h=22, fill=th["orange_soft"], stroke=th["orange"], text_fill="#9a3412", size=12, weight=700)
    return svg.render()


def build_svg_jardim_triangular() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400, height=240, bg=th["bg"], bg_rx=12,
        aria_label="Jardim triangular colorido com base horizontal de 14 m e altura tracejada de 9 m perpendicular à base.",
    )
    tri_g = svg.linear_gradient("jTriG", [("0%", "#a7f3d0", None), ("100%", "#10b981", None)])
    shadow = svg.add_soft_shadow("jTriSh", dy=2, blur=4, opacity=0.14)
    # Base 14m -> 224px (x=88..312), altura 9m -> 126px (y=42..168)
    p1, p2, p3 = (88, 168), (312, 168), (186, 42)
    svg.polygon([p1, p2, p3], fill=tri_g, stroke="#065f46", stroke_width=2.6, extra=f'filter="{shadow}"')
    # Altura tracejada
    svg.line(186, 42, 186, 168, stroke="#b45309", stroke_width=2.2, dash="6,4")
    svg.rect(186, 156, 12, 12, fill="none", stroke="#b45309", stroke_width=1.6)
    svg.vertex(186, 42, fill="#065f46", r=4.0)
    svg.vertex(88, 168, fill="#065f46", r=4.0)
    svg.vertex(312, 168, fill="#065f46", r=4.0)
    svg.badge(224, 108, "h = 9 m", w=68, h=22, fill="#fef3c7", stroke="#d97706", text_fill="#92400e", size=13, weight=700)
    svg.text(200, 190, "base = 14 m", size=14, weight=700, fill="#0f2452")
    svg.badge(200, 220, "Canteiro triangular do parque escolar", w=254, h=22, fill=th["emerald_soft"], stroke=th["emerald"], text_fill="#065f46", size=12, weight=700)
    return svg.render()


def build_svg_patio_subtracao() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=420, height=250, bg=th["bg"], bg_rx=12,
        aria_label="Planta de um pátio retangular de 26 m por 15 m contendo uma quadra de 12 m por 8 m, um palco de 6 m por 5 m e um jardim triangular de base 8 m e altura 6 m.",
    )
    # Escala 1m = 10px -> 260x150 em (76, 32)
    x0, y0 = 76, 32
    svg.rect(x0, y0, 260, 150, fill="#fefce8", stroke="#0f2452", stroke_width=2.6, rx=4)
    # Quadra 12x8 -> 120x80 no canto superior esquerdo
    svg.rect(x0 + 6, y0 + 6, 120, 80, fill="#bfdbfe", stroke="#1d4ed8", stroke_width=2.0, rx=3)
    svg.text(x0 + 66, y0 + 42, "Quadra", size=12, weight=700, fill="#1e3a8a")
    svg.text(x0 + 66, y0 + 58, "12 m × 8 m", size=11, weight=600, fill="#1d4ed8")
    # Palco 6x5 -> 60x50 no canto superior direito
    svg.rect(x0 + 190, y0 + 6, 64, 50, fill="#fed7aa", stroke="#c2410c", stroke_width=2.0, rx=3)
    svg.text(x0 + 222, y0 + 28, "Palco", size=12, weight=700, fill="#9a3412")
    svg.text(x0 + 222, y0 + 44, "6 m × 5 m", size=11, weight=600, fill="#c2410c")
    # Jardim triangular base 8 (80px), altura 6 (60px) no canto inferior direito
    svg.polygon([(x0 + 174, y0 + 144), (x0 + 254, y0 + 144), (x0 + 254, y0 + 84)], fill="#bbf7d0", stroke="#15803d", stroke_width=2.0)
    svg.text(x0 + 224, y0 + 132, "8×6", size=11, weight=700, fill="#14532d")
    # Rótulo da área livre
    svg.text(x0 + 78, y0 + 124, "Área livre (recreio)", size=12, weight=700, fill="#92400e")
    # Dimensões externas
    svg.text(x0 + 130, y0 - 10, "26 m", size=14, weight=700, fill="#0f2452")
    svg.text(x0 - 26, y0 + 79, "15 m", size=14, weight=700, fill="#0f2452")
    svg.badge(210, 226, "Pátio total (26 m × 15 m) com 3 setores ocupados", w=324, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_bicicletario_trapezio() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400, height=240, bg=th["bg"], bg_rx=12,
        aria_label="Ilustração de um bicicletário em formato de trapézio com base maior de 14 m, base menor de 10 m e altura de 6 m.",
    )
    trap_g = svg.linear_gradient("trapG", [("0%", "#e0e7ff", None), ("100%", "#818cf8", None)])
    shadow = svg.add_soft_shadow("trapSh", dy=2, blur=4, opacity=0.14)
    # Escala 1m = 16px -> B=14m=224px, b=10m=160px, h=6m=96px
    y_top, y_bot = 54, 150
    p1, p2, p3, p4 = (88, y_bot), (312, y_bot), (280, y_top), (120, y_top)
    svg.polygon([p1, p2, p3, p4], fill=trap_g, stroke="#312e81", stroke_width=2.6, extra=f'filter="{shadow}"')
    # Altura tracejada
    svg.line(120, y_top, 120, y_bot, stroke="#db2777", stroke_width=2.2, dash="5,4")
    svg.rect(120, y_bot - 12, 12, 12, fill="none", stroke="#db2777", stroke_width=1.6)
    svg.badge(160, (y_top + y_bot) / 2, "h = 6 m", w=68, h=22, fill="#fce7f3", stroke="#db2777", text_fill="#9d174d", size=13, weight=700)
    svg.text(200, y_top - 12, "base menor = 10 m", size=13, weight=700, fill="#312e81")
    svg.text(200, y_bot + 22, "base maior = 14 m", size=13, weight=700, fill="#0f2452")
    svg.badge(200, 218, "Área reservada para o bicicletário escolar", w=280, h=22, fill=th["violet_soft"], stroke=th["violet"], text_fill="#4c1d95", size=12, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("cactus:2023:Fase Única:Nível 2:Q10", "algebra", "medio",
         "Avaliar função afim a partir da substituição direta da variável temporal.",
         "h(t) = 18 + 3,5*t calculado em t = 12 meses.",
         "Fórmula linear de altura de uma muda em centímetros em função dos meses.",
         "Altura atingida exatamente ao fim de um ano.",
         "Contextualizar em acompanhamento botânico de muda de ipê.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q11", "algebra", "medio",
         "Traduzir duração acumulada expressa em minutos para formato composto sexagesimal via quociente e resto por 60.",
         "930 = 15*60 + 30 gerando quinze horas completas e meia hora residual.",
         "Tempo acumulado de exibição de uma mostra estudantil de curtas-metragens.",
         "Intervalo equivalente expresso em horas inteiras e minutos restantes.",
         "Ambientar em festival estudantil de curtas-metragens.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q12", "algebra", "medio",
         "Transformar período em meses comerciais para segundos e expressar em notação científica.",
         "5 * 30 * 24 * 3600 = 12.960.000 = 1,296 x 10^7 s.",
         "Intervalo de cinco meses comerciais de 30 dias em estação meteorológica escolar.",
         "Duração equivalente em segundos escrita em notação científica.",
         "Ambientar em estação climática escolar com expoente 10^7.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q13", "geometria", "medio",
         "Calcular a hipotenusa de triângulo retângulo formado por mastro vertical e cabo esticado.",
         "c = sqrt(8^2 + 15^2) = sqrt(289) = 17 m (terna pitagórica 8-15-17).",
         "Ilustração de mastro vertical de 8 m ancorado a 15 m da base no solo plano.",
         "Comprimento exato do cabo esticado.",
         "Aplicar terna 8-15-17 com ilustração colorida de mastro escolar.", True, "triangulo_retangulo_cabo", "ilustracao_contextualizada"),
        ("cactus:2023:Fase Única:Nível 2:Q14", "geometria", "medio",
         "Determinar a superfície de jardim circular e multiplicá-la pela densidade de mudas.",
         "A = 3,14 * 5^2 = 78,5 m^2; total = 78,5 * 4 = 314 mudas.",
         "Ilustração de canteiro circular de raio 5 m, aproximação pi=3,14 e 4 mudas por m^2.",
         "Quantidade total de flores de lavanda plantadas.",
         "Escolher raio 5 m e densidade 4 para gerar inteiro exato 314.", True, "circulo_jardim_area", "ilustracao_contextualizada"),
        ("cactus:2023:Fase Única:Nível 2:Q15", "probabilidade-estatistica", "medio",
         "Multiplicar taxa cotidiana por trinta ciclos e apurar a sobra acima do teto ecológico.",
         "Excedente = 30 * 420 - 10500 = 12600 - 10500 = 2100 L.",
         "Volume hídrico cotidiano em litros e teto ecológico estabelecido pela campanha.",
         "Litros excedentes acima do teto ao final de um ciclo de trinta dias.",
         "Contextualizar em campanha escolar de uso consciente de água.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q16", "combinatoria", "dificil",
         "Contar códigos alfanuméricos formados por escolhas sequenciais com restrição de dígitos distintos.",
         "5 vogais * 9 opções para 1o dígito * 8 opções para 2o dígito = 360 códigos.",
         "Formato de etiquetas de armários da biblioteca: uma vogal seguida de dois dígitos diferentes de 1 a 9.",
         "Total de códigos distintos possíveis.",
         "Usar restrição de vogais e dígitos distintos 1..9 gerando 360.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q18", "algebra", "dificil",
         "Calcular duração de trajeto orbital ou atmosférico dividindo extensão circular pela velocidade média.",
         "t = 40000 / 80 = 500 horas.",
         "Extensão aproximada de 40.000 km de rota atmosférica de balão estratosférico a 80 km/h.",
         "Duração total em horas para completar a volta.",
         "Contextualizar em balão meteorológico estratosférico com quociente inteiro 500.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q19", "probabilidade-estatistica", "dificil",
         "Multiplicar probabilidades independentes em fração e expressar o resultado em percentual.",
         "(4/5) * (3/4) * (1/2) = 3/10 = 30%.",
         "Três desafios independentes de uma pista de robótica escolar com chances fracionárias.",
         "Percentual de sucesso simultâneo nos três desafios.",
         "Ambientar em percurso autônomo de robô escolar com cancelamento limpo para 30%.", False, "", "texto_puro"),
        ("cactus:2023:Fase Única:Nível 2:Q20", "probabilidade-estatistica", "dificil",
         "Calcular média ponderada de três etapas avaliativas com soma de pesos igual a 10.",
         "(5*7,6 + 3*8,0 + 2*9,5) / 10 = 81 / 10 = 8,1.",
         "Desempenhos em protótipo, apresentação oral e relatório com pesos 5, 3 e 2.",
         "Pontuação final ponderada.",
         "Contextualizar em mostra escolar de engenharia sustentável.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q01", "combinatoria", "facil",
         "Enumerar duplas ordenadas sorteadas em dois recipientes de 1 a 20 cujo total alcance 31.",
         "a + b = 31 com a,b in [1..20] => a in [11..20] => 10 duplas.",
         "Dois recipientes independentes contendo etiquetas inteiras de 1 até 20.",
         "Total de duplas ordenadas que atingem soma 31.",
         "Usar intervalo 1..20 e alvo 31 exigindo localização dos limites 11 e 20.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q02", "combinatoria", "facil",
         "Determinar quantos pares ordenados de duas listas de 1 a 18 produzem soma menor que o teto.",
         "a + b = 14 com a,b in [1..18] => a in [1..13] => 13 pares.",
         "Duas caixas de cartões numerados de 1 a 18.",
         "Total de combinações ordenadas cuja soma vale 14.",
         "Usar intervalo 1..18 e soma 14 para evitar confusão com o limite 18.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q03", "combinatoria", "facil",
         "Identificar a menor e a maior soma que possuem representação única ao somar dois conjuntos idênticos.",
         "Mínimo 2+2=4 e máximo 15+15=30 para sorteios independentes em {2..15}.",
         "Dois tabuleiros idênticos numerados de 2 a 15.",
         "Par de somas extremas que ocorrem de uma única forma.",
         "Deslocar o início do conjunto para 2..15 para testar atenção ao menor valor.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q04", "combinatoria", "facil",
         "Localizar por simetria as duas somas que admitem exatamente duas decomposições ordenadas.",
         "Para {1..12}: soma 3 = (1,2),(2,1) e soma 23 = (11,12),(12,11).",
         "Duas roletas equilibradas numeradas de 1 a 12.",
         "As duas somas que surgem em exatamente dois pares ordenados.",
         "Ambientar em duas roletas de 12 setores na quermesse da escola.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q05", "combinatoria", "facil",
         "Identificar a soma mais frequente e sua multiplicidade ao somar dois conjuntos de 1 a 25.",
         "Para {1..25}: soma central 26 formada por (1,25)...(25,1) -> 25 pares.",
         "Dois baralhos numerados de 1 a 25 sorteando uma carta de cada.",
         "Soma de maior frequência e total de pares que a produzem.",
         "Solicitar simultaneamente o valor da soma central (26) e sua contagem (25).", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q06", "algebra", "facil",
         "Apurar a quantidade complementar para esgotar um lote inicial após duas retiradas parciais.",
         "140 - 46 - 52 = 42 exemplares.",
         "Lote de abertura em papelaria solidária e retiradas registradas na segunda e na terça.",
         "Exemplares a comercializar na quarta para zerar o saldo.",
         "Contextualizar em bazar solidário de cadernos escolares.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q07", "algebra", "facil",
         "Multiplicar tempo unitário em minutos por quantidade de itens e converter para horas inteiras.",
         "36 * 15 min = 540 min = 9 horas.",
         "Produção de 36 arranjos decorativos demandando 15 minutos cada.",
         "Tempo total acumulado expresso em horas.",
         "Ambientar em oficina de decoração floral comunitária.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q08", "logica", "medio",
         "Identificar o recurso limitante que determina o teto de produção de conjuntos compostos.",
         "min(58 // 3, 90 // 5) = min(19, 18) = 18 kits.",
         "Receita fixa de kit escolar (3 cadernos e 5 lápis) e estoques disponíveis de cada item.",
         "Número máximo de kits completos montáveis.",
         "Contextualizar na montagem de estojos de boas-vindas estudantis.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q09", "algebra", "medio",
         "Converter massa de quilogramas para gramas e aplicar divisão com arredondamento para cima.",
         "ceil(4500 / 350) = ceil(12,857) = 13 recipientes.",
         "Lote de 4,5 kg de farinha artesanal embalado em potes de 350 g.",
         "Menor quantidade de potes para acondicionar todo o lote sem desperdiçar nada.",
         "Contextualizar em oficina escolar de panificação com resto não nulo exigindo pote extra.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q10", "algebra", "medio",
         "Comparar demanda total de insumo em dois formatos de embalagem com estoque disponível em kg.",
         "12*180 + 8*320 - 4100 = 4720 - 4100 = 620 g.",
         "Encomenda de caixas pequenas e grandes com massas em gramas e estoque em quilogramas.",
         "Massa em gramas que ainda falta providenciar.",
         "Contextualizar em oficina de chocolates artesanais para feira cultural.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q11", "geometria", "medio",
         "Identificar dimensão de palco em formato quadrangular no croqui e elevar o lado ao quadrado.",
         "A = 9^2 = 81 m^2.",
         "Croqui ilustrado de centro cultural escolar marcando palco quadrangular de 9 m.",
         "Superfície ocupada unicamente pelo palco.",
         "Criar ilustração colorida de centro cultural escolar com leitura direta do croqui.", True, "planta_setor_quadrado", "ilustracao_contextualizada"),
        ("cactus:2022:Fase Única:Nível 2:Q12", "geometria", "medio",
         "Calcular perímetro de terreno retangular e determinar custo linear de cercamento.",
         "P = 2*(28 + 17) = 90 m; Custo = 90 * 85 = 7650 reais.",
         "Ilustração de pomar escolar de 28 m por 17 m e preço por metro de tela metálica.",
         "Valor total para cercar integralmente os quatro lados.",
         "Ambientar em pomar comunitário com preço de R$ 85,00 por metro.", True, "perimetro_pomar_cerca", "ilustracao_contextualizada"),
        ("cactus:2022:Fase Única:Nível 2:Q13", "geometria", "medio",
         "Aplicar fórmula da área do triângulo a partir de base e altura lidas em figura.",
         "A = (14 * 9) / 2 = 63 m^2.",
         "Ilustração de canteiro triangular com base 14 m e altura perpendicular 9 m.",
         "Superfície exata do canteiro em metros quadrados.",
         "Criar ilustração verde vibrante destacando ângulo reto da altura.", True, "triangulo_base_altura", "ilustracao_contextualizada"),
        ("cactus:2022:Fase Única:Nível 2:Q14", "geometria", "medio",
         "Obter área livre de um retângulo principal subtraindo três regiões internas de formatos distintos.",
         "26*15 - (12*8 + 6*5 + 8*6/2) = 390 - 150 = 240 m^2.",
         "Planta de pátio escolar contendo quadra, palco retangular e jardim triangular.",
         "Área restante destinada à circulação no recreio.",
         "Combinar retângulos e triângulo em planta escolar inédita resultando em 240 m^2.", True, "planta_subtracao_tres_setores", "ilustracao_contextualizada"),
        ("cactus:2022:Fase Única:Nível 2:Q15", "geometria", "medio",
         "Calcular área de região trapezoidal a partir de suas duas bases paralelas e altura.",
         "A = (14 + 10) * 6 / 2 = 72 m^2.",
         "Ilustração de bicicletário trapezoidal com bases 14 m e 10 m e altura 6 m.",
         "Área total disponível para estacionar bicicletas.",
         "Contextualizar em bicicletário escolar trapezoidal colorido.", True, "trapezio_bicicletario", "ilustracao_contextualizada"),
    ]
    return [
        AbstractCard(
            officialRefId=ref, olympiad="cactus", area="matematica",
            targetLevel="Nível 2", targetPhase="Fase Única", targetType="multipla_escolha",
            topic=topic, difficulty=diff, coreSkill=cs,
            mathematicalOrScientificMechanism=mech, givenStructure=giv,
            askedStructure=ask, inversionDirective=inv,
            requiresFigure=req_fig, figureArchetype=arch, visualStyle=vstyle,
            abstractionProfile="cactus_nivel_2_ilustrado" if req_fig else "cactus_nivel_2_cotidiano",
        )
        for (ref, topic, diff, cs, mech, giv, ask, inv, req_fig, arch, vstyle) in specs
    ]


# ---------- 25 Questões Autorais (Zona Limpa — 5A, 5B, 5C, 5D, 5E) ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # CAC2-01 (A)
        StagedCandidate(
            candidateId="CAC2-01", officialRefId="cactus:2023:Fase Única:Nível 2:Q10", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="acompanhamento botânico de muda de ipê no jardim",
            question=AuthorQuestionPayload(
                title="Altura de uma muda de ipê segundo um modelo linear",
                statement=(
                    "Os estudantes de um clube de botânica observaram que a altura $h$ (em centímetros) de uma "
                    "muda de ipê-amarelo varia com o número $t$ de meses após o plantio conforme a expressão:\n\n"
                    "$$h(t) = 18 + 3{,}5t.$$\n\n"
                    "De acordo com esse modelo, qual será a altura da muda exatamente $12$ meses após o plantio?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$60\\text{ cm}$"),
                    QuestionOption(label="B", text="$64\\text{ cm}$"),
                    QuestionOption(label="C", text="$68\\text{ cm}$"),
                    QuestionOption(label="D", text="$72\\text{ cm}$"),
                    QuestionOption(label="E", text="$78\\text{ cm}$"),
                ],
                correctOption="A",
                hint="Substitua $t = 12$ na expressão $h(t) = 18 + 3{,}5t$, lembrando de fazer a multiplicação antes da soma.",
                authorSolution=(
                    "Substituindo $t = 12$ na fórmula linear:\n\n"
                    "$$h(12) = 18 + 3{,}5 \\cdot 12 = 18 + 42 = 60\\text{ cm}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nh = 18 + Fraction(7,2)*12\nRESULT = str(h)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (h == 60)\n",
            proofExpectedAnswer="60",
        ),
        # CAC2-02 (B)
        StagedCandidate(
            candidateId="CAC2-02", officialRefId="cactus:2023:Fase Única:Nível 2:Q11", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="mostra escolar de curtas-metragens",
            question=AuthorQuestionPayload(
                title="Duração total em horas de uma mostra de curtas estudantis",
                statement=(
                    "Uma mostra anual de curtas-metragens produzidos por estudantes teve duração acumulada de "
                    "$930$ minutos de exibição ao longo de um fim de semana.\n\n"
                    "Expressando esse tempo em horas e minutos, quanto durou toda a mostra?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$14\\text{ h }30\\text{ min}$"),
                    QuestionOption(label="B", text="$15\\text{ h }30\\text{ min}$"),
                    QuestionOption(label="C", text="$16\\text{ h }15\\text{ min}$"),
                    QuestionOption(label="D", text="$16\\text{ h }30\\text{ min}$"),
                    QuestionOption(label="E", text="$17\\text{ h }00\\text{ min}$"),
                ],
                correctOption="B",
                hint="Divida $930$ por $60$: o quociente indica as horas inteiras e o resto indica os minutos adicionais.",
                authorSolution=(
                    "Como cada hora contém $60$ minutos, efetuamos a divisão euclidiana:\n\n"
                    "$$930 = 60 \\cdot 15 + 30.$$\n\n"
                    "Portanto, $930$ minutos equivalem a $15\\text{ h }30\\text{ min}$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="h, m = divmod(930, 60)\nRESULT = f'{h}h{m}m'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (h == 15 and m == 30)\n",
            proofExpectedAnswer="15h30m",
        ),
        # CAC2-03 (C)
        StagedCandidate(
            candidateId="CAC2-03", officialRefId="cactus:2023:Fase Única:Nível 2:Q12", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="estação climática escolar registrando dados contínuos",
            question=AuthorQuestionPayload(
                title="Cinco meses de coleta climática expressos em notação científica",
                statement=(
                    "Uma pequena estação meteorológica instalada no telhado da escola funcionou continuamente "
                    "durante $5$ meses comerciais (considere cada mês com $30$ dias e cada dia com $24$ horas).\n\n"
                    "Escrito em notação científica, quantos segundos essa estação permaneceu em operação?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$8{,}64 \\times 10^6\\text{ s}$"),
                    QuestionOption(label="B", text="$1{,}080 \\times 10^7\\text{ s}$"),
                    QuestionOption(label="C", text="$1{,}296 \\times 10^7\\text{ s}$"),
                    QuestionOption(label="D", text="$1{,}555 \\times 10^7\\text{ s}$"),
                    QuestionOption(label="E", text="$2{,}592 \\times 10^7\\text{ s}$"),
                ],
                correctOption="C",
                hint="Calcule $5 \\cdot 30 = 150$ dias e multiplique por $86\\,400$ segundos/dia antes de deslocar a vírgula para a notação científica.",
                authorSolution=(
                    "Em $5$ meses comerciais há $5 \\cdot 30 = 150$ dias. Como cada dia tem $24 \\cdot 3\\,600 = 86\\,400$ segundos:\n\n"
                    "$$T = 150 \\cdot 86\\,400 = 12\\,960\\,000\\text{ s}.$$\n\n"
                    "Em notação científica:\n\n"
                    "$$12\\,960\\,000 = 1{,}296 \\times 10^7\\text{ s}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="t = 5 * 30 * 24 * 3600\nassert t == 12960000\nRESULT = f'{t/1e7:.3f}e7'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (t == 12960000)\n",
            proofExpectedAnswer="1.296e7",
        ),
        # CAC2-04 (D) — SVG
        StagedCandidate(
            candidateId="CAC2-04", officialRefId="cactus:2023:Fase Única:Nível 2:Q13", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="fixação de mastro da bandeira no pátio da escola",
            question=AuthorQuestionPayload(
                title="Comprimento do cabo de sustentação do mastro do pátio",
                statement=(
                    "Para reforçar o mastro vertical da bandeira no pátio plano da escola, um cabo de aço "
                    "totalmente esticado foi preso do topo do mastro, a $8\\text{ m}$ de altura, até uma estaca "
                    "no solo situada a $15\\text{ m}$ da base do mastro, como mostra o esquema abaixo.\n\n"
                    "Qual é o comprimento exato desse cabo de aço?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$13\\text{ m}$"),
                    QuestionOption(label="B", text="$15\\text{ m}$"),
                    QuestionOption(label="C", text="$16\\text{ m}$"),
                    QuestionOption(label="D", text="$17\\text{ m}$"),
                    QuestionOption(label="E", text="$19\\text{ m}$"),
                ],
                correctOption="D",
                hint="O mastro, o solo e o cabo formam um triângulo retângulo de catetos $8\\text{ m}$ e $15\\text{ m}$. Aplique o Teorema de Pitágoras.",
                authorSolution=(
                    "Sendo $c$ o comprimento do cabo (hipotenusa do triângulo retângulo de catetos $8\\text{ m}$ e $15\\text{ m}$):\n\n"
                    "$$c^2 = 8^2 + 15^2 = 64 + 225 = 289 \\implies c = \\sqrt{289} = 17\\text{ m}.$$\n\n"
                    "Alternativa correta: D."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/rampa-teatro-pitagoras.svg",
                    alt="Mastro vertical de 8 m perpendicular ao solo conectado por cabo inclinado até ponto no solo a 15 m da base.",
                    caption="Figura — Esquema do mastro e do cabo de aço.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nc = math.isqrt(8**2 + 15**2)\nassert c**2 == 8**2 + 15**2\nRESULT = str(c)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (c == 17)\n",
            proofExpectedAnswer="17", visualQaStatus="pending",
        ),
        # CAC2-05 (E) — SVG
        StagedCandidate(
            candidateId="CAC2-05", officialRefId="cactus:2023:Fase Única:Nível 2:Q14", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="paisagismo do canteiro circular de lavandas na escola",
            question=AuthorQuestionPayload(
                title="Mudas de lavanda no jardim circular da entrada da escola",
                statement=(
                    "A entrada de uma escola ganhou um jardim circular plano de raio $r = 5\\text{ m}$, ilustrado "
                    "na figura a seguir. O projeto prevê o plantio de $4$ mudas de lavanda por metro quadrado "
                    "de superfície do canteiro.\n\n"
                    "Adotando $\\pi = 3{,}14$, quantas mudas de lavanda serão plantadas ao todo nesse jardim?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$214$"),
                    QuestionOption(label="B", text="$250$"),
                    QuestionOption(label="C", text="$282$"),
                    QuestionOption(label="D", text="$300$"),
                    QuestionOption(label="E", text="$314$"),
                ],
                correctOption="E",
                hint="Calcule a área do círculo por $A = \\pi r^2$ e multiplique o resultado por $4$; note que $25 \\cdot 4 = 100$ simplifica muito a conta.",
                authorSolution=(
                    "A área do canteiro circular de raio $r = 5\\text{ m}$ é:\n\n"
                    "$$A = \\pi r^2 = 3{,}14 \\cdot 5^2 = 3{,}14 \\cdot 25 = 78{,}5\\text{ m}^2.$$\n\n"
                    "Com $4$ mudas por metro quadrado, o número total de mudas é:\n\n"
                    "$$78{,}5 \\cdot 4 = 314\\text{ mudas}.$$\n\n"
                    "Alternativa correta: E."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/praca-circular-jardim.svg",
                    alt="Ilustração de canteiro circular verde decorado com lavandas e raio destacado de 5 m.",
                    caption="Figura — Canteiro circular de raio 5 m.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from decimal import Decimal\narea = Decimal('3.14') * 25\nmudas = int(area * 4)\nRESULT = str(mudas)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (mudas == 314)\n",
            proofExpectedAnswer="314", visualQaStatus="pending",
        ),
        # CAC2-06 (A)
        StagedCandidate(
            candidateId="CAC2-06", officialRefId="cactus:2023:Fase Única:Nível 2:Q15", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="campanha estudantil de monitoramento do uso de água",
            question=AuthorQuestionPayload(
                title="Excedente mensal de consumo hídrico em relação à meta",
                statement=(
                    "Em um projeto de educação ambiental, uma residência registrou gasto diário constante de "
                    "$420$ litros de água potável. A cartilha da campanha sugere uma meta sustentável de até "
                    "$10\\,500$ litros para um mês de $30$ dias.\n\n"
                    "Em $30$ dias nesse ritmo, por quantos litros o gasto dessa residência ultrapassará a meta sugerida?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2\\,100\\text{ L}$"),
                    QuestionOption(label="B", text="$2\\,400\\text{ L}$"),
                    QuestionOption(label="C", text="$2\\,700\\text{ L}$"),
                    QuestionOption(label="D", text="$3\\,000\\text{ L}$"),
                    QuestionOption(label="E", text="$3\\,300\\text{ L}$"),
                ],
                correctOption="A",
                hint="Multiplique o gasto diário ($420\\text{ L}$) por $30$ dias e subtraia a meta de $10\\,500\\text{ L}$.",
                authorSolution=(
                    "O consumo projetado para $30$ dias é:\n\n"
                    "$$30 \\cdot 420 = 12\\,600\\text{ L}.$$\n\n"
                    "Subtraindo a meta mensal de $10\\,500\\text{ L}$:\n\n"
                    "$$12\\,600 - 10\\,500 = 2\\,100\\text{ L}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="exc = 30 * 420 - 10500\nRESULT = str(exc)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (exc == 2100)\n",
            proofExpectedAnswer="2100",
        ),
        # CAC2-07 (B)
        StagedCandidate(
            candidateId="CAC2-07", officialRefId="cactus:2023:Fase Única:Nível 2:Q16", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="etiquetagem codificada de armários da biblioteca",
            question=AuthorQuestionPayload(
                title="Etiquetas distintas para os armários da sala de leitura",
                statement=(
                    "Os armários de uma sala de leitura serão identificados por etiquetas formadas por $1$ vogal "
                    "escolhida entre $\\{\\text{A}, \\text{E}, \\text{I}, \\text{O}, \\text{U}\\}$, seguida de "
                    "$2$ algarismos distintos escolhidos no conjunto $\\{1, 2, 3, 4, 5, 6, 7, 8, 9\\}$ "
                    "(por exemplo, E47 ou U92).\n\n"
                    "Quantas etiquetas diferentes podem ser criadas seguindo exatamente esse padrão?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$320$"),
                    QuestionOption(label="B", text="$360$"),
                    QuestionOption(label="C", text="$405$"),
                    QuestionOption(label="D", text="$450$"),
                    QuestionOption(label="E", text="$500$"),
                ],
                correctOption="B",
                hint="Aplique o Princípio Fundamental da Contagem: $5$ escolhas para a vogal, $9$ para o primeiro dígito e $8$ para o segundo (sem repetir o primeiro).",
                authorSolution=(
                    "Pelo Princípio Fundamental da Contagem:\n\n"
                    "- $1^\\text{a}$ posição (vogal): $5$ possibilidades.\n"
                    "- $2^\\text{a}$ posição (primeiro dígito de $1$ a $9$): $9$ possibilidades.\n"
                    "- $3^\\text{a}$ posição (segundo dígito distinto do primeiro): $8$ possibilidades.\n\n"
                    "Multiplicando as escolhas independentes:\n\n"
                    "$$5 \\cdot 9 \\cdot 8 = 360\\text{ etiquetas}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="total = 5 * 9 * 8\nRESULT = str(total)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (total == 360)\n",
            proofExpectedAnswer="360",
        ),
        # CAC2-08 (C)
        StagedCandidate(
            candidateId="CAC2-08", officialRefId="cactus:2023:Fase Única:Nível 2:Q18", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="viagem de balão estratosférico em corrente de jato",
            question=AuthorQuestionPayload(
                title="Tempo de percurso de um balão meteorológico ao redor do globo",
                statement=(
                    "Um balão meteorológico de pesquisa viaja impulsionado por ventos constantes de altitude "
                    "a uma velocidade média de $80\\text{ km/h}$. Considere que a trajetória fechada em torno "
                    "do planeta meça aproximadamente $40\\,000\\text{ km}$.\n\n"
                    "Mantendo essa velocidade média sem interrupções, em quantas horas o balão completa uma volta inteira?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$400\\text{ h}$"),
                    QuestionOption(label="B", text="$450\\text{ h}$"),
                    QuestionOption(label="C", text="$500\\text{ h}$"),
                    QuestionOption(label="D", text="$550\\text{ h}$"),
                    QuestionOption(label="E", text="$600\\text{ h}$"),
                ],
                correctOption="C",
                hint="Divida a extensão total da trajetória ($40\\,000\\text{ km}$) pela velocidade constante ($80\\text{ km/h}$).",
                authorSolution=(
                    "Dividindo a distância total pela velocidade média:\n\n"
                    "$$t = \\frac{40\\,000}{80} = \\frac{4\\,000}{8} = 500\\text{ horas}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="t = 40000 // 80\nRESULT = str(t)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (t == 500)\n",
            proofExpectedAnswer="500",
        ),
        # CAC2-09 (D)
        StagedCandidate(
            candidateId="CAC2-09", officialRefId="cactus:2023:Fase Única:Nível 2:Q19", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="pista de obstáculos em torneio de robótica sustentável",
            question=AuthorQuestionPayload(
                title="Chance percentual de o robô superar três obstáculos seguidos",
                statement=(
                    "Em uma pista de robótica sustentável, um carrinho autônomo precisa atravessar três obstáculos "
                    "independentes: uma rampa, uma ponte estreita e um túnel escuro. Pelos testes da equipe, "
                    "as probabilidades de sucesso em cada obstáculo são $\\dfrac{4}{5}$ na rampa, $\\dfrac{3}{4}$ "
                    "na ponte e $\\dfrac{1}{2}$ no túnel.\n\n"
                    "Qual é a probabilidade percentual de o carrinho concluir os três obstáculos sem falhar em nenhum?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15\\%$"),
                    QuestionOption(label="B", text="$20\\%$"),
                    QuestionOption(label="C", text="$25\\%$"),
                    QuestionOption(label="D", text="$30\\%$"),
                    QuestionOption(label="E", text="$35\\%$"),
                ],
                correctOption="D",
                hint="Multiplique as três frações independentes, simplifique o fator $4$ e converta a fração final em porcentagem.",
                authorSolution=(
                    "Como os obstáculos são superados de forma independente:\n\n"
                    "$$P = \\frac{4}{5} \\cdot \\frac{3}{4} \\cdot \\frac{1}{2} = \\frac{3}{10} = 0{,}30 = 30\\%.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = Fraction(4,5)*Fraction(3,4)*Fraction(1,2)\npct = p * 100\nRESULT = f'{pct}%'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (pct == 30)\n",
            proofExpectedAnswer="30%",
        ),
        # CAC2-10 (E)
        StagedCandidate(
            candidateId="CAC2-10", officialRefId="cactus:2023:Fase Única:Nível 2:Q20", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="mostra de protótipos ecológicos no ginásio",
            question=AuthorQuestionPayload(
                title="Escore ponderado de um protótipo na feira de ciências",
                statement=(
                    "Na mostra de invenções sustentáveis, cada equipe é avaliada em três quesitos com pesos "
                    "distintos: Protótipo (peso $5$), Relatório (peso $3$) e Apresentação (peso $2$). "
                    "A equipe Solaris obteve $7{,}6$ no Protótipo, $8{,}0$ no Relatório e $9{,}5$ na Apresentação.\n\n"
                    "Qual foi a média ponderada alcançada pela equipe Solaris?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7{,}5$"),
                    QuestionOption(label="B", text="$7{,}7$"),
                    QuestionOption(label="C", text="$7{,}9$"),
                    QuestionOption(label="D", text="$8{,}0$"),
                    QuestionOption(label="E", text="$8{,}1$"),
                ],
                correctOption="E",
                hint="Calcule $(5 \\cdot 7{,}6 + 3 \\cdot 8{,}0 + 2 \\cdot 9{,}5)$ e divida pela soma dos pesos ($5 + 3 + 2 = 10$).",
                authorSolution=(
                    "Aplicando a definição de média ponderada:\n\n"
                    "$$M = \\frac{5 \\cdot 7{,}6 + 3 \\cdot 8{,}0 + 2 \\cdot 9{,}5}{5 + 3 + 2} "
                    "= \\frac{38 + 24 + 19}{10} = \\frac{81}{10} = 8{,}1.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nm = (5*Fraction(76,10) + 3*8 + 2*Fraction(95,10)) / 10\nRESULT = f'{float(m):.1f}'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (m == Fraction(81,10))\n",
            proofExpectedAnswer="8.1",
        ),
        # CAC2-11 (A)
        StagedCandidate(
            candidateId="CAC2-11", officialRefId="cactus:2022:Fase Única:Nível 2:Q01", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="sorteio em duas urnas numeradas na quermesse",
            question=AuthorQuestionPayload(
                title="Pares de fichas de duas urnas que totalizam 31 pontos",
                statement=(
                    "Em uma barraca de jogos matemáticos, há uma urna azul e uma urna verde, cada uma contendo "
                    "$20$ fichas etiquetadas com os inteiros consecutivos de $1$ até $20$. Um participante retira uma ficha da urna azul e outra "
                    "da urna verde, formando um par ordenado $(a, b)$, e ganha um brinde se $a + b = 31$.\n\n"
                    "Quantos pares ordenados distintos $(a, b)$ premiam o participante?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$10$"),
                    QuestionOption(label="B", text="$11$"),
                    QuestionOption(label="C", text="$12$"),
                    QuestionOption(label="D", text="$14$"),
                    QuestionOption(label="E", text="$15$"),
                ],
                correctOption="A",
                hint="Como o maior valor possível em cada urna é $20$, o menor valor que $a$ pode assumir para que $a + b = 31$ é $31 - 20 = 11$.",
                authorSolution=(
                    "Como $1 \\le a \\le 20$ e $1 \\le b \\le 20$, para que $b = 31 - a \\le 20$ precisamos de $a \\ge 11$. "
                    "Logo, $a$ pode ser qualquer inteiro de $11$ até $20$:\n\n"
                    "$$(11, 20), (12, 19), (13, 18), \\dots, (20, 11).$$\n\n"
                    "O total de pares ordenados é $20 - 11 + 1 = 10$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="pares = [(a, b) for a in range(1, 21) for b in range(1, 21) if a + b == 31]\nRESULT = str(len(pares))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (len(pares) == 10)\n",
            proofExpectedAnswer="10",
        ),
        # CAC2-12 (B)
        StagedCandidate(
            candidateId="CAC2-12", officialRefId="cactus:2022:Fase Única:Nível 2:Q02", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="desafio com dois estojos de cartões numerados",
            question=AuthorQuestionPayload(
                title="Combinações de cartões de dois estojos com soma 14",
                statement=(
                    "Dois estojos distintos — um vermelho e um amarelo — guardam, cada um, $18$ cartões gravados "
                    "em sequência de $1$ até $18$. Sorteia-se um cartão do estojo vermelho (número $x$) e um cartão do estojo "
                    "amarelo (número $y$).\n\n"
                    "De quantas maneiras ordenadas $(x, y)$ pode ocorrer $x + y = 14$?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$12$"),
                    QuestionOption(label="B", text="$13$"),
                    QuestionOption(label="C", text="$14$"),
                    QuestionOption(label="D", text="$15$"),
                    QuestionOption(label="E", text="$16$"),
                ],
                correctOption="B",
                hint="Como $y \\ge 1$, o valor de $x$ pode variar de $1$ até $13$, determinando um único $y = 14 - x$ em cada caso.",
                authorSolution=(
                    "Para que $x + y = 14$ com $x, y \\in \\{1, 2, \\dots, 18\\}$, o número $x$ pode assumir qualquer "
                    "valor de $1$ até $13$ (pois $y = 14 - x$ variará de $13$ até $1$, todos presentes no estojo amarelo).\n\n"
                    "Portanto, existem exatamente $13$ pares ordenados (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="pares = [(x, y) for x in range(1, 19) for y in range(1, 19) if x + y == 14]\nRESULT = str(len(pares))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (len(pares) == 13)\n",
            proofExpectedAnswer="13",
        ),
        # CAC2-13 (C)
        StagedCandidate(
            candidateId="CAC2-13", officialRefId="cactus:2022:Fase Única:Nível 2:Q03", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="sorteio de duas fichas em jogo de tabuleiro escolar",
            question=AuthorQuestionPayload(
                title="Somas extremas com chance única em dois conjuntos de 2 a 15",
                statement=(
                    "Em um jogo de mesa, dois jogadores giram duas rodas idênticas, cada uma numerada com os "
                    "inteiros de $2$ até $15$, e somam os dois números sorteados.\n\n"
                    "Determine o par de somas extremas que só consegue ocorrer por um único par de valores sorteados."
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2$ e $28$"),
                    QuestionOption(label="B", text="$3$ e $29$"),
                    QuestionOption(label="C", text="$4$ e $30$"),
                    QuestionOption(label="D", text="$5$ e $31$"),
                    QuestionOption(label="E", text="$6$ e $32$"),
                ],
                correctOption="C",
                hint="Apenas a menor soma possível (menor + menor) e a maior soma possível (maior + maior) ocorrem de uma única forma.",
                authorSolution=(
                    "Como os valores em cada roda vão de $2$ a $15$:\n\n"
                    "- Menor soma: $2 + 2 = 4$ (único par $(2, 2)$).\n"
                    "- Maior soma: $15 + 15 = 30$ (único par $(15, 15)$).\n\n"
                    "Todas as somas intermediárias (de $5$ a $29$) admitem pelo menos dois pares ordenados. "
                    "Logo, as somas procuradas são $4$ e $30$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from collections import Counter\nc = Counter(a+b for a in range(2,16) for b in range(2,16))\nuniq = sorted(k for k,v in c.items() if v == 1)\nRESULT = f'{uniq[0]}:{uniq[1]}'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (uniq == [4, 30])\n",
            proofExpectedAnswer="4:30",
        ),
        # CAC2-14 (D)
        StagedCandidate(
            candidateId="CAC2-14", officialRefId="cactus:2022:Fase Única:Nível 2:Q04", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="duas roletas de doze setores na gincana de matemática",
            question=AuthorQuestionPayload(
                title="Somas que aparecem de exatamente duas maneiras em duas roletas",
                statement=(
                    "Duas roletas coloridas (uma azul e outra laranja) são divididas em $12$ setores marcados "
                    "de $1$ até $12$. Ao girar ambas simultaneamente, anota-se o total obtido pela adição dos dois ponteiros.\n\n"
                    "Quais dois totais surgem a partir de exatamente $2$ resultados ordenados distintos?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2$ e $24$"),
                    QuestionOption(label="B", text="$3$ e $21$"),
                    QuestionOption(label="C", text="$3$ e $22$"),
                    QuestionOption(label="D", text="$3$ e $23$"),
                    QuestionOption(label="E", text="$4$ e $22$"),
                ],
                correctOption="D",
                hint="As somas extremas ($2$ e $24$) ocorrem $1$ vez cada; verifique as somas imediatamente vizinhas a esses extremos.",
                authorSolution=(
                    "Pela simetria da distribuição de somas em $\\{1, \\dots, 12\\} \\times \\{1, \\dots, 12\\}$:\n\n"
                    "- Soma $2$: apenas $(1, 1)$ ($1$ par).\n"
                    "- Soma $3$: $(1, 2)$ e $(2, 1)$ ($2$ pares).\n"
                    "- Soma $23$: $(11, 12)$ e $(12, 11)$ ($2$ pares).\n"
                    "- Soma $24$: apenas $(12, 12)$ ($1$ par).\n\n"
                    "Portanto, as somas com exatamente $2$ representações são $3$ e $23$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from collections import Counter\nc = Counter(a+b for a in range(1,13) for b in range(1,13))\ntwo = sorted(k for k,v in c.items() if v == 2)\nRESULT = f'{two[0]}:{two[1]}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (two == [3, 23])\n",
            proofExpectedAnswer="3:23",
        ),
        # CAC2-15 (E)
        StagedCandidate(
            candidateId="CAC2-15", officialRefId="cactus:2022:Fase Única:Nível 2:Q05", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="dois baralhos numerados de 1 a 25 no clube de jogos",
            question=AuthorQuestionPayload(
                title="Soma mais frequente ao sortear cartas de dois baralhos",
                statement=(
                    "No clube de jogos da escola, existem dois baralhos especiais — um cinza e um dourado — cada "
                    "qual com $25$ cartas marcadas com os inteiros de $1$ até $25$. Retira-se uma carta de cada baralho e somam-se "
                    "os dois valores.\n\n"
                    "Qual é a soma mais frequente nesse sorteio e quantos pares ordenados distintos produzem essa soma?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Soma $25$, com $24$ pares"),
                    QuestionOption(label="B", text="Soma $25$, com $25$ pares"),
                    QuestionOption(label="C", text="Soma $26$, com $23$ pares"),
                    QuestionOption(label="D", text="Soma $26$, com $24$ pares"),
                    QuestionOption(label="E", text="Soma $26$, com $25$ pares"),
                ],
                correctOption="E",
                hint="A soma mais frequente é aquela em que qualquer carta escolhida no primeiro baralho ($1$ a $25$) encontra um par válido no segundo.",
                authorSolution=(
                    "Para a soma $S = 1 + 25 = 26$, todo número $a \\in \\{1, 2, \\dots, 25\\}$ do baralho cinza "
                    "possui exatamente um complemento $b = 26 - a \\in \\{1, 2, \\dots, 25\\}$ no baralho dourado:\n\n"
                    "$$(1, 25), (2, 24), \\dots, (25, 1).$$\n\n"
                    "Isso totaliza $25$ pares ordenados, o máximo possível (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from collections import Counter\nc = Counter(a+b for a in range(1,26) for b in range(1,26))\ns, cnt = c.most_common(1)[0]\nRESULT = f'{s}:{cnt}'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (s == 26 and cnt == 25)\n",
            proofExpectedAnswer="26:25",
        ),
        # CAC2-16 (A)
        StagedCandidate(
            candidateId="CAC2-16", officialRefId="cactus:2022:Fase Única:Nível 2:Q06", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="bazar solidário de cadernos artesanais na escola",
            question=AuthorQuestionPayload(
                title="Meta do terceiro dia para esgotar o estoque do bazar",
                statement=(
                    "Um bazar solidário escolar começou a semana com um lote de $140$ cadernos artesanais. "
                    "Na segunda-feira foram vendidos $46$ cadernos e, na terça-feira, mais $52$ cadernos.\n\n"
                    "Quantos cadernos precisam ser vendidos na quarta-feira para encerrar exatamente todo o estoque?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$42$"),
                    QuestionOption(label="B", text="$44$"),
                    QuestionOption(label="C", text="$46$"),
                    QuestionOption(label="D", text="$48$"),
                    QuestionOption(label="E", text="$52$"),
                ],
                correctOption="A",
                hint="Some as vendas de segunda e terça-feira ($46 + 52$) e subtraia esse total de $140$.",
                authorSolution=(
                    "Nos dois primeiros dias foram vendidos $46 + 52 = 98$ cadernos. "
                    "Para zerar o estoque de $140$ unidades, restam:\n\n"
                    "$$140 - 98 = 42\\text{ cadernos}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="rest = 140 - (46 + 52)\nRESULT = str(rest)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (rest == 42)\n",
            proofExpectedAnswer="42",
        ),
        # CAC2-17 (B)
        StagedCandidate(
            candidateId="CAC2-17", officialRefId="cactus:2022:Fase Única:Nível 2:Q07", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="oficina comunitária de arranjos florais de papel",
            question=AuthorQuestionPayload(
                title="Tempo em horas para confeccionar 36 arranjos de papel",
                statement=(
                    "Uma artesã escolar precisa confeccionar $36$ arranjos de flores de papel para decorar o "
                    "auditório da formatura. Cada arranjo leva exatamente $15$ minutos para ficar pronto.\n\n"
                    "Trabalhando em ritmo constante, quantas horas de dedicação serão necessárias para concluir "
                    "todos os $36$ arranjos?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$8\\text{ h}$"),
                    QuestionOption(label="B", text="$9\\text{ h}$"),
                    QuestionOption(label="C", text="$10\\text{ h}$"),
                    QuestionOption(label="D", text="$11\\text{ h}$"),
                    QuestionOption(label="E", text="$12\\text{ h}$"),
                ],
                correctOption="B",
                hint="Lembre que $15$ minutos correspondem a $\\dfrac{1}{4}$ de hora (ou seja, $4$ arranjos por hora).",
                authorSolution=(
                    "Em minutos, o tempo total é $36 \\cdot 15 = 540$ minutos. Convertendo para horas:\n\n"
                    "$$\\frac{540}{60} = 9\\text{ horas}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="h = (36 * 15) // 60\nassert (36 * 15) % 60 == 0\nRESULT = str(h)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (h == 9)\n",
            proofExpectedAnswer="9",
        ),
        # CAC2-18 (C)
        StagedCandidate(
            candidateId="CAC2-18", officialRefId="cactus:2022:Fase Única:Nível 2:Q08", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="montagem de kits de boas-vindas para estudantes novatos",
            question=AuthorQuestionPayload(
                title="Limite máximo de kits completos de boas-vindas",
                statement=(
                    "Para receber os novos alunos, a coordenação escolar monta kits idênticos contendo exatamente "
                    "$3$ cadernos e $5$ lápis em cada sacola. No almoxarifado, há $58$ cadernos e $90$ lápis disponíveis.\n\n"
                    "Qual é o número máximo de kits completos que podem ser montados com esse estoque?"
                ),
                olympiad="cactus", level="Nível 2", topic="logica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15$"),
                    QuestionOption(label="B", text="$16$"),
                    QuestionOption(label="C", text="$18$"),
                    QuestionOption(label="D", text="$19$"),
                    QuestionOption(label="E", text="$20$"),
                ],
                correctOption="C",
                hint="Calcule quantos kits completos podem ser feitos considerando apenas os cadernos e apenas os lápis; o menor dos dois limites vence.",
                authorSolution=(
                    "Analisando cada material separadamente:\n\n"
                    "- Cadernos: $\\lfloor 58 \\div 3 \\rfloor = 19$ kits (sobraria $1$ caderno).\n"
                    "- Lápis: $90 \\div 5 = 18$ kits exatos.\n\n"
                    "Como os lápis se esgotam ao atingir $18$ kits, o máximo possível é $18$ kits completos (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="kits = min(58 // 3, 90 // 5)\nRESULT = str(kits)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (kits == 18)\n",
            proofExpectedAnswer="18",
        ),
        # CAC2-19 (D)
        StagedCandidate(
            candidateId="CAC2-19", officialRefId="cactus:2022:Fase Única:Nível 2:Q09", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="oficina escolar de panificação e armazenamento de farinha",
            question=AuthorQuestionPayload(
                title="Potes necessários para guardar toda a farinha da oficina",
                statement=(
                    "Para uma oficina escolar de culinária, foram comprados $4{,}5\\text{ kg}$ de farinha de trigo "
                    "a granel. Toda essa farinha precisa ser guardada em potes herméticos com capacidade máxima "
                    "de $350\\text{ g}$ cada um.\n\n"
                    "Quantos potes, no mínimo, são necessários para armazenar integralmente os $4{,}5\\text{ kg}$ de farinha?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$10$"),
                    QuestionOption(label="B", text="$11$"),
                    QuestionOption(label="C", text="$12$"),
                    QuestionOption(label="D", text="$13$"),
                    QuestionOption(label="E", text="$14$"),
                ],
                correctOption="D",
                hint="Converta $4{,}5\\text{ kg}$ para $4\\,500\\text{ g}$, divida por $350\\text{ g}$ e verifique se sobra farinha exigindo um pote adicional.",
                authorSolution=(
                    "Convertendo a massa total para gramas: $4{,}5\\text{ kg} = 4\\,500\\text{ g}$.\n\n"
                    "Dividindo por $350\\text{ g}$:\n\n"
                    "$$4\\,500 = 12 \\cdot 350 + 300.$$\n\n"
                    "Com $12$ potes cabem $4\\,200\\text{ g}$, restando $300\\text{ g}$ que exigem mais $1$ pote. "
                    "Logo, são necessários no mínimo $13$ potes (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\npotes = math.ceil(4500 / 350)\nRESULT = str(potes)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (potes == 13)\n",
            proofExpectedAnswer="13",
        ),
        # CAC2-20 (E)
        StagedCandidate(
            candidateId="CAC2-20", officialRefId="cactus:2022:Fase Única:Nível 2:Q10", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="oficina de chocolates artesanais para a feira cultural",
            question=AuthorQuestionPayload(
                title="Massa adicional de cacau para atender uma encomenda de caixas",
                statement=(
                    "Para a feira cultural, uma oficina estudantil recebeu encomenda de $12$ caixas pequenas "
                    "(com $180\\text{ g}$ de chocolate cada) e $8$ caixas grandes (com $320\\text{ g}$ de chocolate "
                    "cada). A despensa dispõe atualmente de $4{,}1\\text{ kg}$ de chocolate.\n\n"
                    "Quantos gramas adicionais de chocolate precisam ser providenciados para cumprir integralmente a encomenda?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$420\\text{ g}$"),
                    QuestionOption(label="B", text="$480\\text{ g}$"),
                    QuestionOption(label="C", text="$520\\text{ g}$"),
                    QuestionOption(label="D", text="$580\\text{ g}$"),
                    QuestionOption(label="E", text="$620\\text{ g}$"),
                ],
                correctOption="E",
                hint="Some a massa total das caixas em gramas e subtraia o estoque convertido ($4{,}1\\text{ kg} = 4\\,100\\text{ g}$).",
                authorSolution=(
                    "Calculando a massa total necessária em gramas:\n\n"
                    "$$12 \\cdot 180 + 8 \\cdot 320 = 2\\,160 + 2\\,560 = 4\\,720\\text{ g}.$$\n\n"
                    "Como o estoque atual equivale a $4{,}1\\text{ kg} = 4\\,100\\text{ g}$, faltam:\n\n"
                    "$$4\\,720 - 4\\,100 = 620\\text{ g}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="falta = (12 * 180 + 8 * 320) - 4100\nRESULT = str(falta)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (falta == 620)\n",
            proofExpectedAnswer="620",
        ),
        # CAC2-21 (A) — SVG
        StagedCandidate(
            candidateId="CAC2-21", officialRefId="cactus:2022:Fase Única:Nível 2:Q11", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="planta do espaço cultural estudantil com palco quadrado",
            question=AuthorQuestionPayload(
                title="Área reservada ao palco quadrado na planta cultural",
                statement=(
                    "A planta baixa a seguir mostra a organização de um espaço cultural escolar de $24\\text{ m}$ "
                    "por $16\\text{ m}$, destacando no canto superior esquerdo um palco em formato de quadrado "
                    "com lados de $9\\text{ m}$.\n\n"
                    "Qual é a área total ocupada exclusivamente pelo palco?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$81\\text{ m}^2$"),
                    QuestionOption(label="B", text="$90\\text{ m}^2$"),
                    QuestionOption(label="C", text="$100\\text{ m}^2$"),
                    QuestionOption(label="D", text="$108\\text{ m}^2$"),
                    QuestionOption(label="E", text="$121\\text{ m}^2$"),
                ],
                correctOption="A",
                hint="A área de um quadrado de lado $\\ell$ é calculada por $\\ell^2$.",
                authorSolution=(
                    "Como o palco é um quadrado de lado $9\\text{ m}$, sua área vale:\n\n"
                    "$$A_{\\text{palco}} = 9 \\cdot 9 = 81\\text{ m}^2.$$\n\n"
                    "Alternativa correta: A."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/planta-centro-cultural.svg",
                    alt="Planta baixa colorida de espaço cultural de 24 m por 16 m destacando palco quadrado de lado 9 m.",
                    caption="Figura — Planta do espaço cultural e do palco.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area = 9 * 9\nRESULT = str(area)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (area == 81)\n",
            proofExpectedAnswer="81", visualQaStatus="pending",
        ),
        # CAC2-22 (B) — SVG
        StagedCandidate(
            candidateId="CAC2-22", officialRefId="cactus:2022:Fase Única:Nível 2:Q12", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="cercamento do pomar comunitário escolar",
            question=AuthorQuestionPayload(
                title="Orçamento da cerca metálica para todo o contorno do pomar",
                statement=(
                    "O pomar comunitário de uma escola ocupa uma área retangular de $28\\text{ m}$ de comprimento "
                    "por $17\\text{ m}$ de largura, representada abaixo. A escola vai instalar tela metálica em "
                    "todo o perímetro do pomar ao custo de R$ 85,00 por metro linear instalado.\n\n"
                    "Quanto a escola desembolsará ao cercar integralmente os quatro lados do pomar?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 7.200,00"),
                    QuestionOption(label="B", text="R$ 7.650,00"),
                    QuestionOption(label="C", text="R$ 7.820,00"),
                    QuestionOption(label="D", text="R$ 8.100,00"),
                    QuestionOption(label="E", text="R$ 8.500,00"),
                ],
                correctOption="B",
                hint="Calcule primeiro o perímetro completo do retângulo $2 \\cdot (28 + 17)$ e depois multiplique por R$ 85,00.",
                authorSolution=(
                    "O perímetro total do pomar retangular é:\n\n"
                    "$$P = 2 \\cdot (28 + 17) = 2 \\cdot 45 = 90\\text{ m}.$$\n\n"
                    "Multiplicando pelo valor do metro linear (R$ 85,00):\n\n"
                    "$$90 \\cdot 85 = 7\\,650\\text{ reais}.$$\n\n"
                    "Portanto, o custo total será R$ 7.650,00 (alternativa B)."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/cerca-parque-retangular.svg",
                    alt="Esquema colorido de pomar retangular de 28 m por 17 m com contorno tracejado representando a cerca metálica.",
                    caption="Figura — Dimensões do pomar escolar a ser cercado.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="custo = 2 * (28 + 17) * 85\nRESULT = str(custo)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (custo == 7650)\n",
            proofExpectedAnswer="7650", visualQaStatus="pending",
        ),
        # CAC2-23 (C) — SVG
        StagedCandidate(
            candidateId="CAC2-23", officialRefId="cactus:2022:Fase Única:Nível 2:Q13", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="canteiro triangular de ervas aromáticas no parque escolar",
            question=AuthorQuestionPayload(
                title="Área do canteiro triangular de ervas aromáticas",
                statement=(
                    "No parque da escola, um canteiro de ervas aromáticas foi construído em formato triangular "
                    "com base medindo $14\\text{ m}$ e altura relativa a essa base medindo $9\\text{ m}$, "
                    "conforme desenhado na figura abaixo.\n\n"
                    "Quanto mede a superfície total desse canteiro?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$46\\text{ m}^2$"),
                    QuestionOption(label="B", text="$56\\text{ m}^2$"),
                    QuestionOption(label="C", text="$63\\text{ m}^2$"),
                    QuestionOption(label="D", text="$72\\text{ m}^2$"),
                    QuestionOption(label="E", text="$126\\text{ m}^2$"),
                ],
                correctOption="C",
                hint="A área de qualquer triângulo é igual à metade do produto da base pela altura ($A = \\dfrac{b \\cdot h}{2}$).",
                authorSolution=(
                    "Aplicando a fórmula da área do triângulo:\n\n"
                    "$$A = \\frac{14 \\cdot 9}{2} = 7 \\cdot 9 = 63\\text{ m}^2.$$\n\n"
                    "Alternativa correta: C."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/canteiro-triangular-quadra.svg",
                    alt="Ilustração de canteiro triangular verde com base de 14 m e altura perpendicular de 9 m.",
                    caption="Figura — Canteiro triangular com base 14 m e altura 9 m.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area = (14 * 9) // 2\nRESULT = str(area)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (area == 63)\n",
            proofExpectedAnswer="63", visualQaStatus="pending",
        ),
        # CAC2-24 (D) — SVG
        StagedCandidate(
            candidateId="CAC2-24", officialRefId="cactus:2022:Fase Única:Nível 2:Q14", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="distribuição de espaços livres no pátio escolar",
            question=AuthorQuestionPayload(
                title="Área livre de recreio no pátio com três setores ocupados",
                statement=(
                    "Um pátio escolar retangular de $26\\text{ m}$ por $15\\text{ m}$ abriga três setores que não "
                    "se sobrepõem, ilustrados na planta abaixo: uma quadra retangular de $12\\text{ m} \\times 8\\text{ m}$, "
                    "um palco retangular de $6\\text{ m} \\times 5\\text{ m}$ e um jardim triangular de catetos "
                    "$8\\text{ m}$ e $6\\text{ m}$. Todo o restante é espaço livre para o recreio.\n\n"
                    "Quantos metros quadrados correspondem ao espaço livre do pátio?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$210\\text{ m}^2$"),
                    QuestionOption(label="B", text="$220\\text{ m}^2$"),
                    QuestionOption(label="C", text="$230\\text{ m}^2$"),
                    QuestionOption(label="D", text="$240\\text{ m}^2$"),
                    QuestionOption(label="E", text="$254\\text{ m}^2$"),
                ],
                correctOption="D",
                hint="Calcule a área total do pátio ($26 \\cdot 15$) e subtraia a soma das áreas da quadra, do palco e do triângulo.",
                authorSolution=(
                    "A área total do pátio retangular vale $26 \\cdot 15 = 390\\text{ m}^2$.\n\n"
                    "As áreas dos três setores ocupados são:\n\n"
                    "- Quadra: $12 \\cdot 8 = 96\\text{ m}^2$.\n"
                    "- Palco: $6 \\cdot 5 = 30\\text{ m}^2$.\n"
                    "- Jardim triangular: $\\dfrac{8 \\cdot 6}{2} = 24\\text{ m}^2$.\n\n"
                    "Somando os setores ocupados: $96 + 30 + 24 = 150\\text{ m}^2$. Logo, o espaço livre mede:\n\n"
                    "$$390 - 150 = 240\\text{ m}^2.$$\n\n"
                    "Alternativa correta: D."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/patio-subtracao-areas.svg",
                    alt="Planta colorida de pátio escolar de 26 m por 15 m contendo quadra de 12 por 8 m, palco de 6 por 5 m e jardim triangular de 8 por 6 m.",
                    caption="Figura — Planta do pátio com três setores internos.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="livre = 26*15 - (12*8 + 6*5 + (8*6)//2)\nRESULT = str(livre)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (livre == 240)\n",
            proofExpectedAnswer="240", visualQaStatus="pending",
        ),
        # CAC2-25 (E) — SVG
        StagedCandidate(
            candidateId="CAC2-25", officialRefId="cactus:2022:Fase Única:Nível 2:Q15", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="implantação de bicicletário trapezoidal na lateral da escola",
            question=AuthorQuestionPayload(
                title="Superfície do bicicletário trapezoidal da escola",
                statement=(
                    "Para incentivar o uso de bicicletas, uma escola construiu um bicicletário coberto em formato "
                    "de trapézio, com base maior medindo $14\\text{ m}$, base menor medindo $10\\text{ m}$ e "
                    "altura (distância perpendicular entre as bases) igual a $6\\text{ m}$, conforme o desenho.\n\n"
                    "Quantos metros quadrados mede o piso reservado para esse bicicletário?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$54\\text{ m}^2$"),
                    QuestionOption(label="B", text="$60\\text{ m}^2$"),
                    QuestionOption(label="C", text="$64\\text{ m}^2$"),
                    QuestionOption(label="D", text="$68\\text{ m}^2$"),
                    QuestionOption(label="E", text="$72\\text{ m}^2$"),
                ],
                correctOption="E",
                hint="A área de um trapézio é dada pela média das bases multiplicada pela altura: $A = \\dfrac{(B + b) \\cdot h}{2}$.",
                authorSolution=(
                    "Aplicando a fórmula da área do trapézio com $B = 14\\text{ m}$, $b = 10\\text{ m}$ e $h = 6\\text{ m}$:\n\n"
                    "$$A = \\frac{(14 + 10) \\cdot 6}{2} = \\frac{24 \\cdot 6}{2} = 12 \\cdot 6 = 72\\text{ m}^2.$$\n\n"
                    "Alternativa correta: E."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/bicicletario-trapezio.svg",
                    alt="Ilustração de bicicletário em formato de trapézio com base maior de 14 m, base menor de 10 m e altura de 6 m.",
                    caption="Figura — Dimensões do bicicletário trapezoidal.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area = ((14 + 10) * 6) // 2\nRESULT = str(area)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (area == 72)\n",
            proofExpectedAnswer="72", visualQaStatus="pending",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "cactus/rampa-teatro-pitagoras.svg": build_svg_mastro_pitagoras(),
        "cactus/praca-circular-jardim.svg": build_svg_praca_circular(),
        "cactus/planta-centro-cultural.svg": build_svg_planta_palco(),
        "cactus/cerca-parque-retangular.svg": build_svg_terreno_cerca(),
        "cactus/canteiro-triangular-quadra.svg": build_svg_jardim_triangular(),
        "cactus/patio-subtracao-areas.svg": build_svg_patio_subtracao(),
        "cactus/bicicletario-trapezio.svg": build_svg_bicicletario_trapezio(),
    }
    for rel, content in svg_map.items():
        dst = STAGING_FIGURES_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")

    candidates = build_staged_candidates()
    STAGING_BATCH_PATH.write_text(json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2), encoding="utf-8")

    ckpt = CheckpointManager()
    for c in candidates:
        ckpt.update_item(c.officialRefId, status="staged", batch_id=BATCH_ID, candidate_id=c.candidateId)
    ckpt.register_batch(BATCH_ID, {"stage": "phase2_staging", "olympiad": "cactus", "count": len(candidates), "figures": len(svg_map), "batchPath": str(STAGING_BATCH_PATH)})
    ckpt.save()
    print(json.dumps({"batchId": BATCH_ID, "cardsSaved": len(cards), "candidatesStaged": len(candidates), "svgs": list(svg_map.keys())}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
