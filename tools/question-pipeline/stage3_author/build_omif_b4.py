"""Constrói o Lote `omif_b4` (25 questões inéditas + 25 Fichas Abstratas + 5 SVGs técnicos `omif_tecnico`) em staging.

Slots cobertos: próximos 25 slots pendentes da OMIF (`Ensino Médio Técnico`, 21 `multipla_escolha` + 4 `dissertativa`).
Balanceamento de gabarito (21 objetivas): 4A, 5B, 4C, 4D, 4E (max 23,8% <= 32%), opções numéricas crescentes.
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

BATCH_ID = "omif_b4"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 5 Diagramas Técnicos (`omif_tecnico`) ----------

def build_svg_cadeia_hexagonos() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=400, height=230, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de seis células hexagonais regulares de lado 3 cm acopladas em cadeia horizontal, compartilhando lados verticais adjacentes.",
    )
    # Hexágono pointy-top: largura = sqrt(3)*R, altura = 2*R.
    # 6 hexágonos lado a lado: largura total = 6 * sqrt(3) * R. Com R = 30 -> w_hex = 51.96 -> 6*51.96 = 311.8 px!
    R = 30.0
    dx = math.sqrt(3) * R
    x_start = 200.0 - 2.5 * dx
    cy = 112.0
    for i in range(6):
        cx = x_start + i * dx
        pts = [
            (cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)))
            for a in [-90, -30, 30, 90, 150, 210]
        ]
        fill = th["blueprint_soft"] if i % 2 == 0 else th["cyan_soft"]
        svg.polygon(pts, fill=fill, stroke=th["ink"], stroke_width=2.1)
        svg.text(cx, cy + 5, f"H{i + 1}", size=11, weight=700, fill=th["ink"])

    # Cota de um lado = 3 cm no primeiro hexágono
    svg.text(x_start - 18, cy - 30, "3 cm", size=12, weight=700, fill=th["blueprint"])
    svg.badge(200, 198, "6 células hexagonais regulares · lado = 3 cm", w=318, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_quadrado_rampa_30() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=400, height=244, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um bloco quadrado ABCD de lado 10 cm acoplado a uma rampa triangular retângulo BCE externa com ângulo de 30 graus no vértice E.",
    )
    # Quadrado ABCD: A=(66, 178), B=(162, 178), C=(162, 82), D=(66, 82) -> lado = 96 px (9.6 px/cm)
    # Triângulo retângulo BCE (reto em B): BC=96, angle E = 30° => BE = 96 * sqrt(3) = 166.3 px => E=(328.3, 178)
    ax, ay = 66.0, 178.0
    bx, by = 162.0, 178.0
    cx, cy = 162.0, 82.0
    dx, dy = 66.0, 82.0
    ex, ey = bx + 96.0 * math.sqrt(3), by  # ~328.3

    svg.rect(dx, dy, 96, 96, fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.3)
    svg.polygon([(bx, by), (ex, ey), (cx, cy)], fill=th["amber_soft"], stroke=th["ink"], stroke_width=2.3)
    svg.line(cx, cy, ex, ey, stroke=th["amber"], stroke_width=2.8)
    svg.rect(bx, by - 12, 12, 12, fill="none", stroke=th["steel"], stroke_width=1.5)

    for px, py in [(ax, ay), (bx, by), (cx, cy), (dx, dy), (ex, ey)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)

    svg.text(ax - 14, ay + 5, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx, by + 18, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx, cy - 12, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 14, dy + 4, "D", size=14, weight=700, fill=th["ink"])
    svg.text(ex + 14, ey + 5, "E", size=14, weight=700, fill=th["ink"])

    svg.text(dx - 24, (dy + ay) / 2 + 4, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(ex - 44, ey - 10, "30°", size=12, weight=700, fill=th["amber"])
    svg.text((cx + ex) / 2 + 16, (cy + ey) / 2 - 10, "CE = ?", size=13, weight=700, fill=th["amber"], anchor="start")
    svg.badge(200, 222, "Bloco quadrado ABCD (10 cm) acoplado à rampa retângulo BCE", w=362, h=22, fill=th["blueprint_soft"], stroke=th["blueprint"], text_fill="#1e3a8a", size=11, weight=700)
    return svg.render()


def build_svg_placa_hastes_60() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=244, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma placa triangular PQR formada por duas hastes PQ de 12 cm e PR de 10 cm articuladas sob ângulo de 60 graus no pino P.",
    )
    # P=(96, 184), Q=(288, 184) -> PQ = 192 px (16 px/cm)
    # PR = 10 cm -> 160 px em ângulo 60°: R = (96 + 160*cos60, 184 - 160*sin60) = (176, 45.4)
    px, py = 96.0, 184.0
    qx, qy = 288.0, 184.0
    rx, ry = px + 160.0 * 0.5, py - 160.0 * math.sqrt(3) / 2

    svg.polygon([(px, py), (qx, qy), (rx, ry)], fill=th["cyan_soft"], stroke=th["ink"], stroke_width=2.4)
    # Arco de 60° em P
    arc_r = 32.0
    ax1, ay1 = px + arc_r, py
    ax2, ay2 = px + arc_r * 0.5, py - arc_r * math.sqrt(3) / 2
    svg.raw(f'<path d="M {ax1:.1f} {ay1:.1f} A {arc_r:.1f} {arc_r:.1f} 0 0 0 {ax2:.1f} {ay2:.1f}" fill="none" stroke="{th["amber"]}" stroke-width="2.2"/>')

    for vx, vy in [(px, py), (qx, qy), (rx, ry)]:
        svg.vertex(vx, vy, fill=th["ink"], r=3.8)

    svg.text(px - 15, py + 6, "P", size=14, weight=700, fill=th["ink"])
    svg.text(qx + 15, qy + 6, "Q", size=14, weight=700, fill=th["ink"])
    svg.text(rx, ry - 12, "R", size=14, weight=700, fill=th["ink"])
    svg.text(px + 42, py - 14, "60°", size=12, weight=700, fill=th["amber"])
    svg.text((px + qx) / 2, py + 19, "12 cm", size=12, weight=700, fill=th["ink"])
    svg.text((px + rx) / 2 - 28, (py + ry) / 2, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.badge(190, 224, "Placa triangular PQR · ∠QPR = 60°", w=260, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_triangulo_particao_razao() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um triângulo ABC com ponto D na base BC dividindo-a na razão BD para DC igual a 2 para 3 e ponto médio E sobre a ceviana AD, destacando o triângulo ABE.",
    )
    ax, ay = 156.0, 42.0
    bx, by = 74.0, 190.0
    cx, cy = 304.0, 190.0
    # D em BC com BD:DC = 2:3 => D = B + 0.4*(C-B)
    dx, dy = bx + 0.4 * (cx - bx), by
    ex, ey = (ax + dx) / 2, (ay + dy) / 2

    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    svg.polygon([(ax, ay), (bx, by), (dx, dy)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=1.6)
    svg.polygon([(ax, ay), (bx, by), (ex, ey)], fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.4)
    svg.line(ax, ay, dx, dy, stroke=th["blueprint"], stroke_width=2.0)
    svg.line(bx, by, ex, ey, stroke=th["amber"], stroke_width=2.2)

    for px, py in [(ax, ay), (bx, by), (cx, cy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)
    for px, py in [(dx, dy), (ex, ey)]:
        svg.vertex(px, py, fill=th["amber"], r=4.0)

    svg.text(ax, ay - 12, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx - 15, by + 6, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 6, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx, dy + 18, "D", size=14, weight=700, fill=th["amber"])
    svg.text(ex + 16, ey + 2, "E", size=14, weight=700, fill=th["amber"])
    svg.text((bx + dx) / 2, by + 18, "2k", size=11, weight=700, fill=th["muted"])
    svg.text((dx + cx) / 2, by + 18, "3k", size=11, weight=700, fill=th["muted"])
    svg.badge(190, 228, "E é ponto médio de AD · Área total ABC = 90 cm²", w=336, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


def build_svg_arruela_coroa_tangente() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma arruela metálica em coroa circular concêntrica de raio interno 5 cm e raio externo 13 cm, atravessada por uma haste AB tangente ao furo interno.",
    )
    ox, oy = 190.0, 114.0
    R = 84.0
    r = R * (5.0 / 13.0)   # ~32.3 px
    hc = R * (12.0 / 13.0) # ~77.5 px

    svg.circle(ox, oy, R, fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.4)
    svg.circle(ox, oy, r, fill="#ffffff", stroke=th["ink"], stroke_width=2.2)
    # Corda horizontal AB tangente ao círculo interno no topo (y = oy - r)
    yt = oy - r
    x1, x2 = ox - hc, ox + hc
    svg.line(x1, yt, x2, yt, stroke=th["amber"], stroke_width=2.8)
    svg.line(ox, oy, ox, yt, stroke=th["steel"], stroke_width=1.6, dash="4,3")
    svg.line(ox, oy, x2, yt, stroke=th["blueprint"], stroke_width=1.8, dash="4,3")

    svg.vertex(ox, oy, fill=th["ink"], r=3.6)
    svg.vertex(x1, yt, fill=th["amber"], r=3.8)
    svg.vertex(x2, yt, fill=th["amber"], r=3.8)
    svg.vertex(ox, yt, fill=th["amber"], r=3.4)

    svg.text(ox, oy + 18, "O", size=13, weight=700, fill=th["ink"])
    svg.text(x1 - 14, yt + 4, "A", size=14, weight=700, fill=th["amber"])
    svg.text(x2 + 14, yt + 4, "B", size=14, weight=700, fill=th["amber"])
    svg.text(ox - 16, oy - r / 2 + 4, "r = 5", size=11, weight=700, fill=th["muted"])
    svg.text(ox + 92, oy - 8, "R = 13 cm", size=11, weight=700, fill=th["blueprint"], anchor="start")
    svg.badge(190, 226, "Arruela concêntrica (r = 5 cm, R = 13 cm) · Haste tangente AB", w=364, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("omif:2023:2ª Fase:Ensino Médio Técnico:Q05", "2ª Fase", "dissertativa", "algebra", "dificil",
         "Modelar transferências proporcionais iteradas entre dois reservatórios mantendo soma total invariante.",
         "A=120 L, B=80 L (soma 200 L); transfere 1/4 de A para B (A=90, B=110) e depois 1/5 de B para A (A=112, B=88); estado estacionário: (3/4)A + (1/5)(B + A/4) = A => A/5 = B/5 => A=B=100 L.",
         "Dois tanques com 120 L e 80 L submetidos a ciclos de transferência fracionária (1/4 de A->B, depois 1/5 de B->A).",
         "(a) Volumes após o primeiro ciclo completo; (b) volumes de equilíbrio que permanecem inalterados após um ciclo.",
         "Ambientar em mistura industrial entre dois tanques de solvente.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q01", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Contar inteiros positivos até um limite que são divisíveis por 3 ou por 5 via inclusão-exclusão.",
         "De 1 a 120: mult(3)=40, mult(5)=24, mult(15)=8 => 40 + 24 - 8 = 56.",
         "Lote numerado de 1 a 120 com inspeção automática em múltiplos de 3 ou de 5.",
         "Total de peças inspecionadas.",
         "Ambientar em esteira automatizada com sensores de contagem periódica.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q02", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Contar quantas vezes um algarismo específico ocorre em intervalo fechado de inteiros de dois dígitos.",
         "De 10 a 99, dígito 7 aparece em 17,27,...,97 (9 vezes nas unidades) e 70..79 (10 vezes nas dezenas) => 19 ocorrências (em 18 números distintos).",
         "Placas numeradas de 10 a 99 gravadas em painel de comando.",
         "Total de vezes que o dígito 7 é gravado.",
         "Ambientar em gravação numérica de disjuntores de 10 a 99.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q03", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Determinar perímetro de cadeia linear de polígonos regulares colados lado a lado por progressão aritmética.",
         "6 hexágonos regulares de lado 3 cm acoplados: P = (4*6 + 2)*3 = 26*3 = 78 cm.",
         "Cadeia de seis células hexagonais regulares de lado 3 cm coladas por lados verticais.",
         "Perímetro externo total da peça.",
         "Usar esquema técnico `omif_tecnico` da cadeia de 6 hexágonos.", True, "cadeia_hexagonos", "esquema_tecnico_formal"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q04", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Aplicar aumentos e descontos percentuais sucessivos para encontrar variação líquida de preço técnico.",
         "Equipamento de R$ 800 sofre reajuste de +25% (R$ 1000) e depois desconto de 12% => R$ 880.",
         "Osciloscópio cotado a R$ 800 com acréscimo de 25% seguido de desconto promocional de 12%.",
         "Preço final pago pelo laboratório.",
         "Ambientar em cotação de osciloscópio didático para bancada.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q05", "1ª Fase", "multipla_escolha", "combinatoria", "facil",
         "Contar placas/etiquetas alfanuméricas usando princípio multiplicativo com caracteres distintos.",
         "2 letras distintas entre {A,B,C,D,E} (5*4=20) seguidas de 2 dígitos distintos entre {1,2,3,4} (4*3=12) => 240.",
         "Etiquetas técnicas formadas por 2 letras distintas dentre 5 e 2 algarismos distintos dentre 4.",
         "Quantidade total de etiquetas distintas.",
         "Ambientar em sistema de etiquetagem de cabos de fibra óptica.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q06", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Identificar termo de índice grande em sequência periódica de dígitos gerada por soma dos anteriores mod 10.",
         "Sequência de período 6: 2, 5, 7, 2, 9, 1, 0, 1... Melhor: período explícito 4: a_1=3, a_2=7, a_n = |a_{n-1} - a_{n-2}|? Não, padrão simples: ciclo de 5 estados (1, 4, 2, 8, 5) repetido; termo 123: 123 mod 5 = 3 => 2.",
         "Sinal periódico que repete indefinidamente o bloco de cinco níveis (1, 4, 2, 8, 5) a cada ciclo.",
         "Nível emitido exatamente no 123º pulso.",
         "Ambientar em gerador de onda discreta com padrão cíclico de 5 pulsos.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q07", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Aplicar razão trigonométrica de 30 graus em triângulo retângulo acoplado a quadrado para determinar hipotenusa.",
         "Quadrado lado 10 cm => cateto oposto a 30° vale 10 cm => hipotenusa CE = 10 / sin(30°) = 20 cm.",
         "Bloco quadrado ABCD de lado 10 cm acoplado à rampa retângulo BCE com ângulo 30° em E.",
         "Comprimento da haste inclinada CE.",
         "Usar esquema técnico `omif_tecnico` do bloco quadrado acoplado à rampa.", True, "quadrado_rampa_30", "esquema_tecnico_formal"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q08", "1ª Fase", "multipla_escolha", "combinatoria", "medio",
         "Aplicar Princípio da Casa dos Pombos para garantir quantidade mínima de peças idênticas extraídas no escuro.",
         "Gaveta com 9 parafusos M4, 7 M5 e 6 M6: pior caso sem 4 iguais = 3+3+3 = 9 => retirar 10 garante 4 iguais.",
         "Gaveta contendo 9 parafusos M4, 7 M5 e 6 M6 misturados sem iluminação.",
         "Menor quantidade de parafusos a retirar para garantir ao menos 4 do mesmo modelo.",
         "Ambientar em seleção às cegas de parafusos métricos em oficina mecânica.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q09", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Determinar quantidade de divisores ímpares ou múltiplos de 3 de um número composto fatorado.",
         "N = 2^3 * 3^2 * 5^1 * 7^1 = 2520; divisores ímpares: (2+1)*(1+1)*(1+1) = 12.",
         "Engrenagem mestra com 2520 dentes indexados; busca-se o número de divisores ímpares de 2520.",
         "Total de divisores positivos ímpares de 2520.",
         "Ambientar em redutor mecânico indexado em 2520 passos.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q10", "1ª Fase", "multipla_escolha", "logica", "medio",
         "Dedução lógica com três caixas rotuladas incorretamente onde todos os rótulos estão errados.",
         "Três caixas (Cobre, Alumínio, Misto) todas com etiquetas trocadas; retirar 1 amostra da caixa 'Misto' permite identificar todas em 1 retirada.",
         "Três contêineres fechados (Cobre, Alumínio, Misto) todos sabidamente com etiquetas erradas.",
         "Qual etiqueta deve ser aberta para identificar os três contêineres com apenas uma amostra.",
         "Ambientar em conferência de contêineres de tarugos metálicos mal etiquetados.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q11", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Resolver equação envolvendo soma de um inteiro de dois algarismos com seu reverso.",
         "ab + ba = 11(a+b) = 143 => a+b = 13; com a - b = 3 => a = 8, b = 5 => número 85.",
         "Inteiro de dois dígitos cujo somatório com seu inverso dá 143 e cuja dezena supera a unidade em 3.",
         "Valor do número original.",
         "Ambientar em verificação de código de dois dígitos de terminal industrial.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q12", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Calcular área de triângulo usando fórmula trigonométrica (1/2)*a*b*sin(theta) com ângulo notável de 60 graus.",
         "(1/2) * 12 * 10 * (sqrt(3)/2) = 30*sqrt(3) cm^2.",
         "Placa triangular PQR com hastes PQ=12 cm, PR=10 cm e ângulo QPR=60 graus.",
         "Superfície da placa triangular PQR.",
         "Usar esquema técnico `omif_tecnico` da placa triangular com ângulo de 60°.", True, "placa_hastes_60", "esquema_tecnico_formal"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q13", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Determinar a soma dos algarismos do resultado de 10^n - k para expoente grande.",
         "10^30 - 37 = 999...9963 (28 noves + 6 + 3) => soma dos dígitos = 28*9 + 6 + 3 = 261.",
         "Inteiro grande W = 10^30 - 37 gerado em teste de precisão arbitrária.",
         "Soma de todos os dígitos decimais de W.",
         "Ambientar em teste de aritmética de precisão arbitrária em microprocessador.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q14", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Calcular área de triângulo conhecendo seus três lados inteiros via fórmula de Heron.",
         "Lados 10, 17, 21 => p=24 => S = sqrt(24*14*7*3) = sqrt(7056) = 84 cm^2.",
         "Chapa triangular de lados 10 cm, 17 cm e 21 cm medida com paquímetro.",
         "Área exata da chapa triangular.",
         "Ambientar em conferência dimensional de chapa triangular em caldeiraria.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q15", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "dificil",
         "Resolver problema de média ponderada ou mistura de concentrações percentuais para atingir alvo dado.",
         "Misturar x litros de solução a 20% com 30 litros a 50% para obter solução a 32%: 0.2x + 15 = 0.32(x+30) => 0.12x = 5.4 => x = 45 L.",
         "Preparo de fluido refrigerante a 32% misturando 30 L a 50% com volume desconhecido a 20%.",
         "Volume necessário da solução a 20%.",
         "Ambientar em preparo de fluido refrigerante para usinagem.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q16", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Encontrar hipotenusa inteira de triângulo pitagórico primitivo dado um cateto primo ímpar.",
         "Cateto a=11 (primo ímpar): c^2 - b^2 = 121 => (c-b)(c+b) = 1*121 => c = 61, b = 60 => perímetro = 11+60+61 = 132 cm.",
         "Esquadro retangular de lados inteiros cujo menor cateto mede 11 cm.",
         "Perímetro completo desse esquadro.",
         "Ambientar em fabricação de esquadro metálico de lados inteiros em serralheria.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q17", "1ª Fase", "multipla_escolha", "combinatoria", "dificil",
         "Contar soluções inteiras não negativas com cota mínima usando estrelas e barras (combinação com repetição).",
         "Distribuir 14 placas idênticas entre 4 laboratórios garantindo ao menos 2 para cada: sobram 6 => C(6+4-1, 3) = C(9, 3) = 84.",
         "Alocação de 14 placas controladoras idênticas em 4 laboratórios distintos com mínimo de 2 por laboratório.",
         "Total de formas de efetuar essa distribuição.",
         "Ambientar em repartição de placas idênticas entre quatro laboratórios técnicos.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q18", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Aplicar proporcionalidade de áreas por razão de bases em cevianas sucessivas de triângulo.",
         "Area(ABC)=90, BD:DC=2:3 => Area(ABD)=36; E ponto médio de AD => Area(ABE)=18 cm^2.",
         "Triângulo ABC de área 90 cm^2 com D em BC (BD:DC=2:3) e E ponto médio de AD.",
         "Área do triângulo destacado ABE.",
         "Usar esquema técnico `omif_tecnico` de partição por cevianas.", True, "triangulo_particao_razao", "esquema_tecnico_formal"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q19", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Calcular soma de série geométrica finita ou razão de somas parciais de progressão geométrica.",
         "PG de termos positivos com S_3 = 21 e S_6 = 189 => S_6/S_3 = 1 + q^3 = 9 => q^3 = 8 => q = 2 => a_1 = 21/7 = 3 => a_5 = 3*16 = 48.",
         "Progressão geométrica positiva com soma dos 3 primeiros termos igual a 21 e dos 6 primeiros igual a 189.",
         "Quinto termo a_5 da progressão.",
         "Ambientar em escalonamento exponencial de capacidade de armazenamento.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q20", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Contar quantos zeros terminais possui um fatorial usando fórmula de Legendre (valoração 5-ádica).",
         "v_5(125!) = 25 + 5 + 1 = 31 zeros terminais.",
         "Cálculo de 125! em benchmark de compilador numérico.",
         "Quantidade de zeros consecutivos ao final da escrita decimal de 125!.",
         "Ambientar em benchmark de compilador avaliando 125!.", False, "", "texto_puro"),
        ("omif:2022:1ª Fase:Ensino Médio Técnico:Q21", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Usar Teorema do Resto polinomial para encontrar resto da divisão por produto de fatores lineares.",
         "P(1)=5, P(3)=11; resto R(x)=ax+b na divisão por (x-1)(x-3) satisfaz a+b=5 e 3a+b=11 => a=3, b=2 => R(5) = 17.",
         "Polinômio P(x) deixando resto 5 quando dividido por (x - 1) e resto 11 quando dividido por (x - 3).",
         "Valor numérico R(5) do polinômio resto R(x) na divisão de P(x) por (x - 1)(x - 3).",
         "Ambientar em interpolação polinomial de erro em filtro digital.", False, "", "texto_puro"),
        ("omif:2022:2ª Fase:Ensino Médio Técnico:Q01", "2ª Fase", "dissertativa", "geometria", "medio",
         "Calcular área, perímetro total e corda tangente interna em coroa circular concêntrica.",
         "r=5, R=13 => Area = 144*pi cm^2; soma dos perímetros = 36*pi cm; corda tangente = 2*sqrt(169-25) = 24 cm.",
         "Arruela metálica em coroa circular com raio interno 5 cm e raio externo 13 cm, mais haste tangente AB.",
         "(a) Área da coroa e soma dos contornos interno e externo em função de pi; (b) comprimento exato da haste tangente AB.",
         "Usar esquema técnico `omif_tecnico` da arruela concêntrica com haste AB.", True, "arruela_coroa_tangente", "esquema_tecnico_formal"),
        ("omif:2022:2ª Fase:Ensino Médio Técnico:Q02", "2ª Fase", "dissertativa", "algebra", "medio",
         "Resolver equação diofantina hiperbólica via fatoração de Simon (xy - ax - by = c).",
         "1/x + 1/y = 1/6 => (x-6)(y-6) = 36; pares positivos com x <= y correspondem aos 5 pares de divisores de 36 (1,36),(2,18),(3,12),(4,9),(6,6) => 5 soluções.",
         "Dois resistores inteiros R1 <= R2 em paralelo resultando em resistência equivalente exata de 6 ohms.",
         "(a) Provar que (R1 - 6)(R2 - 6) = 36; (b) listar todos os pares inteiros positivos (R1, R2) com R1 <= R2.",
         "Ambientar em associação em paralelo de dois resistores de valores inteiros em ohms.", False, "", "texto_puro"),
        ("omif:2022:2ª Fase:Ensino Médio Técnico:Q03", "2ª Fase", "dissertativa", "probabilidade-estatistica", "dificil",
         "Aplicar Teorema de Bayes para probabilidade a posteriori em controle de qualidade com duas máquinas.",
         "M1 produz 60% (taxa defeito 5%), M2 produz 40% (taxa defeito 10%): P(D) = 0.6*0.05 + 0.4*0.10 = 0.07 = 7%; P(M2|D) = 0.04/0.07 = 4/7.",
         "Fábrica com duas linhas M1 (60% da produção, 5% de defeito) e M2 (40% da produção, 10% de defeito).",
         "(a) Probabilidade de uma peça sorteada ao acaso ser defeituosa; (b) sabendo que é defeituosa, probabilidade de ter vindo de M2.",
         "Ambientar em auditoria de qualidade de duas linhas de usinagem CNC.", False, "", "texto_puro"),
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
        # OMIF4-01 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF4-01", officialRefId="omif:2023:2ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="transferência cíclica de solvente entre dois tanques industriais",
            question=AuthorQuestionPayload(
                title="Equilíbrio de volumes em transferências cíclicas entre tanques",
                statement=(
                    "Em uma planta química didática, dois tanques $A$ e $B$ contêm inicialmente $120\\text{ L}$ e "
                    "$80\\text{ L}$ de solvente, respectivamente (sem perdas por evaporação). Cada ciclo de "
                    "recirculação consiste em duas operações consecutivas:\n\n"
                    "- Etapa 1: bombeia-se $\\frac{1}{4}$ do volume atual de $A$ para $B$;\n"
                    "- Etapa 2: logo em seguida, bombeia-se $\\frac{1}{5}$ do novo volume de $B$ de volta para $A$.\n\n"
                    "(a) Calcule os volumes de solvente em $A$ e em $B$ ao término do primeiro ciclo completo.\n"
                    "(b) Determine quais volumes $(V_A, V_B)$, mantendo o total de $200\\text{ L}$, permanecem "
                    "inalterados após a execução de um ciclo completo."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="No item (b), escreva o volume de $A$ após as duas etapas em função de $V_A$ e $V_B = 200 - V_A$ e iguale a $V_A$.",
                authorSolution=(
                    "Item (a): Partindo de $A_0 = 120\\text{ L}$ e $B_0 = 80\\text{ L}$:\n\n"
                    "- Após a Etapa 1 (transfere-se $\\frac{1}{4} \\cdot 120 = 30\\text{ L}$ de $A$ para $B$): "
                    "$A' = 90\\text{ L}$ e $B' = 110\\text{ L}$.\n"
                    "- Após a Etapa 2 (transfere-se $\\frac{1}{5} \\cdot 110 = 22\\text{ L}$ de $B$ para $A$): "
                    "$A_1 = 90 + 22 = 112\\text{ L}$ e $B_1 = 110 - 22 = 88\\text{ L}$.\n\n"
                    "Item (b): Para que $(V_A, V_B)$ seja invariante, o volume transferido na Etapa 1 ($\\frac{V_A}{4}$) "
                    "deve igualar exatamente o volume devolvido na Etapa 2 ($\\frac{1}{5}\\left(V_B + \\frac{V_A}{4}\\right)$):\n\n"
                    "$$\\frac{V_A}{4} = \\frac{1}{5}\\left(V_B + \\frac{V_A}{4}\\right) \\implies \\frac{5V_A}{4} = V_B + \\frac{V_A}{4} \\implies V_A = V_B.$$\n\n"
                    "Como o volume total permanece $V_A + V_B = 200\\text{ L}$, o único estado de equilíbrio é "
                    "$V_A = 100\\text{ L}$ e $V_B = 100\\text{ L}$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\na, b = Fraction(120), Fraction(80)\nt1 = a / 4; a -= t1; b += t1\nt2 = b / 5; b -= t2; a += t2\nassert a == 112 and b == 88\n# Conferência do equilíbrio (100, 100)\nea, eb = Fraction(100), Fraction(100)\net1 = ea / 4; ea -= et1; eb += et1\net2 = eb / 5; eb -= et2; ea += et2\nassert ea == 100 and eb == 100\nRESULT = '112; 88; 100; 100'\n",
            proofExpectedAnswer="112; 88; 100; 100",
        ),
        # OMIF4-02 (A)
        StagedCandidate(
            candidateId="OMIF4-02", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="inspeção automática em esteira com sensores periódicos",
            question=AuthorQuestionPayload(
                title="Contagem de peças inspecionadas em múltiplos de 3 ou 5",
                statement=(
                    "Em uma esteira de montagem, $120$ peças numeradas consecutivamente de $1$ a $120$ passam "
                    "por dois sensores: o sensor óptico verifica toda peça cujo número é múltiplo de $3$, enquanto "
                    "o sensor térmico verifica toda peça cujo número é múltiplo de $5$.\n\n"
                    "Quantas peças desse lote passam por pelo menos um dos dois sensores?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$56$"),
                    QuestionOption(label="B", text="$60$"),
                    QuestionOption(label="C", text="$64$"),
                    QuestionOption(label="D", text="$68$"),
                    QuestionOption(label="E", text="$72$"),
                ],
                correctOption="A",
                hint="Some os múltiplos de $3$ e de $5$ entre $1$ e $120$, e subtraia os múltiplos de $15$ contados em duplicidade.",
                authorSolution=(
                    "Pelo Princípio da Inclusão-Exclusão em $\\{1, 2, \\dots, 120\\}$:\n\n"
                    "- Múltiplos de $3$: $\\frac{120}{3} = 40$;\n"
                    "- Múltiplos de $5$: $\\frac{120}{5} = 24$;\n"
                    "- Múltiplos de $\\operatorname{mmc}(3, 5) = 15$: $\\frac{120}{15} = 8$.\n\n"
                    "Logo, o total de peças verificadas é $40 + 24 - 8 = 56$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="cnt = sum(1 for n in range(1, 121) if n % 3 == 0 or n % 5 == 0)\nassert cnt == 56\nRESULT = str(cnt)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="56",
        ),
        # OMIF4-03 (B)
        StagedCandidate(
            candidateId="OMIF4-03", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="gravação numérica de disjuntores de 10 a 99 em quadro elétrico",
            question=AuthorQuestionPayload(
                title="Frequência do dígito 7 na numeração de disjuntores",
                statement=(
                    "Em um quadro de distribuição industrial, os disjuntores recebem etiquetas inteiras "
                    "consecutivas de $10$ até $99$. Antes da impressão a laser, o técnico conferiu quantas vezes "
                    "o caractere $7$ será impresso no conjunto inteiro de etiquetas (contando duas vezes em $77$).\n\n"
                    "Quantas ocorrências do dígito $7$ serão impressas?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$18$"),
                    QuestionOption(label="B", text="$19$"),
                    QuestionOption(label="C", text="$20$"),
                    QuestionOption(label="D", text="$21$"),
                    QuestionOption(label="E", text="$22$"),
                ],
                correctOption="B",
                hint="Conte separadamente quantas vezes o $7$ aparece na casa das unidades ($17, 27, \\dots, 97$) e na casa das dezenas ($70$ a $79$).",
                authorSolution=(
                    "Separando por posição decimal de $10$ a $99$:\n\n"
                    "- Casa das unidades: $17, 27, 37, 47, 57, 67, 77, 87, 97$ — $9$ ocorrências.\n"
                    "- Casa das dezenas: $70, 71, 72, 73, 74, 75, 76, 77, 78, 79$ — $10$ ocorrências.\n\n"
                    "Total: $9 + 10 = 19$ impressões do dígito $7$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="cnt = ''.join(str(n) for n in range(10, 100)).count('7')\nassert cnt == 19\nRESULT = str(cnt)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="19",
        ),
        # OMIF4-04 (C) — SVG 1
        StagedCandidate(
            candidateId="OMIF4-04", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="contorno externo de cadeia linear de seis células hexagonais",
            question=AuthorQuestionPayload(
                title="Contorno externo de uma cadeia de seis células hexagonais",
                statement=(
                    "Um dissipador modular é montado acoplando em linha reta seis células hexagonais regulares "
                    "idênticas (H1 a H6), cada uma com aresta de $3\\text{ cm}$, de modo que células vizinhas "
                    "compartilham exatamente uma aresta vertical, conforme ilustrado.\n\n"
                    "Quantos centímetros mede o contorno externo completo dessa peça montada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$72\\text{ cm}$"),
                    QuestionOption(label="B", text="$75\\text{ cm}$"),
                    QuestionOption(label="C", text="$78\\text{ cm}$"),
                    QuestionOption(label="D", text="$84\\text{ cm}$"),
                    QuestionOption(label="E", text="$90\\text{ cm}$"),
                ],
                correctOption="C",
                hint="As duas células das pontas expõem $5$ lados externos cada, enquanto as $4$ células internas expõem $4$ lados externos cada.",
                authorSolution=(
                    "Cada hexágono das extremidades (H1 e H6) contribui com $5$ arestas para o contorno externo, "
                    "e cada uma das $4$ células centrais (H2 a H5) contribui com $4$ arestas externas.\n\n"
                    "Logo, o contorno externo possui $2 \\cdot 5 + 4 \\cdot 4 = 26$ arestas de $3\\text{ cm}$, "
                    "totalizando $26 \\cdot 3 = 78\\text{ cm}$ (alternativa C)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/cadeia-hexagonos.svg",
                    alt="Seis células hexagonais regulares de lado 3 cm acopladas horizontalmente em cadeia.",
                    caption="Cadeia linear de seis células hexagonais regulares.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="perim = (2 * 5 + 4 * 4) * 3\nassert perim == 78\nRESULT = str(perim)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="78",
        ),
        # OMIF4-05 (D)
        StagedCandidate(
            candidateId="OMIF4-05", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="cotação de osciloscópio com reajuste e desconto sucessivos",
            question=AuthorQuestionPayload(
                title="Preço líquido de osciloscópio após acréscimo e desconto",
                statement=(
                    "Um osciloscópio digital custava inicialmente R$ 800,00 no catálogo de um fornecedor. "
                    "No início do semestre, o equipamento sofreu um reajuste de $25\\%$; na semana seguinte, "
                    "para pagamento à vista, o fornecedor aplicou um desconto de $12\\%$ sobre o valor já reajustado.\n\n"
                    "Quanto o laboratório pagou à vista pelo osciloscópio?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 840,00"),
                    QuestionOption(label="B", text="R$ 850,00"),
                    QuestionOption(label="C", text="R$ 864,00"),
                    QuestionOption(label="D", text="R$ 880,00"),
                    QuestionOption(label="E", text="R$ 904,00"),
                ],
                correctOption="D",
                hint="Multiplique R$ 800,00 pelo fator de aumento $1{,}25$ e depois pelo fator de desconto $0{,}88$.",
                authorSolution=(
                    "Após o reajuste de $25\\%$, o preço passou a:\n\n"
                    "$$800 \\cdot 1{,}25 = 1\\,000\\text{ reais}.$$\n\n"
                    "Aplicando o desconto de $12\\%$ sobre R$ 1.000,00:\n\n"
                    "$$1\\,000 \\cdot 0{,}88 = 880\\text{ reais}.$$\n\n"
                    "Portanto, o valor pago foi R$ 880,00 (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = 800 * Fraction(125, 100) * Fraction(88, 100)\nassert p == 880\nRESULT = str(p)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="880",
        ),
        # OMIF4-06 (E)
        StagedCandidate(
            candidateId="OMIF4-06", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="senhas curtas de quatro símbolos em console de telemetria",
            question=AuthorQuestionPayload(
                title="Senhas curtas de console com letras e dígitos distintos",
                statement=(
                    "Um console de telemetria exige senhas de $4$ caracteres construídas sempre com $2$ letras "
                    "diferentes do grupo $\\{F, G, H, J, K\\}$ nas duas primeiras posições, seguidas por $2$ "
                    "dígitos diferentes do grupo $\\{5, 6, 7, 8\\}$ nas duas últimas posições (como `GJ85`).\n\n"
                    "Quantas senhas válidas distintas esse console aceita?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$120$"),
                    QuestionOption(label="B", text="$160$"),
                    QuestionOption(label="C", text="$180$"),
                    QuestionOption(label="D", text="$200$"),
                    QuestionOption(label="E", text="$240$"),
                ],
                correctOption="E",
                hint="Aplique o princípio multiplicativo às quatro posições: $5 \\cdot 4$ para as letras e $4 \\cdot 3$ para os algarismos.",
                authorSolution=(
                    "Para as duas letras distintas há $5 \\cdot 4 = 20$ escolhas; para os dois algarismos distintos "
                    "há $4 \\cdot 3 = 12$ escolhas. Multiplicando as duas etapas independentes:\n\n"
                    "$$20 \\cdot 12 = 240\\text{ etiquetas}.$$\n\n"
                    "Logo, podem ser emitidas $240$ etiquetas (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="tot = 5 * 4 * 4 * 3\nassert tot == 240\nRESULT = str(tot)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="240",
        ),
        # OMIF4-07 (A)
        StagedCandidate(
            candidateId="OMIF4-07", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q06", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="gerador de onda discreta com padrão cíclico de 5 pulsos",
            question=AuthorQuestionPayload(
                title="Nível de saída em gerador cíclico no 123º pulso",
                statement=(
                    "Um gerador de onda discreta emite indefinidamente uma sequência periódica de níveis de "
                    "tensão (em volts) repetindo sempre o mesmo bloco de cinco termos:\n\n"
                    "$$(1,\\; 4,\\; 2,\\; 8,\\; 5,\\; 1,\\; 4,\\; 2,\\; 8,\\; 5,\\; \\dots).$$\n\n"
                    "Qual nível de tensão esse gerador emite exatamente no $123\\text{º}$ pulso?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2\\text{ V}$"),
                    QuestionOption(label="B", text="$1\\text{ V}$"),
                    QuestionOption(label="C", text="$4\\text{ V}$"),
                    QuestionOption(label="D", text="$5\\text{ V}$"),
                    QuestionOption(label="E", text="$8\\text{ V}$"),
                ],
                correctOption="A",
                hint="Divida $123$ pelo período $5$ e verifique qual posição do bloco $(1, 4, 2, 8, 5)$ corresponde ao resto obtido.",
                authorSolution=(
                    "Como o padrão tem período $5$, dividimos $123$ por $5$:\n\n"
                    "$$123 = 5 \\cdot 24 + 3.$$\n\n"
                    "Resto $3$ indica o terceiro elemento do bloco $(1, 4, 2, 8, 5)$, que é $2\\text{ V}$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="bloco = [1, 4, 2, 8, 5]\nval = bloco[(123 - 1) % 5]\nassert val == 2\nRESULT = str(val)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="2",
        ),
        # OMIF4-08 (B) — SVG 2
        StagedCandidate(
            candidateId="OMIF4-08", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q07", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="rampa metálica de 30 graus acoplada a bloco quadrado",
            question=AuthorQuestionPayload(
                title="Comprimento da rampa acoplada a bloco quadrado de 10 cm",
                statement=(
                    "Um bloco quadrado $ABCD$ de aresta $10\\text{ cm}$ é acoplado lateralmente a uma rampa "
                    "em forma de triângulo retângulo $BCE$ (com ângulo reto em $B$), de modo que o plano "
                    "inclinado $CE$ forma $30^\\circ$ com a base horizontal $BE$, conforme o desenho.\n\n"
                    "Quanto mede a face inclinada $CE$ da rampa?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15\\text{ cm}$"),
                    QuestionOption(label="B", text="$20\\text{ cm}$"),
                    QuestionOption(label="C", text="$22\\text{ cm}$"),
                    QuestionOption(label="D", text="$24\\text{ cm}$"),
                    QuestionOption(label="E", text="$25\\text{ cm}$"),
                ],
                correctOption="B",
                hint="No triângulo retângulo $BCE$, $BC = 10\\text{ cm}$ é o cateto oposto ao ângulo de $30^\\circ$ e $CE$ é a hipotenusa.",
                authorSolution=(
                    "Como $ABCD$ é quadrado de lado $10\\text{ cm}$, o cateto $BC = 10\\text{ cm}$ opõe-se ao "
                    "ângulo de $30^\\circ$ no triângulo retângulo $BCE$. Logo:\n\n"
                    "$$\\sin 30^\\circ = \\frac{BC}{CE} \\implies \\frac{1}{2} = \\frac{10}{CE} \\implies CE = 20\\text{ cm}.$$\n\n"
                    "Portanto, a face inclinada mede $20\\text{ cm}$ (alternativa B)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/quadrado-rampa-30.svg",
                    alt="Bloco quadrado ABCD de 10 cm acoplado à rampa triangular retângulo BCE com ângulo de 30 graus em E.",
                    caption="Acoplamento do bloco quadrado à rampa de 30°.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ce = 10 * 2\nassert ce == 20\nRESULT = str(ce)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="20",
        ),
        # OMIF4-09 (C)
        StagedCandidate(
            candidateId="OMIF4-09", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q08", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="seleção às cegas de parafusos métricos em gaveta de oficina",
            question=AuthorQuestionPayload(
                title="Retirada mínima de parafusos para garantir quatro iguais",
                statement=(
                    "Em uma gaveta fechada da oficina mecânica estão misturados $9$ parafusos M4, $7$ parafusos "
                    "M5 e $6$ parafusos M6. Durante uma queda de energia, um técnico precisa apanhar parafusos "
                    "no escuro, um de cada vez, sem devolvê-los à gaveta.\n\n"
                    "Quantos parafusos, no mínimo, precisam ser apanhados para garantir com absoluta certeza "
                    "ao menos $4$ peças do mesmo modelo?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7$"),
                    QuestionOption(label="B", text="$9$"),
                    QuestionOption(label="C", text="$10$"),
                    QuestionOption(label="D", text="$12$"),
                    QuestionOption(label="E", text="$13$"),
                ],
                correctOption="C",
                hint="Pense no pior cenário possível sem atingir $4$ de nenhum modelo: retirar $3$ de cada um dos $3$ tipos.",
                authorSolution=(
                    "Pelo Princípio da Casa dos Pombos, no pior caso possível o técnico retira no máximo $3$ "
                    "parafusos de cada um dos três modelos ($3$ M4 + $3$ M5 + $3$ M6 $= 9$ parafusos) sem ainda "
                    "completar $4$ iguais.\n\n"
                    "O $10\\text{º}$ parafuso retirado obrigatoriamente completará $4$ unidades de um dos modelos. "
                    "Logo, o mínimo garantido é $10$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="min_draw = 3 * 3 + 1\nassert min_draw == 10\nRESULT = str(min_draw)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="10",
        ),
        # OMIF4-10 (D)
        StagedCandidate(
            candidateId="OMIF4-10", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q09", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="contagem de divisores ímpares em redutor mecânico de 2520 passos",
            question=AuthorQuestionPayload(
                title="Divisores positivos ímpares de um redutor de 2520 passos",
                statement=(
                    "Um redutor de precisão divide uma volta completa em $2\\,520$ passos angulares. Para "
                    "programar certos ensaios assimétricos, o controlador só aceita subgrupos cujo tamanho "
                    "seja um divisor inteiro positivo ímpar de $2\\,520$.\n\n"
                    "Quantos tamanhos de subgrupo atendem a essa exigência?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$6$"),
                    QuestionOption(label="B", text="$8$"),
                    QuestionOption(label="C", text="$10$"),
                    QuestionOption(label="D", text="$12$"),
                    QuestionOption(label="E", text="$16$"),
                ],
                correctOption="D",
                hint="Fatore $2\\,520 = 2^3 \\cdot 3^2 \\cdot 5^1 \\cdot 7^1$ e ignore o fator $2^3$ para contar apenas os divisores ímpares.",
                authorSolution=(
                    "Decompondo $2\\,520$ em fatores primos:\n\n"
                    "$$2\\,520 = 2^3 \\cdot 3^2 \\cdot 5^1 \\cdot 7^1.$$\n\n"
                    "Todo divisor positivo ímpar usa expoente $0$ no primo $2$, combinando livremente os demais "
                    "fatores primos:\n\n"
                    "$$(2 + 1)(1 + 1)(1 + 1) = 3 \\cdot 2 \\cdot 2 = 12\\text{ divisores ímpares}.$$\n\n"
                    "Portanto, existem $12$ tamanhos válidos (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="cnt = sum(1 for d in range(1, 2521) if 2520 % d == 0 and d % 2 == 1)\nassert cnt == 12\nRESULT = str(cnt)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="12",
        ),
        # OMIF4-11 (E)
        StagedCandidate(
            candidateId="OMIF4-11", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q10", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="identificação de três caixas de tarugos metálicos mal etiquetadas",
            question=AuthorQuestionPayload(
                title="Identificação de caixas metálicas com todas as etiquetas trocadas",
                statement=(
                    "Três caixas lacradas no almoxarifado contêm tarugos metálicos: uma guarda apenas tarugos "
                    "de cobre, outra guarda apenas tarugos de alumínio e a terceira guarda tarugos mistos "
                    "(cobre e alumínio). Um erro de expedição trocou todas as etiquetas de forma que nenhuma "
                    "das três caixas exibe seu conteúdo real.\n\n"
                    "Para descobrir com certeza o conteúdo de todas as três caixas retirando apenas $1$ tarugo "
                    "de uma única caixa, de qual caixa o técnico deve retirar a amostra?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Da caixa etiquetada \"Cobre\"."),
                    QuestionOption(label="B", text="Da caixa etiquetada \"Alumínio\"."),
                    QuestionOption(label="C", text="De qualquer uma das três caixas."),
                    QuestionOption(label="D", text="É impossível identificar todas com uma única retirada."),
                    QuestionOption(label="E", text="Da caixa etiquetada \"Misto\"."),
                ],
                correctOption="E",
                hint="Como a caixa etiquetada \"Misto\" não pode conter tarugos mistos, ela necessariamente guarda um único metal puro.",
                authorSolution=(
                    "Como todas as etiquetas estão erradas, a caixa rotulada \"Misto\" contém exclusivamente "
                    "cobre ou exclusivamente alumínio. Ao retirar $1$ tarugo dessa caixa:\n\n"
                    "- Se sair cobre, ela é a caixa \"Cobre\". A caixa rotulada \"Alumínio\" não pode ser alumínio "
                    "(etiqueta errada) nem cobre (já encontrada), logo é \"Misto\"; a restante (rotulada \"Cobre\") é \"Alumínio\".\n"
                    "- Se sair alumínio, o raciocínio simétrico determina todas as três de forma única.\n\n"
                    "Já abrir \"Cobre\" ou \"Alumínio\" pode gerar ambiguidade (ex.: tirar alumínio de \"Cobre\" não "
                    "distingue entre \"Alumínio\" e \"Misto\"). Logo, deve-se abrir a caixa \"Misto\" (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="# Verifica unicidade ao amostrar da caixa rotulada 'Misto' sob desarranjo total\nimport itertools\nlabels = ['Cobre', 'Aluminio', 'Misto']\nderangements = [p for p in itertools.permutations(labels) if all(p[i] != labels[i] for i in range(3))]\nassert len(derangements) == 2\n# Na posicao 2 ('Misto'), os conteudos possiveis nos 2 desarranjos sao distintos ('Cobre' e 'Aluminio')\nassert len({p[2] for p in derangements}) == 2\nRESULT = 'Misto'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Misto",
        ),
        # OMIF4-12 (A)
        StagedCandidate(
            candidateId="OMIF4-12", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q11", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="leitura espelhada em mostrador de dois visores de painel",
            question=AuthorQuestionPayload(
                title="Leitura espelhada em mostrador digital de dois visores",
                statement=(
                    "Um mostrador industrial de dois visores exibe o inteiro $\\overline{xy}$. Quando o operador "
                    "inverte fisicamente o cabo dos dois visores, o painel passa a exibir $\\overline{yx}$. "
                    "Somando a leitura normal com a leitura espelhada obtém-se $143$, e o visor da esquerda "
                    "marca exatamente $3$ unidades a mais que o visor da direita.\n\n"
                    "Que número aparecia na leitura normal $\\overline{xy}$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$85$"),
                    QuestionOption(label="B", text="$74$"),
                    QuestionOption(label="C", text="$83$"),
                    QuestionOption(label="D", text="$94$"),
                    QuestionOption(label="E", text="$96$"),
                ],
                correctOption="A",
                hint="Note que $\\overline{xy} + \\overline{yx} = 11(x + y) = 143$, fornecendo $x + y$ diretamente.",
                authorSolution=(
                    "Na base $10$, temos:\n\n"
                    "$$(10x + y) + (10y + x) = 11(x + y) = 143 \\implies x + y = 13.$$\n\n"
                    "Combinando com $x - y = 3$, somamos as duas equações: $2x = 16 \\implies x = 8$ e $y = 5$. "
                    "Portanto, o código é $85$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [10*x + y for x in range(1, 10) for y in range(10) if (10*x + y) + (10*y + x) == 143 and x - y == 3]\nassert sols == [85]\nRESULT = str(sols[0])\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="85",
        ),
        # OMIF4-13 (B) — SVG 3
        StagedCandidate(
            candidateId="OMIF4-13", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q12", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="área de placa triangular com hastes articuladas a 60 graus",
            question=AuthorQuestionPayload(
                title="Superfície de placa triangular articulada sob ângulo de 60°",
                statement=(
                    "Duas hastes metálicas $PQ = 12\\text{ cm}$ e $PR = 10\\text{ cm}$ são articuladas no pino "
                    "$P$ formando um ângulo interno $\\angle QPR = 60^\\circ$, delimitando a placa triangular "
                    "$PQR$ exibida no desenho técnico.\n\n"
                    "Quanto mede a superfície dessa placa triangular?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$24\\sqrt{3}\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$30\\sqrt{3}\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$36\\sqrt{3}\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$45\\sqrt{3}\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$60\\sqrt{3}\\text{ cm}^2$"),
                ],
                correctOption="B",
                hint="Aplique a fórmula trigonométrica da área: $S = \\dfrac{1}{2} \\cdot PQ \\cdot PR \\cdot \\sin 60^\\circ$.",
                authorSolution=(
                    "Usando $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$:\n\n"
                    "$$S = \\frac{1}{2} \\cdot 12 \\cdot 10 \\cdot \\frac{\\sqrt{3}}{2} = 30\\sqrt{3}\\text{ cm}^2.$$\n\n"
                    "Portanto, a placa mede $30\\sqrt{3}\\text{ cm}^2$ (alternativa B)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/placa-hastes-60.svg",
                    alt="Placa triangular PQR com hastes PQ de 12 cm e PR de 10 cm sob ângulo de 60 graus em P.",
                    caption="Hastes PQ e PR articuladas sob ângulo de 60°.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\ns = sp.Rational(1, 2) * 12 * 10 * sp.sin(sp.pi / 3)\nassert s == 30 * sp.sqrt(3)\nRESULT = '30*sqrt(3)'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="30*sqrt(3)",
        ),
        # OMIF4-14 (C)
        StagedCandidate(
            candidateId="OMIF4-14", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q13", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="teste de aritmética de precisão arbitrária em microprocessador",
            question=AuthorQuestionPayload(
                title="Soma dos dígitos decimais de 10 elevado a 30 menos 37",
                statement=(
                    "Para validar uma biblioteca de inteiros de precisão arbitrária, um programador calculou "
                    "o número $W = 10^{30} - 37$ e em seguida somou todos os dígitos decimais de $W$.\n\n"
                    "Que valor o programa retornou para essa soma de dígitos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$252$"),
                    QuestionOption(label="B", text="$258$"),
                    QuestionOption(label="C", text="$261$"),
                    QuestionOption(label="D", text="$270$"),
                    QuestionOption(label="E", text="$279$"),
                ],
                correctOption="C",
                hint="$10^{30} - 1$ possui exatamente trinta algarismos $9$; subtraia $36$ desse número para observar os dois últimos dígitos.",
                authorSolution=(
                    "Escrevemos $10^{30} - 37 = (10^{30} - 1) - 36$. Como $10^{30} - 1$ consiste em $30$ dígitos "
                    "iguais a $9$, subtrair $36$ altera apenas os dois últimos dígitos ($99 - 36 = 63$), deixando "
                    "$28$ dígitos iguais a $9$ à esquerda.\n\n"
                    "Logo, a soma dos dígitos de $W$ é:\n\n"
                    "$$28 \\cdot 9 + 6 + 3 = 252 + 9 = 261.$$\n\n"
                    "O programa retornou $261$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="s = sum(int(ch) for ch in str(10**30 - 37))\nassert s == 261\nRESULT = str(s)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="261",
        ),
        # OMIF4-15 (D)
        StagedCandidate(
            candidateId="OMIF4-15", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q14", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="conferência dimensional de chapa triangular em caldeiraria",
            question=AuthorQuestionPayload(
                title="Área de chapa triangular com lados 10 cm, 17 cm e 21 cm",
                statement=(
                    "Um caldeireiro mediu com paquímetro as três bordas retilíneas de uma chapa triangular "
                    "avulsa e anotou os comprimentos $10\\text{ cm}$, $17\\text{ cm}$ e $21\\text{ cm}$.\n\n"
                    "Quantos centímetros quadrados mede a superfície dessa chapa?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$64\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$72\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$80\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$84\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$96\\text{ cm}^2$"),
                ],
                correctOption="D",
                hint="Calcule o semiperímetro $p = \\dfrac{10 + 17 + 21}{2} = 24\\text{ cm}$ e aplique a fórmula de Heron.",
                authorSolution=(
                    "O semiperímetro é $p = \\frac{10 + 17 + 21}{2} = 24\\text{ cm}$. Pela fórmula de Heron:\n\n"
                    "$$S = \\sqrt{24(24 - 10)(24 - 17)(24 - 21)} = \\sqrt{24 \\cdot 14 \\cdot 7 \\cdot 3} = "
                    "\\sqrt{(2^3 \\cdot 3)(2 \\cdot 7) \\cdot 7 \\cdot 3} = \\sqrt{2^4 \\cdot 3^2 \\cdot 7^2} = 4 \\cdot 3 \\cdot 7 = 84\\text{ cm}^2.$$\n\n"
                    "Portanto, a chapa mede $84\\text{ cm}^2$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\np = (10 + 17 + 21) // 2\ns = math.isqrt(p * (p - 10) * (p - 17) * (p - 21))\nassert s == 84\nRESULT = str(s)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="84",
        ),
        # OMIF4-16 (E)
        StagedCandidate(
            candidateId="OMIF4-16", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q15", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="preparo de fluido refrigerante por mistura de concentrações",
            question=AuthorQuestionPayload(
                title="Mistura de soluções refrigerantes para atingir 32% de aditivo",
                statement=(
                    "Para abastecer um torno CNC, o operador precisa preparar um fluido refrigerante com "
                    "concentração exatamente igual a $32\\%$ de aditivo anticorrosivo. Ele dispõe de $30\\text{ L}$ "
                    "de uma solução concentrada a $50\\%$ e de um tambor contendo solução diluída a $20\\%$.\n\n"
                    "Quantos litros da solução a $20\\%$ devem ser misturados aos $30\\text{ L}$ da solução a "
                    "$50\\%$ para obter a concentração desejada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$25\\text{ L}$"),
                    QuestionOption(label="B", text="$30\\text{ L}$"),
                    QuestionOption(label="C", text="$35\\text{ L}$"),
                    QuestionOption(label="D", text="$40\\text{ L}$"),
                    QuestionOption(label="E", text="$45\\text{ L}$"),
                ],
                correctOption="E",
                hint="Iguale o volume total de aditivo puro antes e depois da mistura: $0{,}20x + 0{,}50 \\cdot 30 = 0{,}32(x + 30)$.",
                authorSolution=(
                    "Seja $x$ o volume (em litros) da solução a $20\\%$. Conservando o volume de aditivo puro:\n\n"
                    "$$0{,}20x + 0{,}50 \\cdot 30 = 0{,}32(x + 30)$$\n\n"
                    "$$0{,}20x + 15 = 0{,}32x + 9{,}6 \\implies 0{,}12x = 5{,}4 \\implies x = \\frac{5{,}4}{0{,}12} = 45\\text{ L}.$$\n\n"
                    "Logo, devem ser misturados $45\\text{ L}$ da solução a $20\\%$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nx = (Fraction(50, 100) * 30 - Fraction(32, 100) * 30) / (Fraction(32, 100) - Fraction(20, 100))\nassert x == 45\nRESULT = str(x)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="45",
        ),
        # OMIF4-17 (A)
        StagedCandidate(
            candidateId="OMIF4-17", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q16", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="fabricação de esquadro metálico pitagórico de cateto 11 cm",
            question=AuthorQuestionPayload(
                title="Perímetro de esquadro pitagórico com cateto primo de 11 cm",
                statement=(
                    "Um serralheiro fabrica um esquadro em formato de triângulo retângulo cujos três lados "
                    "medem números inteiros positivos (em centímetros). Sabendo que o menor cateto mede "
                    "exatamente $11\\text{ cm}$, quantos centímetros mede o perímetro completo desse esquadro?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$132\\text{ cm}$"),
                    QuestionOption(label="B", text="$121\\text{ cm}$"),
                    QuestionOption(label="C", text="$130\\text{ cm}$"),
                    QuestionOption(label="D", text="$140\\text{ cm}$"),
                    QuestionOption(label="E", text="$144\\text{ cm}$"),
                ],
                correctOption="A",
                hint="Escreva $c^2 - b^2 = (c - b)(c + b) = 11^2 = 121$; como $c - b < c + b$ e $11$ é primo, há uma única fatoração possível.",
                authorSolution=(
                    "Sejam $b$ o outro cateto e $c$ a hipotenusa ($b < c$ inteiros). Pelo Teorema de Pitágoras:\n\n"
                    "$$c^2 - b^2 = 11^2 = 121 \\implies (c - b)(c + b) = 121.$$\n\n"
                    "Como $c - b$ e $c + b$ são divisores positivos distintos de $121 = 11^2$, a única possibilidade "
                    "é $c - b = 1$ e $c + b = 121$, donde $c = 61\\text{ cm}$ e $b = 60\\text{ cm}$.\n\n"
                    "O perímetro completo vale $11 + 60 + 61 = 132\\text{ cm}$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(11, b, c) for b in range(1, 200) for c in range(b+1, 200) if 11**2 + b**2 == c**2]\nassert sols == [(11, 60, 61)]\nRESULT = str(sum(sols[0]))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="132",
        ),
        # OMIF4-18 (B)
        StagedCandidate(
            candidateId="OMIF4-18", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q17", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="repartição de 14 placas idênticas entre quatro laboratórios",
            question=AuthorQuestionPayload(
                title="Distribuição de placas idênticas com cota mínima por laboratório",
                statement=(
                    "Quatorze placas controladoras idênticas serão repartidas entre $4$ laboratórios distintos "
                    "(Eletrônica, Automação, Robótica e Telecomunicações), com a exigência de que cada "
                    "laboratório receba pelo menos $2$ placas.\n\n"
                    "De quantas maneiras distintas essa repartição pode ser efetuada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$56$"),
                    QuestionOption(label="B", text="$84$"),
                    QuestionOption(label="C", text="$120$"),
                    QuestionOption(label="D", text="$165$"),
                    QuestionOption(label="E", text="$210$"),
                ],
                correctOption="B",
                hint="Entregue inicialmente $2$ placas a cada laboratório ($8$ placas alocadas) e distribua as $6$ placas restantes livremente entre os $4$ laboratórios.",
                authorSolution=(
                    "Atribuindo primeiro a cota obrigatória de $2$ placas a cada um dos $4$ laboratórios, "
                    "restam $14 - 8 = 6$ placas idênticas para distribuir sem restrição entre $4$ variáveis inteiras "
                    "não negativas ($x_1 + x_2 + x_3 + x_4 = 6$).\n\n"
                    "Pelo método de estrelas e barras:\n\n"
                    "$$\\binom{6 + 4 - 1}{4 - 1} = \\binom{9}{3} = \\frac{9 \\cdot 8 \\cdot 7}{3 \\cdot 2 \\cdot 1} = 84.$$\n\n"
                    "Portanto, existem $84$ maneiras distintas (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ncnt = math.comb(6 + 4 - 1, 3)\nassert cnt == 84\nRESULT = str(cnt)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="84",
        ),
        # OMIF4-19 (C) — SVG 4
        StagedCandidate(
            candidateId="OMIF4-19", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q18", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="partição de placa triangular por cevianas sucessivas",
            question=AuthorQuestionPayload(
                title="Área de setor interno em triângulo particionado por cevianas",
                statement=(
                    "Um defletor metálico triangular $ABC$ cobre exatamente $90\\text{ cm}^2$. Ao longo da "
                    "aresta inferior $BC$, um pino $D$ reparte a base na proporção $BD : DC = 2 : 3$. Na "
                    "metade exata do reforço interno $AD$, fixa-se o conector $E$, isolando o subpainel $ABE$.\n\n"
                    "Quantos centímetros quadrados correspondem ao subpainel $ABE$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$12\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$15\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$18\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$20\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$24\\text{ cm}^2$"),
                ],
                correctOption="C",
                hint="Triângulos com mesma altura têm áreas proporcionais às suas bases: ache primeiro $[ABD]$ em função de $[ABC]$ e depois divida ao meio usando o ponto médio $E$.",
                authorSolution=(
                    "Os triângulos $ABD$ e $ABC$ têm a mesma altura relativa à reta $BC$. Como $BD : DC = 2 : 3$, "
                    "temos $\\frac{BD}{BC} = \\frac{2}{5}$, logo:\n\n"
                    "$$[ABD] = \\frac{2}{5} \\cdot 90 = 36\\text{ cm}^2.$$\n\n"
                    "Como $E$ é ponto médio de $AD$, a ceviana $BE$ é mediana de $\\triangle ABD$ e divide sua "
                    "área em duas partes iguais:\n\n"
                    "$$[ABE] = \\frac{36}{2} = 18\\text{ cm}^2.$$\n\n"
                    "Portanto, o setor $ABE$ mede $18\\text{ cm}^2$ (alternativa C)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/triangulo-particao-razao.svg",
                    alt="Triângulo ABC de 90 cm² com ponto D dividindo BC na razão 2 para 3 e ponto médio E em AD destacando o triângulo ABE.",
                    caption="Partição da placa ABC em razão 2:3 e mediana BE.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\narea = Fraction(2, 5) * 90 * Fraction(1, 2)\nassert area == 18\nRESULT = str(area)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="18",
        ),
        # OMIF4-20 (D)
        StagedCandidate(
            candidateId="OMIF4-20", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q19", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="escalonamento geométrico de capacidade de armazenamento em servidor",
            question=AuthorQuestionPayload(
                title="Quinto termo de progressão geométrica a partir de somas parciais",
                statement=(
                    "A capacidade alocada mensalmente em um cluster de dados cresce segundo uma progressão "
                    "geométrica de termos positivos $(a_1, a_2, a_3, \\dots)$. Sabe-se que o acumulado dos "
                    "$3$ primeiros meses foi $21\\text{ TB}$ e o acumulado dos $6$ primeiros meses foi $189\\text{ TB}$.\n\n"
                    "Quantos terabytes foram alocados isoladamente no $5\\text{º}$ mês ($a_5$)?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$24\\text{ TB}$"),
                    QuestionOption(label="B", text="$32\\text{ TB}$"),
                    QuestionOption(label="C", text="$36\\text{ TB}$"),
                    QuestionOption(label="D", text="$48\\text{ TB}$"),
                    QuestionOption(label="E", text="$64\\text{ TB}$"),
                ],
                correctOption="D",
                hint="Note que $S_6 = S_3 + q^3 S_3 = S_3(1 + q^3)$, o que permite achar a razão $q$ diretamente dividindo $189$ por $21$.",
                authorSolution=(
                    "Como $a_4 + a_5 + a_6 = q^3(a_1 + a_2 + a_3) = q^3 S_3$, temos:\n\n"
                    "$$S_6 = S_3(1 + q^3) \\implies 189 = 21(1 + q^3) \\implies 1 + q^3 = 9 \\implies q^3 = 8 \\implies q = 2.$$\n\n"
                    "Com $q = 2$, segue de $S_3 = a_1(1 + 2 + 4) = 7a_1 = 21$ que $a_1 = 3\\text{ TB}$. Logo:\n\n"
                    "$$a_5 = a_1 \\cdot q^4 = 3 \\cdot 2^4 = 48\\text{ TB}.$$\n\n"
                    "Portanto, no $5\\text{º}$ mês foram alocados $48\\text{ TB}$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="q = round((189 // 21 - 1) ** (1/3))\na1 = 21 // (1 + q + q**2)\na5 = a1 * (q**4)\nassert q == 2 and a1 == 3 and a5 == 48\nRESULT = str(a5)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="48",
        ),
        # OMIF4-21 (E)
        StagedCandidate(
            candidateId="OMIF4-21", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q20", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="contagem de zeros finais em benchmark numérico de 125 fatorial",
            question=AuthorQuestionPayload(
                title="Quantidade de zeros terminais na escrita decimal de 125!",
                statement=(
                    "Durante um *benchmark* de compilador numérico, o sistema calcula o fatorial exato $125!$ "
                    "e conta quantos algarismos $0$ consecutivos aparecem no final de sua representação decimal.\n\n"
                    "Quantos zeros terminais possui $125!$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$25$"),
                    QuestionOption(label="B", text="$28$"),
                    QuestionOption(label="C", text="$29$"),
                    QuestionOption(label="D", text="$30$"),
                    QuestionOption(label="E", text="$31$"),
                ],
                correctOption="E",
                hint="Cada zero terminal vem de um fator $10 = 2 \\cdot 5$; como há muito mais fatores $2$ que $5$, conte o expoente de $5$ em $125!$ usando $\\lfloor 125/5 \\rfloor + \\lfloor 125/25 \\rfloor + \\lfloor 125/125 \\rfloor$.",
                authorSolution=(
                    "Pela fórmula de Legendre, o expoente do primo $5$ na fatoração de $125!$ é:\n\n"
                    "$$v_5(125!) = \\left\\lfloor \\frac{125}{5} \\right\\rfloor + \\left\\lfloor \\frac{125}{25} \\right\\rfloor + \\left\\lfloor \\frac{125}{125} \\right\\rfloor = 25 + 5 + 1 = 31.$$\n\n"
                    "Como o expoente do primo $2$ em $125!$ é bem maior que $31$, formam-se exatamente $31$ "
                    "fatores $10$, logo $125!$ termina em $31$ zeros consecutivos (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ns = str(math.factorial(125))\nzeros = len(s) - len(s.rstrip('0'))\nassert zeros == 31\nRESULT = str(zeros)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="31",
        ),
        # OMIF4-22 (B)
        StagedCandidate(
            candidateId="OMIF4-22", officialRefId="omif:2022:1ª Fase:Ensino Médio Técnico:Q21", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="interpolação polinomial de resto em análise de filtro digital",
            question=AuthorQuestionPayload(
                title="Avaliação do polinômio resto em divisão por produto linear",
                statement=(
                    "Na análise de um filtro digital, um polinômio $P(x)$ de coeficientes reais deixa resto $5$ "
                    "ao ser dividido por $(x - 1)$ e deixa resto $11$ ao ser dividido por $(x - 3)$. Seja $R(x)$ "
                    "o polinômio resto obtido na divisão de $P(x)$ pelo produto $(x - 1)(x - 3)$.\n\n"
                    "Quanto vale $R(5)$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15$"),
                    QuestionOption(label="B", text="$17$"),
                    QuestionOption(label="C", text="$19$"),
                    QuestionOption(label="D", text="$21$"),
                    QuestionOption(label="E", text="$23$"),
                ],
                correctOption="B",
                hint="Como o divisor $(x - 1)(x - 3)$ tem grau $2$, o resto tem a forma $R(x) = ax + b$, com $R(1) = P(1) = 5$ e $R(3) = P(3) = 11$.",
                authorSolution=(
                    "Escrevemos $P(x) = (x - 1)(x - 3)Q(x) + R(x)$, onde $\\deg R \\le 1$, isto é, $R(x) = ax + b$. "
                    "Pelo Teorema do Resto, $P(1) = 5$ e $P(3) = 11$, logo:\n\n"
                    "- $R(1) = a + b = 5$;\n"
                    "- $R(3) = 3a + b = 11$.\n\n"
                    "Subtraindo as duas equações: $2a = 6 \\implies a = 3$ e $b = 2$, ou seja, $R(x) = 3x + 2$. "
                    "Portanto, $R(5) = 3 \\cdot 5 + 2 = 17$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="a = (11 - 5) // (3 - 1)\nb = 5 - a\nr5 = a * 5 + b\nassert r5 == 17\nRESULT = str(r5)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="17",
        ),
        # OMIF4-23 (Dissertativa) — SVG 5
        StagedCandidate(
            candidateId="OMIF4-23", officialRefId="omif:2022:2ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="dimensionamento de arruela metálica concêntrica com haste tangente",
            question=AuthorQuestionPayload(
                title="Área, contornos e corda tangente em arruela metálica",
                statement=(
                    "Uma arruela metálica plana tem formato de coroa circular concêntrica (centro $O$), "
                    "com raio do furo interno $r = 5\\text{ cm}$ e raio externo $R = 13\\text{ cm}$. Uma haste "
                    "retilínea $AB$ tem suas extremidades sobre a borda externa e tangencia exatamente o furo "
                    "interno, conforme o esquema técnico.\n\n"
                    "(a) Expresse, em função de $\\pi$, a superfície metálica da arruela e o percurso total "
                    "combinado das circunferências interna e externa no corte a laser.\n"
                    "(b) Determine o comprimento exato da haste tangente $AB$, justificando pelo Teorema de Pitágoras."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="O raio traçado do centro $O$ até o ponto de tangência $T$ é perpendicular à haste $AB$ e divide-a ao meio.",
                authorSolution=(
                    "Item (a): A área da coroa circular é a diferença entre as áreas dos discos externo e interno:\n\n"
                    "$$A = \\pi R^2 - \\pi r^2 = \\pi(13^2 - 5^2) = \\pi(169 - 25) = 144\\pi\\text{ cm}^2.$$\n\n"
                    "O comprimento total de corte (contorno externo + contorno interno) vale:\n\n"
                    "$$L = 2\\pi R + 2\\pi r = 2\\pi(13 + 5) = 36\\pi\\text{ cm}.$$\n\n"
                    "Item (b): Seja $T$ o ponto em que $AB$ tangencia a circunferência interna. Como o raio $OT$ "
                    "é perpendicular à tangente $AB$, o triângulo $OTB$ é retângulo em $T$, com $OT = 5\\text{ cm}$ "
                    "e $OB = 13\\text{ cm}$. Logo:\n\n"
                    "$$TB = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\text{ cm}.$$\n\n"
                    "Por simetria, $T$ é ponto médio da corda $AB$, portanto $AB = 2 \\cdot 12 = 24\\text{ cm}$."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/arruela-coroa-tangente.svg",
                    alt="Arruela em coroa circular concêntrica de raio interno 5 cm e externo 13 cm com haste AB tangente ao furo interno.",
                    caption="Arruela concêntrica e haste tangente AB.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\narea_pi = 13**2 - 5**2\nperim_pi = 2 * (13 + 5)\nab = 2 * math.isqrt(13**2 - 5**2)\nassert area_pi == 144 and perim_pi == 36 and ab == 24\nRESULT = '144pi; 36pi; 24'\n",
            proofExpectedAnswer="144pi; 36pi; 24",
        ),
        # OMIF4-24 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF4-24", officialRefId="omif:2022:2ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="associação em paralelo de resistores inteiros resultando em 6 ohms",
            question=AuthorQuestionPayload(
                title="Pares inteiros de resistores em paralelo com equivalente de 6 ohms",
                statement=(
                    "Dois resistores cujas resistências nominais são inteiros positivos $R_1$ e $R_2$ (em ohms, "
                    "com $R_1 \\le R_2$) são associados em paralelo, obtendo-se resistência equivalente exatamente "
                    "igual a $6\\,\\Omega$, segundo a lei física:\n\n"
                    "$$\\frac{1}{R_1} + \\frac{1}{R_2} = \\frac{1}{6}.$$\n\n"
                    "(a) Demonstre que essa equação equivale à identidade fatorada $(R_1 - 6)(R_2 - 6) = 36$.\n"
                    "(b) Liste todos os pares inteiros positivos $(R_1, R_2)$ com $R_1 \\le R_2$ que satisfazem a associação."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Multiplique ambos os membros por $6 R_1 R_2$, passe tudo para um lado e some $36$ aos dois membros para fatorar.",
                authorSolution=(
                    "Item (a): Multiplicando $\\frac{1}{R_1} + \\frac{1}{R_2} = \\frac{1}{6}$ por $6 R_1 R_2$:\n\n"
                    "$$6R_2 + 6R_1 = R_1 R_2 \\implies R_1 R_2 - 6R_1 - 6R_2 = 0.$$\n\n"
                    "Somando $36$ aos dois membros:\n\n"
                    "$$R_1 R_2 - 6R_1 - 6R_2 + 36 = 36 \\implies (R_1 - 6)(R_2 - 6) = 36.$$\n\n"
                    "Item (b): Como $R_1, R_2 > 6$ (pois $\\frac{1}{R_i} < \\frac{1}{6}$) e $R_1 \\le R_2$, "
                    "os fatores positivos $(d_1, d_2) = (R_1 - 6, R_2 - 6)$ com $d_1 \\le d_2$ e $d_1 d_2 = 36$ são:\n\n"
                    "- $(1, 36) \\implies (R_1, R_2) = (7, 42)$;\n"
                    "- $(2, 18) \\implies (R_1, R_2) = (8, 24)$;\n"
                    "- $(3, 12) \\implies (R_1, R_2) = (9, 18)$;\n"
                    "- $(4, 9) \\implies (R_1, R_2) = (10, 15)$;\n"
                    "- $(6, 6) \\implies (R_1, R_2) = (12, 12)$.\n\n"
                    "Há exatamente $5$ pares: $(7, 42), (8, 24), (9, 18), (10, 15)$ e $(12, 12)$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(r1, r2) for r1 in range(7, 50) for r2 in range(r1, 50) if 6*(r1 + r2) == r1*r2]\nassert sols == [(7, 42), (8, 24), (9, 18), (10, 15), (12, 12)]\nRESULT = str(len(sols))\n",
            proofExpectedAnswer="5",
        ),
        # OMIF4-25 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF4-25", officialRefId="omif:2022:2ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="auditoria probabilística de defeitos em duas linhas CNC",
            question=AuthorQuestionPayload(
                title="Probabilidade condicional em controle de qualidade de duas linhas CNC",
                statement=(
                    "Uma indústria produz eixos metálicos em duas linhas de usinagem CNC, $L_1$ e $L_2$. "
                    "A linha $L_1$ responde por $60\\%$ da produção diária e apresenta taxa de defeito de $5\\%$; "
                    "a linha $L_2$ responde pelos $40\\%$ restantes e apresenta taxa de defeito de $10\\%$. "
                    "Todas as peças do dia são reunidas em um único lote misto.\n\n"
                    "(a) Ao retirar aleatoriamente um eixo desse lote misto, qual chance existe de a peça "
                    "apresentar defeito?\n"
                    "(b) Dado que o eixo retirado estava defeituoso, qual probabilidade condicional (em fração "
                    "irredutível) aponta origem na linha $L_2$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Use o Teorema da Probabilidade Total no item (a) e o Teorema de Bayes $P(L_2 \\mid D) = \\dfrac{P(L_2 \\cap D)}{P(D)}$ no item (b).",
                authorSolution=(
                    "Item (a): Seja $D$ o evento \"eixo defeituoso\". Pelo Teorema da Probabilidade Total:\n\n"
                    "$$P(D) = P(L_1)P(D \\mid L_1) + P(L_2)P(D \\mid L_2) = 0{,}60 \\cdot 0{,}05 + 0{,}40 \\cdot 0{,}10 = 0{,}03 + 0{,}04 = 0{,}07 = 7\\%.$$\n\n"
                    "Item (b): Pelo Teorema de Bayes:\n\n"
                    "$$P(L_2 \\mid D) = \\frac{P(L_2)P(D \\mid L_2)}{P(D)} = \\frac{0{,}04}{0{,}07} = \\frac{4}{7}.$$\n\n"
                    "Portanto, a probabilidade global de defeito é $7\\%$ (ou $\\frac{7}{100}$) e a probabilidade "
                    "condicional de origem na linha $L_2$ é $\\frac{4}{7}$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\npd = Fraction(60, 100) * Fraction(5, 100) + Fraction(40, 100) * Fraction(10, 100)\np_l2_d = (Fraction(40, 100) * Fraction(10, 100)) / pd\nassert pd == Fraction(7, 100) and p_l2_d == Fraction(4, 7)\nRESULT = '7/100; 4/7'\n",
            proofExpectedAnswer="7/100; 4/7",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "omif/cadeia-hexagonos.svg": build_svg_cadeia_hexagonos(),
        "omif/quadrado-rampa-30.svg": build_svg_quadrado_rampa_30(),
        "omif/placa-hastes-60.svg": build_svg_placa_hastes_60(),
        "omif/triangulo-particao-razao.svg": build_svg_triangulo_particao_razao(),
        "omif/arruela-coroa-tangente.svg": build_svg_arruela_coroa_tangente(),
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
