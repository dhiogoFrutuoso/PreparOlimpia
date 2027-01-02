"""Constrói o Lote `cactus_b1` (25 questões inéditas + 25 Fichas Abstratas + 2 SVGs coloridos) em staging.

Slots cobertos: 01 a 25 da fila pendente da Olimpíada Cactus (`Nível A`, `Nível 1` e início do `Nível 2`).
Balanceamento exato de gabarito: 5A, 5B, 5C, 5D, 5E (20% cada), com alternativas numéricas em ordem crescente.
Identidade visual: `cactus_escolar` (ilustrações coloridas e acolhedoras para geometria contextualizada).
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

BATCH_ID = "cactus_b1"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- Ilustrações SVG Temáticas (`cactus_escolar`) ----------

def build_svg_horta_em_l() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400,
        height=252,
        bg=th["bg"],
        bg_rx=12,
        aria_label=(
            "Planta ilustrada de uma horta escolar em formato de L obtida de um retângulo de 14 m por 10 m "
            "com recorte retangular de 6 m por 4 m no canto superior direito."
        ),
    )
    grass_grad = svg.linear_gradient(
        "hortaGrass",
        [("0%", "#bbf7d0", None), ("55%", "#4ade80", None), ("100%", "#16a34a", None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    cut_grad = svg.linear_gradient(
        "cutBench",
        [("0%", "#f1f5f9", None), ("100%", "#e2e8f0", None)],
    )
    shadow = svg.add_soft_shadow("hortaShadow", dy=2, blur=4, opacity=0.14)

    # Escala: 1 m = 14 px -> 14m=196px, 10m=140px, recorte 6m=84px por 4m=56px
    x0, y0 = 92, 42
    w_tot, h_tot = 196, 140
    w_cut, h_cut = 84, 56
    w_top = w_tot - w_cut  # 112 (8 m)
    h_right = h_tot - h_cut  # 84 (6 m)

    # Área recortada (pátio de composteira tracejado)
    svg.rect(x0 + w_top, y0, w_cut, h_cut, fill=cut_grad, stroke="#94a3b8", stroke_width=1.6, dash="5,4")
    svg.text(x0 + w_top + w_cut / 2, y0 + h_cut / 2 + 4, "calçada", size=11, weight=600, fill="#64748b")

    # Polígono em L da horta verde
    pts = [
        (x0, y0),
        (x0 + w_top, y0),
        (x0 + w_top, y0 + h_cut),
        (x0 + w_tot, y0 + h_cut),
        (x0 + w_tot, y0 + h_tot),
        (x0, y0 + h_tot),
    ]
    svg.polygon(pts, fill=grass_grad, stroke="#14532d", stroke_width=2.6, extra=f'filter="{shadow}"')

    # Pequenos canteiros de girassóis estilizados dentro da horta
    for fx, fy in [(x0 + 34, y0 + 36), (x0 + 78, y0 + 36), (x0 + 34, y0 + 98), (x0 + 94, y0 + 98), (x0 + 154, y0 + 98)]:
        svg.circle(fx, fy, 9, fill="#fde047", stroke="#ca8a04", stroke_width=1.5)
        svg.circle(fx, fy, 4, fill="#78350f")

    # Dimensões bem espaçadas sem sobreposição
    svg.text(x0 + w_top / 2, y0 - 12, "8 m", size=13, weight=700, fill="#15803d")
    svg.text(x0 + w_top + w_cut / 2, y0 - 12, "6 m", size=12, weight=700, fill="#64748b")
    svg.text(x0 - 24, y0 + h_tot / 2 + 4, "10 m", size=13, weight=700, fill="#0f2452")
    svg.text(x0 + w_tot + 24, y0 + h_cut / 2 + 4, "4 m", size=12, weight=700, fill="#64748b")
    svg.text(x0 + w_tot + 24, y0 + h_cut + h_right / 2 + 4, "6 m", size=13, weight=700, fill="#15803d")
    svg.text(x0 + w_tot / 2, y0 + h_tot + 20, "14 m", size=13, weight=700, fill="#0f2452")

    svg.badge(200, 232, "Horta escolar em L (ângulos retos)", w=230, h=22, fill=th["emerald_soft"], stroke=th["emerald"], text_fill="#065f46", size=12, weight=700)
    return svg.render()


def build_svg_mural_patio() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=400,
        height=246,
        bg=th["bg"],
        bg_rx=12,
        aria_label=(
            "Ilustração de um mural de fachada escolar formado por uma base retangular de 12 m de largura "
            "por 5 m de altura encimada por um frontão triangular de 12 m de base e 3 m de altura."
        ),
    )
    wall_grad = svg.linear_gradient(
        "wallBlue",
        [("0%", "#dbeafe", None), ("100%", "#93c5fd", None)],
    )
    roof_grad = svg.linear_gradient(
        "roofAmber",
        [("0%", "#fef08a", None), ("100%", "#f59e0b", None)],
    )
    shadow = svg.add_soft_shadow("muralShadow", dy=2, blur=4, opacity=0.14)

    # Escala: 1 m = 18 px -> largura 12m=216px, retângulo h=5m=90px, triângulo h=3m=54px
    x0 = 92
    y_peak = 32
    y_mid = y_peak + 54   # 86
    y_bot = y_mid + 90    # 176
    w = 216

    # Frontão triangular dourado
    svg.polygon([(x0, y_mid), (x0 + w / 2, y_peak), (x0 + w, y_mid)], fill=roof_grad, stroke="#92400e", stroke_width=2.5, extra=f'filter="{shadow}"')
    # Base retangular azul celeste
    svg.rect(x0, y_mid, w, 90, fill=wall_grad, stroke="#1e3a8a", stroke_width=2.5)

    # Linha tracejada da altura do triângulo
    svg.line(x0 + w / 2, y_peak, x0 + w / 2, y_mid, stroke="#92400e", stroke_width=2.0, dash="5,4")
    svg.rect(x0 + w / 2, y_mid - 10, 10, 10, fill="none", stroke="#92400e", stroke_width=1.4)
    svg.text(x0 + w / 2 + 24, y_peak + 32, "3 m", size=13, weight=700, fill="#92400e")

    # Detalhes decorativos sutis de pinceladas/estrelas no mural (sem texto)
    svg.circle(x0 + 46, y_mid + 44, 14, fill="#60a5fa", fill_opacity=0.45, stroke="#2563eb", stroke_width=1.4)
    svg.circle(x0 + w - 46, y_mid + 44, 14, fill="#34d399", fill_opacity=0.45, stroke="#059669", stroke_width=1.4)
    svg.polygon([(x0 + w / 2, y_mid + 24), (x0 + w / 2 - 18, y_mid + 62), (x0 + w / 2 + 18, y_mid + 62)], fill="#fbbf24", fill_opacity=0.55, stroke="#d97706", stroke_width=1.4)

    # Cotas laterais e de base
    svg.text(x0 - 22, y_mid + 49, "5 m", size=13, weight=700, fill="#1e3a8a")
    svg.text(x0 + w + 22, y_mid + 49, "5 m", size=13, weight=700, fill="#1e3a8a")
    svg.text(x0 + w / 2, y_bot + 20, "12 m", size=13, weight=700, fill="#0f2452")

    svg.badge(200, 224, "Mural da biblioteca · frente total a pintar", w=256, h=22, fill=th["blue_soft"], stroke=th["blue"], text_fill="#1e3a8a", size=12, weight=700)
    return svg.render()


# ---------- 25 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    return [
        AbstractCard(
            officialRefId="cactus:2025:Fase Única:Nível A:Q01",
            olympiad="cactus", area="matematica", targetLevel="Nível A", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="teoria-dos-numeros", difficulty="facil",
            coreSkill="Maximizar o resultado ao segmentar um numeral de quatro dígitos com operadores de multiplicação.",
            mathematicalOrScientificMechanism="Avaliação exaustiva das 7 partições multiplicativas não vazias entre quatro algarismos fixos em ordem.",
            givenStructure="Numeral de quatro dígitos positivos em sequência fixa e regra de inserção de ao menos um sinal de multiplicação.",
            askedStructure="Maior produto alcançável entre todas as partições válidas.",
            inversionDirective="Usar quatro dígitos inéditos sem zero (1425) exigindo comparação entre produtos de 3x1 e 2x2 algarismos.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_a_ludico",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q02",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Calcular valor complementar após abater metade do custo total e uma arrecadação adicional.",
            mathematicalOrScientificMechanism="Restante = Total - (Total/2) - Aporte.",
            givenStructure="Custo integral de um evento estudantil, fração de metade coberta e valor já recolhido.",
            askedStructure="Quantia ainda necessária para fechar o custo.",
            inversionDirective="Ambientar em feira escolar de artesanato com valores reais em centenas de reais.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q03",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Aplicar proporcionalidade direta entre unidades produtivas idênticas e rendimento total.",
            mathematicalOrScientificMechanism="Taxa unitária r = Q1/n1; projeção Q2 = r * n2.",
            givenStructure="Produção conhecida de um pequeno grupo de canteiros escolares.",
            askedStructure="Produção projetada ao ampliar para um número maior de canteiros.",
            inversionDirective="Ambientar em viveiro escolar de mudas nativas com divisão unitária exata.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q04",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Determinar o saldo devedor a partir do custo de múltiplos itens iguais e de uma fração já quitada.",
            mathematicalOrScientificMechanism="Total = k * unitario; saldo = Total * (1 - p/q).",
            givenStructure="Quantidade de itens idênticos, preço unitário e fração já coberta.",
            askedStructure="Valor monetário restante a quitar.",
            inversionDirective="Ambientar na compra de instrumentos de percussão para banda escolar.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q05",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Avaliar combinação linear de dois blocos agrupados reduzindo cada agrupamento antes dos fatores externos.",
            mathematicalOrScientificMechanism="Prioridade algébrica de agrupamentos internos seguida de produtos inteiros e diferença terminal.",
            givenStructure="Fórmula de pontuação com dois grupos isolados multiplicados por pesos inteiros e um desconto fixo.",
            askedStructure="Pontuação inteira definitiva do competidor.",
            inversionDirective="Contextualizar como fórmula de pontuação em campeonato escolar de xadrez.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q06",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Determinar duração de percurso a partir da distância total e da velocidade média constante.",
            mathematicalOrScientificMechanism="t = d / v com quociente inteiro em horas.",
            givenStructure="Extensão de linha férrea turística em quilômetros e velocidade média em km/h.",
            askedStructure="Tempo exato de trajeto sem paradas.",
            inversionDirective="Usar cenário de trem turístico regional com números limpos.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q07",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Somar termos consecutivos de uma sequência geométrica de razão 2 até ultrapassar uma meta.",
            mathematicalOrScientificMechanism="S_n = a1 * (2^n - 1) >= Meta; encontrar o menor inteiro positivo n.",
            givenStructure="Depósito inicial mensal que dobra mês a mês e valor-alvo de um item.",
            askedStructure="Mês em que o total acumulado iguala ou supera a meta.",
            inversionDirective="Contextualizar na economia para adquirir uma bicicleta de passeio.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q08",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="probabilidade-estatistica", difficulty="medio",
            coreSkill="Comparar cinco frações de denominadores distintos para localizar o maior índice de sucesso.",
            mathematicalOrScientificMechanism="Redução ao denominador comum 120 para ordenar cinco razões próximas.",
            givenStructure="Cinco equipes escolares com frações distintas de aproveitamento em provas.",
            askedStructure="Equipe com maior taxa de aproveitamento.",
            inversionDirective="Ambientar em torneio escolar de arremesso de argolas com vencedor na última opção.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q09",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="logica", difficulty="medio",
            coreSkill="Identificar lei de formação alternada em sequência numérica para projetar termo futuro.",
            mathematicalOrScientificMechanism="Passos alternados +15 e -4 gerando ganho líquido de +11 a cada dois termos.",
            givenStructure="Primeiros seis termos de uma sequência numérica construída por regra alternada.",
            askedStructure="Décimo termo da sequência.",
            inversionDirective="Contextualizar como casas marcadas em trilha numérica de tabuleiro escolar.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q10",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="medio",
            coreSkill="Calcular fração remanescente de um orçamento e reparti-la igualmente entre participantes.",
            mathematicalOrScientificMechanism="Cota = Total * (1 - f) / k com divisão exata.",
            givenStructure="Custo total de equipamento didático, fração custeada por patrocínio e número de turmas rateando o restante.",
            askedStructure="Valor individual que cabe a cada turma.",
            inversionDirective="Ambientar na aquisição coletiva de lunetas para clube estudantil.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q12",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="medio",
            coreSkill="Transformar duração medida em ciclos diários completos para a escala sexagesimal mínima.",
            mathematicalOrScientificMechanism="Produto escalar D * 86400 via fatoração 24 * 60 * 60.",
            givenStructure="Período contínuo de observação botânica medido em ciclos de 24 horas.",
            askedStructure="Leitura total acumulada no visor do cronômetro na menor unidade do SI.",
            inversionDirective="Ambientar em experimento botânico escolar com três ciclos completos.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q13",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="geometria", difficulty="medio",
            coreSkill="Calcular área de polígono em L por subtração de retângulos e multiplicar pela densidade de plantio.",
            mathematicalOrScientificMechanism="Área = L1*W1 - L2*W2; total_mudas = Área * densidade.",
            givenStructure="Planta ilustrada de espaço escolar em L com todas as medidas externas e densidade por metro quadrado.",
            askedStructure="Quantidade total de mudas que cabem no espaço.",
            inversionDirective="Criar figura colorida original de horta de girassóis em L com dimensões inéditas (14x10 menos 6x4).",
            requiresFigure=True, figureArchetype="poligono_em_l_area",
            visualStyle="ilustracao_contextualizada", abstractionProfile="cactus_nivel_1_ilustrado",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q14",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="geometria", difficulty="medio",
            coreSkill="Decompor figura plana composta em retângulo e triângulo para calcular orçamento proporcional à área.",
            mathematicalOrScientificMechanism="Área = b*h_ret + (b*h_tri)/2; custo = Área * preço_m2.",
            givenStructure="Ilustração de fachada retangular com frontão triangular superior e preço da pintura por metro quadrado.",
            askedStructure="Valor total do material de pintura para cobrir toda a fachada.",
            inversionDirective="Contextualizar em pintura artística de mural da biblioteca escolar com figura colorida inédita.",
            requiresFigure=True, figureArchetype="fachada_retangulo_triangulo",
            visualStyle="ilustracao_contextualizada", abstractionProfile="cactus_nivel_1_ilustrado",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q16",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="dificil",
            coreSkill="Determinar o número de termos necessários para que a soma de uma progressão aritmética atinja um alvo exato.",
            mathematicalOrScientificMechanism="S_n = n*(2a1 + (n-1)r)/2 = Alvo com solução inteira única.",
            givenStructure="Coleta inicial na primeira semana, acréscimo fixo semanal e meta total acumulada.",
            askedStructure="Número de semanas para atingir exatamente a meta.",
            inversionDirective="Ambientar em gincana sustentável de tampinhas plásticas com razão 30 e meta exata.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q18",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="dificil",
            coreSkill="Relacionar extensão total de percurso, velocidade média e tempo acumulado de deslocamento.",
            mathematicalOrScientificMechanism="t = D / v com unidades coerentes em km e km/h.",
            givenStructure="Distância total de roteiro ciclístico e velocidade média constante.",
            askedStructure="Tempo total de pedalada em horas.",
            inversionDirective="Contextualizar em expedição ciclística litorânea dividida em etapas sem pausas contabilizadas.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q19",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="probabilidade-estatistica", difficulty="dificil",
            coreSkill="Calcular a probabilidade conjunta de três eventos independentes expressos em frações irredutíveis.",
            mathematicalOrScientificMechanism="P(A ∩ B ∩ C) = P(A) * P(B) * P(C) com simplificação cancelando fatores.",
            givenStructure="Três semáforos independentes com probabilidades fracionárias conhecidas de abrir no sinal verde.",
            askedStructure="Probabilidade fracionária de encontrar os três abertos em sequência.",
            inversionDirective="Ambientar no trajeto de ônibus escolar com três cruzamentos independentes.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q20",
            olympiad="cactus", area="matematica", targetLevel="Nível 1", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="probabilidade-estatistica", difficulty="dificil",
            coreSkill="Calcular média aritmética ponderada a partir de três notas e seus respectivos pesos.",
            mathematicalOrScientificMechanism="M = (p1*x1 + p2*x2 + p3*x3) / (p1 + p2 + p3) com soma de pesos igual a 10.",
            givenStructure="Notas obtidas por participante em três critérios artísticos e pesos correspondentes.",
            askedStructure="Nota final ponderada exata.",
            inversionDirective="Ambientar em festival estudantil de música com pesos 4, 3 e 3.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_1_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q01",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Somar quatro medidas decimais de massa expressas em quilogramas.",
            mathematicalOrScientificMechanism="Adição exata de quatro números decimais com duas casas decimais.",
            givenStructure="Massas individuais de quatro caixas de livros doados para feira literária.",
            askedStructure="Massa total transportada pelo carrinho.",
            inversionDirective="Ambientar em feira escolar de livros usados com decimais que formam soma limpa.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q02",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Determinar saldo financeiro faltante após abater metade do orçamento e um recurso adicional.",
            mathematicalOrScientificMechanism="Faltante = Total/2 - Recurso_local.",
            givenStructure="Custo de cobertura de quadra esportiva, contrapartida de metade e arrecadação comunitária.",
            askedStructure="Valor ainda necessário para iniciar a obra.",
            inversionDirective="Contextualizar em revitalização de quadra esportiva comunitária.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q03",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Estimar produção proporcional em escala ampliada usando regra de três direta.",
            mathematicalOrScientificMechanism="P2 = (P1 / n1) * n2 com taxa unitária inteira.",
            givenStructure="Massa de papel reciclado coletada por 15 escolas parceiras em um mês.",
            askedStructure="Massa esperada caso 40 escolas participem no mesmo ritmo médio.",
            inversionDirective="Contextualizar em rede municipal de coleta de papel para reciclagem.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q04",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Somar duas frações com denominadores diferentes e aplicar a fração complementar a um custo composto.",
            mathematicalOrScientificMechanism="Fração restante = 1 - (1/4 + 2/5) = 7/20 aplicada ao produto quantidade * unitário.",
            givenStructure="Quantidade e preço unitário de equipamentos de laboratório e duas frações já custeadas.",
            askedStructure="Quantia restante necessária para completar a compra.",
            inversionDirective="Ambientar na compra de oito microscópios escolares com denominadores 4 e 5.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q05",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Avaliar cálculo composto integrando expoentes inteiros, fatores distributivos e diferença agrupada.",
            mathematicalOrScientificMechanism="Cálculo de (a*b)^2 - c*(d - e) + 2^4 executando potências antes dos produtos e adições.",
            givenStructure="Fórmula fechada contendo potência de base composta, termo distributivo negativo e potência binária.",
            askedStructure="Inteiro exato correspondente à simplificação completa.",
            inversionDirective="Construir fórmula inédita com resposta centenária redonda e distratores de prioridade.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q06",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Unir três parcelas racionais disjuntas em um único quociente e traduzi-lo para taxa centesimal.",
            mathematicalOrScientificMechanism="1/4 + 3/10 + 1/5 = 15/20 = 3/4 equivalente a 75 partes em 100.",
            givenStructure="Parcelas fracionárias de adesão a três modais ecológicos de locomoção estudantil.",
            askedStructure="Participação combinada expressa na escala de 0 a 100.",
            inversionDirective="Ambientar em levantamento de mobilidade escolar resultando em taxa inteira exata.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q07",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="algebra", difficulty="facil",
            coreSkill="Calcular o menor número de meses para que uma poupança em PG de razão 2 ultrapasse uma meta.",
            mathematicalOrScientificMechanism="S_n = 15 * (2^n - 1) >= 460 -> n = 5 (S_5 = 465).",
            givenStructure="Valor guardado no primeiro mês com duplicação mensal e preço de um telescópio amador.",
            askedStructure="Mês em que o total poupado permite efetuar a compra.",
            inversionDirective="Ambientar na compra de um telescópio refletor para clube escolar.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q09",
            olympiad="cactus", area="matematica", targetLevel="Nível 2", targetPhase="Fase Única",
            targetType="multipla_escolha", topic="logica", difficulty="medio",
            coreSkill="Deduzir regra periódica alternada envolvendo inteiros negativos para calcular um termo futuro.",
            mathematicalOrScientificMechanism="Variações alternadas -15 e +8 produzindo queda líquida de -7 a cada par de etapas.",
            givenStructure="Sequência inicial de leituras numéricas de uma câmara fria de testes.",
            askedStructure="Valor da décima leitura registrada.",
            inversionDirective="Ambientar em ensaio térmico de laboratório escolar cruzando zero para valores negativos.",
            visualStyle="texto_puro", abstractionProfile="cactus_nivel_2_cotidiano",
        ),
    ]


# ---------- 25 Questões Autorais (Zona Limpa — 5A, 5B, 5C, 5D, 5E) ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # CAC1-01 (D)
        StagedCandidate(
            candidateId="CAC1-01",
            officialRefId="cactus:2025:Fase Única:Nível A:Q01",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="gincana de cartões numéricos na semana da matemática",
            question=AuthorQuestionPayload(
                title="Maior produto possível com os algarismos da ficha 1425",
                statement=(
                    "Em uma brincadeira da semana da matemática, o professor escreveu no quadro o número $1425$ "
                    "e desafiou a turma a inserir um ou mais sinais de multiplicação ($\\times$) entre seus algarismos, "
                    "sem trocar a ordem deles. Por exemplo, inserindo dois sinais, é possível formar "
                    "$14 \\times 2 \\times 5 = 140$.\n\n"
                    "Qual é o maior produto que um estudante consegue obter seguindo essa regra?"
                ),
                olympiad="cactus", level="Nível A", topic="teoria-dos-numeros", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$350$"),
                    QuestionOption(label="B", text="$425$"),
                    QuestionOption(label="C", text="$570$"),
                    QuestionOption(label="D", text="$710$"),
                    QuestionOption(label="E", text="$850$"),
                ],
                correctOption="D",
                hint="Teste todas as formas de colocar apenas um sinal de multiplicação entre os dígitos de $1425$, pois juntar mais dígitos costuma gerar fatores maiores.",
                authorSolution=(
                    "Listando todas as possibilidades de inserir ao menos um sinal de multiplicação em $1425$:\n\n"
                    "- Um sinal: $1 \\times 425 = 425$; $14 \\times 25 = 350$; $142 \\times 5 = 710$.\n"
                    "- Dois sinais: $1 \\times 4 \\times 25 = 100$; $1 \\times 42 \\times 5 = 210$; $14 \\times 2 \\times 5 = 140$.\n"
                    "- Três sinais: $1 \\times 4 \\times 2 \\times 5 = 40$.\n\n"
                    "O maior produto obtido é $142 \\times 5 = 710$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "digits = '1425'\n"
                "prods = []\n"
                "for mask in range(1, 8):\n"
                "    expr = digits[0]\n"
                "    for i in range(3):\n"
                "        if mask & (1 << i): expr += '*'\n"
                "        expr += digits[i+1]\n"
                "    prods.append(eval(expr))\n"
                "ans = max(prods)\n"
                "RESULT = str(ans)\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (ans == 710)\n"
            ),
            proofExpectedAnswer="710",
        ),
        # CAC1-02 (A)
        StagedCandidate(
            candidateId="CAC1-02",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q02",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="organização da mostra cultural de artesanato escolar",
            question=AuthorQuestionPayload(
                title="Saldo restante para montar a tenda da mostra cultural",
                statement=(
                    "Os estudantes do $6^\\circ$ ano planejam montar uma tenda coberta para a mostra cultural da "
                    "escola, com custo total de R$ 1.240,00. A associação de famílias confirmou que pagará "
                    "exatamente a metade desse valor, e uma rifa organizada pela turma arrecadou R$ 440,00.\n\n"
                    "Quantos reais ainda faltam para a turma completar o valor total da tenda?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 180,00"),
                    QuestionOption(label="B", text="R$ 210,00"),
                    QuestionOption(label="C", text="R$ 240,00"),
                    QuestionOption(label="D", text="R$ 280,00"),
                    QuestionOption(label="E", text="R$ 320,00"),
                ],
                correctOption="A",
                hint="Calcule primeiro a metade de R$ 1.240,00 e depois subtraia também o valor arrecadado na rifa.",
                authorSolution=(
                    "A metade do custo total coberta pela associação de famílias vale:\n\n"
                    "$$\\frac{1\\,240}{2} = 620\\text{ reais}.$$\n\n"
                    "Descontando também os R$ 440,00 arrecadados na rifa, resta:\n\n"
                    "$$620 - 440 = 180\\text{ reais}.$$\n\n"
                    "Portanto, ainda faltam R$ 180,00 (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "faltam = 1240 - 1240 // 2 - 440\n"
                "RESULT = str(faltam)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (faltam == 180)\n"
            ),
            proofExpectedAnswer="180",
        ),
        # CAC1-03 (C)
        StagedCandidate(
            candidateId="CAC1-03",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q03",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="viveiro escolar de mudas nativas no pátio",
            question=AuthorQuestionPayload(
                title="Produção proporcional de mudas no viveiro da escola",
                statement=(
                    "No viveiro comunitário de uma escola, $4$ bancadas idênticas produzem juntas $96$ mudas de "
                    "ipê por bimestre. Para atender à campanha de arborização do bairro, a equipe escolar vai "
                    "instalar $15$ bancadas do mesmo tipo e com a mesma capacidade.\n\n"
                    "Mantida essa proporção, quantas mudas de ipê serão produzidas por bimestre?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$288$"),
                    QuestionOption(label="B", text="$324$"),
                    QuestionOption(label="C", text="$360$"),
                    QuestionOption(label="D", text="$384$"),
                    QuestionOption(label="E", text="$420$"),
                ],
                correctOption="C",
                hint="Descubra quantas mudas cada bancada produz sozinha antes de multiplicar por $15$.",
                authorSolution=(
                    "Cada bancada produz:\n\n"
                    "$$\\frac{96}{4} = 24\\text{ mudas por bimestre}.$$\n\n"
                    "Com $15$ bancadas idênticas, a produção bimestral será:\n\n"
                    "$$15 \\cdot 24 = 360\\text{ mudas}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "total = (96 // 4) * 15\n"
                "RESULT = str(total)\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (total == 360)\n"
            ),
            proofExpectedAnswer="360",
        ),
        # CAC1-04 (B)
        StagedCandidate(
            candidateId="CAC1-04",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q04",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="aquisição de instrumentos de percussão para fanfarra",
            question=AuthorQuestionPayload(
                title="Saldo a pagar pelos tambores da fanfarra estudantil",
                statement=(
                    "A fanfarra de uma escola encomendou $6$ tambores novos, pagando R$ 150,00 por unidade. "
                    "Com o caixa da apresentação de fim de semestre, o grupo já quitou $\\dfrac{2}{3}$ do valor "
                    "total da encomenda.\n\n"
                    "Quanto ainda precisa ser pago para quitar integralmente os $6$ tambores?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 250,00"),
                    QuestionOption(label="B", text="R$ 300,00"),
                    QuestionOption(label="C", text="R$ 350,00"),
                    QuestionOption(label="D", text="R$ 450,00"),
                    QuestionOption(label="E", text="R$ 600,00"),
                ],
                correctOption="B",
                hint="Calcule o valor total dos $6$ tambores e observe que falta pagar $\\dfrac{1}{3}$ desse total.",
                authorSolution=(
                    "O custo total dos $6$ tambores é:\n\n"
                    "$$6 \\cdot 150 = 900\\text{ reais}.$$\n\n"
                    "Como já foram pagos $\\dfrac{2}{3}$ do total, resta pagar $1 - \\dfrac{2}{3} = \\dfrac{1}{3}$:\n\n"
                    "$$\\frac{1}{3} \\cdot 900 = 300\\text{ reais}.$$\n\n"
                    "Portanto, faltam R$ 300,00 (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "saldo = 6 * 150 * (1 - Fraction(2, 3))\n"
                "RESULT = str(saldo)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (saldo == 300)\n"
            ),
            proofExpectedAnswer="300",
        ),
        # CAC1-05 (A)
        StagedCandidate(
            candidateId="CAC1-05",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q05",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="regra de pontuação em clube escolar de xadrez",
            question=AuthorQuestionPayload(
                title="Pontuação final na expressão do torneio de xadrez",
                statement=(
                    "Para calcular o índice de desempenho de cada participante no torneio escolar de xadrez, "
                    "os organizadores aplicaram a seguinte expressão numérica para a campanha de Beatriz:\n\n"
                    "$$P = 4 \\cdot (18 - 5) + 3 \\cdot (9 + 2) - 17.$$\n\n"
                    "Qual foi o valor exato da pontuação $P$ obtida por Beatriz?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$68$"),
                    QuestionOption(label="B", text="$72$"),
                    QuestionOption(label="C", text="$76$"),
                    QuestionOption(label="D", text="$85$"),
                    QuestionOption(label="E", text="$102$"),
                ],
                correctOption="A",
                hint="Resolva primeiro as contas dentro de cada parêntese, depois as multiplicações e, por fim, a soma e a subtração.",
                authorSolution=(
                    "Seguindo a ordem correta das operações:\n\n"
                    "$$P = 4 \\cdot 13 + 3 \\cdot 11 - 17$$\n\n"
                    "$$P = 52 + 33 - 17 = 85 - 17 = 68.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "P = 4 * (18 - 5) + 3 * (9 + 2) - 17\n"
                "RESULT = str(P)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (P == 68)\n"
            ),
            proofExpectedAnswer="68",
        ),
        # CAC1-06 (C)
        StagedCandidate(
            candidateId="CAC1-06",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q06",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="excursão pedagógica em trem turístico regional",
            question=AuthorQuestionPayload(
                title="Duração da viagem no trem turístico entre duas serras",
                statement=(
                    "Uma linha de trem turístico liga duas cidades históricas separadas por uma ferrovia de "
                    "$420\\text{ km}$. Em um percurso expresso sem paradas intermediárias, a composição mantém "
                    "velocidade média constante de $70\\text{ km/h}$.\n\n"
                    "Quantas horas dura esse trajeto completo?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$4\\text{ h}$"),
                    QuestionOption(label="B", text="$5\\text{ h}$"),
                    QuestionOption(label="C", text="$6\\text{ h}$"),
                    QuestionOption(label="D", text="$7\\text{ h}$"),
                    QuestionOption(label="E", text="$8\\text{ h}$"),
                ],
                correctOption="C",
                hint="Divida a distância total ($420\\text{ km}$) pela velocidade média ($70\\text{ km/h}$).",
                authorSolution=(
                    "Usando a relação entre distância, velocidade média e tempo ($t = \\dfrac{d}{v}$):\n\n"
                    "$$t = \\frac{420}{70} = 6\\text{ horas}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "t = 420 // 70\n"
                "assert 70 * t == 420\n"
                "RESULT = str(t)\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (t == 6)\n"
            ),
            proofExpectedAnswer="6",
        ),
        # CAC1-07 (B)
        StagedCandidate(
            candidateId="CAC1-07",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q07",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="economia mensal para comprar uma bicicleta de passeio",
            question=AuthorQuestionPayload(
                title="Cofrinho dobrado mês a mês para comprar um patins",
                statement=(
                    "Mateus decidiu guardar dinheiro em um cofrinho para comprar um par de patins que custa "
                    "R$ 350,00. No $1^\\circ$ mês, ele depositou R$ 12,00 e, a cada mês seguinte, depositou "
                    "exatamente o dobro do valor colocado no mês anterior.\n\n"
                    "Ao final de qual mês o total acumulado no cofrinho de Mateus atingirá ou ultrapassará "
                    "pela primeira vez os R$ 350,00?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$4^\\circ\\text{ mês}$"),
                    QuestionOption(label="B", text="$5^\\circ\\text{ mês}$"),
                    QuestionOption(label="C", text="$6^\\circ\\text{ mês}$"),
                    QuestionOption(label="D", text="$7^\\circ\\text{ mês}$"),
                    QuestionOption(label="E", text="$8^\\circ\\text{ mês}$"),
                ],
                correctOption="B",
                hint="Some os depósitos acumulados mês após mês ($12$, depois $+24$, depois $+48$, e assim por diante).",
                authorSolution=(
                    "Acompanhando o depósito de cada mês e o saldo acumulado:\n\n"
                    "- $1^\\circ$ mês: depósito R$ 12,00 $\\rightarrow$ acumulado R$ 12,00.\n"
                    "- $2^\\circ$ mês: depósito R$ 24,00 $\\rightarrow$ acumulado R$ 36,00.\n"
                    "- $3^\\circ$ mês: depósito R$ 48,00 $\\rightarrow$ acumulado R$ 84,00.\n"
                    "- $4^\\circ$ mês: depósito R$ 96,00 $\\rightarrow$ acumulado R$ 180,00.\n"
                    "- $5^\\circ$ mês: depósito R$ 192,00 $\\rightarrow$ acumulado R$ 372,00.\n\n"
                    "Como R$ 180,00 ainda é insuficiente e R$ 372,00 supera R$ 350,00, a meta é alcançada no "
                    "$5^\\circ$ mês (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "acc, dep, mes = 0, 12, 0\n"
                "while acc < 350:\n"
                "    mes += 1\n"
                "    acc += dep\n"
                "    dep *= 2\n"
                "RESULT = str(mes)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (mes == 5 and acc == 372)\n"
            ),
            proofExpectedAnswer="5",
        ),
        # CAC1-08 (E)
        StagedCandidate(
            candidateId="CAC1-08",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q08",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="gincana escolar de arremesso de argolas",
            question=AuthorQuestionPayload(
                title="Maior aproveitamento no torneio escolar de argolas",
                statement=(
                    "Na prova de arremesso de argolas da gincana escolar, cinco equipes registraram as seguintes "
                    "frações de acertos em relação ao total de tentativas:\n\n"
                    "- Equipe 1: $\\dfrac{13}{24}$\n"
                    "- Equipe 2: $\\dfrac{11}{20}$\n"
                    "- Equipe 3: $\\dfrac{7}{12}$\n"
                    "- Equipe 4: $\\dfrac{3}{5}$\n"
                    "- Equipe 5: $\\dfrac{5}{8}$\n\n"
                    "Qual equipe conquistou o melhor índice de aproveitamento nessa prova?"
                ),
                olympiad="cactus", level="Nível 1", topic="probabilidade-estatistica", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Equipe 1"),
                    QuestionOption(label="B", text="Equipe 2"),
                    QuestionOption(label="C", text="Equipe 3"),
                    QuestionOption(label="D", text="Equipe 4"),
                    QuestionOption(label="E", text="Equipe 5"),
                ],
                correctOption="E",
                hint="Converta todas as cinco frações para o denominador comum $120$ e compare os numeradores.",
                authorSolution=(
                    "Como $\\operatorname{mmc}(24, 20, 12, 5, 8) = 120$, reescrevemos cada fração com denominador $120$:\n\n"
                    "- Equipe 1: $\\dfrac{13}{24} = \\dfrac{65}{120}$\n"
                    "- Equipe 2: $\\dfrac{11}{20} = \\dfrac{66}{120}$\n"
                    "- Equipe 3: $\\dfrac{7}{12} = \\dfrac{70}{120}$\n"
                    "- Equipe 4: $\\dfrac{3}{5} = \\dfrac{72}{120}$\n"
                    "- Equipe 5: $\\dfrac{5}{8} = \\dfrac{75}{120}$\n\n"
                    "A maior fração é $\\dfrac{75}{120} = \\dfrac{5}{8}$, obtida pela Equipe 5 (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "f = {'A': Fraction(13,24), 'B': Fraction(11,20), 'C': Fraction(7,12), 'D': Fraction(3,5), 'E': Fraction(5,8)}\n"
                "best = max(f, key=f.get)\n"
                "RESULT = f'{best}:{f[best]}'\n"
                "CORRECT_LABEL = best\n"
                "OPTIONS_CHECK = (best == 'E' and len(set(f.values())) == 5)\n"
            ),
            proofExpectedAnswer="E:5/8",
        ),
        # CAC1-09 (D)
        StagedCandidate(
            candidateId="CAC1-09",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q09",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="trilha numerada de jogo cooperativo de tabuleiro",
            question=AuthorQuestionPayload(
                title="Décima casa da trilha numérica com regra alternada",
                statement=(
                    "Em um jogo cooperativo de tabuleiro, um peão percorre casas numeradas seguindo sempre a "
                    "mesma regra alternada de saltos. Os seis primeiros números visitados foram:\n\n"
                    "$$7,\\; 22,\\; 18,\\; 33,\\; 29,\\; 44,\\; \\dots$$\n\n"
                    "Mantendo exatamente esse padrão, qual será o $10^\\circ$ número dessa sequência?"
                ),
                olympiad="cactus", level="Nível 1", topic="logica", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$51$"),
                    QuestionOption(label="B", text="$55$"),
                    QuestionOption(label="C", text="$62$"),
                    QuestionOption(label="D", text="$66$"),
                    QuestionOption(label="E", text="$70$"),
                ],
                correctOption="D",
                hint="Observe a diferença entre termos vizinhos: primeiro soma-se $15$, depois subtrai-se $4$, repetindo sempre essa alternância.",
                authorSolution=(
                    "Analisando as passagens consecutivas, percebemos a regra alternada $+15$ e $-4$:\n\n"
                    "- $1^\\circ$ termo: $7$\n"
                    "- $2^\\circ$ termo: $7 + 15 = 22$\n"
                    "- $3^\\circ$ termo: $22 - 4 = 18$\n"
                    "- $4^\\circ$ termo: $18 + 15 = 33$\n"
                    "- $5^\\circ$ termo: $33 - 4 = 29$\n"
                    "- $6^\\circ$ termo: $29 + 15 = 44$\n"
                    "- $7^\\circ$ termo: $44 - 4 = 40$\n"
                    "- $8^\\circ$ termo: $40 + 15 = 55$\n"
                    "- $9^\\circ$ termo: $55 - 4 = 51$\n"
                    "- $10^\\circ$ termo: $51 + 15 = 66$\n\n"
                    "Portanto, o $10^\\circ$ número é $66$ (alternativa D)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "seq = [7]\n"
                "for i in range(9):\n"
                "    seq.append(seq[-1] + (15 if i % 2 == 0 else -4))\n"
                "assert seq[:6] == [7, 22, 18, 33, 29, 44]\n"
                "RESULT = str(seq[9])\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (seq[9] == 66)\n"
            ),
            proofExpectedAnswer="66",
        ),
        # CAC1-10 (A)
        StagedCandidate(
            candidateId="CAC1-10",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q10",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="aquisição coletiva de lunetas para o clube de ciências",
            question=AuthorQuestionPayload(
                title="Rateio igualitário de lunetas entre cinco turmas",
                statement=(
                    "Cinco turmas do Ensino Fundamental decidiram comprar um conjunto de lunetas didáticas no "
                    "valor total de R$ 6.400,00. Uma doação de ex-estudantes cobriu $\\dfrac{3}{8}$ desse custo, "
                    "e o valor restante foi dividido igualmente entre as $5$ turmas.\n\n"
                    "Quanto cada turma precisou contribuir?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 800,00"),
                    QuestionOption(label="B", text="R$ 960,00"),
                    QuestionOption(label="C", text="R$ 1.000,00"),
                    QuestionOption(label="D", text="R$ 1.200,00"),
                    QuestionOption(label="E", text="R$ 1.280,00"),
                ],
                correctOption="A",
                hint="Se $\\dfrac{3}{8}$ foram pagos pela doação, as $5$ turmas dividem igualmente os $\\dfrac{5}{8}$ restantes.",
                authorSolution=(
                    "A fração restante a ser paga pelas turmas é $1 - \\dfrac{3}{8} = \\dfrac{5}{8}$ do valor total:\n\n"
                    "$$\\frac{5}{8} \\cdot 6\\,400 = 5 \\cdot 800 = 4\\,000\\text{ reais}.$$\n\n"
                    "Dividindo R$ 4.000,00 igualmente entre as $5$ turmas:\n\n"
                    "$$\\frac{4\\,000}{5} = 800\\text{ reais por turma}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "cota = (6400 * (1 - Fraction(3, 8))) / 5\n"
                "RESULT = str(cota)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (cota == 800)\n"
            ),
            proofExpectedAnswer="800",
        ),
        # CAC1-11 (D)
        StagedCandidate(
            candidateId="CAC1-11",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q12",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="experimento cronometrado de germinação na estufa escolar",
            question=AuthorQuestionPayload(
                title="Cronômetro em segundos durante três dias de germinação",
                statement=(
                    "Na aula de Ciências, um cronômetro digital registrou sem interrupção o desenvolvimento de "
                    "sementes de feijão durante exatamente $3$ dias completos (considerando cada dia com $24$ horas).\n\n"
                    "Ao final desses $3$ dias, quantos segundos o cronômetro marcou?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$86\\,400\\text{ s}$"),
                    QuestionOption(label="B", text="$172\\,800\\text{ s}$"),
                    QuestionOption(label="C", text="$216\\,000\\text{ s}$"),
                    QuestionOption(label="D", text="$259\\,200\\text{ s}$"),
                    QuestionOption(label="E", text="$345\\,600\\text{ s}$"),
                ],
                correctOption="D",
                hint="Cada hora possui $60 \\cdot 60 = 3\\,600$ segundos; multiplique pelas $24$ horas de um dia e depois por $3$.",
                authorSolution=(
                    "Em $1$ dia completo há $24$ horas, cada hora tem $60$ minutos e cada minuto tem $60$ segundos:\n\n"
                    "$$1\\text{ dia} = 24 \\cdot 60 \\cdot 60 = 86\\,400\\text{ segundos}.$$\n\n"
                    "Em $3$ dias completos, o tempo decorrido é:\n\n"
                    "$$3 \\cdot 86\\,400 = 259\\,200\\text{ segundos}.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "seg = 3 * 24 * 60 * 60\n"
                "RESULT = str(seg)\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (seg == 259200)\n"
            ),
            proofExpectedAnswer="259200",
        ),
        # CAC1-12 (C) — COM SVG COLORIDO
        StagedCandidate(
            candidateId="CAC1-12",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q13",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="plantio de girassóis na horta escolar em formato de L",
            question=AuthorQuestionPayload(
                title="Quantidade de mudas de girassol na horta em formato de L",
                statement=(
                    "A turma do $7^\\circ$ ano reservou um canteiro em formato de L no pátio da escola, "
                    "com todos os cantos em ângulo reto e medidas mostradas na planta abaixo. O espaço recortado "
                    "de $6\\text{ m} \\times 4\\text{ m}$ corresponde à calçada de acesso.\n\n"
                    "Sabendo que serão plantadas exatamente $3$ mudas de girassol em cada metro quadrado da "
                    "horta verde, quantas mudas serão plantadas ao todo?"
                ),
                olympiad="cactus", level="Nível 1", topic="geometria", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$288$"),
                    QuestionOption(label="B", text="$312$"),
                    QuestionOption(label="C", text="$348$"),
                    QuestionOption(label="D", text="$384$"),
                    QuestionOption(label="E", text="$420$"),
                ],
                correctOption="C",
                hint="Calcule a área do retângulo completo ($14\\text{ m} \\times 10\\text{ m}$), subtraia a área da calçada ($6\\text{ m} \\times 4\\text{ m}$) e multiplique por $3$.",
                authorSolution=(
                    "A horta em L corresponde a um retângulo de $14\\text{ m}$ por $10\\text{ m}$ menos a área "
                    "retangular da calçada de $6\\text{ m}$ por $4\\text{ m}$:\n\n"
                    "$$A_{\\text{horta}} = 14 \\cdot 10 - 6 \\cdot 4 = 140 - 24 = 116\\text{ m}^2.$$\n\n"
                    "Como cabem $3$ mudas de girassol por metro quadrado, o total de mudas é:\n\n"
                    "$$116 \\cdot 3 = 348\\text{ mudas}.$$\n\n"
                    "Alternativa correta: C."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/horta-escolar-em-l.svg",
                    alt="Planta colorida de horta escolar em formato de L com dimensões externas de 14 m por 10 m e calçada recortada de 6 m por 4 m no canto superior direito.",
                    caption="Figura — Planta da horta escolar em L.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "area = 14 * 10 - 6 * 4\n"
                "area_check = 8 * 10 + 6 * 6\n"
                "assert area == area_check == 116\n"
                "mudas = area * 3\n"
                "RESULT = str(mudas)\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (mudas == 348)\n"
            ),
            proofExpectedAnswer="348",
            visualQaStatus="pending",
        ),
        # CAC1-13 (E) — COM SVG COLORIDO
        StagedCandidate(
            candidateId="CAC1-13",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q14",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="pintura artística do mural da biblioteca escolar",
            question=AuthorQuestionPayload(
                title="Orçamento da tinta para o mural da biblioteca escolar",
                statement=(
                    "Os estudantes vão pintar um grande mural artístico na fachada da biblioteca escolar, "
                    "composta por uma parede retangular de $12\\text{ m}$ de largura por $5\\text{ m}$ de altura "
                    "e um frontão triangular superior de $12\\text{ m}$ de base e $3\\text{ m}$ de altura, "
                    "conforme ilustrado abaixo.\n\n"
                    "Se o custo da tinta e dos pincéis equivale a R$ 25,00 por metro quadrado pintado, qual será "
                    "o custo total para cobrir toda a fachada do mural?"
                ),
                olympiad="cactus", level="Nível 1", topic="geometria", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 1.500,00"),
                    QuestionOption(label="B", text="R$ 1.650,00"),
                    QuestionOption(label="C", text="R$ 1.800,00"),
                    QuestionOption(label="D", text="R$ 1.900,00"),
                    QuestionOption(label="E", text="R$ 1.950,00"),
                ],
                correctOption="E",
                hint="Some a área do retângulo ($12 \\cdot 5$) com a área do triângulo ($\\dfrac{12 \\cdot 3}{2}$) antes de multiplicar pelo preço por metro quadrado.",
                authorSolution=(
                    "Calculando as áreas das duas partes do mural:\n\n"
                    "- Parede retangular: $A_1 = 12 \\cdot 5 = 60\\text{ m}^2$.\n"
                    "- Frontão triangular: $A_2 = \\dfrac{12 \\cdot 3}{2} = 18\\text{ m}^2$.\n\n"
                    "A área total a ser pintada é:\n\n"
                    "$$A_{\\text{total}} = 60 + 18 = 78\\text{ m}^2.$$\n\n"
                    "Multiplicando pelo custo de R$ 25,00 por metro quadrado:\n\n"
                    "$$78 \\cdot 25 = 1\\,950\\text{ reais}.$$\n\n"
                    "Portanto, o custo total será R$ 1.950,00 (alternativa E)."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/mural-patio-composto.svg",
                    alt="Ilustração colorida da fachada da biblioteca escolar composta por base retangular de 12 m por 5 m e frontão triangular superior de base 12 m e altura 3 m.",
                    caption="Figura — Dimensões da fachada do mural da biblioteca.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "area = 12 * 5 + (12 * 3) // 2\n"
                "custo = area * 25\n"
                "assert area == 78\n"
                "RESULT = str(custo)\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (custo == 1950)\n"
            ),
            proofExpectedAnswer="1950",
            visualQaStatus="pending",
        ),
        # CAC1-14 (C)
        StagedCandidate(
            candidateId="CAC1-14",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q16",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="coleta seletiva semanal de tampinhas plásticas na escola",
            question=AuthorQuestionPayload(
                title="Semanas de campanha para atingir a meta de tampinhas",
                statement=(
                    "Em uma campanha solidária de coleta de tampinhas plásticas, uma turma reuniu $60$ tampinhas "
                    "na $1^\\text{a}$ semana. Empolgados com o projeto, os estudantes aumentaram a arrecadação em "
                    "exatamente $30$ tampinhas a cada nova semana ($90$ na $2^\\text{a}$ semana, $120$ na $3^\\text{a}$ "
                    "semana, e assim sucessivamente).\n\n"
                    "Ao final de quantas semanas o total acumulado de tampinhas atingirá exatamente $1\\,050$ unidades?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5\\text{ semanas}$"),
                    QuestionOption(label="B", text="$6\\text{ semanas}$"),
                    QuestionOption(label="C", text="$7\\text{ semanas}$"),
                    QuestionOption(label="D", text="$8\\text{ semanas}$"),
                    QuestionOption(label="E", text="$9\\text{ semanas}$"),
                ],
                correctOption="C",
                hint="Some semana a semana ($60 + 90 + 120 + \\dots$) ou use a soma da progressão aritmética de razão $30$.",
                authorSolution=(
                    "Somando a arrecadação semana a semana:\n\n"
                    "- Semana 1: $60$ (acumulado: $60$)\n"
                    "- Semana 2: $90$ (acumulado: $150$)\n"
                    "- Semana 3: $120$ (acumulado: $270$)\n"
                    "- Semana 4: $150$ (acumulado: $420$)\n"
                    "- Semana 5: $180$ (acumulado: $600$)\n"
                    "- Semana 6: $210$ (acumulado: $810$)\n"
                    "- Semana 7: $240$ (acumulado: $1\\,050$)\n\n"
                    "Pela fórmula da progressão aritmética, $S_7 = \\dfrac{(60 + 240) \\cdot 7}{2} = 150 \\cdot 7 = 1\\,050$. "
                    "Portanto, serão necessárias $7$ semanas (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "acc, n = 0, 0\n"
                "while acc < 1050:\n"
                "    n += 1\n"
                "    acc += 60 + 30 * (n - 1)\n"
                "assert acc == 1050\n"
                "RESULT = str(n)\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (n == 7)\n"
            ),
            proofExpectedAnswer="7",
        ),
        # CAC1-15 (B)
        StagedCandidate(
            candidateId="CAC1-15",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q18",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="expedição ciclística educativa pelo litoral",
            question=AuthorQuestionPayload(
                title="Tempo acumulado de pedalada na expedição litorânea",
                statement=(
                    "Um grupo de cicloturismo planejou percorrer uma ciclovia litorânea de $450\\text{ km}$ de "
                    "extensão total. Durante os trechos em movimento, o pelotão consegue manter velocidade média "
                    "constante de $18\\text{ km/h}$.\n\n"
                    "Desconsiderando as pausas para descanso, quantas horas efetivas de pedalada serão necessárias "
                    "para completar todo o percurso?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$20\\text{ h}$"),
                    QuestionOption(label="B", text="$25\\text{ h}$"),
                    QuestionOption(label="C", text="$28\\text{ h}$"),
                    QuestionOption(label="D", text="$30\\text{ h}$"),
                    QuestionOption(label="E", text="$32\\text{ h}$"),
                ],
                correctOption="B",
                hint="Divida $450\\text{ km}$ por $18\\text{ km/h}$; simplificar numerador e denominador por $9$ facilita a conta.",
                authorSolution=(
                    "O tempo efetivo de deslocamento é a razão entre a extensão total e a velocidade média:\n\n"
                    "$$t = \\frac{450}{18} = \\frac{50}{2} = 25\\text{ horas}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "t = 450 // 18\n"
                "assert 18 * t == 450\n"
                "RESULT = str(t)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (t == 25)\n"
            ),
            proofExpectedAnswer="25",
        ),
        # CAC1-16 (B)
        StagedCandidate(
            candidateId="CAC1-16",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q19",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="trajeto diário de ônibus escolar por três cruzamentos",
            question=AuthorQuestionPayload(
                title="Três semáforos verdes seguidos no caminho da escola",
                statement=(
                    "No percurso até a escola, um ônibus passa por três semáforos que operam de maneira "
                    "totalmente independente. A probabilidade de o veículo encontrar aberto (sinal verde) "
                    "o $1^\\circ$ semáforo é $\\dfrac{1}{2}$, o $2^\\circ$ é $\\dfrac{2}{3}$ e o $3^\\circ$ é $\\dfrac{3}{5}$.\n\n"
                    "Em uma manhã qualquer, qual é a probabilidade de o ônibus encontrar os três semáforos "
                    "abertos em sequência?"
                ),
                olympiad="cactus", level="Nível 1", topic="probabilidade-estatistica", difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{6}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{5}$"),
                    QuestionOption(label="C", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="D", text="$\\dfrac{3}{10}$"),
                    QuestionOption(label="E", text="$\\dfrac{2}{5}$"),
                ],
                correctOption="B",
                hint="Para eventos independentes que precisam acontecer juntos, multiplique as três probabilidades e simplifique os fatores comuns.",
                authorSolution=(
                    "Como os três semáforos funcionam de forma independente, a probabilidade de todos estarem "
                    "verdes é o produto das probabilidades individuais:\n\n"
                    "$$P = \\frac{1}{2} \\cdot \\frac{2}{3} \\cdot \\frac{3}{5} = \\frac{6}{30} = \\frac{1}{5}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "p = Fraction(1, 2) * Fraction(2, 3) * Fraction(3, 5)\n"
                "RESULT = str(p)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (p == Fraction(1, 5))\n"
            ),
            proofExpectedAnswer="1/5",
        ),
        # CAC1-17 (D)
        StagedCandidate(
            candidateId="CAC1-17",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q20",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="festival estudantil de música autoral",
            question=AuthorQuestionPayload(
                title="Nota ponderada da banda no festival escolar de música",
                statement=(
                    "No festival escolar de música, a pontuação definitiva de cada grupo resulta da média ponderada de "
                    "três quesitos: Harmonia (peso $4$), Ritmo (peso $3$) e Criatividade (peso $3$). "
                    "Uma banda estudantil recebeu $8{,}5$ em Harmonia, $7{,}0$ em Ritmo e $9{,}0$ em Criatividade.\n\n"
                    "Qual foi o escore ponderado obtido por essa banda?"
                ),
                olympiad="cactus", level="Nível 1", topic="probabilidade-estatistica", difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7{,}8$"),
                    QuestionOption(label="B", text="$8{,}0$"),
                    QuestionOption(label="C", text="$8{,}1$"),
                    QuestionOption(label="D", text="$8{,}2$"),
                    QuestionOption(label="E", text="$8{,}5$"),
                ],
                correctOption="D",
                hint="Multiplique cada nota pelo seu peso, some os três produtos e divida pela soma dos pesos ($4 + 3 + 3 = 10$).",
                authorSolution=(
                    "Calculando a média aritmética ponderada:\n\n"
                    "$$M = \\frac{4 \\cdot 8{,}5 + 3 \\cdot 7{,}0 + 3 \\cdot 9{,}0}{4 + 3 + 3} "
                    "= \\frac{34 + 21 + 27}{10} = \\frac{82}{10} = 8{,}2.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "m = (4*Fraction(17,2) + 3*7 + 3*9) / (4 + 3 + 3)\n"
                "RESULT = f'{float(m):.1f}'\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (m == Fraction(41, 5))\n"
            ),
            proofExpectedAnswer="8.2",
        ),
        # CAC1-18 (C)
        StagedCandidate(
            candidateId="CAC1-18",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q01",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="feira solidária de troca de livros usados",
            question=AuthorQuestionPayload(
                title="Massa total das caixas de livros na feira de trocas",
                statement=(
                    "Para organizar a feira anual de trocas de livros usados, um grupo de voluntários empilhou "
                    "quatro caixas de papelão em um carrinho de mão, com as seguintes massas registradas na balança:\n\n"
                    "- Caixa de romances: $4{,}65\\text{ kg}$;\n"
                    "- Caixa de quadrinhos: $5{,}80\\text{ kg}$;\n"
                    "- Caixa de enciclopédias: $3{,}95\\text{ kg}$;\n"
                    "- Caixa de contos: $6{,}40\\text{ kg}$.\n\n"
                    "Qual é a massa total, em quilogramas, carregada no carrinho?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$19{,}80\\text{ kg}$"),
                    QuestionOption(label="B", text="$20{,}40\\text{ kg}$"),
                    QuestionOption(label="C", text="$20{,}80\\text{ kg}$"),
                    QuestionOption(label="D", text="$21{,}20\\text{ kg}$"),
                    QuestionOption(label="E", text="$21{,}80\\text{ kg}$"),
                ],
                correctOption="C",
                hint="Agrupe pares cuja soma dos centésimos fecha inteiros ou décimos exatos: $4{,}65 + 3{,}95$ e $5{,}80 + 6{,}40$.",
                authorSolution=(
                    "Somando as quatro massas em pares convenientes:\n\n"
                    "$$4{,}65 + 3{,}95 = 8{,}60\\text{ kg}$$\n\n"
                    "$$5{,}80 + 6{,}40 = 12{,}20\\text{ kg}$$\n\n"
                    "Somando os dois subtotais:\n\n"
                    "$$8{,}60 + 12{,}20 = 20{,}80\\text{ kg}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from decimal import Decimal\n"
                "tot = Decimal('4.65') + Decimal('5.80') + Decimal('3.95') + Decimal('6.40')\n"
                "RESULT = f'{tot:.2f}'\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (tot == Decimal('20.80'))\n"
            ),
            proofExpectedAnswer="20.80",
        ),
        # CAC1-19 (A)
        StagedCandidate(
            candidateId="CAC1-19",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q02",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="reforma colaborativa da quadra poliesportiva do bairro",
            question=AuthorQuestionPayload(
                title="Recurso restante para cobertura da quadra comunitária",
                statement=(
                    "A reforma da cobertura de uma quadra poliesportiva comunitária foi orçada em R$ 48.000,00. "
                    "Um fundo esportivo local liberou exatamente metade desse valor, e um bazar organizado pelos "
                    "moradores arrecadou mais R$ 9.500,00.\n\n"
                    "Quantos reais ainda precisam ser reunidos para completar o orçamento total da cobertura?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 14.500,00"),
                    QuestionOption(label="B", text="R$ 15.500,00"),
                    QuestionOption(label="C", text="R$ 16.000,00"),
                    QuestionOption(label="D", text="R$ 18.500,00"),
                    QuestionOption(label="E", text="R$ 19.500,00"),
                ],
                correctOption="A",
                hint="Calcule a metade de R$ 48.000,00 e subtraia os R$ 9.500,00 já arrecadados no bazar.",
                authorSolution=(
                    "Metade do orçamento corresponde a:\n\n"
                    "$$\\frac{48\\,000}{2} = 24\\,000\\text{ reais}.$$\n\n"
                    "Descontando a arrecadação do bazar (R$ 9.500,00):\n\n"
                    "$$24\\,000 - 9\\,500 = 14\\,500\\text{ reais}.$$\n\n"
                    "Portanto, faltam R$ 14.500,00 (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "faltam = 48000 // 2 - 9500\n"
                "RESULT = str(faltam)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (faltam == 14500)\n"
            ),
            proofExpectedAnswer="14500",
        ),
        # CAC1-20 (E)
        StagedCandidate(
            candidateId="CAC1-20",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q03",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="rede escolar de reciclagem de papel e papelão",
            question=AuthorQuestionPayload(
                title="Projeção mensal de reciclagem para quarenta escolas",
                statement=(
                    "Em uma iniciativa ambiental, $15$ escolas participantes recolheram juntas $2\\,700\\text{ kg}$ "
                    "de papelão reciclável ao longo de um mês. No semestre seguinte, o programa pretende expandir "
                    "para $40$ escolas mantendo exatamente o mesmo rendimento médio por escola.\n\n"
                    "Quantos quilogramas de papelão serão recolhidos por mês com as $40$ escolas?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5\\,400\\text{ kg}$"),
                    QuestionOption(label="B", text="$6\\,000\\text{ kg}$"),
                    QuestionOption(label="C", text="$6\\,400\\text{ kg}$"),
                    QuestionOption(label="D", text="$6\\,800\\text{ kg}$"),
                    QuestionOption(label="E", text="$7\\,200\\text{ kg}$"),
                ],
                correctOption="E",
                hint="Encontre primeiro a média de papelão recolhida por uma única escola ($2\\,700 \\div 15$) e depois multiplique por $40$.",
                authorSolution=(
                    "A coleta média mensal por escola é:\n\n"
                    "$$\\frac{2\\,700}{15} = 180\\text{ kg}.$$\n\n"
                    "Projetando para $40$ escolas no mesmo ritmo:\n\n"
                    "$$40 \\cdot 180 = 7\\,200\\text{ kg}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "proj = (2700 // 15) * 40\n"
                "assert 2700 % 15 == 0\n"
                "RESULT = str(proj)\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (proj == 7200)\n"
            ),
            proofExpectedAnswer="7200",
        ),
        # CAC1-21 (B)
        StagedCandidate(
            candidateId="CAC1-21",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q04",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="equipagem do laboratório de ciências com microscópios",
            question=AuthorQuestionPayload(
                title="Saldo restante na compra de oito microscópios didáticos",
                statement=(
                    "O laboratório de Ciências de uma escola precisa adquirir $8$ microscópios ópticos que "
                    "custam R$ 450,00 cada. Uma campanha de doações já garantiu $\\dfrac{1}{4}$ do valor total "
                    "da compra, e a venda de ingressos de uma peça teatral estudantil cobriu mais $\\dfrac{2}{5}$ "
                    "desse mesmo valor total.\n\n"
                    "Quanto ainda falta arrecadar para concluir a compra dos $8$ microscópios?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 1.080,00"),
                    QuestionOption(label="B", text="R$ 1.260,00"),
                    QuestionOption(label="C", text="R$ 1.350,00"),
                    QuestionOption(label="D", text="R$ 1.440,00"),
                    QuestionOption(label="E", text="R$ 1.620,00"),
                ],
                correctOption="B",
                hint="Some as frações $\\dfrac{1}{4} + \\dfrac{2}{5}$ usando denominador $20$ para descobrir qual fração ainda falta do total de R$ 3.600,00.",
                authorSolution=(
                    "O custo total dos $8$ microscópios é $8 \\cdot 450 = 3\\,600$ reais.\n\n"
                    "A fração já arrecadada corresponde a:\n\n"
                    "$$\\frac{1}{4} + \\frac{2}{5} = \\frac{5}{20} + \\frac{8}{20} = \\frac{13}{20}.$$\n\n"
                    "Logo, resta arrecadar $1 - \\dfrac{13}{20} = \\dfrac{7}{20}$ do total:\n\n"
                    "$$\\frac{7}{20} \\cdot 3\\,600 = 7 \\cdot 180 = 1\\,260\\text{ reais}.$$\n\n"
                    "Portanto, faltam R$ 1.260,00 (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "total = 8 * 450\n"
                "falta = total * (1 - Fraction(1, 4) - Fraction(2, 5))\n"
                "RESULT = str(falta)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (falta == 1260)\n"
            ),
            proofExpectedAnswer="1260",
        ),
        # CAC1-22 (D)
        StagedCandidate(
            candidateId="CAC1-22",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q05",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="desafio relâmpago de expressões na olimpíada interna",
            question=AuthorQuestionPayload(
                title="Código numérico do cadeado na oficina de enigmas",
                statement=(
                    "Para destravar o baú de premiações de uma oficina de enigmas lógicos, a equipe precisa "
                    "digitar no teclado o inteiro correspondente ao cálculo abaixo:\n\n"
                    "$$E = (3 \\cdot 4)^2 - 5 \\cdot (18 - 6) + 2^4.$$\n\n"
                    "Qual senha numérica correta abre o cadeado do baú?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$76$"),
                    QuestionOption(label="B", text="$84$"),
                    QuestionOption(label="C", text="$92$"),
                    QuestionOption(label="D", text="$100$"),
                    QuestionOption(label="E", text="$112$"),
                ],
                correctOption="D",
                hint="Calcule primeiro $(3 \\cdot 4)^2 = 12^2$, depois $5 \\cdot (18 - 6)$ e $2^4 = 16$.",
                authorSolution=(
                    "Resolvendo cada termo respeitando a hierarquia das operações:\n\n"
                    "- $(3 \\cdot 4)^2 = 12^2 = 144$.\n"
                    "- $5 \\cdot (18 - 6) = 5 \\cdot 12 = 60$.\n"
                    "- $2^4 = 16$.\n\n"
                    "Substituindo na expressão:\n\n"
                    "$$E = 144 - 60 + 16 = 84 + 16 = 100.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "E = (3 * 4)**2 - 5 * (18 - 6) + 2**4\n"
                "RESULT = str(E)\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (E == 100)\n"
            ),
            proofExpectedAnswer="100",
        ),
        # CAC1-23 (E)
        StagedCandidate(
            candidateId="CAC1-23",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q06",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="pesquisa estudantil sobre meios de transporte até a escola",
            question=AuthorQuestionPayload(
                title="Percentual de deslocamentos sustentáveis no levantamento do bairro",
                statement=(
                    "Em um levantamento de mobilidade entre jovens de um bairro, constatou-se que "
                    "$\\dfrac{1}{4}$ caminha até as aulas, $\\dfrac{3}{10}$ pedala de bicicleta e $\\dfrac{1}{5}$ "
                    "utiliza ônibus coletivo (cada entrevistado indicou somente um meio principal).\n\n"
                    "Reunindo essas três alternativas, que percentual do grupo entrevistado elas representam?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$55\\%$"),
                    QuestionOption(label="B", text="$60\\%$"),
                    QuestionOption(label="C", text="$65\\%$"),
                    QuestionOption(label="D", text="$70\\%$"),
                    QuestionOption(label="E", text="$75\\%$"),
                ],
                correctOption="E",
                hint="Converta cada fração diretamente para porcentagem ou some todas usando o denominador comum $20$.",
                authorSolution=(
                    "Reduzindo as três frações ao denominador $20$:\n\n"
                    "$$\\frac{1}{4} + \\frac{3}{10} + \\frac{1}{5} = \\frac{5}{20} + \\frac{6}{20} + \\frac{4}{20} "
                    "= \\frac{15}{20} = \\frac{3}{4}.$$\n\n"
                    "Convertendo para porcentagem:\n\n"
                    "$$\\frac{3}{4} = 0{,}75 = 75\\%.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "s = Fraction(1, 4) + Fraction(3, 10) + Fraction(1, 5)\n"
                "pct = s * 100\n"
                "RESULT = f'{pct}%'\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (pct == 75)\n"
            ),
            proofExpectedAnswer="75%",
        ),
        # CAC1-24 (A)
        StagedCandidate(
            candidateId="CAC1-24",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q07",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="maratona de leitura com páginas dobradas diariamente",
            question=AuthorQuestionPayload(
                title="Dias de leitura dobrada para finalizar um romance de aventura",
                statement=(
                    "Camila iniciou a leitura de um romance de aventura de $460$ páginas durante o recesso. "
                    "No primeiro dia, ela leu $15$ páginas; a partir daí, passou a ler a cada novo dia "
                    "duas vezes mais páginas do que no dia anterior.\n\n"
                    "Ao término de quantos dias de leitura Camila conseguirá concluir integralmente o livro?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5\\text{ dias}$"),
                    QuestionOption(label="B", text="$6\\text{ dias}$"),
                    QuestionOption(label="C", text="$7\\text{ dias}$"),
                    QuestionOption(label="D", text="$8\\text{ dias}$"),
                    QuestionOption(label="E", text="$9\\text{ dias}$"),
                ],
                correctOption="A",
                hint="Calcule as páginas lidas a cada dia ($15, 30, 60, 120, \\dots$) e acumule o total até atingir ou ultrapassar $460$.",
                authorSolution=(
                    "Acompanhando o total acumulado de páginas lidas dia após dia:\n\n"
                    "- Dia 1: $15$ páginas (acumulado: $15$)\n"
                    "- Dia 2: $30$ páginas (acumulado: $45$)\n"
                    "- Dia 3: $60$ páginas (acumulado: $105$)\n"
                    "- Dia 4: $120$ páginas (acumulado: $225$)\n"
                    "- Dia 5: $240$ páginas (capacidade acumulada: $465 \\ge 460$)\n\n"
                    "Ao final do $4^\\circ$ dia ainda restariam $235$ páginas, que são concluídas no $5^\\circ$ dia "
                    "(alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "acc, pag, d = 0, 15, 0\n"
                "while acc < 460:\n"
                "    d += 1\n"
                "    acc += pag\n"
                "    pag *= 2\n"
                "RESULT = str(d)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (d == 5 and acc == 465)\n"
            ),
            proofExpectedAnswer="5",
        ),
        # CAC1-25 (E)
        StagedCandidate(
            candidateId="CAC1-25",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q09",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="registros térmicos de uma câmara fria experimental",
            question=AuthorQuestionPayload(
                title="Décima leitura térmica na sequência com temperaturas negativas",
                statement=(
                    "Durante um ensaio de resfriamento em um laboratório escolar, um termômetro registrou uma "
                    "sequência de temperaturas (em graus Celsius) obedecendo sempre à mesma regra alternada. "
                    "As seis primeiras medições foram:\n\n"
                    "$$20,\\; 5,\\; 13,\\; -2,\\; 6,\\; -9,\\; \\dots$$\n\n"
                    "Seguindo exatamente o mesmo padrão, qual temperatura será registrada na $10^\\text{a}$ medição?"
                ),
                olympiad="cactus", level="Nível 2", topic="logica", difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$-31\\,^\\circ\\text{C}$"),
                    QuestionOption(label="B", text="$-27\\,^\\circ\\text{C}$"),
                    QuestionOption(label="C", text="$-25\\,^\\circ\\text{C}$"),
                    QuestionOption(label="D", text="$-24\\,^\\circ\\text{C}$"),
                    QuestionOption(label="E", text="$-23\\,^\\circ\\text{C}$"),
                ],
                correctOption="E",
                hint="Observe que de um termo para o seguinte alterna-se entre diminuir $15$ e aumentar $8$ (saldo líquido de $-7$ a cada dois passos).",
                authorSolution=(
                    "A regra alterna sucessivamente $-15$ e $+8$:\n\n"
                    "- $6^\\text{a}$ medição: $-9$\n"
                    "- $7^\\text{a}$ medição: $-9 + 8 = -1$\n"
                    "- $8^\\text{a}$ medição: $-1 - 15 = -16$\n"
                    "- $9^\\text{a}$ medição: $-16 + 8 = -8$\n"
                    "- $10^\\text{a}$ medição: $-8 - 15 = -23$\n\n"
                    "Portanto, a $10^\\text{a}$ medição será $-23\\,^\\circ\\text{C}$ (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode=(
                "seq = [20]\n"
                "for i in range(9):\n"
                "    seq.append(seq[-1] + (-15 if i % 2 == 0 else 8))\n"
                "assert seq[:6] == [20, 5, 13, -2, 6, -9]\n"
                "RESULT = str(seq[9])\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (seq[9] == -23)\n"
            ),
            proofExpectedAnswer="-23",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    svg_map = {
        "cactus/horta-escolar-em-l.svg": build_svg_horta_em_l(),
        "cactus/mural-patio-composto.svg": build_svg_mural_patio(),
    }
    for rel, content in svg_map.items():
        dst = STAGING_FIGURES_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")

    candidates = build_staged_candidates()
    STAGING_BATCH_PATH.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    ckpt = CheckpointManager()
    for c in candidates:
        ckpt.update_item(c.officialRefId, status="staged", batch_id=BATCH_ID, candidate_id=c.candidateId)
    ckpt.register_batch(
        BATCH_ID,
        {
            "stage": "phase2_staging",
            "olympiad": "cactus",
            "count": len(candidates),
            "figures": len(svg_map),
            "batchPath": str(STAGING_BATCH_PATH),
        },
    )
    ckpt.save()
    print(json.dumps({"batchId": BATCH_ID, "cardsSaved": len(cards), "candidatesStaged": len(candidates), "svgs": list(svg_map.keys())}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
