"""Construtor do lote oba_b8 (25 questões autorais OBA 2021 Nível 3 e Nível 4)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "oba_b8"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["oba_espacial"]

    # 1. Fluxo radiativo e lei do inverso do quadrado (oba-b8-02-fluxo-fotometro.svg)
    svg1 = EditorialSvg(520, 260, "Diluição geométrica da luz estelar", bg=th["space_top"])
    svg1.defs.append(
        '<radialGradient id="starGlow" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{th["sun_core"]}"/>'
        f'<stop offset="60%" stop-color="{th["sun_mid"]}"/>'
        f'<stop offset="100%" stop-color="{th["sun_glow"]}" stop-opacity="0"/>'
        "</radialGradient>"
    )
    svg1.circle(70, 135, 34, fill="url(#starGlow)", stroke="none")
    svg1.circle(70, 135, 14, fill=th["sun_core"], stroke=th["sun_mid"], stroke_width=2)
    svg1.text(70, 185, "Estrela", fill=th["ink_light"], size=13, weight="bold")
    # Raios do feixe
    svg1.line(84, 128, 430, 52, stroke=th["sun_mid"], stroke_width=1.4, dash="5,4")
    svg1.line(84, 142, 430, 218, stroke=th["sun_mid"], stroke_width=1.4, dash="5,4")
    # Painel 1 (distância d, 1x1)
    svg1.rect(185, 108, 36, 54, rx=3, fill=th["card_bg"], stroke=th["orbit"], stroke_width=2)
    svg1.text(203, 140, "A", fill=th["sun_core"], size=14, weight="bold")
    svg1.text(203, 88, "Distância d", fill=th["orbit"], size=12, weight="bold")
    svg1.text(203, 185, "1 painel", fill=th["muted_light"], size=12)
    # Painel 2 (distância 3d, 3x3 grade)
    gx, gy, cw, ch = 365, 58, 22, 51
    for r in range(3):
        for c in range(3):
            svg1.rect(gx + c * cw, gy + r * ch, cw, ch, fill=th["card_bg"], stroke=th["orbit"], stroke_width=1.4)
    svg1.text(398, 42, "Distância 3d", fill=th["orbit"], size=12, weight="bold")
    svg1.text(398, 232, "Grade 3 × 3 = 9 painéis", fill=th["muted_light"], size=12)
    (FIGURES_DIR / "oba-b8-02-fluxo-fotometro.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Lei das áreas de Kepler (oba-b8-10-kepler-areas.svg)
    svg2 = EditorialSvg(520, 270, "Segunda Lei de Kepler — áreas iguais", bg=th["space_top"])
    svg2.ellipse(260, 138, 200, 96, fill="none", stroke=th["orbit"], stroke_width=2.2)
    # Foco (Sol) em x = 140, y = 138
    sx, sy = 140, 138
    # Setor próximo ao periélio (largo angularmente)
    svg2.polygon([(sx, sy), (60, 138), (94, 72)], fill="#3b82f6", fill_opacity=0.45, stroke=th["orbit"], stroke_width=1.4)
    # Setor próximo ao afélio (estreito angularmente)
    svg2.polygon([(sx, sy), (456, 118), (456, 158)], fill="#f59e0b", fill_opacity=0.40, stroke=th["sun_mid"], stroke_width=1.4)
    # Sol
    svg2.circle(sx, sy, 16, fill=th["sun_core"], stroke=th["sun_mid"], stroke_width=2.2)
    svg2.text(sx, sy + 34, "Estrela", fill=th["sun_core"], size=12, weight="bold")
    # Planeta nas extremidades
    svg2.circle(60, 138, 6, fill=th["earth_atmo"], stroke=th["ink_light"], stroke_width=1.5)
    svg2.circle(94, 72, 6, fill=th["earth_atmo"], stroke=th["ink_light"], stroke_width=1.5)
    svg2.circle(456, 118, 6, fill=th["earth_atmo"], stroke=th["ink_light"], stroke_width=1.5)
    svg2.circle(456, 158, 6, fill=th["earth_atmo"], stroke=th["ink_light"], stroke_width=1.5)
    # Rótulos
    svg2.text(98, 120, "S₁", fill=th["ink_light"], size=14, weight="bold")
    svg2.text(365, 143, "S₂", fill=th["sun_core"], size=14, weight="bold")
    svg2.text(44, 162, "P", fill=th["orbit"], size=13, weight="bold")
    svg2.text(476, 142, "Q", fill=th["sun_mid"], size=13, weight="bold")
    svg2.text(260, 24, "S₁ = S₂ (mesmo intervalo de tempo Δt)", fill=th["ink_light"], size=13, weight="bold")
    (FIGURES_DIR / "oba-b8-10-kepler-areas.svg").write_text(svg2.render(), encoding="utf-8")

    # 3. Espectro com deslocamento para o vermelho (oba-b8-15-espectro-doppler.svg)
    svg3 = EditorialSvg(540, 250, "Comparação espectral — efeito Doppler", bg=th["space_top"])
    svg3.text(270, 26, "Comprimento de onda λ (nm)", fill=th["ink_light"], size=13, weight="bold")
    # Faixa superior: Laboratório
    svg3.text(22, 74, "Repouso", fill=th["orbit"], size=12, weight="bold", anchor="start")
    svg3.rect(115, 50, 390, 42, rx=4, fill="#1e293b", stroke=th["card_border"], stroke_width=1.5)
    for lx in (175, 255, 360):
        svg3.line(lx, 50, lx, 92, stroke="#38bdf8", stroke_width=3.2)
    svg3.text(360, 43, "600 nm", fill=th["muted_light"], size=11)
    # Faixa inferior: Galáxia observada (deslocada para direita / vermelho)
    svg3.text(22, 164, "Galáxia", fill=th["sun_mid"], size=12, weight="bold", anchor="start")
    svg3.rect(115, 140, 390, 42, rx=4, fill="#1e293b", stroke=th["card_border"], stroke_width=1.5)
    for lx in (205, 290, 405):
        svg3.line(lx, 140, lx, 182, stroke="#f97316", stroke_width=3.2)
    svg3.text(405, 133, "618 nm", fill=th["sun_core"], size=11, weight="bold")
    # Setas de deslocamento
    svg3.line(360, 98, 405, 120, stroke=th["sun_core"], stroke_width=1.8, dash="4,3")
    svg3.text(140, 214, "← Azul (menor λ)", fill="#60a5fa", size=12, weight="bold", anchor="start")
    svg3.text(490, 214, "Vermelho (maior λ) →", fill="#fb923c", size=12, weight="bold", anchor="end")
    (FIGURES_DIR / "oba-b8-15-espectro-doppler.svg").write_text(svg3.render(), encoding="utf-8")

    # 4. Transferência orbital de Hohmann (oba-b8-22-orbita-hohmann.svg)
    svg4 = EditorialSvg(520, 280, "Órbita de transferência elíptica entre duas órbitas circulares", bg=th["space_top"])
    cx, cy = 240, 145
    # Órbita externa circular (r2 = 105)
    svg4.circle(cx, cy, 105, fill="none", stroke=th["orbit"], stroke_width=1.8, dash="6,4")
    # Órbita interna circular (r1 = 45)
    svg4.circle(cx, cy, 45, fill="none", stroke="#38bdf8", stroke_width=1.8)
    # Elipse de transferência: perigeu em (cx - 45, cy), apogeu em (cx + 105, cy) -> centro (cx + 30, cy), a=75, b=68
    svg4.ellipse(cx + 30, cy, 75, 68, fill="none", stroke=th["sun_mid"], stroke_width=2.4)
    # Planeta central
    svg4.circle(cx, cy, 18, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    svg4.text(cx, cy + 4, "T", fill=th["ink_light"], size=13, weight="bold")
    # Pontos de queima
    svg4.circle(cx - 45, cy, 6, fill=th["rocket_accent"], stroke=th["ink_light"], stroke_width=1.5)
    svg4.circle(cx + 105, cy, 6, fill=th["rocket_gold"], stroke=th["ink_light"], stroke_width=1.5)
    # Rótulos
    svg4.text(cx - 98, cy + 4, "Queima 1 (Δv₁)", fill="#fca5a5", size=12, weight="bold")
    svg4.text(cx + 170, cy + 4, "Queima 2 (Δv₂)", fill=th["sun_core"], size=12, weight="bold")
    svg4.text(cx, 26, "Órbita externa (raio r₂)", fill=th["orbit"], size=12, weight="bold")
    svg4.text(cx + 30, 266, "Elipse de transferência", fill=th["sun_mid"], size=12, weight="bold")
    (FIGURES_DIR / "oba-b8-22-orbita-hohmann.svg").write_text(svg4.render(), encoding="utf-8")


def build_batch() -> None:
    generate_svgs()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        area: str,
        topic: str,
        subtopic: str,
        level: str,
        difficulty: str,
        domain: str,
        scenario: str,
        core_skill: str,
        mechanism: str,
        given: str,
        asked: str,
        inversion: str,
        title: str,
        statement: str,
        options: list[tuple[str, str]],
        correct: str,
        hint: str,
        solution: str,
        proof_code: str,
        expected_answer: str,
        figure: QuestionFigure | None = None,
        figure_archetype: str = "",
    ) -> None:
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = figure is not None
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="oba",
                area=area,
                targetLevel=level,
                targetPhase="Fase Única",
                targetType="multipla_escolha",
                topic=topic,
                subtopic=subtopic,
                difficulty=difficulty,
                coreSkill=core_skill,
                mathematicalOrScientificMechanism=mechanism,
                givenStructure=given,
                askedStructure=asked,
                inversionDirective=inversion,
                requiresFigure=has_fig,
                figureArchetype=figure_archetype,
                visualStyle="ilustracao_contextualizada" if has_fig else "texto_puro",
                abstractionProfile="contextual_cientifico",
                sourceKind="metadata_only",
            )
        )
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="oba",
            level=level,
            topic=topic,
            subtopic=subtopic,
            difficulty=difficulty,
            type="multipla_escolha",
            options=[QuestionOption(label=lbl, text=txt) for lbl, txt in options],
            correctOption=correct,
            hint=hint,
            authorSolution=solution,
            figure=figure,
            isOriginal=True,
            sourceNote="Questão autoral PreparOlímpia.",
            published=False,
        )
        candidates.append(
            StagedCandidate(
                candidateId=cid,
                officialRefId=ref_id,
                batchId=BATCH_ID,
                contextDomain=domain,
                contextScenario=scenario,
                question=q,
                proofCode=proof_code,
                proofExpectedAnswer=expected_answer,
                figureSpec={"url": figure.url} if figure else None,
                visualQaStatus="pending" if has_fig else "not_applicable",
            )
        )

    # 01 (A) — N3 Q05 — gravitacao-forca-peso
    add_item(
        1,
        "oba:2021:Fase Única:Nível 3:Q05",
        "astronomia",
        "astronomia-aprofundamento",
        "gravitacao-forca-peso",
        "Nível 3",
        "medio",
        "exogeologia_sondas",
        "Rover geológico testando dinamômetro em exoplaneta rochoso compacto",
        "Comparar a força peso em um astro fictício usando massa e gravidade superficial.",
        "Escala proporcional da gravidade superficial g = G M / R^2 e peso P = m g.",
        "Massa de um equipamento e razão entre gravidades locais.",
        "Peso registrado pelo equipamento na superfície do exoplaneta.",
        "Trocar comparação direta por calibração de mola em laboratório de campo.",
        "Dinamômetro em exoplaneta denso",
        (
            "Um rover de prospecção mineral possui massa total de $80\\,\\text{kg}$. Em ensaios na Terra, "
            "adotando aceleração gravitacional $g_T = 10\\,\\text{m/s}^2$, o módulo pesa $800\\,\\text{N}$. "
            "Esse mesmo rover é enviado a um exoplaneta rochoso cuja gravidade superficial vale "
            "$g_X = 1{,}6\\,g_T$. Ao pousar com segurança nesse mundo, qual será o peso indicado por uma "
            "balança de mola calibrada em newtons?"
        ),
        [
            ("A", "$1\\,280\\,\\text{N}$"),
            ("B", "$800\\,\\text{N}$"),
            ("C", "$500\\,\\text{N}$"),
            ("D", "$1\\,600\\,\\text{N}$"),
            ("E", "$128\\,\\text{N}$"),
        ],
        "A",
        "A massa do rover permanece inalterada em qualquer astro; multiplique-a pela nova gravidade superficial.",
        (
            "A massa do equipamento é uma propriedade invariante: $m = 80\\,\\text{kg}$.\n\n"
            "No exoplaneta, a aceleração gravitacional vale:\n"
            "$$g_X = 1{,}6 \\times 10 = 16\\,\\text{m/s}^2$$\n\n"
            "Logo, o peso medido pelo dinamômetro é:\n"
            "$$P_X = m \\cdot g_X = 80 \\times 16 = 1\\,280\\,\\text{N}.$$\n\n"
            "Alternativa correta: **A**."
        ),
        "m = 80\ng_t = 10\ng_x = 1.6 * g_t\nRESULT = int(m * g_x)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 1280, 'B': 800, 'C': 500, 'D': 1600, 'E': 128}",
        "1280",
    )

    # 02 (B) — N3 Q06 — brilho-fluxo-magnitude-luminosidade (SVG)
    add_item(
        2,
        "oba:2021:Fase Única:Nível 3:Q06",
        "astronomia",
        "astronomia-aprofundamento",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 3",
        "dificil",
        "fotometria_estelar",
        "Painéis sensores medindo diluição de fluxo luminoso a d e 3d",
        "Aplicar a lei do inverso do quadrado da distância ao fluxo radiativo estelar.",
        "Conservação da potência luminosa distribuída sobre área proporcional ao quadrado do raio.",
        "Fluxo medido em painel unitário à distância d e esquema em grade à distância 3d.",
        "Fração do fluxo recebido por um único painel à distância triplicada.",
        "Usar grade visual de painéis solares em vez de tabela numérica abstrata.",
        "Diluição da luz em painéis sensores",
        (
            "Um feixe luminoso emitido por uma estrela ilumina integralmente um painel fotométrico quadrado "
            "posicionado à distância $d$, registrando fluxo de $360\\,\\text{W/m}^2$. Conforme o diagrama, "
            "quando o mesmo feixe propaga-se até a distância $3d$, ele se espalha uniformemente sobre "
            "uma grade composta por $9$ painéis idênticos ao primeiro. Qual fluxo luminoso atinge cada "
            "painel individual nessa nova posição?"
        ),
        [
            ("A", "$120\\,\\text{W/m}^2$"),
            ("B", "$40\\,\\text{W/m}^2$"),
            ("C", "$90\\,\\text{W/m}^2$"),
            ("D", "$180\\,\\text{W/m}^2$"),
            ("E", "$60\\,\\text{W/m}^2$"),
        ],
        "B",
        "Ao triplicar a distância da fonte, a mesma energia espalha-se por uma área $3^2 = 9$ vezes maior.",
        (
            "Pela lei do inverso do quadrado da distância, o fluxo radiativo $F$ decresce proporcionalmente a $1/d^2$:\n"
            "$$F(3d) = \\frac{F(d)}{3^2} = \\frac{360}{9} = 40\\,\\text{W/m}^2.$$\n\n"
            "Cada um dos $9$ painéis da grade recebe exatamente um nono da potência total do feixe.\n\n"
            "Alternativa correta: **B**."
        ),
        "f1 = 360\nf2 = f1 // (3**2)\nRESULT = f2\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 120, 'B': 40, 'C': 90, 'D': 180, 'E': 60}",
        "40",
        figure=QuestionFigure(
            url="/figures/oba-b8-02-fluxo-fotometro.svg",
            alt="Diagrama mostrando uma estrela emitindo um feixe que cobre 1 painel à distância d e uma grade 3 por 3 de 9 painéis à distância 3d.",
            caption="Espalhamento geométrico de um feixe luminoso entre as distâncias d e 3d.",
        ),
        figure_archetype="fluxo_inverso_quadrado",
    )

    # 03 (C) — N3 Q07 — unidades-de-distancia
    add_item(
        3,
        "oba:2021:Fase Única:Nível 3:Q07",
        "astronomia",
        "astronomia-aprofundamento",
        "unidades-de-distancia",
        "Nível 3",
        "medio",
        "cartografia_estelar",
        "Planejamento de telemetria entre cinturão de asteroides e planeta anão",
        "Converter distâncias expressas em Unidades Astronômicas para tempo-luz em minutos.",
        "Proporcionalidade entre distância em UA e tempo de propagação luminosa (~8,3 min por UA).",
        "Distância em UA e referência de 8 minutos por UA para cálculo aproximado.",
        "Intervalo total de viagem de um sinal de rádio em minutos.",
        "Calcular atraso de telemetria para sonda no cinturão externo.",
        "Atraso de rádio no Sistema Solar exterior",
        (
            "Para simplificar simulações escolares de telecomunicações espaciais, um clube de astronomia "
            "adota a aproximação de que um pulso eletromagnético percorre $1\\,\\text{UA}$ em $8{,}3\\,\\text{minutos}$. "
            "Uma sonda automatizada operando a $20\\,\\text{UA}$ da nossa antena terrestre envia uma imagem "
            "comprimida de anéis gelados. Quanto tempo esse sinal leva para alcançar a recepção?"
        ),
        [
            ("A", "$83\\,\\text{minutos}$"),
            ("B", "$120\\,\\text{minutos}$"),
            ("C", "$166\\,\\text{minutos}$"),
            ("D", "$200\\,\\text{minutos}$"),
            ("E", "$249\\,\\text{minutos}$"),
        ],
        "C",
        "Multiplique o número de Unidades Astronômicas pelo tempo gasto pela luz em cada UA.",
        (
            "Sendo $t_1 = 8{,}3\\,\\text{min/UA}$ e a distância igual a $20\\,\\text{UA}$, o tempo de viagem do sinal é:\n"
            "$$\\Delta t = 20 \\times 8{,}3 = 166\\,\\text{minutos}.$$\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = int(round(20 * 8.3))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 83, 'B': 120, 'C': 166, 'D': 200, 'E': 249}",
        "166",
    )

    # 04 (D) — N3 Q08 — conquista-espaco-exploracao-marte
    add_item(
        4,
        "oba:2021:Fase Única:Nível 3:Q08",
        "astronautica",
        "astronautica-aprofundamento",
        "conquista-espaco-exploracao-marte",
        "Nível 3",
        "facil",
        "exploracao_marciana",
        "Análise aerodinâmica de helicóptero experimental na atmosfera rarefeita de Marte",
        "Relacionar a baixa densidade atmosférica marciana ao projeto de aeronaves de rotores.",
        "Sustentação aerodinâmica proporcional à densidade do ar e ao quadrado da velocidade das pás.",
        "Característica rarefeita da atmosfera marciana (~1% da densidade terrestre).",
        "Adaptação mecânica indispensável para gerar sustentação em voo marciano.",
        "Abordar voo motorizado autônomo em vez de pouso por paraquedas simples.",
        "Hélice veloz sob o céu marciano",
        (
            "O helicóptero experimental *Ingenuity* comprovou que o voo controlado é viável em Marte, "
            "apesar de a densidade atmosférica junto ao solo marciano corresponder a cerca de $1\\%$ da "
            "densidade encontrada ao nível do mar terrestre. Para compensar esse ar extremamente rarefeito "
            "e produzir sustentação suficiente, qual solução técnica foi essencial em seu projeto?"
        ),
        [
            ("A", "Substituir os rotores por balões inflados com gás carbônico líquido"),
            ("B", "Construir fuselagem maciça de aço para aumentar o peso do veículo"),
            ("C", "Utilizar motores a jato movidos a oxigênio atmosférico local"),
            ("D", "Combinar estrutura ultraleve com pás largas girando em altíssima rotação"),
            ("E", "Operar somente durante tempestades elétricas para aproveitar descargas"),
        ],
        "D",
        "Com pouquíssimas moléculas de gás por metro cúbico, as pás precisam varrer grande volume de ar muito rapidamente e carregar pouca massa.",
        (
            "A força de sustentação depende da densidade do fluido, da área das pás e da velocidade angular.\n\n"
            "Como o ar marciano é cerca de cem vezes menos denso que o terrestre, o helicóptero precisa "
            "ser extremamente leve e girar seus rotores contrarrotativos a milhares de rotações por minuto "
            "para deslocar massa de gás suficiente e decolar.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'estrutura_ultraleve_alta_rotacao'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'balao', 'B': 'aco', 'C': 'jato_o2', 'D': 'estrutura_ultraleve_alta_rotacao', 'E': 'tempestade'}",
        "estrutura_ultraleve_alta_rotacao",
    )

    # 05 (E) — N3 Q09 — programa-espacial-brasileiro
    add_item(
        5,
        "oba:2021:Fase Única:Nível 3:Q09",
        "astronautica",
        "astronautica-aprofundamento",
        "programa-espacial-brasileiro",
        "Nível 3",
        "facil",
        "programa_espacial_nacional",
        "Observação da cobertura vegetal brasileira pelo satélite Amazônia-1",
        "Identificar a função principal e o marco tecnológico do satélite Amazônia-1.",
        "Sensoriamento remoto óptico em órbita heliossíncrona para monitoramento ambiental.",
        "Satélite brasileiro lançado em 2021 com plataforma multimissão própria.",
        "Missão prioritária desempenhada pelo satélite em órbita.",
        "Destacar o papel de monitoramento ambiental contínuo e autonomia de plataforma.",
        "Olhos ópticos sobre os biomas",
        (
            "Lançado em fevereiro de 2021, o satélite *Amazônia-1* marcou uma etapa histórica da engenharia "
            "espacial brasileira por ter sido integralmente projetado, integrado e testado no país sobre "
            "a Plataforma Multimissão. Qual é a principal aplicação prática das imagens geradas por sua "
            "câmera óptica de visada larga?"
        ),
        [
            ("A", "Transmitir sinais de telefonia celular 5G em regiões polares"),
            ("B", "Captar ondas gravitacionais emitidas por buracos negros distantes"),
            ("C", "Desviar asteroides próximos da órbita lunar com feixes laser"),
            ("D", "Fornecer propulsão elétrica auxiliar para a Estação Espacial Internacional"),
            ("E", "Monitorar o desmatamento, a agricultura e o uso do solo no território"),
        ],
        "E",
        "Pense no nome do satélite e no tipo de instrumento embarcado: uma câmera óptica voltada para a superfície terrestre.",
        (
            "O *Amazônia-1* opera em órbita polar heliossíncrona equipado com um imageador óptico de "
            "faixa larga que revisita o mesmo ponto do planeta a cada cinco dias.\n\n"
            "Seus dados abastecem sistemas de alerta de desmatamento, gestão agrícola e monitoramento "
            "de recursos hídricos e costeiros.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'monitoramento_desmatamento_solo'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': '5g', 'B': 'ondas_grav', 'C': 'laser', 'D': 'iss', 'E': 'monitoramento_desmatamento_solo'}",
        "monitoramento_desmatamento_solo",
    )

    # 06 (B) — N3 Q10 — efeito-estufa-camada-ozonio
    add_item(
        6,
        "oba:2021:Fase Única:Nível 3:Q10",
        "astronautica",
        "astronautica-aprofundamento",
        "efeito-estufa-camada-ozonio",
        "Nível 3",
        "medio",
        "quimica_estratosferica",
        "Acordo internacional de banimento de CFCs e regeneração da camada estratosférica de ozônio",
        "Relacionar o Protocolo de Montreal à redução de compostos clorofluorcarbonos que degradam o ozônio.",
        "Cloro liberado por CFCs catalisa a quebra de moléculas de O3 na estratosfera polar.",
        "Tratado assinado em 1987 que eliminou gradualmente gases CFC de aerossóis e refrigeradores.",
        "Resultado ambiental positivo monitorado por satélites após o cumprimento desse tratado.",
        "Abordar o Protocolo de Montreal e química dos CFCs em vez de Vênus ou definição básica.",
        "Protocolo de Montreal e o ozônio polar",
        (
            "Assinado em 1987, o **Protocolo de Montreal** estabeleceu a substituição progressiva dos "
            "compostos clorofluorcarbonos (CFCs) empregados em refrigeradores e aerossóis. Satélites "
            "de sensoriamento atmosférico vêm acompanhando os efeitos dessa medida ao longo das últimas "
            "décadas. Qual fenômeno ambiental esse tratado buscou reverter?"
        ),
        [
            ("A", "O resfriamento súbito dos oceanos profundos por excesso de nitrogênio líquido"),
            ("B", "A destruição catalítica das moléculas de ozônio na estratosfera por átomos de cloro"),
            ("C", "O desaparecimento do campo magnético terrestre sobre o Atlântico Sul"),
            ("D", "A queda na concentração de gás oxigênio respirável abaixo de $5\\%$ na troposfera"),
            ("E", "A paralisação dos ventos alísios provocada por satélites meteorológicos"),
        ],
        "B",
        "Os CFCs alcançam a estratosfera, onde a radiação ultravioleta libera cloro capaz de quebrar milhares de moléculas de $\\text{O}_3$.",
        (
            "Os CFCs são muito estáveis na baixa atmosfera e acabam subindo até a estratosfera. Lá, a "
            "radiação ultravioleta quebra suas ligações e libera átomos livres de cloro, que destroem "
            "cataliticamente o ozônio ($\\text{O}_3$).\n\n"
            "Com a restrição global imposta pelo Protocolo de Montreal, a concentração de cloro "
            "estratosférico vem caindo e a camada de ozônio apresenta sinais de recuperação gradual.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'destruicao_ozonio_por_cloro'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'oceanos', 'B': 'destruicao_ozonio_por_cloro', 'C': 'magnetico', 'D': 'oxigenio', 'E': 'alisios'}",
        "destruicao_ozonio_por_cloro",
    )

    # 07 (C) — N3 Q11 — corpo-humano-no-espaco
    add_item(
        7,
        "oba:2021:Fase Única:Nível 3:Q11",
        "astronautica",
        "astronautica-aprofundamento",
        "corpo-humano-no-espaco",
        "Nível 3",
        "medio",
        "medicina_espacial",
        "Protocolo diário de fisiologia para tripulação em missão orbital longa",
        "Explicar as alterações musculoesqueléticas causadas pela microgravidade prolongada.",
        "Redução da carga mecânica sobre ossos e músculos induz perda de massa óssea e atrofia muscular.",
        "Rotina de exercícios resistidos de duas horas diárias em estação orbital.",
        "Justificativa fisiológica principal desse treinamento obrigatório.",
        "Focar na desmineralização óssea e perda muscular e na medida preventiva adotada.",
        "Treinamento resistido em queda livre",
        (
            "Tripulantes que permanecem meses em órbita baixa dedicam cerca de duas horas diárias a "
            "aparelhos de resistência elástica, bicicletas ergométricas e esteiras com cintos de tração. "
            "Qual alteração fisiológica desencadeada pela microgravidade essa rotina procura minimizar?"
        ),
        [
            ("A", "Aumento acelerado da densidade mineral nos ossos das pernas"),
            ("B", "Crescimento exagerado da massa muscular da panturrilha"),
            ("C", "Desmineralização óssea e atrofia da musculatura postural"),
            ("D", "Congelamento instantâneo da circulação sanguínea nas extremidades"),
            ("E", "Redução permanente da capacidade auditiva pelo vácuo externo"),
        ],
        "C",
        "Sem o esforço constante de sustentar o próprio peso contra o chão, o organismo reduz tecidos que parecem ociosos.",
        (
            "Em ambiente de microgravidade, o esqueleto e os músculos responsáveis pela postura deixam "
            "de sofrer compressão mecânica contínua.\n\n"
            "Sem estímulo de carga, ocorre perda progressiva de cálcio nos ossos (desmineralização) e "
            "atrofia muscular. Exercícios resistidos simulam esforços mecânicos para atenuar esse quadro.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'desmineralizacao_atrofia'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'aumento_osseo', 'B': 'hipertrofia', 'C': 'desmineralizacao_atrofia', 'D': 'congelamento', 'E': 'audicao'}",
        "desmineralizacao_atrofia",
    )

    # 08 (D) — N3 Q12 — foguetes-historicos-e-atuais
    add_item(
        8,
        "oba:2021:Fase Única:Nível 3:Q12",
        "astronautica",
        "astronautica-aprofundamento",
        "foguetes-historicos-e-atuais",
        "Nível 3",
        "medio",
        "engenharia_lancadores",
        "Pouso propulsivo vertical de propulsores modernos em balsas oceânicas",
        "Reconhecer o impacto econômico e técnico da reutilização do primeiro estágio em lançadores atuais.",
        "Reserva de propelente para frenagem supersônica e pouso vertical preserva o hardware mais caro.",
        "Foguetes modernos que retornam o estágio inferior após separar a carga superior.",
        "Motivo principal para investir na recuperação e reutilização do primeiro estágio.",
        "Explorar a engenharia de reutilização em lançadores contemporâneos.",
        "Reutilização do propulsor na era espacial atual",
        (
            "Diferentemente dos antigos veículos descartáveis que afundavam no oceano após um único voo, "
            "lançadores contemporâneos como o *Falcon 9* reservam uma pequena fração de propelente para "
            "reacender seus motores durante a descida e pousar verticalmente sobre plataformas marítimas. "
            "Qual é o principal benefício dessa tecnologia de recuperação?"
        ),
        [
            ("A", "Permitir que o primeiro estágio permaneça voando indefinidamente na estratosfera"),
            ("B", "Eliminar completamente a necessidade de oxidante líquido durante a decolagem"),
            ("C", "Substituir o escudo térmico das cápsulas tripuladas por aletas de alumínio"),
            ("D", "Economizar grandes somas por voo ao reaproveitar a estrutura propulsiva recuperada"),
            ("E", "Aumentar o peso final do satélite entregue no espaço profundo"),
        ],
        "D",
        "Pense no que custa mais caro em um voo comercial: o propelente consumido ou fabricar motores e estrutura do zero a cada disparo.",
        (
            "Em um foguete convencional, a fabricação do primeiro estágio — que concentra a maioria dos "
            "motores e aviônica de potência — responde pela maior fatia do orçamento de lançamento.\n\n"
            "Recuperar, inspecionar e voar novamente esse estágio reduz drasticamente o custo por quilo "
            "enviado ao espaço e acelera a cadência de missões.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'reduzir_custo_reaproveitar'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'estratosfera', 'B': 'sem_oxidante', 'C': 'escudo', 'D': 'reduzir_custo_reaproveitar', 'E': 'peso_satelite'}",
        "reduzir_custo_reaproveitar",
    )

    # 09 (E) — N4 Q01 — coordenadas-solsticios-equinocios-mares
    add_item(
        9,
        "oba:2021:Fase Única:Nível 4:Q01",
        "astronomia",
        "astronomia-ensino-medio",
        "coordenadas-solsticios-equinocios-mares",
        "Nível 4",
        "medio",
        "observacao_local",
        "Apontamento de telescópio dobsoniano usando azimute e altura no sistema horizontal",
        "Distinguir azimute e altura no sistema de coordenadas horizontais locais.",
        "Azimute mede o ângulo ao longo do horizonte a partir do Norte (0° a 360°); altura vai do horizonte (0°) ao zênite (90°).",
        "Registro de um planeta recém-nascido exatamente a Leste com altura de 35°.",
        "Par de coordenadas horizontais (azimute e altura) correspondente a essa posição.",
        "Avaliar o sistema horizontal (azimute/altura) em aplicação prática de campo.",
        "Azimute e altura no apontamento local",
        (
            "Durante uma noite de observação com um telescópio de montagem altazimutal, uma estudante "
            "avista Júpiter nascendo exatamente na direção do ponto cardeal Leste, elevado $35^\\circ$ "
            "acima do horizonte. No sistema de coordenadas horizontais (com azimute contado a partir "
            "do Norte no sentido horário: Norte $= 0^\\circ$, Leste $= 90^\\circ$, Sul $= 180^\\circ$, "
            "Oeste $= 270^\\circ$), qual par $(\\text{azimute},\\;\\text{altura})$ localiza Júpiter nesse instante?"
        ),
        [
            ("A", "$(35^\\circ,\\; 90^\\circ)$"),
            ("B", "$(180^\\circ,\\; 35^\\circ)$"),
            ("C", "$(270^\\circ,\\; 55^\\circ)$"),
            ("D", "$(0^\\circ,\\; 35^\\circ)$"),
            ("E", "$(90^\\circ,\\; 35^\\circ)$"),
        ],
        "E",
        "O azimute indica a direção da bússola (Leste vale $90^\\circ$) e a altura mede o ângulo vertical a partir do horizonte.",
        (
            "Na convenção astronômica adotada no enunciado, o ponto cardeal Leste corresponde ao "
            "azimute $A = 90^\\circ$.\n\n"
            "A altura angular medida diretamente acima do horizonte é $h = 35^\\circ$.\n\n"
            "Logo, o par ordenado $(\\text{azimute},\\;\\text{altura})$ é $(90^\\circ,\\; 35^\\circ)$.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = (90, 35)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': (35, 90), 'B': (180, 35), 'C': (270, 55), 'D': (0, 35), 'E': (90, 35)}",
        "(90, 35)",
    )

    # 10 (A) — N4 Q02 — leis-de-kepler (SVG)
    add_item(
        10,
        "oba:2021:Fase Única:Nível 4:Q02",
        "astronomia",
        "astronomia-ensino-medio",
        "leis-de-kepler",
        "Nível 4",
        "medio",
        "mecanica_celeste",
        "Conservação do momento angular em exoplaneta de órbita excêntrica",
        "Relacionar velocidades orbitais no periélio e afélio pela Segunda Lei de Kepler.",
        "Conservação de r * v = constante nos pontos extremos da elipse (periastro e apoastro).",
        "Distância de periastro r_P = 0,5 UA, apoastro r_Q = 2,0 UA e velocidade no apoastro v_Q = 15 km/s.",
        "Velocidade escalar do exoplaneta ao cruzar o ponto P.",
        "Combinar diagrama qualitativo da Lei das Áreas com cálculo quantitativo de v_P.",
        "Velocidade no periastro de um exoplaneta",
        (
            "O diagrama ilustra a trajetória elíptica de um exoplaneta em torno de sua estrela hospedeira, "
            "destacando dois setores de áreas iguais ($S_1 = S_2$) varridos em intervalos de tempo idênticos. "
            "No ponto mais afastado $Q$ (distância $r_Q = 2{,}0\\,\\text{UA}$), o astro move-se a "
            "$v_Q = 15\\,\\text{km/s}$. Sabendo que no ponto mais próximo $P$ a distância reduz-se para "
            "$r_P = 0{,}5\\,\\text{UA}$ e que $r_P \\cdot v_P = r_Q \\cdot v_Q$, qual é a velocidade "
            "do exoplaneta em $P$?"
        ),
        [
            ("A", "$60\\,\\text{km/s}$"),
            ("B", "$30\\,\\text{km/s}$"),
            ("C", "$45\\,\\text{km/s}$"),
            ("D", "$7{,}5\\,\\text{km/s}$"),
            ("E", "$15\\,\\text{km/s}$"),
        ],
        "A",
        "Nos extremos da elipse, o raio vetor é perpendicular à velocidade; use $r_P v_P = r_Q v_Q$.",
        (
            "Pela Segunda Lei de Kepler (conservação do momento angular orbital), nos pontos extremos da "
            "elipse vale $r_P v_P = r_Q v_Q$:\n"
            "$$v_P = v_Q \\cdot \\frac{r_Q}{r_P} = 15 \\times \\frac{2{,}0}{0{,}5} = 15 \\times 4 = 60\\,\\text{km/s}.$$\n\n"
            "Como esperado, o exoplaneta acelera significativamente ao aproximar-se da estrela.\n\n"
            "Alternativa correta: **A**."
        ),
        "r_q, v_q, r_p = 2.0, 15, 0.5\nRESULT = int(v_q * r_q / r_p)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 60, 'B': 30, 'C': 45, 'D': 7.5, 'E': 15}",
        "60",
        figure=QuestionFigure(
            url="/figures/oba-b8-10-kepler-areas.svg",
            alt="Órbita elíptica em torno de uma estrela com dois setores coloridos S1 e S2 de áreas iguais nos extremos P e Q.",
            caption="Setores de áreas iguais varridos em tempos iguais nos extremos P e Q.",
        ),
        figure_archetype="kepler_segunda_lei",
    )

    # 11 (C) — N4 Q03 — gravitacao-forca-peso
    add_item(
        11,
        "oba:2021:Fase Única:Nível 4:Q03",
        "astronomia",
        "astronomia-ensino-medio",
        "gravitacao-forca-peso",
        "Nível 4",
        "medio",
        "equilibrio_gravitacional",
        "Determinação do ponto de gravidade resultante nula entre um planeta e sua lua",
        "Calcular a posição do ponto de equilíbrio gravitacional estático entre dois corpos de massas 9M e M.",
        "Igualando G(9M)/x^2 = G(M)/(D-x)^2 e extraindo a raiz positiva, resulta 3/x = 1/(D-x), logo x = 3D/4.",
        "Planeta de massa 9M e lua de massa M com centros separados pela distância D.",
        "Distância x a partir do planeta onde as atrações sobre uma sonda se cancelam.",
        "Explorar ponto neutro gravitacional entre dois astros em vez de força isolada.",
        "Ponto neutro entre um planeta e sua lua",
        (
            "Um planeta de massa $9M$ e sua lua de massa $M$ mantêm seus centros separados por uma "
            "distância $D$. Sobre o segmento reto que une os centros desses dois corpos, existe um "
            "ponto neutro no qual as forças gravitacionais exercidas por ambos sobre uma pequena sonda "
            "possuem mesma intensidade e sentidos opostos. A que distância $x$ do centro do planeta "
            "encontra-se esse ponto?"
        ),
        [
            ("A", "$\\dfrac{D}{4}$"),
            ("B", "$\\dfrac{D}{2}$"),
            ("C", "$\\dfrac{3D}{4}$"),
            ("D", "$\\dfrac{9D}{10}$"),
            ("E", "$\\dfrac{2D}{3}$"),
        ],
        "C",
        "Iguale $\\dfrac{G(9M)}{x^2} = \\dfrac{GM}{(D - x)^2}$ e tire a raiz quadrada dos dois lados com $0 < x < D$.",
        (
            "No ponto neutro situado à distância $x$ do planeta (e $D - x$ da lua), as forças têm "
            "módulos iguais:\n"
            "$$\\frac{G(9M)m}{x^2} = \\frac{GMm}{(D - x)^2} \\implies \\frac{9}{x^2} = \\frac{1}{(D - x)^2}.$$\n\n"
            "Como $x > 0$ e $D - x > 0$, extraindo a raiz quadrada obtemos:\n"
            "$$\\frac{3}{x} = \\frac{1}{D - x} \\implies 3(D - x) = x \\implies 3D = 4x \\implies x = \\frac{3D}{4}.$$\n\n"
            "Alternativa correta: **C**."
        ),
        "from fractions import Fraction\n# 3*(1 - x) = x => 4x = 3 => x = 3/4\nRESULT = str(Fraction(3, 4))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': '1/4', 'B': '1/2', 'C': '3/4', 'D': '9/10', 'E': '2/3'}",
        "3/4",
    )

    # 12 (D) — N4 Q04 — brilho-fluxo-magnitude-luminosidade
    add_item(
        12,
        "oba:2021:Fase Única:Nível 4:Q04",
        "astronomia",
        "astronomia-ensino-medio",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 4",
        "dificil",
        "termodinamica_estelar",
        "Comparação da potência radiada entre uma anã e uma gigante de mesma temperatura superficial",
        "Relacionar a luminosidade estelar à área superficial quando duas estrelas compartilham a mesma temperatura.",
        "À mesma temperatura efetiva, a potência radiada é proporcional à área da fotosfera, logo a R^2.",
        "Duas estrelas com mesma cor/temperatura superficial, sendo o raio da gigante 5 vezes maior que o da menor.",
        "Quantas vezes a estrela gigante emite mais potência luminosa total.",
        "Focar na escala geométrica L ∝ R^2 com temperatura fixa.",
        "Tamanho estelar e potência total irradiada",
        (
            "A análise espectral revela que duas estrelas esféricas possuem exatamente a mesma temperatura "
            "superficial, mas diferem muito em tamanho: o raio da gigante é $5$ vezes maior que o raio "
            "da estrela menor ($R_{\\text{gig}} = 5R_{\\text{men}}$). Como a potência luminosa total "
            "irradiada a temperatura fixa é diretamente proporcional à área da superfície esférica, "
            "quantas vezes a gigante é mais luminosa do que a menor?"
        ),
        [
            ("A", "$5$ vezes"),
            ("B", "$10$ vezes"),
            ("C", "$15$ vezes"),
            ("D", "$25$ vezes"),
            ("E", "$125$ vezes"),
        ],
        "D",
        "A área de uma esfera é proporcional ao quadrado do seu raio ($A \\propto R^2$).",
        (
            "Mantida constante a temperatura superficial, cada metro quadrado das duas estrelas irradia "
            "a mesma potência. Portanto, a razão entre as luminosidades iguala-se à razão entre suas "
            "áreas superficiais:\n"
            "$$\\frac{L_{\\text{gig}}}{L_{\\text{men}}} = \\left(\\frac{R_{\\text{gig}}}{R_{\\text{men}}}\\right)^2 = 5^2 = 25.$$\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 5 ** 2\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 5, 'B': 10, 'C': 15, 'D': 25, 'E': 125}",
        "25",
    )

    # 13 (E) — N4 Q05 — unidades-de-distancia
    add_item(
        13,
        "oba:2021:Fase Única:Nível 4:Q05",
        "astronomia",
        "astronomia-ensino-medio",
        "unidades-de-distancia",
        "Nível 4",
        "facil",
        "escala_cosmica",
        "Comparação de escalas entre o raio da órbita de Netuno e a estrela vizinha Proxima Centauri",
        "Comparar distâncias planetárias e interestelares expressas na mesma unidade astronômica.",
        "Razão adimensional de escalas em UA evidenciando o imenso vazio interestelar.",
        "Órbita média de Netuno a 30 UA e Proxima Centauri a cerca de 270 000 UA.",
        "Quantas vezes a distância até Proxima Centauri supera o raio orbital de Netuno.",
        "Abordar hierarquia de escalas cósmicas em UA sem repetir paralaxe.",
        "Do confim planetário à estrela vizinha",
        (
            "Para ilustrar o imenso vazio que separa o Sistema Solar das estrelas vizinhas, uma "
            "exposição astronômica compara o raio médio da órbita de Netuno ($30\\,\\text{UA}$) com "
            "a distância até *Proxima Centauri*, estimada em cerca de $270\\,000\\,\\text{UA}$. "
            "Quantas vezes a distância até *Proxima Centauri* é maior do que o raio orbital de Netuno?"
        ),
        [
            ("A", "$90$ vezes"),
            ("B", "$300$ vezes"),
            ("C", "$900$ vezes"),
            ("D", "$2\\,700$ vezes"),
            ("E", "$9\\,000$ vezes"),
        ],
        "E",
        "Como ambos os valores já estão em Unidades Astronômicas, basta dividir $270\\,000$ por $30$.",
        (
            "Calculando a razão diretamente em Unidades Astronômicas:\n"
            "$$\\frac{270\\,000\\,\\text{UA}}{30\\,\\text{UA}} = \\frac{27\\,000}{3} = 9\\,000.$$\n\n"
            "Assim, a estrela mais próxima do Sol está cerca de nove mil vezes mais distante do que Netuno.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 270000 // 30\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 90, 'B': 300, 'C': 900, 'D': 2700, 'E': 9000}",
        "9000",
    )

    # 14 (A) — N4 Q06 — lei-de-hubble
    add_item(
        14,
        "oba:2021:Fase Única:Nível 4:Q06",
        "astronomia",
        "astronomia-ensino-medio",
        "lei-de-hubble",
        "Nível 4",
        "dificil",
        "cosmologia_observacional",
        "Determinação empírica da taxa de expansão cósmica por duas galáxias calibradas",
        "Obter o parâmetro de Hubble a partir de um par de medições observacionais de velocidade e distância.",
        "Coeficiente angular H_0 = Δv / Δd na relação linear da expansão do espaço.",
        "Galáxia G1 a 50 Mpc com v1 = 3 400 km/s e galáxia G2 a 150 Mpc com v2 = 10 200 km/s.",
        "Valor de H_0 obtido diretamente pelo ajuste linear dessas duas medições.",
        "Inverter o problema clássico: em vez de dar H_0 e pedir d, pedir H_0 a partir do coeficiente angular.",
        "Calibrando a taxa de expansão cósmica",
        (
            "Em um levantamento extragaláctico utilizando supernovas do tipo Ia como velas-padrão, "
            "observadores obtiveram os seguintes pares de distância $d$ e velocidade de recessão $v$: "
            "a galáxia $\\text{G}_1$ está a $50\\,\\text{Mpc}$ e afasta-se a $3\\,400\\,\\text{km/s}$; "
            "a galáxia $\\text{G}_2$ está a $150\\,\\text{Mpc}$ e afasta-se a $10\\,200\\,\\text{km/s}$. "
            "Qual valor da taxa de expansão $H_0$ corresponde ao coeficiente angular dessa reta?"
        ),
        [
            ("A", "$68\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}$"),
            ("B", "$50\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}$"),
            ("C", "$75\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}$"),
            ("D", "$102\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}$"),
            ("E", "$34\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}$"),
        ],
        "A",
        "Calcule a razão $\\Delta v / \\Delta d = (v_2 - v_1)/(d_2 - d_1)$ usando os dados das duas galáxias.",
        (
            "O coeficiente angular da reta $v = H_0 \\cdot d$ vale:\n"
            "$$H_0 = \\frac{v_2 - v_1}{d_2 - d_1} = \\frac{10\\,200 - 3\\,400}{150 - 50} = \\frac{6\\,800}{100} = 68\\,\\text{km}\\cdot\\text{s}^{-1}\\cdot\\text{Mpc}^{-1}.$$\n\n"
            "Note que cada ponto individual confirma a mesma razão: $3\\,400 / 50 = 68$ e $10\\,200 / 150 = 68$.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = (10200 - 3400) // (150 - 50)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 68, 'B': 50, 'C': 75, 'D': 102, 'E': 34}",
        "68",
    )

    # 15 (B) — N4 Q07 — ondas-espectro-eletromagnetico-doppler (SVG)
    add_item(
        15,
        "oba:2021:Fase Única:Nível 4:Q07",
        "astronomia",
        "astronomia-ensino-medio",
        "ondas-espectro-eletromagnetico-doppler",
        "Nível 4",
        "dificil",
        "espectroscopia_astronomica",
        "Leitura direta do parâmetro adimensional z e do sentido do movimento em espectro óptico",
        "Interpretar o deslocamento de uma linha espectral quanto ao sentido do movimento e valor de z.",
        "Aumento do comprimento de onda (λ_obs > λ_0) indica afastamento com z = (λ_obs - λ_0)/λ_0.",
        "Diagrama espectral com linha de referência em 600 nm deslocada para 618 nm.",
        "Classificação do movimento (aproximação ou afastamento) e valor percentual do desvio z.",
        "Focar na leitura do parâmetro z e no diagnóstico físico de aproximação vs afastamento.",
        "Diagnóstico espectral por efeito Doppler",
        (
            "O gráfico compara a posição de uma linha espectral medida em repouso ($600\\,\\text{nm}$) "
            "com seu registro na luz coletada de uma galáxia ($618\\,\\text{nm}$). Sabendo que o "
            "desvio espectral relativo é definido por $z = \\dfrac{\\lambda_{\\text{obs}} - \\lambda_0}{\\lambda_0}$, "
            "o que esse resultado indica sobre o movimento dessa galáxia em relação a nós?"
        ),
        [
            ("A", "Ela se aproxima de nós com desvio relativo de $3{,}0\\%$ para o azul"),
            ("B", "Ela se afasta de nós com desvio relativo de $3{,}0\\%$ para o vermelho"),
            ("C", "Ela se afasta de nós com desvio relativo de $18{,}0\\%$ para o vermelho"),
            ("D", "Ela permanece em repouso relativo, pois a luz perdeu energia no vácuo"),
            ("E", "Ela se aproxima de nós com desvio relativo de $6{,}0\\%$ para o azul"),
        ],
        "B",
        "Verifique se o comprimento de onda aumentou ou diminuiu e calcule $(618 - 600) / 600$ em porcentagem.",
        (
            "Como $\\lambda_{\\text{obs}} = 618\\,\\text{nm} > \\lambda_0 = 600\\,\\text{nm}$, a linha "
            "deslocou-se para comprimentos de onda maiores (vermelho), o que caracteriza **afastamento**.\n\n"
            "O desvio relativo vale:\n"
            "$$z = \\frac{618 - 600}{600} = \\frac{18}{600} = 0{,}03 = 3{,}0\\%.$$\n\n"
            "Alternativa correta: **B**."
        ),
        "z_pct = round(100 * (618 - 600) / 600, 1)\nRESULT = f'afastamento_{z_pct}%'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'aprox_3.0%', 'B': 'afastamento_3.0%', 'C': 'afastamento_18.0%', 'D': 'repouso', 'E': 'aprox_6.0%'}",
        "afastamento_3.0%",
        figure=QuestionFigure(
            url="/figures/oba-b8-15-espectro-doppler.svg",
            alt="Duas faixas espectrais mostrando uma linha em 600 nm no repouso e deslocada para 618 nm em direção ao vermelho no espectro da galáxia.",
            caption="Comparação entre espectro de repouso (600 nm) e espectro observado da galáxia (618 nm).",
        ),
        figure_archetype="espectro_doppler",
    )

    # 16 (D) — N4 Q08 — calor-magnetismo-manchas-solares
    add_item(
        16,
        "oba:2021:Fase Única:Nível 4:Q08",
        "astronomia",
        "astronomia-ensino-medio",
        "calor-magnetismo-manchas-solares",
        "Nível 4",
        "medio",
        "fisica_solar",
        "Interpretação termomagnética do contraste óptico das manchas solares",
        "Explicar por que manchas solares parecem escuras na fotosfera utilizando convecção e magnetismo.",
        "Campos magnéticos intensos inibem o transporte convectivo de plasma quente, reduzindo a temperatura local.",
        "Temperatura da fotosfera (~5 800 K) comparada à temperatura típica de uma umbra (~4 000 K).",
        "Explicação física correta para a aparência escura das manchas em filtros solares.",
        "Reforçar que a mancha continua muito quente e brilha apenas por contraste térmico.",
        "Contraste térmico nas manchas da fotosfera",
        (
            "Imagens seguras da fotosfera solar obtidas com filtros apropriados exibem regiões escuras "
            "denominadas manchas solares, que apresentam temperaturas em torno de $4\\,000\\,\\text{K}$, "
            "enquanto a fotosfera vizinha atinge cerca de $5\\,800\\,\\text{K}$. Qual fenômeno físico "
            "explica tanto o resfriamento relativo quanto o aspecto escuro dessas regiões?"
        ),
        [
            ("A", "Sombras projetadas por cometas estacionários entre o Sol e Mercúrio"),
            ("B", "Aberturas sólidas na crosta solar que não emitem qualquer radiação"),
            ("C", "Acúmulo de gelo interestelar capturado pela gravidade da coroa"),
            ("D", "Campos magnéticos intensos que reduzem a convecção de plasma quente, gerando contraste"),
            ("E", "Extinção total das reações nucleares no núcleo diretamente abaixo da mancha"),
        ],
        "D",
        "As manchas não são frias nem opacas: elas apenas emitem menos luz por área do que o plasma vizinho mais quente.",
        (
            "Nas manchas solares, linhas de campo magnético extremamente intensas dificultam a subida "
            "de células convectivas de plasma quente provenientes do interior solar.\n\n"
            "Com temperatura menor ($\\approx 4\\,000\\,\\text{K}$ contra $5\\,800\\,\\text{K}$), a região "
            "emite menos radiação por unidade de área (pela Lei de Stefan-Boltzmann, $F \\propto T^4$) "
            "e parece escura por contraste óptico.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'campo_magnetico_inibe_conveccao'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'cometas', 'B': 'crosta', 'C': 'gelo', 'D': 'campo_magnetico_inibe_conveccao', 'E': 'nucleo'}",
        "campo_magnetico_inibe_conveccao",
    )

    # 17 (E) — N4 Q09 — evolucao-estelar-estagios-finais
    add_item(
        17,
        "oba:2021:Fase Única:Nível 4:Q09",
        "astronomia",
        "astronomia-ensino-medio",
        "evolucao-estelar-estagios-finais",
        "Nível 4",
        "dificil",
        "evolucao_estelar",
        "Classificação do remanescente estelar de uma estrela de massa solar",
        "Associar a massa inicial da estrela ao seu estágio evolutivo final.",
        "Estrelas de baixa massa (< 8 M_sol) formam gigante vermelha, nebulosa planetária e anã branca.",
        "Estrela na sequência principal com massa igual a 1,2 massa solar.",
        "Remanescente compacto esperado após a ejeção das camadas externas.",
        "Descartar supernova/buraco negro para massa de 1,2 M_sol, exigindo distinção pelo limite de massa.",
        "Destino final de uma estrela de 1,2 massa solar",
        (
            "Astrônomos modelam a evolução futura de uma estrela isolada da sequência principal cuja "
            "massa inicial equivale a $1{,}2$ massa solar. Após esgotar o hidrogênio no núcleo, expandir-se "
            "em gigante vermelha e ejetar suavemente suas camadas externas formando uma nebulosa planetária, "
            "qual objeto compacto restará em seu centro?"
        ),
        [
            ("A", "Um buraco negro estelar resultante de explosão de supernova"),
            ("B", "Uma estrela de nêutrons magnetizada em rotação ultrarrápida"),
            ("C", "Um planeta gigante gasoso composto somente de hidrogênio"),
            ("D", "Uma protoestrela jovem prestes a reiniciar a fusão de ferro"),
            ("E", "Uma anã branca densa composta sobretudo por carbono e oxigênio"),
        ],
        "E",
        "Apenas estrelas com massa inicial superior a cerca de $8$ massas solares terminam em supernova de colapso de núcleo.",
        (
            "Estrelas de massa baixa ou intermediária (como $1{,}2\\,M_\\odot$) não atingem temperaturas "
            "nucleares suficientes para fundir carbono e oxigênio em elementos mais pesados.\n\n"
            "Após a fase de gigante vermelha e a expulsão do envelope gasoso (nebulosa planetária), "
            "o núcleo remanescente estabiliza-se pela pressão de degenerescência eletrônica como uma "
            "**anã branca** de carbono e oxigênio.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'ana_branca_carbono_oxigenio'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'buraco_negro', 'B': 'neutrons', 'C': 'planeta', 'D': 'protoestrela', 'E': 'ana_branca_carbono_oxigenio'}",
        "ana_branca_carbono_oxigenio",
    )

    # 18 (A) — N4 Q10 — origem-sistema-solar-universo
    add_item(
        18,
        "oba:2021:Fase Única:Nível 4:Q10",
        "astronomia",
        "astronomia-ensino-medio",
        "origem-sistema-solar-universo",
        "Nível 4",
        "medio",
        "nucleossintese_primordial",
        "Abundância química primordial de hidrogênio e hélio nos primeiros minutos cósmicos",
        "Explicar a origem dos elementos químicos leves na nucleossíntese primordial do Big Bang.",
        "Nos primeiros minutos, prótons e nêutrons fundiram-se formando cerca de 75% H e 25% He em massa.",
        "Composição observada em nuvens de gás primordial praticamente intocadas por estrelas.",
        "Par de elementos químicos formados majoritariamente nos primeiros minutos após o Big Bang.",
        "Abordar nucleossíntese primordial como pilar do modelo cosmológico padrão.",
        "Elementos forjados nos primeiros minutos cósmicos",
        (
            "Medições espectroscópicas de nuvens gasosas antigas e de estrelas muito pobres em metais "
            "mostram que a matéria bariônica primordial do universo é composta por cerca de $75\\%$ "
            "de um elemento leve e quase $25\\%$ de outro, em massa, com apenas traços de lítio. "
            "Quais são esses dois elementos forjados durante a nucleossíntese primordial?"
        ),
        [
            ("A", "Hidrogênio e hélio"),
            ("B", "Carbono e oxigênio"),
            ("C", "Ferro e níquel"),
            ("D", "Silício e magnésio"),
            ("E", "Nitrogênio e neônio"),
        ],
        "A",
        "Os elementos pesados (como carbono, oxigênio e ferro) só surgiram muito depois, no interior das estrelas e em supernovas.",
        (
            "Nos primeiros três minutos após o Big Bang, a temperatura caiu rápido demais para permitir "
            "a fusão estável de núcleos mais pesados além do hélio e traços de lítio.\n\n"
            "O resultado previsto pela teoria — e confirmado pelas observações — é um gás primordial "
            "formado por aproximadamente $75\\%$ de **hidrogênio** e $25\\%$ de **hélio** em massa.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'hidrogenio_e_helio'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'hidrogenio_e_helio', 'B': 'c_o', 'C': 'fe_ni', 'D': 'si_mg', 'E': 'n_ne'}",
        "hidrogenio_e_helio",
    )

    # 19 (B) — N4 Q11 — corrida-espacial-guerra-fria
    add_item(
        19,
        "oba:2021:Fase Única:Nível 4:Q11",
        "astronautica",
        "astronautica-ensino-medio",
        "corrida-espacial-guerra-fria",
        "Nível 4",
        "facil",
        "historia_astronautica",
        "Papel técnico do Programa Gemini como etapa intermediária rumo à Lua",
        "Identificar as técnicas orbitais dominadas durante o Programa Gemini na década de 1960.",
        "Manobras de encontro (rendezvous), acoplamento espacial e voos de longa duração eram pré-requisitos lunares.",
        "Programa intermediário com cápsulas para dois tripulantes executado entre 1965 e 1966.",
        "Conjunto de capacidades operacionais validadas por esse programa antes da ida à Lua.",
        "Focar na engenharia de transição do Programa Gemini sem usar lista cronológica padrão.",
        "Programa Gemini: ensaio geral para a Lua",
        (
            "Entre os voos pioneiros individuais do projeto *Mercury* e as expedições lunares do "
            "projeto *Apollo*, a NASA conduziu entre 1965 e 1966 o programa *Gemini*, com cápsulas "
            "para dois astronautas. Qual conjunto de habilidades críticas foi dominado nessas missões "
            "para viabilizar a futura viagem à Lua?"
        ),
        [
            ("A", "Construção de estações permanentes em Marte e mineração de asteroides"),
            ("B", "Encontro e acoplamento entre naves em órbita, caminhadas espaciais e voos de longa duração"),
            ("C", "Desenvolvimento de motores nucleares de fusão e velas solares interestelares"),
            ("D", "Pouso automático de sondas robóticas em Titã e coleta de amostras em cometas"),
            ("E", "Instalação de radiotelescópios automáticos na face oculta da Lua"),
        ],
        "B",
        "Para pousar na Lua e retornar com módulos separados, as tripulações precisavam antes provar que sabiam manobrar e acoplar duas naves em órbita.",
        (
            "O perfil de missão lunar (*Lunar Orbit Rendezvous*) exigia que o módulo lunar se separasse, "
            "pousasse, decolasse e voltasse a acoplar-se ao módulo de comando em órbita.\n\n"
            "O programa *Gemini* validou exatamente essas operações: manobras de encontro (*rendezvous*), "
            "acoplamento físico em órbita, atividades extraveiculares e permanência de até duas semanas.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'rendezvous_acoplamento_eva'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'marte', 'B': 'rendezvous_acoplamento_eva', 'C': 'fusao', 'D': 'tita', 'E': 'l2'}",
        "rendezvous_acoplamento_eva",
    )

    # 20 (C) — N4 Q12 — comunicacao-de-astronautas
    add_item(
        20,
        "oba:2021:Fase Única:Nível 4:Q12",
        "astronautica",
        "astronautica-ensino-medio",
        "comunicacao-de-astronautas",
        "Nível 4",
        "medio",
        "telecomunicacoes_espaciais",
        "Diálogo de rádio entre centro de controle e base lunar",
        "Calcular o tempo mínimo de ida e volta (latência bidirecional) em comunicações Terra–Lua.",
        "Propagação eletromagnética no vácuo: Δt_ida_volta = 2 d / c.",
        "Distância Terra–Lua d = 384 000 km e velocidade c = 300 000 km/s.",
        "Intervalo mínimo entre o fim de uma pergunta enviada e o início da resposta recebida.",
        "Usar latência de ida e volta para destacar o atraso perceptível nas transmissões lunares.",
        "Latência de rádio em uma base lunar",
        (
            "Um engenheiro em solo envia uma pergunta por rádio para uma astronauta trabalhando em uma "
            "base lunar situada a $384\\,000\\,\\text{km}$ de distância. Supondo resposta instantânea "
            "assim que a mensagem chega à Lua e adotando $c = 300\\,000\\,\\text{km/s}$ para as ondas de "
            "rádio no vácuo, qual é o tempo mínimo total entre o envio da pergunta e o recebimento da "
            "resposta de volta na Terra?"
        ),
        [
            ("A", "$0{,}64\\,\\text{s}$"),
            ("B", "$1{,}28\\,\\text{s}$"),
            ("C", "$2{,}56\\,\\text{s}$"),
            ("D", "$3{,}84\\,\\text{s}$"),
            ("E", "$5{,}12\\,\\text{s}$"),
        ],
        "C",
        "Não esqueça de considerar o percurso de ida até a Lua e o percurso de retorno à Terra.",
        (
            "A distância total percorrida pelo sinal na ida e na volta é:\n"
            "$$D = 2 \\times 384\\,000 = 768\\,000\\,\\text{km}.$$\n\n"
            "Dividindo pela velocidade de propagação das ondas de rádio:\n"
            "$$\\Delta t = \\frac{768\\,000}{300\\,000} = 2{,}56\\,\\text{s}.$$\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = round(2 * 384000 / 300000, 2)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 0.64, 'B': 1.28, 'C': 2.56, 'D': 3.84, 'E': 5.12}",
        "2.56",
    )

    # 21 (E) — N4 Q13 — velocidades-espaciais-escape
    add_item(
        21,
        "oba:2021:Fase Única:Nível 4:Q13",
        "astronautica",
        "astronautica-ensino-medio",
        "velocidades-espaciais-escape",
        "Nível 4",
        "dificil",
        "astrodinamica_escape",
        "Escalonamento da velocidade de escape entre dois mundos de massas e raios diferentes",
        "Aplicar a relação v_e = √(2GM/R) para comparar velocidades de escape de dois planetas.",
        "Proporcionalidade v_e ∝ √(M/R) obtida pela conservação de energia mecânica.",
        "Exoplaneta com massa 9 vezes maior e raio igual ao da Terra (v_eT ≈ 11,2 km/s).",
        "Velocidade de escape superficial no exoplaneta considerado.",
        "Usar razão de massas sob raiz quadrada em vez de v_e = √2 v_c.",
        "Escape gravitacional em uma super-Terra",
        (
            "Astrônomos investigam uma super-Terra hipotética cuja massa supera em $9$ vezes o valor "
            "terrestre, mas cujo raio coincide com o da Terra. Sabendo que a velocidade de escape "
            "na superfície obedece à relação $v_e = \\sqrt{\\dfrac{2GM}{R}}$ e que na Terra ela vale "
            "$11{,}2\\,\\text{km/s}$, qual seria a velocidade de escape na superfície dessa super-Terra?"
        ),
        [
            ("A", "$100{,}8\\,\\text{km/s}$"),
            ("B", "$22{,}4\\,\\text{km/s}$"),
            ("C", "$44{,}8\\,\\text{km/s}$"),
            ("D", "$16{,}8\\,\\text{km/s}$"),
            ("E", "$33{,}6\\,\\text{km/s}$"),
        ],
        "E",
        "Como o raio não muda, a velocidade de escape escala apenas com a raiz quadrada do fator de massa.",
        (
            "Pela fórmula $v_e = \\sqrt{\\dfrac{2GM}{R}}$, mantendo $R$ constante e fazendo $M' = 9M$, temos:\n"
            "$$v_e' = \\sqrt{9}\\,v_e = 3 \\times 11{,}2 = 33{,}6\\,\\text{km/s}.$$\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = round(3 * 11.2, 1)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 100.8, 'B': 22.4, 'C': 44.8, 'D': 16.8, 'E': 33.6}",
        "33.6",
    )

    # 22 (A) — N4 Q14 — tipos-de-orbita-controle-orbital (SVG)
    add_item(
        22,
        "oba:2021:Fase Única:Nível 4:Q14",
        "astronautica",
        "astronautica-ensino-medio",
        "tipos-de-orbita-controle-orbital",
        "Nível 4",
        "medio",
        "manobras_orbitais",
        "Interpretação dinâmica da segunda queima tangencial no apogeu de uma elipse de transferência",
        "Identificar o efeito da queima Δv2 executada no apogeu para atingir a órbita circular final.",
        "Sem o impulso no apogeu, a nave permanece na elipse; a queima prógrada eleva o perigeu até r2.",
        "Diagrama com duas órbitas concêntricas r1 e r2 conectadas por semielipse tangente.",
        "Finalidade física do acionamento dos motores no ponto marcado como Queima 2.",
        "Evitar fraseado genérico de Hohmann focando no comportamento orbital no apogeu.",
        "Papel da queima no apogeu da transferência",
        (
            "O esquema mostra a trajetória elíptica amarela empregada para deslocar uma espaçonave da "
            "órbita circular interna (raio $r_1$) até a órbita externa (raio $r_2$). Após a ignição inicial "
            "$\\Delta v_1$, a nave desliza em queda livre até atingir o ponto diametralmente oposto, "
            "onde executa a Queima 2 ($\\Delta v_2$) no mesmo sentido do movimento. Por que esse segundo "
            "impulso é indispensável?"
        ),
        [
            ("A", "Para elevar o perigeu até o raio $r_2$ e tornar circular a trajetória externa"),
            ("B", "Para anular a velocidade tangencial e induzir queda vertical sobre o planeta"),
            ("C", "Para inverter imediatamente a direção de translação em sentido retrógrado"),
            ("D", "Para reduzir o semieixo maior e devolver a espaçonave ao raio inicial $r_1$"),
            ("E", "Para desligar a atração gravitacional durante o cruzamento do plano equatorial"),
        ],
        "A",
        "No apogeu da elipse, a espaçonave move-se mais devagar do que o exigido por um círculo de raio $r_2$.",
        (
            "Quando a espaçonave alcança o apogeu da elipse de transferência, sua velocidade é inferior "
            "à velocidade circular correspondente ao raio $r_2$.\n\n"
            "Sem novo impulso, ela continuaria na elipse e retornaria ao raio $r_1$. A Queima 2 ($\\Delta v_2$) "
            "fornece o incremento de velocidade necessário para circularizar a órbita em $r_2$.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'elevar_perigeu_circularizar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'elevar_perigeu_circularizar', 'B': 'queda_vertical', 'C': 'retrogrado', 'D': 'voltar_r1', 'E': 'desligar_gravidade'}",
        "elevar_perigeu_circularizar",
        figure=QuestionFigure(
            url="/figures/oba-b8-22-orbita-hohmann.svg",
            alt="Diagrama orbital com órbita interna circular, órbita externa circular e elipse de transferência ligando a Queima 1 à Queima 2.",
            caption="Transferência elíptica entre duas órbitas circulares coplanares.",
        ),
        figure_archetype="transferencia_hohmann",
    )

    # 23 (B) — N4 Q15 — reentrada-atmosferica
    add_item(
        23,
        "oba:2021:Fase Única:Nível 4:Q15",
        "astronautica",
        "astronautica-ensino-medio",
        "reentrada-atmosferica",
        "Nível 4",
        "medio",
        "aerotermodinamica_reentrada",
        "Interrupção temporária de rádio durante a fase de plasma na descida atmosférica",
        "Explicar o fenômeno do blackout de comunicações durante a reentrada hipersônica.",
        "Compressão hipersônica ioniza o ar formando plasma condutor que bloqueia ondas de rádio.",
        "Silêncio temporário de telemetria de alguns minutos quando uma nave mergulha nas camadas altas.",
        "Causa física direta dessa perda momentânea de sinal.",
        "Abordar o blackout de plasma em vez da geometria do escudo rombudo.",
        "Silêncio de rádio na descida hipersônica",
        (
            "Ao atravessar a alta atmosfera em regime hipersônico durante o regresso de órbita, módulos "
            "tripulados perdem temporariamente o enlace de voz e telemetria com as estações em solo — "
            "episódio chamado de *blackout* de rádio. Qual fenômeno físico provoca esse bloqueio?"
        ),
        [
            ("A", "O desligamento obrigatório das baterias para evitar curtos-circuitos no oceano"),
            ("B", "A formação de um envoltório de plasma ionizado que bloqueia a passagem das ondas de rádio"),
            ("C", "A curvatura da Terra que impede qualquer sinal acima de $80\\,\\text{km}$ de altitude"),
            ("D", "O congelamento das antenas externas devido às baixas temperaturas da mesosfera"),
            ("E", "A velocidade supersônica que ultrapassa a velocidade de propagação da luz no ar"),
        ],
        "B",
        "O ar comprimido diante da nave aquece-se a milhares de graus e seus átomos perdem elétrons, tornando-se eletricamente condutor.",
        (
            "Em velocidades hipersônicas, a compressão abrupta do ar aquece os gases ao redor do casco "
            "a temperaturas extremas, ionizando moléculas e formando uma bainha de **plasma**.\n\n"
            "Os elétrons livres desse plasma refletem e absorvem as frequências usuais de rádio, "
            "interrompendo temporariamente a comunicação até que o veículo desacelere e o plasma se dissipe.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'bainha_plasma_ionizado'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'baterias', 'B': 'bainha_plasma_ionizado', 'C': 'curvatura', 'D': 'congelamento', 'E': 'velocidade_luz'}",
        "bainha_plasma_ionizado",
    )

    # 24 (C) — N4 Q16 — proporcao-combustivel-propelente
    add_item(
        24,
        "oba:2021:Fase Única:Nível 4:Q16",
        "astronautica",
        "astronautica-ensino-medio",
        "proporcao-combustivel-propelente",
        "Nível 4",
        "dificil",
        "propulsao_quimica",
        "Divisão de massa entre oxidante líquido e querosene segundo a razão de mistura do motor",
        "Calcular a massa individual de combustível a partir da massa total de propelente e da razão O/F.",
        "Se m_ox / m_comb = 2,5 e m_ox + m_comb = 70 t, então 3,5 m_comb = 70 t -> m_comb = 20 t.",
        "Motor líquido operando com razão de mistura 2,5:1 (oxidante para combustível) e 70 t totais.",
        "Massa de querosene (combustível) carregada nos tanques.",
        "Explorar a razão oxidante/combustível (O/F) em vez de porcentagem de massa seca.",
        "Razão de mistura entre oxidante e combustível",
        (
            "Um estágio de foguete utiliza oxigênio líquido como oxidante e querosene espacial como "
            "combustível na razão de mistura em massa de $2{,}5 : 1$ (ou seja, $2{,}5\\,\\text{kg}$ de "
            "oxidante para cada $1\\,\\text{kg}$ de combustível). Se os tanques carregam exatamente "
            "$70\\,\\text{toneladas}$ de propelente no total (soma de oxidante e combustível), qual é "
            "a massa de querosene embarcada?"
        ),
        [
            ("A", "$14\\,\\text{toneladas}$"),
            ("B", "$28\\,\\text{toneladas}$"),
            ("C", "$20\\,\\text{toneladas}$"),
            ("D", "$50\\,\\text{toneladas}$"),
            ("E", "$35\\,\\text{toneladas}$"),
        ],
        "C",
        "Se $m_c$ é a massa de combustível, a massa de oxidante vale $2{,}5\\,m_c$ e a soma dos dois totaliza $70\\,\\text{t}$.",
        (
            "Representando por $m_c$ a massa de querosene, a massa de oxigênio líquido é $2{,}5\\,m_c$. "
            "Logo:\n"
            "$$m_c + 2{,}5\\,m_c = 70 \\implies 3{,}5\\,m_c = 70 \\implies m_c = \\frac{70}{3{,}5} = 20\\,\\text{toneladas}.$$\n\n"
            "Os outros $50\\,\\text{toneladas}$ correspondem ao oxigênio líquido.\n\n"
            "Alternativa correta: **C**."
        ),
        "m_total = 70\nratio = 2.5\nRESULT = int(round(m_total / (1 + ratio)))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 14, 'B': 28, 'C': 20, 'D': 50, 'E': 35}",
        "20",
    )

    # 25 (D) — N4 Q17 — satelites-iss-telescopios-espaciais
    add_item(
        25,
        "oba:2021:Fase Única:Nível 4:Q17",
        "astronautica",
        "astronautica-ensino-medio",
        "satelites-iss-telescopios-espaciais",
        "Nível 4",
        "facil",
        "observatorios_espaciais",
        "Vantagem observacional de telescópios infravermelhos posicionados no ponto L2",
        "Explicar por que telescópios espaciais superam limitações atmosféricas na astronomia infravermelha.",
        "Vapor d'água e CO2 atmosféricos absorvem infravermelho e a turbulência borra imagens ópticas.",
        "Telescópio espacial infravermelho operando fora da atmosfera terrestre.",
        "Principal vantagem científica de posicioná-lo no espaço em vez de no topo de uma montanha.",
        "Destacar a absorção atmosférica no infravermelho e o ruído térmico.",
        "Observatórios infravermelhos fora da atmosfera",
        (
            "Telescópios espaciais projetados para observar no infravermelho, como o *James Webb*, "
            "exigem investimentos e engenharia muito mais complexos do que grandes observatórios "
            "terrestres. Qual é a principal justificativa científica para instalar esse tipo de "
            "instrumento fora da atmosfera terrestre?"
        ),
        [
            ("A", "Aproximar significativamente o telescópio das galáxias a bilhões de anos-luz"),
            ("B", "Aproveitar o campo magnético terrestre para ampliar o diâmetro do espelho"),
            ("C", "Evitar a ação da gravidade solar sobre o trajeto dos fótons infravermelhos"),
            ("D", "Eliminar a absorção atmosférica de infravermelho e o borramento por turbulência"),
            ("E", "Captar ondas sonoras emitidas por nuvens moleculares interestelares"),
        ],
        "D",
        "A atmosfera bloqueia grande parte do espectro infravermelho (pelo vapor d'água e $\\text{CO}_2$) e introduz turbulência óptica.",
        (
            "Moléculas atmosféricas — sobretudo vapor d'água e dióxido de carbono — absorvem "
            "intensamente grande parte da radiação infravermelha vinda do espaço, além de a própria "
            "atmosfera emitir brilho térmico nessa faixa.\n\n"
            "No espaço, o observatório fica livre dessa absorção e da turbulência atmosférica, "
            "obtendo imagens nítidas e sensibilidade muito superior.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'sem_absorcao_iv_turbulencia'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'aproximar', 'B': 'magnetico', 'C': 'gravidade_solar', 'D': 'sem_absorcao_iv_turbulencia', 'E': 'som'}",
        "sem_absorcao_iv_turbulencia",
    )

    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_PATH.parent.mkdir(parents=True, exist_ok=True)
    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_PATH.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    counts = {k: sum(1 for c in candidates if c.question.correctOption == k) for k in "ABCDE"}
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas | Gabaritos: {counts}")


if __name__ == "__main__":
    build_batch()
