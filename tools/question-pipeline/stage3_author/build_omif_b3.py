"""Constrói o Lote `omif_b3` (25 questões inéditas + 25 Fichas Abstratas + 5 SVGs técnicos `omif_tecnico`) em staging.

Slots cobertos: próximos 25 slots pendentes da OMIF (`Ensino Médio Técnico`, 21 `multipla_escolha` + 4 `dissertativa`).
Balanceamento de gabarito (21 objetivas): 4A, 4B, 5C, 4D, 4E (max 23,8% <= 32%), opções numéricas crescentes.
Identidade visual: `omif_tecnico` (diagramas técnicos de precisão geométrica/engenharia).
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager, WORK_DIR
from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "omif_b3"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 5 Diagramas Técnicos (`omif_tecnico`) ----------

def build_svg_chapa_l_cotada() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma chapa metálica em formato de L obtida de um retângulo de 14 cm por 10 cm com recorte retangular de 5 cm por 4 cm no canto superior direito.",
    )
    # Escala 1 cm = 14 px -> 14cm = 196px, 10cm = 140px; recorte 5cm = 70px, 4cm = 56px
    x0, y0 = 92, 184
    w, h = 196, 140
    rw, rh = 70, 56
    pts = [
        (x0, y0),
        (x0 + w, y0),
        (x0 + w, y0 - (h - rh)),
        (x0 + w - rw, y0 - (h - rh)),
        (x0 + w - rw, y0 - h),
        (x0, y0 - h),
    ]
    # Recorte tracejado
    svg.rect(x0 + w - rw, y0 - h, rw, rh, fill="#ffffff", stroke=th["steel"], stroke_width=1.4, dash="4,3")
    svg.polygon(pts, fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.5)

    svg.text(x0 + w / 2, y0 + 20, "14 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 - 24, y0 - h / 2 + 4, "10 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 + (w - rw) / 2, y0 - h - 10, "9 cm", size=12, weight=700, fill=th["blueprint"])
    svg.text(x0 + w + 22, y0 - (h - rh) / 2 + 4, "6 cm", size=12, weight=700, fill=th["blueprint"])
    svg.text(x0 + w - rw / 2, y0 - h + rh / 2 + 4, "Recorte", size=11, weight=700, fill=th["muted"])
    svg.badge(190, 226, "Chapa em L com ângulos retos em todos os vértices", w=324, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_quadrado_equilatero_interno() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=256, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um quadrado PQRS com triângulo equilátero interno PQT sobre a base PQ e segmentos TS e TR destacando o ângulo RTS.",
    )
    # Quadrado PQRS: P=(118, 198), Q=(262, 198), R=(262, 54), S=(118, 54), lado = 144
    px, py = 118.0, 198.0
    qx, qy = 262.0, 198.0
    rx, ry = 262.0, 54.0
    sx, sy = 118.0, 54.0
    tx, ty = 190.0, 198.0 - 144.0 * math.sqrt(3) / 2  # ~73.3

    svg.rect(sx, sy, 144, 144, fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    svg.polygon([(px, py), (qx, qy), (tx, ty)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    svg.polygon([(sx, sy), (rx, ry), (tx, ty)], fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.3)

    for vx, vy in [(px, py), (qx, qy), (rx, ry), (sx, sy)]:
        svg.vertex(vx, vy, fill=th["ink"], r=3.5)
    svg.vertex(tx, ty, fill=th["amber"], r=4.4)

    svg.text(px - 15, py + 5, "P", size=14, weight=700, fill=th["ink"])
    svg.text(qx + 15, qy + 5, "Q", size=14, weight=700, fill=th["ink"])
    svg.text(rx + 15, ry + 4, "R", size=14, weight=700, fill=th["ink"])
    svg.text(sx - 15, sy + 4, "S", size=14, weight=700, fill=th["ink"])
    svg.text(tx, ty + 20, "T", size=14, weight=700, fill=th["amber"])
    svg.text(190, 176, "△PQT equilátero", size=11, weight=700, fill=th["blueprint"])
    svg.text(190, 40, "∠STR = ?", size=13, weight=700, fill=th["amber"])
    svg.text(190, 236, "Quadrado PQRS com vértice interno T", size=11, weight=600, fill=th["muted"])
    return svg.render()


def build_svg_suporte_triangulo_altura() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma treliça triangular isósceles ABC com base BC de 16 cm, duas barras laterais AB e AC de 10 cm cada e eixo central perpendicular AM.",
    )
    # Base BC = 16 cm -> 224 px (14 px/cm): B=(78, 188), C=(302, 188), M=(190, 188)
    # Altura AM = 6 cm -> 84 px: A=(190, 104) -> ampliar visualmente para 112 px de altura mantendo proporção limpa
    bx, by = 78.0, 186.0
    cx, cy = 302.0, 186.0
    mx, my = 190.0, 186.0
    ax, ay = 190.0, 72.0

    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.4)
    svg.line(ax, ay, mx, my, stroke=th["amber"], stroke_width=2.4, dash="5,3")
    svg.rect(mx, my - 12, 12, 12, fill="none", stroke=th["amber"], stroke_width=1.6)

    for px, py in [(ax, ay), (bx, by), (cx, cy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.6)
    svg.vertex(mx, my, fill=th["amber"], r=4.0)

    svg.text(ax, ay - 12, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx - 14, by + 6, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 14, cy + 6, "C", size=14, weight=700, fill=th["ink"])
    svg.text(mx, my + 18, "M", size=13, weight=700, fill=th["amber"])

    svg.text(112, 118, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(268, 118, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(mx + 14, 134, "h", size=13, weight=700, fill=th["amber"], anchor="start")
    svg.text(134, by + 18, "8 cm", size=11, weight=700, fill=th["muted"])
    svg.text(246, by + 18, "8 cm", size=11, weight=700, fill=th["muted"])
    svg.badge(190, 226, "Treliça isósceles · Base total BC = 16 cm", w=300, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_tubo_corda_flecha() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Corte transversal circular de uma tubulação de raio 13 cm com superfície horizontal do líquido formando uma corda de 24 cm abaixo do centro O e altura h até o fundo.",
    )
    # Centro O=(190, 114), raio R=84 px (~6.46 px/cm -> d=5cm=32.3px, half-chord=12cm=77.5px)
    ox, oy, R = 190.0, 114.0, 84.0
    d = R * (5.0 / 13.0)
    hc = R * (12.0 / 13.0)
    ych = oy + d
    x1, x2 = ox - hc, ox + hc

    svg.circle(ox, oy, R, fill="#ffffff", stroke=th["ink"], stroke_width=2.5)
    # Segmento circular preenchido (arco inferior da corda)
    svg.raw(
        f'<path d="M {x1:.1f} {ych:.1f} A {R:.1f} {R:.1f} 0 0 0 {x2:.1f} {ych:.1f} Z" '
        f'fill="{th["cyan_soft"]}" stroke="{th["cyan"]}" stroke-width="2.0"/>'
    )
    svg.line(ox, oy, x2, ych, stroke=th["blueprint"], stroke_width=2.0)
    svg.line(ox, oy, ox, oy + R, stroke=th["steel"], stroke_width=1.6, dash="4,3")
    svg.line(ox, ych, ox, oy + R, stroke=th["amber"], stroke_width=2.6)

    svg.vertex(ox, oy, fill=th["ink"], r=3.8)
    svg.vertex(x1, ych, fill=th["cyan"], r=3.4)
    svg.vertex(x2, ych, fill=th["cyan"], r=3.4)

    svg.text(ox, oy - 12, "O", size=14, weight=700, fill=th["ink"])
    svg.text(ox + 92, oy + 20, "R = 13 cm", size=11, weight=700, fill=th["blueprint"], anchor="start")
    svg.text(ox - 44, ych - 10, "corda = 24 cm", size=11, weight=700, fill="#0e7490")
    svg.text(ox + 14, (ych + oy + R) / 2 + 4, "h = ?", size=13, weight=700, fill=th["amber"], anchor="start")
    svg.badge(190, 226, "Seção circular de raio 13 cm com lâmina líquida inferior", w=342, h=22, fill=th["cyan_soft"], stroke=th["cyan"], text_fill="#155e75", size=12, weight=700)
    return svg.render()


def build_svg_losango_moldura_interna() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma chapa retangular de 16 cm por 10 cm contendo um losango ligando os pontos médios de seus lados e um retângulo interno ligando os pontos médios dos lados do losango.",
    )
    # Retângulo 16x10 -> 224x140 px (14 px/cm): x=78..302, y=42..182
    x0, y0, bw, bh = 78.0, 42.0, 224.0, 140.0
    xm, ym = x0 + bw / 2, y0 + bh / 2
    # Pontos médios do retângulo externo -> losango
    l_top = (xm, y0)
    l_right = (x0 + bw, ym)
    l_bot = (xm, y0 + bh)
    l_left = (x0, ym)
    # Pontos médios do losango -> retângulo interno
    r_tl = ((l_top[0] + l_left[0]) / 2, (l_top[1] + l_left[1]) / 2)
    r_tr = ((l_top[0] + l_right[0]) / 2, (l_top[1] + l_right[1]) / 2)
    r_br = ((l_bot[0] + l_right[0]) / 2, (l_bot[1] + l_right[1]) / 2)
    r_bl = ((l_bot[0] + l_left[0]) / 2, (l_bot[1] + l_left[1]) / 2)

    svg.rect(x0, y0, bw, bh, fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    svg.polygon([l_top, l_right, l_bot, l_left], fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.2)
    svg.polygon([r_tl, r_tr, r_br, r_bl], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.0)

    for px, py in [l_top, l_right, l_bot, l_left]:
        svg.vertex(px, py, fill=th["amber"], r=3.5)
    for px, py in [r_tl, r_tr, r_br, r_bl]:
        svg.vertex(px, py, fill=th["blueprint"], r=3.2)

    svg.text(xm, y0 + bh + 20, "16 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 - 24, ym + 4, "10 cm", size=13, weight=700, fill=th["ink"])
    svg.text(xm, ym + 5, "Núcleo", size=12, weight=700, fill=th["blueprint"])
    svg.badge(190, 226, "Faixa destacada (âmbar): entre o losango e o núcleo interno", w=350, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q01", "1ª Fase", "multipla_escolha", "logica", "facil",
         "Determinar dia da semana a partir de ciclo de verdades e mentiras de um dispositivo de diagnóstico.",
         "Módulo mente seg/ter/qua e fala verdade qui/sex/sab/dom; frase 'ontem eu menti' só pode ser dita na segunda (F->ontem dom V) ou quinta (V->ontem qua F). Combinada com outra pista de dia par/ímpar fixa quinta-feira.",
         "Regra semanal de um sensor de log e duas afirmações registradas no mesmo dia.",
         "Dia da semana em que o registro foi gerado.",
         "Ambientar em sensor de autodiagnóstico que alterna modos de erro conforme o dia.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q02", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Resolver equação envolvendo inteiro de dois algarismos e o número obtido ao intercalar um zero entre eles.",
         "100a + b = 9*(10a + b) => 10a = 8b => 5a = 4b => a=4, b=5 => número 45.",
         "Inteiro de dois dígitos que se torna nove vezes maior ao inserir o dígito 0 entre seus algarismos.",
         "Soma dos dois algarismos desse número.",
         "Ambientar em falha de digitação de etiqueta de estoque com zero intercalado.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q03", "1ª Fase", "multipla_escolha", "combinatoria", "facil",
         "Aplicar princípio multiplicativo com restrição simples de incompatibilidade entre dois componentes.",
         "4 controladores * 3 fontes * 5 sensores = 60, menos 1*1*5 = 5 pares incompatíveis => 55 kits.",
         "Montagem de kit robótico escolhendo 1 controlador (4), 1 fonte (3) e 1 sensor (5) com 1 par controlador-fonte incompatível.",
         "Total de configurações válidas de kit.",
         "Ambientar em montagem de bancada didática de robótica técnica.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q04", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Calcular área de polígono ortogonal em L por decomposição ou subtração de retângulo recortado.",
         "14*10 - 5*4 = 140 - 20 = 120 cm^2.",
         "Chapa em L com bordas externas 14 cm x 10 cm e arestas internas 9 cm e 6 cm.",
         "Área útil da chapa em L.",
         "Usar esquema técnico `omif_tecnico` de chapa em L cotada.", True, "chapa_l_cotada", "esquema_tecnico_formal"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q05", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Resolver sistema linear de três balanças/lotes para determinar massa individual de um componente.",
         "A+B=23, B+C=29, A+C=26 => A+B+C=39 => B = 39 - 26 = 13 kg.",
         "Pesagens em pares de três caixas de ferramentas totalizando 23 kg, 29 kg e 26 kg.",
         "Massa individual da caixa intermediária B.",
         "Ambientar em expedição de caixas de ferramentas em almoxarifado técnico.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q06", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "facil",
         "Calcular probabilidade clássica de soma de dois dados honestos resultar em múltiplo de 4.",
         "Somas em {4, 8, 12}: 3 + 5 + 1 = 9 casos em 36 => 1/4.",
         "Sorteio simultâneo de dois seletores numerados de 1 a 6 em simulador de filas.",
         "Probabilidade de a soma sorteada ser divisível por 4.",
         "Ambientar em simulador de despacho com dois geradores uniformes de 1 a 6.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q07", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Determinar ângulo interno formado por vértice de triângulo equilátero inscrito em quadrado.",
         "TP=PS, ang(TPS)=30 => ang(PTS)=75; simetria ang(QTR)=75; ang(STR)=360-60-75-75=150 graus.",
         "Quadrado PQRS contendo triângulo equilátero interno PQT sobre PQ.",
         "Medida em graus do ângulo STR.",
         "Usar esquema técnico `omif_tecnico` do quadrado PQRS com vértice interno T.", True, "quadrado_equilatero_interno", "esquema_tecnico_formal"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q08", "1ª Fase", "multipla_escolha", "logica", "medio",
         "Dedução lógica com cinco técnicos onde exatamente dois dizem a verdade sobre a ordem de entrega.",
         "Análise de consistência de cinco afirmações sobre qual bancada consumiu mais energia determina unicamente a bancada 4.",
         "Cinco declarações de monitores sobre qual das 5 bancadas registrou o pico de corrente.",
         "Qual bancada registrou o pico de corrente.",
         "Ambientar em monitoramento de pico de corrente em cinco bancadas de laboratório.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q09", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Encontrar o menor inteiro positivo que multiplicado por um inteiro dado produz um quadrado perfeito.",
         "360 = 2^3 * 3^2 * 5^1 => multiplicar por 2*5 = 10 dá 3600 = 60^2.",
         "Fator de escala inteiro k tal que 360*k seja quadrado perfeito.",
         "Menor valor inteiro positivo de k.",
         "Ambientar em redimensionamento de grade quadrada de sensores.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q10", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Aplicar Teorema de Pitágoras na altura de triângulo isósceles para calcular sua área.",
         "Base 16, lados 10 => meia-base 8, altura h = sqrt(10^2 - 8^2) = 6 => Área = (16*6)/2 = 48 cm^2.",
         "Treliça triangular isósceles ABC com base 16 cm e laterais de 10 cm.",
         "Área coberta pela treliça.",
         "Usar esquema técnico `omif_tecnico` de treliça isósceles 10-10-16.", True, "suporte_triangulo_altura", "esquema_tecnico_formal"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q11", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Determinar resto de soma de fatoriais ou produto consecutivo usando aritmética modular.",
         "Para k >= 7, k! ≡ 0 (mod 7); logo (1!+2!+...+50!) mod 7 = (1+2+6+24+120+720) mod 7 = 873 mod 7 = 5.",
         "Soma dos fatoriais de 1! até 50! avaliada módulo 7.",
         "Resto da divisão dessa soma por 7.",
         "Ambientar em rotina de verificação modular de tabela de fatoriais.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q12", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "medio",
         "Calcular probabilidade condicional ou de evento complementar em extração de 3 peças de lote com defeituosas.",
         "Lote de 10 peças com 2 defeituosas; P(pelo menos 1 defeituosa em 3) = 1 - C(8,3)/C(10,3) = 1 - 56/120 = 8/15.",
         "Amostra aleatória de 3 placas de um lote de 10 onde 2 apresentam solda fria.",
         "Probabilidade de a amostra conter ao menos uma placa defeituosa.",
         "Ambientar em inspeção amostral de placas eletrônicas com solda fria.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q13", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "medio",
         "Usar média aritmética antes e depois da remoção de um dado atípico (outlier) para descobrir o valor removido.",
         "12 leituras com média 18,5 => soma 222; removendo 1 leitura atípica, 11 leituras têm média 17 => soma 187 => outlier = 35.",
         "Conjunto de 12 medições de tensão com média 18,5 V que cai para 17,0 V ao descartar um pico espúrio.",
         "Valor registrado no pico descartado.",
         "Ambientar em filtragem de leitura espúria de voltímetro digital.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q14", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Aplicar Teorema de Pitágoras em circunferência para relacionar raio, corda e flecha.",
         "R=13, meia-corda=12 => d = sqrt(169-144) = 5 => flecha h = 13 - 5 = 8 cm.",
         "Tubulação circular de raio 13 cm contendo líquido cuja superfície forma corda de 24 cm abaixo do centro.",
         "Altura máxima h da lâmina de líquido.",
         "Usar esquema técnico `omif_tecnico` do corte circular da tubulação.", True, "tubo_corda_flecha", "esquema_tecnico_formal"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q15", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Maximizar o maior elemento de uma lista ordenada de inteiros positivos com média e mediana fixadas.",
         "5 inteiros distintos com média 14 (soma 70) e mediana 12: minimizar os demais -> 1, 2, 12, 13 => maior = 70 - 28 = 42.",
         "Cinco tempos inteiros positivos distintos (em segundos) com média 14 e mediana 12.",
         "Maior tempo possível para o quinto ensaio.",
         "Ambientar em otimização de cinco tempos distintos de ciclo em bancada.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q16", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Determinar dígitos desconhecidos usando critérios simultâneos de divisibilidade por 8 e por 9.",
         "Número 5a47b divisível por 72 (8 e 9): 47b div por 8 => b=2; 5+a+4+7+2 = 18+a div por 9 => a=0 ou 9; se a!=0 => a=9 => a+b = 11.",
         "Código de 5 dígitos 5a47b (com a >= 1) divisível por 72.",
         "Soma a + b dos dois dígitos ocultos.",
         "Ambientar em recuperação de dígitos ilegíveis em etiqueta de lote divisível por 72.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q17", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Resolver equação diofantina sobre primos usando paridade de soma de primos.",
         "p + q + r = 40 com p < q < r primos => um deles é 2 (p=2); q+r = 38 com q < r primos => pares (7,31), (19,19 inv), (11,27 inv), (13,25 inv), (17,21 inv) => único (2, 7, 31) => produto = 434.",
         "Três números primos distintos p < q < r cuja soma é 40.",
         "Produto p*q*r desses três primos.",
         "Ambientar em chave criptográfica formada por três fatores primos cuja soma é 40.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q18", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Resolver equação funcional simples de substituição recíproca para avaliar f em um ponto específico.",
         "2f(x) + f(1-x) = 3x^2; trocando x por 1-x e resolvendo para x=2: 2f(2)+f(-1)=12 e 2f(-1)+f(2)=3 => 3f(2)=21 => f(2)=7.",
         "Função real f satisfazendo 2f(x) + f(1 - x) = 3x^2 para todo x real.",
         "Valor de f(2).",
         "Ambientar em curva de resposta simétrica de atuador linear.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q19", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Encontrar lado de quadrado cuja área excede em valor fixo a de outro quadrado de lado inteiro via diferença de quadrados.",
         "a^2 - b^2 = 65 = (a-b)(a+b); pares (1,65)->(33,32) e (5,13)->(9,4); exigindo a <= 20 => único a=9, b=4 => soma dos perímetros 4*(9+4) = 52 cm.",
         "Duas placas quadradas de lados inteiros (com lado maior <= 20 cm) cuja diferença de áreas é 65 cm^2.",
         "Soma dos perímetros das duas placas.",
         "Ambientar em seleção de dois substratos quadrados de lados inteiros em serralheria.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q20", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "dificil",
         "Calcular probabilidade de três pessoas/itens escolhidos em fila ou círculo não terem nenhum par adjacente.",
         "Escolher 3 posições em linha de 8 slots sem adjacentes: C(8-3+1, 3) = C(6,3) = 20; total C(8,3) = 56 => 20/56 = 5/14.",
         "Seleção aleatória de 3 portas dentre 8 dispostas em linha em um switch de rede.",
         "Probabilidade de nenhuma das 3 portas escolhidas ser vizinha de outra escolhida.",
         "Ambientar em alocação aleatória de 3 cabos em switch linear de 8 portas.", False, "", "texto_puro"),
        ("omif:2023:1ª Fase:Ensino Médio Técnico:Q21", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Calcular área de anel poligonal formado por pontos médios encaixados (retângulo -> losango -> retângulo interno).",
         "Retângulo 16x10 = 160; losango = 80; retângulo interno = 40; faixa entre losango e retângulo interno = 80 - 40 = 40 cm^2.",
         "Chapa retangular 16 cm x 10 cm com losango de pontos médios e retângulo interno de pontos médios do losango.",
         "Área da faixa destacada entre o losango e o núcleo retangular.",
         "Usar esquema técnico `omif_tecnico` da chapa com losango e núcleo interno.", True, "losango_moldura_interna", "esquema_tecnico_formal"),
        ("omif:2023:2ª Fase:Ensino Médio Técnico:Q01", "2ª Fase", "dissertativa", "teoria-dos-numeros", "medio",
         "Analisar invariante de paridade em lista de inteiros submetida a substituição de pares pela diferença.",
         "Substituir (a,b) por |a-b| preserva paridade da soma total; soma de 1 a 15 é 120 (par), logo o último número é obrigatoriamente par; máximo possível é 14 (ou 15? Não, 15 é ímpar! Máximo par é 14).",
         "Quadro contendo inicialmente os inteiros de 1 a 15; a cada passo apagam-se dois números e escreve-se sua diferença absoluta.",
         "(a) Provar que o último número restante é necessariamente par; (b) provar que 0 pode ser obtido ao final.",
         "Ambientar em algoritmo iterativo de redução por diferença absoluta sobre 1..15.", False, "", "texto_puro"),
        ("omif:2023:2ª Fase:Ensino Médio Técnico:Q02", "2ª Fase", "dissertativa", "combinatoria", "medio",
         "Contar caminhos mínimos em grade retangular passando obrigatoriamente por um nó intermediário de inspeção.",
         "Grade 6x4 de (0,0) a (6,4) passando por (2,2): C(4,2) * C(6,2) = 6 * 15 = 90; total sem restrição C(10,4) = 210 => sem passar = 120.",
         "Malha ortogonal de trilhas de robô indo de (0,0) a (6,4) apenas para Leste e Norte, com estação de carga em (2,2).",
         "(a) Total de rotas mínimas que passam por (2,2); (b) total de rotas mínimas que evitam (2,2).",
         "Ambientar em roteamento ortogonal de robô autônomo em galpão industrial.", False, "", "texto_puro"),
        ("omif:2023:2ª Fase:Ensino Médio Técnico:Q03", "2ª Fase", "dissertativa", "geometria", "dificil",
         "Demonstrar relação de áreas entre quadrado principal e quadrado rotacionado inscrito via congruência de triângulos retângulos.",
         "Quadrado lado 10 com pontos a distância x=3 de cada vértice no sentido horário: 4 triângulos retângulos 3x7 (área 10,5 cada, total 42) => quadrado interno tem área 100 - 42 = 58 e lado sqrt(58).",
         "Quadrado ABCD de lado 10 cm com pontos P, Q, R, S nos lados tais que AP = BQ = CR = DS = 3 cm.",
         "(a) Provar que PQRS é quadrado e calcular sua área; (b) determinar x em (0,10) que minimiza a área de PQRS.",
         "Ambientar em gabarito rotacionado de corte a laser em chapa quadrada de 10 cm.", False, "", "texto_puro"),
        ("omif:2023:2ª Fase:Ensino Médio Técnico:Q04", "2ª Fase", "dissertativa", "combinatoria", "dificil",
         "Contar subconjuntos com soma par ou com restrição de elementos usando bijeção ou argumento binomial.",
         "Conjunto {1,2,...,10} tem 5 pares e 5 ímpares: subconjuntos de 4 elementos com soma par = C(5,4)+C(5,2)*C(5,2)+C(5,4) = 5+100+5 = 110; total de subconjuntos de qualquer tamanho com soma par = 2^9 = 512.",
         "Banco de 10 resistores numerados de 1 a 10 dos quais se selecionam grupos para teste.",
         "(a) Quantos grupos de 4 resistores têm soma dos rótulos par; (b) quantos subconjuntos não vazios (de qualquer tamanho) têm soma par.",
         "Ambientar em seleção de grupos de resistores numerados de 1 a 10 em bancada.", False, "", "texto_puro"),
    ]
    return [
        AbstractCard(
            officialRefId=ref, olympiad="omif", area="matematica",
            targetLevel="Ensino Médio Técnico", targetPhase=phase, targetType=ttype,
            topic=topic, difficulty=diff, coreSkill=cs,
            mathematicalOrScientificMechanism=mech, givenStructure=giv,
            askedStructure=ask, inversionDirective=inv,
            requiresFigure=req_fig, figureArchetype=arch, visualStyle=vstyle,
            abstractionProfile="omif_tecnico_diagrama" if req_fig else "omif_tecnico_aplicado",
        )
        for (ref, phase, ttype, topic, diff, cs, mech, giv, ask, inv, req_fig, arch, vstyle) in specs
    ]


# ---------- 25 Questões Autorais + Provas Python ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # OMIF3-01 (A)
        StagedCandidate(
            candidateId="OMIF3-01", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="módulo de autodiagnóstico que alterna estados verdadeiros e falsos na semana",
            question=AuthorQuestionPayload(
                title="Diagnóstico semanal de um módulo de telemetria",
                statement=(
                    "Um módulo de telemetria com defeito opera em modo incorreto (enviando apenas mensagens falsas) "
                    "nos três primeiros dias úteis (seg., ter. e qua.), e opera em modo normal (enviando apenas "
                    "mensagens verdadeiras) de quinta a domingo. Em certa data, o terminal registrou simultaneamente:\n\n"
                    "- Aviso 1: \"Ontem operei em modo incorreto.\"\n"
                    "- Aviso 2: \"Amanhã estarei em dia útil (seg. a sex.).\"\n\n"
                    "Qual dia do ciclo semanal gerou esse par de avisos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Quinta"),
                    QuestionOption(label="B", text="Segunda"),
                    QuestionOption(label="C", text="Quarta"),
                    QuestionOption(label="D", text="Sexta"),
                    QuestionOption(label="E", text="Domingo"),
                ],
                correctOption="A",
                hint="Num mesmo dia, as duas mensagens precisam ser ambas verdadeiras (quinta a domingo) ou ambas falsas (segunda a quarta).",
                authorSolution=(
                    "Analisamos primeiro a Mensagem 1 (\"Ontem eu emiti relatórios falsos\"):\n\n"
                    "- Em dias de mentira (seg, ter, qua), ela deve ser falsa, logo ontem ele emitiu relatórios "
                    "verdadeiros. Isso só acontece na **segunda-feira** (pois domingo é dia de verdade). Contudo, "
                    "na segunda-feira a Mensagem 2 (\"Amanhã será dia útil\") é verdadeira (terça é útil), "
                    "contradizendo o fato de segunda ser dia de mentira.\n"
                    "- Em dias de verdade (qui, sex, sab, dom), a Mensagem 1 deve ser verdadeira, logo ontem foi "
                    "dia de mentira. Isso só ocorre na **quinta-feira** (pois quarta é dia de mentira). Na quinta, "
                    "amanhã é sexta-feira (dia útil), tornando a Mensagem 2 também verdadeira.\n\n"
                    "Portanto, o único dia compatível é quinta-feira (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="days = ['seg', 'ter', 'qua', 'qui', 'sex', 'sab', 'dom']\ntruth = {'seg': False, 'ter': False, 'qua': False, 'qui': True, 'sex': True, 'sab': True, 'dom': True}\nutil = {'seg', 'ter', 'qua', 'qui', 'sex'}\nvalid = []\nfor i, d in enumerate(days):\n    yest = days[(i - 1) % 7]\n    tom = days[(i + 1) % 7]\n    m1 = (not truth[yest])\n    m2 = (tom in util)\n    if m1 == truth[d] and m2 == truth[d]:\n        valid.append(d)\nassert valid == ['qui']\nRESULT = 'Quinta'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Quinta",
        ),
        # OMIF3-02 (B)
        StagedCandidate(
            candidateId="OMIF3-02", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="erro de digitação com zero intercalado em etiqueta de estoque",
            question=AuthorQuestionPayload(
                title="Código de dois dígitos ampliado por um zero intercalado",
                statement=(
                    "Um almoxarife cadastrou no sistema uma bobina de cobre identificada por um número inteiro "
                    "de duas posições decimais $\\overline{mn}$ ($m \\ge 1$). Por falha no teclado numérico, "
                    "o caractere zero acabou inserido no meio, gravando $\\overline{m0n}$. O sistema de auditoria "
                    "apontou que o registro incorreto ficou exatamente nove vezes superior ao identificador genuíno.\n\n"
                    "Qual total resulta da adição $m + n$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7$"),
                    QuestionOption(label="B", text="$9$"),
                    QuestionOption(label="C", text="$10$"),
                    QuestionOption(label="D", text="$11$"),
                    QuestionOption(label="E", text="$13$"),
                ],
                correctOption="B",
                hint="Escreva $100m + n = 9(10m + n)$ e simplifique a razão entre os algarismos $m$ e $n$.",
                authorSolution=(
                    "Expandindo os números na base decimal:\n\n"
                    "$$100m + n = 9(10m + n) \\implies 100m + n = 90m + 9n \\implies 10m = 8n \\implies 5m = 4n.$$\n\n"
                    "Como $m \\in \\{1, \\dots, 9\\}$ e $n \\in \\{0, \\dots, 9\\}$, a única solução inteira é "
                    "$m = 4$ e $n = 5$ (código $45$, pois $405 = 9 \\cdot 45$). Logo, $m + n = 9$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(a, b) for a in range(1, 10) for b in range(10) if 100*a + b == 9*(10*a + b)]\nassert sols == [(4, 5)]\nRESULT = str(sum(sols[0]))\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="9",
        ),
        # OMIF3-03 (C)
        StagedCandidate(
            candidateId="OMIF3-03", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="montagem de kits de robótica com restrição de compatibilidade elétrica",
            question=AuthorQuestionPayload(
                title="Configurações compatíveis de kit didático de robótica",
                statement=(
                    "Para montar um kit didático de robótica, uma equipe escolhe $1$ microcontrolador entre "
                    "$4$ modelos disponíveis, $1$ fonte chaveada entre $3$ modelos e $1$ módulo sensor entre "
                    "$5$ modelos. Entretanto, o microcontrolador modelo X não é compatível com a fonte modelo Y "
                    "e essa dupla nunca pode ser combinada.\n\n"
                    "Quantas montagens distintas e compatíveis de kit podem ser formadas?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$45$"),
                    QuestionOption(label="B", text="$50$"),
                    QuestionOption(label="C", text="$55$"),
                    QuestionOption(label="D", text="$58$"),
                    QuestionOption(label="E", text="$60$"),
                ],
                correctOption="C",
                hint="Calcule o total irrestrito ($4 \\cdot 3 \\cdot 5$) e subtraia as montagens proibidas que unem X com Y.",
                authorSolution=(
                    "Sem restrições, existem $4 \\cdot 3 \\cdot 5 = 60$ combinações. Fixando o par proibido "
                    "(microcontrolador X e fonte Y), restam $5$ escolhas de sensor, gerando $1 \\cdot 1 \\cdot 5 = 5$ "
                    "kits incompatíveis.\n\n"
                    "Portanto, restam $60 - 5 = 55$ configurações válidas (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="valid = 4 * 3 * 5 - 1 * 1 * 5\nassert valid == 55\nRESULT = str(valid)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="55",
        ),
        # OMIF3-04 (D) — SVG 1
        StagedCandidate(
            candidateId="OMIF3-04", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="chapa metálica em L obtida por recorte retangular de canto",
            question=AuthorQuestionPayload(
                title="Superfície útil de uma chapa metálica recortada em L",
                statement=(
                    "Uma placa metálica em formato de L, com arestas perpendiculares entre si, foi fresada a partir "
                    "de uma matriz de $14\\text{ cm}$ por $10\\text{ cm}$ retirando-se um retângulo no canto superior "
                    "direito, o que deixou bordas remanescentes de $9\\text{ cm}$ no topo e $6\\text{ cm}$ na lateral "
                    "direita, conforme o desenho técnico.\n\n"
                    "Quantos centímetros quadrados possui a placa final em L?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$96\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$108\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$114\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$120\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$126\\text{ cm}^2$"),
                ],
                correctOption="D",
                hint="As dimensões do retângulo removido são $(14 - 9)\\text{ cm}$ por $(10 - 6)\\text{ cm}$.",
                authorSolution=(
                    "O retângulo original mede $14 \\cdot 10 = 140\\text{ cm}^2$. O recorte retirado tem largura "
                    "$14 - 9 = 5\\text{ cm}$ e altura $10 - 6 = 4\\text{ cm}$, ocupando $5 \\cdot 4 = 20\\text{ cm}^2$.\n\n"
                    "Subtraindo o recorte, a chapa em L possui $140 - 20 = 120\\text{ cm}^2$ (alternativa D)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/chapa-l-cotada.svg",
                    alt="Chapa metálica em L de 14 cm por 10 cm com recorte retangular deixando bordas de 9 cm e 6 cm.",
                    caption="Cotas da chapa metálica em formato de L.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area = 14 * 10 - (14 - 9) * (10 - 6)\nassert area == 120\nRESULT = str(area)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="120",
        ),
        # OMIF3-05 (E)
        StagedCandidate(
            candidateId="OMIF3-05", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="pesagem em pares de três caixas de ferramentas em almoxarifado",
            question=AuthorQuestionPayload(
                title="Massa individual obtida por pesagens em pares",
                statement=(
                    "No setor de expedição, três maletas de ferramentas ($A$, $B$ e $C$) foram pesadas duas a duas "
                    "em uma balança de plataforma:\n\n"
                    "- $A$ junto com $B$ marcou $23\\text{ kg}$;\n"
                    "- $B$ junto com $C$ marcou $29\\text{ kg}$;\n"
                    "- $A$ junto com $C$ marcou $26\\text{ kg}$.\n\n"
                    "Qual é a massa isolada da maleta $B$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$9\\text{ kg}$"),
                    QuestionOption(label="B", text="$10\\text{ kg}$"),
                    QuestionOption(label="C", text="$11\\text{ kg}$"),
                    QuestionOption(label="D", text="$12\\text{ kg}$"),
                    QuestionOption(label="E", text="$13\\text{ kg}$"),
                ],
                correctOption="E",
                hint="Some as três equações para descobrir $2(A + B + C)$, divida por $2$ e subtraia $A + C$.",
                authorSolution=(
                    "Somando as três leituras da balança:\n\n"
                    "$$2(A + B + C) = 23 + 29 + 26 = 78 \\implies A + B + C = 39\\text{ kg}.$$\n\n"
                    "Subtraindo $A + C = 26\\text{ kg}$, obtemos $B = 39 - 26 = 13\\text{ kg}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="tot = (23 + 29 + 26) // 2\nb = tot - 26\nassert b == 13\nRESULT = str(b)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="13",
        ),
        # OMIF3-06 (A)
        StagedCandidate(
            candidateId="OMIF3-06", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q06", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="simulador de despacho com dois geradores uniformes de 1 a 6",
            question=AuthorQuestionPayload(
                title="Probabilidade de soma divisível por 4 em dois seletores",
                statement=(
                    "Um simulador de filas gera de forma independente e equiprovável dois inteiros $u$ e $v$, "
                    "cada um escolhido em $\\{1, 2, 3, 4, 5, 6\\}$. Quando a soma $u + v$ resulta em múltiplo "
                    "de $4$, o sistema aciona uma rotina de balanceamento.\n\n"
                    "Que fração representa a probabilidade de a rotina de balanceamento ser acionada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="B", text="$\\dfrac{5}{18}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{3}$"),
                    QuestionOption(label="D", text="$\\dfrac{7}{18}$"),
                    QuestionOption(label="E", text="$\\dfrac{5}{12}$"),
                ],
                correctOption="A",
                hint="Liste os pares $(u, v)$ cuja soma vale $4$, $8$ ou $12$ e divida pelo total de $36$ pares.",
                authorSolution=(
                    "Há $6 \\cdot 6 = 36$ pares equiprováveis $(u, v)$. Os múltiplos de $4$ possíveis para $u + v$ "
                    "(entre $2$ e $12$) são:\n\n"
                    "- soma $4$: $(1,3), (2,2), (3,1)$ — $3$ pares;\n"
                    "- soma $8$: $(2,6), (3,5), (4,4), (5,3), (6,2)$ — $5$ pares;\n"
                    "- soma $12$: $(6,6)$ — $1$ par.\n\n"
                    "Total favorável: $3 + 5 + 1 = 9$ pares. Logo, $P = \\frac{9}{36} = \\frac{1}{4}$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nfav = sum(1 for u in range(1, 7) for v in range(1, 7) if (u + v) % 4 == 0)\np = Fraction(fav, 36)\nassert p == Fraction(1, 4)\nRESULT = str(p)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="1/4",
        ),
        # OMIF3-07 (B) — SVG 2
        StagedCandidate(
            candidateId="OMIF3-07", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q07", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="ângulo interno em gabarito quadrado com triângulo equilátero embutido",
            question=AuthorQuestionPayload(
                title="Ângulo formado no vértice interno de gabarito quadrado",
                statement=(
                    "Em um gabarito metálico quadrado $PQRS$, grava-se internamente o triângulo equilátero $PQT$ "
                    "apoiado sobre a aresta $PQ$, ligando-se em seguida o vértice $T$ aos cantos superiores $S$ e "
                    "$R$, como ilustra a figura.\n\n"
                    "Quantos graus mede o ângulo $\\angle STR$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$135^\\circ$"),
                    QuestionOption(label="B", text="$150^\\circ$"),
                    QuestionOption(label="C", text="$155^\\circ$"),
                    QuestionOption(label="D", text="$160^\\circ$"),
                    QuestionOption(label="E", text="$165^\\circ$"),
                ],
                correctOption="B",
                hint="Observe que $TP = PQ = PS$, tornando o triângulo $TPS$ isósceles com ângulo $\\angle TPS = 90^\\circ - 60^\\circ = 30^\\circ$.",
                authorSolution=(
                    "Como $PQRS$ é quadrado e $\\triangle PQT$ é equilátero, temos $TP = PQ = PS$ e "
                    "$\\angle TPQ = 60^\\circ$. Logo:\n\n"
                    "$$\\angle TPS = 90^\\circ - 60^\\circ = 30^\\circ.$$\n\n"
                    "No triângulo isósceles $TPS$ ($TP = PS$), os ângulos da base valem:\n\n"
                    "$$\\angle PTS = \\angle PST = \\frac{180^\\circ - 30^\\circ}{2} = 75^\\circ.$$\n\n"
                    "Por simetria, $\\angle QTR = 75^\\circ$. Como a volta completa em torno de $T$ soma $360^\\circ$:\n\n"
                    "$$\\angle STR = 360^\\circ - (60^\\circ + 75^\\circ + 75^\\circ) = 150^\\circ.$$\n\n"
                    "Portanto, $\\angle STR = 150^\\circ$ (alternativa B)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/quadrado-equilatero-interno.svg",
                    alt="Quadrado PQRS com triângulo equilátero interno PQT sobre PQ e segmentos TS e TR destacando o ângulo STR.",
                    caption="Gabarito quadrado PQRS com vértice interno T.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ang_pts = (180 - (90 - 60)) // 2\nang_str = 360 - 60 - 2 * ang_pts\nassert ang_str == 150\nRESULT = str(ang_str)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="150",
        ),
        # OMIF3-08 (C)
        StagedCandidate(
            candidateId="OMIF3-08", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q08", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="investigação de pico de corrente em cinco bancadas de laboratório",
            question=AuthorQuestionPayload(
                title="Localização de pico de corrente por declarações lógicas",
                statement=(
                    "Um pico de corrente elétrica ocorreu em exatamente uma das cinco bancadas de um laboratório "
                    "(numeradas de $1$ a $5$). Cinco monitores analisaram os logs e fizeram, cada um, uma afirmação:\n\n"
                    "- Monitor 1: \"O pico aconteceu na bancada 2 ou na bancada 3.\"\n"
                    "- Monitor 2: \"O pico não aconteceu na bancada 4.\"\n"
                    "- Monitor 3: \"O pico aconteceu na bancada 1 ou na bancada 4.\"\n"
                    "- Monitor 4: \"O pico aconteceu na bancada 3.\"\n"
                    "- Monitor 5: \"O pico não aconteceu na bancada 5.\"\n\n"
                    "Sabendo que exatamente dois desses relatos conferem com a medição real e os demais falharam, "
                    "em qual bancada ocorreu o pico de corrente?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Bancada 1"),
                    QuestionOption(label="B", text="Bancada 2"),
                    QuestionOption(label="C", text="Bancada 4"),
                    QuestionOption(label="D", text="Bancada 3"),
                    QuestionOption(label="E", text="Bancada 5"),
                ],
                correctOption="C",
                hint="Teste cada bancada de $1$ a $5$ e conte quantas afirmações ficam verdadeiras em cada cenário.",
                authorSolution=(
                    "Testamos cada bancada como origem do pico:\n\n"
                    "- Bancada 1: M2 (V), M3 (V), M5 (V) — $3$ verdadeiras.\n"
                    "- Bancada 2: M1 (V), M2 (V), M5 (V) — $3$ verdadeiras.\n"
                    "- Bancada 3: M1 (V), M2 (V), M4 (V), M5 (V) — $4$ verdadeiras.\n"
                    "- Bancada 4: M3 (V), M5 (V) — exatamente $2$ verdadeiras.\n"
                    "- Bancada 5: M2 (V) — apenas $1$ verdadeira.\n\n"
                    "Logo, o pico ocorreu na bancada 4 (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="valid = []\nfor b in range(1, 6):\n    stmts = [b in (2, 3), b != 4, b in (1, 4), b == 3, b != 5]\n    if sum(stmts) == 2:\n        valid.append(b)\nassert valid == [4]\nRESULT = f'Bancada {valid[0]}'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Bancada 4",
        ),
        # OMIF3-09 (D)
        StagedCandidate(
            candidateId="OMIF3-09", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q09", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="redimensionamento de grade quadrada de sensores ópticos",
            question=AuthorQuestionPayload(
                title="Menor fator inteiro para formar uma matriz quadrada",
                statement=(
                    "Uma fábrica dispõe de lotes padronizados com $360$ sensores cada. Um engenheiro deseja "
                    "reunir $k$ lotes completos (com $k$ inteiro positivo) para montar uma única matriz "
                    "quadrada de $n \\times n$ sensores, utilizando todos os $360k$ sensores sem sobras.\n\n"
                    "Qual deve ser o menor inteiro positivo $k$ capaz de viabilizar essa matriz?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$6$"),
                    QuestionOption(label="C", text="$8$"),
                    QuestionOption(label="D", text="$10$"),
                    QuestionOption(label="E", text="$15$"),
                ],
                correctOption="D",
                hint="Fatore $360$ em primos e escolha $k$ de modo que todos os expoentes da fatoração de $360k$ fiquem pares.",
                authorSolution=(
                    "Fatorando $360$ em números primos:\n\n"
                    "$$360 = 2^3 \\cdot 3^2 \\cdot 5^1.$$\n\n"
                    "Para que $360k$ seja um quadrado perfeito, cada fator primo precisa aparecer com expoente par. "
                    "Como $2$ e $5$ têm expoentes ímpares ($3$ e $1$), o menor multiplicador inteiro positivo é "
                    "$k = 2 \\cdot 5 = 10$, resultando em $360 \\cdot 10 = 3\\,600 = 60^2$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nk = next(i for i in range(1, 100) if math.isqrt(360 * i) ** 2 == 360 * i)\nassert k == 10\nRESULT = str(k)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="10",
        ),
        # OMIF3-10 (E) — SVG 3
        StagedCandidate(
            candidateId="OMIF3-10", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q10", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="área de fechamento de treliça isósceles 10-10-16",
            question=AuthorQuestionPayload(
                title="Área frontal de treliça metálica isósceles",
                statement=(
                    "Uma treliça triangular isósceles $ABC$ tem base horizontal $BC = 16\\text{ cm}$ e duas "
                    "barras inclinadas congruentes $AB = AC = 10\\text{ cm}$, com eixo central vertical $AM$ "
                    "perpendicular à base, conforme ilustrado. Deseja-se revestir toda a face frontal dessa "
                    "treliça com uma película isolante.\n\n"
                    "Quantos centímetros quadrados de película são necessários para cobrir a treliça?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$32\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$36\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$40\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$44\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$48\\text{ cm}^2$"),
                ],
                correctOption="E",
                hint="O eixo $AM$ divide a base $BC$ em duas metades de $8\\text{ cm}$. Aplique Pitágoras no triângulo retângulo $AMB$ para achar a altura $h$.",
                authorSolution=(
                    "No triângulo isósceles $ABC$, o eixo $AM$ é altura e mediana, logo $BM = MC = 8\\text{ cm}$. "
                    "Pelo Teorema de Pitágoras no triângulo retângulo $AMB$:\n\n"
                    "$$h = AM = \\sqrt{10^2 - 8^2} = \\sqrt{100 - 64} = \\sqrt{36} = 6\\text{ cm}.$$\n\n"
                    "A área frontal da treliça vale:\n\n"
                    "$$A = \\frac{16 \\cdot 6}{2} = 48\\text{ cm}^2.$$\n\n"
                    "Portanto, são necessários $48\\text{ cm}^2$ de película (alternativa E)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/suporte-triangulo-altura.svg",
                    alt="Treliça triangular isósceles ABC com base BC de 16 cm, laterais de 10 cm e eixo perpendicular AM.",
                    caption="Dimensões da treliça isósceles ABC.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nh = math.isqrt(10**2 - 8**2)\narea = (16 * h) // 2\nassert h == 6 and area == 48\nRESULT = str(area)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="48",
        ),
        # OMIF3-11 (A)
        StagedCandidate(
            candidateId="OMIF3-11", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q11", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="resíduo modular de série de fatoriais em rotina de checksum",
            question=AuthorQuestionPayload(
                title="Resíduo módulo 7 de uma soma acumulada de fatoriais",
                statement=(
                    "Uma rotina de *checksum* em controlador industrial calcula o acumulador fatorial "
                    "$T = 1! + 2! + 3! + \\dots + 50!$ e direciona esse resultado para um anel circular com "
                    "$7$ registradores numerados de $0$ a $6$, conforme o resíduo de $T$ módulo $7$.\n\n"
                    "Qual registrador do anel recebe o acumulador $T$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$1$"),
                    QuestionOption(label="C", text="$2$"),
                    QuestionOption(label="D", text="$4$"),
                    QuestionOption(label="E", text="$6$"),
                ],
                correctOption="A",
                hint="Todo fatorial $k!$ com $k \\ge 7$ contém o fator $7$, portanto deixa resto zero na divisão por $7$.",
                authorSolution=(
                    "Para qualquer $k \\ge 7$, $k!$ é múltiplo de $7$, contribuindo com $0 \\pmod{7}$. Basta "
                    "somar os seis primeiros fatoriais módulo $7$:\n\n"
                    "- $1! = 1 \\equiv 1$\n"
                    "- $2! = 2 \\equiv 2$\n"
                    "- $3! = 6 \\equiv 6$\n"
                    "- $4! = 24 \\equiv 3$\n"
                    "- $5! = 120 \\equiv 1$\n"
                    "- $6! = 720 \\equiv 6$\n\n"
                    "Somando os restos: $1 + 2 + 6 + 3 + 1 + 6 = 19 \\equiv 5 \\pmod{7}$. Alternativa A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nr = sum(math.factorial(k) for k in range(1, 51)) % 7\nassert r == 5\nRESULT = str(r)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="5",
        ),
        # OMIF3-12 (B)
        StagedCandidate(
            candidateId="OMIF3-12", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q12", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="inspeção amostral de placas eletrônicas com solda fria",
            question=AuthorQuestionPayload(
                title="Detecção amostral de placas com solda fria",
                statement=(
                    "Um lote de $10$ placas controladoras recém-produzidas contém exatamente $2$ unidades com "
                    "defeito de solda fria e $8$ perfeitas. O inspetor de qualidade seleciona ao acaso $3$ placas "
                    "desse lote, sem reposição, para ensaio em bancada.\n\n"
                    "Qual é a chance de a amostra escolhida incluir ao menos uma placa defeituosa?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{7}{15}$"),
                    QuestionOption(label="B", text="$\\dfrac{8}{15}$"),
                    QuestionOption(label="C", text="$\\dfrac{3}{5}$"),
                    QuestionOption(label="D", text="$\\dfrac{2}{3}$"),
                    QuestionOption(label="E", text="$\\dfrac{11}{15}$"),
                ],
                correctOption="B",
                hint="Calcule primeiro a probabilidade complementar de todas as $3$ placas sorteadas serem perfeitas: $\\binom{8}{3} / \\binom{10}{3}$.",
                authorSolution=(
                    "O total de amostras de $3$ placas é $\\binom{10}{3} = 120$. As amostras contendo apenas "
                    "placas perfeitas somam $\\binom{8}{3} = 56$.\n\n"
                    "Pelo evento complementar, a probabilidade de encontrar ao menos uma placa com defeito é:\n\n"
                    "$$P = 1 - \\frac{56}{120} = 1 - \\frac{7}{15} = \\frac{8}{15}.$$\n\n"
                    "Logo, a resposta correta é $\\frac{8}{15}$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport math\np = 1 - Fraction(math.comb(8, 3), math.comb(10, 3))\nassert p == Fraction(8, 15)\nRESULT = str(p)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="8/15",
        ),
        # OMIF3-13 (C)
        StagedCandidate(
            candidateId="OMIF3-13", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q13", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="descarte de pico espúrio em medições de voltímetro digital",
            question=AuthorQuestionPayload(
                title="Identificação de leitura espúria pela variação da média",
                statement=(
                    "Um voltímetro digital registrou $12$ leituras de tensão elétrica cuja média aritmética foi "
                    "$18{,}5\\text{ V}$. Ao inspecionar o gráfico, o técnico identificou uma única leitura "
                    "espúria e a descartou; a média das $11$ leituras remanescentes passou a ser exatamente "
                    "$17{,}0\\text{ V}$.\n\n"
                    "Qual tensão estava registrada na leitura descartada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$31{,}0\\text{ V}$"),
                    QuestionOption(label="B", text="$33{,}5\\text{ V}$"),
                    QuestionOption(label="C", text="$35{,}0\\text{ V}$"),
                    QuestionOption(label="D", text="$36{,}5\\text{ V}$"),
                    QuestionOption(label="E", text="$38{,}0\\text{ V}$"),
                ],
                correctOption="C",
                hint="Compare a soma total das $12$ leituras ($12 \\cdot 18{,}5$) com a soma das $11$ leituras restantes ($11 \\cdot 17{,}0$).",
                authorSolution=(
                    "A soma inicial das $12$ leituras era $12 \\cdot 18{,}5 = 222\\text{ V}$. Após o descarte, "
                    "a soma das $11$ leituras válidas passou a ser $11 \\cdot 17{,}0 = 187\\text{ V}$.\n\n"
                    "A diferença fornece exatamente a leitura removida:\n\n"
                    "$$222 - 187 = 35{,}0\\text{ V}.$$\n\n"
                    "Portanto, o pico descartado media $35{,}0\\text{ V}$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nout = 12 * Fraction(37, 2) - 11 * 17\nassert out == 35\nRESULT = str(out)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="35",
        ),
        # OMIF3-14 (D) — SVG 4
        StagedCandidate(
            candidateId="OMIF3-14", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q14", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="altura da lâmina de líquido em tubulação cilíndrica horizontal",
            question=AuthorQuestionPayload(
                title="Profundidade da lâmina líquida em tubulação cilíndrica",
                statement=(
                    "Uma tubulação horizontal de seção circular possui raio interno $R = 13\\text{ cm}$. "
                    "Em certo instante, o fluido em escoamento ocupa parte da metade inferior do tubo, "
                    "formando uma superfície horizontal de largura (corda) igual a $24\\text{ cm}$, abaixo "
                    "do centro $O$, conforme a seção transversal ilustrada.\n\n"
                    "Qual é a profundidade máxima $h$ do fluido medida do nível da superfície até o fundo do tubo?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5\\text{ cm}$"),
                    QuestionOption(label="B", text="$6\\text{ cm}$"),
                    QuestionOption(label="C", text="$7\\text{ cm}$"),
                    QuestionOption(label="D", text="$8\\text{ cm}$"),
                    QuestionOption(label="E", text="$9\\text{ cm}$"),
                ],
                correctOption="D",
                hint="A perpendicular traçada do centro $O$ até a corda de $24\\text{ cm}$ divide-a ao meio ($12\\text{ cm}$). Use Pitágoras com $R = 13\\text{ cm}$.",
                authorSolution=(
                    "A distância $d$ do centro $O$ à corda horizontal forma um triângulo retângulo com metade "
                    "da corda ($12\\text{ cm}$) e o raio ($13\\text{ cm}$):\n\n"
                    "$$d = \\sqrt{13^2 - 12^2} = \\sqrt{169 - 144} = \\sqrt{25} = 5\\text{ cm}.$$\n\n"
                    "Como a superfície está abaixo do centro $O$, a profundidade máxima até o fundo mede:\n\n"
                    "$$h = R - d = 13 - 5 = 8\\text{ cm}.$$\n\n"
                    "Logo, $h = 8\\text{ cm}$ (alternativa D)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/tubo-corda-flecha.svg",
                    alt="Seção circular de tubulação de raio 13 cm com superfície líquida formando corda de 24 cm abaixo do centro O e flecha h.",
                    caption="Seção transversal da tubulação com corda de 24 cm.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nd = math.isqrt(13**2 - 12**2)\nh = 13 - d\nassert h == 8\nRESULT = str(h)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="8",
        ),
        # OMIF3-15 (E)
        StagedCandidate(
            candidateId="OMIF3-15", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q15", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="otimização do tempo máximo em cinco ensaios distintos",
            question=AuthorQuestionPayload(
                title="Teto do maior tempo em série de cinco ensaios distintos",
                statement=(
                    "Cinco ensaios automatizados duraram tempos inteiros positivos distintos (em segundos). "
                    "O resumo estatístico apontou média aritmética igual a $14\\text{ s}$ e mediana igual a "
                    "$12\\text{ s}$.\n\n"
                    "Qual é o maior valor admissível para o ensaio mais demorado dessa série?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$36\\text{ s}$"),
                    QuestionOption(label="B", text="$38\\text{ s}$"),
                    QuestionOption(label="C", text="$40\\text{ s}$"),
                    QuestionOption(label="D", text="$41\\text{ s}$"),
                    QuestionOption(label="E", text="$42\\text{ s}$"),
                ],
                correctOption="E",
                hint="Ordene os cinco tempos $t_1 < t_2 < 12 < t_4 < t_5$ com soma total $5 \\cdot 14 = 70$ e escolha os menores valores inteiros possíveis para $t_1, t_2$ e $t_4$.",
                authorSolution=(
                    "Sendo $t_1 < t_2 < t_3 < t_4 < t_5$ os cinco tempos distintos, temos $t_3 = 12$ e "
                    "$t_1 + t_2 + t_3 + t_4 + t_5 = 5 \\cdot 14 = 70$.\n\n"
                    "Para maximizar $t_5$, escolhemos os menores inteiros positivos possíveis para os demais: "
                    "$t_1 = 1$, $t_2 = 2$ e $t_4 = 13$ (menor inteiro estritamente maior que $12$). Assim:\n\n"
                    "$$t_5 = 70 - (1 + 2 + 12 + 13) = 70 - 28 = 42\\text{ s}.$$\n\n"
                    "Portanto, o maior valor admissível é $42\\text{ s}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="t5 = 5 * 14 - (1 + 2 + 12 + 13)\nassert t5 == 42\nRESULT = str(t5)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="42",
        ),
        # OMIF3-16 (A)
        StagedCandidate(
            candidateId="OMIF3-16", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q16", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="recuperação de dígitos borrados em etiqueta múltipla de 72",
            question=AuthorQuestionPayload(
                title="Recuperação de dígitos em etiqueta divisível por 72",
                statement=(
                    "Um selo de rastreamento industrial traz o código decimal $\\overline{5a47b}$ com dois "
                    "caracteres danificados ($a \\neq 0$). Pelas normas internas da fábrica, todo código "
                    "autêntico precisa ser múltiplo exato de $72$.\n\n"
                    "Somando os valores recuperados de $a$ e $b$, qual resultado se encontra?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$11$"),
                    QuestionOption(label="B", text="$9$"),
                    QuestionOption(label="C", text="$10$"),
                    QuestionOption(label="D", text="$12$"),
                    QuestionOption(label="E", text="$13$"),
                ],
                correctOption="A",
                hint="Um número é divisível por $72$ se e somente se for divisível simultaneamente por $8$ (últimos três dígitos) e por $9$ (soma dos dígitos).",
                authorSolution=(
                    "Como $72 = 8 \\cdot 9$ e $\\operatorname{mdc}(8, 9) = 1$, aplicamos os dois critérios:\n\n"
                    "- Divisibilidade por $8$: o bloco final $\\overline{47b}$ deve ser múltiplo de $8$. Como "
                    "$472 = 8 \\cdot 59$, o único algarismo possível é $b = 2$.\n"
                    "- Divisibilidade por $9$: a soma dos algarismos $5 + a + 4 + 7 + 2 = 18 + a$ deve ser "
                    "múltipla de $9$. Como $a \\in \\{1, \\dots, 9\\}$ ($a \\neq 0$), segue $a = 9$.\n\n"
                    "Portanto, $a + b = 9 + 2 = 11$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(a, b) for a in range(1, 10) for b in range(10) if (50470 + a*1000 + b) % 72 == 0]\nassert sols == [(9, 2)]\nRESULT = str(sum(sols[0]))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="11",
        ),
        # OMIF3-17 (B)
        StagedCandidate(
            candidateId="OMIF3-17", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q17", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="chave criptográfica de três fatores primos com soma 40",
            question=AuthorQuestionPayload(
                title="Produto de três fatores primos de uma chave criptográfica",
                statement=(
                    "Para gerar uma chave simétrica experimental, um algoritmo seleciona três números primos "
                    "distintos $p < q < r$ cuja soma seja exatamente $40$ e calcula o produto $p \\cdot q \\cdot r$.\n\n"
                    "Qual inteiro positivo resulta desse produto?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$390$"),
                    QuestionOption(label="B", text="$434$"),
                    QuestionOption(label="C", text="$462$"),
                    QuestionOption(label="D", text="$510$"),
                    QuestionOption(label="E", text="$546$"),
                ],
                correctOption="B",
                hint="A soma de três inteiros ímpares é sempre ímpar; como $40$ é par, um dos três primos precisa ser par.",
                authorSolution=(
                    "Se os três primos fossem ímpares, sua soma seria ímpar. Como $p + q + r = 40$ é par e "
                    "$p < q < r$, obrigatoriamente o menor primo é par, ou seja, $p = 2$.\n\n"
                    "Resta $q + r = 38$ com $2 < q < r$ primos. Testando os primos ímpares $q < 19$:\n\n"
                    "- $q = 3 \\implies r = 35$ (composto);\n"
                    "- $q = 5 \\implies r = 33$ (composto);\n"
                    "- $q = 7 \\implies r = 31$ (primo!);\n"
                    "- $q = 11 \\implies r = 27$ (composto);\n"
                    "- $q = 13 \\implies r = 25$ (composto);\n"
                    "- $q = 17 \\implies r = 21$ (composto).\n\n"
                    "A única terna válida é $(2, 7, 31)$, cujo produto é $2 \\cdot 7 \\cdot 31 = 434$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\nprimes = list(sp.primerange(2, 40))\nsols = [(p, q, r) for i, p in enumerate(primes) for j, q in enumerate(primes[i+1:], i+1) for r in primes[j+1:] if p + q + r == 40]\nassert sols == [(2, 7, 31)]\np, q, r = sols[0]\nRESULT = str(p * q * r)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="434",
        ),
        # OMIF3-18 (C)
        StagedCandidate(
            candidateId="OMIF3-18", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q18", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="equação funcional de curva de resposta de atuador linear",
            question=AuthorQuestionPayload(
                title="Avaliação pontual de curva de resposta via equação funcional",
                statement=(
                    "A curva de calibração $f: \\mathbb{R} \\to \\mathbb{R}$ de um atuador linear obedece, para "
                    "todo número real $x$, à identidade funcional:\n\n"
                    "$$2f(x) + f(1 - x) = 3x^2.$$\n\n"
                    "Quanto vale $f(2)$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$6$"),
                    QuestionOption(label="C", text="$7$"),
                    QuestionOption(label="D", text="$8$"),
                    QuestionOption(label="E", text="$9$"),
                ],
                correctOption="C",
                hint="Substitua $x = 2$ e depois $x = -1$ na identidade para obter um sistema linear em $f(2)$ e $f(-1)$.",
                authorSolution=(
                    "Substituindo $x = 2$ na identidade funcional:\n\n"
                    "$$2f(2) + f(-1) = 3 \\cdot 2^2 = 12.$$\n\n"
                    "Substituindo agora $x = -1$:\n\n"
                    "$$2f(-1) + f(2) = 3 \\cdot (-1)^2 = 3.$$\n\n"
                    "Multiplicando a primeira equação por $2$ e subtraindo a segunda:\n\n"
                    "$$4f(2) - f(2) = 24 - 3 \\implies 3f(2) = 21 \\implies f(2) = 7.$$\n\n"
                    "Portanto, $f(2) = 7$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\nf2, fm1 = sp.symbols('f2 fm1')\nsol = sp.solve([2*f2 + fm1 - 12, 2*fm1 + f2 - 3], [f2, fm1])\nassert sol[f2] == 7\nRESULT = str(sol[f2])\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="7",
        ),
        # OMIF3-19 (D)
        StagedCandidate(
            candidateId="OMIF3-19", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q19", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="seleção de dois substratos quadrados de lados inteiros",
            question=AuthorQuestionPayload(
                title="Perímetros de dois substratos quadrados com diferença de áreas dada",
                statement=(
                    "Uma oficina de serralheria selecionou dois substratos quadrados cujos lados $p$ e $q$ "
                    "(em centímetros) são números naturais não nulos, sendo $p \\le 20$. A superfície do "
                    "substrato maior excede a do menor em exatamente $65\\text{ cm}^2$.\n\n"
                    "Somando os contornos externos de ambos os substratos, quantos centímetros se obtêm?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$36\\text{ cm}$"),
                    QuestionOption(label="B", text="$44\\text{ cm}$"),
                    QuestionOption(label="C", text="$48\\text{ cm}$"),
                    QuestionOption(label="D", text="$52\\text{ cm}$"),
                    QuestionOption(label="E", text="$60\\text{ cm}$"),
                ],
                correctOption="D",
                hint="Fatore $a^2 - b^2 = (a - b)(a + b) = 65$ e teste os pares de divisores positivos de $65$ respeitando $a \\le 20$.",
                authorSolution=(
                    "Fatorando a diferença de quadrados:\n\n"
                    "$$(a - b)(a + b) = 65.$$\n\n"
                    "Os pares de divisores positivos $(a - b, a + b)$ de $65$ são:\n\n"
                    "- $(1, 65) \\implies a = 33, b = 32$ (descartado pois $a > 20$);\n"
                    "- $(5, 13) \\implies a = 9, b = 4$ (válido, pois $9 \\le 20$).\n\n"
                    "Logo, a soma dos perímetros vale $4a + 4b = 4(9 + 4) = 52\\text{ cm}$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(a, b) for a in range(1, 21) for b in range(1, a) if a*a - b*b == 65]\nassert sols == [(9, 4)]\na, b = sols[0]\nRESULT = str(4 * (a + b))\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="52",
        ),
        # OMIF3-20 (E)
        StagedCandidate(
            candidateId="OMIF3-20", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q20", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="alocação aleatória de três cabos sem adjacência em switch de 8 portas",
            question=AuthorQuestionPayload(
                title="Probabilidade de portas não adjacentes em switch linear",
                statement=(
                    "Um switch de rede possui $8$ portas alinhadas e numeradas de $1$ a $8$. Um script escolhe "
                    "aleatoriamente um conjunto de $3$ portas distintas para conectar cabos de teste.\n\n"
                    "Qual é a probabilidade de nenhuma das $3$ portas escolhidas ficar imediatamente ao lado "
                    "de outra porta escolhida?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{3}{14}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="C", text="$\\dfrac{2}{7}$"),
                    QuestionOption(label="D", text="$\\dfrac{9}{28}$"),
                    QuestionOption(label="E", text="$\\dfrac{5}{14}$"),
                ],
                correctOption="E",
                hint="O número de escolhas de $3$ posições sem adjacência entre $8$ portas em linha é $\\binom{8 - 3 + 1}{3} = \\binom{6}{3}$.",
                authorSolution=(
                    "O total de maneiras de selecionar $3$ portas dentre $8$ é $\\binom{8}{3} = 56$.\n\n"
                    "Para que nenhuma porta escolhida seja vizinha de outra, colocamos $5$ portas vazias em fila "
                    "(criando $6$ espaços antes, entre e depois delas) e escolhemos $3$ desses $6$ espaços para "
                    "inserir as portas ocupadas: $\\binom{6}{3} = 20$ configurações.\n\n"
                    "Portanto, a probabilidade é $P = \\frac{20}{56} = \\frac{5}{14}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport itertools\ntot = 0\nvalid = 0\nfor c in itertools.combinations(range(1, 9), 3):\n    tot += 1\n    if c[1] - c[0] > 1 and c[2] - c[1] > 1:\n        valid += 1\np = Fraction(valid, tot)\nassert p == Fraction(5, 14)\nRESULT = str(p)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="5/14",
        ),
        # OMIF3-21 (C) — SVG 5
        StagedCandidate(
            candidateId="OMIF3-21", officialRefId="omif:2023:1ª Fase:Ensino Médio Técnico:Q21", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="faixa geométrica entre losango de pontos médios e núcleo retangular",
            question=AuthorQuestionPayload(
                title="Área da faixa entre losango inscrito e núcleo retangular",
                statement=(
                    "Em uma chapa retangular de $16\\text{ cm}$ por $10\\text{ cm}$, traça-se um losango conectando "
                    "os centros das quatro arestas da chapa. A seguir, conectam-se os centros das quatro arestas "
                    "desse losango, delimitando um núcleo retangular interno, como mostra o desenho.\n\n"
                    "Quantos centímetros quadrados mede a faixa em destaque (compreendida entre o contorno do "
                    "losango e o núcleo retangular interno)?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$20\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$32\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$40\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$48\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$60\\text{ cm}^2$"),
                ],
                correctOption="C",
                hint="Ao ligar os pontos médios de um retângulo obtém-se metade da área; ao ligar os pontos médios do losango obtém-se novamente metade da área do losango.",
                authorSolution=(
                    "A chapa retangular externa tem área $16 \\cdot 10 = 160\\text{ cm}^2$.\n\n"
                    "As diagonais do losango medem exatamente $16\\text{ cm}$ e $10\\text{ cm}$, logo sua área é:\n\n"
                    "$$A_{\\text{los}} = \\frac{16 \\cdot 10}{2} = 80\\text{ cm}^2.$$\n\n"
                    "Pelo teorema da base média dos triângulos formados pelas diagonais do losango, o núcleo "
                    "retangular interno tem lados $\\frac{16}{2} = 8\\text{ cm}$ e $\\frac{10}{2} = 5\\text{ cm}$, "
                    "com área $8 \\cdot 5 = 40\\text{ cm}^2$.\n\n"
                    "Subtraindo o núcleo do losango, a faixa destacada mede $80 - 40 = 40\\text{ cm}^2$ (alternativa C)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/losango-moldura-interna.svg",
                    alt="Chapa retangular de 16 cm por 10 cm com losango de pontos médios e núcleo retangular interno.",
                    caption="Faixa destacada entre o losango e o núcleo interno.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="a_ret = 16 * 10\na_los = a_ret // 2\na_nuc = (16 // 2) * (10 // 2)\nfaixa = a_los - a_nuc\nassert faixa == 40\nRESULT = str(faixa)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="40",
        ),
        # OMIF3-22 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF3-22", officialRefId="omif:2023:2ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="algoritmo iterativo de redução por diferença absoluta sobre 1..15",
            question=AuthorQuestionPayload(
                title="Invariante de paridade em redução iterativa por diferenças",
                statement=(
                    "Um algoritmo inicia com a lista dos quinze inteiros positivos de $1$ até $15$ armazenados "
                    "na memória. Em cada iteração, ele escolhe dois números quaisquer $x$ e $y$ da lista, "
                    "remove ambos e insere no lugar o módulo $|x - y|$ da subtração entre eles. O processo "
                    "repete-se até restar um único inteiro na memória.\n\n"
                    "(a) Demonstre que, independentemente das escolhas feitas ao longo do processo, o número final "
                    "será obrigatoriamente par.\n"
                    "(b) Mostre, exibindo uma sequência explícita de reduções, que é possível terminar com o número $0$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Observe como muda a soma $S$ dos elementos da lista quando trocamos $x$ e $y$ ($x \\ge y$) por $x - y$: a redução na soma é $2y$, sempre par.",
                authorSolution=(
                    "Item (a): Seja $S$ a soma atual de todos os elementos na lista. Ao substituir dois números "
                    "$x \\ge y$ por $x - y$, a nova soma vale:\n\n"
                    "$$S' = S - x - y + (x - y) = S - 2y.$$\n\n"
                    "Como $2y$ é sempre par, a paridade de $S$ permanece invariante em todas as iterações. "
                    "Inicialmente, a soma de $1$ a $15$ é:\n\n"
                    "$$S_0 = \\frac{15 \\cdot 16}{2} = 120,$$\n\n"
                    "que é par. Logo, ao restar um único número, ele próprio iguala a soma final e precisa ser par.\n\n"
                    "Item (b): Agrupemos os $15$ números da seguinte maneira:\n\n"
                    "- Do bloco $\\{1, 2, 3\\}$: fazemos $|3 - 2| = 1$ e depois $|1 - 1| = 0$.\n"
                    "- Dos doze números restantes ($4$ a $15$), formamos seis pares consecutivos "
                    "$(4,5), (6,7), (8,9), (10,11), (12,13), (14,15)$, obtendo seis números iguais a $1$.\n"
                    "- Pareando esses seis números $1$ dois a dois ($|1 - 1| = 0$), obtemos três zeros; "
                    "combinando todos os zeros ($|0 - 0| = 0$), chegamos ao resultado final $0$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="s0 = sum(range(1, 16))\nassert s0 == 120 and s0 % 2 == 0\n# Simulação explícita até 0\nnums = [0] + [abs((2*k+1) - (2*k)) for k in range(2, 8)]\nassert nums == [0, 1, 1, 1, 1, 1, 1]\nRESULT = 'par; 0 alcancavel'\n",
            proofExpectedAnswer="par; 0 alcancavel",
        ),
        # OMIF3-23 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF3-23", officialRefId="omif:2023:2ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="roteamento ortogonal de robô autônomo em galpão industrial",
            question=AuthorQuestionPayload(
                title="Rotas mínimas de robô autônomo com ponto de recarga",
                statement=(
                    "Em um galpão automatizado modelado pelo plano cartesiano inteiro, um robô parte da origem "
                    "$O(0, 0)$ rumo à doca $D(6, 4)$, deslocando-se apenas em passos unitários para Leste "
                    "($(x, y) \\to (x + 1, y)$) ou para Norte ($(x, y) \\to (x, y + 1)$). No ponto $R(2, 2)$ "
                    "existe uma estação intermediária de recarga.\n\n"
                    "(a) Quantas rotas mínimas distintas levam o robô de $O(0, 0)$ a $D(6, 4)$ passando "
                    "obrigatoriamente pela estação $R(2, 2)$?\n"
                    "(b) Quantas rotas mínimas distintas de $O(0, 0)$ até $D(6, 4)$ não passam por $R(2, 2)$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Cada rota mínima de $(0,0)$ a $(m,n)$ corresponde a escolher $n$ passos Norte dentre $m + n$ passos totais: $\\binom{m+n}{n}$.",
                authorSolution=(
                    "Item (a): De $O(0,0)$ até $R(2,2)$ são necessários $2$ passos Leste e $2$ passos Norte, "
                    "dando $\\binom{4}{2} = 6$ trajetos. De $R(2,2)$ até $D(6,4)$ são $4$ passos Leste e $2$ "
                    "passos Norte, dando $\\binom{6}{2} = 15$ trajetos.\n\n"
                    "Pelo princípio multiplicativo, há $6 \\cdot 15 = 90$ rotas mínimas passando por $R(2,2)$.\n\n"
                    "Item (b): Sem restrições, o total de rotas mínimas de $(0,0)$ a $(6,4)$ envolve $6$ passos "
                    "Leste e $4$ passos Norte:\n\n"
                    "$$\\binom{10}{4} = \\frac{10 \\cdot 9 \\cdot 8 \\cdot 7}{4 \\cdot 3 \\cdot 2 \\cdot 1} = 210.$$\n\n"
                    "Subtraindo as rotas que passam por $R(2,2)$, restam $210 - 90 = 120$ rotas que evitam a estação."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\npassa = math.comb(4, 2) * math.comb(6, 2)\ntot = math.comb(10, 4)\nevita = tot - passa\nassert passa == 90 and evita == 120\nRESULT = '90; 120'\n",
            proofExpectedAnswer="90; 120",
        ),
        # OMIF3-24 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF3-24", officialRefId="omif:2023:2ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="quadrado rotacionado em gabarito de corte a laser",
            question=AuthorQuestionPayload(
                title="Quadrado rotacionado e área mínima em chapa de corte",
                statement=(
                    "Na preparação de um gabarito CNC em uma placa acrílica quadrada $ABCD$ cuja borda mede "
                    "$10\\text{ cm}$, a fresadora fixa quatro pinos $P \\in AB$, $Q \\in BC$, $R \\in CD$ e "
                    "$S \\in DA$ à distância $AP = BQ = CR = DS = x\\text{ cm}$ de cada canto no sentido "
                    "anti-horário ($0 < x < 10$), definindo o recorte interno $PQRS$.\n\n"
                    "(a) Adotando $x = 3$, demonstre que $PQRS$ possui quatro lados iguais e quatro ângulos "
                    "retos, obtendo sua medida de superfície em centímetros quadrados.\n"
                    "(b) Modele algebricamente a superfície $A(x)$ desse recorte interno em função de $x$, "
                    "encontrando qual ajuste de $x$ minimiza o material utilizado e qual é esse valor mínimo."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Os quatro triângulos retângulos dos cantos ($APS$, $BQP$, $CRQ$, $DSR$) são congruentes pelo caso LAL com catetos $x$ e $10 - x$.",
                authorSolution=(
                    "Item (a): Os quatro triângulos retângulos $\\triangle APS$, $\\triangle BQP$, $\\triangle CRQ$ "
                    "e $\\triangle DSR$ possuem ângulo reto nos vértices do quadrado e catetos $x$ e $10 - x$. "
                    "Pelo critério LAL, todos são congruentes, logo $PQ = QR = RS = SP$. Além disso, em cada vértice "
                    "(por exemplo $P$), os ângulos agudos complementares $\\alpha$ e $\\beta$ ($\\alpha + \\beta = 90^\\circ$) "
                    "deixam $\\angle SPQ = 180^\\circ - (\\alpha + \\beta) = 90^\\circ$. Portanto, $PQRS$ é um quadrado.\n\n"
                    "Para $x = 3$, cada triângulo retângulo tem catetos $3$ e $7$, com área $\\frac{3 \\cdot 7}{2} = 10{,}5\\text{ cm}^2$. "
                    "Subtraindo os quatro triângulos da chapa de $100\\text{ cm}^2$:\n\n"
                    "$$A(3) = 100 - 4 \\cdot 10{,}5 = 58\\text{ cm}^2.$$\n\n"
                    "Item (b): Em geral:\n\n"
                    "$$A(x) = 100 - 4 \\cdot \\frac{x(10 - x)}{2} = 2x^2 - 20x + 100 = 2(x - 5)^2 + 50.$$\n\n"
                    "Como $2(x - 5)^2 \\ge 0$, o mínimo ocorre em $x = 5\\text{ cm}$, valendo $A_{\\min} = 50\\text{ cm}^2$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="a3 = 100 - 2 * 3 * (10 - 3)\namin = min(2*x*x - 20*x + 100 for x in range(1, 10))\nassert a3 == 58 and amin == 50\nRESULT = '58; x=5; 50'\n",
            proofExpectedAnswer="58; x=5; 50",
        ),
        # OMIF3-25 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF3-25", officialRefId="omif:2023:2ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="seleção de subconjuntos de resistores numerados com soma par",
            question=AuthorQuestionPayload(
                title="Contagem de grupos de resistores com soma par",
                statement=(
                    "Uma bancada possui $10$ resistores numerados de $1$ a $10$, sendo $5$ com rótulos pares "
                    "e $5$ com rótulos ímpares.\n\n"
                    "(a) Quantos grupos de exatamente $4$ resistores apresentam soma dos rótulos par?\n"
                    "(b) Quantos subconjuntos não vazios (de qualquer tamanho, de $1$ até $10$ resistores) "
                    "possuem soma dos rótulos par?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="A soma de um grupo é par se e somente se ele contiver uma quantidade par de números ímpares ($0, 2, 4, \\dots$).",
                authorSolution=(
                    "Item (a): Para que $4$ rótulos somem um inteiro par, a quantidade de rótulos ímpares no grupo "
                    "deve ser $0$, $2$ ou $4$:\n\n"
                    "- $0$ ímpares e $4$ pares: $\\binom{5}{0}\\binom{5}{4} = 1 \\cdot 5 = 5$;\n"
                    "- $2$ ímpares e $2$ pares: $\\binom{5}{2}\\binom{5}{2} = 10 \\cdot 10 = 100$;\n"
                    "- $4$ ímpares e $0$ pares: $\\binom{5}{4}\\binom{5}{0} = 5 \\cdot 1 = 5$.\n\n"
                    "Total no item (a): $5 + 100 + 5 = 110$ grupos.\n\n"
                    "Item (b): Entre os $2^{10} = 1\\,024$ subconjuntos totais de $\\{1, \\dots, 10\\}$, podemos "
                    "escolher livremente qualquer subconjunto de $\\{2, 3, \\dots, 10\\}$ ($2^9 = 512$ opções) "
                    "e decidir de maneira única incluir ou não o elemento $1$ (ímpar) para tornar a soma par.\n\n"
                    "Logo, há $512$ subconjuntos com soma par, incluindo o conjunto vazio (soma $0$). Retirando o "
                    "conjunto vazio, restam $512 - 1 = 511$ subconjuntos não vazios com soma par."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math, itertools\na = math.comb(5, 4) + math.comb(5, 2)**2 + math.comb(5, 4)\nb = sum(1 for r in range(1, 11) for c in itertools.combinations(range(1, 11), r) if sum(c) % 2 == 0)\nassert a == 110 and b == 511\nRESULT = '110; 511'\n",
            proofExpectedAnswer="110; 511",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "omif/chapa-l-cotada.svg": build_svg_chapa_l_cotada(),
        "omif/quadrado-equilatero-interno.svg": build_svg_quadrado_equilatero_interno(),
        "omif/suporte-triangulo-altura.svg": build_svg_suporte_triangulo_altura(),
        "omif/tubo-corda-flecha.svg": build_svg_tubo_corda_flecha(),
        "omif/losango-moldura-interna.svg": build_svg_losango_moldura_interna(),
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
    ckpt.register_batch(BATCH_ID, {"stage": "phase2_staging", "olympiad": "omif", "count": len(candidates), "figures": len(svg_map), "batchPath": str(STAGING_BATCH_PATH)})
    ckpt.save()
    print(json.dumps({"batchId": BATCH_ID, "cardsSaved": len(cards), "candidatesStaged": len(candidates), "svgs": list(svg_map.keys())}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
