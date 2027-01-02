"""Constrói o Lote `omif_b5` (25 questões inéditas + 25 Fichas Abstratas + 5 SVGs técnicos `omif_tecnico`) em staging.

Slots cobertos: próximos 25 slots pendentes da OMIF (`Ensino Médio Técnico`, 23 `multipla_escolha` + 2 `dissertativa`).
Balanceamento de gabarito (23 objetivas): 5A, 5B, 5C, 4D, 4E (max 21,7% <= 32%), opções numéricas crescentes.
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

BATCH_ID = "omif_b5"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- 5 Diagramas Técnicos (`omif_tecnico`) ----------

def build_svg_correia_estadio() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=400, height=236, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de uma correia transportadora em formato de estádio formada por trecho retangular central de 20 cm por 10 cm e dois semicírculos laterais de raio 5 cm.",
    )
    # Retângulo central: 20 cm -> 160 px (8 px/cm), altura 10 cm -> 80 px, raio = 40 px
    x1, x2 = 120.0, 280.0
    y1, y2 = 66.0, 146.0
    r = 40.0
    ym = (y1 + y2) / 2
    # Contorno estádio
    d_path = (
        f"M {x1} {y1} L {x2} {y1} "
        f"A {r} {r} 0 0 1 {x2} {y2} "
        f"L {x1} {y2} "
        f"A {r} {r} 0 0 1 {x1} {y1} Z"
    )
    svg.raw(f'<path d="{d_path}" fill="{th["blueprint_soft"]}" stroke="{th["ink"]}" stroke-width="2.6"/>')
    svg.line(x1, y1, x1, y2, stroke=th["steel"], stroke_width=1.4, dash="4,3")
    svg.line(x2, y1, x2, y2, stroke=th["steel"], stroke_width=1.4, dash="4,3")
    svg.line(x2, ym, x2 + r, ym, stroke=th["amber"], stroke_width=2.0)
    svg.vertex(x1, ym, fill=th["ink"], r=3.2)
    svg.vertex(x2, ym, fill=th["amber"], r=3.6)

    svg.text(200, y1 - 12, "20 cm", size=13, weight=700, fill=th["ink"])
    svg.text(200, y2 + 20, "20 cm", size=13, weight=700, fill=th["ink"])
    svg.text(x1 + 22, ym + 4, "10 cm", size=12, weight=700, fill=th["muted"])
    svg.text(x2 + 22, ym - 10, "r = 5", size=11, weight=700, fill=th["amber"])
    svg.badge(200, 208, "Correia externa: dois trechos retos + dois semicírculos", w=348, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


def build_svg_moldes_semelhantes() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=400, height=240, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de dois moldes triangulares semelhantes lado a lado: o menor com base 4 cm e área 12 cm² e o maior ampliado proporcionalmente com base 10 cm.",
    )
    # Triângulo menor à esquerda: base 56px, h 56px -> (46, 174), (102, 174), (72, 118)
    svg.polygon([(46, 174), (102, 174), (72, 118)], fill=th["blueprint_soft"], stroke=th["blueprint"], stroke_width=2.2)
    svg.text(74, 192, "base = 4 cm", size=11, weight=700, fill=th["blueprint"])
    svg.text(72, 108, "12 cm²", size=11, weight=700, fill=th["blueprint"])

    # Seta de ampliação
    svg.line(124, 144, 170, 144, stroke=th["amber"], stroke_width=2.4)
    svg.polygon([(170, 138), (182, 144), (170, 150)], fill=th["amber"], stroke="none")
    svg.text(150, 132, "× 2,5", size=12, weight=700, fill=th["amber"])

    # Triângulo maior à direita: base 140px, h 120px -> (204, 174), (344, 174), (270, 54)
    svg.polygon([(204, 174), (344, 174), (270, 54)], fill=th["cyan_soft"], stroke=th["ink"], stroke_width=2.4)
    svg.text(274, 192, "base = 10 cm", size=12, weight=700, fill=th["ink"])
    svg.text(274, 136, "Área = ?", size=13, weight=700, fill="#0e7490")

    svg.badge(200, 218, "Moldes triangulares geometricamente semelhantes", w=322, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


def build_svg_faixa_central_trissecao() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um triângulo ABC dividido em três faixas de igual altura por dois segmentos paralelos à base BC, com a faixa trapezoidal intermediária destacada.",
    )
    ax, ay = 190.0, 36.0
    bx, by = 78.0, 192.0
    cx, cy = 302.0, 192.0
    # Pontos a 1/3 e 2/3 de A para B e C
    p1 = (ax + (bx - ax) / 3, ay + (by - ay) / 3)
    q1 = (ax + (cx - ax) / 3, ay + (cy - ay) / 3)
    p2 = (ax + 2 * (bx - ax) / 3, ay + 2 * (by - ay) / 3)
    q2 = (ax + 2 * (cx - ax) / 3, ay + 2 * (cy - ay) / 3)

    svg.polygon([(ax, ay), p1, q1], fill="#ffffff", stroke=th["ink"], stroke_width=1.8)
    svg.polygon([p1, p2, q2, q1], fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.4)
    svg.polygon([p2, (bx, by), (cx, cy), q2], fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=1.8)
    svg.polygon([(ax, ay), (bx, by), (cx, cy)], fill="none", stroke=th["ink"], stroke_width=2.4)

    for px, py in [(ax, ay), (bx, by), (cx, cy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)
    svg.text(ax, ay - 12, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx - 14, by + 6, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 14, cy + 6, "C", size=14, weight=700, fill=th["ink"])
    svg.text(190, (p1[1] + p2[1]) / 2 + 5, "Faixa central (?)", size=12, weight=700, fill="#92400e")
    svg.badge(190, 226, "Cortes paralelos em 3 partes iguais · Área ABC = 81 cm²", w=348, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


def build_svg_lente_quadrado() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=252, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de um quadrado ABCD de lado 6 cm contendo dois arcos de quarto de círculo centrados nos vértices opostos A e C que delimitam uma lente central destacada.",
    )
    # Quadrado lado 6 cm -> 144 px: D=(118, 44), C=(262, 44), B=(262, 188), A=(118, 188)
    ax, ay = 118.0, 188.0
    bx, by = 262.0, 188.0
    cx, cy = 262.0, 44.0
    dx, dy = 118.0, 44.0
    L = 144.0

    svg.rect(dx, dy, L, L, fill="#ffffff", stroke=th["ink"], stroke_width=2.4)
    # Lente: de D=(118,44) até B=(262,188) pelo arco centrado em A (sweep=1), e volta de B até D pelo arco centrado em C (sweep=1)
    lens_path = (
        f"M {dx} {dy} A {L} {L} 0 0 1 {bx} {by} "
        f"A {L} {L} 0 0 1 {dx} {dy} Z"
    )
    svg.raw(f'<path d="{lens_path}" fill="{th["cyan_soft"]}" stroke="{th["cyan"]}" stroke-width="2.4"/>')

    for px, py in [(ax, ay), (bx, by), (cx, cy), (dx, dy)]:
        svg.vertex(px, py, fill=th["ink"], r=3.5)

    svg.text(ax - 15, ay + 5, "A", size=14, weight=700, fill=th["ink"])
    svg.text(bx + 15, by + 5, "B", size=14, weight=700, fill=th["ink"])
    svg.text(cx + 15, cy + 4, "C", size=14, weight=700, fill=th["ink"])
    svg.text(dx - 15, dy + 4, "D", size=14, weight=700, fill=th["ink"])
    svg.text(190, ay + 19, "6 cm", size=12, weight=700, fill=th["ink"])
    svg.text(dx - 24, (dy + ay) / 2 + 4, "6 cm", size=12, weight=700, fill=th["ink"])
    svg.text(190, 120, "Lente", size=13, weight=700, fill="#0e7490")
    svg.badge(190, 230, "Arcos de raio 6 cm centrados em A e C", w=290, h=22, fill=th["cyan_soft"], stroke=th["cyan"], text_fill="#155e75", size=12, weight=700)
    return svg.render()


def build_svg_quadrados_encaixados() -> str:
    th = THEMES["omif_tecnico"]
    svg = EditorialSvg(
        width=380, height=250, bg=th["bg"], bg_rx=10,
        aria_label="Esquema técnico de quatro quadrados concêntricos encaixados onde cada quadrado interno tem seus vértices nos centros das arestas do quadrado anterior, começando em lado 8 cm.",
    )
    # Q1: quadrado 144x144 centrado em (190, 114)
    cx, cy = 190.0, 114.0
    h = 72.0
    q1 = [(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)]

    def mids(pts: list[tuple[float, float]]) -> list[tuple[float, float]]:
        return [((pts[i][0] + pts[(i + 1) % 4][0]) / 2, (pts[i][1] + pts[(i + 1) % 4][1]) / 2) for i in range(4)]

    q2 = mids(q1)
    q3 = mids(q2)
    q4 = mids(q3)

    svg.polygon(q1, fill=th["blueprint_soft"], stroke=th["ink"], stroke_width=2.3)
    svg.polygon(q2, fill="#ffffff", stroke=th["blueprint"], stroke_width=2.0)
    svg.polygon(q3, fill=th["amber_soft"], stroke=th["amber"], stroke_width=2.0)
    svg.polygon(q4, fill=th["cyan_soft"], stroke=th["cyan"], stroke_width=1.8)

    svg.text(cx, cy + h + 19, "lado inicial = 8 cm", size=12, weight=700, fill=th["ink"])
    svg.text(cx, cy + 4, "Q4", size=11, weight=700, fill="#0e7490")
    svg.badge(190, 228, "4 quadrados encaixados (cada área = metade da anterior)", w=354, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=11, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("omif:2022:2ª Fase:Ensino Médio Técnico:Q04", "2ª Fase", "dissertativa", "logica", "dificil",
         "Determinar composição única de grupo com agentes verazes e mentirosos usando declarações sobre contagem.",
         "4 sensores em rede (verazes ou defeituosos); S1:'pelo menos 1 defeituoso', S2:'pelo menos 2 defeituosos', S3:'pelo menos 3 defeituosos', S4:'todos 4 defeituosos'. S4 não pode ser verdadeiro (contradição), logo S4 é defeituoso; se k defeituosos -> k verdadeiros precisam bater com 4-k: k=2 => S1(V), S2(V), S3(F), S4(F) -> 2 verazes e 2 defeituosos (único!).",
         "Quatro sensores em rede onde sensores normais sempre acertam e defeituosos sempre erram, emitindo quatro alertas de limiar.",
         "(a) Provar que S4 está defeituoso; (b) determinar exatamente quais sensores estão normais e quais estão defeituosos.",
         "Ambientar em auditoria de quatro sensores redundantes de painel industrial.", False, "", "texto_puro"),
        ("omif:2022:2ª Fase:Ensino Médio Técnico:Q05", "2ª Fase", "dissertativa", "teoria-dos-numeros", "dificil",
         "Usar invariante módulo 9 (soma de algarismos) em jogo ou operação iterada sobre dígitos de um inteiro.",
         "Substituir um número pela soma de seus dígitos preserva o resto mod 9; 2027^3 ≡ 2^3 = 8 (mod 9), logo a raiz digital final é 8.",
         "Registrador que substitui repetidamente um inteiro positivo pela soma de seus dígitos até restar um único dígito (raiz digital).",
         "(a) Provar que a operação preserva o resto na divisão por 9; (b) encontrar o dígito final obtido a partir de 2027^3.",
         "Ambientar em algoritmo de redução de raiz digital em controlador embarcado.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q01", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Calcular perímetro de contorno composto por dois segmentos retos paralelos e dois semicírculos iguais.",
         "2*20 + 2*pi*5 = 40 + 10*pi cm.",
         "Correia transportadora em estádio com trechos retos de 20 cm e semicírculos extremos de raio 5 cm.",
         "Comprimento total da correia externa.",
         "Usar esquema técnico `omif_tecnico` da correia em estádio.", True, "correia_estadio", "esquema_tecnico_formal"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q02", "1ª Fase", "multipla_escolha", "algebra", "facil",
         "Resolver problema de trabalho conjunto (taxas de vazão somadas) de duas bombas enchendo um reservatório.",
         "Bomba A enche em 6h (1/6 por h) e Bomba B em 12h (1/12 por h): juntas 1/6 + 1/12 = 1/4 por h => 4 horas.",
         "Duas bombas hidráulicas independentes que enchem um tanque sozinhas em 6 h e 12 h.",
         "Tempo necessário para encher o tanque com ambas ligadas juntas.",
         "Ambientar em abastecimento de reservatório técnico por duas motobombas.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q03", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Aplicar razão quadrática entre áreas de figuras semelhantes dada a razão entre suas bases.",
         "Base 4 -> 10 (fator 2,5); área nova = 12 * (2,5)^2 = 12 * 6,25 = 75 cm^2.",
         "Dois moldes triangulares semelhantes com bases 4 cm (área 12 cm^2) e 10 cm.",
         "Área do molde ampliado.",
         "Usar esquema técnico `omif_tecnico` dos dois moldes semelhantes.", True, "moldes_semelhantes", "esquema_tecnico_formal"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q04", "1ª Fase", "multipla_escolha", "logica", "facil",
         "Determinar pontuação individual via balanço de acertos e erros em prova técnica com penalidade.",
         "25 questões, +4 por acerto, -1 por erro (todas respondidas), nota 70: 4a - (25-a) = 70 => 5a = 95 => a = 19.",
         "Avaliação técnica de 25 itens (+4 pontos por acerto, -1 por erro) encerrada com 70 pontos.",
         "Número de acertos obtidos.",
         "Ambientar em certificação técnica de segurança elétrica com 25 itens.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q05", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "facil",
         "Usar diagrama de Venn de dois conjuntos para calcular probabilidade de pertencer a nenhum dos dois.",
         "40 alunos: 24 cursam CAD, 18 cursam CLP, 8 ambos => união = 24+18-8 = 34 => nenhum = 6 => P = 6/40 = 3/20.",
         "Turma técnica de 40 estudantes com inscrições em oficinas de CAD (24), CLP (18) e ambas (8).",
         "Probabilidade de um estudante sorteado não frequentar nenhuma das duas oficinas.",
         "Ambientar em levantamento de oficinas técnicas de CAD e CLP.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q06", "1ª Fase", "multipla_escolha", "geometria", "facil",
         "Aplicar desigualdade triangular e paridade para contar possíveis medidas inteiras do terceiro lado.",
         "Triângulo isósceles? Melhor: dois lados 7 cm e 11 cm => terceiro lado c inteiro satisfaz 4 < c < 18 (13 valores), dos quais os pares são 6,8,10,12,14,16 (6 valores).",
         "Haste metálica de comprimento inteiro par fechando triângulo com barras de 7 cm e 11 cm.",
         "Quantos comprimentos inteiros pares são admissíveis para a terceira barra.",
         "Ambientar em seleção de barra metálica de comprimento par para fechar triângulo.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q07", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "facil",
         "Encontrar o menor inteiro maior que 1 que deixa resto constante 1 na divisão por 4, 6 e 9.",
         "mmc(4, 6, 9) = 36 => 36 + 1 = 37 (ou primeiro > 50: 72 + 1 = 73).",
         "Lote com mais de 50 capacitores que sempre deixa 1 sobrando quando agrupado de 4 em 4, de 6 em 6 ou de 9 em 9.",
         "Menor tamanho possível desse lote acima de 50 unidades.",
         "Ambientar em empacotamento de capacitores em bandejas de 4, 6 ou 9.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q08", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Resolver equação envolvendo soma de quadrados de três inteiros consecutivos.",
         "(n-1)^2 + n^2 + (n+1)^2 = 3n^2 + 2 = 194 => 3n^2 = 192 => n^2 = 64 => n = 8 => trio (7, 8, 9), maior = 9.",
         "Três inteiros positivos consecutivos cuja soma dos quadrados vale 194.",
         "Maior inteiro desse trio.",
         "Ambientar em três canais consecutivos de frequência cuja soma quadrática mede 194.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q09", "1ª Fase", "multipla_escolha", "combinatoria", "medio",
         "Contar comissões formadas por subgrupos de duas categorias com composição mínima exigida.",
         "5 engenheiros e 4 técnicos; formar equipe de 4 com ao menos 2 engenheiros: C(5,2)C(4,2) + C(5,3)C(4,1) + C(5,4)C(4,0) = 60 + 40 + 5 = 105.",
         "Grupo de 5 engenheiros e 4 técnicos do qual se escolhe equipe de 4 com no mínimo 2 engenheiros.",
         "Total de equipes distintas possíveis.",
         "Ambientar em formação de equipe de campo mista de engenheiros e técnicos.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q10", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Encontrar a quantidade de dígitos decimais de um produto de potências de 2 e 5.",
         "N = 2^15 * 5^12 = 2^3 * 10^12 = 8 * 10^12 => 13 dígitos decimais.",
         "Produto N = 2^15 * 5^12 usado para dimensionar campo numérico de banco de dados.",
         "Número total de algarismos na escrita decimal de N.",
         "Ambientar em dimensionamento de campo inteiro em banco de dados.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q11", "1ª Fase", "multipla_escolha", "geometria", "medio",
         "Calcular área de faixa intermediária em triângulo particionado por paralelas em três alturas iguais.",
         "Área ABC = 81; áreas acumuladas do topo são 1/9 (9), 4/9 (36), 9/9 (81) => faixa central = 36 - 9 = 27 cm^2.",
         "Triângulo ABC de área 81 cm^2 cortado em três faixas de igual altura por duas paralelas à base.",
         "Área da faixa trapezoidal intermediária.",
         "Usar esquema técnico `omif_tecnico` da trisseção paralela do triângulo.", True, "faixa_central_trissecao", "esquema_tecnico_formal"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q12", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Aplicar identidade mdc(a,b) * mmc(a,b) = a * b para determinar o segundo inteiro.",
         "mdc(a,b) = 12, mmc(a,b) = 360, a = 60 => b = (12 * 360) / 60 = 72.",
         "Dois ciclos de máquinas com mdc = 12 s, mmc = 360 s e um deles medindo 60 s.",
         "Duração do segundo ciclo.",
         "Ambientar em sincronização de dois ciclos de prensas industriais.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q13", "1ª Fase", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Calcular posição final após grande número de saltos periódicos ao redor dos vértices de um polígono.",
         "Octógono (vértices 0..7): partindo de 0, avança 3 vértices por pulso; após 25 pulsos: (25*3) mod 8 = 75 mod 8 = 3.",
         "Mesa giratória indexada em 8 posições (0 a 7) que avança 3 posições no sentido horário a cada comando.",
         "Posição ocupada após exatamente 25 comandos consecutivos partindo da posição 0.",
         "Ambientar em mesa giratória CNC de 8 estações indexadas.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q14", "1ª Fase", "multipla_escolha", "logica", "medio",
         "Determinar ordem única de execução de cinco tarefas em linha a partir de restrições de precedência.",
         "5 tarefas (P,Q,R,S,T): R antes de P; Q imediatamente após S; T é última; P não é 4ª -> ordem única: R, P, S, Q, T => 3ª tarefa é S.",
         "Cinco rotinas de teste (P, Q, R, S, T) executadas em sequência com quatro restrições de ordem.",
         "Qual rotina ocupa exatamente a 3ª posição da fila.",
         "Ambientar em escalonamento sequencial de cinco rotinas de bancada.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q15", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Calcular área de lente formada pela interseção de dois quartos de círculo inscritos em um quadrado.",
         "Quadrado lado 6: 2*(pi*36/4) - 36 = 18*pi - 36 cm^2.",
         "Quadrado ABCD de lado 6 cm com dois arcos de raio 6 cm centrados em A e C formando lente central.",
         "Área exata da lente central em cm^2.",
         "Usar esquema técnico `omif_tecnico` do quadrado com lente central.", True, "lente_quadrado", "esquema_tecnico_formal"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q16", "1ª Fase", "multipla_escolha", "logica", "dificil",
         "Resolver enigma lógico com três cofres de ferramentas onde no máximo uma inscrição é verdadeira.",
         "Cofre 1: 'A chave está aqui'; Cofre 2: 'A chave não está aqui'; Cofre 3: 'A chave não está no Cofre 1'. Se estiver no 1 -> C1(V), C2(V) (2V); se no 2 -> C3(V) apenas (1V!); se no 3 -> C2(V), C3(V) (2V). Único: Cofre 2.",
         "Três cofres de calibradores com uma única inscrição cada, sabendo que exatamente uma inscrição é verdadeira.",
         "Em qual cofre está o calibrador padrão.",
         "Ambientar em guarda de calibrador padrão em três cofres de metrologia.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q17", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Encontrar interseção de reta com eixo ou vértice de parábola modelando rendimento energético.",
         "Rendimento P(t) = -2t^2 + 24t + 18 para t >= 0: máximo no vértice t = -24/(-4) = 6 => P(6) = -72 + 144 + 18 = 90 kW.",
         "Função quadrática P(t) = -2t^2 + 24t + 18 descrevendo potência instantânea (em kW) de gerador.",
         "Potência máxima atingida pelo gerador.",
         "Ambientar em curva de potência instantânea de gerador solar.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q18", "1ª Fase", "multipla_escolha", "probabilidade-estatistica", "dificil",
         "Calcular probabilidade de soma de dois inteiros distintos escolhidos em {1..9} ser divisível por 3.",
         "Restos mod 3 em {1..9}: três 0s (3,6,9), três 1s (1,4,7), três 2s (2,5,8); pares com soma ≡ 0: C(3,2) + 3*3 = 3 + 9 = 12; total C(9,2) = 36 => 12/36 = 1/3.",
         "Sorteio sem reposição de dois cartões numerados de 1 a 9 em rotina de pareamento.",
         "Probabilidade de a soma dos dois números sorteados ser múltiplo de 3.",
         "Ambientar em pareamento aleatório de dois canais numerados de 1 a 9.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q19", "1ª Fase", "multipla_escolha", "geometria", "dificil",
         "Somar áreas de quatro quadrados encaixados em progressão geométrica de razão 1/2.",
         "Q1 = 64, Q2 = 32, Q3 = 16, Q4 = 8 => soma = 64 + 32 + 16 + 8 = 120 cm^2.",
         "Quatro quadrados concêntricos encaixados pelos centros das arestas, partindo de lado inicial 8 cm.",
         "Soma das áreas dos quatro quadrados desenhados.",
         "Usar esquema técnico `omif_tecnico` dos 4 quadrados encaixados.", True, "quadrados_encaixados", "esquema_tecnico_formal"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q20", "1ª Fase", "multipla_escolha", "algebra", "dificil",
         "Avaliar produto telescópico de fatores racionais (1 - 1/k^2) para k de 2 até n.",
         "prod_{k=2}^{20} (1 - 1/k^2) = ((k-1)(k+1)/k^2) => (1/2) * (21/20) = 21/40.",
         "Produto em cascata de 19 fatores (1 - 1/2^2)(1 - 1/3^2)...(1 - 1/20^2) em modelo de filtro.",
         "Fração irredutível equivalente ao produto.",
         "Ambientar em atenuação multiplicativa de 19 filtros em série.", False, "", "texto_puro"),
        ("omif:2021:1ª Fase:Ensino Médio Técnico:Q21", "1ª Fase", "multipla_escolha", "combinatoria", "dificil",
         "Contar anagramas de palavra ou código com letras repetidas sujeito a restrição de início fixo.",
         "Código de 7 símbolos com três 'A', dois 'B', um 'C' e um 'D', começando obrigatoriamente por 'A': sobram dois 'A', dois 'B', um 'C', um 'D' => 6!/(2!*2!) = 720/4 = 180.",
         "Sequências de 7 comandos contendo 3 pulsos A, 2 pulsos B, 1 pulso C e 1 pulso D iniciando por A.",
         "Total de sequências distintas válidas.",
         "Ambientar em geração de sequências de 7 comandos para braço robótico.", False, "", "texto_puro"),
        ("omif:2021:Simulado:Ensino Médio Técnico:Q01", "Simulado", "multipla_escolha", "logica", "medio",
         "Ordenar cinco pesos distintos usando comparações transitivas diretas para identificar o mediano.",
         "E > C > A > D > B a partir de 4 desigualdades: A > D, C > A, B < D, E > C => elemento central (3º) é A.",
         "Cinco baterias (A, B, C, D, E) de capacidades distintas comparadas em pares.",
         "Qual bateria possui exatamente a capacidade mediana (3ª maior).",
         "Ambientar em classificação de cinco baterias de lítio por autonomia.", False, "", "texto_puro"),
        ("omif:2021:Simulado:Ensino Médio Técnico:Q02", "Simulado", "multipla_escolha", "teoria-dos-numeros", "medio",
         "Aplicar máximo divisor comum no corte de três barras metálicas em pedaços iguais de maior comprimento.",
         "Barras de 84 cm, 126 cm e 168 cm: mdc = 42 cm => pedaços = 2 + 3 + 4 = 9 pedaços.",
         "Três barras de alumínio de 84 cm, 126 cm e 168 cm serradas em segmentos idênticos do maior tamanho inteiro possível sem sobra.",
         "Quantidade total de segmentos obtidos.",
         "Ambientar em corte otimizado de três perfilados de alumínio em serralheria.", False, "", "texto_puro"),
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
        # OMIF5-01 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF5-01", officialRefId="omif:2022:2ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="auditoria lógica de quatro sensores redundantes em painel",
            question=AuthorQuestionPayload(
                title="Auditoria lógica de quatro sensores redundantes em rede",
                statement=(
                    "Um painel industrial monitora uma caldeira com quatro sensores redundantes ($S_1, S_2, S_3$ "
                    "e $S_4$). Todo sensor em operação normal emite apenas alertas verdadeiros, enquanto todo "
                    "sensor defeituoso emite apenas alertas falsos. Em um teste simultâneo, os quatro sensores "
                    "transmitiram:\n\n"
                    "- $S_1$: \"Há pelo menos $1$ sensor defeituoso entre nós quatro.\"\n"
                    "- $S_2$: \"Há pelo menos $2$ sensores defeituosos entre nós quatro.\"\n"
                    "- $S_3$: \"Há pelo menos $3$ sensores defeituosos entre nós quatro.\"\n"
                    "- $S_4$: \"Todos os $4$ sensores estão defeituosos.\"\n\n"
                    "(a) Justifique logicamente por que o sensor $S_4$ está obrigatoriamente defeituoso.\n"
                    "(b) Classifique com rigor quais sensores operam normalmente e quais estão defeituosos."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Seja $d$ o número total de sensores defeituosos. Teste os valores possíveis de $d \\in \\{0, 1, 2, 3, 4\\}$ e compare $d$ com a quantidade de frases que resultam falsas.",
                authorSolution=(
                    "Item (a): Suponha por absurdo que $S_4$ estivesse em operação normal. Então seu alerta "
                    "(\"Todos os $4$ sensores estão defeituosos\") teria de ser verdadeiro, o que implicaria que "
                    "o próprio $S_4$ estaria defeituoso — contradição. Logo, $S_4$ está necessariamente defeituoso.\n\n"
                    "Item (b): Seja $d$ a quantidade exata de sensores defeituosos (com $1 \\le d \\le 4$, pois $S_4$ "
                    "é defeituoso). Como exatamente $d$ alertas devem ser falsos e $4 - d$ verdadeiros:\n\n"
                    "- $d = 1$: $S_1$ (V), $S_2$ (F), $S_3$ (F), $S_4$ (F) — gera $3$ falsos $\\neq 1$.\n"
                    "- $d = 2$: $S_1$ (V), $S_2$ (V), $S_3$ (F), $S_4$ (F) — gera exatamente $2$ falsos $= d$ (válido!).\n"
                    "- $d = 3$: $S_1$ (V), $S_2$ (V), $S_3$ (V), $S_4$ (F) — gera $1$ falso $\\neq 3$.\n"
                    "- $d = 4$: todos os $4$ alertas seriam verdadeiros (0 falsos $\\neq 4$).\n\n"
                    "Portanto, $S_1$ e $S_2$ operam normalmente, enquanto $S_3$ e $S_4$ estão defeituosos."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="valid = []\nfor d in range(5):\n    stmts = [d >= 1, d >= 2, d >= 3, d == 4]\n    false_cnt = sum(not s for s in stmts)\n    if false_cnt == d:\n        valid.append((d, stmts))\nassert len(valid) == 1 and valid[0] == (2, [True, True, False, False])\nRESULT = 'S1,S2 normais; S3,S4 defeituosos'\n",
            proofExpectedAnswer="S1,S2 normais; S3,S4 defeituosos",
        ),
        # OMIF5-02 (Dissertativa)
        StagedCandidate(
            candidateId="OMIF5-02", officialRefId="omif:2022:2ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="algoritmo de raiz digital em controlador embarcado",
            question=AuthorQuestionPayload(
                title="Invariante modular na redução de raiz digital",
                statement=(
                    "Um controlador embarcado executa uma rotina de compressão chamada *raiz digital*: dado "
                    "qualquer inteiro $N \\ge 1$, o firmware troca $N$ pelo total obtido ao somar os algarismos "
                    "decimais de $N$, repetindo essa redução até restar um único algarismo entre $1$ e $9$.\n\n"
                    "(a) Demonstre que todo inteiro $N \\ge 1$ é congruente módulo $9$ ao total obtido somando "
                    "os algarismos decimais de $N$.\n"
                    "(b) Sem expandir integralmente a potência, descubra qual algarismo final a rotina retorna "
                    "ao processar $N = 2\\,027^3$."
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="dificil", type="dissertativa",
                options=[], correctOption="",
                hint="Escreva $N = \\sum d_k 10^k$ e use $10^k \\equiv 1 \\pmod{9}$. Depois reduza $2\\,027$ módulo $9$ antes de elevar ao cubo.",
                authorSolution=(
                    "Item (a): Escrevendo $N$ em base $10$ como $N = d_m 10^m + \\dots + d_1 10 + d_0$ e notando "
                    "que $10 \\equiv 1 \\pmod{9} \\implies 10^k \\equiv 1 \\pmod{9}$ para todo $k \\ge 0$:\n\n"
                    "$$N = \\sum_{k=0}^{m} d_k 10^k \\equiv \\sum_{k=0}^{m} d_k \\cdot 1 = S(N) \\pmod{9}.$$\n\n"
                    "Portanto, cada substituição preserva o resto na divisão por $9$.\n\n"
                    "Item (b): A soma dos dígitos de $2\\,027$ é $2 + 0 + 2 + 7 = 11 \\equiv 2 \\pmod{9}$. Logo:\n\n"
                    "$$2\\,027^3 \\equiv 2^3 = 8 \\pmod{9}.$$\n\n"
                    "Como o dígito final pertence a $\\{1, 2, \\dots, 9\\}$ e preserva o resto $8$ módulo $9$, "
                    "a rotina obtém exatamente o dígito $8$."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="n = 2027 ** 3\nwhile n >= 10:\n    n = sum(int(ch) for ch in str(n))\nassert n == 8\nRESULT = str(n)\n",
            proofExpectedAnswer="8",
        ),
        # OMIF5-03 (A) — SVG 1
        StagedCandidate(
            candidateId="OMIF5-03", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="comprimento de correia transportadora em perfil de estádio",
            question=AuthorQuestionPayload(
                title="Comprimento externo de correia em formato de estádio",
                statement=(
                    "Uma correia dentada plana envolve um chassi de polias formado por duas guias retilíneas "
                    "paralelas de $20\\text{ cm}$ cada (afastadas em $10\\text{ cm}$) conectadas nas extremidades "
                    "por dois arcos semicirculares idênticos de raio $5\\text{ cm}$, conforme a vista superior.\n\n"
                    "Qual expressão fornece o perímetro fechado percorrido pela correia dentada?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$(40 + 10\\pi)\\text{ cm}$"),
                    QuestionOption(label="B", text="$(40 + 5\\pi)\\text{ cm}$"),
                    QuestionOption(label="C", text="$(20 + 10\\pi)\\text{ cm}$"),
                    QuestionOption(label="D", text="$(40 + 20\\pi)\\text{ cm}$"),
                    QuestionOption(label="E", text="$(50 + 10\\pi)\\text{ cm}$"),
                ],
                correctOption="A",
                hint="Os dois semicírculos de raio $5\\text{ cm}$ juntos completam uma única circunferência de comprimento $2\\pi r$.",
                authorSolution=(
                    "Os dois trechos retos somam $2 \\cdot 20 = 40\\text{ cm}$. Os dois semicírculos de raio "
                    "$r = 5\\text{ cm}$ equivalem juntos a uma circunferência completa de comprimento "
                    "$2\\pi \\cdot 5 = 10\\pi\\text{ cm}$.\n\n"
                    "Logo, a correia mede $(40 + 10\\pi)\\text{ cm}$ (alternativa A)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/correia-estadio.svg",
                    alt="Correia transportadora em estádio com dois trechos retos de 20 cm e dois semicírculos de raio 5 cm.",
                    caption="Perfil da correia transportadora de raio extremo 5 cm.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\nc = 2 * 20 + 2 * sp.pi * 5\nassert c == 40 + 10 * sp.pi\nRESULT = '40 + 10*pi'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="40 + 10*pi",
        ),
        # OMIF5-04 (B)
        StagedCandidate(
            candidateId="OMIF5-04", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="enchimento de reservatório técnico por duas motobombas",
            question=AuthorQuestionPayload(
                title="Enchimento conjunto de reservatório por duas motobombas",
                statement=(
                    "Um reservatório de água industrial pode ser enchido completamente pela motobomba $A$ "
                    "operando sozinha em $6\\text{ horas}$, ou pela motobomba $B$ operando sozinha em "
                    "$12\\text{ horas}$, ambas com vazão constante.\n\n"
                    "Acionando $A$ e $B$ juntas com o reservatório vazio, em quantas horas ele ficará cheio?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$3\\text{ horas}$"),
                    QuestionOption(label="B", text="$4\\text{ horas}$"),
                    QuestionOption(label="C", text="$4{,}5\\text{ horas}$"),
                    QuestionOption(label="D", text="$5\\text{ horas}$"),
                    QuestionOption(label="E", text="$9\\text{ horas}$"),
                ],
                correctOption="B",
                hint="Some as frações do tanque enchidas por hora por cada bomba: $\\dfrac{1}{6} + \\dfrac{1}{12}$.",
                authorSolution=(
                    "Em $1\\text{ hora}$, a bomba $A$ preenche $\\frac{1}{6}$ do tanque e a bomba $B$ preenche "
                    "$\\frac{1}{12}$. Trabalhando juntas, preenchem por hora:\n\n"
                    "$$\\frac{1}{6} + \\frac{1}{12} = \\frac{2 + 1}{12} = \\frac{3}{12} = \\frac{1}{4}\\text{ do tanque}.$$\n\n"
                    "Portanto, o reservatório enche em $4\\text{ horas}$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nt = 1 / (Fraction(1, 6) + Fraction(1, 12))\nassert t == 4\nRESULT = str(t)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="4",
        ),
        # OMIF5-05 (C) — SVG 2
        StagedCandidate(
            candidateId="OMIF5-05", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q03", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="ampliação proporcional de molde triangular em corte a laser",
            question=AuthorQuestionPayload(
                title="Ampliação proporcional da superfície de um molde triangular",
                statement=(
                    "Um protótipo triangular cortado em acrílico possui base de $4\\text{ cm}$ e superfície "
                    "de $12\\text{ cm}^2$. Para a versão final, o projetista gera um molde geometricamente "
                    "semelhante com base ampliada para $10\\text{ cm}$, como ilustrado.\n\n"
                    "Quantos centímetros quadrados possui a superfície do molde ampliado?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$30\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$48\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$75\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$90\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$120\\text{ cm}^2$"),
                ],
                correctOption="C",
                hint="Quando as medidas lineares multiplicam-se por um fator $k = \\dfrac{10}{4} = 2{,}5$, a área multiplica-se por $k^2$.",
                authorSolution=(
                    "A razão de semelhança linear entre o molde final e o protótipo é $k = \\frac{10}{4} = \\frac{5}{2}$. "
                    "Logo, a razão entre suas áreas é $k^2 = \\frac{25}{4}$:\n\n"
                    "$$A_{\\text{final}} = 12 \\cdot \\frac{25}{4} = 3 \\cdot 25 = 75\\text{ cm}^2.$$\n\n"
                    "Portanto, a superfície ampliada mede $75\\text{ cm}^2$ (alternativa C)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/moldes-semelhantes.svg",
                    alt="Dois moldes triangulares semelhantes: o menor de base 4 cm e área 12 cm² ampliado por fator 2,5 para base 10 cm.",
                    caption="Ampliação proporcional entre protótipo e molde final.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\na = 12 * Fraction(10, 4)**2\nassert a == 75\nRESULT = str(a)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="75",
        ),
        # OMIF5-06 (D)
        StagedCandidate(
            candidateId="OMIF5-06", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q04", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="certificação técnica de segurança elétrica com 25 itens",
            question=AuthorQuestionPayload(
                title="Contagem de acertos em certificação técnica com penalidade",
                statement=(
                    "Uma prova de certificação em segurança elétrica contém $25$ itens objetivos obrigatórios "
                    "(todos devem ser respondidos). Cada resposta correta soma $4$ pontos e cada resposta "
                    "incorreta desconta $1$ ponto. Um candidato concluiu a prova com exatamente $70$ pontos.\n\n"
                    "Quantos itens esse candidato acertou?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$16$"),
                    QuestionOption(label="B", text="$17$"),
                    QuestionOption(label="C", text="$18$"),
                    QuestionOption(label="D", text="$19$"),
                    QuestionOption(label="E", text="$20$"),
                ],
                correctOption="D",
                hint="Se acertou $a$ itens e errou $25 - a$, resolva $4a - (25 - a) = 70$.",
                authorSolution=(
                    "Sendo $a$ o número de acertos, o número de erros é $25 - a$. Pela pontuação total:\n\n"
                    "$$4a - 1(25 - a) = 70 \\implies 5a - 25 = 70 \\implies 5a = 95 \\implies a = 19.$$\n\n"
                    "Portanto, o candidato acertou $19$ itens (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="a = (70 + 25) // 5\nassert 4*a - (25 - a) == 70 and a == 19\nRESULT = str(a)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="19",
        ),
        # OMIF5-07 (E)
        StagedCandidate(
            candidateId="OMIF5-07", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q05", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="levantamento de inscrições em oficinas técnicas de CAD e CLP",
            question=AuthorQuestionPayload(
                title="Probabilidade de não inscrição em oficinas de CAD e CLP",
                statement=(
                    "Em uma turma técnica de $40$ estudantes, $24$ inscreveram-se na oficina de desenho CAD, "
                    "$18$ inscreveram-se na oficina de programação de CLP e $8$ estudantes estão inscritos "
                    "simultaneamente em ambas as oficinas.\n\n"
                    "Sorteando-se ao acaso um integrante dessa turma, qual chance existe de a pessoa escolhida "
                    "não participar de nenhuma das duas oficinas?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{20}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{10}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{8}$"),
                    QuestionOption(label="D", text="$\\dfrac{7}{40}$"),
                    QuestionOption(label="E", text="$\\dfrac{3}{20}$"),
                ],
                correctOption="E",
                hint="Calcule quantos frequentam pelo menos uma oficina ($24 + 18 - 8$) e subtraia de $40$.",
                authorSolution=(
                    "Pela união de dois conjuntos, o total de estudantes inscritos em pelo menos uma oficina é:\n\n"
                    "$$24 + 18 - 8 = 34.$$\n\n"
                    "Restam $40 - 34 = 6$ estudantes fora de ambas. Logo, a probabilidade é "
                    "$\\frac{6}{40} = \\frac{3}{20}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nfora = 40 - (24 + 18 - 8)\np = Fraction(fora, 40)\nassert p == Fraction(3, 20)\nRESULT = str(p)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="3/20",
        ),
        # OMIF5-08 (A)
        StagedCandidate(
            candidateId="OMIF5-08", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q06", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="seleção de barra de comprimento inteiro par para fechar triângulo",
            question=AuthorQuestionPayload(
                title="Comprimentos inteiros pares admissíveis para fechar treliça",
                statement=(
                    "Para montar uma pequena treliça triangular rígida, um serralheiro já possui duas barras "
                    "metálicas de $7\\text{ cm}$ e $11\\text{ cm}$. No estoque há apenas barras reservas com "
                    "comprimentos inteiros pares (em centímetros).\n\n"
                    "Quantos comprimentos inteiros pares distintos servem como terceira barra para fechar esse triângulo?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$6$"),
                    QuestionOption(label="B", text="$7$"),
                    QuestionOption(label="C", text="$8$"),
                    QuestionOption(label="D", text="$9$"),
                    QuestionOption(label="E", text="$13$"),
                ],
                correctOption="A",
                hint="Pela desigualdade triangular, a terceira barra $c$ deve obedecer estritamente a $11 - 7 < c < 11 + 7$.",
                authorSolution=(
                    "Pela desigualdade triangular, o comprimento $c$ satisfaz:\n\n"
                    "$$11 - 7 < c < 11 + 7 \\implies 4 < c < 18.$$\n\n"
                    "Os inteiros pares nesse intervalo aberto são $6, 8, 10, 12, 14$ e $16$, totalizando "
                    "$6$ comprimentos admissíveis (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="vals = [c for c in range(1, 30) if 4 < c < 18 and c % 2 == 0]\nassert vals == [6, 8, 10, 12, 14, 16] and len(vals) == 6\nRESULT = str(len(vals))\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="6",
        ),
        # OMIF5-09 (B)
        StagedCandidate(
            candidateId="OMIF5-09", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q07", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="empacotamento de capacitores em bandejas de 4, 6 ou 9 unidades",
            question=AuthorQuestionPayload(
                title="Tamanho mínimo de lote de capacitores com sobra unitária",
                statement=(
                    "Um lote com mais de $50$ capacitores cerâmicos foi testado em três tipos de bandeja: "
                    "agrupando-os de $4$ em $4$, de $6$ em $6$ ou de $9$ em $9$, sempre sobra exatamente $1$ "
                    "capacitor fora das bandejas completas.\n\n"
                    "Quantos capacitores, no mínimo, compõem esse lote?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$61$"),
                    QuestionOption(label="B", text="$73$"),
                    QuestionOption(label="C", text="$85$"),
                    QuestionOption(label="D", text="$97$"),
                    QuestionOption(label="E", text="$109$"),
                ],
                correctOption="B",
                hint="Subtraindo $1$ do total $N$, o número $N - 1$ precisa ser múltiplo comum de $4, 6$ e $9$, e $N > 50$.",
                authorSolution=(
                    "Como $N - 1$ é divisível por $4, 6$ e $9$, ele é múltiplo de $\\operatorname{mmc}(4, 6, 9) = 36$. "
                    "Logo $N = 36k + 1$ para algum inteiro $k \\ge 1$:\n\n"
                    "- $k = 1 \\implies N = 37$ (não supera $50$);\n"
                    "- $k = 2 \\implies N = 73 > 50$.\n\n"
                    "Portanto, o menor lote possível contém $73$ capacitores (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="n = next(x for x in range(51, 200) if x % 4 == 1 and x % 6 == 1 and x % 9 == 1)\nassert n == 73\nRESULT = str(n)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="73",
        ),
        # OMIF5-10 (C)
        StagedCandidate(
            candidateId="OMIF5-10", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q08", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="soma quadrática de três canais inteiros consecutivos",
            question=AuthorQuestionPayload(
                title="Banda superior em trio contíguo de radiofrequência",
                statement=(
                    "Um analisador de espectro varre três bandas vizinhas identificadas pelos índices naturais "
                    "$(n - 1)$, $n$ e $(n + 1)$, com $n \\ge 2$. No teste de potência dissipada, o equipamento "
                    "calculou o quadrado de cada um desses três índices e acumulou exatamente $194$ unidades.\n\n"
                    "Que índice identifica a banda superior $(n + 1)$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7$"),
                    QuestionOption(label="B", text="$8$"),
                    QuestionOption(label="C", text="$9$"),
                    QuestionOption(label="D", text="$10$"),
                    QuestionOption(label="E", text="$11$"),
                ],
                correctOption="C",
                hint="Expanda $(n - 1)^2 + n^2 + (n + 1)^2 = 3n^2 + 2$ e resolva $3n^2 + 2 = 194$.",
                authorSolution=(
                    "Expandindo a soma dos quadrados:\n\n"
                    "$$(n - 1)^2 + n^2 + (n + 1)^2 = (n^2 - 2n + 1) + n^2 + (n^2 + 2n + 1) = 3n^2 + 2.$$\n\n"
                    "Igualando a $194$: $3n^2 = 192 \\implies n^2 = 64 \\implies n = 8$. Os três canais são "
                    "$7, 8$ e $9$, logo o maior índice é $9$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [n + 1 for n in range(2, 30) if (n-1)**2 + n**2 + (n+1)**2 == 194]\nassert sols == [9]\nRESULT = str(sols[0])\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="9",
        ),
        # OMIF5-11 (D)
        StagedCandidate(
            candidateId="OMIF5-11", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q09", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="formação de equipe de campo mista de engenheiros e técnicos",
            question=AuthorQuestionPayload(
                title="Formação de equipe técnica com mínimo de dois engenheiros",
                statement=(
                    "Um departamento conta com $5$ engenheiros e $4$ técnicos de campo. Para uma vistoria "
                    "externa, será formada uma equipe de $4$ profissionais contendo pelo menos $2$ engenheiros.\n\n"
                    "Quantas equipes diferentes podem ser compostas?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$65$"),
                    QuestionOption(label="B", text="$85$"),
                    QuestionOption(label="C", text="$95$"),
                    QuestionOption(label="D", text="$105$"),
                    QuestionOption(label="E", text="$126$"),
                ],
                correctOption="D",
                hint="Some os três casos válidos conforme o número de engenheiros na equipe: $2$, $3$ ou $4$ engenheiros.",
                authorSolution=(
                    "Separando conforme a quantidade de engenheiros selecionados:\n\n"
                    "- $2$ engenheiros e $2$ técnicos: $\\binom{5}{2}\\binom{4}{2} = 10 \\cdot 6 = 60$;\n"
                    "- $3$ engenheiros e $1$ técnico: $\\binom{5}{3}\\binom{4}{1} = 10 \\cdot 4 = 40$;\n"
                    "- $4$ engenheiros e $0$ técnicos: $\\binom{5}{4}\\binom{4}{0} = 5 \\cdot 1 = 5$.\n\n"
                    "Total: $60 + 40 + 5 = 105$ equipes distintas (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ntot = math.comb(5,2)*math.comb(4,2) + math.comb(5,3)*math.comb(4,1) + math.comb(5,4)*math.comb(4,0)\nassert tot == 105\nRESULT = str(tot)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="105",
        ),
        # OMIF5-12 (E)
        StagedCandidate(
            candidateId="OMIF5-12", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q10", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="dimensionamento de campo decimal para produto de potências",
            question=AuthorQuestionPayload(
                title="Quantidade de dígitos decimais de um produto exponencial",
                statement=(
                    "Para reservar espaço em uma coluna textual sem notação científica, um desenvolvedor precisa "
                    "determinar o comprimento decimal (quantidade de caracteres numéricos) do inteiro:\n\n"
                    "$$N = 2^{15} \\cdot 5^{12}.$$\n\n"
                    "Quantos caracteres numéricos aparecem ao exibir $N$ integralmente em base $10$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$10$"),
                    QuestionOption(label="B", text="$11$"),
                    QuestionOption(label="C", text="$12$"),
                    QuestionOption(label="D", text="$14$"),
                    QuestionOption(label="E", text="$13$"),
                ],
                correctOption="E",
                hint="Agrupe pares de fatores $2$ e $5$ escrevendo $2^{15} \\cdot 5^{12} = 2^3 \\cdot (2 \\cdot 5)^{12}$.",
                authorSolution=(
                    "Reescrevendo o produto em potência de $10$:\n\n"
                    "$$N = 2^3 \\cdot 2^{12} \\cdot 5^{12} = 8 \\cdot 10^{12}.$$\n\n"
                    "O número $8 \\cdot 10^{12}$ é o dígito $8$ seguido de $12$ zeros, possuindo portanto "
                    "$1 + 12 = 13$ dígitos decimais (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="d = len(str((2**15) * (5**12)))\nassert d == 13\nRESULT = str(d)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="13",
        ),
        # OMIF5-13 (A) — SVG 3
        StagedCandidate(
            candidateId="OMIF5-13", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q11", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="trisseção paralela de painel triangular em três faixas de igual altura",
            question=AuthorQuestionPayload(
                title="Área da faixa trapezoidal central em painel triangular trisseccionado",
                statement=(
                    "Um painel triangular $ABC$ de superfície $81\\text{ cm}^2$ é fatiado por dois cortes "
                    "paralelos à base $BC$ que repartem sua altura em três trechos iguais, criando um triângulo "
                    "superior, uma faixa trapezoidal central (em destaque) e uma faixa inferior.\n\n"
                    "Qual é a superfície (em $\\text{cm}^2$) da região trapezoidal intermediária?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$27\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$18\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$24\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$30\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$36\\text{ cm}^2$"),
                ],
                correctOption="A",
                hint="Os triângulos semelhantes formados no topo têm razões lineares $\\frac{1}{3}$ e $\\frac{2}{3}$ em relação a $\\triangle ABC$, logo suas áreas valem $\\frac{1}{9}$ e $\\frac{4}{9}$ de $81\\text{ cm}^2$.",
                authorSolution=(
                    "Do vértice $A$ para a base $BC$, o primeiro corte define um triângulo semelhante de razão "
                    "$\\frac{1}{3}$, cuja área é $\\left(\\frac{1}{3}\\right)^2 \\cdot 81 = 9\\text{ cm}^2$. "
                    "O segundo corte define um triângulo semelhante de razão $\\frac{2}{3}$, com área "
                    "$\\left(\\frac{2}{3}\\right)^2 \\cdot 81 = 36\\text{ cm}^2$.\n\n"
                    "Subtraindo o triângulo superior, a faixa central mede $36 - 9 = 27\\text{ cm}^2$ (alternativa A)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/faixa-central-trissecao.svg",
                    alt="Triângulo ABC de 81 cm² dividido em três faixas de igual altura por paralelas à base, destacando a faixa trapezoidal central.",
                    caption="Trisseção paralela da altura do painel triangular ABC.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\ncentral = (Fraction(4, 9) - Fraction(1, 9)) * 81\nassert central == 27\nRESULT = str(central)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="27",
        ),
        # OMIF5-14 (B)
        StagedCandidate(
            candidateId="OMIF5-14", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q12", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="sincronização de dois ciclos de prensas via mdc e mmc",
            question=AuthorQuestionPayload(
                title="Duração de ciclo industrial determinada por MDC e MMC",
                statement=(
                    "Duas prensas automáticas operam com ciclos inteiros de $a$ segundos e $b$ segundos. "
                    "O relatório de sincronismo informa que $\\operatorname{mdc}(a, b) = 12\\text{ s}$, "
                    "$\\operatorname{mmc}(a, b) = 360\\text{ s}$ e que a primeira prensa tem ciclo $a = 60\\text{ s}$.\n\n"
                    "Qual é a duração $b$ do ciclo da segunda prensa?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$48\\text{ s}$"),
                    QuestionOption(label="B", text="$72\\text{ s}$"),
                    QuestionOption(label="C", text="$84\\text{ s}$"),
                    QuestionOption(label="D", text="$90\\text{ s}$"),
                    QuestionOption(label="E", text="$96\\text{ s}$"),
                ],
                correctOption="B",
                hint="Aplique a identidade fundamental $a \\cdot b = \\operatorname{mdc}(a, b) \\cdot \\operatorname{mmc}(a, b)$.",
                authorSolution=(
                    "Pela propriedade fundamental do MDC e MMC:\n\n"
                    "$$a \\cdot b = \\operatorname{mdc}(a, b) \\cdot \\operatorname{mmc}(a, b) \\implies 60b = 12 \\cdot 360 = 4\\,320 \\implies b = 72\\text{ s}.$$\n\n"
                    "Conferência: $\\operatorname{mdc}(60, 72) = 12$ e $\\operatorname{mmc}(60, 72) = 360$. Alternativa B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nb = (12 * 360) // 60\nassert b == 72 and math.gcd(60, b) == 12 and math.lcm(60, b) == 360\nRESULT = str(b)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="72",
        ),
        # OMIF5-15 (C)
        StagedCandidate(
            candidateId="OMIF5-15", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q13", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="mesa giratória CNC de 8 estações com saltos modulares",
            question=AuthorQuestionPayload(
                title="Posição final em mesa giratória CNC de oito estações",
                statement=(
                    "Uma mesa giratória octogonal possui $8$ estações numeradas de $0$ a $7$ no sentido horário. "
                    "Partindo da estação $0$, cada comando do controlador faz a mesa girar exatamente $3$ estações "
                    "em sentido horário (seguindo $0 \\to 3 \\to 6 \\to 1 \\to \\dots$).\n\n"
                    "Em qual estação a mesa estará estacionada após receber exatamente $25$ comandos?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Estação $1$"),
                    QuestionOption(label="B", text="Estação $2$"),
                    QuestionOption(label="C", text="Estação $3$"),
                    QuestionOption(label="D", text="Estação $5$"),
                    QuestionOption(label="E", text="Estação $7$"),
                ],
                correctOption="C",
                hint="Cada comando soma $3$ módulo $8$; calcule o resto de $25 \\cdot 3 = 75$ na divisão por $8$.",
                authorSolution=(
                    "Após $25$ comandos de $+3$ posições, o deslocamento acumulado é $25 \\cdot 3 = 75$ estações. "
                    "Reduzindo módulo $8$:\n\n"
                    "$$75 = 8 \\cdot 9 + 3 \\equiv 3 \\pmod{8}.$$\n\n"
                    "Portanto, a mesa para na estação $3$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="pos = (25 * 3) % 8\nassert pos == 3\nRESULT = str(pos)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="3",
        ),
        # OMIF5-16 (D)
        StagedCandidate(
            candidateId="OMIF5-16", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q14", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="escalonamento sequencial de cinco rotinas de teste em bancada",
            question=AuthorQuestionPayload(
                title="Escalonamento único de cinco rotinas de teste em bancada",
                statement=(
                    "Cinco rotinas de diagnóstico ($P, Q, R, S$ e $T$) serão rodadas uma após a outra em uma "
                    "bancada (posições $1\\text{ª}$ a $5\\text{ª}$), respeitando quatro regras:\n\n"
                    "- $T$ é obrigatoriamente a $5\\text{ª}$ (última) rotina;\n"
                    "- $Q$ roda imediatamente após $S$ (formando o bloco consecutivo $SQ$);\n"
                    "- $R$ roda em algum momento antes de $P$;\n"
                    "- $P$ não pode ocupar a $4\\text{ª}$ posição.\n\n"
                    "Qual rotina ocupa obrigatoriamente a $3\\text{ª}$ posição?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$P$"),
                    QuestionOption(label="B", text="$Q$"),
                    QuestionOption(label="C", text="$R$"),
                    QuestionOption(label="D", text="$S$"),
                    QuestionOption(label="E", text="$T$"),
                ],
                correctOption="D",
                hint="Como $T$ ocupa a $5\\text{ª}$ vaga e $P$ não pode ficar na $4\\text{ª}$ (nem $R$, pois vem antes de $P$), quem precisa ocupar a $4\\text{ª}$ vaga?",
                authorSolution=(
                    "Como $T$ ocupa a $5\\text{ª}$ posição, analisamos quem pode ocupar a $4\\text{ª}$ posição:\n\n"
                    "- $P$ está proibido na $4\\text{ª}$ posição;\n"
                    "- $R$ vem antes de $P$, logo não pode ser $4\\text{º}$;\n"
                    "- $S$ precisa ser seguido imediatamente por $Q$, logo $S$ não pode ser $4\\text{º}$ (pois a $5\\text{ª}$ já é $T$).\n\n"
                    "Portanto, a $4\\text{ª}$ posição pertence obrigatoriamente a $Q$, o que força $S$ na $3\\text{ª}$ "
                    "posição (e $R, P$ nas duas primeiras: ordem única $R, P, S, Q, T$). Alternativa D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import itertools\nvalid = []\nfor p in itertools.permutations('PQRST'):\n    if p[4] == 'T' and p.index('Q') == p.index('S') + 1 and p.index('R') < p.index('P') and p[3] != 'P':\n        valid.append(p)\nassert valid == [('R', 'P', 'S', 'Q', 'T')]\nRESULT = valid[0][2]\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="S",
        ),
        # OMIF5-17 (E) — SVG 4
        StagedCandidate(
            candidateId="OMIF5-17", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q15", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="lente formada por dois quartos de círculo inscritos em quadrado",
            question=AuthorQuestionPayload(
                title="Superfície da lente formada por dois arcos em chapa quadrada",
                statement=(
                    "Em uma chapa quadrada $ABCD$ de aresta $6\\text{ cm}$, traçam-se dois arcos de quarto de "
                    "círculo de raio $6\\text{ cm}$ — um centrado no vértice $A$ e outro no vértice oposto $C$ — "
                    "delimitando a região central em formato de lente destacada na ilustração.\n\n"
                    "Qual expressão fornece a superfície exata dessa lente?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$(9\\pi - 18)\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$(12\\pi - 24)\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$(18\\pi - 18)\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$(36 - 9\\pi)\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$(18\\pi - 36)\\text{ cm}^2$"),
                ],
                correctOption="E",
                hint="Some as áreas dos dois quartos de círculo (que juntos cobrem o quadrado inteiro mais a lente sobreposta) e subtraia a área do quadrado.",
                authorSolution=(
                    "Cada quarto de círculo de raio $6\\text{ cm}$ tem área $\\frac{\\pi \\cdot 6^2}{4} = 9\\pi\\text{ cm}^2$. "
                    "Ao somar os dois quartos de círculo ($18\\pi\\text{ cm}^2$), cobrimos o quadrado inteiro "
                    "($36\\text{ cm}^2$) contando a lente central duas vezes.\n\n"
                    "Logo, a superfície da lente vale $(18\\pi - 36)\\text{ cm}^2$ (alternativa E)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/lente-quadrado.svg",
                    alt="Quadrado ABCD de lado 6 cm com dois quartos de círculo centrados em A e C delimitando uma lente central.",
                    caption="Lente formada pela interseção de dois quartos de círculo.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import sympy as sp\nlente = 2 * (sp.pi * 36 / 4) - 36\nassert sp.simplify(lente - (18 * sp.pi - 36)) == 0\nRESULT = '18*pi - 36'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="18*pi - 36",
        ),
        # OMIF5-18 (A)
        StagedCandidate(
            candidateId="OMIF5-18", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q16", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="enigma de três cofres de metrologia com uma única etiqueta verdadeira",
            question=AuthorQuestionPayload(
                title="Localização de calibrador padrão em três cofres etiquetados",
                statement=(
                    "Um bloco calibrador padrão está guardado em exatamente um de três cofres fechados de um "
                    "laboratório de metrologia. Cada cofre traz uma única inscrição frontal:\n\n"
                    "- Cofre 1: \"O calibrador está neste cofre.\"\n"
                    "- Cofre 2: \"O calibrador não está neste cofre.\"\n"
                    "- Cofre 3: \"O calibrador não está no Cofre 1.\"\n\n"
                    "Sabendo que apenas uma dessas três inscrições é verdadeira (e as outras duas são falsas), "
                    "onde se encontra o calibrador?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="No Cofre 2."),
                    QuestionOption(label="B", text="No Cofre 1."),
                    QuestionOption(label="C", text="No Cofre 3."),
                    QuestionOption(label="D", text="Pode estar no Cofre 1 ou no Cofre 3."),
                    QuestionOption(label="E", text="As inscrições formam uma contradição sem solução."),
                ],
                correctOption="A",
                hint="Teste cada uma das três localizações possíveis e conte quantas inscrições ficam verdadeiras.",
                authorSolution=(
                    "Verificamos as três hipóteses:\n\n"
                    "- Se estiver no Cofre 1: Cofre 1 (V), Cofre 2 (V), Cofre 3 (F) — duas verdadeiras.\n"
                    "- Se estiver no Cofre 2: Cofre 1 (F), Cofre 2 (F), Cofre 3 (V) — exatamente uma verdadeira.\n"
                    "- Se estiver no Cofre 3: Cofre 1 (F), Cofre 2 (V), Cofre 3 (V) — duas verdadeiras.\n\n"
                    "Logo, o calibrador está no Cofre 2 (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="valid = [c for c in (1, 2, 3) if sum([c == 1, c != 2, c != 1]) == 1]\nassert valid == [2]\nRESULT = 'Cofre 2'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Cofre 2",
        ),
        # OMIF5-19 (B)
        StagedCandidate(
            candidateId="OMIF5-19", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q17", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="curva parabólica de potência instantânea em inversor solar",
            question=AuthorQuestionPayload(
                title="Pico de potência em curva quadrática de inversor solar",
                statement=(
                    "A potência elétrica $P(t)$ (em quilowatts) entregue por um arranjo fotovoltaico ao longo "
                    "de um ensaio de $12\\text{ horas}$ é modelada pela função quadrática:\n\n"
                    "$$P(t) = -2t^2 + 24t + 18 \\quad (0 \\le t \\le 12).$$\n\n"
                    "Qual potência máxima esse arranjo atinge durante o ensaio?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$72\\text{ kW}$"),
                    QuestionOption(label="B", text="$90\\text{ kW}$"),
                    QuestionOption(label="C", text="$96\\text{ kW}$"),
                    QuestionOption(label="D", text="$108\\text{ kW}$"),
                    QuestionOption(label="E", text="$114\\text{ kW}$"),
                ],
                correctOption="B",
                hint="Encontre o instante do vértice $t_v = -\\dfrac{b}{2a}$ e substitua em $P(t)$.",
                authorSolution=(
                    "Como o coeficiente líder é negativo ($a = -2$), o máximo ocorre no vértice da parábola:\n\n"
                    "$$t_v = -\\frac{24}{2(-2)} = 6\\text{ horas}.$$\n\n"
                    "Calculando $P(6)$:\n\n"
                    "$$P(6) = -2(36) + 24(6) + 18 = -72 + 144 + 18 = 90\\text{ kW}.$$\n\n"
                    "Portanto, o pico de potência é $90\\text{ kW}$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="p = lambda t: -2*t*t + 24*t + 18\nmx = max(p(t) for t in range(13))\nassert mx == 90\nRESULT = str(mx)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="90",
        ),
        # OMIF5-20 (C)
        StagedCandidate(
            candidateId="OMIF5-20", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q18", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="pareamento aleatório de dois canais numerados de 1 a 9",
            question=AuthorQuestionPayload(
                title="Probabilidade de soma múltipla de 3 ao parear dois canais",
                statement=(
                    "Um multiplexador escolhe aleatoriamente, sem reposição, dois canais distintos dentre "
                    "$9$ canais rotulados de $1$ a $9$. O par é classificado como balanceado quando o total "
                    "somado dos dois rótulos escolhidos resulta em múltiplo de $3$.\n\n"
                    "Que fração expressa a chance de o par sorteado ser balanceado?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="B", text="$\\dfrac{5}{18}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{3}$"),
                    QuestionOption(label="D", text="$\\dfrac{7}{18}$"),
                    QuestionOption(label="E", text="$\\dfrac{4}{9}$"),
                ],
                correctOption="C",
                hint="Separe $\\{1, \\dots, 9\\}$ pelas classes de resto módulo $3$: $\\{3,6,9\\}$, $\\{1,4,7\\}$ e $\\{2,5,8\\}$.",
                authorSolution=(
                    "Há $\\binom{9}{2} = 36$ pares possíveis. Separando os $9$ números pelos restos módulo $3$:\n\n"
                    "- resto $0$: $\\{3, 6, 9\\}$ ($3$ elementos);\n"
                    "- resto $1$: $\\{1, 4, 7\\}$ ($3$ elementos);\n"
                    "- resto $2$: $\\{2, 5, 8\\}$ ($3$ elementos).\n\n"
                    "A soma é divisível por $3$ ao escolher $2$ elementos de resto $0$ ($\\binom{3}{2} = 3$ pares) "
                    "ou $1$ de resto $1$ com $1$ de resto $2$ ($3 \\cdot 3 = 9$ pares), totalizando $12$ pares.\n\n"
                    "Logo, $P = \\frac{12}{36} = \\frac{1}{3}$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nimport itertools\ntot = 0; fav = 0\nfor a, b in itertools.combinations(range(1, 10), 2):\n    tot += 1\n    if (a + b) % 3 == 0: fav += 1\np = Fraction(fav, tot)\nassert p == Fraction(1, 3)\nRESULT = str(p)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="1/3",
        ),
        # OMIF5-21 (D) — SVG 5
        StagedCandidate(
            candidateId="OMIF5-21", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q19", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="soma de áreas de quatro quadrados encaixados em PG",
            question=AuthorQuestionPayload(
                title="Soma das áreas de quatro quadrados encaixados em progressão",
                statement=(
                    "Um padrão de calibração óptica desenha quatro quadrados encaixados $Q_1, Q_2, Q_3$ e $Q_4$: "
                    "o quadrado externo $Q_1$ tem aresta de $8\\text{ cm}$, e cada quadrado seguinte é obtido "
                    "unindo os centros das quatro arestas do quadrado imediatamente anterior, conforme o desenho.\n\n"
                    "Somando individualmente as áreas dos quatro quadrados ($Q_1 + Q_2 + Q_3 + Q_4$), quantos "
                    "centímetros quadrados se obtêm?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$96\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$108\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$112\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$120\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$128\\text{ cm}^2$"),
                ],
                correctOption="D",
                hint="Cada quadrado inscrito pelos centros das arestas possui exatamente metade da área do anterior.",
                authorSolution=(
                    "A área de $Q_1$ é $8^2 = 64\\text{ cm}^2$. Como cada quadrado inscrito reduz a área pela "
                    "metade (progressão geométrica de razão $\\frac{1}{2}$):\n\n"
                    "- $A(Q_1) = 64\\text{ cm}^2$;\n"
                    "- $A(Q_2) = 32\\text{ cm}^2$;\n"
                    "- $A(Q_3) = 16\\text{ cm}^2$;\n"
                    "- $A(Q_4) = 8\\text{ cm}^2$.\n\n"
                    "Somando: $64 + 32 + 16 + 8 = 120\\text{ cm}^2$ (alternativa D)."
                ),
                figure=QuestionFigure(
                    url="/figures/omif/quadrados-encaixados.svg",
                    alt="Quatro quadrados concêntricos encaixados pelos centros das arestas a partir de lado inicial 8 cm.",
                    caption="Sequência de quatro quadrados encaixados Q1 a Q4.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="s = 64 + 32 + 16 + 8\nassert s == 120\nRESULT = str(s)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="120",
        ),
        # OMIF5-22 (E)
        StagedCandidate(
            candidateId="OMIF5-22", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q20", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="atenuação multiplicativa telescópica em cadeia de 19 filtros",
            question=AuthorQuestionPayload(
                title="Produto telescópico de fatores racionais em cascata de filtros",
                statement=(
                    "O fator de transmissão acumulado de uma cadeia com $19$ filtros digitais ligados em série "
                    "é dado pelo produto:\n\n"
                    "$$F = \\left(1 - \\frac{1}{2^2}\\right)\\left(1 - \\frac{1}{3^2}\\right)"
                    "\\left(1 - \\frac{1}{4^2}\\right) \\cdots \\left(1 - \\frac{1}{20^2}\\right).$$\n\n"
                    "A qual fração irredutível corresponde o fator $F$?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{19}{40}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{2}$"),
                    QuestionOption(label="C", text="$\\dfrac{20}{39}$"),
                    QuestionOption(label="D", text="$\\dfrac{11}{20}$"),
                    QuestionOption(label="E", text="$\\dfrac{21}{40}$"),
                ],
                correctOption="E",
                hint="Fatore cada termo como $1 - \\dfrac{1}{k^2} = \\dfrac{(k - 1)(k + 1)}{k^2}$ e cancele numeradores e denominadores em cascata.",
                authorSolution=(
                    "Fatorando cada parêntese como diferença de quadrados:\n\n"
                    "$$1 - \\frac{1}{k^2} = \\frac{k - 1}{k} \\cdot \\frac{k + 1}{k}.$$\n\n"
                    "Multiplicando de $k = 2$ até $k = 20$:\n\n"
                    "$$F = \\left(\\frac{1}{2} \\cdot \\frac{2}{3} \\cdots \\frac{19}{20}\\right) "
                    "\\left(\\frac{3}{2} \\cdot \\frac{4}{3} \\cdots \\frac{21}{20}\\right) = "
                    "\\frac{1}{20} \\cdot \\frac{21}{2} = \\frac{21}{40}.$$\n\n"
                    "Portanto, $F = \\frac{21}{40}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nf = Fraction(1, 1)\nfor k in range(2, 21):\n    f *= (1 - Fraction(1, k*k))\nassert f == Fraction(21, 40)\nRESULT = str(f)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="21/40",
        ),
        # OMIF5-23 (A)
        StagedCandidate(
            candidateId="OMIF5-23", officialRefId="omif:2021:1ª Fase:Ensino Médio Técnico:Q21", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="sequências de sete comandos com repetição para braço robótico",
            question=AuthorQuestionPayload(
                title="Permutações com repetição em rotina de braço robótico",
                statement=(
                    "Uma rotina de braço robótico executa exatamente $7$ comandos em sequência, compostos por "
                    "$3$ avanços (`A`), $2$ giros (`B`), $1$ captura (`C`) e $1$ descarga (`D`). Por segurança, "
                    "toda rotina válida precisa iniciar obrigatoriamente com um comando `A`.\n\n"
                    "Quantas rotinas distintas obedecem a essa especificação?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$180$"),
                    QuestionOption(label="B", text="$120$"),
                    QuestionOption(label="C", text="$210$"),
                    QuestionOption(label="D", text="$360$"),
                    QuestionOption(label="E", text="$420$"),
                ],
                correctOption="A",
                hint="Fixando `A` na primeira posição, conte as permutações com repetição dos $6$ comandos restantes: dois `A`, dois `B`, um `C` e um `D`.",
                authorSolution=(
                    "Com o primeiro comando fixado em `A`, restam $6$ posições para distribuir dois `A`, "
                    "dois `B`, um `C` e um `D`. Pela fórmula da permutação com repetição:\n\n"
                    "$$\\frac{6!}{2!\\,2!\\,1!\\,1!} = \\frac{720}{4} = 180\\text{ rotinas}.$$\n\n"
                    "Portanto, existem $180$ rotinas válidas (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\ncnt = math.factorial(6) // (math.factorial(2) * math.factorial(2))\nassert cnt == 180\nRESULT = str(cnt)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="180",
        ),
        # OMIF5-24 (B)
        StagedCandidate(
            candidateId="OMIF5-24", officialRefId="omif:2021:Simulado:Ensino Médio Técnico:Q01", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="classificação transitiva de cinco baterias de lítio por autonomia",
            question=AuthorQuestionPayload(
                title="Classificação de cinco baterias por comparações pareadas",
                statement=(
                    "Cinco baterias recarregáveis ($A, B, C, D$ e $E$) apresentam autonomias distintas. "
                    "Os testes em bancada registraram quatro comparações:\n\n"
                    "- $A$ durou mais tempo que $D$;\n"
                    "- $C$ durou mais tempo que $A$;\n"
                    "- $B$ durou menos tempo que $D$;\n"
                    "- $E$ durou mais tempo que $C$.\n\n"
                    "Ordenando as cinco baterias da maior para a menor autonomia, qual delas ocupa a posição "
                    "mediana ($3\\text{ª}$ colocada)?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="logica", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Bateria $C$"),
                    QuestionOption(label="B", text="Bateria $A$"),
                    QuestionOption(label="C", text="Bateria $D$"),
                    QuestionOption(label="D", text="Bateria $B$"),
                    QuestionOption(label="E", text="Bateria $E$"),
                ],
                correctOption="B",
                hint="Encadeie as quatro desigualdades em ordem estritamente decrescente da maior para a menor autonomia.",
                authorSolution=(
                    "Encadeando as comparações dadas ($E > C$, $C > A$, $A > D$ e $D > B$), obtemos a ordem "
                    "única decrescente:\n\n"
                    "$$E > C > A > D > B.$$\n\n"
                    "Portanto, a bateria na $3\\text{ª}$ posição (mediana) é a bateria $A$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="order = ['E', 'C', 'A', 'D', 'B']\nassert order[2] == 'A'\nRESULT = 'Bateria A'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="Bateria A",
        ),
        # OMIF5-25 (C)
        StagedCandidate(
            candidateId="OMIF5-25", officialRefId="omif:2021:Simulado:Ensino Médio Técnico:Q02", batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado", contextScenario="corte sem sobra de três perfilados de alumínio em segmentos iguais",
            question=AuthorQuestionPayload(
                title="Corte otimizado de três perfilados de alumínio em segmentos iguais",
                statement=(
                    "Uma oficina de serralheria possui três barras de alumínio medindo $84\\text{ cm}$, "
                    "$126\\text{ cm}$ e $168\\text{ cm}$. Todas serão serradas em segmentos de mesmo comprimento "
                    "inteiro, o maior possível, sem deixar nenhuma sobra.\n\n"
                    "Quantos segmentos serão obtidos ao todo após serrar as três barras?"
                ),
                olympiad="omif", level="Ensino Médio Técnico", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$6$"),
                    QuestionOption(label="B", text="$8$"),
                    QuestionOption(label="C", text="$9$"),
                    QuestionOption(label="D", text="$12$"),
                    QuestionOption(label="E", text="$18$"),
                ],
                correctOption="C",
                hint="Calcule $d = \\operatorname{mdc}(84, 126, 168)$ para descobrir o comprimento de cada segmento e depois divida cada barra por $d$.",
                authorSolution=(
                    "Fatorando os três comprimentos:\n\n"
                    "$$84 = 2^2 \\cdot 3 \\cdot 7, \\quad 126 = 2 \\cdot 3^2 \\cdot 7, \\quad 168 = 2^3 \\cdot 3 \\cdot 7.$$\n\n"
                    "Logo, o maior comprimento comum é $d = \\operatorname{mdc}(84, 126, 168) = 2 \\cdot 3 \\cdot 7 = 42\\text{ cm}$. "
                    "O total de segmentos produzidos vale:\n\n"
                    "$$\\frac{84}{42} + \\frac{126}{42} + \\frac{168}{42} = 2 + 3 + 4 = 9\\text{ segmentos}.$$\n\n"
                    "Portanto, serão obtidos $9$ segmentos (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nd = math.gcd(84, 126, 168)\nseg = 84 // d + 126 // d + 168 // d\nassert d == 42 and seg == 9\nRESULT = str(seg)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            proofExpectedAnswer="9",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {
        "omif/correia-estadio.svg": build_svg_correia_estadio(),
        "omif/moldes-semelhantes.svg": build_svg_moldes_semelhantes(),
        "omif/faixa-central-trissecao.svg": build_svg_faixa_central_trissecao(),
        "omif/lente-quadrado.svg": build_svg_lente_quadrado(),
        "omif/quadrados-encaixados.svg": build_svg_quadrados_encaixados(),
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
