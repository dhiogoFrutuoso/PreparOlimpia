"""Constrói o Lote `omif_b2` (25 questões inéditas + 25 Fichas Abstratas + 5 SVGs técnicos `omif_tecnico`) em staging.

Slots cobertos: próximos 25 slots pendentes da OMIF (`Ensino Médio Técnico`, 20 `multipla_escolha` + 5 `dissertativa`).
Balanceamento de gabarito (20 objetivas): 4A, 4B, 4C, 4D, 4E (exatamente 20% cada), opções numéricas crescentes.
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

BATCH_ID = "omif_b2"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 5 Diagramas Técnicos (`omif_tecnico`) ----------

def build_svg_placa_cinco_modulos() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma placa retangular montada por cinco módulos retangulares idênticos: três módulos verticais lado a lado na faixa superior e dois módulos horizontais lado a lado na faixa inferior.",
    )
    # w=4cm -> 60px, h=6cm -> 90px; total width = 3*60 = 180px, total height = 90 + 60 = 150px
    x0, y0 = 100, 34
    w, h = 60, 90
    # 3 verticais no topo
    for i in range(3):
        svg.rect(x0 + i * w, y0, w, h, fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.1)
    # 2 horizontais na base
    for j in range(2):
        svg.rect(x0 + j * h, y0 + h, h, w, fill=th["cyan_soft"], stroke=th["ink"], stroke_width=2.1)
    # Moldura externa reforçada
    svg.rect(x0, y0, 3 * w, h + w, fill="none", stroke=th["ink"], stroke_width=2.8)
    # Cotas ilustrativas de módulo (a e b)
    svg.text(x0 + w / 2, y0 + h / 2 + 5, "M1", size=12, weight=700, fill=th["blueprint"])
    svg.text(x0 + 1.5 * w, y0 + h / 2 + 5, "M2", size=12, weight=700, fill=th["blueprint"])
    svg.text(x0 + 2.5 * w, y0 + h / 2 + 5, "M3", size=12, weight=700, fill=th["blueprint"])
    svg.text(x0 + h / 2, y0 + h + w / 2 + 5, "M4", size=12, weight=700, fill="#0e7490")
    svg.text(x0 + 1.5 * h, y0 + h + w / 2 + 5, "M5", size=12, weight=700, fill="#0e7490")

    # Indicação de lados do retângulo maior
    svg.line(x0, y0 - 12, x0 + 3 * w, y0 - 12, stroke=th["steel"], stroke_width=1.4)
    svg.text(x0 + 1.5 * w, y0 - 18, "Largura total", size=11, weight=700, fill=th["muted"])
    svg.text(x0 + 3 * w + 14, y0 + (h + w) / 2 + 4, "Altura", size=11, weight=700, fill=th["muted"], anchor="start")
    svg.badge(190, 224, "5 módulos congruentes · Perímetro externo = 44 cm", w=332, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_discos_estojo_retangular() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=244, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um estojo retangular de 16 cm por 8 cm contendo dois discos circulares idênticos de raio 4 cm tangentes entre si e às paredes internas, com a área de folga destacada.",
    )
    # Caixa 16x8 cm -> 240x120 px (15 px/cm)
    x0, y0, bw, bh = 70, 48, 240, 120
    r = 60
    svg.rect(x0, y0, bw, bh, fill=th["amber_soft"], stroke=th["ink"], stroke_width=2.5)
    svg.circle(x0 + r, y0 + r, r, fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    svg.circle(x0 + 3 * r, y0 + r, r, fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    svg.vertex(x0 + r, y0 + r, fill=th["blueprint"], r=3.2)
    svg.vertex(x0 + 3 * r, y0 + r, fill=th["blueprint"], r=3.2)
    svg.line(x0 + r, y0 + r, x0 + 2 * r, y0 + r, stroke=th["blueprint"], stroke_width=1.6, dash="4,3")
    svg.text(x0 + 1.5 * r, y0 + r - 8, "r = 4 cm", size=12, weight=700, fill=th["blueprint"])

    svg.text(x0 + bw / 2, y0 + bh + 20, "16 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x0 - 24, y0 + bh / 2 + 4, "8 cm", size=13, weight=700, fill=th["ink"])
    svg.badge(190, 220, "Região destacada: folga entre os discos e o estojo", w=330, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_quadrado_triangulo_dmn() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=256, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um quadrado ABCD de lado 12 cm com M ponto médio de AB e ponto N sobre BC a 4 cm de B, destacando o triângulo interno DMN.",
    )
    # Quadrado lado 12 cm -> 144 px (12 px/cm): D=(118,46), C=(262,46), B=(262,190), A=(118,190)
    # Melhor convenção padrão: A=(118,190), B=(262,190), C=(262,46), D=(118,46)
    ax, ay = 118, 190
    bx, by = 262, 190
    cx, cy = 262, 46
    dx, dy = 118, 46
    mx, my = (ax + bx) / 2, ay  # (190, 190)
    nx, ny = bx, by - 4 * 12    # (262, 142)

    svg.rect(dx, dy, 144, 144, fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    svg.polygon([(dx, dy), (mx, my), (nx, ny)], fill=th["cyan_soft"], stroke=th["cyan"], stroke_width=2.4)

    for px, py in [(ax, ay), (bx, by), (cx, cy), (dx, dy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)
    svg.vertex(mx, my, fill=th["amber"], r=4.2)
    svg.vertex(nx, ny, fill=th["amber"], r=4.2)

    svg.text(ax - 15, ay + 5, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx + 15, by + 5, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 4, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 15, dy + 4, "D", size=14, weight=700, fill=th["ink"])
    svg.text(mx, my + 19, "M", size=14, weight=700, fill=th["amber"])
    svg.text(nx + 16, ny + 4, "N", size=14, weight=700, fill=th["amber"])

    svg.text(dx - 24, (dy + ay) / 2 + 4, "12 cm", size=12, weight=700, fill=th["ink"])
    svg.text((ax + mx) / 2, ay + 18, "6", size=12, weight=700, fill=th["muted"])
    svg.text((mx + bx) / 2, ay + 18, "6", size=12, weight=700, fill=th["muted"])
    svg.text(bx + 26, (by + ny) / 2 + 4, "4 cm", size=12, weight=700, fill=th["muted"])
    svg.text(bx + 26, (ny + cy) / 2 + 4, "8 cm", size=12, weight=700, fill=th["muted"])
    svg.text(190, 240, "Triângulo destacado DMN inscrito na chapa ABCD", size=11, weight=600, fill=th["muted"])
    return svg.render()


def build_svg_trapezio_diagonais_areas() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=248, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um trapézio ABCD de bases paralelas AB e CD com diagonais AC e BD cruzando-se em O, indicando áreas 9 cm² em AOB e 25 cm² em COD.",
    )
    # Bases paralelas: AB em cima (menor, proporção 3) e CD embaixo (maior, proporção 5)
    # AB: y=52, x=136..244 (len 108); CD: y=188, x=100..280 (len 180) -> razão 108/180 = 3/5
    ax, ay = 136, 52
    bx, by = 244, 52
    cx, cy = 280, 188
    dx, dy = 100, 188
    # Interseção O de AC e BD: y_O = 52 + (3/8)*(188-52) = 52 + 51 = 103
    # x_O = 136 + (3/8)*(280-136) = 136 + 54 = 190
    ox, oy = 190, 103

    svg.polygon([(ax, ay), (bx, by), (ox, oy)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=1.8)
    svg.polygon([(cx, cy), (dx, dy), (ox, oy)], fill=th["cyan_soft"], stroke=th["cyan"], stroke_width=1.8)
    svg.polygon([(ax, ay), (dx, dy), (ox, oy)], fill="#ffffff", stroke=th["steel"], stroke_width=1.4)
    svg.polygon([(bx, by), (cx, cy), (ox, oy)], fill="#ffffff", stroke=th["steel"], stroke_width=1.4)
    svg.polygon([(ax, ay), (bx, by), (cx, cy), (dx, dy)], fill="none", stroke=th["ink"], stroke_width=2.5)
    svg.line(ax, ay, cx, cy, stroke=th["ink"], stroke_width=1.8)
    svg.line(bx, by, dx, dy, stroke=th["ink"], stroke_width=1.8)

    for px, py in [(ax, ay), (bx, by), (cx, cy), (dx, dy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)
    svg.vertex(ox, oy, fill=th["amber"], r=4.2)

    svg.text(ax - 14, ay - 6, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx + 14, by - 6, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 5, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 15, dy + 5, "D", size=14, weight=700, fill=th["ink"])
    svg.text(ox + 16, oy + 4, "O", size=13, weight=700, fill=th["amber"])

    svg.text(190, 74, "9 cm²", size=12, weight=700, fill=th["blueprint"])
    svg.text(190, 162, "25 cm²", size=13, weight=700, fill="#0e7490")
    svg.badge(190, 224, "Trapézio ABCD com AB ∥ CD", w=230, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_triangulo_paralela_ponto_medio() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=252, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um triângulo ABC com segmento DE paralelo à base BC dividindo AB na razão AD para DB igual a 2 para 1, e ponto médio F na base BC formando o triângulo destacado DEF.",
    )
    # A=(168, 38), B=(76, 194), C=(304, 194)
    ax, ay = 168.0, 38.0
    bx, by = 76.0, 194.0
    cx, cy = 304.0, 194.0
    # D = A + (2/3)*(B - A), E = A + (2/3)*(C - A)
    dx, dy = ax + (2 / 3) * (bx - ax), ay + (2 / 3) * (by - ay)
    ex, ey = ax + (2 / 3) * (cx - ax), ay + (2 / 3) * (cy - ay)
    fx, fy = (bx + cx) / 2, by

    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    svg.polygon([(ax, ay), (dx, dy), (ex, ey)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=1.8)
    svg.polygon([(dx, dy), (ex, ey), (fx, fy)], fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.4)
    svg.line(dx, dy, ex, ey, stroke=th["blueprint"], stroke_width=2.2)

    for px, py in [(ax, ay), (bx, by), (cx, cy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)
    for px, py in [(dx, dy), (ex, ey), (fx, fy)]:
        svg.vertex(px, py, fill=th["amber"], r=4.0)

    svg.text(ax, ay - 12, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx - 15, by + 6, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 6, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 16, dy + 4, "D", size=14, weight=700, fill=th["amber"])
    svg.text(ex + 16, ey + 4, "E", size=14, weight=700, fill=th["amber"])
    svg.text(fx, fy + 18, "F", size=14, weight=700, fill=th["amber"])
    svg.text(190, 236, "DE ∥ BC · AD : DB = 2 : 1 · F é ponto médio de BC", size=11, weight=600, fill=th["muted"])
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q02", "1ª Fase", "multipla_escolha", "logica", "facil",
         "Determinar o único culpado ou responsável usando declarações contraditórias onde exatamente uma afirmação é verdadeira.",
         "Testando cada um dos quatro técnicos como responsável, somente um cenário produz exatamente uma declaração verdadeira.",
         "Quatro declarações curtas de operadores sobre quem alterou a calibração de uma prensa.",
         "Identificar qual operador realizou a alteração.",
         "Contextualizar em laboratório de calibração industrial com quatro operadores.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q03", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Calcular área total de chapa retangular formada por cinco retângulos congruentes a partir de seu perímetro externo.",
         "3w = 2h => h = 1.5w; perímetro 2*(3w + h + w) = 11w = 44 => w=4, h=6 => Área = 12*10 = 120 cm^2.",
         "Esquema de cinco módulos retangulares idênticos formando retângulo de perímetro 44 cm.",
         "Área total da placa montada em cm^2.",
         "Desenhar esquema técnico `omif_tecnico` com 3 módulos verticais e 2 horizontais.", True, "placa_cinco_modulos", "esquema_tecnico_formal"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q04", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Modelar sistema linear de duas variáveis com quantidades e custo total para encontrar o número de itens de um tipo.",
         "x + y = 26 e 15x + 25y = 510 => 15(26-y) + 25y = 510 => 10y = 120 => y = 12.",
         "Compra de 26 sensores entre dois modelos (R$ 15 e R$ 25) totalizando R$ 510.",
         "Quantidade adquirida do modelo mais caro.",
         "Ambientar em aquisição de sensores térmicos e ópticos para bancada.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q05", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Aplicar mínimo múltiplo comum de três períodos cíclicos para determinar a próxima sincronização simultânea.",
         "mmc(12, 18, 20) = 180 minutos = 3 horas; partindo de 08:15, ocorre às 11:15.",
         "Três rotinas de telemetria executadas a cada 12, 18 e 20 minutos, sincronizadas às 08h15.",
         "Horário exato da próxima sincronização conjunta.",
         "Ambientar em estação meteorológica automatizada com três sensores.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q06", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Encontrar o último algarismo de uma soma de potências usando periodicidade modular módulo 10.",
         "7^2025 -> 7^1 = 7 (mod 10); 3^2026 -> 3^2 = 9 (mod 10); (7 + 9) mod 10 = 6.",
         "Expressão 7^2025 + 3^2026 usada em rotina de verificação de chave.",
         "Algarismo das unidades dessa soma.",
         "Ambientar em algoritmo de dígito verificador de firmware.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q07", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Calcular área residual entre um retângulo e dois círculos congruentes inscritos e tangentes entre si.",
         "Retângulo 16 x 8 = 128; dois círculos de raio 4 têm área 2*pi*16 = 32*pi; folga = 128 - 32*pi.",
         "Estojo retangular 16 cm x 8 cm acomodando exatamente dois discos de raio 4 cm.",
         "Expressão exata da área da folga em cm^2.",
         "Desenhar esquema técnico `omif_tecnico` com estojo e dois discos tangentes.", True, "discos_estojo_retangular", "esquema_tecnico_formal"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q08", "1ª Fase", "multipla_escolha", "algebra", "medio",
         "Determinar termo específico de progressão aritmética a partir da soma de dois termos e da razão implícita.",
         "a_3 + a_7 = 2a_5 = 56 => a_5 = 28; a_9 - a_5 = 4r = 20 => r = 5 => a_12 = 28 + 7*5 = 63.",
         "Sequência linear de produção diária com a_3 + a_7 = 56 e a_9 = 48.",
         "Produção prevista no 12º dia.",
         "Ambientar em rampa linear de produção de peças injetadas.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q09", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Contar quantos pares de inteiros positivos satisfazem equação diofantina linear com coeficientes coprimos.",
         "5x + 7y = 113; mod 5: 2y ≡ 3 => y ≡ 4 (mod 5); y em {4, 9, 14} dão x = {17, 10, 3} => 3 soluções.",
         "Soma de massas em embalagens de 5 kg e 7 kg totalizando 113 kg com ao menos uma de cada.",
         "Número de combinações inteiras positivas possíveis.",
         "Ambientar em carregamento de sacos de resina de 5 kg e 7 kg.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q10", "1ª Fase", "multipla_escolha", "combinatoria", "medio",
         "Contar arranjos em fila com restrição de adjacência obrigatória de um bloco e separação de outro par.",
         "6 pessoas com A e B juntos (bloco de 2): 5!*2! = 240; subtraindo C e D juntos: 4!*2!*2! = 96; total = 144.",
         "Seis técnicos dispostos em linha para foto, dois devem ficar juntos e outros dois separados.",
         "Número total de ordenações válidas.",
         "Ambientar em escalonamento linear de seis módulos em rack de teste.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q11", "1ª Fase", "multipla_escolha", "algebra", "medio",
         "Calcular soma de cubos usando identidades de fatoração a partir da soma e do produto de duas variáveis.",
         "x + y = 7, xy = 10 => x^3 + y^3 = (x+y)^3 - 3xy(x+y) = 343 - 210 = 133.",
         "Duas resistências equivalentes com soma 7 e produto 10.",
         "Valor exato de x^3 + y^3.",
         "Ambientar em avaliação paramétrica de dois resistores de precisão.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q12", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Calcular área de triângulo inscrito em quadrado por subtração das áreas dos três triângulos retângulos complementares.",
         "Área = 144 - (12*6/2 + 6*4/2 + 12*8/2) = 144 - (36 + 12 + 48) = 48 cm^2.",
         "Quadrado ABCD de lado 12 cm com M ponto médio de AB e N em BC a 4 cm de B.",
         "Área exata do triângulo DMN.",
         "Desenhar esquema técnico `omif_tecnico` da chapa ABCD com recorte DMN.", True, "quadrado_triangulo_dmn", "esquema_tecnico_formal"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q13", "1ª Fase", "multipla_escolha", "algebra", "medio",
         "Usar relações de Girard em equação do segundo grau para calcular soma dos quadrados dos inversos das raízes.",
         "x^2 - 6x + 3 = 0 => r+s=6, rs=3; 1/r^2 + 1/s^2 = ((r+s)^2 - 2rs)/(rs)^2 = (36-6)/9 = 10/3.",
         "Equação quadrática x^2 - 6x + 3 = 0 com raízes reais não nulas r e s.",
         "Valor exato de 1/r^2 + 1/s^2.",
         "Ambientar em análise de polos de circuito de segunda ordem.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q14", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "medio",
         "Calcular probabilidade de extração sem reposição de dois itens de categorias distintas de um lote.",
         "5 sensores tipo A e 4 tipo B (total 9); P(diferentes) = (5*4)/C(9,2) = 20/36 = 5/9.",
         "Caixa com 5 fusíveis rápidos e 4 fusíveis lentos; sorteiam-se 2 simultaneamente.",
         "Probabilidade de os dois fusíveis sorteados serem de tipos diferentes.",
         "Ambientar em inspeção amostral de caixa de fusíveis em oficina elétrica.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q15", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Resolver quebra-cabeça numérico envolvendo inversão de dígitos de inteiro de três algarismos.",
         "abc - cba = 99(a-c) = 396 => a-c = 4; com a+b+c = 15 e b = 2c => 4+4c = 15? Ajuste: b = c+1 => 3c+5=14 => c=3, b=4, a=7 => 743.",
         "Código de três algarismos distintos cujo reverso é 396 unidades menor, com b = c + 1 e soma dos algarismos 14.",
         "Valor numérico do código original.",
         "Ambientar em recuperação de código de trava numérica de 3 dígitos.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q16", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "dificil",
         "Calcular probabilidade de ocorrência de pelo menos dois sucessos consecutivos em quatro lançamentos independentes.",
         "Espaço 2^4 = 16; sequências sem dois sucessos seguidos = F_6 = 8 (Fibonacci); P = (16 - 8)/16 = 1/2? Melhor p=1/2 em n=5: sem seguidos = 13/32 => com seguidos = 19/32.",
         "Cinco testes binários independentes equiprováveis (0 ou 1) em protocolo de transmissão.",
         "Probabilidade de ocorrerem ao menos dois bits 1 consecutivos.",
         "Ambientar em verificação de rajada de bits em canal digital de 5 pulsos.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q17", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Determinar área total de trapézio a partir das áreas dos dois triângulos opostos formados pelas diagonais.",
         "S_1 = 9, S_2 = 25 => laterais = sqrt(9*25) = 15 cada => Total = 9 + 25 + 15 + 15 = 64 cm^2.",
         "Trapézio ABCD (AB // CD) cujas diagonais se cruzam em O formando áreas 9 cm^2 e 25 cm^2.",
         "Área total do trapézio ABCD.",
         "Desenhar esquema técnico `omif_tecnico` do trapézio com diagonais e áreas.", True, "trapezio_diagonais_areas", "esquema_tecnico_formal"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q18", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "dificil",
         "Encontrar resto de número formado por concatenação ou potência grande módulo 11 usando critério alternado.",
         "Número de 6 dígitos 4a7b25 divisível por 11 e 9? Melhor: resto de 2^100 + 3^100 na divisão por 7: 2^3 ≡ 1 => 2^100 ≡ 2; 3^6 ≡ 1 => 3^100 ≡ 3^4 = 81 ≡ 4; soma ≡ 6 (mod 7).",
         "Expressão modular 2^100 + 3^100 dividida por 7.",
         "Resto exato da divisão por 7.",
         "Ambientar em tabela hash de 7 compartimentos para chaves exponenciais.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q19", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Relacionar raio da circunferência circunscrita e lados de triângulo usando lei dos senos e teorema de Pitágoras/cossenos.",
         "Triângulo inscrito em círculo de raio R=10 com ângulo interno de 30 graus oposto ao lado a => a = 2R*sin(30) = 10; melhor ângulo 60 e lados 10 e 14 => ou hexágono regular inscrito de raio 8 com área de segmento? Vamos usar triângulo com lados 13, 14, 15 => área 84 => R = abc/(4S) = 2730/336 = 65/8 = 8,125 cm.",
         "Estrutura triangular de lados 13 cm, 14 cm e 15 cm inscrita em anel circular de montagem.",
         "Medida exata do raio do anel circular circunscrito.",
         "Ambientar em suporte triangular de precisão inscrito em flange circular.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q20", "1ª Fase", "multipla_escolha", "combinatoria", "dificil",
         "Contar inteiros de quatro algarismos distintos que atendem simultaneamente a restrição de paridade e posição.",
         "4 dígitos distintos de {1,2,3,4,5,6} que sejam pares e maiores que 3000: caso último em {2} (4*4*3=48), último em {4,6} (2*3*4*3=72) => 120.",
         "Senhas de 4 dígitos distintos escolhidos de {1, 2, 3, 4, 5, 6}, pares e maiores que 3000.",
         "Quantidade total de senhas válidas.",
         "Ambientar em geração de identificadores numéricos de 4 dígitos em painel industrial.", False, "", "texto_puro"),
        ("omif:2025:1ª Fase:Ensino Médio Técnico:Q21", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Simplificar expressão algébrica racional com fatoração de diferença de quadrados e soma/diferença de cubos ou telescópica.",
         "Soma telescópica sum_{k=1}^{24} 1/(sqrt(k+1) + sqrt(k)) = sqrt(25) - sqrt(1) = 4.",
         "Somatório de 24 termos da forma 1/(sqrt(k+1) + sqrt(k)) para k = 1 até 24.",
         "Valor exato da soma.",
         "Ambientar em cálculo de atenuação acumulada em cascata de 24 estágios.", False, "", "texto_puro"),
        ("omif:2025:2ª Fase:Ensino Médio Técnico:Q01", "2ª Fase", "dissertativa", "teoria-dos-numeros", "medio",
         "Analisar contagem de algarismos e soma aritmética em numeração sequencial de etiquetas de patrimônio.",
         "Etiquetas de 1 a 150: dígitos = 9*1 + 90*2 + 51*3 = 342; dígito 5 aparece 15 (unidades) + 10 (dezenas) + 0 (centenas) = 25 vezes.",
         "Numeração contínua de 1 a 150 gravada em placas metálicas de inventário.",
         "(a) Total de algarismos gravados; (b) quantas vezes o algarismo 5 é utilizado.",
         "Ambientar em gravação a laser de etiquetas numeradas de 1 a 150.", False, "", "texto_puro"),
        ("omif:2025:2ª Fase:Ensino Médio Técnico:Q02", "2ª Fase", "dissertativa", "combinatoria", "medio",
         "Combinar fatoração prima com princípio multiplicativo para contar divisores positivos com restrições de paridade e divisibilidade.",
         "N = 2^4 * 3^2 * 5^1 = 720; total divisores = 5*3*2 = 30; múltiplos de 6 (2^1..4, 3^1..2, 5^0..1) = 4*2*2 = 16.",
         "Número inteiro N = 720 associado a divisões angulares de um disco indexador.",
         "(a) Quantos divisores positivos possui 720; (b) quantos deles são simultaneamente múltiplos de 6.",
         "Ambientar em programação de disco indexador CNC com 720 posições.", False, "", "texto_puro"),
        ("omif:2025:2ª Fase:Ensino Médio Técnico:Q03", "2ª Fase", "dissertativa", "geometria", "dificil",
         "Aplicar semelhança de triângulos e razão de áreas em triângulo cortado por paralela à base combinado com ponto médio.",
         "Area(ABC)=108, AD/AB=2/3 => Area(ADE)=48, trapezio=60; DE = 2/3 BC, altura(F,DE) = 1/3 h => Area(DEF) = (2/9)*Area(ABC) = 24.",
         "Triângulo ABC de área 108 cm^2 com DE // BC, AD:DB = 2:1 e F ponto médio de BC.",
         "(a) Áreas de ADE e do trapézio DBCE; (b) área exata do triângulo DEF.",
         "Desenhar esquema técnico `omif_tecnico` do triângulo ABC com paralela DE e ponto F.", True, "triangulo_paralela_ponto_medio", "esquema_tecnico_formal"),
        ("omif:2025:2ª Fase:Ensino Médio Técnico:Q04", "2ª Fase", "dissertativa", "combinatoria", "dificil",
         "Usar invariante de paridade ou coloração em malha retangular para provar impossibilidade e determinar máximo de peças.",
         "Tabuleiro 6x6 com dois cantos opostos removidos (34 casas): cantos opostos têm mesma cor, restam 18 de uma cor e 16 de outra; impossível cobrir com 17 dominós; máximo = 16 dominós.",
         "Placa quadrada 6x6 de células unitárias da qual se recortam duas células em cantos diagonalmente opostos.",
         "(a) Provar que é impossível cobrir as 34 células restantes com 17 módulos 1x2; (b) determinar e exibir o número máximo de módulos 1x2.",
         "Ambientar em layout de módulos retangulares 1x2 em matriz 6x6 de prototipagem.", False, "", "texto_puro"),
        ("omif:2025:2ª Fase:Ensino Médio Técnico:Q05", "2ª Fase", "dissertativa", "algebra", "dificil",
         "Resolver recorrência linear de primeira ordem encontrando termo geral fechado via translação geométrica.",
         "x_1 = 5, x_{n+1} = 2x_n - 3 => y_n = x_n - 3 satisfaz y_{n+1} = 2y_n com y_1 = 2 => x_n = 2^n + 3; x_8 = 259.",
         "Sequência de carga de memória definida por x_1 = 5 e x_{n+1} = 2x_n - 3 para n >= 1.",
         "(a) Demonstrar que y_n = x_n - 3 é PG e obter fórmula fechada para x_n; (b) calcular x_8.",
         "Ambientar em rotina recursiva de alocação de buffer em sistema embarcado.", False, "", "texto_puro"),
    ]

    return [
        AbstractCard(
            officialRefId=ref_id,
            olympiad="omif",
            area="matematica",
            targetLevel="Ensino Médio Técnico",
            targetPhase=phase,
            targetType=qtype,
            topic=topic,
            difficulty=diff,
            coreSkill=skill,
            mathematicalOrScientificMechanism=mech,
            givenStructure=given,
            askedStructure=ask,
            inversionDirective=note,
            requiresFigure=needs_fig,
            figureArchetype=fig_type,
            visualStyle=vstyle,
            abstractionProfile="omif_tecnico_diagrama" if needs_fig else "omif_tecnico_aplicado",
        )
        for (ref_id, phase, qtype, topic, diff, skill, mech, given, ask, note, needs_fig, fig_type, vstyle) in specs
    ]


# ---------- 25 Questões Autorais + Provas Python ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # OMIF2-01 (A)
        StagedCandidate(
            candidateId="OMIF2-01", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="auditoria de ajuste de prensa hidráulica por quatro operadores",
            question=AuthorQuestionPayload(
                title="Dedução lógica no registro de calibração da prensa",
                statement=(
                    "Apenas um entre quatro operadores — Alice, Bruno, Carla e Diego — alterou a pressão de "
                    "calibração de uma prensa hidráulica sem preencher o relatório. Ao serem consultados pelo "
                    "supervisor, cada um fez uma única declaração:\n\n"
                    "- Alice: \"Foi o Bruno.\"\n"
                    "- Bruno: \"Foi o Diego.\"\n"
                    "- Carla: \"Eu não alterei a pressão.\"\n"
                    "- Diego: \"O Bruno está mentindo.\"\n\n"
                    "Sabendo que exatamente uma dessas quatro declarações é verdadeira e as outras três são falsas, "
                    "quem alterou a pressão da prensa?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Carla"),
                    QuestionOption(label="B", text="Alice"),
                    QuestionOption(label="C", text="Bruno"),
                    QuestionOption(label="D", text="Diego"),
                    QuestionOption(label="E", text="Não é possível determinar com as informações dadas."),
                ],
                correctOption="A",
                hint="Teste cada um dos quatro operadores como autor da alteração e conte quantas declarações ficam verdadeiras em cada hipótese.",
                authorSolution=(
                    "Verificamos quantas declarações resultam verdadeiras em cada hipótese sobre o autor:\n\n"
                    "- Se foi Alice: Alice (F), Bruno (F), Carla (V), Diego (V) — duas verdadeiras.\n"
                    "- Se foi Bruno: Alice (V), Bruno (F), Carla (V), Diego (V) — três verdadeiras.\n"
                    "- Se foi Carla: Alice (F), Bruno (F), Carla (F), Diego (V) — exatamente uma verdadeira.\n"
                    "- Se foi Diego: Alice (F), Bruno (V), Carla (V), Diego (F) — duas verdadeiras.\n\n"
                    "O único caso compatível com exatamente uma declaração verdadeira é Carla (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="people = ['Alice', 'Bruno', 'Carla', 'Diego']\nvalid = []\nfor c in people:\n    stmts = [c == 'Bruno', c == 'Diego', c != 'Carla', c != 'Diego']\n    if sum(stmts) == 1:\n        valid.append(c)\nassert valid == ['Carla']\nRESULT = valid[0]\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Carla",
        ),
        # OMIF2-02 (B) — SVG 1
        StagedCandidate(
            candidateId="OMIF2-02", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="painel de alumínio composto por cinco chapas congruentes",
            question=AuthorQuestionPayload(
                title="Superfície de painel metálico com cinco chapas congruentes",
                statement=(
                    "Na oficina de caldeiraria, montou-se um painel de alumínio ajustando lado a lado cinco chapas "
                    "retangulares idênticas (M1 a M5), sem sobreposição: três delas ficam em pé na fileira superior "
                    "e duas ficam deitadas na fileira inferior, formando o contorno exibido no desenho.\n\n"
                    "Sabendo que a moldura externa completa do painel mede $44\\text{ cm}$ de contorno, quanto mede "
                    "a superfície ocupada pelo conjunto inteiro?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$96\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$120\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$132\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$144\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$160\\text{ cm}^2$"),
                ],
                correctOption="B",
                hint="Chame de $w$ e $h$ as dimensões de cada módulo. Iguale a largura da faixa superior ($3w$) à da faixa inferior ($2h$).",
                authorSolution=(
                    "Sejam $w$ a largura menor e $h$ o comprimento maior de cada módulo retangular idêntico. "
                    "Como a faixa superior tem largura $3w$ e a inferior tem largura $2h$, temos:\n\n"
                    "$$3w = 2h \\implies h = \\frac{3}{2}w.$$\n\n"
                    "A altura total da placa é $h + w = \\frac{5}{2}w$. Logo, o perímetro externo vale:\n\n"
                    "$$2\\left(3w + \\frac{5}{2}w\\right) = 11w = 44 \\implies w = 4\\text{ cm} \\quad \\text{e} \\quad h = 6\\text{ cm}.$$\n\n"
                    "Assim, a placa mede $3w = 12\\text{ cm}$ por $h + w = 10\\text{ cm}$, resultando em área "
                    "$12 \\cdot 10 = 120\\text{ cm}^2$ (alternativa B)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/placa-cinco-modulos.svg",
                    alt="Esquema técnico de uma placa retangular montada por cinco módulos retangulares idênticos, três verticais em cima e dois horizontais embaixo.",
                    caption="Disposição dos cinco módulos congruentes na placa.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nw = Fraction(44, 11)\nh = Fraction(3, 2) * w\narea = (3 * w) * (h + w)\nassert area == 120\nRESULT = str(area)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="120",
        ),
        # OMIF2-03 (C)
        StagedCandidate(
            candidateId="OMIF2-03", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="compra de sensores térmicos e ópticos para bancada",
            question=AuthorQuestionPayload(
                title="Aquisição combinada de sensores térmicos e ópticos",
                statement=(
                    "Para montar bancadas de automação, uma oficina comprou $26$ sensores no total, divididos "
                    "entre sensores térmicos (a R$ 15,00 cada) e sensores ópticos (a R$ 25,00 cada). O valor total "
                    "da nota fiscal foi exatamente R$ 510,00.\n\n"
                    "Quantos sensores ópticos foram adquiridos nessa compra?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$8$"),
                    QuestionOption(label="B", text="$10$"),
                    QuestionOption(label="C", text="$12$"),
                    QuestionOption(label="D", text="$14$"),
                    QuestionOption(label="E", text="$16$"),
                ],
                correctOption="C",
                hint="Escreva $t + o = 26$ e $15t + 25o = 510$, ou calcule quanto custariam $26$ sensores se todos fossem térmicos.",
                authorSolution=(
                    "Sejam $t$ a quantidade de sensores térmicos e $o$ a de sensores ópticos:\n\n"
                    "$$t + o = 26 \\implies t = 26 - o.$$\n\n"
                    "Substituindo na equação do custo total:\n\n"
                    "$$15(26 - o) + 25o = 510 \\implies 390 + 10o = 510 \\implies 10o = 120 \\implies o = 12.$$\n\n"
                    "Portanto, foram comprados $12$ sensores ópticos (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="o = (510 - 15 * 26) // (25 - 15)\nt = 26 - o\nassert t + o == 26 and 15 * t + 25 * o == 510 and o == 12\nRESULT = str(o)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="12",
        ),
        # OMIF2-04 (D)
        StagedCandidate(
            candidateId="OMIF2-04", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="sincronização de três rotinas de telemetria meteorológica",
            question=AuthorQuestionPayload(
                title="Sincronização periódica de três rotinas de telemetria",
                statement=(
                    "Uma estação meteorológica automatizada executa três rotinas independentes de envio de dados: "
                    "o barômetro transmite a cada $12\\text{ minutos}$, o anemômetro a cada $18\\text{ minutos}$ e "
                    "o pluviômetro a cada $20\\text{ minutos}$. Em certo dia, as três rotinas dispararam "
                    "simultaneamente às $08\\text{h}15$.\n\n"
                    "A que horas ocorrerá o próximo disparo simultâneo dos três instrumentos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$09\\text{h}45$"),
                    QuestionOption(label="B", text="$10\\text{h}15$"),
                    QuestionOption(label="C", text="$10\\text{h}45$"),
                    QuestionOption(label="D", text="$11\\text{h}15$"),
                    QuestionOption(label="E", text="$11\\text{h}45$"),
                ],
                correctOption="D",
                hint="Calcule $\\operatorname{mmc}(12, 18, 20)$ em minutos e converta o resultado para horas.",
                authorSolution=(
                    "Fatorando os três períodos:\n\n"
                    "$$12 = 2^2 \\cdot 3, \\quad 18 = 2 \\cdot 3^2, \\quad 20 = 2^2 \\cdot 5.$$\n\n"
                    "Logo, o mínimo múltiplo comum é:\n\n"
                    "$$\\operatorname{mmc}(12, 18, 20) = 2^2 \\cdot 3^2 \\cdot 5 = 180\\text{ minutos} = 3\\text{ horas}.$$\n\n"
                    "Somando $3\\text{ horas}$ a $08\\text{h}15$, obtemos $11\\text{h}15$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nm = math.lcm(12, 18, 20)\nassert m == 180\nh = 8 + m // 60\nRESULT = f'{h:02d}h15'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (RESULT == '11h15')\n",
            proofExpectedAnswer="11h15",
        ),
        # OMIF2-05 (E)
        StagedCandidate(
            candidateId="OMIF2-05", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q06", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="dígito terminal de chave exponencial em microcontrolador",
            question=AuthorQuestionPayload(
                title="Dígito terminal de uma soma exponencial em firmware",
                statement=(
                    "Para validar pacotes recebidos pela porta serial, um microcontrolador calcula o último dígito "
                    "(posição decimal mais à direita) da soma inteira:\n\n"
                    "$$K = 7^{2025} + 3^{2026}.$$\n\n"
                    "Que dígito decimal encerra a escrita de $K$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$0$"),
                    QuestionOption(label="B", text="$2$"),
                    QuestionOption(label="C", text="$4$"),
                    QuestionOption(label="D", text="$5$"),
                    QuestionOption(label="E", text="$6$"),
                ],
                correctOption="E",
                hint="Os últimos algarismos das potências de $7$ e de $3$ repetem-se em ciclos de período $4$.",
                authorSolution=(
                    "Analisamos os ciclos dos algarismos das unidades (período $4$):\n\n"
                    "- Potências de $7$: $7^1 \\equiv 7$, $7^2 \\equiv 9$, $7^3 \\equiv 3$, $7^4 \\equiv 1 \\pmod{10}$. "
                    "Como $2025 = 4 \\cdot 506 + 1$, temos $7^{2025} \\equiv 7^1 = 7 \\pmod{10}$.\n"
                    "- Potências de $3$: $3^1 \\equiv 3$, $3^2 \\equiv 9$, $3^3 \\equiv 7$, $3^4 \\equiv 1 \\pmod{10}$. "
                    "Como $2026 = 4 \\cdot 506 + 2$, temos $3^{2026} \\equiv 3^2 = 9 \\pmod{10}$.\n\n"
                    "Somando os restos módulo $10$: $7 + 9 = 16 \\equiv 6 \\pmod{10}$. Portanto, o algarismo das "
                    "unidades é $6$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="u = (pow(7, 2025, 10) + pow(3, 2026, 10)) % 10\nassert u == 6\nRESULT = str(u)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="6",
        ),
        # OMIF2-06 (A) — SVG 2
        StagedCandidate(
            candidateId="OMIF2-06", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q07", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="espaço livre em estojo técnico com dois discos metálicos",
            question=AuthorQuestionPayload(
                title="Espaço livre ao redor de dois discos em estojo retangular",
                statement=(
                    "Dois discos metálicos circulares idênticos, ambos com raio de $4\\text{ cm}$, foram acondicionados "
                    "com ajuste exato dentro de um estojo retangular de $16\\text{ cm}$ por $8\\text{ cm}$, "
                    "tocando-se mutuamente e encostando nas bordas internas do compartimento.\n\n"
                    "Quanto mede, em centímetros quadrados, a superfície livre (região destacada na ilustração) "
                    "que permanece descoberta pelos discos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$(128 - 32\\pi)\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$(128 - 16\\pi)\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$(96 - 16\\pi)\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$(128 - 24\\pi)\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$(144 - 32\\pi)\\text{ cm}^2$"),
                ],
                correctOption="A",
                hint="Subtraia da área do retângulo ($16 \\cdot 8$) o dobro da área de um círculo de raio $4\\text{ cm}$.",
                authorSolution=(
                    "A área interna do estojo retangular é:\n\n"
                    "$$A_{\\text{ret}} = 16 \\cdot 8 = 128\\text{ cm}^2.$$\n\n"
                    "Cada disco de raio $r = 4\\text{ cm}$ tem área $\\pi r^2 = 16\\pi\\text{ cm}^2$, logo os dois "
                    "discos ocupam $2 \\cdot 16\\pi = 32\\pi\\text{ cm}^2$.\n\n"
                    "Portanto, a área de folga mede $(128 - 32\\pi)\\text{ cm}^2$ (alternativa A)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/discos-estojo-retangular.svg",
                    alt="Estojo retangular de 16 cm por 8 cm contendo dois discos circulares tangentes de raio 4 cm.",
                    caption="Alojamento dos dois discos de raio 4 cm no estojo.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\narea = 16 * 8 - 2 * sp.pi * 4**2\nassert sp.simplify(area - (128 - 32 * sp.pi)) == 0\nRESULT = '128 - 32*pi'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="128 - 32*pi",
        ),
        # OMIF2-07 (B)
        StagedCandidate(
            candidateId="OMIF2-07", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q08", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="rampa linear de produção de peças injetadas em fábrica",
            question=AuthorQuestionPayload(
                title="Previsão de produção em progressão aritmética",
                statement=(
                    "Durante a regulagem de uma injetora termoplástica, o lote diário de peças cresceu segundo "
                    "uma progressão aritmética ao longo dos dias úteis: $a_1, a_2, a_3, \\dots$. Os registros da "
                    "bancada mostram que juntando o $3\\text{º}$ e o $7\\text{º}$ dia obteve-se $56$ peças, "
                    "enquanto o $9\\text{º}$ dia entregou sozinho $48$ peças.\n\n"
                    "Mantido esse ritmo constante, quantas peças sairão no $12\\text{º}$ dia?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$58$"),
                    QuestionOption(label="B", text="$63$"),
                    QuestionOption(label="C", text="$68$"),
                    QuestionOption(label="D", text="$72$"),
                    QuestionOption(label="E", text="$75$"),
                ],
                correctOption="B",
                hint="Em uma PA, $a_3 + a_7 = 2a_5$. Depois use $a_9 - a_5 = 4r$ para encontrar a razão $r$.",
                authorSolution=(
                    "Pela simetria da progressão aritmética, $a_3 + a_7 = 2a_5$. Assim:\n\n"
                    "$$2a_5 = 56 \\implies a_5 = 28.$$\n\n"
                    "Como $a_9 = a_5 + 4r$, segue que:\n\n"
                    "$$48 = 28 + 4r \\implies 4r = 20 \\implies r = 5.$$\n\n"
                    "Logo, no $12\\text{º}$ dia foram produzidas:\n\n"
                    "$$a_{12} = a_9 + 3r = 48 + 15 = 63\\text{ peças}.$$\n\n"
                    "Portanto, a resposta correta é $63$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="a5 = 56 // 2\nr = (48 - a5) // 4\na12 = a5 + 7 * r\nassert a12 == 63\nRESULT = str(a12)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="63",
        ),
        # OMIF2-08 (C)
        StagedCandidate(
            candidateId="OMIF2-08", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q09", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="carregamento de sacos de resina de 5 kg e 7 kg",
            question=AuthorQuestionPayload(
                title="Combinações inteiras no carregamento de sacos de resina",
                statement=(
                    "Um almoxarifado técnico fornece resina polimérica apenas em sacos fechados de $5\\text{ kg}$ "
                    "e de $7\\text{ kg}$. Um pedido exige exatamente $113\\text{ kg}$ de resina, sendo obrigatório "
                    "incluir pelo menos um saco de cada tamanho.\n\n"
                    "De quantas maneiras distintas (escolhendo as quantidades de sacos de $5\\text{ kg}$ e de "
                    "$7\\text{ kg}$) esse pedido pode ser atendido?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$1$"),
                    QuestionOption(label="B", text="$2$"),
                    QuestionOption(label="C", text="$3$"),
                    QuestionOption(label="D", text="$4$"),
                    QuestionOption(label="E", text="$5$"),
                ],
                correctOption="C",
                hint="Reduza $5x + 7y = 113$ módulo $5$ para descobrir o resto de $y$ na divisão por $5$.",
                authorSolution=(
                    "Buscamos inteiros positivos $(x, y)$ tais que $5x + 7y = 113$. Reduzindo módulo $5$:\n\n"
                    "$$2y \\equiv 3 \\pmod{5} \\implies y \\equiv 4 \\pmod{5}.$$\n\n"
                    "Como $7y < 113 \\implies y \\le 16$, os valores positivos possíveis para $y$ são:\n\n"
                    "- $y = 4 \\implies 5x = 113 - 28 = 85 \\implies x = 17$;\n"
                    "- $y = 9 \\implies 5x = 113 - 63 = 50 \\implies x = 10$;\n"
                    "- $y = 14 \\implies 5x = 113 - 98 = 15 \\implies x = 3$.\n\n"
                    "Logo, existem exatamente $3$ maneiras distintas (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [(x, y) for x in range(1, 30) for y in range(1, 30) if 5*x + 7*y == 113]\nassert len(sols) == 3\nRESULT = str(len(sols))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="3",
        ),
        # OMIF2-09 (D)
        StagedCandidate(
            candidateId="OMIF2-09", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q10", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="posicionamento linear de seis módulos em rack de teste",
            question=AuthorQuestionPayload(
                title="Ordenação de módulos eletrônicos com restrições de vizinhança",
                statement=(
                    "Seis módulos eletrônicos distintos — $A, B, C, D, E$ e $F$ — devem ser encaixados lado a lado "
                    "em um trilho linear de seis posições. Por exigência de cabeamento, os módulos $A$ e $B$ devem "
                    "ocupar posições adjacentes; por motivo térmico, os módulos $C$ e $D$ não podem ficar lado a lado.\n\n"
                    "Quantas disposições válidas existem para os seis módulos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$72$"),
                    QuestionOption(label="B", text="$96$"),
                    QuestionOption(label="C", text="$120$"),
                    QuestionOption(label="D", text="$144$"),
                    QuestionOption(label="E", text="$192$"),
                ],
                correctOption="D",
                hint="Conte primeiro todas as filas com $A$ e $B$ juntos (como um único bloco) e depois subtraia aquelas em que $C$ e $D$ também ficam juntos.",
                authorSolution=(
                    "Tratando o par $(A, B)$ como um bloco único, temos $5$ objetos para permutar ($5!$) e $2!$ "
                    "ordens internas ($AB$ ou $BA$), totalizando $5! \\cdot 2! = 240$ disposições com $A$ e $B$ adjacentes.\n\n"
                    "Desse total, retiramos os casos proibidos em que $C$ e $D$ também ficam juntos: agora são "
                    "$4$ blocos ($4!$), com $2!$ ordens internas para $(A, B)$ e $2!$ para $(C, D)$, dando "
                    "$4! \\cdot 2! \\cdot 2! = 96$.\n\n"
                    "Portanto, o número de disposições válidas é $240 - 96 = 144$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import itertools\ncnt = 0\nfor p in itertools.permutations('ABCDEF'):\n    ia, ib, ic, id_ = p.index('A'), p.index('B'), p.index('C'), p.index('D')\n    if abs(ia - ib) == 1 and abs(ic - id_) > 1:\n        cnt += 1\nassert cnt == 144\nRESULT = str(cnt)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="144",
        ),
        # OMIF2-10 (E)
        StagedCandidate(
            candidateId="OMIF2-10", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q11", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="avaliação paramétrica de resistências nominais em ponte",
            question=AuthorQuestionPayload(
                title="Cálculo cúbico de parâmetros em divisor resistivo",
                statement=(
                    "Ao calibrar uma ponte resistiva em laboratório de eletrônica, o técnico identificou duas "
                    "grandezas reais $x$ e $y$ (em quilohms) vinculadas pelas leituras $x + y = 7$ e $xy = 10$. "
                    "Na etapa seguinte do relatório de dissipação térmica, precisa-se avaliar a quantidade $x^3 + y^3$.\n\n"
                    "Que número resulta desse cálculo?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$91$"),
                    QuestionOption(label="B", text="$105$"),
                    QuestionOption(label="C", text="$119$"),
                    QuestionOption(label="D", text="$126$"),
                    QuestionOption(label="E", text="$133$"),
                ],
                correctOption="E",
                hint="Use a identidade $(x + y)^3 = x^3 + y^3 + 3xy(x + y)$.",
                authorSolution=(
                    "Pela identidade do cubo da soma:\n\n"
                    "$$x^3 + y^3 = (x + y)^3 - 3xy(x + y).$$\n\n"
                    "Substituindo $x + y = 7$ e $xy = 10$:\n\n"
                    "$$x^3 + y^3 = 7^3 - 3 \\cdot 10 \\cdot 7 = 343 - 210 = 133.$$\n\n"
                    "Portanto, $x^3 + y^3 = 133$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="val = 7**3 - 3 * 10 * 7\nassert val == 133 and 2**3 + 5**3 == 133\nRESULT = str(val)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="133",
        ),
        # OMIF2-11 (A) — SVG 3
        StagedCandidate(
            candidateId="OMIF2-11", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q12", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="recorte triangular interno em chapa quadrada de precisão",
            question=AuthorQuestionPayload(
                title="Recorte triangular DMN em chapa quadrada de aço",
                statement=(
                    "Sobre uma chapa quadrada $ABCD$ de $12\\text{ cm}$ de lado, um fresador posiciona o furo $M$ "
                    "exatamente na metade do lado $AB$ e o furo $N$ ao longo da aresta $BC$, distante $4\\text{ cm}$ "
                    "do vértice $B$, delimitando a região triangular destacada $DMN$.\n\n"
                    "Quanto mede a superfície do recorte triangular $DMN$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$48\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$52\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$54\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$56\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$60\\text{ cm}^2$"),
                ],
                correctOption="A",
                hint="Subtraia da área do quadrado ($144\\text{ cm}^2$) as áreas dos três triângulos retângulos externos: $DAM$, $MBN$ e $NCD$.",
                authorSolution=(
                    "A área do quadrado $ABCD$ é $12^2 = 144\\text{ cm}^2$. Os três triângulos retângulos que "
                    "cercam $\\triangle DMN$ têm áreas:\n\n"
                    "- $[DAM] = \\frac{12 \\cdot 6}{2} = 36\\text{ cm}^2$;\n"
                    "- $[MBN] = \\frac{6 \\cdot 4}{2} = 12\\text{ cm}^2$;\n"
                    "- $[NCD] = \\frac{12 \\cdot 8}{2} = 48\\text{ cm}^2$.\n\n"
                    "Logo:\n\n"
                    "$$[DMN] = 144 - (36 + 12 + 48) = 144 - 96 = 48\\text{ cm}^2.$$\n\n"
                    "A área pedida é $48\\text{ cm}^2$ (alternativa A)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/quadrado-triangulo-dmn.svg",
                    alt="Quadrado ABCD de lado 12 cm com M ponto médio de AB e N em BC a 4 cm de B, destacando o triângulo DMN.",
                    caption="Recorte triangular DMN na chapa quadrada ABCD.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="area = 12*12 - (12*6//2 + 6*4//2 + 12*8//2)\nassert area == 48\nRESULT = str(area)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="48",
        ),
        # OMIF2-12 (B)
        StagedCandidate(
            candidateId="OMIF2-12", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q13", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="análise de raízes características de circuito de segunda ordem",
            question=AuthorQuestionPayload(
                title="Soma dos quadrados dos inversos das raízes características",
                statement=(
                    "As raízes reais $r$ e $s$ da equação característica $x^2 - 6x + 3 = 0$ governam os modos "
                    "transitórios de um filtro elétrico amortecido. Para estimar a constante de decaimento global, "
                    "o engenheiro calcula a soma $\\dfrac{1}{r^2} + \\dfrac{1}{s^2}$.\n\n"
                    "Assinale a fração correspondente a essa soma."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$3$"),
                    QuestionOption(label="B", text="$\\dfrac{10}{3}$"),
                    QuestionOption(label="C", text="$\\dfrac{11}{3}$"),
                    QuestionOption(label="D", text="$4$"),
                    QuestionOption(label="E", text="$\\dfrac{14}{3}$"),
                ],
                correctOption="B",
                hint="Escreva $\\frac{1}{r^2} + \\frac{1}{s^2} = \\frac{r^2 + s^2}{(rs)^2} = \\frac{(r + s)^2 - 2rs}{(rs)^2}$ e aplique Girard.",
                authorSolution=(
                    "Pelas relações de Girard em $x^2 - 6x + 3 = 0$, temos $r + s = 6$ e $rs = 3$. Então:\n\n"
                    "$$r^2 + s^2 = (r + s)^2 - 2rs = 36 - 6 = 30.$$\n\n"
                    "Logo:\n\n"
                    "$$\\frac{1}{r^2} + \\frac{1}{s^2} = \\frac{r^2 + s^2}{(rs)^2} = \\frac{30}{3^2} = \\frac{30}{9} = \\frac{10}{3}.$$\n\n"
                    "Portanto, o valor exato é $\\frac{10}{3}$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\ns, p = 6, 3\nval = Fraction(s**2 - 2*p, p**2)\nassert val == Fraction(10, 3)\nRESULT = str(val)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="10/3",
        ),
        # OMIF2-13 (C)
        StagedCandidate(
            candidateId="OMIF2-13", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q14", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="inspeção amostral de caixa de fusíveis rápidos e lentos",
            question=AuthorQuestionPayload(
                title="Probabilidade de extrair fusíveis de tipos distintos",
                statement=(
                    "Uma gaveta de manutenção contém $5$ fusíveis de ação rápida e $4$ fusíveis de ação lenta, "
                    "todos com encapsulamento externo indistinguível ao tato. Um técnico retira aleatoriamente "
                    "$2$ fusíveis simultaneamente (sem reposição).\n\n"
                    "Qual é a probabilidade de os dois fusíveis retirados serem de tipos diferentes?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{4}{9}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{2}$"),
                    QuestionOption(label="C", text="$\\dfrac{5}{9}$"),
                    QuestionOption(label="D", text="$\\dfrac{2}{3}$"),
                    QuestionOption(label="E", text="$\\dfrac{7}{9}$"),
                ],
                correctOption="C",
                hint="Divida o número de pares mistos ($5 \\cdot 4$) pelo total de pares possíveis $\\binom{9}{2}$.",
                authorSolution=(
                    "O total de maneiras de escolher $2$ fusíveis entre $9$ é:\n\n"
                    "$$\\binom{9}{2} = \\frac{9 \\cdot 8}{2} = 36.$$\n\n"
                    "O número de pares contendo um fusível rápido e um lento é $5 \\cdot 4 = 20$. Assim:\n\n"
                    "$$P = \\frac{20}{36} = \\frac{5}{9}.$$\n\n"
                    "Portanto, a probabilidade é $\\frac{5}{9}$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport math\np = Fraction(5 * 4, math.comb(9, 2))\nassert p == Fraction(5, 9)\nRESULT = str(p)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="5/9",
        ),
        # OMIF2-14 (D)
        StagedCandidate(
            candidateId="OMIF2-14", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q15", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="recuperação de código de trava numérica de três dígitos",
            question=AuthorQuestionPayload(
                title="Recuperação de código numérico pela inversão de algarismos",
                statement=(
                    "Uma trava de segurança utiliza um código inteiro de três algarismos $N = \\overline{abc}$ "
                    "($a, b, c$ algarismos decimais, com $a \\ge 1$). Sabe-se que:\n\n"
                    "- ao inverter a ordem dos algarismos, obtém-se $\\overline{cba} = N - 396$;\n"
                    "- o algarismo das dezenas supera o das unidades em $1$ unidade ($b = c + 1$);\n"
                    "- a soma dos três algarismos é igual a $14$.\n\n"
                    "Qual é o código $N$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$532$"),
                    QuestionOption(label="B", text="$633$"),
                    QuestionOption(label="C", text="$642$"),
                    QuestionOption(label="D", text="$743$"),
                    QuestionOption(label="E", text="$854$"),
                ],
                correctOption="D",
                hint="Escreva $\\overline{abc} - \\overline{cba} = 99(a - c) = 396$ para achar $a - c$ e substitua em $a + b + c = 14$.",
                authorSolution=(
                    "Expandindo na base $10$:\n\n"
                    "$$(100a + 10b + c) - (100c + 10b + a) = 99(a - c) = 396 \\implies a - c = 4 \\implies a = c + 4.$$\n\n"
                    "Usando $b = c + 1$ e $a + b + c = 14$:\n\n"
                    "$$(c + 4) + (c + 1) + c = 14 \\implies 3c + 5 = 14 \\implies c = 3.$$\n\n"
                    "Logo $b = 4$ e $a = 7$, de modo que $N = 743$ (conferência: $743 - 347 = 396$). Alternativa D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = []\nfor a in range(1, 10):\n    for b in range(10):\n        for c in range(10):\n            n = 100*a + 10*b + c\n            rev = 100*c + 10*b + a\n            if n - rev == 396 and b == c + 1 and a + b + c == 14:\n                sols.append(n)\nassert sols == [743]\nRESULT = str(sols[0])\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="743",
        ),
        # OMIF2-15 (E)
        StagedCandidate(
            candidateId="OMIF2-15", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q16", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="detecção de rajada de bits em canal digital de 5 pulsos",
            question=AuthorQuestionPayload(
                title="Probabilidade de dois pulsos altos consecutivos em cinco bits",
                statement=(
                    "Um gerador aleatório envia uma sequência de $5$ bits independentes, sendo cada bit $0$ ou $1$ "
                    "com igual probabilidade $\\frac{1}{2}$. Um filtro de ruído dispara um alerta sempre que "
                    "aparecem pelo menos dois bits $1$ consecutivos na sequência.\n\n"
                    "Qual é a probabilidade de o filtro disparar o alerta?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{13}{32}$"),
                    QuestionOption(label="B", text="$\\dfrac{15}{32}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{2}$"),
                    QuestionOption(label="D", text="$\\dfrac{9}{16}$"),
                    QuestionOption(label="E", text="$\\dfrac{19}{32}$"),
                ],
                correctOption="E",
                hint="Conte o complemento: sequências de $5$ bits sem nenhum bloco `11` seguem a recorrência de Fibonacci ($a_1 = 2, a_2 = 3, a_n = a_{n-1} + a_{n-2}$).",
                authorSolution=(
                    "Há $2^5 = 32$ sequências equiprováveis de $5$ bits. Contemos o evento complementar (nenhum par `11`). "
                    "Seja $a_n$ o número de sequências binárias de tamanho $n$ sem dois $1$s consecutivos:\n\n"
                    "- $a_1 = 2$ (`0`, `1`);\n"
                    "- $a_2 = 3$ (`00`, `01`, `10`);\n"
                    "- Para $n \\ge 3$, uma sequência válida termina em `0` ($a_{n-1}$ casos) ou em `01` ($a_{n-2}$ casos), logo "
                    "$a_3 = 5$, $a_4 = 8$ e $a_5 = 13$.\n\n"
                    "Portanto, $32 - 13 = 19$ sequências disparam o alerta, e a probabilidade é $\\frac{19}{32}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport itertools\ntot = 0\nhit = 0\nfor bits in itertools.product('01', repeat=5):\n    tot += 1\n    if '11' in ''.join(bits):\n        hit += 1\np = Fraction(hit, tot)\nassert p == Fraction(19, 32)\nRESULT = str(p)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="19/32",
        ),
        # OMIF2-16 (A) — SVG 4
        StagedCandidate(
            candidateId="OMIF2-16", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q17", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="superfície de defletor trapezoidal particionado pelas diagonais",
            question=AuthorQuestionPayload(
                title="Superfície de defletor trapezoidal dividido pelas diagonais",
                statement=(
                    "Um defletor metálico tem formato trapezoidal $ABCD$, com arestas paralelas $AB$ e $CD$, "
                    "e recebe dois reforços diagonais $AC$ e $BD$ que se cruzam em $O$. O levantamento óptico "
                    "registrou $9\\text{ cm}^2$ no setor triangular $AOB$ e $25\\text{ cm}^2$ no setor oposto $COD$.\n\n"
                    "Quantos centímetros quadrados mede a face completa desse defletor?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$64\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$68\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$70\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$72\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$75\\text{ cm}^2$"),
                ],
                correctOption="A",
                hint="Os triângulos $AOB$ e $COD$ são semelhantes; a razão entre suas áreas dá o quadrado da razão $OA/OC$, que também relaciona $[AOD]$ e $[COD]$.",
                authorSolution=(
                    "Como $AB \\parallel CD$, temos $\\triangle AOB \\sim \\triangle COD$. A razão entre suas áreas é "
                    "$\\frac{9}{25} = \\left(\\frac{3}{5}\\right)^2$, logo $\\frac{OA}{OC} = \\frac{OB}{OD} = \\frac{3}{5}$.\n\n"
                    "Os triângulos $AOD$ e $COD$ compartilham a mesma altura relativa à reta $AC$, portanto:\n\n"
                    "$$\\frac{[AOD]}{[COD]} = \\frac{OA}{OC} = \\frac{3}{5} \\implies [AOD] = \\frac{3}{5} \\cdot 25 = 15\\text{ cm}^2.$$\n\n"
                    "Analogamente, $[BOC] = 15\\text{ cm}^2$. Somando as quatro regiões:\n\n"
                    "$$[ABCD] = 9 + 25 + 15 + 15 = 64\\text{ cm}^2.$$\n\n"
                    "Portanto, a área total é $64\\text{ cm}^2$ (alternativa A)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/trapezio-diagonais-areas.svg",
                    alt="Trapézio ABCD com diagonais cruzando-se em O, mostrando áreas 9 cm² em AOB e 25 cm² em COD.",
                    caption="Partição do trapézio ABCD pelas diagonais AC e BD.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ns1, s2 = 9, 25\nslat = math.isqrt(s1 * s2)\ntotal = s1 + s2 + 2 * slat\nassert total == 64\nRESULT = str(total)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="64",
        ),
        # OMIF2-17 (B)
        StagedCandidate(
            candidateId="OMIF2-17", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q18", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="endereçamento modular em tabela hash de 7 compartimentos",
            question=AuthorQuestionPayload(
                title="Endereçamento modular de chave exponencial em tabela hash",
                statement=(
                    "Um controlador de banco de dados distribui registros em $7$ gavetas numeradas de $0$ a $6$, "
                    "alocando cada identificador inteiro $M$ na gaveta correspondente ao resíduo de $M$ módulo $7$. "
                    "Um arquivo recém-indexado recebeu o identificador:\n\n"
                    "$$M = 2^{100} + 3^{100}.$$\n\n"
                    "Que gaveta receberá esse registro?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$6$"),
                    QuestionOption(label="C", text="$0$"),
                    QuestionOption(label="D", text="$2$"),
                    QuestionOption(label="E", text="$4$"),
                ],
                correctOption="B",
                hint="Use $2^3 = 8 \\equiv 1 \\pmod{7}$ e $3^6 \\equiv 1 \\pmod{7}$ (Pequeno Teorema de Fermat).",
                authorSolution=(
                    "Calculamos cada parcela módulo $7$:\n\n"
                    "- Como $2^3 = 8 \\equiv 1 \\pmod{7}$ e $100 = 3 \\cdot 33 + 1$, temos:\n\n"
                    "$$2^{100} = (2^3)^{33} \\cdot 2 \\equiv 1^{33} \\cdot 2 = 2 \\pmod{7}.$$\n\n"
                    "- Pelo Pequeno Teorema de Fermat, $3^6 \\equiv 1 \\pmod{7}$. Como $100 = 6 \\cdot 16 + 4$, segue:\n\n"
                    "$$3^{100} = (3^6)^{16} \\cdot 3^4 \\equiv 1 \\cdot 81 \\equiv 4 \\pmod{7}.$$\n\n"
                    "Somando os restos: $2 + 4 = 6 \\pmod{7}$. Logo, a chave vai para o compartimento $6$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="r = (pow(2, 100, 7) + pow(3, 100, 7)) % 7\nassert r == 6\nRESULT = str(r)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="6",
        ),
        # OMIF2-18 (C)
        StagedCandidate(
            candidateId="OMIF2-18", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q19", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="flange circular circunscrita a suporte triangular 13-14-15",
            question=AuthorQuestionPayload(
                title="Raio da circunferência circunscrita a suporte triangular 13-14-15",
                statement=(
                    "Um suporte estrutural triangular possui lados medindo $13\\text{ cm}$, $14\\text{ cm}$ e "
                    "$15\\text{ cm}$ e deve ser encaixado de forma exata no interior de um anel circular, de modo "
                    "que seus três vértices toquem a circunferência interna do anel.\n\n"
                    "Qual é a medida exata do raio $R$ dessa circunferência circunscrita?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7{,}5\\text{ cm}$"),
                    QuestionOption(label="B", text="$7{,}875\\text{ cm}$"),
                    QuestionOption(label="C", text="$8{,}125\\text{ cm}$"),
                    QuestionOption(label="D", text="$8{,}5\\text{ cm}$"),
                    QuestionOption(label="E", text="$8{,}75\\text{ cm}$"),
                ],
                correctOption="C",
                hint="Calcule primeiro a área $S$ pela fórmula de Heron e aplique $R = \\dfrac{abc}{4S}$.",
                authorSolution=(
                    "O semiperímetro do triângulo é $p = \\frac{13 + 14 + 15}{2} = 21\\text{ cm}$. Pela fórmula de Heron:\n\n"
                    "$$S = \\sqrt{21(21 - 13)(21 - 14)(21 - 15)} = \\sqrt{21 \\cdot 8 \\cdot 7 \\cdot 6} = \\sqrt{7\\,056} = 84\\text{ cm}^2.$$\n\n"
                    "Usando a relação do circunraio $R = \\frac{abc}{4S}$:\n\n"
                    "$$R = \\frac{13 \\cdot 14 \\cdot 15}{4 \\cdot 84} = \\frac{2\\,730}{336} = \\frac{65}{8} = 8{,}125\\text{ cm}.$$\n\n"
                    "Portanto, o raio mede $8{,}125\\text{ cm}$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport math\na, b, c = 13, 14, 15\np = (a + b + c) // 2\nS = math.isqrt(p * (p - a) * (p - b) * (p - c))\nR = Fraction(a * b * c, 4 * S)\nassert S == 84 and R == Fraction(65, 8)\nRESULT = '8,125'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="8,125",
        ),
        # OMIF2-19 (D)
        StagedCandidate(
            candidateId="OMIF2-19", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q20", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="geração de credenciais pares de 4 dígitos em CNC",
            question=AuthorQuestionPayload(
                title="Credenciais pares sem repetição para painel de usinagem",
                statement=(
                    "O teclado reduzido de um centro de usinagem dispõe apenas das teclas numéricas $1, 2, 3, 4, 5$ "
                    "e $6$. Cada credencial de técnico é formada digitando quatro teclas sem repetir nenhuma, "
                    "gerando um inteiro par estritamente superior a $3\\,000$.\n\n"
                    "Quantas credenciais válidas podem ser cadastradas nesse equipamento?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$84$"),
                    QuestionOption(label="B", text="$96$"),
                    QuestionOption(label="C", text="$108$"),
                    QuestionOption(label="D", text="$120$"),
                    QuestionOption(label="E", text="$144$"),
                ],
                correctOption="D",
                hint="Separe em dois casos conforme o último algarismo: (i) termina em $2$ ou (ii) termina em $4$ ou $6$, pois $4$ e $6$ também podem ocupar o primeiro dígito.",
                authorSolution=(
                    "Para que o código seja maior que $3\\,000$, o primeiro algarismo pertence a $\\{3, 4, 5, 6\\}$; "
                    "para ser par, o último pertence a $\\{2, 4, 6\\}$. Dividimos em dois casos disjuntos:\n\n"
                    "- **Caso 1 (termina em $2$):** há $1$ escolha para as unidades, $4$ escolhas para o primeiro "
                    "algarismo ($3, 4, 5$ ou $6$) e $4 \\cdot 3 = 12$ escolhas para os dois dígitos centrais: "
                    "$1 \\cdot 4 \\cdot 4 \\cdot 3 = 48$ códigos.\n"
                    "- **Caso 2 (termina em $4$ ou $6$):** há $2$ escolhas para as unidades, restam $3$ escolhas em "
                    "$\\{3, 4, 5, 6\\}$ para o primeiro algarismo e $4 \\cdot 3 = 12$ para os centrais: "
                    "$2 \\cdot 3 \\cdot 4 \\cdot 3 = 72$ códigos.\n\n"
                    "Somando os dois casos: $48 + 72 = 120$ códigos (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import itertools\ncnt = sum(1 for p in itertools.permutations([1,2,3,4,5,6], 4) if p[0] >= 3 and p[3] % 2 == 0)\nassert cnt == 120\nRESULT = str(cnt)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="120",
        ),
        # OMIF2-20 (E)
        StagedCandidate(
            candidateId="OMIF2-20", officialRefId="omif:2025:1ª Fase:Ensino Médio Técnico:Q21", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="soma telescópica de atenuação em cascata de 24 estágios",
            question=AuthorQuestionPayload(
                title="Ganho acumulado em cascata de vinte e quatro estágios",
                statement=(
                    "Em um modelo de atenuação em cascata composto por $24$ estágios em série, o ganho líquido "
                    "acumulado é descrito pela soma:\n\n"
                    "$$S = \\frac{1}{\\sqrt{2} + \\sqrt{1}} + \\frac{1}{\\sqrt{3} + \\sqrt{2}} + "
                    "\\frac{1}{\\sqrt{4} + \\sqrt{3}} + \\dots + \\frac{1}{\\sqrt{25} + \\sqrt{24}}.$$\n\n"
                    "A quanto corresponde o ganho líquido $S$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$2$"),
                    QuestionOption(label="B", text="$\\sqrt{6}$"),
                    QuestionOption(label="C", text="$3$"),
                    QuestionOption(label="D", text="$\\sqrt{15}$"),
                    QuestionOption(label="E", text="$4$"),
                ],
                correctOption="E",
                hint="Racionalize o termo geral multiplicando numerador e denominador por $\\sqrt{k + 1} - \\sqrt{k}$.",
                authorSolution=(
                    "Para cada inteiro $k \\ge 1$, racionalizando o denominador:\n\n"
                    "$$\\frac{1}{\\sqrt{k + 1} + \\sqrt{k}} = \\frac{\\sqrt{k + 1} - \\sqrt{k}}{(k + 1) - k} = \\sqrt{k + 1} - \\sqrt{k}.$$\n\n"
                    "Somando de $k = 1$ até $k = 24$, os termos intermediários cancelam-se em cascata:\n\n"
                    "$$S = (\\sqrt{2} - \\sqrt{1}) + (\\sqrt{3} - \\sqrt{2}) + \\dots + (\\sqrt{25} - \\sqrt{24}) = \\sqrt{25} - \\sqrt{1} = 5 - 1 = 4.$$\n\n"
                    "Portanto, $S = 4$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\ns = sum(sp.radsimp(1 / (sp.sqrt(k + 1) + sp.sqrt(k))) for k in range(1, 25))\nassert s == 4\nRESULT = '4'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="4",
        ),
        # OMIF2-21 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF2-21", officialRefId="omif:2025:2ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="gravação a laser de etiquetas de inventário de 1 a 150",
            question=AuthorQuestionPayload(
                title="Contagem de algarismos na gravação sequencial de etiquetas",
                statement=(
                    "Um laboratório de metrologia grava a laser placas de inventário numeradas consecutivamente "
                    "de $1$ até $150$, sem zeros à esquerda.\n\n"
                    "(a) Determine o número total de algarismos gravados ao longo de todas as $150$ placas.\n"
                    "(b) Quantas vezes o algarismo $5$ aparece gravado nesse conjunto de placas?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="No item (a), separe os números de $1$, $2$ e $3$ algarismos. No item (b), conte separadamente quantas vezes o $5$ aparece na casa das unidades e na casa das dezenas.",
                authorSolution=(
                    "Item (a): Separando por quantidade de algarismos:\n\n"
                    "- De $1$ a $9$: $9$ números $\\times 1 = 9$ algarismos.\n"
                    "- De $10$ a $99$: $90$ números $\\times 2 = 180$ algarismos.\n"
                    "- De $100$ a $150$: $150 - 100 + 1 = 51$ números $\\times 3 = 153$ algarismos.\n\n"
                    "Total de algarismos gravados: $9 + 180 + 153 = 342$.\n\n"
                    "Item (b): Contamos o algarismo $5$ posição por posição:\n\n"
                    "- Nas unidades: $5, 15, 25, \\dots, 145$, totalizando $15$ ocorrências.\n"
                    "- Nas dezenas: de $50$ a $59$ ($10$ ocorrências) e o número $150$ ($1$ ocorrência), somando $11$ ocorrências.\n"
                    "- Nas centenas: $0$ ocorrências (o maior número é $150$).\n\n"
                    "Portanto, o algarismo $5$ aparece $15 + 11 = 26$ vezes."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="s = ''.join(str(k) for k in range(1, 151))\nassert len(s) == 342 and s.count('5') == 26\nRESULT = '342; 26'\n",
            proofExpectedAnswer="342; 26",
        ),
        # OMIF2-22 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF2-22", officialRefId="omif:2025:2ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="programação de disco indexador CNC com 720 posições",
            question=AuthorQuestionPayload(
                title="Divisores positivos e múltiplos de 6 em disco indexador",
                statement=(
                    "Um disco indexador CNC possui exatamente $720$ posições angulares igualmente espaçadas ao "
                    "redor da circunferência. Para programar passos regulares de furação, um operador precisa "
                    "analisar os divisores positivos de $720$.\n\n"
                    "(a) Determine a quantidade total de divisores inteiros positivos de $720$.\n"
                    "(b) Quantos desses divisores positivos são simultaneamente múltiplos de $6$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="dissertativa",
                options=[], correctOption="",
                hint="Fatore $720 = 2^4 \\cdot 3^2 \\cdot 5^1$. Para ser múltiplo de $6$, o divisor precisa conter ao menos um fator $2$ e ao menos um fator $3$.",
                authorSolution=(
                    "Item (a): A fatoração prima de $720$ é:\n\n"
                    "$$720 = 2^4 \\cdot 3^2 \\cdot 5^1.$$\n\n"
                    "Todo divisor positivo tem a forma $2^a \\cdot 3^b \\cdot 5^c$ com $a \\in \\{0,1,2,3,4\\}$ "
                    "($5$ opções), $b \\in \\{0,1,2\\}$ ($3$ opções) e $c \\in \\{0,1\\}$ ($2$ opções). Pelo princípio "
                    "multiplicativo, existem $5 \\cdot 3 \\cdot 2 = 30$ divisores positivos.\n\n"
                    "Item (b): Para que o divisor seja múltiplo de $6 = 2 \\cdot 3$, devemos ter $a \\ge 1$ "
                    "($a \\in \\{1,2,3,4\\}$, $4$ opções), $b \\ge 1$ ($b \\in \\{1,2\\}$, $2$ opções) e $c \\in \\{0,1\\}$ "
                    "($2$ opções). Logo, há $4 \\cdot 2 \\cdot 2 = 16$ divisores positivos múltiplos de $6$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="divs = [d for d in range(1, 721) if 720 % d == 0]\nm6 = [d for d in divs if d % 6 == 0]\nassert len(divs) == 30 and len(m6) == 16\nRESULT = '30; 16'\n",
            proofExpectedAnswer="30; 16",
        ),
        # OMIF2-23 (Dissertativa) — SVG 5
        StagedCandidate(
            candidateId="OMIF2-23", officialRefId="omif:2025:2ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="partição de treliça triangular com travessa paralela à base",
            question=AuthorQuestionPayload(
                title="Semelhança e áreas em treliça triangular com travessa paralela",
                statement=(
                    "O triângulo $ABC$ representa uma treliça metálica cuja superfície total mede $108\\text{ cm}^2$. "
                    "Uma travessa $DE$ é soldada paralelamente à base $BC$, com $D \\in AB$ e $E \\in AC$, "
                    "particionando o segmento $AB$ na proporção $\\frac{AD}{DB} = 2$. No ponto central $F$ da base "
                    "$BC$, fixa-se um apoio articulado ligado a $D$ e a $E$, formando a região destacada $DEF$.\n\n"
                    "(a) Calcule as medidas de superfície do triângulo $ADE$ e do trapézio $DBCE$.\n"
                    "(b) Obtenha a medida de superfície da região triangular $DEF$, justificando cada passagem."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="A razão de semelhança de $\\triangle ADE$ para $\\triangle ABC$ é $AD/AB = 2/3$. Para $\\triangle DEF$, compare sua base $DE$ e sua altura com $BC$ e a altura total $h$.",
                authorSolution=(
                    "Item (a): Como $\\frac{AD}{DB} = 2$, temos $\\frac{AD}{AB} = \\frac{2}{3}$. Sendo $DE \\parallel BC$, "
                    "os triângulos $ADE$ e $ABC$ são semelhantes com razão linear $k = \\frac{2}{3}$. Logo, a razão "
                    "entre suas áreas é $k^2 = \\frac{4}{9}$:\n\n"
                    "$$[ADE] = \\frac{4}{9} \\cdot 108 = 48\\text{ cm}^2.$$\n\n"
                    "A área do trapézio complementar é:\n\n"
                    "$$[DBCE] = 108 - 48 = 60\\text{ cm}^2.$$\n\n"
                    "Item (b): Seja $b = BC$ e seja $h$ a altura do triângulo $ABC$ relativa à base $BC$, de modo que "
                    "$\\frac{bh}{2} = 108$. Pela semelhança, $DE = \\frac{2}{3}b$, e a distância entre as retas "
                    "paralelas $DE$ e $BC$ é $h' = h - \\frac{2}{3}h = \\frac{1}{3}h$.\n\n"
                    "Como $F$ pertence à reta $BC$, a altura do triângulo $DEF$ relativa à base $DE$ mede exatamente "
                    "$h' = \\frac{1}{3}h$ (inclusive, independe da posição de $F$ sobre $BC$). Portanto:\n\n"
                    "$$[DEF] = \\frac{DE \\cdot h'}{2} = \\frac{\\left(\\frac{2}{3}b\\right)\\left(\\frac{1}{3}h\\right)}{2} = "
                    "\\frac{2}{9} \\cdot \\frac{bh}{2} = \\frac{2}{9} \\cdot 108 = 24\\text{ cm}^2.$$"
                ),
                figure=QuestionFigure(
                    url="/figures/omif/triangulo-paralela-ponto-medio.svg",
                    alt="Triângulo ABC com segmento DE paralelo à base BC na razão AD para DB igual a 2 para 1, e ponto médio F na base BC destacando o triângulo DEF.",
                    caption="Treliça triangular ABC com travessa paralela DE e apoio médio F.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\narea_abc = 108\narea_ade = Fraction(4, 9) * area_abc\narea_trap = area_abc - area_ade\narea_def = Fraction(2, 9) * area_abc\nassert area_ade == 48 and area_trap == 60 and area_def == 24\nRESULT = '48; 60; 24'\n",
            proofExpectedAnswer="48; 60; 24",
        ),
        # OMIF2-24 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF2-24", officialRefId="omif:2025:2ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="alocação de módulos 1x2 em placa quadrada 6x6 com cantos recortados",
            question=AuthorQuestionPayload(
                title="Invariante de coloração em matriz 6×6 com cantos recortados",
                statement=(
                    "Uma placa de prototipagem consiste em uma grade quadrada $6 \\times 6$ de células unitárias "
                    "($36$ células no total), da qual foram recortadas exatamente duas células situadas em cantos "
                    "diagonalmente opostos, restando $34$ células utilizáveis. Deseja-se encaixar módulos retangulares "
                    "$1 \\times 2$ (sem sobreposição e inteiramente contidos nas células utilizáveis).\n\n"
                    "(a) Demonstre ser impossível cobrir integralmente as $34$ células disponíveis com $17$ módulos $1 \\times 2$.\n"
                    "(b) Estabeleça o teto máximo de módulos $1 \\times 2$ acomodáveis nessa placa e exiba "
                    "explicitamente um layout válido."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Pinte a grade $6 \\times 6$ alternadamente como um tabuleiro de xadrez (preto e branco). Qual é a cor dos dois cantos diagonalmente opostos?",
                authorSolution=(
                    "Item (a): Numeramos cada célula por suas coordenadas $(i, j)$ com $1 \\le i, j \\le 6$ e pintamos "
                    "a célula de preta se $i + j$ for par e de branca se $i + j$ for ímpar. Na grade $6 \\times 6$ "
                    "completa há $18$ células pretas e $18$ brancas.\n\n"
                    "Dois cantos diagonalmente opostos — por exemplo, $(1, 1)$ e $(6, 6)$ — possuem ambos $i + j$ par "
                    "(soma $2$ e soma $12$), sendo portanto ambos pretos. Ao removê-los, restam $16$ células pretas e "
                    "$18$ células brancas.\n\n"
                    "Como todo módulo $1 \\times 2$ cobre exatamente uma célula preta e uma branca, $17$ módulos "
                    "precisariam cobrir $17$ pretas e $17$ brancas, o que é impossível pois só há $16$ células pretas.\n\n"
                    "Item (b): Pelo argumento anterior, o número máximo de módulos é no máximo $16$ (limitado pelas "
                    "$16$ células pretas). Esse valor é atingível: retirando $(1,1)$ e $(6,6)$, podemos cobrir:\n\n"
                    "- na linha $1$, os pares $(1,2)-(1,3)$ e $(1,4)-(1,5)$ ($2$ módulos), sobrando a branca $(1,6)$;\n"
                    "- nas linhas $2, 3, 4$ e $5$, três módulos horizontais em cada linha ($4 \\times 3 = 12$ módulos);\n"
                    "- na linha $6$, os pares $(6,2)-(6,3)$ e $(6,4)-(6,5)$ ($2$ módulos), sobrando a branca $(6,1)$.\n\n"
                    "Total: $2 + 12 + 2 = 16$ módulos $1 \\times 2$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="cells = [(i, j) for i in range(1, 7) for j in range(1, 7) if (i, j) not in {(1, 1), (6, 6)}]\nblacks = sum(1 for i, j in cells if (i + j) % 2 == 0)\nwhites = sum(1 for i, j in cells if (i + j) % 2 == 1)\nassert len(cells) == 34 and blacks == 16 and whites == 18\nRESULT = '16'\n",
            proofExpectedAnswer="16",
        ),
        # OMIF2-25 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF2-25", officialRefId="omif:2025:2ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="rotina recursiva de alocação de buffer em sistema embarcado",
            question=AuthorQuestionPayload(
                title="Solução fechada de recorrência linear em alocação de buffer",
                statement=(
                    "Um sistema embarcado atualiza o tamanho $x_n$ (em blocos de memória) de um buffer a cada "
                    "ciclo $n \\ge 1$ segundo a regra recursiva:\n\n"
                    "$$x_1 = 5 \\quad \\text{e} \\quad x_{n+1} = 2x_n - 3 \\quad \\text{para todo } n \\ge 1.$$\n\n"
                    "(a) Definindo a sequência auxiliar $y_n = x_n - 3$, demonstre que $(y_n)_{n \\ge 1}$ é uma "
                    "progressão geométrica e deduza uma fórmula fechada para $x_n$ em função de $n$.\n"
                    "(b) Calcule o valor exato de $x_8$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Subtraia $3$ dos dois lados de $x_{n+1} = 2x_n - 3$ e coloque $2$ em evidência no lado direito.",
                authorSolution=(
                    "Item (a): Subtraindo $3$ de ambos os membros da recorrência:\n\n"
                    "$$x_{n+1} - 3 = 2x_n - 6 = 2(x_n - 3).$$\n\n"
                    "Como $y_n = x_n - 3$, obtemos $y_{n+1} = 2y_n$ para todo $n \\ge 1$, com primeiro termo "
                    "$y_1 = x_1 - 3 = 5 - 3 = 2$. Logo, $(y_n)$ é uma progressão geométrica de razão $2$ e termo geral:\n\n"
                    "$$y_n = y_1 \\cdot 2^{n-1} = 2 \\cdot 2^{n-1} = 2^n.$$\n\n"
                    "Voltando para $x_n = y_n + 3$, concluímos que:\n\n"
                    "$$x_n = 2^n + 3 \\quad (\\text{para todo } n \\ge 1).$$\n\n"
                    "Item (b): Substituindo $n = 8$:\n\n"
                    "$$x_8 = 2^8 + 3 = 256 + 3 = 259.$$"
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="x = {1: 5}\nfor n in range(1, 10):\n    x[n + 1] = 2 * x[n] - 3\nfor n in range(1, 11):\n    assert x[n] == 2**n + 3\nassert x[8] == 259\nRESULT = str(x[8])\n",
            proofExpectedAnswer="259",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "omif/placa-cinco-modulos.svg": build_svg_placa_cinco_modulos(),
        "omif/discos-estojo-retangular.svg": build_svg_discos_estojo_retangular(),
        "omif/quadrado-triangulo-dmn.svg": build_svg_quadrado_triangulo_dmn(),
        "omif/trapezio-diagonais-areas.svg": build_svg_trapezio_diagonais_areas(),
        "omif/triangulo-paralela-ponto-medio.svg": build_svg_triangulo_paralela_ponto_medio(),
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
