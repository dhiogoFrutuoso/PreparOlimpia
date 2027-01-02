"""Constrói o Lote `omif_b1` (25 questões inéditas + 25 Fichas Abstratas + 4 SVGs técnicos `omif_tecnico`) em staging.

Slots cobertos: primeiros 25 slots pendentes da OMIF (`Ensino Médio Técnico`, 21 `multipla_escolha` + 4 `dissertativa`).
Balanceamento de gabarito (21 objetivas): 4A, 4B, 5C, 4D, 4E (max 23,8% <= 32%), opções numéricas crescentes.
Identidade visual: `omif_tecnico` (diagramas técnicos de alta precisão geométrica/engenharia).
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

BATCH_ID = "omif_b1"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 4 Diagramas Técnicos (`omif_tecnico`) ----------

def build_svg_chapa_quadrado_equilatero() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=256, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma chapa composta por quadrado ABCD de lado 6 cm com triângulo equilátero externo CDE sobre CD, destacando o triângulo sombreado ABE.",
    )
    # Quadrado ABCD: A=(130, 198), B=(250, 198), C=(250, 78), D=(130, 78) -> lado = 120 px (20 px/cm)
    # Wait: E acima de CD -> h_tri = 120 * sqrt(3)/2 = 103.9 -> y_E = 78 - 103.9 = -25 (too high!).
    # Use lado = 92 px: A=(144, 212), B=(236, 212), C=(236, 120), D=(144, 120), E=(190, 120 - 79.7) = (190, 40.3)
    ax, ay = 144, 212
    bx, by = 236, 212
    cx, cy = 236, 120
    dx, dy = 144, 120
    ex, ey = 190, 120 - 92 * math.sqrt(3) / 2

    svg.rect(dx, dy, 92, 92, fill="#ffffff", stroke=th["ink"], stroke_width=2.3)
    svg.polygon([(dx, dy), (cx, cy), (ex, ey)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    # Triângulo destacado ABE
    svg.polygon([(ax, ay), (bx, by), (ex, ey)], fill=th["amber_soft"], fill_opacity=0.82, stroke=th["amber"], stroke_width=2.5)
    # Contorno externo reforçado
    svg.line(ax, ay, bx, by, stroke=th["ink"], stroke_width=2.5)
    svg.line(ax, ay, dx, dy, stroke=th["ink"], stroke_width=2.2)
    svg.line(bx, by, cx, cy, stroke=th["ink"], stroke_width=2.2)
    svg.line(dx, dy, cx, cy, stroke=th["steel"], stroke_width=1.5, dash="5,4")
    # Altura tracejada de E até AB
    svg.line(ex, ey, ex, ay, stroke=th["cyan"], stroke_width=1.8, dash="4,3")

    for x, y in [(ax, ay), (bx, by), (cx, cy), (dx, dy)]:
        svg.vertex(x, y, fill=th["ink"], r=3.6)
    svg.vertex(ex, ey, fill=th["amber"], r=4.2)

    svg.text(ax - 15, ay + 5, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx + 15, by + 5, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 4, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 15, dy + 4, "D", size=14, weight=700, fill=th["ink"])
    svg.text(ex, ey - 12, "E", size=14, weight=700, fill=th["amber"])
    svg.text(190, ay + 18, "6 cm", size=12, weight=700, fill=th["ink"])
    svg.text(bx + 26, (by + cy) / 2 + 4, "6 cm", size=12, weight=700, fill=th["ink"])
    svg.text(268, 72, "△CDE equilátero", size=11, weight=700, fill=th["blueprint"], anchor="start")
    svg.text(190, 246, "Triângulo destacado ABE sobre o quadrado ABCD", size=11, weight=600, fill=th["muted"])
    return svg.render()


def build_svg_menor_caminho_gabinete() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=400, height=244, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico isométrico de um gabinete paralelepípedo retângulo de 15 cm por 5 cm por 3 cm com origem P no canto inferior esquerdo frontal e destino Q no canto superior direito posterior.",
    )
    # Bloco 15 x 5 x 3: escala visual confortável (w=190, depth_x=52, depth_y=-34, h=58)
    x0, y0 = 76, 174
    w, h, dx, dy = 190, 56, 58, -38
    # Faces visíveis
    svg.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 - h), (x0, y0 - h)], fill="#ffffff", stroke=th["ink"], stroke_width=2.2)
    svg.polygon([(x0, y0 - h), (x0 + w, y0 - h), (x0 + w + dx, y0 - h + dy), (x0 + dx, y0 - h + dy)], fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.2)
    svg.polygon([(x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + w + dx, y0 - h + dy), (x0 + w, y0 - h)], fill=th["steel_soft"], stroke=th["ink"], stroke_width=2.2)
    # Arestas internas tracejadas
    svg.line(x0, y0, x0 + dx, y0 + dy, stroke="#94a3b8", stroke_width=1.4, dash="4,3")
    svg.line(x0 + dx, y0 + dy, x0 + w + dx, y0 + dy, stroke="#94a3b8", stroke_width=1.4, dash="4,3")
    svg.line(x0 + dx, y0 + dy, x0 + dx, y0 - h + dy, stroke="#94a3b8", stroke_width=1.4, dash="4,3")

    # Caminho mínimo pela face frontal + superior (cruza aresta superior no ponto M a 3/8 de w)
    mx = x0 + w * (3 / 8)
    my = y0 - h
    svg.line(x0, y0, mx, my, stroke=th["amber"], stroke_width=2.8)
    svg.line(mx, my, x0 + w + dx, y0 - h + dy, stroke=th["amber"], stroke_width=2.8)

    svg.vertex(x0, y0, fill=th["circuit"], r=4.8)
    svg.vertex(x0 + w + dx, y0 - h + dy, fill=th["amber"], r=4.8)
    svg.text(x0 - 15, y0 + 5, "P", size=14, weight=700, fill=th["circuit"])
    svg.text(x0 + w + dx + 15, y0 - h + dy + 4, "Q", size=14, weight=700, fill=th["amber"])

    svg.text(x0 + w / 2, y0 + 20, "15 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 - 24, y0 - h / 2 + 4, "3 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 + w + dx / 2 + 22, y0 + dy / 2 + 12, "5 cm", size=13, weight=700, fill=th["ink"])
    svg.badge(200, 224, "Trajeto de menor comprimento sobre as faces externas", w=336, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_circulos_tangentes_isosceles() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um triângulo isósceles de base 12 cm e lados iguais 10 cm contendo duas circunferências empilhadas: a maior inscrita no triângulo e a menor tangente à maior e aos dois lados laterais.",
    )
    # Triângulo isósceles base 12, lados 10, altura 8. Escala 1 cm = 20 px -> base 240, h 160
    # Base y=200, x: 70..310, ápice=(190, 40)
    s = 20.0
    cx = 190.0
    yb = 200.0
    yt = yb - 8 * s  # 40
    xl, xr = cx - 6 * s, cx + 6 * s

    svg.polygon([(xl, yb), (xr, yb), (cx, yt)], fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    # Círculo maior r1 = 3 cm -> 60 px, centro (cx, yb - 60) = (190, 140)
    r1 = 3 * s
    c1y = yb - r1
    svg.circle(cx, c1y, r1, fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    # Tangente horizontal entre os dois círculos em y = yb - 2*r1 = 80
    y_tan = yb - 2 * r1
    half_w_tan = 6 * s * (2 / 8)
    svg.line(cx - half_w_tan - 16, y_tan, cx + half_w_tan + 16, y_tan, stroke=th["steel"], stroke_width=1.4, dash="4,3")
    # Círculo menor r2 = 0.75 cm -> 15 px, centro (cx, y_tan - 15) = (190, 65)
    r2 = 0.75 * s
    c2y = y_tan - r2
    svg.circle(cx, c2y, r2, fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.2)

    svg.vertex(cx, c1y, fill=th["blueprint"], r=3.2)
    svg.vertex(cx, c2y, fill=th["amber"], r=2.8)
    svg.line(cx, c1y, cx + r1, c1y, stroke=th["blueprint"], stroke_width=1.6, dash="3,2")
    svg.text(cx + 28, c1y - 8, "R", size=13, weight=700, fill=th["blueprint"])
    svg.text(cx + 34, c2y + 4, "r = ?", size=12, weight=700, fill=th["amber"], anchor="start")

    svg.text(cx, yb + 18, "base = 12 cm", size=12, weight=700, fill=th["ink"])
    svg.text(xl + 24, 114, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(xr - 24, 114, "10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(cx, 238, "Circunferências tangentes entre si e aos lados do triângulo", size=11, weight=600, fill=th["muted"])
    return svg.render()


def build_svg_hexagono_ponto_interno() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Hexágono regular ABCDEF com um ponto interno P ligado a todos os seis vértices, destacando alternadamente os triângulos PAB, PCD e PEF.",
    )
    cx, cy, rad = 190.0, 116.0, 84.0
    # Vértices A..F no sentido horário começando à esquerda-baixo
    angles_deg = [180, 120, 60, 0, -60, -120]
    verts = [
        (cx + rad * math.cos(math.radians(a)), cy + rad * math.sin(math.radians(a)))
        for a in angles_deg
    ]
    labels = ["A", "B", "C", "D", "E", "F"]
    px, py = cx + 14.0, cy - 8.0

    # 3 triângulos alternados destacados: PAB (0,1), PCD (2,3), PEF (4,5)
    for idx_pair in [(0, 1), (2, 3), (4, 5)]:
        v1, v2 = verts[idx_pair[0]], verts[idx_pair[1]]
        svg.polygon([(px, py), v1, v2], fill=th["cyan_soft"], stroke=th["cyan"], stroke_width=1.8)
    for idx_pair in [(1, 2), (3, 4), (5, 0)]:
        v1, v2 = verts[idx_pair[0]], verts[idx_pair[1]]
        svg.polygon([(px, py), v1, v2], fill="#ffffff", stroke=th["steel"], stroke_width=1.4)

    svg.polygon(verts, fill="none", stroke=th["ink"], stroke_width=2.5)
    for (vx, vy), lbl in zip(verts, labels):
        svg.vertex(vx, vy, fill=th["ink"], r=3.5)
        ox = cx + (rad + 18) * (vx - cx) / rad
        oy = cy + (rad + 18) * (vy - cy) / rad + 4
        svg.text(ox, oy, lbl, size=14, weight=700, fill=th["ink"])

    svg.vertex(px, py, fill=th["amber"], r=4.4)
    svg.text(px + 14, py - 10, "P", size=14, weight=700, fill=th["amber"])
    # Rótulos das áreas conhecidas nos centróides dos triângulos PAB e PCD
    c_ab = ((px + verts[0][0] + verts[1][0]) / 3, (py + verts[0][1] + verts[1][1]) / 3 + 4)
    c_cd = ((px + verts[2][0] + verts[3][0]) / 3, (py + verts[2][1] + verts[3][1]) / 3 + 4)
    c_ef = ((px + verts[4][0] + verts[5][0]) / 3, (py + verts[4][1] + verts[5][1]) / 3 + 4)
    svg.text(c_ab[0], c_ab[1], "10", size=13, weight=700, fill="#0e7490")
    svg.text(c_cd[0], c_cd[1], "11", size=13, weight=700, fill="#0e7490")
    svg.text(c_ef[0], c_ef[1], "?", size=14, weight=700, fill=th["amber"])

    svg.badge(190, 232, "Hexágono regular ABCDEF · Área total = 72 cm²", w=310, h=22, fill=th["cyan_soft"], stroke=th["cyan"], text_fill="#155e75", size=12, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q01", "1ª Fase", "multipla_escolha", "combinatoria", "facil",
         "Apurar a menor soma de deslocamentos unitários entre quatro pilhas para igualá-las ao valor médio.",
         "Alvo = (22+15+11+8)/4 = 14; sobras positivas = (22-14)+(15-14) = 9 deslocamentos.",
         "Quatro estações com lotes distintos de placas cuja soma admite divisão exata por 4.",
         "Mínimo de peças remanejadas para equalizar todas as estações.",
         "Contextualizar em laboratório de eletrônica com 4 estações.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q02", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Calcular a soma dos primeiros cem dígitos decimais da representação periódica de fração de denominador 7.",
         "5/7 = 0,(714285); 100 = 16*6 + 4 => 16*27 + (7+1+4+2) = 446.",
         "Fração 5/7 e horizonte de cem casas decimais.",
         "Soma exata desses cem dígitos.",
         "Aplicar horizonte 100 com fração 5/7 de período 6.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q03", "1ª Fase", "multipla_escolha", "combinatoria", "facil",
         "Identificar lance inaugural vencedor em jogo de subtração alternada com conjunto de retiradas {1, 2, 3}.",
         "Múltiplos de 4 são perdedores; 31 = 4*7 + 3 => retirar 3 deixa 28.",
         "Pilha de 31 componentes e retiradas alternadas de 1, 2 ou 3 unidades vencendo quem zera a pilha.",
         "Quantidade inicial que garante vitória ao primeiro jogador.",
         "Ambientar em desafio lógico de bancada técnica com 31 resistores.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q04", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Descobrir período constante de fenômeno cíclico via divisores comuns dentro de janela limitada.",
         "Registros em 1966, 1996 e 2026 dão diferença 30; único divisor em (11,20) é 15 => próximo 2041.",
         "Três anos de ocorrência de sinal periódico e faixa conhecida para o período.",
         "Próximo ano em que o evento ocorrerá.",
         "Ambientar em monitoramento de boia oceanográfica com período 15 anos.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q05", "1ª Fase", "multipla_escolha", "logica", "facil",
         "Estabelecer bijeção única entre quatro técnicos e quatro oficinas por eliminação de pistas lógicas.",
         "Eliminação sequencial em matriz 4x4 fixa unicamente cada par técnico-oficina.",
         "Quatro estagiários, quatro oficinas distintas e quatro restrições diretas.",
         "Oficina ocupada pelo quarto estagiário.",
         "Ambientar em distribuição de oficinas técnicas (Usinagem, Eletrônica, Soldagem, Metrologia).", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q06", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Repartir reembolso financeiro proporcionalmente ao excedente cedido por cada colaborador em consumo igualitário.",
         "9 rolos / 3 = 3 cada; R$ 90 por 3 rolos = R$ 30/rolo; Bruno cedeu 4-3=1 rolo => R$ 30.",
         "Dois colegas levam 5 e 4 rolos de filamento 3D; terceiro paga R$ 90 pelo consumo igualitário.",
         "Valor justo devido ao colega que levou 4 rolos.",
         "Ambientar em impressão 3D pedindo a parcela menor (Bruno = R$ 30).", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q07", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Calcular área de triângulo cuja altura combina lado de quadrado e altura de triângulo equilátero adjacente.",
         "Base = 6, altura = 6 + 3*sqrt(3) => Área = 18 + 9*sqrt(3).",
         "Esquema técnico de quadrado ABCD de lado 6 cm e triângulo equilátero externo CDE.",
         "Área exata do triângulo ABE.",
         "Usar chapa técnica de lado 6 cm com diagrama `omif_tecnico` inédito.", True, "quadrado_triangulo_equilatero", "esquema_tecnico_formal"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q08", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Converter inteiro decimal para base quaternária e somar seus algarismos nessa representação.",
         "215 = 3*64 + 1*16 + 1*4 + 3 = (3113)_4 => soma = 8.",
         "Inteiro decimal 215 a ser codificado em registrador quaternário.",
         "Soma dos dígitos da escrita de 215 na base 4.",
         "Ambientar em codificação de registrador digital em base 4.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q09", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Minimizar geodésica entre vértices opostos na superfície de bloco reto comparando três planificações.",
         "min(sqrt((3+5)^2+15^2), sqrt((3+15)^2+5^2), sqrt((5+15)^2+3^2)) = sqrt(289) = 17 cm.",
         "Gabinete retangular 15 cm x 5 cm x 3 cm com dois vértices diametralmente opostos.",
         "Menor comprimento de fita condutora colada externamente entre os dois vértices.",
         "Escolher dimensões 15x5x3 produzindo mínimo inteiro exato 17 cm com diagrama técnico.", True, "geodesica_paralelepipedo", "esquema_tecnico_formal"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q10", "1ª Fase", "multipla_escolha", "algebra", "medio",
         "Resolver sistema simétrico de somas dois a dois para determinar o maior dos três valores.",
         "a+b=54, b+c=62, a+c=58 => a+b+c=87 => c = 87 - 54 = 33.",
         "Somas parciais dos tempos de experiência de três instrutores tomados dois a dois.",
         "Tempo de experiência do instrutor mais antigo.",
         "Ambientar em cadastro de anos de experiência de instrutores técnicos.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q11", "1ª Fase", "multipla_escolha", "combinatoria", "medio",
         "Contar janelas contíguas de comprimento 4 disponíveis em matriz retangular de posições.",
         "6 bancadas de 7 slots => (7 - 4 + 1) = 4 janelas por fila => 6 * 4 = 24.",
         "Laboratório com 6 fileiras idênticas de 7 estações de trabalho numeradas.",
         "Total de escolhas de 4 estações adjacentes na mesma fileira.",
         "Ambientar na alocação de equipe de quatro técnicos em estações vizinhas.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q12", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Aplicar área/semiperímetro e homotetia para achar o raio de circunferência empilhada em triângulo isósceles.",
         "h=8, R=Area/p=48/16=3; razão de semelhança (8-6)/8 = 1/4 => r = 3/4 = 0,75 cm.",
         "Triângulo isósceles de base 12 cm e laterais 10 cm com duas circunferências tangentes empilhadas.",
         "Raio exato da circunferência superior menor.",
         "Contextualizar em gabarito mecânico triangular com diagrama `omif_tecnico`.", True, "circulos_empilhados_triangulo", "esquema_tecnico_formal"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q13", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Completar quadrados na forma geral de circunferência cartesiana para obter ordenada máxima.",
         "(x-3)^2 + (y+4)^2 = 36 => centro (3,-4), raio 6 => y_max = -4 + 6 = 2.",
         "Equação geral x^2 + y^2 - 6x + 8y - 11 = 0 descrevendo trajetória de braço robótico.",
         "Maior valor possível da coordenada y atingido pelo braço.",
         "Ambientar em trajetória circular de manipulador CNC.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q15", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Resolver equação diofantina linear sujeita a cota total de eventos e restrição de positividade.",
         "7a - 3r = 85, a+r <= 19 => única solução a=13, r=2, descartes d=5.",
         "Lote de 20 peças com pontuação +7 (aprovada), -3 (retrabalho), 0 (descarte) e saldo final 85.",
         "Número exato de peças descartadas.",
         "Ambientar em controle estatístico de lote usinado com solução diofantina única.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q16", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Determinar diferença angular exata entre dois ângulos agudos a partir de suas tangentes racionais.",
         "tan(a-b) = (3 - 1/2)/(1 + 3/2) = 1 => a - b = 45 graus.",
         "Duas rampas técnicas com inclinações tan(alpha)=3 e tan(beta)=1/2.",
         "Medida exata em graus da diferença alpha - beta.",
         "Ambientar em calibração angular de duas calhas inclinadas em oficina.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q17", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "dificil",
         "Calcular probabilidade de vitória em rodadas infinitas alternadas com chances assimétricas via série geométrica.",
         "P = p / (1 - (1-p)(1-q)) com p=1/6 e q=1/3 => (1/6)/(4/9) = 3/8.",
         "Dois dispositivos acionados alternadamente com chances 1/6 e 1/3 de concluir o disparo em cada ciclo.",
         "Probabilidade de o primeiro dispositivo concluir o disparo antes do segundo.",
         "Ambientar em teste alternado de dois ignitores eletrônicos independentes.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q18", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Combinar soma das raízes via Girard com contagem sobre produto cartesiano de coeficientes que mantêm discriminante positivo.",
         "Delta >= 16 - 12 = 4 > 0 sempre; soma por par = b; 3 escolhas de c => 3*(4+5+6) = 45.",
         "Família x^2 - bx + c = 0 com b em {4,5,6} e c em {1,2,3}.",
         "Soma agregada de todas as raízes reais das 9 equações geradas.",
         "Garantir discriminante estritamente positivo em todos os 9 casos para evitar ambiguidade.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q19", "1ª Fase", "multipla_escolha", "combinatoria", "dificil",
         "Contar triplas não ordenadas cuja soma seja divisível por 4 particionando o conjunto em classes residuais.",
         "Em {1..12}, 3 elementos por resto mod 4 => C(3,3) + 3^3 + 3*3*C(3,2) = 1 + 27 + 27 = 55.",
         "Conjunto {1, 2, ..., 12} de canais numerados selecionando grupos de 3 canais.",
         "Total de subconjuntos de 3 elementos com soma múltipla de 4.",
         "Usar {1..12} com contagem exata 55 verificada por força bruta em Python.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q20", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Empregar fatoração (a+1)(b+1) = S+1 para identificar dupla única cujo produto equivale ao total remanescente.",
         "S=55 => (a+1)(b+1)=56 em [2..11] => único par 7*8 => a=6, b=7 => a+b=13.",
         "Coleção {1, ..., 10} excluindo dupla cujo produto coincide com o somatório restante.",
         "Adição dos dois termos excluídos.",
         "Usar N=10 com fatoração única 56 = 7*8.", False, "", "texto_puro"),
        ("omif:2026:1ª Fase:Ensino Médio Técnico:Q21", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Aplicar invariância da soma de áreas de triângulos alternados formados por ponto interno em hexágono regular.",
         "Area(PAB)+Area(PCD)+Area(PEF) = Area_total / 2 = 36 => Area(PEF) = 36 - 10 - 11 = 15.",
         "Hexágono regular de área 72 cm^2 com ponto interno P e duas áreas conhecidas (10 e 11).",
         "Área exata do terceiro triângulo alternado PEF.",
         "Criar diagrama `omif_tecnico` de chapa hexagonal regular de área 72 cm^2.", True, "hexagono_ponto_interno", "esquema_tecnico_formal"),
        ("omif:2026:2ª Fase:Ensino Médio Técnico:Q01", "2ª Fase", "dissertativa", "algebra", "medio",
         "Investigar periodicidade de mapa fracionário iterado e calcular termo de índice elevado por aritmética modular.",
         "f(x)=1/(1-x) satisfaz f^3(x)=x; a_1=3, a_2=-1/2, a_3=2/3, a_4=3; 2026 ≡ 1 (mod 3) => a_2026 = 3.",
         "Regra recursiva racional em registrador digital iniciando em x_1 = 3.",
         "Cálculo explícito dos primeiros termos, demonstração do período 3 e valor de x_2026.",
         "Estruturar em dois itens dissertativos (a) e (b) com prova algébrica completa.", False, "", "texto_puro"),
        ("omif:2026:2ª Fase:Ensino Médio Técnico:Q02", "2ª Fase", "dissertativa", "probabilidade-estatistica", "medio",
         "Aplicar o Teorema da Probabilidade Total em experimento em duas etapas com composição dinâmica da urna.",
         "P(C) = (3/5)*(4/7) + (2/5)*(2/6) = 12/35 + 2/15 = 50/105 = 10/21.",
         "Bancada com 2 sensores calibrados e 3 descalibrados alterada conforme resultado de teste preliminar.",
         "(a) probabilidades condicionais em cada ramo; (b) probabilidade global irredutível.",
         "Ambientar em controle de qualidade de sensores industriais.", False, "", "texto_puro"),
        ("omif:2026:2ª Fase:Ensino Médio Técnico:Q03", "2ª Fase", "dissertativa", "teoria-dos-numeros", "dificil",
         "Provar identidade aditiva do complemento a 9 dígito a dígito e resolver equação linear sobre inteiros de 4 dígitos.",
         "N + C(N) = 9999; C(N) = 2N => 3N = 9999 => N = 3333.",
         "Operador digital que troca cada dígito d por 9 - d em código de 4 algarismos.",
         "(a) cálculo em exemplo e justificativa de divisibilidade por 9; (b) determinação do único código com C(N)=2N.",
         "Ambientar em dígito de verificação por complemento a 9 em protocolo industrial.", False, "", "texto_puro"),
        ("omif:2026:2ª Fase:Ensino Médio Técnico:Q05", "2ª Fase", "dissertativa", "algebra", "dificil",
         "Deduzir termo geral via diferença telescópica S_n - S_{n-1} de soma parcial cúbica e resolver inequação quadrática.",
         "S_n = n^3 + 2n => a_n = 3n^2 - 3n + 3; a_n > 300 => n(n-1) > 99 => n_min = 11.",
         "Expressão fechada da soma acumulada de pulsos S_n = n^3 + 2n.",
         "(a) fórmula geral de a_n e prova de divisibilidade por 3; (b) menor n com a_n > 300.",
         "Ambientar em contador cumulativo de pulsos de máquina CNC.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q01", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Aplicar proporcionalidade direta para converter massa reciclada em crédito financeiro.",
         "(17,5 / 2,5) * 4 = 7 * 4 = 28 reais.",
         "Tabela de crédito de R$ 4,00 a cada 2,5 kg de sucata de alumínio e entrega de 17,5 kg.",
         "Crédito total recebido em reais.",
         "Ambientar em cooperativa de reciclagem de chapas de alumínio.", False, "", "texto_puro"),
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


# ---------- 25 Questões Autorais OMIF (21 objetivas = 4A,4B,5C,4D,4E + 4 dissertativas) ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # OMIF1-01 (A)
        StagedCandidate(
            candidateId="OMIF1-01", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="balanceamento de placas eletrônicas entre bancadas",
            question=AuthorQuestionPayload(
                title="Transferência mínima para equilibrar placas em quatro bancadas",
                statement=(
                    "Em um laboratório de eletrônica, quatro bancadas de montagem possuem estoques desiguais de "
                    "placas de circuito: a bancada $1$ tem $22$ placas, a bancada $2$ tem $15$ placas, a bancada $3$ "
                    "tem $11$ placas e a bancada $4$ tem $8$ placas.\n\n"
                    "O técnico responsável deseja redistribuir as placas de modo que todas as quatro bancadas fiquem "
                    "com exatamente a mesma quantidade. Quantas placas, no mínimo, precisam ser movidas de uma "
                    "bancada para outra?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$9$"),
                    QuestionOption(label="B", text="$10$"),
                    QuestionOption(label="C", text="$11$"),
                    QuestionOption(label="D", text="$12$"),
                    QuestionOption(label="E", text="$14$"),
                ],
                correctOption="A",
                hint="Calcule primeiro a quantidade média que cada bancada terá ao final e some apenas o excesso das bancadas que estão acima dessa média.",
                authorSolution=(
                    "O total de placas é $22 + 15 + 11 + 8 = 56$, logo cada bancada deve ficar com "
                    "$\\dfrac{56}{4} = 14$ placas.\n\n"
                    "As bancadas com excesso acima de $14$ são:\n\n"
                    "- Bancada 1: $22 - 14 = 8$ placas excedentes.\n"
                    "- Bancada 2: $15 - 14 = 1$ placa excedente.\n\n"
                    "Essas $8 + 1 = 9$ placas suprem exatamente o déficit das bancadas 3 ($3$) e 4 ($6$). "
                    "Logo, o mínimo de placas movidas é $9$ (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="b = [22, 15, 11, 8]\nm = sum(b) // len(b)\nmov = sum(x - m for x in b if x > m)\nRESULT = str(mov)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (mov == 9)\n",
            proofExpectedAnswer="9",
        ),
        # OMIF1-02 (B)
        StagedCandidate(
            candidateId="OMIF1-02", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="análise de dízima periódica em arredondamento numérico",
            question=AuthorQuestionPayload(
                title="Soma dos cem primeiros dígitos decimais da fração 5/7",
                statement=(
                    "Ao testar a precisão de um conversor decimal, um programador expandiu a fração $\\dfrac{5}{7}$ "
                    "em sua representação decimal infinita.\n\n"
                    "Qual é a soma dos $100$ primeiros algarismos escritos imediatamente após a vírgula nessa expansão?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$432$"),
                    QuestionOption(label="B", text="$446$"),
                    QuestionOption(label="C", text="$450$"),
                    QuestionOption(label="D", text="$454$"),
                    QuestionOption(label="E", text="$460$"),
                ],
                correctOption="B",
                hint="Calcule a dízima periódica de $\\dfrac{5}{7}$ até fechar o bloco repetitivo de $6$ algarismos e divida $100$ por $6$.",
                authorSolution=(
                    "Efetuando a divisão de $5$ por $7$, obtemos a dízima periódica simples de período $6$:\n\n"
                    "$$\\frac{5}{7} = 0{,}\\overline{714285}.$$\n\n"
                    "A soma dos $6$ dígitos de um período completo vale $7 + 1 + 4 + 2 + 8 + 5 = 27$. "
                    "Como $100 = 16 \\cdot 6 + 4$, temos $16$ blocos completos mais os $4$ primeiros dígitos ($7, 1, 4, 2$):\n\n"
                    "$$S = 16 \\cdot 27 + (7 + 1 + 4 + 2) = 432 + 14 = 446.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="r, digits = 5, []\nfor _ in range(100):\n    r *= 10\n    digits.append(r // 7)\n    r %= 7\ns = sum(digits)\nRESULT = str(s)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (s == 446)\n",
            proofExpectedAnswer="446",
        ),
        # OMIF1-03 (C)
        StagedCandidate(
            candidateId="OMIF1-03", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="jogo de estratégia discreta com pilha de resistores",
            question=AuthorQuestionPayload(
                title="Jogada inaugural vencedora na pilha de 31 resistores",
                statement=(
                    "Dois aprendizes de eletrônica disputam uma partida sobre um tabuleiro onde há inicialmente "
                    "$31$ resistores empilhados. Em turnos alternados, cada competidor retira $1$, $2$ ou $3$ "
                    "componentes do monte, vencendo quem apanhar a última peça.\n\n"
                    "Quantos resistores o competidor que inicia a partida deve remover no primeiro turno para "
                    "assegurar a vitória diante de qualquer reação do oponente?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$1$"),
                    QuestionOption(label="B", text="$2$"),
                    QuestionOption(label="C", text="$3$"),
                    QuestionOption(label="D", text="$4$"),
                    QuestionOption(label="E", text="Nenhum, pois o segundo jogador sempre vence"),
                ],
                correctOption="C",
                hint="Sempre que um jogador recebe um múltiplo de $4$ na pilha, qualquer jogada $k \\in \\{1,2,3\\}$ permite ao oponente responder com $4 - k$.",
                authorSolution=(
                    "As posições perdedoras (em que quem joga perde contra defesa perfeita) são exatamente os "
                    "múltiplos de $4$: $0, 4, 8, \\dots, 28$. Se o primeiro jogador deixar um múltiplo de $4$, "
                    "para cada retirada $k \\in \\{1, 2, 3\\}$ do rival ele responde retirando $4 - k$, mantendo "
                    "o múltiplo de $4$ até zerar a pilha.\n\n"
                    "Como $31 = 4 \\cdot 7 + 3$, o primeiro jogador deve retirar exatamente $3$ resistores "
                    "(deixando $28$). Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="win = [False]*32\nfor n in range(1, 32):\n    win[n] = any(not win[n - k] for k in (1, 2, 3) if n >= k)\nmoves = [k for k in (1, 2, 3) if not win[31 - k]]\nRESULT = str(moves[0])\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (moves == [3])\n",
            proofExpectedAnswer="3",
        ),
        # OMIF1-04 (D)
        StagedCandidate(
            candidateId="OMIF1-04", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="ciclo regular de calibração de boia oceanográfica",
            question=AuthorQuestionPayload(
                title="Próxima recalibração de uma boia de monitoramento oceânico",
                statement=(
                    "Uma boia oceanográfica autônoma passa por recalibração completa em um intervalo constante "
                    "de $p$ anos inteiros, sabendo-se que $11 \\lt p \\lt 20$. Os registros históricos confirmam que "
                    "ocorreram recalibrações nos anos de $1966$, $1996$ e $2026$ (podendo ter havido outras "
                    "intermediárias).\n\n"
                    "Em que ano acontecerá a próxima recalibração imediatamente após $2026$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2036$"),
                    QuestionOption(label="B", text="$2038$"),
                    QuestionOption(label="C", text="$2040$"),
                    QuestionOption(label="D", text="$2041$"),
                    QuestionOption(label="E", text="$2046$"),
                ],
                correctOption="D",
                hint="O período $p$ precisa dividir a diferença entre dois anos registrados ($1996 - 1966 = 30$) e estar estritamente entre $11$ e $20$.",
                authorSolution=(
                    "Como as recalibrações ocorrem a cada $p$ anos, o intervalo $1996 - 1966 = 30$ (assim como "
                    "$2026 - 1996 = 30$) é múltiplo de $p$. Os divisores positivos de $30$ são "
                    "$1, 2, 3, 5, 6, 10, 15$ e $30$.\n\n"
                    "O único divisor no intervalo $11 \\lt p \\lt 20$ é $p = 15$. Portanto, a próxima recalibração "
                    "ocorrerá em $2026 + 15 = 2041$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ps = [d for d in range(12, 20) if 30 % d == 0]\nassert ps == [15]\nans = 2026 + ps[0]\nRESULT = str(ans)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (ans == 2041)\n",
            proofExpectedAnswer="2041",
        ),
        # OMIF1-05 (E)
        StagedCandidate(
            candidateId="OMIF1-05", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="alocação de estagiários em oficinas industriais",
            question=AuthorQuestionPayload(
                title="Alocação dedutiva de quatro estagiários em oficinas técnicas",
                statement=(
                    "Quatro estagiários — Ana, Bruno, Carla e Diego — foram alocados em quatro oficinas "
                    "distintas: Usinagem, Eletrônica, Soldagem e Metrologia (um estagiário em cada oficina). "
                    "Sabe-se que:\n\n"
                    "- Ana não está em Usinagem nem em Metrologia;\n"
                    "- Bruno foi designado para Soldagem;\n"
                    "- Carla atua exclusivamente na oficina de Usinagem.\n\n"
                    "Qual oficina recebeu o estagiário Diego?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Usinagem"),
                    QuestionOption(label="B", text="Eletrônica"),
                    QuestionOption(label="C", text="Soldagem"),
                    QuestionOption(label="D", text="Usinagem ou Eletrônica"),
                    QuestionOption(label="E", text="Metrologia"),
                ],
                correctOption="E",
                hint="Fixe primeiro Bruno (Soldagem) e Carla (Usinagem), depois veja qual das duas oficinas restantes sobra para Ana.",
                authorSolution=(
                    "Bruno ocupa Soldagem e Carla ocupa Usinagem. Restam Eletrônica e Metrologia para Ana e Diego.\n\n"
                    "Como Ana não está em Metrologia, Ana obrigatoriamente fica em Eletrônica. "
                    "Por eliminação, Diego foi alocado em Metrologia (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import itertools\nofs = ['Usinagem', 'Eletronica', 'Soldagem', 'Metrologia']\nsols = [p for p in itertools.permutations(ofs) if p[0] not in ('Usinagem','Metrologia') and p[1] == 'Soldagem' and p[2] == 'Usinagem']\nassert len(sols) == 1\nRESULT = sols[0][3]\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (sols[0][3] == 'Metrologia')\n",
            proofExpectedAnswer="Metrologia",
        ),
        # OMIF1-06 (A)
        StagedCandidate(
            candidateId="OMIF1-06", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q06", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="compartilhamento de filamento em laboratório de impressão 3D",
            question=AuthorQuestionPayload(
                title="Divisão justa do reembolso de filamentos de impressão 3D",
                statement=(
                    "Para imprimir protótipos em um laboratório técnico, Alice trouxe $5$ rolos idênticos de "
                    "filamento PLA e Bruno trouxe $4$ rolos do mesmo material. Caio chegou sem rolos, mas os "
                    "três consumiram os $9$ rolos em partes rigorosamente iguais.\n\n"
                    "Para compensar sua parte, Caio entregou R$ 90,00 a serem divididos entre Alice e Bruno "
                    "proporcionalmente aos rolos que cada um cedeu a ele. Quanto Bruno deve receber?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 30,00"),
                    QuestionOption(label="B", text="R$ 40,00"),
                    QuestionOption(label="C", text="R$ 45,00"),
                    QuestionOption(label="D", text="R$ 50,00"),
                    QuestionOption(label="E", text="R$ 60,00"),
                ],
                correctOption="A",
                hint="Cada um consumiu $3$ rolos. Verifique quantos rolos excedentes (acima de $3$) Alice e Bruno cederam efetivamente a Caio.",
                authorSolution=(
                    "Os $9$ rolos foram divididos igualmente em $3$ rolos por pessoa. Como Caio pagou R$ 90,00 "
                    "pelos $3$ rolos que consumiu, cada rolo vale R$ 30,00.\n\n"
                    "- Alice trouxe $5$ e consumiu $3$: cedeu $2$ rolos a Caio ($2 \\cdot 30 = 60$ reais).\n"
                    "- Bruno trouxe $4$ e consumiu $3$: cedeu $1$ rolo a Caio ($1 \\cdot 30 = 30$ reais).\n\n"
                    "Portanto, Bruno deve receber R$ 30,00 (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="preco = 90 // 3\nbruno = (4 - 3) * preco\nRESULT = str(bruno)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (bruno == 30)\n",
            proofExpectedAnswer="30",
        ),
        # OMIF1-07 (B) — SVG técnico
        StagedCandidate(
            candidateId="OMIF1-07", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q07", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="corte de chapa metálica composta em oficina de mecânica",
            question=AuthorQuestionPayload(
                title="Área do recorte triangular ABE em chapa composta",
                statement=(
                    "Uma chapa técnica de alumínio possui uma base quadrangular $ABCD$, com arestas de $6\\text{ cm}$, "
                    "acoplada externamente a uma aba triangular equilátera $CDE$ apoiada sobre o segmento $CD$, "
                    "conforme o desenho técnico a seguir.\n\n"
                    "Quanto mede a superfície do setor triangular destacado $ABE$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$(18 + 6\\sqrt{3})\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$(18 + 9\\sqrt{3})\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$(24 + 9\\sqrt{3})\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$(36 + 9\\sqrt{3})\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$(36 + 18\\sqrt{3})\\text{ cm}^2$"),
                ],
                correctOption="B",
                hint="A base do triângulo $ABE$ é o lado $AB = 6\\text{ cm}$, e a altura relativa a $AB$ é a soma do lado do quadrado com a altura do triângulo equilátero $CDE$.",
                authorSolution=(
                    "A altura do triângulo equilátero $CDE$ de lado $6\\text{ cm}$ vale:\n\n"
                    "$$h_{CDE} = \\frac{6\\sqrt{3}}{2} = 3\\sqrt{3}\\text{ cm}.$$\n\n"
                    "Logo, a distância perpendicular do vértice $E$ até o lado $AB$ é $H = 6 + 3\\sqrt{3}\\text{ cm}$. "
                    "A área do triângulo $ABE$ é:\n\n"
                    "$$A_{ABE} = \\frac{AB \\cdot H}{2} = \\frac{6(6 + 3\\sqrt{3})}{2} = 3(6 + 3\\sqrt{3}) = (18 + 9\\sqrt{3})\\text{ cm}^2.$$\n\n"
                    "Alternativa correta: B."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/chapa-quadrado-equilatero.svg",
                    alt="Esquema técnico de quadrado ABCD de lado 6 cm com triângulo equilátero externo CDE sobre CD e triângulo ABE em destaque.",
                    caption="Figura — Chapa composta ABCD + CDE e região triangular ABE.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import sqrt, simplify\narea = simplify(6 * (6 + 6*sqrt(3)/2) / 2)\nassert area == 18 + 9*sqrt(3)\nRESULT = str(area)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (area == 18 + 9*sqrt(3))\n",
            proofExpectedAnswer="9*sqrt(3) + 18", visualQaStatus="pending",
        ),
        # OMIF1-08 (C)
        StagedCandidate(
            candidateId="OMIF1-08", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q08", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="codificação em registrador digital de base quaternária",
            question=AuthorQuestionPayload(
                title="Total dos dígitos quaternários ao codificar 215 no registrador",
                statement=(
                    "Um circuito experimental grava valores inteiros positivos empregando escrita posicional "
                    "quaternária (base $4$, usando somente os símbolos $0, 1, 2$ e $3$). Ao armazenar o valor "
                    "decimal $215$ nesse registrador, gera-se sua codificação única na base $4$.\n\n"
                    "Somando todos os dígitos exibidos pelo registrador quaternário para o valor $215$, qual "
                    "resultado se obtém?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$6$"),
                    QuestionOption(label="B", text="$7$"),
                    QuestionOption(label="C", text="$8$"),
                    QuestionOption(label="D", text="$9$"),
                    QuestionOption(label="E", text="$10$"),
                ],
                correctOption="C",
                hint="Faça divisões sucessivas de $215$ por $4$ anotando os restos, ou decomponha em potências de $4$ ($64, 16, 4, 1$).",
                authorSolution=(
                    "Decompondo $215$ em potências de $4$ ($4^3 = 64, 4^2 = 16, 4^1 = 4, 4^0 = 1$):\n\n"
                    "$$215 = 3 \\cdot 64 + 23 = 3 \\cdot 64 + 1 \\cdot 16 + 1 \\cdot 4 + 3 \\cdot 1.$$\n\n"
                    "Logo, $215_{10} = 3113_4$. A soma de seus dígitos na base $4$ é:\n\n"
                    "$$3 + 1 + 1 + 3 = 8.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="n, digs = 215, []\nwhile n > 0:\n    digs.append(n % 4)\n    n //= 4\ns = sum(digs)\nRESULT = str(s)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (s == 8 and digs[::-1] == [3,1,1,3])\n",
            proofExpectedAnswer="8",
        ),
        # OMIF1-09 (D) — SVG técnico
        StagedCandidate(
            candidateId="OMIF1-09", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q09", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="roteamento de fita condutora em gabinete metálico",
            question=AuthorQuestionPayload(
                title="Comprimento mínimo de fita condutora sobre um gabinete reto",
                statement=(
                    "Uma fita condutora flexível precisa ser colada pelas paredes externas de um gabinete "
                    "retangular de dimensões $15\\text{ cm}$ de largura, $5\\text{ cm}$ de profundidade e $3\\text{ cm}$ "
                    "de altura, conectando o canto frontal inferior esquerdo $P$ ao canto diametralmente oposto "
                    "posterior superior direito $Q$, segundo o diagrama técnico a seguir.\n\n"
                    "Determine a extensão mínima necessária dessa fita condutora."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$14\\text{ cm}$"),
                    QuestionOption(label="B", text="$15\\text{ cm}$"),
                    QuestionOption(label="C", text="$16\\text{ cm}$"),
                    QuestionOption(label="D", text="$17\\text{ cm}$"),
                    QuestionOption(label="E", text="$19\\text{ cm}$"),
                ],
                correctOption="D",
                hint="Planifique duas faces adjacentes em um único retângulo: o menor caminho ocorre quando somamos as duas menores dimensões ($3 + 5$) contra a maior dimensão ($15$).",
                authorSolution=(
                    "Existem três maneiras de planificar pares de faces adjacentes conectando $P$ a $Q$, gerando "
                    "distâncias euclidianas:\n\n"
                    "- Planificação 1: $\\sqrt{(3 + 5)^2 + 15^2} = \\sqrt{8^2 + 15^2} = \\sqrt{64 + 225} = \\sqrt{289} = 17\\text{ cm}$.\n"
                    "- Planificação 2: $\\sqrt{(3 + 15)^2 + 5^2} = \\sqrt{324 + 25} = \\sqrt{349}\\text{ cm}$.\n"
                    "- Planificação 3: $\\sqrt{(5 + 15)^2 + 3^2} = \\sqrt{400 + 9} = \\sqrt{409}\\text{ cm}$.\n\n"
                    "O menor trajeto mede exatamente $17\\text{ cm}$ (alternativa D)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/menor-caminho-gabinete.svg",
                    alt="Esquema técnico de gabinete paralelepípedo 15 por 5 por 3 cm com caminho mínimo destacado ligando os vértices opostos P e Q pelas faces externas.",
                    caption="Figura — Gabinete 15 cm × 5 cm × 3 cm e trajeto mínimo de P a Q.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ndists = [math.hypot(3+5, 15), math.hypot(3+15, 5), math.hypot(5+15, 3)]\nm = min(dists)\nassert m == 17.0\nRESULT = '17'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (m == 17.0)\n",
            proofExpectedAnswer="17", visualQaStatus="pending",
        ),
        # OMIF1-10 (E)
        StagedCandidate(
            candidateId="OMIF1-10", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q10", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="cadastro de experiência de três instrutores de oficina",
            question=AuthorQuestionPayload(
                title="Tempo de experiência do instrutor mais antigo no sistema linear",
                statement=(
                    "Os tempos de experiência profissional (em anos) de três instrutores técnicos — Artur, "
                    "Beto e Caetano — satisfazem as seguintes somas tomadas dois a dois:\n\n"
                    "- Artur e Beto somam $54$ anos;\n"
                    "- Beto e Caetano somam $62$ anos;\n"
                    "- Artur e Caetano somam $58$ anos.\n\n"
                    "Quantos anos de experiência possui o instrutor mais antigo dos três?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$25$"),
                    QuestionOption(label="B", text="$27$"),
                    QuestionOption(label="C", text="$29$"),
                    QuestionOption(label="D", text="$31$"),
                    QuestionOption(label="E", text="$33$"),
                ],
                correctOption="E",
                hint="Some as três equações para obter o dobro da soma total ($2(a + b + c)$), divida por $2$ e subtraia $a + b = 54$.",
                authorSolution=(
                    "Somando as três relações $(a + b) + (b + c) + (a + c) = 54 + 62 + 58 = 174$:\n\n"
                    "$$2(a + b + c) = 174 \\implies a + b + c = 87.$$\n\n"
                    "Encontrando cada valor individual:\n\n"
                    "- $c = 87 - 54 = 33$ anos;\n"
                    "- $a = 87 - 62 = 25$ anos;\n"
                    "- $b = 87 - 58 = 29$ anos.\n\n"
                    "O instrutor mais antigo possui $33$ anos de experiência (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, Eq, solve\na,b,c = symbols('a b c')\ns = solve([Eq(a+b,54), Eq(b+c,62), Eq(a+c,58)], (a,b,c))\nmx = max(s.values())\nRESULT = str(mx)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (mx == 33)\n",
            proofExpectedAnswer="33",
        ),
        # OMIF1-11 (A)
        StagedCandidate(
            candidateId="OMIF1-11", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q11", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="alocação de equipe em laboratório de informática",
            question=AuthorQuestionPayload(
                title="Escolhas de quatro estações adjacentes no laboratório",
                statement=(
                    "Um laboratório de informática possui $6$ fileiras paralelas, e cada fileira conta com "
                    "$7$ estações de trabalho alinhadas da esquerda para a direita. Uma equipe de quatro "
                    "programadores precisa reservar um bloco de $4$ estações imediatamente vizinhas na mesma fileira.\n\n"
                    "Quantos blocos distintos de $4$ estações adjacentes podem ser escolhidos nesse laboratório?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$24$"),
                    QuestionOption(label="B", text="$28$"),
                    QuestionOption(label="C", text="$30$"),
                    QuestionOption(label="D", text="$36$"),
                    QuestionOption(label="E", text="$42$"),
                ],
                correctOption="A",
                hint="Em uma fileira de $7$ posições ($1, 2, 3, 4, 5, 6, 7$), conte quantos blocos consecutivos de tamanho $4$ existem e multiplique por $6$ fileiras.",
                authorSolution=(
                    "Em cada fileira de $7$ estações, os blocos possíveis de $4$ posições consecutivas são "
                    "$(1,2,3,4)$, $(2,3,4,5)$, $(3,4,5,6)$ e $(4,5,6,7)$, isto é, $7 - 4 + 1 = 4$ escolhas.\n\n"
                    "Como existem $6$ fileiras idênticas:\n\n"
                    "$$6 \\cdot 4 = 24\\text{ blocos distintos}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ans = 6 * (7 - 4 + 1)\nRESULT = str(ans)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (ans == 24)\n",
            proofExpectedAnswer="24",
        ),
        # OMIF1-12 (B) — SVG técnico
        StagedCandidate(
            candidateId="OMIF1-12", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q12", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="encaixe de roletes circulares em gabarito triangular",
            question=AuthorQuestionPayload(
                title="Raio do rolete circular menor empilhado no molde isósceles",
                statement=(
                    "Em um molde metálico com perfil de triângulo isósceles (base horizontal de $12\\text{ cm}$ "
                    "e arestas inclinadas de $10\\text{ cm}$ cada), ajusta-se o maior rolete cilíndrico de seção "
                    "circular (raio $R$) encostando nos três lados do molde. Sobre esse rolete, acomoda-se um "
                    "segundo rolete menor (raio $r$) encostado tanto no rolete inferior quanto nas duas paredes "
                    "inclinadas do molde, conforme o diagrama técnico.\n\n"
                    "Quanto mede exatamente o raio $r$ do rolete superior?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$0{,}50\\text{ cm}$"),
                    QuestionOption(label="B", text="$0{,}75\\text{ cm}$"),
                    QuestionOption(label="C", text="$1{,}00\\text{ cm}$"),
                    QuestionOption(label="D", text="$1{,}25\\text{ cm}$"),
                    QuestionOption(label="E", text="$1{,}50\\text{ cm}$"),
                ],
                correctOption="B",
                hint="Calcule a altura ($8\\text{ cm}$) e o inraio $R = \\dfrac{A}{p}$ do triângulo maior; depois use semelhança entre o triângulo completo e o pequeno triângulo acima da tangente horizontal.",
                authorSolution=(
                    "A altura do triângulo isósceles relativa à base $12\\text{ cm}$ é obtida por Pitágoras:\n\n"
                    "$$h = \\sqrt{10^2 - 6^2} = \\sqrt{64} = 8\\text{ cm}.$$\n\n"
                    "A área vale $A = \\dfrac{12 \\cdot 8}{2} = 48\\text{ cm}^2$ e o semiperímetro vale "
                    "$p = \\dfrac{12 + 10 + 10}{2} = 16\\text{ cm}$. Logo, o raio $R$ da circunferência inscrita é:\n\n"
                    "$$R = \\frac{A}{p} = \\frac{48}{16} = 3\\text{ cm}.$$\n\n"
                    "A reta tangente comum entre as duas circunferências é paralela à base e situa-se a "
                    "$2R = 6\\text{ cm}$ da base, recortando no topo um triângulo semelhante de altura "
                    "$h' = 8 - 6 = 2\\text{ cm}$. Pela razão de semelhança $\\dfrac{h'}{h} = \\dfrac{2}{8} = \\dfrac{1}{4}$:\n\n"
                    "$$r = \\frac{1}{4} R = \\frac{3}{4} = 0{,}75\\text{ cm}.$$\n\n"
                    "Alternativa correta: B."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/circulos-tangentes-isosceles.svg",
                    alt="Esquema técnico de triângulo isósceles de base 12 cm e lados 10 cm com circunferência inscrita de raio R e circunferência menor de raio r acima dela.",
                    caption="Figura — Circunferências tangentes no gabarito isósceles.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nh = 8\nA = Fraction(12 * h, 2)\np = Fraction(12 + 10 + 10, 2)\nR = A / p\nr = R * Fraction(h - 2*R, h)\nRESULT = f'{float(r):.2f}'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (r == Fraction(3, 4))\n",
            proofExpectedAnswer="0.75", visualQaStatus="pending",
        ),
        # OMIF1-13 (C)
        StagedCandidate(
            candidateId="OMIF1-13", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q13", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="trajetória circular de ferramenta CNC em plano cartesiano",
            question=AuthorQuestionPayload(
                title="Ordenada máxima na trajetória circular de um braço CNC",
                statement=(
                    "A ponta de uma fresa CNC percorre uma trajetória circular no plano cartesiano descrita "
                    "pela equação:\n\n"
                    "$$x^2 + y^2 - 6x + 8y - 11 = 0.$$\n\n"
                    "Qual é o maior valor atingido pela coordenada $y$ ao longo dessa trajetória?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$-2$"),
                    QuestionOption(label="B", text="$0$"),
                    QuestionOption(label="C", text="$2$"),
                    QuestionOption(label="D", text="$4$"),
                    QuestionOption(label="E", text="$6$"),
                ],
                correctOption="C",
                hint="Complete os quadrados em $x$ e em $y$ para descobrir o centro $(x_0, y_0)$ e o raio $R$; a ordenada máxima é $y_0 + R$.",
                authorSolution=(
                    "Completando os quadrados na equação geral:\n\n"
                    "$$(x^2 - 6x + 9) + (y^2 + 8y + 16) = 11 + 9 + 16$$\n\n"
                    "$$(x - 3)^2 + (y + 4)^2 = 36 = 6^2.$$\n\n"
                    "A circunferência tem centro $(3, -4)$ e raio $R = 6$. Portanto, a maior ordenada atingida é:\n\n"
                    "$$y_{\\max} = -4 + 6 = 2.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\n# (x-3)^2 + (y+4)^2 = 11 + 9 + 16 = 36\ny0, R = -4, math.isqrt(36)\nymax = y0 + R\nRESULT = str(ymax)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (ymax == 2)\n",
            proofExpectedAnswer="2",
        ),
        # OMIF1-14 (D)
        StagedCandidate(
            candidateId="OMIF1-14", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q15", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="controle de qualidade em linha de usinagem industrial",
            question=AuthorQuestionPayload(
                title="Peças descartadas no balanço de pontuação de uma linha CNC",
                statement=(
                    "Em uma linha automatizada de controle de qualidade, cada lote tem exatamente $20$ peças "
                    "inspecionadas. Cada peça aprovada gera $+7$ pontos, cada peça enviada para retrabalho "
                    "desconta $3$ pontos ($-3$) e cada peça descartada soma $0$ ponto.\n\n"
                    "Um lote encerrou com pontuação final exatamente igual a $85$ pontos e teve ao menos $1$ "
                    "peça descartada. Quantas peças foram descartadas nesse lote?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2$"),
                    QuestionOption(label="B", text="$3$"),
                    QuestionOption(label="C", text="$4$"),
                    QuestionOption(label="D", text="$5$"),
                    QuestionOption(label="E", text="$6$"),
                ],
                correctOption="D",
                hint="Escreva $7a - 3r = 85$ com $a + r \\le 19$ e analise os restos módulo $3$ para achar os valores inteiros possíveis de $a$.",
                authorSolution=(
                    "Sejam $a, r, d$ as quantidades de peças aprovadas, em retrabalho e descartadas, com "
                    "$a + r + d = 20$, $d \\ge 1$ e $7a - 3r = 85$.\n\n"
                    "Como $7a = 85 + 3r \\ge 85$, temos $a \\ge 13$. Analisando módulo $3$, "
                    "$7a \\equiv a \\equiv 85 \\equiv 1 \\pmod{3}$, logo $a \\in \\{13, 16, 19\\}$:\n\n"
                    "- Se $a = 13$: $3r = 91 - 85 = 6 \\implies r = 2$, dando $d = 20 - 13 - 2 = 5$ (válido!).\n"
                    "- Se $a = 16$: $3r = 112 - 85 = 27 \\implies r = 9$, mas $a + r = 25 > 20$ (impossível).\n\n"
                    "Logo, a única solução inteira fornece $d = 5$ peças descartadas (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(a, r, 20-a-r) for a in range(21) for r in range(21) if a+r <= 19 and 7*a - 3*r == 85]\nassert sols == [(13, 2, 5)]\nRESULT = str(sols[0][2])\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (sols[0][2] == 5)\n",
            proofExpectedAnswer="5",
        ),
        # OMIF1-15 (E)
        StagedCandidate(
            candidateId="OMIF1-15", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q16", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="calibração angular de duas calhas inclinadas em oficina",
            question=AuthorQuestionPayload(
                title="Diferença exata entre os ângulos de inclinação de duas calhas",
                statement=(
                    "Na montagem de um transportador industrial, duas calhas retilíneas formam com o piso "
                    "horizontal os ângulos agudos $\\alpha$ e $\\beta$, cujas declividades satisfazem "
                    "$\\tan \\alpha = 3$ e $\\tan \\beta = \\dfrac{1}{2}$.\n\n"
                    "Qual é a medida exata da diferença angular $\\alpha - \\beta$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15^\\circ$"),
                    QuestionOption(label="B", text="$22{,}5^\\circ$"),
                    QuestionOption(label="C", text="$30^\\circ$"),
                    QuestionOption(label="D", text="$37^\\circ$"),
                    QuestionOption(label="E", text="$45^\\circ$"),
                ],
                correctOption="E",
                hint="Aplique a fórmula da tangente da diferença: $\\tan(\\alpha - \\beta) = \\dfrac{\\tan\\alpha - \\tan\\beta}{1 + \\tan\\alpha \\cdot \\tan\\beta}$.",
                authorSolution=(
                    "Usando a identidade trigonométrica da tangente da diferença:\n\n"
                    "$$\\tan(\\alpha - \\beta) = \\frac{3 - \\frac{1}{2}}{1 + 3 \\cdot \\frac{1}{2}} "
                    "= \\frac{\\frac{5}{2}}{\\frac{5}{2}} = 1.$$\n\n"
                    "Como $0^\\circ \\lt \\beta \\lt \\alpha \\lt 90^\\circ$, segue que $0^\\circ \\lt \\alpha - \\beta \\lt 90^\\circ$, "
                    "donde $\\alpha - \\beta = 45^\\circ$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nt = (Fraction(3) - Fraction(1,2)) / (1 + Fraction(3)*Fraction(1,2))\nassert t == 1\nRESULT = '45'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (t == 1)\n",
            proofExpectedAnswer="45",
        ),
        # OMIF1-16 (A)
        StagedCandidate(
            candidateId="OMIF1-16", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q17", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="teste alternado de disparo de dois ignitores independentes",
            question=AuthorQuestionPayload(
                title="Probabilidade de disparo prioritário em ciclos alternados",
                statement=(
                    "Em uma bancada de testes, dois ignitores eletrônicos $A$ e $B$ são acionados alternadamente "
                    "até que um deles dispare pela primeira vez, começando por $A$ (ordem $A, B, A, B, \\dots$). "
                    "Os acionamentos são independentes: em cada tentativa, $A$ dispara com probabilidade "
                    "$\\dfrac{1}{6}$ e $B$ dispara com probabilidade $\\dfrac{1}{3}$.\n\n"
                    "Qual é a probabilidade de o ignitor $A$ disparar antes de $B$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{3}{8}$"),
                    QuestionOption(label="B", text="$\\dfrac{4}{9}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{2}$"),
                    QuestionOption(label="D", text="$\\dfrac{5}{9}$"),
                    QuestionOption(label="E", text="$\\dfrac{5}{8}$"),
                ],
                correctOption="A",
                hint="Escreva a recorrência $P = \\dfrac{1}{6} + \\dfrac{5}{6} \\cdot \\dfrac{2}{3} \\cdot P$, pois se ambos falham na primeira rodada o processo recomeça do zero.",
                authorSolution=(
                    "Seja $P$ a probabilidade de $A$ disparar primeiro. Na primeira rodada:\n\n"
                    "- $A$ dispara imediatamente com probabilidade $\\dfrac{1}{6}$;\n"
                    "- $A$ falha ($\\dfrac{5}{6}$) e $B$ também falha ($\\dfrac{2}{3}$), retornando à situação inicial.\n\n"
                    "Portanto:\n\n"
                    "$$P = \\frac{1}{6} + \\frac{5}{6} \\cdot \\frac{2}{3} P = \\frac{1}{6} + \\frac{5}{9} P "
                    "\\implies \\frac{4}{9} P = \\frac{1}{6} \\implies P = \\frac{9}{24} = \\frac{3}{8}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np, q = Fraction(1,6), Fraction(1,3)\nP = p / (1 - (1 - p)*(1 - q))\nRESULT = str(P)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (P == Fraction(3, 8))\n",
            proofExpectedAnswer="3/8",
        ),
        # OMIF1-17 (B)
        StagedCandidate(
            candidateId="OMIF1-17", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q18", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="família paramétrica de equações quadráticas em software técnico",
            question=AuthorQuestionPayload(
                title="Soma agregada das raízes em uma coleção de nove quadráticas",
                statement=(
                    "Um script de automação constrói todas as equações do segundo grau $x^2 - bx + c = 0$ "
                    "combinando livremente o coeficiente $b \\in \\{4, 5, 6\\}$ com o termo independente "
                    "$c \\in \\{1, 2, 3\\}$, gerando nove equações distintas.\n\n"
                    "Sabendo que cada uma dessas nove equações admite duas soluções reais distintas, determine "
                    "o somatório de todas as dezoito soluções obtidas."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$30$"),
                    QuestionOption(label="B", text="$45$"),
                    QuestionOption(label="C", text="$54$"),
                    QuestionOption(label="D", text="$60$"),
                    QuestionOption(label="E", text="$75$"),
                ],
                correctOption="B",
                hint="Pelas relações de Girard, a soma das duas raízes de $x^2 - bx + c = 0$ depende apenas de $b$ (vale $b$), e cada $b$ aparece $3$ vezes.",
                authorSolution=(
                    "Para todo $b \\in \\{4, 5, 6\\}$ e $c \\in \\{1, 2, 3\\}$, o discriminante satisfaz "
                    "$\\Delta = b^2 - 4c \\ge 4^2 - 4 \\cdot 3 = 4 > 0$, garantindo duas raízes reais distintas em cada equação.\n\n"
                    "Pelas relações de Girard, a soma das raízes de $x^2 - bx + c = 0$ é igual a $b$. "
                    "Como cada valor de $b$ é pareado com $3$ valores de $c$, a soma global vale:\n\n"
                    "$$S = 3 \\cdot (4 + 5 + 6) = 3 \\cdot 15 = 45.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, solve\nx = symbols('x')\ntot = 0\nfor b in (4,5,6):\n    for c in (1,2,3):\n        assert b**2 - 4*c > 0\n        tot += sum(solve(x**2 - b*x + c, x))\nRESULT = str(tot)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (tot == 45)\n",
            proofExpectedAnswer="45",
        ),
        # OMIF1-18 (C)
        StagedCandidate(
            candidateId="OMIF1-18", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q19", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="seleção de canais de comunicação com paridade modular",
            question=AuthorQuestionPayload(
                title="Triplas de canais em {1, ..., 12} com soma múltipla de 4",
                statement=(
                    "Um roteador técnico dispõe de $12$ canais identificados pelos inteiros de $1$ até $12$. "
                    "Para montar um enlace agregado válido, o firmware escolhe um trio distinto de canais cuja "
                    "soma dos identificadores é divisível por $4$.\n\n"
                    "Quantos trios distintos de canais cumprem essa exigência?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$45$"),
                    QuestionOption(label="B", text="$50$"),
                    QuestionOption(label="C", text="$55$"),
                    QuestionOption(label="D", text="$60$"),
                    QuestionOption(label="E", text="$64$"),
                ],
                correctOption="C",
                hint="Divida $\\{1, \\dots, 12\\}$ em quatro classes de resto módulo $4$ ($3$ elementos em cada) e liste as combinações de restos que somam múltiplo de $4$.",
                authorSolution=(
                    "Agrupando $\\{1, \\dots, 12\\}$ pelos restos na divisão por $4$, cada classe "
                    "$R_0 = \\{4,8,12\\}$, $R_1 = \\{1,5,9\\}$, $R_2 = \\{2,6,10\\}$ e $R_3 = \\{3,7,11\\}$ tem $3$ elementos.\n\n"
                    "As composições de $3$ restos cuja soma é múltipla de $4$ são:\n\n"
                    "- $(0, 0, 0)$: $\\binom{3}{3} = 1$;\n"
                    "- $(0, 1, 3)$: $3 \\cdot 3 \\cdot 3 = 27$;\n"
                    "- $(0, 2, 2)$: $3 \\cdot \\binom{3}{2} = 9$;\n"
                    "- $(1, 1, 2)$: $\\binom{3}{2} \\cdot 3 = 9$;\n"
                    "- $(2, 3, 3)$: $3 \\cdot \\binom{3}{2} = 9$.\n\n"
                    "Total: $1 + 27 + 9 + 9 + 9 = 55$ subconjuntos (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import itertools\ncnt = sum(1 for comb in itertools.combinations(range(1, 13), 3) if sum(comb) % 4 == 0)\nRESULT = str(cnt)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (cnt == 55)\n",
            proofExpectedAnswer="55",
        ),
        # OMIF1-19 (D)
        StagedCandidate(
            candidateId="OMIF1-19", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q20", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="equilíbrio aritmético em tabela de chaves criptográficas",
            question=AuthorQuestionPayload(
                title="Par de chaves cujo produto iguala a soma das oito restantes",
                statement=(
                    "Do conjunto $S = \\{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\\}$, escolhem-se dois inteiros distintos "
                    "$a$ e $b$ tais que a multiplicação $a \\cdot b$ coincide exatamente com o somatório dos "
                    "outros oito elementos remanescentes em $S$.\n\n"
                    "Quanto vale a adição $a + b$ desses dois inteiros?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$9$"),
                    QuestionOption(label="B", text="$10$"),
                    QuestionOption(label="C", text="$11$"),
                    QuestionOption(label="D", text="$13$"),
                    QuestionOption(label="E", text="$15$"),
                ],
                correctOption="D",
                hint="A soma de $1$ a $10$ é $55$; escreva $ab = 55 - a - b$, some $1$ a ambos os membros e fatore $(a+1)(b+1)$.",
                authorSolution=(
                    "A soma dos elementos de $S$ é $\\dfrac{10 \\cdot 11}{2} = 55$. Pela condição do enunciado:\n\n"
                    "$$ab = 55 - a - b \\implies ab + a + b + 1 = 56 \\implies (a + 1)(b + 1) = 56.$$\n\n"
                    "Como $1 \\le a \\lt b \\le 10$, temos $2 \\le a + 1 \\lt b + 1 \\le 11$. A única fatoração de $56$ "
                    "com ambos os fatores nesse intervalo é $56 = 7 \\cdot 8$, dando $a = 6$ e $b = 7$.\n\n"
                    "Logo, $a + b = 6 + 7 = 13$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="tot = sum(range(1, 11))\nsols = [(a,b) for a in range(1,11) for b in range(a+1,11) if a*b == tot - a - b]\nassert sols == [(6, 7)]\nRESULT = str(sum(sols[0]))\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (sum(sols[0]) == 13)\n",
            proofExpectedAnswer="13",
        ),
        # OMIF1-20 (E) — SVG técnico
        StagedCandidate(
            candidateId="OMIF1-20", officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q21", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="partição de placa hexagonal regular por ponto de fixação interno",
            question=AuthorQuestionPayload(
                title="Superfície do terceiro setor alternado em placa hexagonal regular",
                statement=(
                    "Uma chapa hexagonal regular $ABCDEF$ com superfície total de $72\\text{ cm}^2$ possui um "
                    "pino interior $P$ unido por segmentos retilíneos aos seis cantos, repartindo a chapa em seis "
                    "setores triangulares conforme o desenho técnico.\n\n"
                    "Sabendo que os setores $PAB$ e $PCD$ medem $10\\text{ cm}^2$ e $11\\text{ cm}^2$, nessa ordem, "
                    "determine a área ocupada pela região $PEF$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$9\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$11\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$12\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$14\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$15\\text{ cm}^2$"),
                ],
                correctOption="E",
                hint="Em um hexágono regular, a soma das alturas de $P$ até os três lados alternados ($AB, CD, EF$) é constante e faz os três triângulos somarem exatamente metade da área do hexágono.",
                authorSolution=(
                    "Prolongando os lados $AB, CD$ e $EF$ de um hexágono regular de lado $\\ell$, obtemos um "
                    "triângulo equilátero grande. Pelo Teorema de Viviani, a soma das distâncias $h_1 + h_2 + h_3$ "
                    "de qualquer ponto interno $P$ a esses três lados é constante e igual à altura $H = 3h_0$ "
                    "(onde $h_0$ é o apótema do hexágono).\n\n"
                    "Assim, a soma das áreas dos três triângulos alternados independe da posição de $P$:\n\n"
                    "$$A_{PAB} + A_{PCD} + A_{PEF} = \\frac{\\ell(h_1 + h_2 + h_3)}{2} = \\frac{3\\ell h_0}{2} = \\frac{A_{ABCDEF}}{2} = 36\\text{ cm}^2.$$\n\n"
                    "Substituindo os valores conhecidos:\n\n"
                    "$$10 + 11 + A_{PEF} = 36 \\implies A_{PEF} = 15\\text{ cm}^2.$$\n\n"
                    "Alternativa correta: E."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/hexagono-ponto-interno.svg",
                    alt="Hexágono regular ABCDEF de área 72 cm quadrados com ponto interno P ligado aos seis vértices destacando PAB (10), PCD (11) e PEF (?).",
                    caption="Figura — Hexágono regular ABCDEF particionado pelo ponto interno P.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area_pef = 72 // 2 - (10 + 11)\nRESULT = str(area_pef)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (area_pef == 15)\n",
            proofExpectedAnswer="15", visualQaStatus="pending",
        ),
        # OMIF1-21 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF1-21", officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="registrador iterativo de transformações racionais",
            question=AuthorQuestionPayload(
                title="Periodicidade de sequência racional em registrador iterativo",
                statement=(
                    "Um algoritmo iterativo atualiza o conteúdo de um registrador numérico segundo a regra:\n\n"
                    "$$x_{n+1} = \\frac{1}{1 - x_n} \\quad (n \\ge 1),$$\n\n"
                    "partindo do valor inicial $x_1 = 3$.\n\n"
                    "(a) Calcule os valores exatos de $x_2, x_3$ e $x_4$ na forma de fração irredutível.\n"
                    "(b) Demonstre que a sequência é periódica de período $3$ para qualquer valor inicial "
                    "$x_1 \\notin \\{0, 1\\}$ e determine o valor exato de $x_{2026}$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Aplique a transformação $f(t) = \\dfrac{1}{1 - t}$ três vezes seguidas de forma simbólica ($f(f(f(t)))$) para provar a periodicidade.",
                authorSolution=(
                    "Item (a): Aplicando a recorrência passo a passo a partir de $x_1 = 3$:\n\n"
                    "- $x_2 = \\dfrac{1}{1 - 3} = -\\dfrac{1}{2}$.\n"
                    "- $x_3 = \\dfrac{1}{1 - (-1/2)} = \\dfrac{1}{3/2} = \\dfrac{2}{3}$.\n"
                    "- $x_4 = \\dfrac{1}{1 - 2/3} = \\dfrac{1}{1/3} = 3$.\n\n"
                    "Item (b): Para qualquer $t \\notin \\{0, 1\\}$, calculamos as iteradas simbólicas:\n\n"
                    "$$f(t) = \\frac{1}{1 - t}, \\qquad f(f(t)) = \\frac{1}{1 - \\frac{1}{1 - t}} = \\frac{1 - t}{-t} = \\frac{t - 1}{t},$$\n\n"
                    "$$f(f(f(t))) = \\frac{1}{1 - \\frac{t - 1}{t}} = \\frac{1}{\\frac{1}{t}} = t.$$\n\n"
                    "Logo, $x_{n+3} = x_n$ para todo $n \\ge 1$. Como $2026 = 3 \\cdot 675 + 1$, concluímos que "
                    "$x_{2026} = x_1 = 3$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nx = [Fraction(3)]\nfor _ in range(2025):\n    x.append(Fraction(1, 1 - x[-1]))\nassert x[1] == Fraction(-1,2) and x[2] == Fraction(2,3) and x[3] == 3 and x[2025] == 3\nRESULT = str(x[2025])\n",
            proofExpectedAnswer="3",
        ),
        # OMIF1-22 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF1-22", officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="inspeção em duas etapas de sensores industriais",
            question=AuthorQuestionPayload(
                title="Probabilidade total em bancada de sensores com reposição condicional",
                statement=(
                    "Uma bandeja de laboratório contém inicialmente $2$ sensores calibrados e $3$ sensores "
                    "descalibrados. Antes de sortear um sensor da bandeja, executa-se um teste preliminar "
                    "independente cuja taxa de aprovação é $\\dfrac{3}{5}$:\n\n"
                    "- Se o teste for aprovado, acrescentam-se $2$ sensores calibrados à bandeja;\n"
                    "- Se o teste for reprovado, acrescenta-se $1$ sensor descalibrado à bandeja.\n\n"
                    "Em seguida, um sensor é escolhido ao acaso da bandeja atualizada.\n\n"
                    "(a) Determine a probabilidade condicional de o sensor sorteado ser calibrado em cada um dos dois casos.\n"
                    "(b) Calcule, na forma de fração irredutível, a probabilidade total de o sensor sorteado ser calibrado."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Calcule a nova composição da bandeja em cada cenário ($7$ sensores se aprovado; $6$ sensores se reprovado) e aplique o Teorema da Probabilidade Total.",
                authorSolution=(
                    "Item (a): Analisando os dois cenários após o teste preliminar:\n\n"
                    "- Se aprovado ($A$): a bandeja passa a ter $2 + 2 = 4$ calibrados e $3$ descalibrados "
                    "(total $7$), logo $P(C \\mid A) = \\dfrac{4}{7}$.\n"
                    "- Se reprovado ($R$): a bandeja passa a ter $2$ calibrados e $3 + 1 = 4$ descalibrados "
                    "(total $6$), logo $P(C \\mid R) = \\dfrac{2}{6} = \\dfrac{1}{3}$.\n\n"
                    "Item (b): Pelo Teorema da Probabilidade Total, com $P(A) = \\dfrac{3}{5}$ e $P(R) = \\dfrac{2}{5}$:\n\n"
                    "$$P(C) = \\frac{3}{5} \\cdot \\frac{4}{7} + \\frac{2}{5} \\cdot \\frac{1}{3} "
                    "= \\frac{12}{35} + \\frac{2}{15} = \\frac{36 + 14}{105} = \\frac{50}{105} = \\frac{10}{21}.$$"
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = Fraction(3,5)*Fraction(4,7) + Fraction(2,5)*Fraction(2,6)\nassert p == Fraction(10, 21)\nRESULT = str(p)\n",
            proofExpectedAnswer="10/21",
        ),
        # OMIF1-23 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF1-23", officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="protocolo de verificação por complemento a 9 em códigos",
            question=AuthorQuestionPayload(
                title="Verificação de códigos decimais pelo operador complementar a 9",
                statement=(
                    "Em um sistema de checagem de integridade industrial, define-se o complementar a $9$ de uma "
                    "chave decimal de quatro algarismos $N = \\overline{abcd}$ ($a \\neq 0$) como a chave $C(N)$ "
                    "obtida trocando cada algarismo $d$ por $9 - d$. Por exemplo, $C(1204) = 8795$.\n\n"
                    "(a) Encontre $C(4072)$ e justifique algebricamente que $N + C(N) = 9\\,999$ para qualquer "
                    "chave válida de quatro algarismos, implicando divisibilidade por $9$.\n"
                    "(b) Encontre todas as chaves válidas $N$ de quatro algarismos que obedecem à igualdade $C(N) = 2N$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Escreva $N$ e $C(N)$ na base decimal ($1000a + 100b + 10c + d$) e some os termos posição a posição; no item (b), substitua $C(N) = 9\\,999 - N$.",
                authorSolution=(
                    "Item (a): Trocando cada dígito de $4072$ por $9 - d$, obtemos $C(4072) = 5927$.\n\n"
                    "Em geral, para $N = 1000a + 100b + 10c + d$, temos:\n\n"
                    "$$C(N) = 1000(9 - a) + 100(9 - b) + 10(9 - c) + (9 - d).$$\n\n"
                    "Somando as duas expressões:\n\n"
                    "$$N + C(N) = 1000 \\cdot 9 + 100 \\cdot 9 + 10 \\cdot 9 + 9 = 9\\,999 = 9 \\cdot 1\\,111,$$\n\n"
                    "o que prova que a soma é constante e divisível por $9$.\n\n"
                    "Item (b): Substituindo $C(N) = 9\\,999 - N$ em $C(N) = 2N$:\n\n"
                    "$$9\\,999 - N = 2N \\implies 3N = 9\\,999 \\implies N = 3\\,333.$$\n\n"
                    "Conferência: $C(3333) = 6666 = 2 \\cdot 3333$. Logo, $N = 3\\,333$ é a única solução."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="def C(n): return int(''.join(str(9 - int(ch)) for ch in f'{n:04d}'))\nassert C(4072) == 5927\nsols = [n for n in range(1000, 10000) if C(n) == 2 * n]\nassert sols == [3333]\nRESULT = str(sols[0])\n",
            proofExpectedAnswer="3333",
        ),
        # OMIF1-24 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF1-24", officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="contador cumulativo de pulsos em controlador industrial",
            question=AuthorQuestionPayload(
                title="Termo geral de uma sequência a partir de soma parcial cúbica",
                statement=(
                    "Um contador industrial registra uma sequência $(a_n)_{n \\ge 1}$ de pulsos por ciclo tal "
                    "que a soma acumulada dos $n$ primeiros termos satisfaz, para todo inteiro positivo $n$:\n\n"
                    "$$S_n = a_1 + a_2 + \\dots + a_n = n^3 + 2n.$$\n\n"
                    "(a) Obtenha uma expressão fechada para o termo geral $a_n$ válida para todo $n \\ge 1$ e "
                    "prove que todo termo $a_n$ é múltiplo de $3$.\n"
                    "(b) Determine o menor inteiro positivo $n$ para o qual $a_n > 300$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Use $a_n = S_n - S_{n-1}$ para $n \\ge 2$, confira se a fórmula também vale em $n = 1$, e resolva $3n^2 - 3n + 3 > 300$.",
                authorSolution=(
                    "Item (a): Para $n = 1$, temos $a_1 = S_1 = 1^3 + 2 \\cdot 1 = 3$. Para $n \\ge 2$:\n\n"
                    "$$a_n = S_n - S_{n-1} = (n^3 + 2n) - \\bigl[(n - 1)^3 + 2(n - 1)\\bigr]$$\n\n"
                    "$$a_n = n^3 + 2n - (n^3 - 3n^2 + 3n - 1 + 2n - 2) = 3n^2 - 3n + 3 = 3(n^2 - n + 1).$$\n\n"
                    "Testando $n = 1$: $3(1 - 1 + 1) = 3 = a_1$, logo $a_n = 3(n^2 - n + 1)$ vale para todo $n \\ge 1$ "
                    "e mostra imediatamente que $3 \\mid a_n$.\n\n"
                    "Item (b): Queremos $3(n^2 - n + 1) > 300 \\iff n^2 - n + 1 > 100 \\iff n(n - 1) > 99$.\n\n"
                    "Como $n(n - 1)$ é crescente para $n \\ge 1$, testando $n = 10$ temos $10 \\cdot 9 = 90 \\le 99$, "
                    "e para $n = 11$ temos $11 \\cdot 10 = 110 > 99$. Logo, o menor índice é $n = 11$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="S = lambda n: n**3 + 2*n if n > 0 else 0\na = lambda n: S(n) - S(n-1)\nfor n in range(1, 20):\n    assert a(n) == 3*(n**2 - n + 1) and a(n) % 3 == 0\nmin_n = next(n for n in range(1, 100) if a(n) > 300)\nassert min_n == 11\nRESULT = str(min_n)\n",
            proofExpectedAnswer="11",
        ),
        # OMIF1-25 (C)
        StagedCandidate(
            candidateId="OMIF1-25", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="crédito proporcional por entrega de sucata de alumínio",
            question=AuthorQuestionPayload(
                title="Crédito proporcional pela reciclagem de retalhos de alumínio",
                statement=(
                    "Uma cooperativa técnica oferece um crédito de R$ 4,00 em materiais didáticos a cada "
                    "$2{,}5\\text{ kg}$ de retalhos de alumínio entregues para reciclagem. Ao final do mês, "
                    "uma oficina reuniu exatamente $17{,}5\\text{ kg}$ desses retalhos.\n\n"
                    "Qual é o valor total do crédito obtido pela oficina com essa entrega?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 20,00"),
                    QuestionOption(label="B", text="R$ 24,00"),
                    QuestionOption(label="C", text="R$ 28,00"),
                    QuestionOption(label="D", text="R$ 32,00"),
                    QuestionOption(label="E", text="R$ 35,00"),
                ],
                correctOption="C",
                hint="Divida $17{,}5$ por $2{,}5$ (equivale a $175 \\div 25$) para achar quantas cotas de R$ 4,00 foram alcançadas.",
                authorSolution=(
                    "Calculando o número de blocos de $2{,}5\\text{ kg}$ contidos em $17{,}5\\text{ kg}$:\n\n"
                    "$$\\frac{17{,}5}{2{,}5} = \\frac{175}{25} = 7\\text{ blocos}.$$\n\n"
                    "Multiplicando pelo crédito de R$ 4,00 por bloco:\n\n"
                    "$$7 \\cdot 4 = 28\\text{ reais}.$$\n\n"
                    "Portanto, o crédito total será R$ 28,00 (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\ncred = (Fraction(175, 10) / Fraction(25, 10)) * 4\nRESULT = str(cred)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (cred == 28)\n",
            proofExpectedAnswer="28",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "omif/chapa-quadrado-equilatero.svg": build_svg_chapa_quadrado_equilatero(),
        "omif/menor-caminho-gabinete.svg": build_svg_menor_caminho_gabinete(),
        "omif/circulos-tangentes-isosceles.svg": build_svg_circulos_tangentes_isosceles(),
        "omif/hexagono-ponto-interno.svg": build_svg_hexagono_ponto_interno(),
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
