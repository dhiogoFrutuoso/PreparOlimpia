"""Constrói o Lote `cactus_b3` (21 questões inéditas + 21 Fichas Abstratas + 1 SVG 3D isométrico colorido) em staging.

Slots cobertos: 51 a 71 da fila pendente da Olimpíada Cactus — FECHANDO 100% DA CACTUS (73/73).
Balanceamento de gabarito: 4A, 4B, 5C, 4D, 4E (max 23,8% <= 32%), com alternativas numéricas em ordem crescente.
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

BATCH_ID = "cactus_b3"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- Ilustração SVG 3D Isométrica (`cactus_escolar`) ----------

def build_svg_solido_blocos() -> str:
    th = THEMES["cactus_escolar"]
    svg = EditorialSvg(
        width=420, height=256, bg=th["bg"], bg_rx=12,
        aria_label=(
            "Ilustração isométrica colorida de um sólido em formato de degrau composto por uma base "
            "retangular de 10 cm de comprimento, 6 cm de profundidade e 4 cm de altura, com um bloco "
            "superior esquerdo de 4 cm de comprimento, 6 cm de profundidade e 5 cm de altura adicional."
        ),
    )
    # Projeção isométrica simples: origem (x, y, z) -> (ox + 15*x + 11*y, oy - 13*z - 6*y)
    # x in [0..10], y in [0..6] (profundidade para direita-cima), z in [0..9] (altura)
    ox, oy = 96, 198

    def iso(x: float, y: float, z: float) -> tuple[float, float]:
        return (ox + 15.0 * x + 11.0 * y, oy - 13.0 * z - 6.0 * y)

    # Face frontal da base (y=0, x:0..10, z:0..4) — azul claro
    svg.polygon([iso(0,0,0), iso(10,0,0), iso(10,0,4), iso(0,0,4)], fill="#93c5fd", stroke="#1e3a8a", stroke_width=2.2)
    # Face frontal do bloco superior (y=0, x:0..4, z:4..9) — âmbar dourado
    svg.polygon([iso(0,0,4), iso(4,0,4), iso(4,0,9), iso(0,0,9)], fill="#fde68a", stroke="#92400e", stroke_width=2.2)
    # Topo do bloco superior (z=9, x:0..4, y:0..6)
    svg.polygon([iso(0,0,9), iso(4,0,9), iso(4,6,9), iso(0,6,9)], fill="#fef3c7", stroke="#92400e", stroke_width=2.2)
    # Lateral direita do bloco superior (x=4, y:0..6, z:4..9)
    svg.polygon([iso(4,0,4), iso(4,6,4), iso(4,6,9), iso(4,0,9)], fill="#f59e0b", stroke="#92400e", stroke_width=2.2)
    # Topo da parte baixa direita (z=4, x:4..10, y:0..6)
    svg.polygon([iso(4,0,4), iso(10,0,4), iso(10,6,4), iso(4,6,4)], fill="#dbeafe", stroke="#1e3a8a", stroke_width=2.2)
    # Lateral direita da base (x=10, y:0..6, z:0..4)
    svg.polygon([iso(10,0,0), iso(10,6,0), iso(10,6,4), iso(10,0,4)], fill="#3b82f6", stroke="#1e3a8a", stroke_width=2.2)

    # Cotas nítidas e espaçadas (zero sobreposição)
    p_base_mid = iso(5, 0, 0)
    svg.text(p_base_mid[0], p_base_mid[1] + 20, "10 cm", size=13, weight=700, fill="#1e3a8a")

    p_depth = iso(10, 3, 0)
    svg.text(p_depth[0] + 34, p_depth[1] + 10, "6 cm", size=13, weight=700, fill="#1e3a8a")

    p_h1 = iso(10, 6, 2)
    svg.text(p_h1[0] + 26, p_h1[1] + 4, "4 cm", size=13, weight=700, fill="#1e3a8a")

    p_h2 = iso(0, 0, 6.5)
    svg.text(p_h2[0] - 26, p_h2[1] + 4, "5 cm", size=13, weight=700, fill="#92400e")

    p_h1_left = iso(0, 0, 2)
    svg.text(p_h1_left[0] - 26, p_h1_left[1] + 4, "4 cm", size=13, weight=700, fill="#1e3a8a")

    p_top_w = iso(2, 6, 9)
    svg.text(p_top_w[0], p_top_w[1] - 10, "4 cm", size=13, weight=700, fill="#92400e")

    svg.badge(210, 238, "Peça em degrau composta por dois blocos retangulares", w=346, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


# ---------- 21 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    specs = [
        ("cactus:2022:Fase Única:Nível 2:Q16", "Nível 2", "Fase Única", "probabilidade-estatistica", "dificil",
         "Determinar probabilidade simples como razão entre casos favoráveis e total equiprovável.",
         "6 / (6 + 8 + 10) = 6/24 = 1/4.",
         "Coleção mineral com três tipos de pedras em saco opaco.",
         "Fração irredutível correspondente à retirada de quartzo.",
         "Usar 24 pedras minerais (quartzo, ágata e jaspe) sem menção a urnas de bolas.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q17", "Nível 2", "Fase Única", "probabilidade-estatistica", "dificil",
         "Calcular probabilidade de duas extrações favoráveis sucessivas sem reposição.",
         "(4/10) * (3/9) = 12/90 = 2/15.",
         "Pote opaco com 10 fichas sendo 4 premiadas e 6 comuns.",
         "Chance exata de retirar duas premiadas seguidas sem devolução.",
         "Ambientar em sorteio escolar de brindes com 10 fichas.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q18", "Nível 2", "Fase Única", "probabilidade-estatistica", "dificil",
         "Determinar chance de não ocorrência subtraindo de 1 a razão favorável do caso oposto.",
         "1 - 9/30 = 21/30 = 7/10.",
         "Caixa com 30 envelopes coloridos sendo 9 azuis.",
         "Razão irredutível para que o envelope escolhido tenha cor diferente de azul.",
         "Ambientar em sorteio de envelopes culturais com 30 unidades.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q19", "Nível 2", "Fase Única", "combinatoria", "dificil",
         "Determinar quantidade mínima de retiradas para garantir ao menos dois tipos distintos no pior caso.",
         "max(8, 6, 5) + 1 = 9 balas.",
         "Frasco opaco com 8 balas de morango, 6 de limão e 5 de maracujá.",
         "Menor retirada sem olhar que garante dois sabores distintos.",
         "Usar três sabores de frutas em frasco opaco.", False, "", "texto_puro"),
        ("cactus:2022:Fase Única:Nível 2:Q20", "Nível 2", "Fase Única", "combinatoria", "dificil",
         "Somar o cardinal de todas as classes indesejadas e adicionar uma unidade para assegurar presença da classe-alvo.",
         "7 + 9 + 6 + 1 = 23 exemplares.",
         "Caixa fechada contendo livros de quatro disciplinas distintas.",
         "Retirada mínima às cegas que assegura um exemplar da disciplina desejada.",
         "Ambientar em caixa de doações de livros didáticos sem uso de cores.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q01", "Nível 1", "Simulado 1", "algebra", "facil",
         "Encontrar parcela faltante por subtração e expressá-la como fração irredutível do lote inicial.",
         "(80 - 28 - 32 - 4) / 80 = 16/80 = 1/5.",
         "Lote de 80 pães de queijo, saídas em dois dias e sobra final.",
         "Fração irredutível comercializada no último dia.",
         "Ambientar em cantina beneficente de fim de semana.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q03", "Nível 2", "Simulado 1", "algebra", "facil",
         "Calcular e simplificar razão entre duas contagens inteiras dividindo pelo MDC.",
         "45 / 60 = 3 / 4 (mdc = 15).",
         "Quantidades de obras de ficção e de ciências em uma estante comunitária.",
         "Razão irredutível entre obras de ficção e obras de ciências.",
         "Contextualizar em acervo de biblioteca comunitária.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q04", "Nível 1", "Simulado 1", "teoria-dos-numeros", "facil",
         "Determinar dígito desconhecido usando o critério de multiplicidade por 9 via soma digital.",
         "4 + 7 + A + 5 = 16 + A multiplo de 9 => A = 2.",
         "Identificador de quatro dígitos 47A5 que precisa ser múltiplo exato de 9.",
         "Único dígito A que valida o identificador.",
         "Ambientar em etiqueta de controle de acervo escolar.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q05", "Nível 2", "Simulado 1", "algebra", "facil",
         "Combinar duas frações percorridas de um trajeto para calcular o trecho restante em quilômetros.",
         "180 * (1 - 1/3 - 2/5) = 180 * (4/15) = 48 km.",
         "Percurso ciclístico de 180 km com duas etapas fracionárias cumpridas.",
         "Distância remanescente até a chegada.",
         "Ambientar em passeio ciclístico em etapas.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q06", "Nível 1", "Simulado 1", "teoria-dos-numeros", "facil",
         "Contar todos os divisores positivos de um inteiro composto para organizar arranjos retangulares.",
         "36 = 2^2 * 3^2 => (2+1)*(2+1) = 9 divisores.",
         "Total de 36 cadeiras arrumadas em fileiras iguais de qualquer quantidade.",
         "Total de maneiras distintas de escolher o número de fileiras.",
         "Contextualizar na organização do auditório escolar com 36 assentos.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q07", "Nível 2", "Simulado 1", "algebra", "medio",
         "Formular igualdade linear de primeiro grau a partir de charada verbal e isolar o termo desconhecido.",
         "3x + 14 = 2x + 31 => x = 17.",
         "Equivalência entre o triplo de uma pontuação somado a 14 e seu dobro somado a 31.",
         "Valor exato da pontuação desconhecida.",
         "Ambientar em enigma de pontuação de gincana escolar.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q08", "Nível 1", "Simulado 1", "teoria-dos-numeros", "medio",
         "Determinar horário de reencontro simultâneo de duas rotas periódicas via menor múltiplo comum.",
         "mmc(12, 18) = 36 min; 7h00 + 36 min = 7h36.",
         "Duas linhas de transporte partindo às 7h00 com intervalos de 12 e 18 minutos.",
         "Próximo instante exato em que saem juntas novamente.",
         "Ambientar em terminal municipal de linhas escolares.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q09", "Nível 2", "Simulado 1", "teoria-dos-numeros", "medio",
         "Sincronizar três sinais cíclicos calculando o menor múltiplo comum de três períodos.",
         "mmc(8, 12, 15) = 120 segundos.",
         "Três luminárias de sinalização piscando a cada 8 s, 12 s e 15 s.",
         "Intervalo em segundos até voltarem a acender em uníssono.",
         "Ambientar em painel luminoso de observatório escolar.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q10", "Nível 1", "Simulado 1", "teoria-dos-numeros", "medio",
         "Calcular período de coincidência entre três tarefas agendadas em ciclos diários distintos.",
         "mmc(4, 6, 9) = 36 dias.",
         "Três estufas escolares irrigadas automaticamente a cada 4, 6 e 9 dias.",
         "Número de dias até ocorrer nova irrigação simultânea nas três estufas.",
         "Ambientar em estufas agroecológicas escolares.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q13", "Nível 2", "Simulado 1", "algebra", "medio",
         "Integrar parcela fracionária e taxa percentual sobre um total conhecido para achar o complemento.",
         "200 - (3/8)*200 - 0,45*200 = 200 - 75 - 90 = 35.",
         "Pesquisa com 200 votos divididos entre teatro (3/8), dança (45%) e cinema (restante).",
         "Quantidade absoluta de votos recebidos pela oficina de cinema.",
         "Ambientar em votação de oficinas culturais estudantis.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q14", "Nível 1", "Simulado 1", "algebra", "medio",
         "Aplicar abatimento percentual sobre preço de etiqueta para determinar valor final à vista.",
         "160 * (1 - 0,15) = 160 - 24 = 136 reais.",
         "Preço original de uma mochila escolar (R$ 160,00) e desconto promocional de 15%.",
         "Preço final pago após o desconto.",
         "Contextualizar na feira de material escolar de início de ano.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q15", "Nível 2", "Simulado 1", "algebra", "medio",
         "Calcular resultado líquido de um acréscimo percentual seguido por um desconto percentual.",
         "80 * 1,25 * 0,90 = 100 * 0,90 = 90 reais.",
         "Preço inicial de R$ 80,00 com reajuste positivo de 25% seguido de liquidação de 10%.",
         "Preço definitivo após as duas alterações consecutivas.",
         "Evidenciar que +25% seguido de -10% não equivale a +15% simples.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q16", "Nível 1", "Simulado 1", "algebra", "dificil",
         "Formular e resolver sistema linear 2x2 envolvendo total de itens e receita arrecadada.",
         "x + y = 40 e 12x + 7y = 385 => 5x = 105 => x = 21.",
         "Bilheteria de 40 ingressos entre inteiras (R$ 12) e meias (R$ 7) somando R$ 385.",
         "Quantidade de ingressos do tipo inteira vendidos.",
         "Ambientar em sessão de planetário comunitário.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q17", "Nível 2", "Simulado 1", "algebra", "dificil",
         "Resolver sistema de duas variáveis somando durações individuais de dois modais de deslocamento.",
         "b + e = 52 e 2b = 28 => b = 14 => e = 38 => 2e = 76 min.",
         "Duração de subida de bondinho e descida por escadaria (52 min) versus ambos os trechos de bondinho (28 min).",
         "Tempo acumulado para efetuar ambos os trechos pela escadaria panorâmica.",
         "Usar bondinho elétrico e escadaria panorâmica em parque ecológico.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 1:Nível 1 e 2:Q18", "Nível 1", "Simulado 1", "algebra", "dificil",
         "Modelar relação entre duas quantidades onde uma é o dobro da outra acrescido de constante fixa.",
         "c = 2d + 7 e c + d = 82 => 3d = 75 => d = 25 => c = 57.",
         "Total conjunto de 82 figurinhas com relação linear entre as coleções de dois amigos.",
         "Número de figurinhas pertencentes à coleção maior.",
         "Pedir especificamente a quantidade da coleção maior (Clara = 57) para evitar resposta precipitada.", False, "", "texto_puro"),
        ("cactus:2022:Simulado 2:Nível 1 e 2:Q17", "Nível 2", "Simulado 2", "geometria", "dificil",
         "Decompor peça tridimensional em degrau em dois paralelepípedos retos para somar seus volumes.",
         "V = 10*6*4 + 4*6*5 = 240 + 120 = 360 cm^3.",
         "Ilustração isométrica de peça maciça em degrau com todas as arestas cotadas em centímetros.",
         "Volume total da peça em centímetros cúbicos.",
         "Criar ilustração 3D isométrica colorida em dois tons para peça de marcenaria/impressão 3D.", True, "solido_degrau_3d", "ilustracao_contextualizada"),
    ]
    return [
        AbstractCard(
            officialRefId=ref, olympiad="cactus", area="matematica",
            targetLevel=lvl, targetPhase=phase, targetType="multipla_escolha",
            topic=topic, difficulty=diff, coreSkill=cs,
            mathematicalOrScientificMechanism=mech, givenStructure=giv,
            askedStructure=ask, inversionDirective=inv,
            requiresFigure=req_fig, figureArchetype=arch, visualStyle=vstyle,
            abstractionProfile="cactus_3d_ilustrado" if req_fig else "cactus_cotidiano",
        )
        for (ref, lvl, phase, topic, diff, cs, mech, giv, ask, inv, req_fig, arch, vstyle) in specs
    ]


# ---------- 21 Questões Autorais (4A, 4B, 5C, 4D, 4E) ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # CAC3-01 (A)
        StagedCandidate(
            candidateId="CAC3-01", officialRefId="cactus:2022:Fase Única:Nível 2:Q16", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="coleção mineral em aula de geografia",
            question=AuthorQuestionPayload(
                title="Chance de sortear uma pedra de quartzo na coleção mineral",
                statement=(
                    "Na aula de Geografia, uma sacola opaca guarda $24$ pedras polidas do mesmo tamanho: "
                    "$6$ de quartzo, $8$ de ágata e $10$ de jaspe.\n\n"
                    "Retirando uma pedra aleatoriamente dessa sacola, qual é a chance de sair uma pedra de quartzo?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{3}$"),
                    QuestionOption(label="C", text="$\\dfrac{5}{12}$"),
                    QuestionOption(label="D", text="$\\dfrac{1}{2}$"),
                    QuestionOption(label="E", text="$\\dfrac{2}{3}$"),
                ],
                correctOption="A",
                hint="Divida o número de pedras de quartzo ($6$) pelo total de pedras na sacola ($24$) e simplifique a fração.",
                authorSolution=(
                    "Há $6$ pedras de quartzo em um total de $6 + 8 + 10 = 24$ pedras equiprováveis:\n\n"
                    "$$P = \\frac{6}{24} = \\frac{1}{4}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = Fraction(6, 6 + 8 + 10)\nRESULT = str(p)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (p == Fraction(1, 4))\n",
            proofExpectedAnswer="1/4",
        ),
        # CAC3-02 (B)
        StagedCandidate(
            candidateId="CAC3-02", officialRefId="cactus:2022:Fase Única:Nível 2:Q17", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="sorteio sem reposição de fichas premiadas na gincana",
            question=AuthorQuestionPayload(
                title="Duas fichas premiadas seguidas sem devolução ao pote",
                statement=(
                    "Um pote opaco da gincana escolar contém $10$ fichas idênticas ao tato, das quais $4$ são "
                    "premiadas e $6$ são comuns. Um participante retira duas fichas sucessivamente, sem devolver "
                    "a primeira ficha ao pote.\n\n"
                    "Qual é a probabilidade de ambas as fichas retiradas serem premiadas?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{10}$"),
                    QuestionOption(label="B", text="$\\dfrac{2}{15}$"),
                    QuestionOption(label="C", text="$\\dfrac{4}{25}$"),
                    QuestionOption(label="D", text="$\\dfrac{1}{5}$"),
                    QuestionOption(label="E", text="$\\dfrac{2}{5}$"),
                ],
                correctOption="B",
                hint="Na primeira retirada há $4$ premiadas em $10$; após sair uma premiada sem reposição, restam $3$ premiadas em $9$.",
                authorSolution=(
                    "Multiplicando a probabilidade da $1^\\text{a}$ retirada pela probabilidade condicional da $2^\\text{a}$:\n\n"
                    "$$P = \\frac{4}{10} \\cdot \\frac{3}{9} = \\frac{12}{90} = \\frac{2}{15}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = Fraction(4, 10) * Fraction(3, 9)\nRESULT = str(p)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (p == Fraction(2, 15))\n",
            proofExpectedAnswer="2/15",
        ),
        # CAC3-03 (C)
        StagedCandidate(
            candidateId="CAC3-03", officialRefId="cactus:2022:Fase Única:Nível 2:Q18", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="sorteio de envelopes de desafios na semana literária",
            question=AuthorQuestionPayload(
                title="Probabilidade complementar ao sortear um envelope de desafio",
                statement=(
                    "Na semana literária, uma urna guarda $30$ envelopes lacrados com desafios de leitura: "
                    "$9$ envelopes são azuis e os demais são de outras cores.\n\n"
                    "Sorteando aleatoriamente um envelope dessa urna, qual fração indica a chance de o item escolhido não ser azul?"
                ),
                olympiad="cactus", level="Nível 2", topic="probabilidade-estatistica", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{3}{10}$"),
                    QuestionOption(label="B", text="$\\dfrac{3}{5}$"),
                    QuestionOption(label="C", text="$\\dfrac{7}{10}$"),
                    QuestionOption(label="D", text="$\\dfrac{4}{5}$"),
                    QuestionOption(label="E", text="$\\dfrac{9}{10}$"),
                ],
                correctOption="C",
                hint="Subtraia os $9$ envelopes azuis do total de $30$ (ou faça $1 - \\dfrac{9}{30}$) e simplifique.",
                authorSolution=(
                    "Existem $30 - 9 = 21$ envelopes que não são azuis. Portanto:\n\n"
                    "$$P(\\text{não azul}) = \\frac{21}{30} = \\frac{7}{10}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = 1 - Fraction(9, 30)\nRESULT = str(p)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (p == Fraction(7, 10))\n",
            proofExpectedAnswer="7/10",
        ),
        # CAC3-04 (D)
        StagedCandidate(
            candidateId="CAC3-04", officialRefId="cactus:2022:Fase Única:Nível 2:Q19", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="pote opaco de balas de frutas na festa da turma",
            question=AuthorQuestionPayload(
                title="Retirada mínima para garantir dois sabores distintos de bala",
                statement=(
                    "Um frasco opaco contém $19$ balas embrulhadas de modo idêntico: $8$ de morango, $6$ de limão "
                    "e $5$ de maracujá.\n\n"
                    "Quantas balas, no mínimo, alguém precisa puxar às cegas para assegurar com total garantia a "
                    "obtenção de pelo menos dois sabores distintos?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$4$"),
                    QuestionOption(label="B", text="$6$"),
                    QuestionOption(label="C", text="$7$"),
                    QuestionOption(label="D", text="$9$"),
                    QuestionOption(label="E", text="$10$"),
                ],
                correctOption="D",
                hint="No pior cenário possível, todas as balas retiradas inicialmente são do sabor mais abundante (morango).",
                authorSolution=(
                    "No pior caso, retiramos todas as $8$ balas do sabor mais numeroso (morango) sem obter um "
                    "segundo sabor. A $9^\\text{a}$ bala será obrigatoriamente de limão ou maracujá:\n\n"
                    "$$8 + 1 = 9\\text{ balas}.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ans = max(8, 6, 5) + 1\nRESULT = str(ans)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (ans == 9)\n",
            proofExpectedAnswer="9",
        ),
        # CAC3-05 (E)
        StagedCandidate(
            candidateId="CAC3-05", officialRefId="cactus:2022:Fase Única:Nível 2:Q20", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="caixa lacrada de livros didáticos doados para a biblioteca",
            question=AuthorQuestionPayload(
                title="Pior caso para assegurar um exemplar de Astronomia na caixa",
                statement=(
                    "Uma caixa fechada de doações para a biblioteca guarda $26$ livros de mesmo formato: "
                    "$7$ de História, $9$ de Geografia, $6$ de Biologia e $4$ de Astronomia.\n\n"
                    "Qual é o menor número de livros que deve ser retirado às cegas dessa caixa para garantir, "
                    "sem sombra de dúvida, a presença de pelo menos $1$ livro de Astronomia?"
                ),
                olympiad="cactus", level="Nível 2", topic="combinatoria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$17$"),
                    QuestionOption(label="C", text="$20$"),
                    QuestionOption(label="D", text="$22$"),
                    QuestionOption(label="E", text="$23$"),
                ],
                correctOption="E",
                hint="Imagine o cenário mais azarado: retirar primeiro todos os livros que não são de Astronomia antes de pegar o próximo.",
                authorSolution=(
                    "No pior cenário, saem primeiro todos os livros das outras três disciplinas:\n\n"
                    "$$7 + 9 + 6 = 22\\text{ livros}.$$\n\n"
                    "Retirando mais $1$ exemplar, ele será obrigatoriamente de Astronomia:\n\n"
                    "$$22 + 1 = 23\\text{ livros}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="ans = 7 + 9 + 6 + 1\nRESULT = str(ans)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (ans == 23)\n",
            proofExpectedAnswer="23",
        ),
        # CAC3-06 (A)
        StagedCandidate(
            candidateId="CAC3-06", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q01", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="barraca beneficente de pães de queijo no fim de semana",
            question=AuthorQuestionPayload(
                title="Fração dos pães de queijo comercializados no domingo",
                statement=(
                    "Uma barraca beneficente preparou $80$ pães de queijo para vender ao longo de três dias. "
                    "Na sexta-feira foram vendidas $28$ unidades, no sábado $32$ unidades e, ao encerrar o "
                    "domingo, restaram apenas $4$ unidades sem vender.\n\n"
                    "Que fração irredutível do lote inicial de $80$ pães de queijo foi vendida no domingo?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{1}{5}$"),
                    QuestionOption(label="B", text="$\\dfrac{1}{4}$"),
                    QuestionOption(label="C", text="$\\dfrac{3}{10}$"),
                    QuestionOption(label="D", text="$\\dfrac{2}{5}$"),
                    QuestionOption(label="E", text="$\\dfrac{1}{2}$"),
                ],
                correctOption="A",
                hint="Subtraia de $80$ as vendas de sexta, sábado e a sobra final para achar quantos foram vendidos no domingo, depois divida por $80$.",
                authorSolution=(
                    "A quantidade vendida no domingo foi:\n\n"
                    "$$80 - 28 - 32 - 4 = 16\\text{ unidades}.$$\n\n"
                    "A fração correspondente em relação ao lote inicial de $80$ unidades é:\n\n"
                    "$$\\frac{16}{80} = \\frac{1}{5}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nf = Fraction(80 - 28 - 32 - 4, 80)\nRESULT = str(f)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (f == Fraction(1, 5))\n",
            proofExpectedAnswer="1/5",
        ),
        # CAC3-07 (B)
        StagedCandidate(
            candidateId="CAC3-07", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q03", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="catalogação da estante comunitária de leitura",
            question=AuthorQuestionPayload(
                title="Razão simplificada entre livros de ficção e de ciências",
                statement=(
                    "Ao catalogar uma estante da biblioteca comunitária, os monitores contaram exatamente "
                    "$45$ livros de ficção científica e $60$ livros de divulgação científica.\n\n"
                    "Escrita de modo simplificado, qual razão relaciona os exemplares de ficção científica "
                    "aos exemplares de divulgação científica nessa estante?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$\\dfrac{2}{3}$"),
                    QuestionOption(label="B", text="$\\dfrac{3}{4}$"),
                    QuestionOption(label="C", text="$\\dfrac{4}{5}$"),
                    QuestionOption(label="D", text="$\\dfrac{5}{6}$"),
                    QuestionOption(label="E", text="$\\dfrac{4}{3}$"),
                ],
                correctOption="B",
                hint="Divida numerador e denominador da fração $\\dfrac{45}{60}$ pelo máximo divisor comum ($15$).",
                authorSolution=(
                    "Simplificando a razão $\\dfrac{45}{60}$ dividindo ambos os termos por $15$:\n\n"
                    "$$\\frac{45}{60} = \\frac{45 \\div 15}{60 \\div 15} = \\frac{3}{4}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nr = Fraction(45, 60)\nRESULT = str(r)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (r == Fraction(3, 4))\n",
            proofExpectedAnswer="3/4",
        ),
        # CAC3-08 (C)
        StagedCandidate(
            candidateId="CAC3-08", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q04", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="etiqueta numérica de validação de exemplares da biblioteca",
            question=AuthorQuestionPayload(
                title="Dígito oculto para o código patrimonial ser múltiplo de 9",
                statement=(
                    "No cadastro de empréstimos de uma escola, cada código patrimonial de quatro dígitos precisa "
                    "ser múltiplo exato de $9$. Em um exemplar antigo, o terceiro dígito ficou apagado, "
                    "aparecendo como $47\\square 5$.\n\n"
                    "Qual dígito deve preencher o quadro $\\square$ para que o código $47\\square 5$ volte a ser válido?"
                ),
                olympiad="cactus", level="Nível 1", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$0$"),
                    QuestionOption(label="B", text="$1$"),
                    QuestionOption(label="C", text="$2$"),
                    QuestionOption(label="D", text="$5$"),
                    QuestionOption(label="E", text="$8$"),
                ],
                correctOption="C",
                hint="Um número é divisível por $9$ quando a soma de todos os seus algarismos é múltiplo de $9$.",
                authorSolution=(
                    "Chamando de $d$ o algarismo oculto ($0 \\le d \\le 9$), a soma dos algarismos vale:\n\n"
                    "$$4 + 7 + d + 5 = 16 + d.$$\n\n"
                    "Para que $16 + d$ seja múltiplo de $9$ com $0 \\le d \\le 9$, a única possibilidade é "
                    "$16 + d = 18$, logo $d = 2$ (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="sols = [d for d in range(10) if int(f'47{d}5') % 9 == 0]\nassert sols == [2]\nRESULT = str(sols[0])\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (sols == [2])\n",
            proofExpectedAnswer="2",
        ),
        # CAC3-09 (D)
        StagedCandidate(
            candidateId="CAC3-09", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q05", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="trilha ciclística em três etapas pelo interior",
            question=AuthorQuestionPayload(
                title="Quilometragem restante na etapa final de uma trilha de bike",
                statement=(
                    "Um roteiro de cicloturismo tem extensão total de $180\\text{ km}$. Pela manhã, um grupo "
                    "percorreu $\\dfrac{1}{3}$ do roteiro e, durante a tarde, percorreu mais $\\dfrac{2}{5}$ "
                    "da extensão total.\n\n"
                    "Quantos quilômetros ainda faltam para o grupo concluir o roteiro completo?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$30\\text{ km}$"),
                    QuestionOption(label="B", text="$36\\text{ km}$"),
                    QuestionOption(label="C", text="$42\\text{ km}$"),
                    QuestionOption(label="D", text="$48\\text{ km}$"),
                    QuestionOption(label="E", text="$60\\text{ km}$"),
                ],
                correctOption="D",
                hint="Calcule separadamente $\\dfrac{1}{3}$ de $180\\text{ km}$ e $\\dfrac{2}{5}$ de $180\\text{ km}$, depois subtraia a soma de $180$.",
                authorSolution=(
                    "Calculando cada trecho percorrido:\n\n"
                    "- Manhã: $\\dfrac{1}{3} \\cdot 180 = 60\\text{ km}$.\n"
                    "- Tarde: $\\dfrac{2}{5} \\cdot 180 = 72\\text{ km}$.\n\n"
                    "O trecho restante até o final do roteiro é:\n\n"
                    "$$180 - (60 + 72) = 180 - 132 = 48\\text{ km}.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\nrem = 180 * (1 - Fraction(1,3) - Fraction(2,5))\nRESULT = str(rem)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (rem == 48)\n",
            proofExpectedAnswer="48",
        ),
        # CAC3-10 (E)
        StagedCandidate(
            candidateId="CAC3-10", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q06", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="organização das cadeiras do auditório em fileiras iguais",
            question=AuthorQuestionPayload(
                title="Formas de dispor 36 cadeiras em fileiras exatamente iguais",
                statement=(
                    "A equipe de eventos quer organizar exatamente $36$ cadeiras no auditório em fileiras "
                    "iguais, sem deixar nenhuma cadeira sobrando (valem também $1$ fileira única com $36$ "
                    "cadeiras ou $36$ fileiras com $1$ cadeira cada).\n\n"
                    "Quantas configurações distintas permitem escolher o total de fileiras?"
                ),
                olympiad="cactus", level="Nível 1", topic="teoria-dos-numeros", difficulty="facil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$5$"),
                    QuestionOption(label="B", text="$6$"),
                    QuestionOption(label="C", text="$7$"),
                    QuestionOption(label="D", text="$8$"),
                    QuestionOption(label="E", text="$9$"),
                ],
                correctOption="E",
                hint="Cada escolha válida de número de fileiras corresponde exatamente a um divisor positivo de $36$.",
                authorSolution=(
                    "O número de fileiras deve ser um divisor positivo de $36$. Listando todos os divisores "
                    "positivos de $36$:\n\n"
                    "$$1,\\; 2,\\; 3,\\; 4,\\; 6,\\; 9,\\; 12,\\; 18,\\; 36.$$\n\n"
                    "Como $36 = 2^2 \\cdot 3^2$, há $(2 + 1)(2 + 1) = 9$ divisores positivos, ou seja, $9$ maneiras "
                    "distintas (alternativa E)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="divs = [d for d in range(1, 37) if 36 % d == 0]\nRESULT = str(len(divs))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (len(divs) == 9)\n",
            proofExpectedAnswer="9",
        ),
        # CAC3-11 (A)
        StagedCandidate(
            candidateId="CAC3-11", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q07", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="charada de pontuação na gincana de matemática",
            question=AuthorQuestionPayload(
                title="Pontuação misteriosa em charada algébrica da gincana",
                statement=(
                    "No encerramento de uma gincana, o apresentador lançou uma charada sobre a pontuação $x$ "
                    "da equipe campeã: o triplo de $x$ somado a $14$ pontos resulta exatamente no dobro de $x$ "
                    "somado a $31$ pontos.\n\n"
                    "Qual foi a pontuação $x$ obtida pela equipe campeã?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$17$"),
                    QuestionOption(label="B", text="$19$"),
                    QuestionOption(label="C", text="$21$"),
                    QuestionOption(label="D", text="$23$"),
                    QuestionOption(label="E", text="$25$"),
                ],
                correctOption="A",
                hint="Escreva a equação $3x + 14 = 2x + 31$ e isole $x$ subtraindo $2x$ e $14$ de ambos os lados.",
                authorSolution=(
                    "Traduzindo a charada para uma equação do $1^\\circ$ grau:\n\n"
                    "$$3x + 14 = 2x + 31 \\implies 3x - 2x = 31 - 14 \\implies x = 17.$$\n\n"
                    "Conferência: $3 \\cdot 17 + 14 = 65$ e $2 \\cdot 17 + 31 = 65$. Alternativa correta: A."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, Eq, solve\nx = symbols('x')\nsol = solve(Eq(3*x + 14, 2*x + 31), x)[0]\nRESULT = str(sol)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (sol == 17)\n",
            proofExpectedAnswer="17",
        ),
        # CAC3-12 (B)
        StagedCandidate(
            candidateId="CAC3-12", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q08", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="partidas sincronizadas de ônibus no terminal municipal",
            question=AuthorQuestionPayload(
                title="Próxima partida simultânea de duas linhas de transporte",
                statement=(
                    "De um terminal urbano partem duas linhas de transporte coletivo: a linha Norte sai a cada "
                    "$12$ minutos e a linha Sul sai a cada $18$ minutos. Ambas partiram juntas exatamente às $7\\text{h}00$.\n\n"
                    "Qual será o próximo horário em que ônibus das duas linhas partirão simultaneamente?"
                ),
                olympiad="cactus", level="Nível 1", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$7\\text{h}30$"),
                    QuestionOption(label="B", text="$7\\text{h}36$"),
                    QuestionOption(label="C", text="$7\\text{h}42$"),
                    QuestionOption(label="D", text="$7\\text{h}48$"),
                    QuestionOption(label="E", text="$8\\text{h}00$"),
                ],
                correctOption="B",
                hint="Calcule o mínimo múltiplo comum $\\operatorname{mmc}(12, 18)$ para saber quantos minutos se passam até a próxima saída conjunta.",
                authorSolution=(
                    "As saídas coincidem nos múltiplos comuns de $12$ e $18$. O menor deles é:\n\n"
                    "$$\\operatorname{mmc}(12, 18) = 36\\text{ minutos}.$$\n\n"
                    "Somando $36$ minutos às $7\\text{h}00$, obtemos $7\\text{h}36$ (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nm = math.lcm(12, 18)\nRESULT = f'7h{m:02d}'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (m == 36)\n",
            proofExpectedAnswer="7h36",
        ),
        # CAC3-13 (C)
        StagedCandidate(
            candidateId="CAC3-13", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q09", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="painel de luzes rítmicas em exposição de física escolar",
            question=AuthorQuestionPayload(
                title="Sincronia de três lâmpadas piscantes na feira de física",
                statement=(
                    "Em um experimento de ondas da feira de física, três lâmpadas LED piscam em ciclos regulares "
                    "e independentes: a lâmpada verde acende a cada $8$ segundos, a azul a cada $12$ segundos e "
                    "a amarela a cada $15$ segundos.\n\n"
                    "Se todas acenderam juntas no instante inicial, após quantos segundos as três voltarão a "
                    "acender exatamente no mesmo instante?"
                ),
                olympiad="cactus", level="Nível 2", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$60\\text{ s}$"),
                    QuestionOption(label="B", text="$90\\text{ s}$"),
                    QuestionOption(label="C", text="$120\\text{ s}$"),
                    QuestionOption(label="D", text="$180\\text{ s}$"),
                    QuestionOption(label="E", text="$240\\text{ s}$"),
                ],
                correctOption="C",
                hint="Fatore $8 = 2^3$, $12 = 2^2 \\cdot 3$ e $15 = 3 \\cdot 5$ para calcular o mínimo múltiplo comum.",
                authorSolution=(
                    "Decompondo em fatores primos: $8 = 2^3$, $12 = 2^2 \\cdot 3$ e $15 = 3 \\cdot 5$. "
                    "O mínimo múltiplo comum toma a maior potência de cada primo:\n\n"
                    "$$\\operatorname{mmc}(8, 12, 15) = 2^3 \\cdot 3 \\cdot 5 = 8 \\cdot 15 = 120\\text{ segundos}.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nm = math.lcm(8, 12, 15)\nRESULT = str(m)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (m == 120)\n",
            proofExpectedAnswer="120",
        ),
        # CAC3-14 (D)
        StagedCandidate(
            candidateId="CAC3-14", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q10", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="cronograma automático de irrigação de três estufas escolares",
            question=AuthorQuestionPayload(
                title="Coincidência da irrigação automática em três estufas",
                statement=(
                    "O sistema de irrigação de uma horta agroecológica escolar aciona automaticamente a estufa "
                    "de alfaces a cada $4$ dias, a de tomates a cada $6$ dias e a de pimentões a cada $9$ dias.\n\n"
                    "Sabendo que hoje as três estufas foram irrigadas juntas, daqui a quantos dias ocorrerá a "
                    "próxima irrigação simultânea nas três estufas?"
                ),
                olympiad="cactus", level="Nível 1", topic="teoria-dos-numeros", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$18\\text{ dias}$"),
                    QuestionOption(label="B", text="$24\\text{ dias}$"),
                    QuestionOption(label="C", text="$30\\text{ dias}$"),
                    QuestionOption(label="D", text="$36\\text{ dias}$"),
                    QuestionOption(label="E", text="$72\\text{ dias}$"),
                ],
                correctOption="D",
                hint="Encontre o menor número positivo que é múltiplo simultâneo de $4$, $6$ e $9$.",
                authorSolution=(
                    "Fatorando os períodos: $4 = 2^2$, $6 = 2 \\cdot 3$ e $9 = 3^2$. Portanto:\n\n"
                    "$$\\operatorname{mmc}(4, 6, 9) = 2^2 \\cdot 3^2 = 4 \\cdot 9 = 36\\text{ dias}.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="import math\nm = math.lcm(4, 6, 9)\nRESULT = str(m)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (m == 36)\n",
            proofExpectedAnswer="36",
        ),
        # CAC3-15 (E)
        StagedCandidate(
            candidateId="CAC3-15", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q13", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="votação para escolha de oficinas artísticas do semestre",
            question=AuthorQuestionPayload(
                title="Votos recebidos pela oficina de cinema na votação cultural",
                statement=(
                    "Em uma consulta com $200$ participantes para escolher a oficina cultural do semestre, "
                    "cada votante indicou exatamente uma opção: $\\dfrac{3}{8}$ votaram em Teatro, $45\\%$ "
                    "votaram em Dança e os demais escolheram Cinema.\n\n"
                    "Quantos votos a oficina de Cinema recebeu?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$15$"),
                    QuestionOption(label="B", text="$20$"),
                    QuestionOption(label="C", text="$25$"),
                    QuestionOption(label="D", text="$30$"),
                    QuestionOption(label="E", text="$35$"),
                ],
                correctOption="E",
                hint="Calcule quantos votos correspondem a $\\dfrac{3}{8}$ de $200$ e a $45\\%$ de $200$, depois subtraia a soma de $200$.",
                authorSolution=(
                    "Calculando os votos das duas primeiras oficinas:\n\n"
                    "- Teatro: $\\dfrac{3}{8} \\cdot 200 = 3 \\cdot 25 = 75$ votos.\n"
                    "- Dança: $45\\% \\cdot 200 = 0{,}45 \\cdot 200 = 90$ votos.\n\n"
                    "Logo, a oficina de Cinema recebeu:\n\n"
                    "$$200 - (75 + 90) = 200 - 165 = 35\\text{ votos}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\ncinema = 200 - Fraction(3,8)*200 - Fraction(45,100)*200\nRESULT = str(cinema)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (cinema == 35)\n",
            proofExpectedAnswer="35",
        ),
        # CAC3-16 (A)
        StagedCandidate(
            candidateId="CAC3-16", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q14", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="liquidação de material escolar de início de ano",
            question=AuthorQuestionPayload(
                title="Preço promocional de uma mochila com desconto à vista",
                statement=(
                    "Em uma papelaria de bairro, uma mochila escolar anunciada por R$ 160,00 está com "
                    "desconto promocional de $15\\%$ para pagamento à vista.\n\n"
                    "Qual valor um cliente pagará por essa mochila aproveitando o desconto à vista?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 136,00"),
                    QuestionOption(label="B", text="R$ 138,00"),
                    QuestionOption(label="C", text="R$ 140,00"),
                    QuestionOption(label="D", text="R$ 144,00"),
                    QuestionOption(label="E", text="R$ 145,00"),
                ],
                correctOption="A",
                hint="Calcule $10\\%$ de $160$ ($16$) e $5\\%$ de $160$ ($8$) para achar rapidamente $15\\%$ de desconto.",
                authorSolution=(
                    "O valor do desconto de $15\\%$ sobre R$ 160,00 é:\n\n"
                    "$$0{,}15 \\cdot 160 = 24\\text{ reais}.$$\n\n"
                    "Subtraindo o desconto do preço original:\n\n"
                    "$$160 - 24 = 136\\text{ reais}.$$\n\n"
                    "Portanto, o cliente pagará R$ 136,00 (alternativa A)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = 160 * (1 - Fraction(15, 100))\nRESULT = str(p)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = (p == 136)\n",
            proofExpectedAnswer="136",
        ),
        # CAC3-17 (B)
        StagedCandidate(
            candidateId="CAC3-17", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q15", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="reajuste e liquidação de uniformes esportivos na loja",
            question=AuthorQuestionPayload(
                title="Preço final após aumento de 25% seguido de desconto de 10%",
                statement=(
                    "Uma camiseta esportiva custava originalmente R$ 80,00. No início da temporada, seu preço "
                    "sofreu um acréscimo de $25\\%$. Meses depois, durante uma liquidação, esse novo preço "
                    "recebeu um desconto de $10\\%$.\n\n"
                    "Qual passou a ser o preço final da camiseta na liquidação?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="medio", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="R$ 88,00"),
                    QuestionOption(label="B", text="R$ 90,00"),
                    QuestionOption(label="C", text="R$ 92,00"),
                    QuestionOption(label="D", text="R$ 94,00"),
                    QuestionOption(label="E", text="R$ 96,00"),
                ],
                correctOption="B",
                hint="Aplique primeiro o acréscimo de $25\\%$ sobre R$ 80,00 para achar o preço intermediário, e só então aplique o desconto de $10\\%$ sobre esse novo valor.",
                authorSolution=(
                    "Com o acréscimo de $25\\%$ (um quarto de R$ 80,00 = R$ 20,00), o preço subiu para:\n\n"
                    "$$80 + 20 = 100\\text{ reais}.$$\n\n"
                    "Aplicando o desconto de $10\\%$ sobre R$ 100,00 (abatimento de R$ 10,00):\n\n"
                    "$$100 - 10 = 90\\text{ reais}.$$\n\n"
                    "Portanto, o preço final é R$ 90,00 (alternativa B)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from fractions import Fraction\np = 80 * Fraction(125, 100) * Fraction(90, 100)\nRESULT = str(p)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = (p == 90)\n",
            proofExpectedAnswer="90",
        ),
        # CAC3-18 (C)
        StagedCandidate(
            candidateId="CAC3-18", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q16", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="bilheteria de sessão educativa no planetário comunitário",
            question=AuthorQuestionPayload(
                title="Ingressos do tipo inteira vendidos na sessão do planetário",
                statement=(
                    "Para uma sessão especial em um planetário comunitário, foram vendidos exatamente $40$ "
                    "ingressos entre entradas inteiras (R$ 12,00 cada) e meias-entradas (R$ 7,00 cada), "
                    "totalizando uma arrecadação de R$ 385,00.\n\n"
                    "Quantos ingressos do tipo inteira foram vendidos nessa sessão?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$17$"),
                    QuestionOption(label="B", text="$19$"),
                    QuestionOption(label="C", text="$21$"),
                    QuestionOption(label="D", text="$23$"),
                    QuestionOption(label="E", text="$25$"),
                ],
                correctOption="C",
                hint="Monte o sistema $x + y = 40$ e $12x + 7y = 385$, ou imagine que todos os $40$ ingressos fossem meias (R$ 280,00) e divida a diferença por R$ 5,00.",
                authorSolution=(
                    "Sejam $x$ a quantidade de inteiras e $y$ a de meias-entradas:\n\n"
                    "$$\\begin{cases} x + y = 40 \\\\ 12x + 7y = 385 \\end{cases}$$\n\n"
                    "Substituindo $y = 40 - x$ na segunda equação:\n\n"
                    "$$12x + 7(40 - x) = 385 \\implies 5x + 280 = 385 \\implies 5x = 105 \\implies x = 21.$$\n\n"
                    "Portanto, foram vendidos $21$ ingressos do tipo inteira (alternativa C)."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, Eq, solve\nx, y = symbols('x y')\ns = solve([Eq(x + y, 40), Eq(12*x + 7*y, 385)], (x, y))\nRESULT = str(s[x])\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (s[x] == 21 and s[y] == 19)\n",
            proofExpectedAnswer="21",
        ),
        # CAC3-19 (D)
        StagedCandidate(
            candidateId="CAC3-19", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q17", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="visita ao mirante usando bondinho elétrico e escadaria",
            question=AuthorQuestionPayload(
                title="Duração completa do passeio ao mirante pela escadaria",
                statement=(
                    "Para visitar o mirante de um parque ecológico, Helena dispõe de dois acessos: o bondinho "
                    "elétrico e a escadaria panorâmica, mantendo sempre a mesma duração por trecho em cada acesso. "
                    "Ao subir no bondinho e descer pela escadaria, ela consome $52$ minutos. Quando utiliza o "
                    "bondinho nos dois trechos (subida e descida), o passeio consome $28$ minutos.\n\n"
                    "Quantos minutos duraria a visita completa se Helena percorresse ambos os trechos pela "
                    "escadaria panorâmica?"
                ),
                olympiad="cactus", level="Nível 2", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$64\\text{ min}$"),
                    QuestionOption(label="B", text="$68\\text{ min}$"),
                    QuestionOption(label="C", text="$72\\text{ min}$"),
                    QuestionOption(label="D", text="$76\\text{ min}$"),
                    QuestionOption(label="E", text="$80\\text{ min}$"),
                ],
                correctOption="D",
                hint="Encontre primeiro a duração de apenas um trecho de bondinho (metade de $28$ min), depois descubra a duração de um trecho na escadaria e dobre-a.",
                authorSolution=(
                    "Sejam $b$ a duração de um trecho no bondinho e $e$ a duração de um trecho na escadaria:\n\n"
                    "- Dois trechos de bondinho: $2b = 28 \\implies b = 14\\text{ minutos}$.\n"
                    "- Um de bondinho e um na escadaria: $b + e = 52 \\implies 14 + e = 52 \\implies e = 38\\text{ minutos}$.\n\n"
                    "Logo, dois trechos pela escadaria panorâmica duram:\n\n"
                    "$$2e = 2 \\cdot 38 = 76\\text{ minutos}.$$\n\n"
                    "Alternativa correta: D."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, Eq, solve\nb, e = symbols('b e')\ns = solve([Eq(2*b, 28), Eq(b + e, 52)], (b, e))\nans = 2 * s[e]\nRESULT = str(ans)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = (ans == 76)\n",
            proofExpectedAnswer="76",
        ),
        # CAC3-20 (E)
        StagedCandidate(
            candidateId="CAC3-20", officialRefId="cactus:2022:Simulado 1:Nível 1 e 2:Q18", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="coleção compartilhada de figurinhas de animais brasileiros",
            question=AuthorQuestionPayload(
                title="Figurinhas de fauna brasileira na coleção de Clara",
                statement=(
                    "Clara e Davi colecionam figurinhas da fauna brasileira e possuem juntos exatamente $82$ "
                    "figurinhas. Sabe-se que Clara possui $7$ unidades a mais do que o dobro do total de Davi.\n\n"
                    "Quantas figurinhas pertencem à coleção de Clara?"
                ),
                olympiad="cactus", level="Nível 1", topic="algebra", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$45$"),
                    QuestionOption(label="B", text="$49$"),
                    QuestionOption(label="C", text="$51$"),
                    QuestionOption(label="D", text="$55$"),
                    QuestionOption(label="E", text="$57$"),
                ],
                correctOption="E",
                hint="Represente a coleção de Davi por $d$ e a de Clara por $2d + 7$; encontre $d$ primeiro e não esqueça de calcular $2d + 7$ ao final.",
                authorSolution=(
                    "Chamando de $d$ o número de figurinhas de Davi, Clara possui $2d + 7$. Como a soma é $82$:\n\n"
                    "$$d + (2d + 7) = 82 \\implies 3d = 75 \\implies d = 25.$$\n\n"
                    "Portanto, Clara possui:\n\n"
                    "$$2 \\cdot 25 + 7 = 57\\text{ figurinhas}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="from sympy import symbols, Eq, solve\nd = symbols('d')\nd_val = solve(Eq(d + 2*d + 7, 82), d)[0]\nc_val = 2*d_val + 7\nRESULT = str(c_val)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = (c_val == 57 and d_val == 25)\n",
            proofExpectedAnswer="57",
        ),
        # CAC3-21 (C) — SVG 3D ISOMÉTRICO COLORIDO
        StagedCandidate(
            candidateId="CAC3-21", officialRefId="cactus:2022:Simulado 2:Nível 1 e 2:Q17", batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo", contextScenario="modelagem de peça maciça em degrau na oficina escolar",
            question=AuthorQuestionPayload(
                title="Volume total da peça maciça em formato de degrau",
                statement=(
                    "Na oficina de maquetes, um estudante construiu uma peça maciça em formato de degrau "
                    "unindo dois blocos retangulares, conforme o desenho isométrico a seguir. O bloco inferior (azul) "
                    "mede $10\\text{ cm}$ de comprimento, $6\\text{ cm}$ de profundidade e $4\\text{ cm}$ de altura; "
                    "sobre o lado esquerdo, apoia-se um bloco superior (amarelo) de $4\\text{ cm}$ de comprimento, "
                    "$6\\text{ cm}$ de profundidade e $5\\text{ cm}$ de altura.\n\n"
                    "Qual é o volume total dessa peça em centímetros cúbicos?"
                ),
                olympiad="cactus", level="Nível 2", topic="geometria", difficulty="dificil", type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$280\\text{ cm}^3$"),
                    QuestionOption(label="B", text="$320\\text{ cm}^3$"),
                    QuestionOption(label="C", text="$360\\text{ cm}^3$"),
                    QuestionOption(label="D", text="$400\\text{ cm}^3$"),
                    QuestionOption(label="E", text="$440\\text{ cm}^3$"),
                ],
                correctOption="C",
                hint="Calcule separadamente o volume de cada bloco retangular ($V = \\text{comprimento} \\times \\text{profundidade} \\times \\text{altura}$) e some os dois resultados.",
                authorSolution=(
                    "Decompondo a peça nos dois blocos retangulares:\n\n"
                    "- Bloco inferior (azul): $V_1 = 10 \\cdot 6 \\cdot 4 = 240\\text{ cm}^3$.\n"
                    "- Bloco superior (amarelo): $V_2 = 4 \\cdot 6 \\cdot 5 = 120\\text{ cm}^3$.\n\n"
                    "Somando os dois volumes:\n\n"
                    "$$V_{\\text{total}} = 240 + 120 = 360\\text{ cm}^3.$$\n\n"
                    "Alternativa correta: C."
                ),
                figure=QuestionFigure(
                    url="/figures/cactus/solido-blocos-composto.svg",
                    alt="Ilustração isométrica colorida de sólido em degrau composto por bloco inferior azul de 10 por 6 por 4 cm e bloco superior amarelo de 4 por 6 por 5 cm.",
                    caption="Figura — Peça tridimensional em formato de degrau.",
                ),
                isOriginal=True, sourceNote="Questão autoral PreparOlímpia.", published=False,
            ),
            proofCode="v1 = 10 * 6 * 4\nv2 = 4 * 6 * 5\nv = v1 + v2\nRESULT = str(v)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = (v == 360)\n",
            proofExpectedAnswer="360", visualQaStatus="pending",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    cards = build_abstract_cards()
    CARDS_PATH.write_text(json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2), encoding="utf-8")

    svg_map = {"cactus/solido-blocos-composto.svg": build_svg_solido_blocos()}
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
