"""Construtor do lote oba_b10 (25 questões autorais OBA 2018–2019 Nível 3 e Nível 4)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "oba_b10"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["oba_espacial"]

    # 1. Órbita polar heliossíncrona (oba-b10-01-orbita-polar-heliossincrona.svg)
    svg1 = EditorialSvg(520, 270, "Satélite em órbita polar quase perpendicular ao equador iluminado sempre sob o mesmo ângulo solar", bg=th["space_top"])
    # Raios solares à esquerda
    for ry in (80, 135, 190):
        svg1.line(26, ry, 130, ry, stroke=th["sun_mid"], stroke_width=2.2)
        svg1.polygon([(130, ry), (120, ry - 5), (120, ry + 5)], fill=th["sun_mid"], stroke="none")
    svg1.text(78, 56, "Luz solar", fill=th["sun_core"], size=13, weight=700)
    # Terra no centro-direita
    ex, ey = 290, 138
    svg1.circle(ex, ey, 58, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    svg1.line(ex - 68, ey, ex + 68, ey, stroke=th["muted_light"], stroke_width=1.4, dash="4,3")
    svg1.text(ex + 76, ey + 4, "Equador", fill=th["muted_light"], size=11, weight=700, anchor="start")
    svg1.text(ex, ey - 66, "Polo N", fill=th["ink_light"], size=11, weight=700)
    svg1.text(ex, ey + 78, "Polo S", fill=th["ink_light"], size=11, weight=700)
    # Órbita polar inclinada (~98°)
    svg1.ellipse(ex, ey, 30, 98, fill="none", stroke="#38bdf8", stroke_width=2.4)
    svg1.circle(ex + 22, ey - 66, 6, fill=th["sun_core"], stroke=th["ink_light"], stroke_width=1.5)
    svg1.text(ex + 44, ey - 74, "Satélite (SSO)", fill=th["sun_core"], size=12, weight=700, anchor="start")
    svg1.text(260, 22, "Órbita polar heliossíncrona (mesma iluminação local)", fill=th["ink_light"], size=13, weight=700)
    (FIGURES_DIR / "oba-b10-01-orbita-polar-heliossincrona.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Periélio em janeiro e inclinação axial (oba-b10-08-estacoes-perihelio.svg)
    svg2 = EditorialSvg(520, 260, "Posição da Terra no periélio em janeiro com o Polo Sul inclinado em direção ao Sol", bg=th["space_top"])
    # Sol à direita
    svg2.circle(390, 135, 34, fill=th["sun_core"], stroke=th["sun_mid"], stroke_width=2.5)
    svg2.text(390, 190, "Sol", fill=th["sun_core"], size=13, weight=700)
    # Terra à esquerda (Periélio - início de janeiro)
    tx, ty = 155, 135
    svg2.circle(tx, ty, 38, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    # Eixo inclinado 23,5° apontando Polo Sul para o Sol (topo à esquerda, base à direita)
    svg2.line(tx - 24, ty - 54, tx + 24, ty + 54, stroke=th["ink_light"], stroke_width=2.2)
    svg2.text(tx - 34, ty - 60, "N (Inverno)", fill="#7dd3fc", size=12, weight=700)
    svg2.text(tx + 34, ty + 68, "S (Verão)", fill=th["sun_core"], size=12, weight=700)
    # Seta de distância mínima
    svg2.line(tx + 48, ty, 346, ty, stroke=th["orbit"], stroke_width=1.8, dash="5,4")
    svg2.text(275, ty - 10, "Periélio (~147 milhões km)", fill=th["orbit"], size=12, weight=700)
    svg2.text(260, 24, "Início de janeiro: Terra mais próxima do Sol", fill=th["ink_light"], size=13, weight=700)
    (FIGURES_DIR / "oba-b10-08-estacoes-perihelio.svg").write_text(svg2.render(), encoding="utf-8")

    # 3. Janelas de transparência atmosférica (oba-b10-23-janelas-atmosfericas.svg)
    svg3 = EditorialSvg(540, 260, "Gráfico simplificado da transparência atmosférica por faixa eletromagnética destacando as janelas óptica e de rádio", bg=th["space_top"])
    svg3.text(270, 24, "Transparência da atmosfera terrestre por faixa espectral", fill=th["ink_light"], size=13, weight=700)
    bands = [
        ("Raios γ / X", 32, 84, 15, "#ef4444", "Bloqueado"),
        ("UV", 124, 62, 22, "#f97316", "Quase bloq."),
        ("Visível", 194, 72, 130, "#22c55e", "Janela"),
        ("Infraverm.", 274, 84, 48, "#eab308", "Parcial"),
        ("Rádio", 366, 142, 136, "#38bdf8", "Janela ampla"),
    ]
    base_y = 205
    svg3.line(24, base_y, 518, base_y, stroke=th["muted_light"], stroke_width=1.6)
    for label, bx, bw, bh, col, status in bands:
        svg3.rect(bx, base_y - bh, bw, bh, rx=4, fill=col, fill_opacity=0.75, stroke=th["ink_light"], stroke_width=1.2)
        svg3.text(bx + bw / 2, base_y + 18, label, fill=th["ink_light"], size=11, weight=700)
        svg3.text(bx + bw / 2, base_y - bh - 8, status, fill=th["muted_light"], size=10, weight=700)
    svg3.text(270, 246, "Menor comprimento de onda  ←   →  Maior comprimento de onda", fill=th["muted_light"], size=11, weight=600)
    (FIGURES_DIR / "oba-b10-23-janelas-atmosfericas.svg").write_text(svg3.render(), encoding="utf-8")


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

    # 01 (A) — 2019 N4 Q14 — tipos-de-orbita-controle-orbital (SVG)
    add_item(
        1,
        "oba:2019:Fase Única:Nível 4:Q14",
        "astronautica",
        "astronautica-ensino-medio",
        "tipos-de-orbita-controle-orbital",
        "Nível 4",
        "medio",
        "sensoriamento_remoto_sso",
        "Cobertura global da superfície terrestre por satélites em órbita polar combinada à rotação planetária",
        "Explicar como uma órbita polar permite mapear todos os continentes e oceanos da Terra.",
        "Enquanto o satélite percorre meridianos de polo a polo, a Terra gira sob o plano orbital expondo novas faixas de longitude.",
        "Esquema de satélite em órbita polar passando pelos polos norte e sul.",
        "Razão geométrica pela qual órbitas polares conseguem fotografar toda a superfície do globo.",
        "Focar na cobertura global por varredura de longitudes em vez do horário solar constante.",
        "Cobertura global em órbitas polares",
        (
            "O esquema mostra um satélite de observação terrestre percorrendo uma órbita quase polar "
            "(passando sobre as regiões ártica e antártica a cada revolução). Por que essa inclinação "
            "próxima de $90^\\circ$ permite que o satélite fotografe praticamente toda a superfície do "
            "planeta ao longo de poucos dias?"
        ),
        [
            ("A", "Porque, enquanto o satélite vai de polo a polo, a Terra gira sob sua órbita expondo faixas sucessivas de longitude"),
            ("B", "Porque o satélite permanece estacionário acima de um único ponto fixo do Equador"),
            ("C", "Porque a atmosfera nos polos funciona como uma lente que exibe o planeta inteiro de uma vez"),
            ("D", "Porque o satélite muda de altitude entre $100\\,\\text{km}$ e $36\\,000\\,\\text{km}$ a cada minuto"),
            ("E", "Porque satélites polares não sofrem ação gravitacional fora do Hemisfério Norte"),
        ],
        "A",
        "Imagine um anel fixo passando pelos polos enquanto um globo escolar gira lentamente sob esse anel.",
        (
            "O plano de uma órbita polar mantém-se orientado no espaço enquanto a Terra completa uma "
            "rotação a cada $24\\,\\text{horas}$ por baixo dele.\n\n"
            "Assim, a cada nova volta o satélite sobrevoa uma faixa de longitude diferente, cobrindo "
            "integralmente continentes, oceanos e regiões polares.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'terra_gira_sob_orbita_polar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'terra_gira_sob_orbita_polar', 'B': 'estacionario', 'C': 'lente', 'D': 'muda_altitude', 'E': 'sem_gravidade'}",
        "terra_gira_sob_orbita_polar",
        figure=QuestionFigure(
            url="/figures/oba-b10-01-orbita-polar-heliossincrona.svg",
            alt="Diagrama mostrando raios solares incidindo sobre a Terra e um satélite em órbita polar heliossíncrona passando pelos polos.",
            caption="Órbita polar heliossíncrona mantendo ângulo solar constante sobre a superfície.",
        ),
        figure_archetype="orbita_heliossincrona",
    )

    # 02 (B) — 2019 N4 Q15 — reentrada-atmosferica
    add_item(
        2,
        "oba:2019:Fase Única:Nível 4:Q15",
        "astronautica",
        "astronautica-ensino-medio",
        "reentrada-atmosferica",
        "Nível 4",
        "medio",
        "materiais_ablativos",
        "Princípio térmico dos escudos ablativos em cápsulas de retorno interplanetário",
        "Explicar como materiais ablativos dissipam calor extremo por pirólise e vaporização controlada.",
        "Na ablação, camadas externas de resina fenólica carbonizam e vaporizam, absorvendo calor latente e afastando gases quentes.",
        "Escudo térmico ablativo instalado na base de cápsulas como Orion e Crew Dragon.",
        "Mecanismo físico-químico pelo qual o revestimento ablativo protege o interior da cápsula.",
        "Explorar a engenharia térmica da ablação em vez do corredor angular.",
        "Proteção por pirólise e vaporização na reentrada",
        (
            "Cápsulas projetadas para retornar de missões lunares ou de asteroides, como a *Orion* e "
            "a sonda *OSIRIS-REx*, utilizam escudos térmicos **ablativos** compostos por resinas "
            "especiais e fibras de carbono. Durante os minutos de aquecimento máximo na atmosfera, "
            "qual mecanismo físico-químico permite que esse revestimento proteja o interior da nave?"
        ),
        [
            ("A", "O escudo bombeia água gelada do oceano para resfriar o casco ainda em altitude"),
            ("B", "A camada externa carboniza e vaporiza gradualmente, absorvendo energia e levando o calor consigo"),
            ("C", "O material converte todo o atrito atmosférico em eletricidade armazenada nas baterias"),
            ("D", "O revestimento reflete $100\\%$ das moléculas de ar sem sofrer qualquer desgaste superficial"),
            ("E", "A resina expande-se como um balão de hélio que faz a cápsula subir novamente ao espaço"),
        ],
        "B",
        "Pense no termo *ablação* (desgaste/remoção gradual): o sacrifício controlado da camada superficial consome enormes quantidades de energia térmica.",
        (
            "Nos escudos **ablativos**, o calor extremo provoca reações endotérmicas de pirólise, "
            "carbonização e vaporização da camada externa do material.\n\n"
            "Essas mudanças de fase absorvem grande quantidade de energia térmica, e os gases "
            "liberados sopram para longe da superfície, criando uma barreira protetora que impede "
            "o calor de atingir a cabine.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'carbonizacao_vaporizacao_leva_calor'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'agua', 'B': 'carbonizacao_vaporizacao_leva_calor', 'C': 'eletricidade', 'D': 'sem_desgaste', 'E': 'balao'}",
        "carbonizacao_vaporizacao_leva_calor",
    )

    # 03 (C) — 2019 N4 Q16 — proporcao-combustivel-propelente
    add_item(
        3,
        "oba:2019:Fase Única:Nível 4:Q16",
        "astronautica",
        "astronautica-ensino-medio",
        "proporcao-combustivel-propelente",
        "Nível 4",
        "dificil",
        "propulsao_eletrica_ionica",
        "Comparação de eficiência de propelente entre motores iônicos e foguetes químicos",
        "Explicar por que propulsores iônicos economizam muita massa de propelente no espaço profundo, mas não servem para decolagem.",
        "Altíssima velocidade de exaustão dos íons (alto Isp) reduz o consumo de massa, porém o empuxo é minúsculo (mN).",
        "Sonda de espaço profundo usando motor iônico de xenônio alimentado por painéis solares.",
        "Combinação correta de vantagem e limitação operacional da propulsão iônica.",
        "Contrastar propulsão elétrica de alto Isp vs propulsão química de alto empuxo.",
        "Motores iônicos: economia extrema, empuxo suave",
        (
            "Sondas interplanetárias como *Dawn* e *Psyche* empregam propulsores iônicos que aceleram "
            "íons de gás xenônio por campos elétricos a dezenas de quilômetros por segundo — muito "
            "acima da velocidade de exaustão de foguetes químicos. Qual alternativa descreve "
            "corretamente o desempenho desse tipo de motor?"
        ),
        [
            ("A", "Gera empuxo colossal capaz de erguer centenas de toneladas direto da plataforma terrestre"),
            ("B", "Consome dez vezes mais massa de propelente do que um foguete químico convencional"),
            ("C", "Exige pouquíssima massa de propelente para grandes ganhos de velocidade, mas produz empuxo minúsculo"),
            ("D", "Funciona exclusivamente dentro da troposfera, pois precisa aspirar oxigênio atmosférico"),
            ("E", "Dispensa qualquer fonte de energia elétrica ou solar durante o funcionamento"),
        ],
        "C",
        "A força de empuxo de um motor iônico equivale ao peso de uma folha de papel, mas ele pode ficar ligado por meses consumindo gramas de xenônio.",
        (
            "Graças à altíssima velocidade de ejeção dos íons (impulso específico elevado), um motor "
            "iônico obtém grandes variações de velocidade ($\\Delta v$) gastando muito menos massa de "
            "propelente.\n\n"
            "Entretanto, seu empuxo instantâneo é muito pequeno (fração de newton), sendo útil apenas "
            "em longas acelerações contínuas no vácuo, nunca para decolar da superfície terrestre.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'pouca_massa_empuxo_minusculo'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'empuxo_colossal', 'B': 'dez_vezes_mais', 'C': 'pouca_massa_empuxo_minusculo', 'D': 'troposfera', 'E': 'sem_energia'}",
        "pouca_massa_empuxo_minusculo",
    )

    # 04 (D) — 2019 N4 Q17 — satelites-iss-telescopios-espaciais
    add_item(
        4,
        "oba:2019:Fase Única:Nível 4:Q17",
        "astronautica",
        "astronautica-ensino-medio",
        "satelites-iss-telescopios-espaciais",
        "Nível 4",
        "facil",
        "navegacao_satelital_gnss",
        "Princípio de funcionamento da localização por constelações GNSS/GPS com relógios atômicos",
        "Explicar como receptores GPS determinam posição tridimensional a partir do tempo de voo de sinais de rádio.",
        "Multiplicando o atraso do sinal por c obtém-se a distância a cada satélite; 4 satélites resolvem x, y, z e erro do relógio.",
        "Receptor de celular captando sinais sincronizados por relógios atômicos de satélites GNSS.",
        "Grandeza física medida diretamente entre os satélites e o receptor para calcular as distâncias.",
        "Explorar a física de navegação por satélite (GNSS) sem repetir telescópios infravermelhos.",
        "Relógios atômicos e localização por GPS",
        (
            "Os satélites de navegação global (como os sistemas *GPS* e *Galileo*) carregam relógios "
            "atômicos ultrastáveis e transmitem continuamente sinais de rádio contendo o instante "
            "exato da emissão e a posição do satélite. Para calcular a distância até cada satélite e "
            "determinar a localização de um receptor na Terra, qual grandeza física é utilizada?"
        ),
        [
            ("A", "A intensidade do campo magnético terrestre medida diretamente pelo celular"),
            ("B", "A temperatura do ar no trajeto entre o satélite e a antena do usuário"),
            ("C", "O peso gravitacional do receptor comparado ao peso de cada satélite"),
            ("D", "O intervalo de tempo de viagem do sinal eletromagnético multiplicado pela velocidade da luz"),
            ("E", "A cor da luz solar refletida pelos painéis do satélite durante a madrugada"),
        ],
        "D",
        "Sabendo quando o pulso de rádio saiu do satélite e quando chegou ao receptor, usa-se $d = c \\cdot \\Delta t$.",
        (
            "Cada satélite envia um carimbo de tempo preciso. O receptor mede o tempo de trânsito "
            "$\\Delta t$ do sinal de rádio e obtém a distância $d = c \\cdot \\Delta t$.\n\n"
            "Combinando medições simultâneas de pelo menos quatro satélites (trilateração), o aparelho "
            "determina suas três coordenadas espaciais e corrige o desvio do seu próprio relógio interno.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'tempo_viagem_vezes_c'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'magnetico', 'B': 'temperatura', 'C': 'peso', 'D': 'tempo_viagem_vezes_c', 'E': 'cor'}",
        "tempo_viagem_vezes_c",
    )

    # 05 (E) — 2018 N3 Q01 — coordenadas-solsticios-equinocios-mares
    add_item(
        5,
        "oba:2018:Fase Única:Nível 3:Q01",
        "astronomia",
        "astronomia-aprofundamento",
        "coordenadas-solsticios-equinocios-mares",
        "Nível 3",
        "medio",
        "arqueoastronomia_horizonte",
        "Deslocamento sazonal do ponto de nascer do Sol ao longo do horizonte leste",
        "Relacionar o azimute do nascer do Sol ao longo do ano aos solstícios e equinócios.",
        "O Sol nasce no Nordeste em junho, exatamente a Leste nos equinócios e no Sudeste em dezembro.",
        "Fotografias do amanhecer tiradas da mesma janela ao longo de um ano inteiro.",
        "Comportamento real do ponto de nascimento do Sol sobre o horizonte ao longo das estações.",
        "Corrigir a crença de que o Sol nasce sempre no ponto cardeal Leste todos os dias.",
        "O Sol nasce sempre exatamente no Leste?",
        (
            "Um fotógrafo registra o amanhecer da mesma janela, sempre com a câmera fixa apontada "
            "para o horizonte oriental, ao longo dos doze meses do ano. Ao sobrepor as fotos de "
            "junho, setembro e dezembro, qual deslocamento do ponto onde o Sol surge no horizonte "
            "ele observará?"
        ),
        [
            ("A", "O disco solar desponta rigorosamente no mesmo ponto cardeal Leste todos os $365$ dias"),
            ("B", "O Sol nasce no Sul em junho e migra até o Norte geográfico em dezembro"),
            ("C", "O ponto de nascer desloca-se aleatoriamente conforme as fases da Lua"),
            ("D", "O Sol nasce a Oeste no inverno e a Leste somente durante o verão"),
            ("E", "Ele nasce deslocado para Nordeste em junho, exatamente a Leste nos equinócios e para Sudeste em dezembro"),
        ],
        "E",
        "Acompanhe a declinação solar ao longo do ano: norte ($+23{,}5^\\circ$) em junho, nula ($0^\\circ$) em março/setembro e sul ($-23{,}5^\\circ$) em dezembro.",
        (
            "Devido à inclinação de $23{,}5^\\circ$ do eixo terrestre, a declinação do Sol varia "
            "anualmente entre $+23{,}5^\\circ$ (solstício de junho) e $-23{,}5^\\circ$ (solstício de dezembro).\n\n"
            "Por isso, o ponto do horizonte onde o Sol nasce oscila: fica deslocado para o **Nordeste** "
            "em junho, coincide exatamente com o **Leste** nos equinócios (março e setembro) e "
            "desloca-se para o **Sudeste** em dezembro.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'nordeste_junho_leste_equinocios_sudeste_dezembro'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'sempre_leste', 'B': 'sul_norte', 'C': 'aleatorio', 'D': 'oeste_inverno', 'E': 'nordeste_junho_leste_equinocios_sudeste_dezembro'}",
        "nordeste_junho_leste_equinocios_sudeste_dezembro",
    )

    # 06 (B) — 2018 N3 Q02 — origem-astronomia-e-universo
    add_item(
        6,
        "oba:2018:Fase Única:Nível 3:Q02",
        "astronomia",
        "astronomia-aprofundamento",
        "origem-astronomia-e-universo",
        "Nível 3",
        "facil",
        "historia_revolucao_astronomica",
        "Observação da supernova de 1572 por Tycho Brahe contestando a imutabilidade dos céus",
        "Compreender a importância histórica da estrela nova de 1572 observada por Tycho Brahe.",
        "A ausência de paralaxe provou que o brilho súbito estava além da Lua, refutando a perfeição imutável das estrelas fixas.",
        "Aparição repentina de uma estrela brilhantíssima em Cassiopeia em 1572 medida sem paralaxe por Tycho Brahe.",
        "Concepção filosófica aristotélica que foi diretamente abalada por essa observação.",
        "Explorar o marco de Tycho Brahe (1572) em vez de Eratóstenes ou Galileu.",
        "A estrela nova de 1572 e o fim do céu imutável",
        (
            "Em novembro de 1572, o astrônomo dinamarquês Tycho Brahe observou o surgimento súbito de "
            "um astro brilhantíssimo na constelação de Cassiopeia (hoje reconhecido como uma supernova) "
            "que desapareceu após vários meses. Com instrumentos de precisão a olho nu, Tycho provou "
            "que o objeto estava muito além da órbita da Lua. Qual concepção antiga essa descoberta "
            "contestou diretamente?"
        ),
        [
            ("A", "A existência de ciclos regulares de eclipses lunares"),
            ("B", "A ideia aristotélica de que a esfera das estrelas fixas seria eterna e imutável"),
            ("C", "O fato de os planetas brilharem por refletirem a luz do Sol"),
            ("D", "A possibilidade de dividir o ano solar em doze meses"),
            ("E", "A esfericidade aproximada da superfície terrestre"),
        ],
        "B",
        "Na cosmologia aristotélica predominante na Idade Média, mudanças só podiam ocorrer abaixo da Lua; acima dela, o céu seria perfeito e inalterável.",
        (
            "Segundo a física aristotélica, a região supralunar (estrelas e planetas) seria composta "
            "de éter perfeito e incapaz de sofrer nascimentos, mortes ou alterações.\n\n"
            "Ao provar que a *Stella Nova* de 1572 pertencia à região das estrelas distantes — e ainda "
            "assim surgiu e apagou-se —, Tycho Brahe demonstrou que o universo distante também se "
            "transforma.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'ceu_estrelas_imutavel_aristoteles'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'eclipses', 'B': 'ceu_estrelas_imutavel_aristoteles', 'C': 'planetas_luz', 'D': 'meses', 'E': 'esfericidade'}",
        "ceu_estrelas_imutavel_aristoteles",
    )

    # 07 (C) — 2018 N3 Q03 — elementos-quimicos-fenomenos
    add_item(
        7,
        "oba:2018:Fase Única:Nível 3:Q03",
        "astronomia",
        "astronomia-aprofundamento",
        "elementos-quimicos-fenomenos",
        "Nível 3",
        "medio",
        "nucleossintese_estelar",
        "Origem astrofísica de elementos muito pesados como ouro e platina em kilonovas",
        "Identificar que elementos mais pesados que o ferro surgem em eventos extremos como fusões de estrelas de nêutrons e supernovas.",
        "A fusão nuclear comum em estrelas libera energia até o ferro; núcleos mais pesados exigem captura rápida de nêutrons.",
        "Presença de átomos de ouro e platina na crosta terrestre.",
        "Fenômeno astrofísico responsável pela síntese de grande parte desses metais pesados antes da formação do Sistema Solar.",
        "Abordar nucleossíntese de metais pesados (ouro/platina) em kilonovas.",
        "A origem cósmica do ouro na crosta terrestre",
        (
            "No núcleo do Sol, a fusão nuclear transforma hidrogênio em hélio, mas nunca atingirá "
            "condições para fabricar elementos muito pesados como o ouro e a platina encontrados em "
            "minas na Terra. Qual fenômeno astrofísico extremo sintetizou grande parte desses metais "
            "pesados e os espalhou pela galáxia antes do nascimento do Sistema Solar?"
        ),
        [
            ("A", "O resfriamento lento de cometas gelados nos arredores de Netuno"),
            ("B", "A erosão provocada pelo vento solar sobre crateras lunares"),
            ("C", "Colisões entre estrelas de nêutrons (kilonovas) e explosões de supernovas"),
            ("D", "A condensação direta de gás oxigênio na atmosfera de gigantes gasosos"),
            ("E", "Reações químicas comuns entre água líquida e areia no fundo dos oceanos"),
        ],
        "C",
        "Fabricar núcleos mais pesados que o ferro exige ambientes com fluxos gigantescos de nêutrons livres e energia colossal.",
        (
            "Estrelas comuns produzem energia fundindo elementos leves até o ferro. Para criar núcleos "
            "muito pesados (como ouro, platina e urânio), é necessária a captura rápida de nêutrons "
            "(processo-r), que ocorre em eventos cataclísmicos como a **fusão de estrelas de nêutrons "
            "(kilonovas)** e certas **supernovas**.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'kilonovas_e_supernovas'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'cometas', 'B': 'vento_solar', 'C': 'kilonovas_e_supernovas', 'D': 'gigantes', 'E': 'oceanos'}",
        "kilonovas_e_supernovas",
    )

    # 08 (D) — 2018 N3 Q04 — leis-de-kepler (SVG)
    add_item(
        8,
        "oba:2018:Fase Única:Nível 3:Q04",
        "astronomia",
        "astronomia-aprofundamento",
        "leis-de-kepler",
        "Nível 3",
        "medio",
        "estacoes_e_orbita",
        "Desmistificação da causa das estações comparando o periélio em janeiro nos dois hemisférios",
        "Explicar por que o periélio em janeiro não produz verão global, refutando o mito da distância ao Sol.",
        "No periélio (janeiro), é inverno no Hemisfério Norte e verão no Sul porque o eixo inclinado dita a incidência solar.",
        "Ilustração da Terra no periélio em início de janeiro com o eixo inclinado expondo mais o Hemisfério Sul.",
        "Conclusão correta sobre a causa principal das estações do ano.",
        "Usar o paradoxo do periélio em janeiro para testar compreensão real das estações.",
        "Mais perto do Sol no inverno do Hemisfério Norte",
        (
            "O desenho destaca um fato curioso da órbita elíptica terrestre: a cada começo de ano "
            "civil, nosso planeta alcança o **periélio** (ponto de maior aproximação do Sol, a cerca "
            "de $147\\,\\text{milhões de km}$). Apesar disso, janeiro é pleno inverno no Hemisfério "
            "Norte e verão no Hemisfério Sul. O que esse fato comprova sobre as estações do ano?"
        ),
        [
            ("A", "O Hemisfério Sul fica dezenas de milhões de quilômetros mais perto do Sol que o Norte"),
            ("B", "A órbita terrestre é tão alongada que a distância ao Sol determina sozinha o clima"),
            ("C", "O Sol reduz sua luminosidade em $40\\%$ durante o mês de janeiro"),
            ("D", "As estações decorrem da inclinação do eixo terrestre e do ângulo de incidência solar, não da distância ao Sol"),
            ("E", "Não existem estações do ano no Hemisfério Sul porque ele recebe sempre a mesma luz"),
        ],
        "D",
        "Se a distância ao Sol causasse as estações, os dois hemisférios teriam verão juntos em janeiro.",
        (
            "A excentricidade da órbita da Terra é muito pequena ($e \\approx 0{,}017$), de modo que "
            "a diferença de distância entre periélio e afélio é de apenas cerca de $3\\%$.\n\n"
            "O fato de janeiro ser inverno no Norte e verão no Sul prova que as estações são governadas "
            "pela **inclinação axial de $23{,}5^\\circ$**, que altera a altura do Sol e a duração dos dias.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'inclinacao_axial_nao_distancia'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'sul_mais_perto', 'B': 'orbita_alongada', 'C': 'sol_reduz', 'D': 'inclinacao_axial_nao_distancia', 'E': 'sem_estacoes'}",
        "inclinacao_axial_nao_distancia",
        figure=QuestionFigure(
            url="/figures/oba-b10-08-estacoes-perihelio.svg",
            alt="Esquema da Terra no periélio em janeiro a 147 milhões de km do Sol, com o Polo Sul inclinado para o Sol (verão) e o Polo Norte afastado (inverno).",
            caption="Terra no periélio em janeiro: verão no Hemisfério Sul e inverno no Hemisfério Norte.",
        ),
        figure_archetype="perielio_inclinacao_axial",
    )

    # 09 (E) — 2018 N3 Q05 — gravitacao-forca-peso
    add_item(
        9,
        "oba:2018:Fase Única:Nível 3:Q05",
        "astronomia",
        "astronomia-aprofundamento",
        "gravitacao-forca-peso",
        "Nível 3",
        "medio",
        "queda_livre_lunar",
        "Experimento histórico do martelo geológico e da pena de falcão na superfície da Lua",
        "Explicar por que corpos de massas diferentes caem com a mesma aceleração no vácuo lunar.",
        "Na queda livre sem arrasto atmosférico, a = P/m = mg/m = g independe da massa do objeto.",
        "Martelo de 1,3 kg e pena de 30 g soltos simultaneamente da mesma altura no vácuo lunar.",
        "Resultado observado da queda dos dois objetos na Lua e justificativa física.",
        "Usar o experimento célebre da Apollo 15 para consolidar independência da massa na queda livre.",
        "O martelo e a pena no vácuo da Lua",
        (
            "Durante a missão *Apollo 15* (1971), o astronauta David Scott soltou simultaneamente, "
            "da mesma altura sobre o solo lunar, um martelo geológico metálico ($1{,}3\\,\\text{kg}$) "
            "e uma pena de falcão ($0{,}03\\,\\text{kg}$). Considerando que a Lua não possui atmosfera "
            "apreciável, o que aconteceu durante a queda?"
        ),
        [
            ("A", "O martelo tocou o solo muito antes da pena por ter massa quarenta vezes maior"),
            ("B", "A pena flutuou para cima porque objetos leves não sofrem gravidade lunar"),
            ("C", "Os dois objetos permaneceram suspensos no ar sem cair em direção ao solo"),
            ("D", "A pena chegou primeiro por sofrer menor inércia gravitacional"),
            ("E", "Ambos tocaram o solo lunar exatamente no mesmo instante, pois a aceleração da queda independe da massa"),
        ],
        "E",
        "Sem resistência do ar, a única força atuante é o peso $P = m g$, e a aceleração $a = P / m = g$ é idêntica para qualquer corpo.",
        (
            "Na ausência de atmosfera, não há resistência do ar para retardar a pena. Pela Segunda "
            "Lei de Newton aplicada à força peso:\n"
            "$$a = \\frac{P}{m} = \\frac{m \\cdot g_{\\text{Lua}}}{m} = g_{\\text{Lua}}.$$\n\n"
            "Como a aceleração independe da massa, o martelo e a pena caem lado a lado e atingem o "
            "chão juntos.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'chegam_juntos_mesma_aceleracao'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'martelo_antes', 'B': 'pena_sobe', 'C': 'suspensos', 'D': 'pena_antes', 'E': 'chegam_juntos_mesma_aceleracao'}",
        "chegam_juntos_mesma_aceleracao",
    )

    # 10 (A) — 2018 N3 Q06 — brilho-fluxo-magnitude-luminosidade
    add_item(
        10,
        "oba:2018:Fase Única:Nível 3:Q06",
        "astronomia",
        "astronomia-aprofundamento",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 3",
        "dificil",
        "optica_atmosferica",
        "Diferença visual entre a cintilação intensa das estrelas e o brilho firme dos planetas",
        "Explicar a cintilação estelar pela refração em camadas turbulentas da atmosfera sobre fontes pontuais.",
        "Estrelas distantes são fontes pontuais facilmente desviadas pela turbulência do ar; planetas formam pequenos discos que suavizam o efeito.",
        "Observação a olho nu de uma estrela brilhante piscando rapidamente ao lado de Júpiter com brilho constante.",
        "Causa física desse comportamento distinto entre estrelas e planetas no céu noturno.",
        "Explicar o fenômeno cotidiano da cintilação atmosférica sem equações avançadas.",
        "Por que estrelas piscam e planetas quase não piscam?",
        (
            "Em uma noite límpida, um observador atento percebe que estrelas brilhantes baixas no "
            "horizonte cintilam (piscam) intensamente, enquanto planetas como Júpiter e Saturno "
            "exibem um brilho muito mais firme e estável. Qual é a causa física dessa diferença?"
        ),
        [
            ("A", "Estrelas são fontes quase pontuais afetadas pela turbulência atmosférica; planetas têm disco angular que suaviza as oscilações"),
            ("B", "As estrelas acendem e apagam suas reações nucleares várias vezes por segundo"),
            ("C", "Planetas emitem luz própria coerente que não sofre refração ao entrar na atmosfera"),
            ("D", "A luz das estrelas é bloqueada a cada segundo por asteroides passando na frente delas"),
            ("E", "Os planetas estão dentro da atmosfera terrestre e por isso não sofrem interferência do ar"),
        ],
        "A",
        "Pense na largura do feixe de luz: uma estrela está tão longe que chega como um ponto único, enquanto um planeta próximo apresenta um pequeno disco composto por muitos pontos.",
        (
            "As camadas de ar em movimento com diferentes temperaturas e densidades refratam "
            "continuamente os raios luminosos (**turbulência atmosférica**).\n\n"
            "Como as estrelas estão enormemente distantes, comportam-se como pontos geométricos cujo "
            "feixe fino oscila visivelmente. Planetas próximos exibem um pequeno disco angular, e as "
            "flutuações de seus vários pontos se compensam em média, gerando brilho estável.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'fonte_pontual_turbulencia_atmosferica'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'fonte_pontual_turbulencia_atmosferica', 'B': 'acendem_apagam', 'C': 'luz_propria', 'D': 'asteroides', 'E': 'dentro_atmosfera'}",
        "fonte_pontual_turbulencia_atmosferica",
    )

    # 11 (C) — 2018 N3 Q07 — unidades-de-distancia
    add_item(
        11,
        "oba:2018:Fase Única:Nível 3:Q07",
        "astronomia",
        "astronomia-aprofundamento",
        "unidades-de-distancia",
        "Nível 3",
        "medio",
        "conceito_ano_luz",
        "Interpretação do tempo de olhar para o passado ao observar uma estrela a 37 anos-luz",
        "Esclarecer que ano-luz mede distância e relacioná-lo ao atraso temporal da imagem observada.",
        "Se uma estrela dista 37 anos-luz, a luz que chega hoje partiu há exatamente 37 anos.",
        "Observação noturna da estrela gigante laranja Arcturus, situada a 37 anos-luz de nós.",
        "Interpretação correta sobre o que mede o ano-luz e quando partiu a luz que vemos hoje.",
        "Reforçar que ano-luz é unidade de comprimento e conectar à observação do passado.",
        "Olhando para o passado com a luz de Arcturus",
        (
            "A brilhante estrela gigante laranja *Arcturus*, na constelação do Boieiro, encontra-se "
            "distante cerca de $37\\,\\text{anos-luz}$ do Sistema Solar. Considerando o "
            "significado científico da unidade **ano-luz**, o que podemos afirmar com certeza ao "
            "observar *Arcturus* hoje à noite?"
        ),
        [
            ("A", "*Arcturus* possui exatamente $37\\,\\text{anos}$ de idade desde o seu nascimento"),
            ("B", "Ano-luz é uma unidade de tempo que indica quanto dura o ano naquela estrela"),
            ("C", "Ano-luz é uma unidade de distância, e a luz que vemos hoje deixou *Arcturus* há $37\\,\\text{anos}$"),
            ("D", "Uma nave comercial comum chegaria a *Arcturus* em exatamente $37\\,\\text{anos}$"),
            ("E", "*Arcturus* aproxima-se da Via Láctea a cada $37\\,\\text{anos}$"),
        ],
        "C",
        "Um ano-luz é a **distância** percorrida pela luz no vácuo durante um ano terrestre.",
        (
            "Embora contenha a palavra 'ano', o **ano-luz** é uma unidade de **distância** "
            "(aproximadamente $9{,}46 \\times 10^{12}\\,\\text{km}$), correspondente ao trajeto "
            "percorrido pela luz em um ano.\n\n"
            "Logo, os fótons de *Arcturus* que atingem nossos olhos hoje viajaram durante $37\\,\\text{anos}$ "
            "pelo espaço, mostrando como a estrela era há $37\\,\\text{anos}$.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'unidade_distancia_luz_partiu_ha_37_anos'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'idade', 'B': 'tempo', 'C': 'unidade_distancia_luz_partiu_ha_37_anos', 'D': 'nave', 'E': 'orbita'}",
        "unidade_distancia_luz_partiu_ha_37_anos",
    )

    # 12 (D) — 2018 N3 Q08 — conquista-espaco-exploracao-marte
    add_item(
        12,
        "oba:2018:Fase Única:Nível 3:Q08",
        "astronautica",
        "astronautica-aprofundamento",
        "conquista-espaco-exploracao-marte",
        "Nível 3",
        "facil",
        "utilizacao_recursos_in_situ",
        "Produção local de oxigênio respirável em Marte pelo experimento MOXIE do rover Perseverance",
        "Compreender a importância estratégica da produção de recursos in situ (ISRU) em futuras missões tripuladas a Marte.",
        "Eletrólise em alta temperatura separa átomos de oxigênio do CO2 marciano, reduzindo a massa enviada da Terra.",
        "Equipamento MOXIE a bordo do rover Perseverance produzindo O2 a partir do ar marciano.",
        "Principal motivo estratégico de gerar oxigênio no próprio solo marciano.",
        "Introduzir o conceito moderno de ISRU (produção local de oxigênio a partir de CO2).",
        "Fabricando oxigênio com o ar de Marte",
        (
            "A bordo do rover *Perseverance*, o experimento tecnológico **MOXIE** demonstrou com "
            "sucesso que é possível extrair gás oxigênio ($\\text{O}_2$) diretamente do dióxido de "
            "carbono ($\\text{CO}_2$) presente na atmosfera de Marte. Por que dominar essa produção "
            "local de recursos é fundamental para futuras expedições humanas ao planeta vermelho?"
        ),
        [
            ("A", "Para encher balões de festa durante comemorações na base marciana"),
            ("B", "Para transformar Marte imediatamente em um planeta coberto por oceanos"),
            ("C", "Porque o oxigênio produzido na Terra perde sua massa ao cruzar o espaço"),
            ("D", "Para evitar transportar da Terra dezenas de toneladas de oxigênio para respiração e retorno"),
            ("E", "Para extinguir completamente o gás carbônico marciano em menos de um ano"),
        ],
        "D",
        "Em um foguete de retorno de Marte, a maior parte da massa de propelente é justamente o oxidante (oxigênio líquido).",
        (
            "Lançar dezenas de toneladas de oxigênio da Terra até a superfície de Marte exigiria "
            "foguetes gigantescos e custos proibitivos.\n\n"
            "Produzir $\\text{O}_2$ localmente a partir do $\\text{CO}_2$ marciano fornece tanto ar "
            "respirável para a tripulação quanto o oxidante indispensável para o foguete de retorno.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'evitar_transportar_toneladas_o2'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'baloes', 'B': 'oceanos', 'C': 'perde_massa', 'D': 'evitar_transportar_toneladas_o2', 'E': 'extinguir_co2'}",
        "evitar_transportar_toneladas_o2",
    )

    # 13 (E) — 2018 N3 Q09 — programa-espacial-brasileiro
    add_item(
        13,
        "oba:2018:Fase Única:Nível 3:Q09",
        "astronautica",
        "astronautica-aprofundamento",
        "programa-espacial-brasileiro",
        "Nível 3",
        "facil",
        "cooperacao_espacial_cbers",
        "Parceria internacional CBERS entre Brasil e China para observação da Terra",
        "Identificar o programa CBERS como parceria sino-brasileira de satélites de recursos terrestres.",
        "Programa CBERS combina engenharia do Brasil e da China para fornecer imagens orbitais gratuitas de observação da Terra.",
        "Série de satélites CBERS (como CBERS-4 e CBERS-4A) utilizada por institutos ambientais brasileiros.",
        "País parceiro do Brasil e finalidade central dessa família de satélites.",
        "Valorizar o programa CBERS sem repetir SCD-1, Amazônia-1 ou Alcântara.",
        "Satélites CBERS e a parceria internacional",
        (
            "Desde o final da década de 1980, o Brasil desenvolve em cooperação internacional a "
            "família de satélites **CBERS** (*China-Brazil Earth Resources Satellite*), cujos modelos "
            "mais recentes, como o *CBERS-4* e o *CBERS-4A*, distribuem imagens gratuitamente para "
            "órgãos públicos e universidades. Com qual país o Brasil mantém essa parceria e qual é "
            "a finalidade principal desses satélites?"
        ),
        [
            ("A", "Canadá, voltada para exploração tripulada de asteroides metálicos"),
            ("B", "Japão, dedicada à transmissão de televisão aberta para a Antártida"),
            ("C", "Alemanha, focada em pousar rovers robóticos nas luas de Saturno"),
            ("D", "França, projetada para capturar lixo espacial com redes magnéticas"),
            ("E", "China, voltada ao sensoriamento remoto e monitoramento de recursos terrestres"),
        ],
        "E",
        "Observe o significado das iniciais da sigla CBERS mencionada no próprio enunciado.",
        (
            "O programa **CBERS** é uma parceria estratégica entre **Brasil e China** iniciada em 1988 "
            "para construir e operar satélites de sensoriamento remoto.\n\n"
            "Suas câmeras monitoram desmatamento, queimadas, expansão urbana, agricultura e bacias "
            "hidrográficas em todo o território brasileiro e em países parceiros.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'china_sensoriamento_remoto'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'canada', 'B': 'japao', 'C': 'alemanha', 'D': 'franca', 'E': 'china_sensoriamento_remoto'}",
        "china_sensoriamento_remoto",
    )

    # 14 (A) — 2018 N3 Q10 — efeito-estufa-camada-ozonio
    add_item(
        14,
        "oba:2018:Fase Única:Nível 3:Q10",
        "astronautica",
        "astronautica-aprofundamento",
        "efeito-estufa-camada-ozonio",
        "Nível 3",
        "medio",
        "ozonio_estratosferico_vs_troposferico",
        "Contraste entre o ozônio benéfico na estratosfera e o ozônio poluente ao nível do solo",
        "Distinguir o papel ambiental do gás ozônio (O3) conforme a camada atmosférica em que se encontra.",
        "Na estratosfera (~25 km), O3 filtra UV; junto ao solo (troposfera), é poluente oxidante nocivo à saúde e à vegetação.",
        "Mesma molécula O3 presente na alta estratosfera e no ar poluído de grandes metrópoles.",
        "Explicação correta para o duplo papel do ozônio conforme a altitude.",
        "Explorar a dualidade ozônio estratosférico vs troposférico.",
        "Ozônio protetor no alto, poluente no solo",
        (
            "Os cientistas atmosféricos costumam dizer que o gás **ozônio** ($\\text{O}_3$) é "
            "indispensável em grandes altitudes, mas indesejável no ar que respiramos nas grandes "
            "cidades. Qual alternativa explica corretamente essa dupla face da mesma molécula?"
        ),
        [
            ("A", "Na estratosfera filtra radiação ultravioleta nociva; junto ao solo age como poluente irritante às vias respiratórias"),
            ("B", "Na estratosfera gera chuva ácida; junto ao solo bloqueia totalmente os raios X solares"),
            ("C", "Em grandes altitudes transforma-se em oxigênio sólido; no solo converte-se em hélio"),
            ("D", "Na estratosfera causa aquecimento extremo; no solo serve como principal gás respirável"),
            ("E", "No alto da atmosfera destrói satélites; nas cidades elimina a fumaça dos veículos"),
        ],
        "A",
        "A função do $\\text{O}_3$ depende de onde ele está: a $25\\,\\text{km}$ de altura protege a biosfera do UV; em contato direto com os pulmões, é fortemente oxidante.",
        (
            "Na **estratosfera** (cerca de $15$ a $35\\,\\text{km}$ de altitude), o ozônio forma a "
            "camada protetora que absorve grande parte do ultravioleta solar.\n\n"
            "Já na **troposfera** junto à superfície, o ozônio formado por reações fotoquímicas de "
            "poluentes urbanos é um oxidante agressivo que prejudica a saúde respiratória e danifica "
            "lavouras.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'estratosfera_filtra_uv_solo_poluente'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'estratosfera_filtra_uv_solo_poluente', 'B': 'chuva_acida', 'C': 'solido', 'D': 'respiravel', 'E': 'satelites'}",
        "estratosfera_filtra_uv_solo_poluente",
    )

    # 15 (B) — 2018 N3 Q11 — corpo-humano-no-espaco
    add_item(
        15,
        "oba:2018:Fase Única:Nível 3:Q11",
        "astronautica",
        "astronautica-aprofundamento",
        "corpo-humano-no-espaco",
        "Nível 3",
        "medio",
        "radioprotecao_espacial",
        "Exposição à radiação ionizante espacial em viagens além da magnetosfera terrestre",
        "Identificar a radiação cósmica e solar como um dos maiores desafios médicos para viagens tripuladas a Marte.",
        "Fora da atmosfera e da magnetosfera, partículas energéticas solares e raios cósmicos galácticos danificam o DNA.",
        "Tripulação viajando por meses no espaço interplanetário rumo a Marte.",
        "Risco biológico agravado ao deixar a proteção da magnetosfera terrestre.",
        "Abordar radioproteção biológica em missões de espaço profundo.",
        "Radiação espacial fora do escudo magnético",
        (
            "Enquanto a Estação Espacial Internacional ainda orbita parcialmente protegida pelo campo "
            "magnético da Terra, uma nave tripulada rumo a Marte cruzará o espaço interplanetário por "
            "meses sem essa blindagem natural. Qual perigo biológico severo aumenta drasticamente "
            "nessa travessia?"
        ),
        [
            ("A", "Intoxicação por excesso de pressão atmosférica externa sobre os pulmões"),
            ("B", "Danos celulares e ao DNA causados por raios cósmicos galácticos e tempestades solares"),
            ("C", "Contaminação por bactérias marcianas transportadas pelo vácuo interplanetário"),
            ("D", "Aumento letal do peso corporal provocado pela proximidade de asteroides"),
            ("E", "Perda instantânea da visão por ausência total de estrelas no espaço profundo"),
        ],
        "B",
        "A magnetosfera terrestre desvia grande parte das partículas carregadas de alta energia vindas do Sol e da galáxia.",
        (
            "No espaço interplanetário, sem o escudo da atmosfera e da magnetosfera terrestre, "
            "astronautas ficam expostos a **raios cósmicos galácticos** e **partículas energéticas "
            "solares**.\n\n"
            "Essa radiação ionizante pode quebrar cadeias de DNA, elevando o risco de câncer, danos "
            "cardiovasculares e neurológicos, exigindo abrigos blindados nas naves.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'danos_dna_radiacao_cosmica_solar'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'pressao', 'B': 'danos_dna_radiacao_cosmica_solar', 'C': 'bacterias', 'D': 'peso', 'E': 'visao'}",
        "danos_dna_radiacao_cosmica_solar",
    )

    # 16 (D) — 2018 N3 Q12 — foguetes-historicos-e-atuais
    add_item(
        16,
        "oba:2018:Fase Única:Nível 3:Q12",
        "astronautica",
        "astronautica-aprofundamento",
        "foguetes-historicos-e-atuais",
        "Nível 3",
        "medio",
        "aerodinamica_coifa_lancador",
        "Papel da coifa aerodinâmica no topo do lançador e seu alijamento ao atingir o vácuo",
        "Explicar a função protetora da coifa durante a travessia atmosférica e o motivo do seu descarte em altitude.",
        "A coifa protege satélites frágeis do arrasto, vibração acústica e calor na atmosfera; no vácuo é ejetada para reduzir massa morta.",
        "Separação em duas metades da carenagem frontal de um foguete minutos após a decolagem.",
        "Razão física para descartar a coifa assim que o lançador ultrapassa as camadas densas da atmosfera.",
        "Explorar a engenharia estrutural da coifa (payload fairing) em lançadores modernos.",
        "Por que foguetes abrem e descartam a coifa?",
        (
            "No topo dos foguetes lançadores, o satélite viaja encapsulado por uma carenagem "
            "aerodinâmica pontiaguda chamada **coifa**. Poucos minutos após a decolagem, quando o "
            "veículo já ultrapassou as camadas densas da atmosfera, a coifa divide-se em duas "
            "metades e é descartada. Qual é o motivo desse procedimento?"
        ),
        [
            ("A", "Porque o ar em grandes altitudes derrete a coifa antes que ela chegue à órbita"),
            ("B", "Para permitir que os painéis solares do satélite atuem como asas de avião no vácuo"),
            ("C", "Porque o satélite precisa aspirar oxigênio do espaço para ligar seus computadores"),
            ("D", "No vácuo não há mais arrasto aerodinâmico a proteger, e soltar a coifa elimina peso morto"),
            ("E", "Para frear o foguete rapidamente e impedir que ele ultrapasse a velocidade do som"),
        ],
        "D",
        "A coifa serve como escudo contra o vento supersônico, calor e ruído na atmosfera; fora dela, carregar essa casca pesada só desperdiça propelente.",
        (
            "Durante a subida pela baixa atmosfera, a **coifa** protege o satélite — repleto de "
            "antenas, espelhos e painéis frágeis — contra a pressão aerodinâmica, o aquecimento por "
            "compressão e as vibrações acústicas.\n\n"
            "Ao atingir altitudes superiores a $\\sim 100\\,\\text{km}$, o ar é tão rarefeito que essa "
            "proteção torna-se desnecessária; descartá-la reduz a massa estrutural e aumenta o ganho "
            "de velocidade do estágio superior.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'sem_arrasto_elimina_peso_morto'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'derrete', 'B': 'asas', 'C': 'aspirar_o2', 'D': 'sem_arrasto_elimina_peso_morto', 'E': 'frear'}",
        "sem_arrasto_elimina_peso_morto",
    )

    # 17 (E) — 2018 N4 Q01 — coordenadas-solsticios-equinocios-mares
    add_item(
        17,
        "oba:2018:Fase Única:Nível 4:Q01",
        "astronomia",
        "astronomia-ensino-medio",
        "coordenadas-solsticios-equinocios-mares",
        "Nível 4",
        "medio",
        "longitudes_tempo_solar",
        "Diferença horária de culminação solar entre dois observatórios em longitudes distintas",
        "Calcular o atraso do meio-dia solar entre dois meridianos usando a taxa de 15° por hora.",
        "Como a Terra gira de oeste para leste a 15°/h, o Sol culmina mais tarde em meridianos situados mais a oeste.",
        "Observatório A na longitude 45° W (meio-dia solar às 12h00) e observatório B na longitude 75° W.",
        "Diferença de tempo entre a passagem meridiana do Sol em A e em B.",
        "Relacionar diferença de longitude (30°) e sentido de rotação ao instante do meio-dia solar.",
        "Meio-dia solar entre meridianos diferentes",
        (
            "Dois observatórios astronômicos localizam-se sobre a mesma latitude, mas em longitudes "
            "diferentes: o observatório $\\text{A}$ está em $45^\\circ\\,\\text{Oeste}$ e o "
            "observatório $\\text{B}$ está em $75^\\circ\\,\\text{Oeste}$. Considerando que o Sol "
            "aparenta deslocar-se de leste para oeste à taxa de $15^\\circ$ por hora devido à rotação "
            "terrestre, quando ocorre o meio-dia solar em $\\text{B}$ em relação ao de $\\text{A}$?"
        ),
        [
            ("A", "$2\\,\\text{horas}$ antes do meio-dia solar em $\\text{A}$"),
            ("B", "$3\\,\\text{horas}$ antes do meio-dia solar em $\\text{A}$"),
            ("C", "Exatamente no mesmo instante que em $\\text{A}$"),
            ("D", "$5\\,\\text{horas}$ depois do meio-dia solar em $\\text{A}$"),
            ("E", "$2\\,\\text{horas}$ depois do meio-dia solar em $\\text{A}$"),
        ],
        "E",
        "Calcule a diferença de longitude ($75^\\circ - 45^\\circ = 30^\\circ$), divida por $15^\\circ/\\text{h}$ e lembre que o Sol percorre o céu de leste para oeste.",
        (
            "A diferença de longitude entre os dois meridianos é:\n"
            "$$\\Delta\\lambda = 75^\\circ - 45^\\circ = 30^\\circ.$$\n\n"
            "À taxa de $15^\\circ/\\text{h}$, o intervalo temporal vale $30^\\circ / 15^\\circ\\text{h}^{-1} = 2\\,\\text{horas}$.\n\n"
            "Como o movimento aparente do Sol ocorre de leste para oeste e $\\text{B}$ está mais a "
            "oeste do que $\\text{A}$, o Sol culmina em $\\text{B}$ exatamente **$2\\,\\text{horas}$ depois**.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = (75 - 45) // 15\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': -2, 'B': -3, 'C': 0, 'D': 5, 'E': 2}",
        "2",
    )

    # 18 (A) — 2018 N4 Q02 — leis-de-kepler
    add_item(
        18,
        "oba:2018:Fase Única:Nível 4:Q02",
        "astronomia",
        "astronomia-ensino-medio",
        "leis-de-kepler",
        "Nível 4",
        "medio",
        "periodo_sinodico",
        "Cálculo do intervalo entre duas conjunções consecutivas (período sinódico) de dois planetas",
        "Aplicar a relação do período sinódico 1/S = 1/T_1 - 1/T_2 para órbitas coplanares no mesmo sentido.",
        "Velocidade angular relativa ω_rel = 2π(1/T_1 - 1/T_2) fornece S = T_1*T_2 / (T_2 - T_1).",
        "Planeta interno com T_1 = 200 dias e planeta externo com T_2 = 600 dias em órbitas circulares coplanares.",
        "Intervalo de tempo S (período sinódico) entre dois alinhamentos consecutivos do mesmo lado da estrela.",
        "Introduzir período sinódico (encontro angular de dois planetas) na mecânica orbital.",
        "Intervalo entre alinhamentos de dois exoplanetas",
        (
            "Dois exoplanetas orbitam a mesma estrela em trajetórias circulares coplanares e no mesmo "
            "sentido: o planeta interno completa uma volta a cada $T_1 = 200\\,\\text{dias}$ e o "
            "externo a cada $T_2 = 600\\,\\text{dias}$. Sabendo que o período sinódico $S$ entre dois "
            "alinhamentos consecutivos dos dois planetas do mesmo lado da estrela satisfaz "
            "$\\dfrac{1}{S} = \\dfrac{1}{T_1} - \\dfrac{1}{T_2}$, após quantos dias eles voltarão a "
            "alinhar-se nessa mesma configuração?"
        ),
        [
            ("A", "$300\\,\\text{dias}$"),
            ("B", "$400\\,\\text{dias}$"),
            ("C", "$150\\,\\text{dias}$"),
            ("D", "$800\\,\\text{dias}$"),
            ("E", "$200\\,\\text{dias}$"),
        ],
        "A",
        "Substitua $T_1 = 200$ e $T_2 = 600$ em $\\dfrac{1}{S} = \\dfrac{1}{200} - \\dfrac{1}{600}$ e inverta a fração resultante.",
        (
            "Calculando o inverso do período sinódico:\n"
            "$$\\frac{1}{S} = \\frac{1}{200} - \\frac{1}{600} = \\frac{3 - 1}{600} = \\frac{2}{600} = \\frac{1}{300}.$$\n\n"
            "Portanto, $S = 300\\,\\text{dias}$: nesse intervalo, o planeta interno dá $1{,}5$ volta e "
            "o externo dá $0{,}5$ volta, voltando a se alinhar.\n\n"
            "Alternativa correta: **A**."
        ),
        "from fractions import Fraction\ninv_s = Fraction(1, 200) - Fraction(1, 600)\nRESULT = int(1 / inv_s)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 300, 'B': 400, 'C': 150, 'D': 800, 'E': 200}",
        "300",
    )

    # 19 (B) — 2018 N4 Q03 — gravitacao-forca-peso
    add_item(
        19,
        "oba:2018:Fase Única:Nível 4:Q03",
        "astronomia",
        "astronomia-ensino-medio",
        "gravitacao-forca-peso",
        "Nível 4",
        "medio",
        "forcas_de_mare_roche",
        "Fragmentação de satélites naturais ao cruzar o Limite de Roche de um planeta gigante",
        "Compreender o conceito físico do Limite de Roche e sua relação com a origem dos sistemas de anéis planetários.",
        "Abaixo do Limite de Roche, o gradiente gravitacional (força de maré) supera a autogravidade da lua, fragmentando-a.",
        "Lua gelada mantida coesa apenas pela própria gravidade aproximando-se muito de Saturno.",
        "Fenômeno físico que ocorre ao ultrapassar o Limite de Roche do planeta.",
        "Explorar forças diferenciais de maré e o Limite de Roche em planetas gigantes.",
        "Limite de Roche e o nascimento dos anéis",
        (
            "Os majestosos anéis de Saturno situam-se em sua maior parte no interior de uma distância "
            "crítica conhecida como **Limite de Roche**. O que acontece a um satélite natural grande "
            "e pouco coeso (mantido unido sobretudo pela própria gravidade) caso sua órbita decaia "
            "para dentro do Limite de Roche de um planeta gigante?"
        ),
        [
            ("A", "Ele acelera instantaneamente até escapar para fora do Sistema Solar"),
            ("B", "As forças de maré do planeta superam a autogravidade da lua e a fragmentam em detritos orbitais"),
            ("C", "Sua massa dobra espontaneamente devido à compressão do campo magnético"),
            ("D", "Ele para de girar e cai em linha reta sobre o polo norte do planeta"),
            ("E", "Ele funde-se em uma esfera metálica indestrutível sem perder fragmentos"),
        ],
        "B",
        "A face da lua mais próxima do planeta sofre atração gravitacional muito mais intensa que a face oposta, gerando uma tensão que tende a esticá-la.",
        (
            "O **Limite de Roche** define a distância mínima em que um corpo mantido coeso apenas por "
            "sua própria gravidade consegue resistir às **forças diferenciais de maré** exercidas pelo "
            "planeta central.\n\n"
            "Ao cruzar esse limite, a diferença de atração entre os lados próximo e afastado desintegra "
            "a lua, espalhando seus fragmentos em um sistema de anéis.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'forcas_mare_fragmentam_lua'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'escapa', 'B': 'forcas_mare_fragmentam_lua', 'C': 'massa_dobra', 'D': 'polo_norte', 'E': 'indestrutivel'}",
        "forcas_mare_fragmentam_lua",
    )

    # 20 (C) — 2018 N4 Q04 — brilho-fluxo-magnitude-luminosidade
    add_item(
        20,
        "oba:2018:Fase Única:Nível 4:Q04",
        "astronomia",
        "astronomia-ensino-medio",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 4",
        "dificil",
        "velas_padrao_cefeidas",
        "Uso da relação Período-Luminosidade das variáveis Cefeidas descoberta por Henrietta Leavitt",
        "Explicar como estrelas variáveis Cefeidas funcionam como velas-padrão na medição de distâncias galácticas.",
        "O período de pulsação revela a luminosidade intrínseca L; comparando L com o brilho aparente F obtém-se a distância d.",
        "Observação de uma estrela variável Cefeida pulsando em outra galáxia espiral.",
        "Passo lógico que permite calcular a distância da galáxia a partir do período de pulsação da Cefeida.",
        "Homenagear a Lei de Leavitt (Cefeidas) na escada de distâncias cósmicas.",
        "Cefeidas: os faróis que mediram as galáxias",
        (
            "No início do século XX, Henrietta Swan Leavitt descobriu que estrelas pulsantes chamadas "
            "**variáveis Cefeidas** obedecem a uma relação estreita entre seu período de pulsação e "
            "sua luminosidade média intrínseca: quanto maior o período, mais luminosa é a estrela. "
            "Como os astrônomos usam uma Cefeida localizada em outra galáxia para determinar a "
            "distância até essa galáxia?"
        ),
        [
            ("A", "Medindo o diâmetro físico da Cefeida com um radar enviado da Terra"),
            ("B", "Multiplicando o período de pulsação pela massa da Via Láctea"),
            ("C", "Obtendo a luminosidade intrínseca pelo período e comparando-a com o brilho aparente medido"),
            ("D", "Contando o número de planetas que orbitam a Cefeida durante um ano"),
            ("E", "Assumindo que toda Cefeida está exatamente à mesma distância de $10\\,\\text{pc}$"),
        ],
        "C",
        "Se você conhece a potência real ($L$) de uma lâmpada e mede o brilho ($F$) que chega ao detector, a relação $F = L / (4\\pi d^2)$ fornece a distância $d$.",
        (
            "Medindo apenas o período de variação de brilho da Cefeida, a **Lei de Leavitt** fornece "
            "sua luminosidade intrínseca $L$ (ou magnitude absoluta $M$).\n\n"
            "Comparando essa luminosidade real com o fluxo aparente $F$ (ou magnitude aparente $m$) "
            "recebido no telescópio, calcula-se diretamente a distância $d$ pela lei do inverso do "
            "quadrado.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'luminosidade_pelo_periodo_vs_brilho_aparente'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'radar', 'B': 'massa_via_lactea', 'C': 'luminosidade_pelo_periodo_vs_brilho_aparente', 'D': 'planetas', 'E': '10pc'}",
        "luminosidade_pelo_periodo_vs_brilho_aparente",
    )

    # 21 (E) — 2018 N4 Q05 — unidades-de-distancia
    add_item(
        21,
        "oba:2018:Fase Única:Nível 4:Q05",
        "astronomia",
        "astronomia-ensino-medio",
        "unidades-de-distancia",
        "Nível 4",
        "facil",
        "unidades_angulares_telescopios",
        "Conversão entre graus, minutos de arco e segundos de arco na observação lunar",
        "Converter o diâmetro angular da Lua cheia (0,5°) para minutos de arco e segundos de arco.",
        "1° = 60' (minutos de arco) e 1' = 60'' (segundos de arco), logo 0,5° = 30' = 1 800''.",
        "Diâmetro angular médio da Lua cheia igual a 0,5°.",
        "Valor equivalente desse ângulo expresso em segundos de arco ('').",
        "Trabalhar conversão sexagesimal completa grau -> minuto de arco -> segundo de arco.",
        "Segundos de arco no disco da Lua cheia",
        (
            "Na astronomia observacional, pequenos ângulos no céu são subdivididos em minutos de arco "
            "($1^\\circ = 60'$) e segundos de arco ($1' = 60''$). Sabendo que o disco aparente da Lua "
            "cheia mede aproximadamente $0{,}5^\\circ$ de diâmetro, a quantos segundos de arco "
            "corresponde esse diâmetro angular?"
        ),
        [
            ("A", "$30''$"),
            ("B", "$180''$"),
            ("C", "$300''$"),
            ("D", "$3\\,600''$"),
            ("E", "$1\\,800''$"),
        ],
        "E",
        "Converta primeiro $0{,}5^\\circ$ em minutos de arco multiplicando por $60$, e depois multiplique novamente por $60$ para obter segundos de arco.",
        (
            "Como $1^\\circ = 60'$ e $1' = 60''$, temos $1^\\circ = 3\\,600''$.\n\n"
            "Portanto, para $0{,}5^\\circ$:\n"
            "$$0{,}5^\\circ = 0{,}5 \\times 3\\,600'' = 1\\,800''.$$\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = int(round(0.5 * 60 * 60))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 30, 'B': 180, 'C': 300, 'D': 3600, 'E': 1800}",
        "1800",
    )

    # 22 (A) — 2018 N4 Q06 — lei-de-hubble
    add_item(
        22,
        "oba:2018:Fase Única:Nível 4:Q06",
        "astronomia",
        "astronomia-ensino-medio",
        "lei-de-hubble",
        "Nível 4",
        "dificil",
        "cosmologia_energia_escura",
        "Descoberta da expansão acelerada do universo por meio de supernovas do tipo Ia em 1998",
        "Relacionar o enfraquecimento inesperado de supernovas Ia distantes à aceleração cósmica e à energia escura.",
        "Supernovas Ia de alto redshift brilham menos que o esperado em expansão desacelerada, indicando aceleração impulsionada por energia escura.",
        "Levantamento de 1998 comparando brilho aparente e redshift de supernovas do tipo Ia muito distantes.",
        "Conclusão revolucionária que rendeu o Prêmio Nobel de Física de 2011.",
        "Explorar a expansão acelerada e a energia escura na cosmologia contemporânea.",
        "Supernovas Ia e a aceleração cósmica",
        (
            "Em 1998, duas equipes independentes mediram o brilho aparente e o desvio para o vermelho "
            "de supernovas do tipo Ia em galáxias extremamente distantes, esperando detectar a "
            "desaceleração da expansão cósmica causada pela gravidade. Para surpresa geral, essas "
            "supernovas apresentaram-se sistematicamente mais fracas (mais distantes) do que o "
            "previsto. Qual descoberta fundamental resultou dessa observação?"
        ),
        [
            ("A", "A expansão do universo está se acelerando, impulsionada por um componente denominado energia escura"),
            ("B", "A velocidade da luz diminuiu pela metade nos últimos cinco bilhões de anos"),
            ("C", "As supernovas do tipo Ia não ocorrem fora da Via Láctea"),
            ("D", "A gravidade da matéria comum inverteu o sinal e passou a repelir planetas"),
            ("E", "O universo já atingiu seu tamanho máximo e parou de se expandir"),
        ],
        "A",
        "Se as explosões distantes estão mais longe do que estariam em uma expansão freada, significa que a expansão ganhou velocidade nos últimos bilhões de anos.",
        (
            "Supernovas do tipo Ia atuam como velas-padrão de luminosidade muito bem calibrada. "
            "O fato de surgirem mais tênues do que o esperado para seu redshift mostrou que o espaço "
            "se esticou mais rápido recentemente.\n\n"
            "Isso revelou a **expansão acelerada do universo**, atribuída à **energia escura** (que "
            "compõe cerca de $68\\%$ do conteúdo energético cósmico).\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'expansao_acelerada_energia_escura'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'expansao_acelerada_energia_escura', 'B': 'luz_diminuiu', 'C': 'so_via_lactea', 'D': 'gravidade_repulsiva', 'E': 'parou'}",
        "expansao_acelerada_energia_escura",
    )

    # 23 (B) — 2018 N4 Q07 — ondas-espectro-eletromagnetico-doppler (SVG)
    add_item(
        23,
        "oba:2018:Fase Única:Nível 4:Q07",
        "astronomia",
        "astronomia-ensino-medio",
        "ondas-espectro-eletromagnetico-doppler",
        "Nível 4",
        "dificil",
        "janelas_atmosfericas",
        "Leitura do gráfico de transparência atmosférica para escolher entre observatórios em solo e no espaço",
        "Interpretar as janelas de transparência atmosférica (óptica e rádio) versus faixas bloqueadas (raios X e gama).",
        "A atmosfera deixa passar luz visível e ondas de rádio, mas bloqueia quase integralmente raios gama, raios X e extremo UV.",
        "Gráfico comparativo da transparência atmosférica nas faixas de raios gama/X, UV, visível, infravermelho e rádio.",
        "Par de faixas que podem ser observadas amplamente a partir do solo e faixa que exige observatório espacial.",
        "Associar astronomia multimensageiro/multicomprimento de onda às janelas atmosféricas.",
        "Janelas da atmosfera para observar o cosmos",
        (
            "O gráfico resume a transparência da atmosfera terrestre em diferentes regiões do espectro "
            "eletromagnético. Com base nessas janelas atmosféricas, qual escolha de infraestrutura "
            "observacional é cientificamente adequada?"
        ),
        [
            ("A", "Construir telescópios de raios gama ao nível do mar, pois a atmosfera é totalmente transparente a eles"),
            ("B", "Operar telescópios ópticos e radiotelescópios em solo, mas lançar observatórios de raios X ao espaço"),
            ("C", "Colocar todos os radiotelescópios em órbita lunar porque ondas de rádio não cruzam a atmosfera"),
            ("D", "Usar apenas telescópios ópticos em solo para captar diretamente raios X de buracos negros"),
            ("E", "Evitar telescópios no visível em solo, pois o ozônio bloqueia $100\\%$ da luz visível"),
        ],
        "B",
        "Observe no gráfico quais duas barras verdes/azuis são mais altas (janelas abertas até o solo) e qual barra vermelha é quase nula (bloqueada).",
        (
            "A atmosfera terrestre possui duas grandes janelas de transparência: a **janela óptica** "
            "(luz visível) e a **janela de rádio**, permitindo que grandes telescópios ópticos e "
            "radiotelescópios operem com sucesso a partir do solo.\n\n"
            "Já os **raios X** e **raios gama** são absorvidos nas altas camadas atmosféricas, "
            "exigindo telescópios espaciais como o *Chandra* e o *Fermi*.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'optico_radio_solo_raiosx_espaco'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'gama_solo', 'B': 'optico_radio_solo_raiosx_espaco', 'C': 'radio_lua', 'D': 'optico_raiosx', 'E': 'visivel_bloqueado'}",
        "optico_radio_solo_raiosx_espaco",
        figure=QuestionFigure(
            url="/figures/oba-b10-23-janelas-atmosfericas.svg",
            alt="Gráfico de barras mostrando baixa transparência atmosférica em raios gama/X e UV, transparência parcial no infravermelho e janelas amplas no visível e em rádio.",
            caption="Transparência atmosférica nas principais faixas do espectro eletromagnético.",
        ),
        figure_archetype="janelas_atmosfericas",
    )

    # 24 (C) — 2018 N4 Q08 — calor-magnetismo-manchas-solares
    add_item(
        24,
        "oba:2018:Fase Única:Nível 4:Q08",
        "astronomia",
        "astronomia-ensino-medio",
        "calor-magnetismo-manchas-solares",
        "Nível 4",
        "medio",
        "dinamo_rotacao_solar",
        "Rotação diferencial do plasma solar evidenciada pelo deslocamento de manchas em diferentes latitudes",
        "Explicar a rotação diferencial do Sol e sua relação com o estado físico de plasma e o dínamo magnético.",
        "Por ser fluido (plasma), o equador solar completa uma volta em ~25 dias enquanto altas latitudes levam ~35 dias.",
        "Acompanhamento telescópico de manchas perto do equador solar (~25 dias) e em altas latitudes (~35 dias).",
        "Propriedade física do Sol demonstrada por essa diferença de períodos de rotação.",
        "Explorar rotação diferencial solar em vez de temperatura ou tempestades geomagnéticas.",
        "O equador do Sol gira mais depressa que os polos",
        (
            "Ao monitorar o deslocamento aparente de grupos de manchas solares, astrônomos verificam "
            "que regiões próximas ao equador do Sol completam uma rotação em cerca de $25\\,\\text{dias}$, "
            "enquanto regiões em latitudes elevadas (próximas aos polos) levam cerca de $35\\,\\text{dias}$. "
            "O que essa chamada **rotação diferencial** comprova sobre a natureza física do Sol?"
        ),
        [
            ("A", "O Sol possui crosta sólida rochosa que se quebra todo mês em placas rígidas"),
            ("B", "A gravidade solar é dez vezes mais forte nos polos do que no equador"),
            ("C", "O Sol não é um corpo rígido, mas uma esfera fluida de plasma cujo movimento retorce campos magnéticos"),
            ("D", "As manchas solares são nuvens de poeira terrestre passando diante do disco solar"),
            ("E", "A metade norte do Sol gira no sentido horário e a metade sul gira no sentido anti-horário"),
        ],
        "C",
        "Em um corpo sólido rígido (como a crosta da Terra), todas as latitudes completam uma volta no mesmo tempo ($24\\,\\text{h}$).",
        (
            "Apenas corpos fluidos (gasosos ou de **plasma**, como o Sol e os planetas gigantes) podem "
            "apresentar **rotação diferencial**, com velocidades angulares distintas conforme a latitude.\n\n"
            "No Sol, essa rotação mais rápida no equador estica e retorce as linhas de campo magnético "
            "internas, alimentando o dínamo solar e o ciclo de manchas.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'esfera_fluida_plasma_torce_magnetismo'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'crosta_solida', 'B': 'gravidade_polos', 'C': 'esfera_fluida_plasma_torce_magnetismo', 'D': 'poeira_terrestre', 'E': 'sentidos_opostos'}",
        "esfera_fluida_plasma_torce_magnetismo",
    )

    # 25 (D) — 2018 N4 Q09 — evolucao-estelar-estagios-finais
    add_item(
        25,
        "oba:2018:Fase Única:Nível 4:Q09",
        "astronomia",
        "astronomia-ensino-medio",
        "evolucao-estelar-estagios-finais",
        "Nível 4",
        "dificil",
        "pulsares_estrelas_neutrons",
        "Mecanismo de farol cósmico dos pulsares descobertos por Jocelyn Bell Burnell",
        "Explicar a emissão periódica de pulsos de rádio de um pulsar pela rotação rápida de uma estrela de nêutrons.",
        "Conservação do momento angular acelera a rotação durante o colapso; feixes nos polos magnéticos varrem a Terra periodicamente.",
        "Detecção de pulsos de rádio extremamente regulares a cada 0,033 s na Nebulosa do Caranguejo.",
        "Natureza física do objeto que produz esses pulsos ultrarregulares.",
        "Abordar estrelas de nêutrons e efeito farol dos pulsares.",
        "Pulsares: os faróis rotativos das supernovas",
        (
            "No coração da Nebulosa do Caranguejo — remanescente de uma supernova observada em 1054 — "
            "existe um **pulsar** que envia à Terra pulsos eletromagnéticos rigorosamente periódicos "
            "a cada $0{,}033\\,\\text{segundo}$ ($30$ vezes por segundo). Qual objeto astrofísico e "
            "qual mecanismo explicam essa regularidade impressionante?"
        ),
        [
            ("A", "Um planeta gigante gasoso refletindo flashes de relâmpagos de sua atmosfera"),
            ("B", "Uma estrela anã vermelha expandindo e encolhendo trinta vezes por segundo"),
            ("C", "Um cometa metálico colidindo repetidamente com nuvens de hidrogênio"),
            ("D", "Uma estrela de nêutrons em rotação ultrarrápida cujos feixes magnéticos varrem a Terra como um farol"),
            ("E", "Um buraco negro que emite luz visível direta de seu interior em intervalos fixos"),
        ],
        "D",
        "Apenas um objeto minúsculo (~$20\\,\\text{km}$ de diâmetro) e extremamente denso consegue girar $30$ vezes por segundo sem se despedaçar pela força centrífuga.",
        (
            "Um **pulsar** é uma **estrela de nêutrons** altamente magnetizada resultante do colapso "
            "de uma estrela massiva em supernova. Pela conservação do momento angular, ao encolher para "
            "cerca de $20\\,\\text{km}$ de diâmetro, sua rotação acelera dramaticamente.\n\n"
            "Feixes de radiação emitidos pelos polos magnéticos (desalinhados do eixo de rotação) "
            "varrem o espaço periodicamente como o facho de um farol.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'estrela_neutrons_efeito_farol'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'planeta', 'B': 'ana_vermelha', 'C': 'cometa', 'D': 'estrela_neutrons_efeito_farol', 'E': 'buraco_negro'}",
        "estrela_neutrons_efeito_farol",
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
