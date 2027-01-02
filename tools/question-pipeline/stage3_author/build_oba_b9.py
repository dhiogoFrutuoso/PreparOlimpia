"""Construtor do lote oba_b9 (25 questões autorais OBA 2019 Nível 3 e Nível 4)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "oba_b9"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["oba_espacial"]

    # 1. Excentricidade de uma elipse (oba-b9-04-excentricidade-elipse.svg)
    svg1 = EditorialSvg(520, 260, "Elipse orbital com centro O, foco F, distância focal c e semieixo maior a", bg=th["space_top"])
    cx, cy = 260, 138
    a_px, b_px, c_px = 180, 100, 108  # e = 108/180 = 0.6
    svg1.ellipse(cx, cy, a_px, b_px, fill="none", stroke=th["orbit"], stroke_width=2.2)
    # Eixo maior tracejado
    svg1.line(cx - a_px, cy, cx + a_px, cy, stroke=th["muted_light"], stroke_width=1.3, dash="5,4")
    # Centro O e Foco F
    svg1.circle(cx, cy, 4.5, fill=th["ink_light"], stroke="none")
    svg1.text(cx, cy + 20, "O", fill=th["ink_light"], size=13, weight=700)
    svg1.circle(cx - c_px, cy, 13, fill=th["sun_core"], stroke=th["sun_mid"], stroke_width=2)
    svg1.text(cx - c_px, cy + 30, "F (Sol)", fill=th["sun_core"], size=12, weight=700)
    # Cotas de c (entre F e O) e a (entre O e afélio)
    svg1.line(cx - c_px, cy - 30, cx, cy - 30, stroke=th["sun_mid"], stroke_width=2.2)
    svg1.text(cx - c_px / 2, cy - 38, "c = 3 UA", fill=th["sun_core"], size=13, weight=700)
    svg1.line(cx, cy - 55, cx + a_px, cy - 55, stroke="#38bdf8", stroke_width=2.2)
    svg1.text(cx + a_px / 2, cy - 63, "a = 5 UA", fill="#7dd3fc", size=13, weight=700)
    svg1.text(260, 24, "Órbita elíptica de um cometa periódico", fill=th["ink_light"], size=13, weight=700)
    (FIGURES_DIR / "oba-b9-04-excentricidade-elipse.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Precessão do eixo terrestre (oba-b9-13-precessao-equinocios.svg)
    svg2 = EditorialSvg(520, 280, "Cone de precessão do eixo de rotação terrestre apontando para diferentes estrelas ao longo de 25800 anos", bg=th["space_top"])
    ex, ey = 260, 200
    # Cone superior
    svg2.ellipse(ex, 78, 92, 24, fill="none", stroke=th["sun_mid"], stroke_width=2, dash="5,4")
    svg2.line(ex, ey, ex - 92, 78, stroke=th["orbit"], stroke_width=1.8)
    svg2.line(ex, ey, ex + 92, 78, stroke=th["orbit"], stroke_width=1.8)
    svg2.line(ex, ey + 45, ex, 50, stroke=th["muted_light"], stroke_width=1.3, dash="4,4")
    # Globo terrestre no vértice
    svg2.circle(ex, ey, 28, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    # Estrelas no círculo de precessão
    svg2.circle(ex - 92, 78, 5, fill=th["sun_core"], stroke="none")
    svg2.text(ex - 110, 62, "Polaris (atual)", fill=th["sun_core"], size=12, weight=700, anchor="end")
    svg2.circle(ex + 92, 78, 5, fill="#7dd3fc", stroke="none")
    svg2.text(ex + 108, 62, "Vega (~14.000 d.C.)", fill="#7dd3fc", size=12, weight=700, anchor="start")
    svg2.text(ex, 28, "Ciclo de precessão ≈ 25.800 anos", fill=th["ink_light"], size=13, weight=700)
    svg2.text(ex, 258, "Eixo inclinado a 23,5° em relação à eclíptica", fill=th["muted_light"], size=12, weight=600)
    (FIGURES_DIR / "oba-b9-13-precessao-equinocios.svg").write_text(svg2.render(), encoding="utf-8")

    # 3. Curva de radiação de corpo negro — Lei de Wien (oba-b9-19-curva-planck-wien.svg)
    svg3 = EditorialSvg(520, 270, "Curva de intensidade espectral de uma estrela com pico em 0,29 micrômetro", bg=th["space_top"])
    ox, oy = 75, 220
    # Eixos
    svg3.line(ox, oy, 480, oy, stroke=th["ink_light"], stroke_width=2)
    svg3.line(ox, oy, ox, 35, stroke=th["ink_light"], stroke_width=2)
    svg3.text(280, 254, "Comprimento de onda λ (μm)", fill=th["ink_light"], size=12, weight=700)
    svg3.text(32, 130, "I(λ)", fill=th["ink_light"], size=13, weight=700)
    # Curva suave (pico em x=195, y=68)
    svg3.path(
        "M 95,220 C 125,216 155,70 195,68 C 240,66 290,175 460,214",
        fill="none",
        stroke="#38bdf8",
        stroke_width=3,
    )
    # Linha tracejada vertical no pico
    svg3.line(195, 68, 195, oy, stroke=th["sun_mid"], stroke_width=1.8, dash="5,4")
    svg3.circle(195, 68, 5, fill=th["sun_core"], stroke="none")
    svg3.text(195, 238, "0,29", fill=th["sun_core"], size=12, weight=700)
    svg3.text(275, 56, "Pico espectral λ_máx = 0,29 μm", fill=th["sun_core"], size=12, weight=700, anchor="start")
    (FIGURES_DIR / "oba-b9-19-curva-planck-wien.svg").write_text(svg3.render(), encoding="utf-8")

    # 4. Velocidade orbital circular em dois raios (oba-b9-25-velocidade-orbital-altitude.svg)
    svg4 = EditorialSvg(520, 270, "Dois satélites em órbitas circulares concêntricas de raios R e 4R", bg=th["space_top"])
    px, py = 220, 140
    svg4.circle(px, py, 108, fill="none", stroke=th["orbit"], stroke_width=2, dash="6,4")
    svg4.circle(px, py, 44, fill="none", stroke="#38bdf8", stroke_width=2)
    svg4.circle(px, py, 16, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    svg4.text(px, py + 4, "P", fill=th["ink_light"], size=12, weight=700)
    # Satélite S1 em (px+44, py) e S2 em (px+108, py)
    svg4.circle(px + 44, py, 6, fill="#38bdf8", stroke=th["ink_light"], stroke_width=1.5)
    svg4.circle(px + 108, py, 6, fill=th["sun_core"], stroke=th["ink_light"], stroke_width=1.5)
    svg4.text(px + 68, py - 12, "S₁ (raio r)", fill="#7dd3fc", size=12, weight=700, anchor="start")
    svg4.text(px + 122, py + 4, "S₂ (raio 4r)", fill=th["sun_core"], size=12, weight=700, anchor="start")
    svg4.text(260, 22, "Órbitas circulares concêntricas em torno de um planeta P", fill=th["ink_light"], size=13, weight=700)
    (FIGURES_DIR / "oba-b9-25-velocidade-orbital-altitude.svg").write_text(svg4.render(), encoding="utf-8")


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

    # 01 (A) — N3 Q01 — coordenadas-solsticios-equinocios-mares
    add_item(
        1,
        "oba:2019:Fase Única:Nível 3:Q01",
        "astronomia",
        "astronomia-aprofundamento",
        "coordenadas-solsticios-equinocios-mares",
        "Nível 3",
        "medio",
        "geografia_astronomica",
        "Expedição científica na Noruega observando o Sol da Meia-Noite em junho",
        "Relacionar a obliquidade da eclíptica (23,5°) à latitude dos círculos polares e ao fenômeno do Sol da Meia-Noite.",
        "Latitude dos círculos polares vale 90° - 23,5° = 66,5°, limite onde ocorre dia contínuo de 24h no solstício.",
        "Cidade situada acima do Círculo Polar Ártico durante o solstício de junho.",
        "Latitude aproximada do Círculo Polar Ártico e causa astronômica do Sol da Meia-Noite.",
        "Explorar o Sol da Meia-Noite em latitude extrema.",
        "O Sol da Meia-Noite na latitude polar",
        (
            "Em junho, pesquisadores instalados em Tromsø, na Noruega (acima do Círculo Polar Ártico), "
            "registram o chamado **Sol da Meia-Noite**, quando o disco solar contorna o horizonte sem "
            "se pôr durante $24\\,\\text{horas}$ seguidas. Sabendo que o eixo de rotação terrestre é "
            "inclinado cerca de $23{,}5^\\circ$, a partir de qual latitude norte esse fenômeno passa "
            "a ocorrer?"
        ),
        [
            ("A", "$66{,}5^\\circ\\,\\text{N}$, pois $90^\\circ - 23{,}5^\\circ = 66{,}5^\\circ$"),
            ("B", "$23{,}5^\\circ\\,\\text{N}$, exatamente sobre o Trópico de Câncer"),
            ("C", "$45{,}0^\\circ\\,\\text{N}$, no ponto médio entre o Equador e o Polo"),
            ("D", "$78{,}5^\\circ\\,\\text{N}$, apenas no oceano congelado próximo ao polo"),
            ("E", "$0^\\circ$, pois o dia dura $24\\,\\text{horas}$ apenas na linha equatorial"),
        ],
        "A",
        "Subtraia a inclinação axial ($23{,}5^\\circ$) dos $90^\\circ$ do polo geográfico para achar o paralelo do círculo polar.",
        (
            "Como o eixo terrestre apresenta obliquidade de $23{,}5^\\circ$, no solstício de junho toda "
            "a calota compreendida entre o Polo Norte ($90^\\circ\\,\\text{N}$) e o paralelo "
            "$90^\\circ - 23{,}5^\\circ = 66{,}5^\\circ\\,\\text{N}$ (Círculo Polar Ártico) permanece "
            "voltada para o Sol durante uma rotação completa.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = round(90.0 - 23.5, 1)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 66.5, 'B': 23.5, 'C': 45.0, 'D': 78.5, 'E': 0.0}",
        "66.5",
    )

    # 02 (B) — N3 Q02 — origem-astronomia-e-universo
    add_item(
        2,
        "oba:2019:Fase Única:Nível 3:Q02",
        "astronomia",
        "astronomia-aprofundamento",
        "origem-astronomia-e-universo",
        "Nível 3",
        "facil",
        "historia_da_astronomia",
        "Descoberta dos quatro satélites galileanos de Júpiter com luneta em 1610",
        "Reconhecer o impacto histórico das observações de Galileu Galilei contra o geocentrismo estrito.",
        "Observar luas orbitando Júpiter refutou a tese aristotélica de que todo astro gira em torno da Terra.",
        "Anotações de Galileu em 1610 mostrando quatro pontos luminosos mudando de lado em torno de Júpiter.",
        "Conclusão revolucionária extraída diretamente dessa descoberta observacional.",
        "Focar nas luas de Júpiter e na derrubada do dogma geocêntrico único.",
        "As quatro luas vistas pela luneta de 1610",
        (
            "Em janeiro de 1610, ao apontar uma luneta artesanal para Júpiter durante várias noites "
            "consecutivas, Galileu Galilei desenhou quatro pequenos astros alinhados que mudavam "
            "regularmente de posição de um lado para o outro do planeta (hoje conhecidos como Io, "
            "Europa, Ganimedes e Calisto). Qual dogma da astronomia antiga essa descoberta derrubou "
            "imediatamente?"
        ),
        [
            ("A", "A hipótese de que a Terra possui formato aproximadamente esférico"),
            ("B", "A crença de que a Terra seria o único centro de movimento orbital do universo"),
            ("C", "A ideia de que os eclipses lunares são causados pela sombra terrestre"),
            ("D", "A constatação de que a Lua apresenta fases ao longo de um mês"),
            ("E", "A existência de constelações visíveis apenas no hemisfério sul"),
        ],
        "B",
        "Pense no modelo geocêntrico clássico: nele, absolutamente todos os corpos celestes deveriam orbitar a Terra.",
        (
            "Ao demonstrar que quatro satélites naturais orbitavam Júpiter, Galileu apresentou prova "
            "observacional direta de que existiam outros centros de órbita no cosmos além da Terra.\n\n"
            "Isso enfraqueceu decisivamente o modelo geocêntrico estrito e fortaleceu a aceitação do "
            "heliocentrismo copernicano.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'terra_nao_unico_centro_orbital'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'esferica', 'B': 'terra_nao_unico_centro_orbital', 'C': 'eclipse', 'D': 'fases', 'E': 'constelacoes'}",
        "terra_nao_unico_centro_orbital",
    )

    # 03 (C) — N3 Q03 — elementos-quimicos-fenomenos
    add_item(
        3,
        "oba:2019:Fase Única:Nível 3:Q03",
        "astronomia",
        "astronomia-aprofundamento",
        "elementos-quimicos-fenomenos",
        "Nível 3",
        "medio",
        "astroquimica_espectros",
        "Identificação química de atmosferas estelares por meio de linhas espectrais",
        "Compreender como a espectroscopia identifica elementos químicos em estrelas distantes.",
        "Cada elemento químico absorve e emite comprimentos de onda únicos, formando uma assinatura espectral.",
        "Impossibilidade de coletar amostras físicas de estrelas a centenas de anos-luz.",
        "Método científico utilizado pelos astrônomos para descobrir a composição química estelar.",
        "Relacionar linhas espectrais à identidade atômica única de cada elemento.",
        "Assinaturas químicas na luz das estrelas",
        (
            "Nenhuma sonda jamais coletou um fragmento de uma estrela distante; ainda assim, os "
            "astrofísicos determinam com precisão quais elementos químicos existem em suas fotosferas "
            "(como hidrogênio, hélio, cálcio e ferro). Qual propriedade física da matéria torna essa "
            "identificação à distância possível?"
        ),
        [
            ("A", "Cada elemento químico reflete exatamente a mesma cor branca sob luz estelar"),
            ("B", "Os átomos de cada elemento emitem ondas sonoras que viajam pelo espaço vazio"),
            ("C", "Cada elemento químico produz um padrão exclusivo de linhas no espectro luminoso"),
            ("D", "Elementos mais pesados sempre giram mais devagar e deixam de emitir luz"),
            ("E", "A gravidade de cada elemento químico muda o formato geométrico do disco estelar"),
        ],
        "C",
        "Cada espécie atômica possui níveis de energia próprios, absorvendo e emitindo fótons em comprimentos de onda específicos.",
        (
            "Quando a luz de uma estrela passa por um espectrógrafo, surgem linhas escuras de absorção "
            "(ou claras de emissão) em comprimentos de onda bem definidos.\n\n"
            "Como cada elemento químico possui uma configuração eletrônica única, seu conjunto de linhas "
            "funciona como uma impressão digital atômica comparável a padrões de laboratório.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'padrao_exclusivo_linhas_espectrais'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'branca', 'B': 'som', 'C': 'padrao_exclusivo_linhas_espectrais', 'D': 'giram', 'E': 'disco'}",
        "padrao_exclusivo_linhas_espectrais",
    )

    # 04 (D) — N3 Q04 — leis-de-kepler (SVG)
    add_item(
        4,
        "oba:2019:Fase Única:Nível 3:Q04",
        "astronomia",
        "astronomia-aprofundamento",
        "leis-de-kepler",
        "Nível 3",
        "medio",
        "geometria_orbital",
        "Cálculo da excentricidade de um cometa a partir da distância focal c e do semieixo maior a",
        "Calcular a excentricidade orbital e = c / a e interpretar o achatamento da elipse.",
        "Excentricidade e = c / a varia entre 0 (círculo) e 1 (elipse extremamente alongada).",
        "Diagrama de órbita cometária com c = 3 UA e semieixo maior a = 5 UA.",
        "Valor numérico da excentricidade orbital do cometa.",
        "Combinar leitura geométrica de c e a no diagrama com cálculo direto de e.",
        "Medindo o alongamento da órbita de um cometa",
        (
            "A figura representa a órbita elíptica de um cometa periódico, indicando o centro geométrico "
            "$O$, o foco $F$ ocupado pelo Sol, a distância focal $c = 3\\,\\text{UA}$ e o semieixo maior "
            "$a = 5\\,\\text{UA}$. Sabendo que a excentricidade de uma elipse é definida pela razão "
            "$e = \\dfrac{c}{a}$, qual é a excentricidade dessa órbita?"
        ),
        [
            ("A", "$0{,}20$"),
            ("B", "$0{,}40$"),
            ("C", "$1{,}67$"),
            ("D", "$0{,}60$"),
            ("E", "$0{,}80$"),
        ],
        "D",
        "Divida diretamente a distância focal $c$ pelo semieixo maior $a$; para qualquer elipse fechada, o resultado fica entre $0$ e $1$.",
        (
            "Aplicando a definição de excentricidade:\n"
            "$$e = \\frac{c}{a} = \\frac{3\\,\\text{UA}}{5\\,\\text{UA}} = 0{,}60.$$\n\n"
            "Esse valor é bem maior que o da Terra ($e \\approx 0{,}017$), confirmando uma trajetória "
            "bastante alongada típica de cometas.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = round(3 / 5, 2)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 0.2, 'B': 0.4, 'C': 1.67, 'D': 0.6, 'E': 0.8}",
        "0.6",
        figure=QuestionFigure(
            url="/figures/oba-b9-04-excentricidade-elipse.svg",
            alt="Elipse orbital com o Sol no foco F a 3 UA do centro O e semieixo maior a igual a 5 UA.",
            caption="Parâmetros geométricos c = 3 UA e a = 5 UA da órbita de um cometa.",
        ),
        figure_archetype="excentricidade_elipse",
    )

    # 05 (E) — N3 Q05 — gravitacao-forca-peso
    add_item(
        5,
        "oba:2019:Fase Única:Nível 3:Q05",
        "astronomia",
        "astronomia-aprofundamento",
        "gravitacao-forca-peso",
        "Nível 3",
        "medio",
        "metrologia_lunar",
        "Uso de balança de dois pratos na superfície lunar para distinguir massa e peso",
        "Diferenciar o funcionamento de uma balança de braços iguais (comparação de massas) de um dinamômetro em outro astro.",
        "Na balança de dois pratos, a gravidade local g multiplica ambos os lados (m1*g = m2*g) e se cancela.",
        "Amostra de rocha de 12 kg equilibrada por massas-padrão em balança de dois pratos levada à Lua (g_Lua = g_Terra / 6).",
        "Massa-padrão necessária no outro prato para manter a balança equilibrada na Lua.",
        "Usar balança de pratos na Lua para testar a distinção conceitual entre massa e peso.",
        "Balança de dois pratos em missão lunar",
        (
            "Em um laboratório na Terra, uma amostra de basalto de $12\\,\\text{kg}$ é equilibrada em "
            "uma balança mecânica clássica de dois pratos usando blocos-padrão de metal que somam "
            "$12\\,\\text{kg}$. Se esse mesmo conjunto (balança, amostra e blocos-padrão) for levado "
            "à superfície da Lua, onde a gravidade vale cerca de $1/6$ da terrestre, qual massa de "
            "blocos-padrão será necessária no segundo prato para manter o travessão nivelado?"
        ),
        [
            ("A", "$2\\,\\text{kg}$, pois o peso da rocha diminuiu seis vezes"),
            ("B", "$72\\,\\text{kg}$, para compensar a gravidade lunar mais fraca"),
            ("C", "$6\\,\\text{kg}$, correspondente à média entre Terra e Lua"),
            ("D", "$0\\,\\text{kg}$, pois objetos não possuem peso na Lua"),
            ("E", "$12\\,\\text{kg}$, pois a gravidade menor reduz igualmente o peso nos dois pratos"),
        ],
        "E",
        "Na balança de dois pratos, o equilíbrio ocorre quando $m_{\\text{rocha}} g_{\\text{Lua}} = m_{\\text{padrão}} g_{\\text{Lua}}$.",
        (
            "Em uma balança de braços iguais, a condição de equilíbrio na Lua é:\n"
            "$$m_{\\text{rocha}} \\cdot g_{\\text{Lua}} = m_{\\text{padrão}} \\cdot g_{\\text{Lua}}.$$\n\n"
            "Como $g_{\\text{Lua}} \\neq 0$ aparece nos dois membros, ela se cancela, restando "
            "$m_{\\text{padrão}} = m_{\\text{rocha}} = 12\\,\\text{kg}$.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 12\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 2, 'B': 72, 'C': 6, 'D': 0, 'E': 12}",
        "12",
    )

    # 06 (B) — N3 Q06 — brilho-fluxo-magnitude-luminosidade
    add_item(
        6,
        "oba:2019:Fase Única:Nível 3:Q06",
        "astronomia",
        "astronomia-aprofundamento",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 3",
        "dificil",
        "fotometria_transito_exoplanetas",
        "Detecção de exoplanetas pela queda periódica do fluxo estelar (curva de luz de trânsito)",
        "Relacionar a profundidade de um trânsito fotométrico à razão entre as áreas do planeta e da estrela.",
        "Quando um planeta de raio R_p cruza o disco de uma estrela de raio R_e, bloqueia fração (R_p / R_e)² do fluxo.",
        "Planeta cujo raio equivale a 1/10 do raio da estrela hospedeira cruzando diante do disco estelar.",
        "Queda percentual no fluxo luminoso registrado pelo telescópio espacial durante o trânsito.",
        "Aplicar fotometria de trânsitos exoplanetários (Kepler/TESS) no Nível 3.",
        "Queda de brilho no trânsito de um exoplaneta",
        (
            "Telescópios espaciais como o *TESS* descobrem exoplanetas medindo pequenas quedas "
            "periódicas no fluxo luminoso de uma estrela quando um planeta passa exatamente à frente "
            "de seu disco (método do trânsito). Se um gigante gasoso com raio igual a $\\dfrac{1}{10}$ "
            "do raio de sua estrela cruza o disco estelar, que porcentagem da área luminosa da estrela "
            "ele bloqueia durante o trânsito?"
        ),
        [
            ("A", "$10\\%$"),
            ("B", "$1\\%$"),
            ("C", "$0{,}1\\%$"),
            ("D", "$20\\%$"),
            ("E", "$5\\%$"),
        ],
        "B",
        "A área de um disco circular cresce com o quadrado do raio ($A = \\pi R^2$); calcule $(1/10)^2$ e converta em porcentagem.",
        (
            "A fração da luz bloqueada equivale à razão entre a área circular do planeta e a área "
            "do disco estelar:\n"
            "$$\\frac{\\Delta F}{F} = \\frac{\\pi R_p^2}{\\pi R_e^2} = \\left(\\frac{1}{10}\\right)^2 = \\frac{1}{100} = 1\\%.$$\n\n"
            "Mesmo um planeta gigante do tamanho de Júpiter bloqueia cerca de apenas $1\\%$ da luz de "
            "uma estrela como o Sol.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = round(100 * (1/10)**2, 2)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 10, 'B': 1, 'C': 0.1, 'D': 20, 'E': 5}",
        "1.0",
    )

    # 07 (C) — N3 Q07 — unidades-de-distancia
    add_item(
        7,
        "oba:2019:Fase Única:Nível 3:Q07",
        "astronomia",
        "astronomia-aprofundamento",
        "unidades-de-distancia",
        "Nível 3",
        "medio",
        "navegacao_interplanetaria",
        "Cálculo do tempo de cruzeiro em dias de uma sonda viajando a velocidade constante no espaço",
        "Converter distância espacial em quilômetros e velocidade em km/s para tempo de viagem em dias.",
        "Uso de Δt = d / v seguido da conversão de segundos para dias (1 dia = 86 400 s).",
        "Trecho retilíneo de 86 400 000 km percorrido por uma sonda a 20 km/s.",
        "Duração exata desse trecho de viagem expressa em dias terrestres.",
        "Usar tempo de viagem de sonda mecânica em dias em vez de tempo-luz.",
        "Dias de cruzeiro de uma sonda espacial",
        (
            "Em um trecho de cruzeiro interplanetário, uma sonda automática mantém velocidade média "
            "constante de $20\\,\\text{km/s}$ ao longo de $86\\,400\\,000\\,\\text{km}$. Sabendo que "
            "$1\\,\\text{dia}$ terrestre possui exatamente $86\\,400\\,\\text{segundos}$, quantos dias "
            "a sonda leva para completar esse percurso?"
        ),
        [
            ("A", "$20\\,\\text{dias}$"),
            ("B", "$40\\,\\text{dias}$"),
            ("C", "$50\\,\\text{dias}$"),
            ("D", "$100\\,\\text{dias}$"),
            ("E", "$25\\,\\text{dias}$"),
        ],
        "C",
        "Divida a distância pela velocidade para obter o tempo em segundos e, depois, divida por $86\\,400$.",
        (
            "O tempo total de deslocamento em segundos é:\n"
            "$$\\Delta t = \\frac{86\\,400\\,000\\,\\text{km}}{20\\,\\text{km/s}} = 4\\,320\\,000\\,\\text{s}.$$\n\n"
            "Convertendo para dias:\n"
            "$$\\frac{4\\,320\\,000}{86\\,400} = 50\\,\\text{dias}.$$\n\n"
            "Alternativa correta: **C**."
        ),
        "t_s = 86400000 // 20\nRESULT = t_s // 86400\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 20, 'B': 40, 'C': 50, 'D': 100, 'E': 25}",
        "50",
    )

    # 08 (D) — N3 Q08 — conquista-espaco-exploracao-marte
    add_item(
        8,
        "oba:2019:Fase Única:Nível 3:Q08",
        "astronautica",
        "astronautica-aprofundamento",
        "conquista-espaco-exploracao-marte",
        "Nível 3",
        "facil",
        "geologia_marciana",
        "Variação sazonal das calotas polares de Marte observadas por sondas orbitais",
        "Identificar a composição mista de gelo de água e gelo seco (CO2 sólido) nos polos de Marte.",
        "No inverno marciano, parte do CO2 atmosférico congela sobre as calotas; no verão, sublima de volta.",
        "Imagens orbitais de Marte mostrando calotas brancas que avançam no inverno e recuam no verão.",
        "Substâncias congeladas que compõem essas calotas polares marcianas.",
        "Focar na criosfera marciana e ciclo sazonal do CO2.",
        "As calotas sazonais dos polos marcianos",
        (
            "Sondas em órbita de Marte registram que suas calotas polares brancas crescem "
            "visivelmente durante o inverno de cada hemisfério e encolhem no verão. Além de uma "
            "camada permanente de gelo de água, qual outra substância atmosférica congela e sublima "
            "sazonalmente formando grande parte dessa cobertura polar?"
        ),
        [
            ("A", "Nitrogênio líquido acumulado em lagos subterrâneos"),
            ("B", "Oxigênio sólido oriundo de florestas congeladas"),
            ("C", "Mercúrio metálico condensado por tempestades de poeira"),
            ("D", "Dióxido de carbono congelado, conhecido como gelo seco"),
            ("E", "Hélio cristalizado capturado diretamente do vento solar"),
        ],
        "D",
        "Lembre-se de qual gás constitui cerca de $95\\%$ da fina atmosfera de Marte.",
        (
            "A atmosfera marciana é composta majoritariamente por dióxido de carbono ($\\text{CO}_2$). "
            "Nas temperaturas extremas do inverno polar (abaixo de $-125\\,^\\circ\\text{C}$), cerca de "
            "um quarto do $\\text{CO}_2$ atmosférico congela diretamente em **gelo seco** sobre os polos, "
            "sublimando novamente quando chega o verão.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'gelo_seco_co2'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'n2', 'B': 'o2', 'C': 'hg', 'D': 'gelo_seco_co2', 'E': 'he'}",
        "gelo_seco_co2",
    )

    # 09 (E) — N3 Q09 — programa-espacial-brasileiro
    add_item(
        9,
        "oba:2019:Fase Única:Nível 3:Q09",
        "astronautica",
        "astronautica-aprofundamento",
        "programa-espacial-brasileiro",
        "Nível 3",
        "facil",
        "satelites_brasileiros_inpe",
        "Operação longeva do primeiro satélite brasileiro SCD-1 na rede de coleta de dados ambientais",
        "Identificar o marco histórico e a função prática do satélite brasileiro SCD-1 lançado em 1993.",
        "SCD-1 retransmite medições de centenas de plataformas ambientais automáticas (chuva, rios, temperatura).",
        "Primeiro satélite desenvolvido no Brasil (SCD-1), projetado para 1 ano e operacional por décadas.",
        "Função principal desempenhada pelo SCD-1 para a meteorologia e hidrologia brasileiras.",
        "Destacar o pioneirismo do SCD-1 em coleta de dados ambientais em vez de Alcântara.",
        "SCD-1: o pioneiro brasileiro em órbita",
        (
            "Lançado em fevereiro de 1993, o **SCD-1** (*Satélite de Coleta de Dados 1*) foi o primeiro "
            "satélite inteiramente desenvolvido no Brasil. Embora projetado inicialmente para operar "
            "por apenas um ano, bateu recordes mundiais de longevidade em órbita. Qual serviço "
            "prático esse satélite realiza ao sobrevoar o território brasileiro?"
        ),
        [
            ("A", "Fotografar crateras de Marte e retransmitir mapas de asteroides"),
            ("B", "Fornecer sinal direto de internet de banda larga para navios no Ártico"),
            ("C", "Desviar tempestades solares com bobinas supercondutoras embarcadas"),
            ("D", "Transportar cargas de suprimentos entre a Terra e estações orbitais"),
            ("E", "Retransmitir medições meteorológicas e hidrológicas de plataformas automáticas em solo"),
        ],
        "E",
        "Observe o próprio nome da sigla SCD (*Satélite de Coleta de Dados*): ele recolhe informações de estações espalhadas pelo país.",
        (
            "O SCD-1 integra o Sistema Brasileiro de Coleta de Dados Ambientais (SBCDA), recebendo "
            "transmissões de centenas de Plataformas de Coleta de Dados (PCDs) espalhadas por rios, "
            "florestas e oceanos.\n\n"
            "Essas leituras de chuva, nível de reservatórios, pressão e temperatura são retransmitidas "
            "às estações de recepção do INPE para previsão do tempo e monitoramento hidrológico.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'retransmitir_dados_plataformas_ambientais'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'marte', 'B': 'artico', 'C': 'tempestades', 'D': 'suprimentos', 'E': 'retransmitir_dados_plataformas_ambientais'}",
        "retransmitir_dados_plataformas_ambientais",
    )

    # 10 (A) — N3 Q10 — efeito-estufa-camada-ozonio
    add_item(
        10,
        "oba:2019:Fase Única:Nível 3:Q10",
        "astronautica",
        "astronautica-aprofundamento",
        "efeito-estufa-camada-ozonio",
        "Nível 3",
        "medio",
        "balanco_energetico_terrestre",
        "Retroalimentação gelo-albedo monitorada por satélites climáticos no Ártico",
        "Explicar como a redução da cobertura de gelo marinho diminui o albedo e amplifica o aquecimento.",
        "Gelo branco reflete grande fração da luz solar (alto albedo); água escura absorve mais energia.",
        "Substituição progressiva de gelo marinho claro por água oceânica escura no verão ártico.",
        "Consequência direta dessa mudança sobre a absorção de energia solar na região.",
        "Abordar albedo e retroalimentação climática via sensoriamento remoto.",
        "Albedo polar e aquecimento amplificado",
        (
            "Satélites de monitoramento climático medem o **albedo** da superfície terrestre — a fração "
            "da radiação solar refletida de volta ao espaço. Enquanto o gelo marinho coberto de neve "
            "reflete cerca de $80\\%$ da luz incidente, o oceano escuro exposto absorve mais de $90\\%$. "
            "Quando o aquecimento reduz a área de gelo no Ártico, qual efeito ocorre sobre o balanço térmico local?"
        ),
        [
            ("A", "O albedo cai, o oceano absorve mais energia solar e acelera ainda mais o degelo"),
            ("B", "O albedo sobe, refletindo mais calor e congelando rapidamente todo o oceano"),
            ("C", "A atmosfera perde todo o vapor d'água e interrompe o ciclo das chuvas globais"),
            ("D", "A radiação solar deixa de atingir o polo norte durante os meses de verão"),
            ("E", "O oceano escuro passa a refletir $100\\%$ dos raios ultravioleta de volta ao Sol"),
        ],
        "A",
        "Compare a quantidade de energia solar absorvida por uma superfície branca (gelo) com uma superfície escura (mar aberto).",
        (
            "Com menos gelo claro e mais água escura exposta, o albedo médio da região diminui. "
            "Consequentemente, a superfície passa a absorver uma fração maior da radiação solar, "
            "aquecendo a água e acelerando o derretimento restante — um mecanismo clássico de "
            "**retroalimentação positiva**.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'albedo_cai_absorve_mais_calor'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'albedo_cai_absorve_mais_calor', 'B': 'albedo_sobe', 'C': 'sem_chuva', 'D': 'sem_sol', 'E': 'reflete_100'}",
        "albedo_cai_absorve_mais_calor",
    )

    # 11 (C) — N3 Q11 — corpo-humano-no-espaco
    add_item(
        11,
        "oba:2019:Fase Única:Nível 3:Q11",
        "astronautica",
        "astronautica-aprofundamento",
        "corpo-humano-no-espaco",
        "Nível 3",
        "medio",
        "biomecanica_espacial",
        "Aumento temporário de estatura de astronautas por descompressão da coluna vertebral",
        "Explicar por que astronautas ficam alguns centímetros mais altos durante missões orbitais.",
        "Sem o peso do tronco comprimindo a coluna, os discos intervertebrais se expandem e a coluna alonga-se.",
        "Medição médica em órbita registrando ganho temporário de 3 cm a 5 cm na altura de um tripulante.",
        "Mecanismo anatômico responsável por esse crescimento temporário no espaço.",
        "Focar na descompressão dos discos intervertebrais em vez de rosto inchado.",
        "Por que astronautas ficam mais altos no espaço?",
        (
            "Exames antropométricos realizados em missões orbitais mostram que tripulantes adultos "
            "chegam a ficar entre $3\\,\\text{cm}$ e $5\\,\\text{cm}$ mais altos após algumas semanas "
            "em microgravidade, retornando à estatura original poucos dias após voltarem à Terra. "
            "Qual fenômeno anatômico explica esse ganho temporário de altura?"
        ),
        [
            ("A", "Crescimento acelerado de novas vértebras ósseas no pescoço"),
            ("B", "Alongamento definitivo dos ossos da tíbia e do fêmur por radiação cósmica"),
            ("C", "Descompressão e expansão dos discos intervertebrais na ausência de carga vertical"),
            ("D", "Inchaço das solas dos pés devido ao uso contínuo de botas magnéticas"),
            ("E", "Esticamento mecânico provocado pelos cintos de segurança durante o pouso"),
        ],
        "C",
        "Na Terra, o peso da cabeça e do tronco comprime constantemente as cartilagens entre as vértebras ao longo do dia.",
        (
            "Em solo, a gravidade exerce compressão axial contínua sobre a coluna vertebral. Em "
            "microgravidade, essa carga vertical desaparece: os **discos intervertebrais** absorvem "
            "mais fluido e se expandem, reduzindo as curvaturas naturais da coluna e aumentando a "
            "estatura em alguns centímetros.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'descompressao_discos_intervertebrais'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'novas_vertebras', 'B': 'femur', 'C': 'descompressao_discos_intervertebrais', 'D': 'pes', 'E': 'cintos'}",
        "descompressao_discos_intervertebrais",
    )

    # 12 (D) — N3 Q12 — foguetes-historicos-e-atuais
    add_item(
        12,
        "oba:2019:Fase Única:Nível 3:Q12",
        "astronautica",
        "astronautica-aprofundamento",
        "foguetes-historicos-e-atuais",
        "Nível 3",
        "medio",
        "propulsao_criogenica",
        "Uso de hidrogênio líquido e oxigênio líquido em estágios superiores de lançadores pesados",
        "Identificar o produto principal da combustão de hidrogênio líquido com oxigênio líquido em motores foguete.",
        "Reação 2 H2 + O2 -> 2 H2O libera alta energia por unidade de massa com exaustão de vapor d'água.",
        "Estágio superior criogênico abastecido com hidrogênio líquido (LH2) e oxigênio líquido (LOX).",
        "Substância que compõe o jato de exaustão desse motor.",
        "Integrar química da propulsão criogênica à engenharia de foguetes.",
        "Propulsão criogênica de hidrogênio e oxigênio",
        (
            "Estágios superiores de grandes lançadores — como os do histórico *Saturno V* e do atual "
            "*SLS* — empregam a combinação criogênica de hidrogênio líquido ($\\text{H}_2$) como "
            "combustível e oxigênio líquido ($\\text{O}_2$) como oxidante, obtendo elevadíssima "
            "eficiência propulsiva. Qual substância forma o jato de exaustão produzido nessa queima?"
        ),
        [
            ("A", "Fuligem densa de carbono sólido e enxofre"),
            ("B", "Gás cloro altamente corrosivo em estado líquido"),
            ("C", "Mistura exclusiva de metano e nitrogênio congelado"),
            ("D", "Vapor d'água ($\\text{H}_2\\text{O}$) em altíssima temperatura"),
            ("E", "Hélio radioativo gerado por fissão do oxigênio"),
        ],
        "D",
        "Escreva a reação química simples entre gás hidrogênio ($\\text{H}_2$) e gás oxigênio ($\\text{O}_2$).",
        (
            "A combustão entre hidrogênio e oxigênio obedece à equação:\n"
            "$$2\\,\\text{H}_2 + \\text{O}_2 \\longrightarrow 2\\,\\text{H}_2\\text{O} + \\text{energia}.$$\n\n"
            "Portanto, o gás expelido em altíssima velocidade pela tubeira é essencialmente **vapor "
            "d'água** superaquecido.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'vapor_de_agua'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'fuligem', 'B': 'cloro', 'C': 'metano', 'D': 'vapor_de_agua', 'E': 'helio'}",
        "vapor_de_agua",
    )

    # 13 (E) — N4 Q01 — coordenadas-solsticios-equinocios-mares (SVG)
    add_item(
        13,
        "oba:2019:Fase Única:Nível 4:Q01",
        "astronomia",
        "astronomia-ensino-medio",
        "coordenadas-solsticios-equinocios-mares",
        "Nível 4",
        "medio",
        "mecanica_rotacional_terrestre",
        "Mudança milenar da estrela polar devido à precessão do eixo terrestre",
        "Compreender a precessão dos equinócios e calcular fração do ciclo de ~25 800 anos.",
        "Torque gravitacional da Lua e do Sol sobre o bojo equatorial provoca precessão cônica em ~25 800 anos.",
        "Esquema do cone de precessão mostrando Polaris hoje e Vega no lado oposto do círculo.",
        "Intervalo aproximado de tempo para o polo celeste norte migrar de Polaris até Vega (meio ciclo).",
        "Conectar dinâmica da precessão com leitura geométrica de meio ciclo no cone.",
        "A dança lenta do eixo da Terra",
        (
            "Como ilustra o esquema, o eixo de rotação terrestre descreve lentamente um cone no espaço "
            "— movimento chamado **precessão dos equinócios** — completando uma volta inteira a cada "
            "cerca de $25\\,800\\,\\text{anos}$. Atualmente o polo celeste norte aponta próximo a "
            "*Polaris*; quando tiver percorrido metade desse círculo de precessão, apontará para a "
            "vizinhança de *Vega*. Aproximadamente quantos anos separam a época de *Polaris* da época "
            "de *Vega*?"
        ),
        [
            ("A", "$2\\,580\\,\\text{anos}$"),
            ("B", "$6\\,450\\,\\text{anos}$"),
            ("C", "$25\\,800\\,\\text{anos}$"),
            ("D", "$51\\,600\\,\\text{anos}$"),
            ("E", "$12\\,900\\,\\text{anos}$"),
        ],
        "E",
        "Polaris e Vega ocupam posições diametralmente opostas no círculo de precessão, correspondendo à metade do período total.",
        (
            "Como *Vega* situa-se no ponto oposto a *Polaris* ao longo do cone de precessão, o tempo "
            "necessário corresponde à metade de um ciclo completo:\n"
            "$$\\Delta t = \\frac{25\\,800}{2} = 12\\,900\\,\\text{anos}.$$\n\n"
            "Assim, por volta do ano $14\\,000$ d.C., *Vega* atuará como estrela polar boreal.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 25800 // 2\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 2580, 'B': 6450, 'C': 25800, 'D': 51600, 'E': 12900}",
        "12900",
        figure=QuestionFigure(
            url="/figures/oba-b9-13-precessao-equinocios.svg",
            alt="Esquema do cone de precessão do eixo terrestre com Polaris à esquerda e Vega no lado diametralmente oposto à direita.",
            caption="Movimento cônico de precessão do eixo de rotação terrestre (~25.800 anos).",
        ),
        figure_archetype="precessao_eixo",
    )

    # 14 (A) — N4 Q02 — leis-de-kepler
    add_item(
        14,
        "oba:2019:Fase Única:Nível 4:Q02",
        "astronomia",
        "astronomia-ensino-medio",
        "leis-de-kepler",
        "Nível 4",
        "medio",
        "geometria_eliptica_planetaria",
        "Cálculo da distância de periastro de um corpo menor usando semieixo maior e excentricidade",
        "Calcular o periélio r_min = a(1 - e) de uma órbita elíptica a partir de a e e.",
        "Na elipse com foco ocupado pela estrela, a menor distância vale r_min = a - c = a(1 - e).",
        "Objeto transnetuniano com semieixo maior a = 8,0 UA e excentricidade e = 0,25.",
        "Menor distância (periélio) alcançada por esse objeto em relação ao astro central.",
        "Explorar a geometria focal da Primeira Lei de Kepler via r_min = a(1 - e).",
        "Periélio de um objeto transnetuniano",
        (
            "Um objeto gelado do cinturão externo segue uma trajetória elíptica com semieixo maior "
            "$a = 8{,}0\\,\\text{UA}$ e excentricidade $e = 0{,}25$. Pela geometria da elipse com a "
            "estrela em um dos focos, a menor distância ao foco satisfaz $r_{\\text{mín}} = a(1 - e)$. "
            "Qual é essa distância mínima de aproximação?"
        ),
        [
            ("A", "$6{,}0\\,\\text{UA}$"),
            ("B", "$2{,}0\\,\\text{UA}$"),
            ("C", "$10{,}0\\,\\text{UA}$"),
            ("D", "$4{,}0\\,\\text{UA}$"),
            ("E", "$7{,}75\\,\\text{UA}$"),
        ],
        "A",
        "Calcule primeiro $1 - e = 1 - 0{,}25 = 0{,}75$ e multiplique pelo semieixo maior $a = 8{,}0\\,\\text{UA}$.",
        (
            "Substituindo $a = 8{,}0\\,\\text{UA}$ e $e = 0{,}25$ na expressão do periastro:\n"
            "$$r_{\\text{mín}} = a(1 - e) = 8{,}0 \\times (1 - 0{,}25) = 8{,}0 \\times 0{,}75 = 6{,}0\\,\\text{UA}.$$\n\n"
            "No extremo oposto (afélio), a distância máxima seria $a(1 + e) = 10{,}0\\,\\text{UA}$.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = round(8.0 * (1 - 0.25), 1)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 6.0, 'B': 2.0, 'C': 10.0, 'D': 4.0, 'E': 7.75}",
        "6.0",
    )

    # 15 (B) — N4 Q03 — gravitacao-forca-peso
    add_item(
        15,
        "oba:2019:Fase Única:Nível 4:Q03",
        "astronomia",
        "astronomia-ensino-medio",
        "gravitacao-forca-peso",
        "Nível 4",
        "medio",
        "astrofisica_massas_estelares",
        "Pesando estrelas distantes pela Terceira Lei de Kepler newtoniana",
        "Inferir a razão de massas entre duas estrelas a partir dos períodos de planetas à mesma distância.",
        "Da forma newtoniana M = 4π²r³/(GT²), para o mesmo r tem-se M ∝ 1/T².",
        "Dois planetas a mesma distância r de estrelas distintas, com períodos T_A = 400 dias e T_B = 200 dias.",
        "Quantas vezes a massa da estrela B supera a massa da estrela A.",
        "Explorar a determinação dinâmica de massas estelares pela forma newtoniana.",
        "Pesando estrelas pelos períodos de seus planetas",
        (
            "A formulação newtoniana da Terceira Lei de Kepler permite determinar a massa $M$ de uma "
            "estrela a partir do raio $r$ e do período $T$ de um planeta em órbita circular: "
            "$M = \\dfrac{4\\pi^2 r^3}{G T^2}$. Um planeta orbita a estrela $\\text{A}$ a $1\\,\\text{UA}$ "
            "com período de $400\\,\\text{dias}$; outro planeta orbita a estrela $\\text{B}$ exatamente "
            "à mesma distância de $1\\,\\text{UA}$, porém completa cada volta em $200\\,\\text{dias}$. "
            "Qual é a razão $M_B / M_A$ entre as massas dessas duas estrelas?"
        ),
        [
            ("A", "$2$"),
            ("B", "$4$"),
            ("C", "$8$"),
            ("D", "$0{,}5$"),
            ("E", "$0{,}25$"),
        ],
        "B",
        "Como o raio orbital $r$ é idêntico nos dois sistemas, a massa da estrela é inversamente proporcional a $T^2$.",
        (
            "Com $r_A = r_B$, a razão entre as massas depende apenas do inverso do quadrado dos períodos:\n"
            "$$\\frac{M_B}{M_A} = \\left(\\frac{T_A}{T_B}\\right)^2 = \\left(\\frac{400}{200}\\right)^2 = 2^2 = 4.$$\n\n"
            "Para manter um planeta à mesma distância girando no dobro da frequência, a estrela $\\text{B}$ "
            "precisa exercer atração gravitacional quatro vezes maior, tendo $4$ vezes a massa de $\\text{A}$.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = (400 // 200) ** 2\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 2, 'B': 4, 'C': 8, 'D': 0.5, 'E': 0.25}",
        "4",
    )

    # 16 (D) — N4 Q04 — brilho-fluxo-magnitude-luminosidade
    add_item(
        16,
        "oba:2019:Fase Única:Nível 4:Q04",
        "astronomia",
        "astronomia-ensino-medio",
        "brilho-fluxo-magnitude-luminosidade",
        "Nível 4",
        "dificil",
        "meio_interestelar",
        "Efeito da poeira interestelar sobre o brilho e a cor aparente das estrelas (extinção e avermelhamento)",
        "Compreender como grãos de poeira interestelar espalham preferencialmente luz azul, atenuando e avermelhando estrelas.",
        "Espalhamento seletivo por poeira remove mais fótons de curto comprimento de onda (azul), deixando passar mais vermelho e infravermelho.",
        "Observação de estrelas situadas atrás de uma nuvem densa de poeira no plano da Via Láctea.",
        "Duplo efeito fotométrico produzido por essa poeira sobre a luz estelar que chega aos telescópios.",
        "Abordar extinção e avermelhamento interestelar em vez de módulo de distância.",
        "Extinção e avermelhamento pela poeira cósmica",
        (
            "Quando a luz de uma estrela distante atravessa uma nuvem densa de poeira interestelar no "
            "disco da Via Láctea, os grãos microscópicos absorvem e espalham com muito mais eficiência "
            "os comprimentos de onda curtos (azul) do que os comprimentos de onda longos (vermelho e "
            "infravermelho). Como essa estrela aparece nos detectores ópticos na Terra?"
        ),
        [
            ("A", "Mais brilhante e deslocada para tons violetas intensos"),
            ("B", "Com o mesmo brilho original, porém piscando em intervalos regulares"),
            ("C", "Mais brilhante e mais avermelhada por amplificação térmica da nuvem"),
            ("D", "Mais fraca (maior magnitude aparente) e com tonalidade mais avermelhada"),
            ("E", "Totalmente inalterada no visível, perdendo apenas suas emissões de rádio"),
        ],
        "D",
        "A poeira bloqueia parte da luz (enfraquecendo o brilho) e filtra mais fortemente o azul do que o vermelho — efeito semelhante ao pôr do sol.",
        (
            "A passagem pela poeira cósmica reduz o fluxo total que chega ao telescópio — fenômeno "
            "chamado **extinção interestelar**, que aumenta o valor numérico da magnitude aparente.\n\n"
            "Além disso, como a luz azul é mais espalhada que a vermelha, a fração transmitida fica "
            "enriquecida em tons avermelhados (**avermelhamento interestelar**). Por isso, telescópios "
            "infravermelhos enxergam melhor através dessas nuvens.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'mais_fraca_e_avermelhada'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'brilhante_violeta', 'B': 'piscando', 'C': 'brilhante_vermelha', 'D': 'mais_fraca_e_avermelhada', 'E': 'inalterada'}",
        "mais_fraca_e_avermelhada",
    )

    # 17 (E) — N4 Q05 — unidades-de-distancia
    add_item(
        17,
        "oba:2019:Fase Única:Nível 4:Q05",
        "astronomia",
        "astronomia-ensino-medio",
        "unidades-de-distancia",
        "Nível 4",
        "facil",
        "astrometria_angular",
        "Estimativa do diâmetro angular de um asteroide próximo em radianos",
        "Aplicar a aproximação de pequenos ângulos θ = D / d em observações telescópicas.",
        "Para D << d, o tamanho angular em radianos é dado diretamente por θ = D / d.",
        "Asteroide de diâmetro linear D = 60 km passando a d = 300 000 km de distância.",
        "Diâmetro angular aparente θ expresso em notação científica (radianos).",
        "Abordar tamanho angular em radianos em vez de paralaxe ou ano-luz.",
        "Diâmetro angular de um asteroide em passagem",
        (
            "Para ângulos muito pequenos, o diâmetro angular $\\theta$ (em radianos) de um astro de "
            "diâmetro físico $D$ observado à distância $d$ é bem aproximado por $\\theta = \\dfrac{D}{d}$. "
            "Se um asteroide de diâmetro $D = 60\\,\\text{km}$ passa a $d = 300\\,000\\,\\text{km}$ "
            "de um telescópio, qual é o seu diâmetro angular aparente em radianos?"
        ),
        [
            ("A", "$5{,}0 \\times 10^{-3}\\,\\text{rad}$"),
            ("B", "$2{,}0 \\times 10^{-3}\\,\\text{rad}$"),
            ("C", "$1{,}8 \\times 10^{-4}\\,\\text{rad}$"),
            ("D", "$5{,}0 \\times 10^{-4}\\,\\text{rad}$"),
            ("E", "$2{,}0 \\times 10^{-4}\\,\\text{rad}$"),
        ],
        "E",
        "Escreva $60 = 6 \\times 10^1$ e $300\\,000 = 3 \\times 10^5$, e efetue a divisão em notação científica.",
        (
            "Aplicando a aproximação para pequenos ângulos:\n"
            "$$\\theta = \\frac{60\\,\\text{km}}{300\\,000\\,\\text{km}} = \\frac{6 \\times 10^1}{3 \\times 10^5} = 2{,}0 \\times 10^{-4}\\,\\text{rad}.$$\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = round(60 / 300000, 6)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 5e-3, 'B': 2e-3, 'C': 1.8e-4, 'D': 5e-4, 'E': 2e-4}",
        "0.0002",
    )

    # 18 (A) — N4 Q06 — lei-de-hubble
    add_item(
        18,
        "oba:2019:Fase Única:Nível 4:Q06",
        "astronomia",
        "astronomia-ensino-medio",
        "lei-de-hubble",
        "Nível 4",
        "dificil",
        "cosmologia_grupo_local",
        "Por que a galáxia de Andrômeda se aproxima de nós apesar da expansão cósmica global",
        "Distinguir a expansão cósmica em larga escala dos movimentos peculiares dominados pela gravidade local.",
        "Em escalas do Grupo Local (~1 Mpc), a atração gravitacional mútua supera o fluxo de Hubble, gerando blueshift em Andrômeda.",
        "Fato observacional de que a galáxia de Andrômeda (M31) exibe desvio para o azul em vez de afastamento.",
        "Explicação física compatível com a expansão cósmica para a aproximação de Andrômeda.",
        "Explorar a exceção aparente do Grupo Local à Lei de Hubble.",
        "Por que Andrômeda se aproxima em um cosmos em expansão?",
        (
            "Embora a expansão cósmica afaste de nós a imensa maioria das galáxias em grandes "
            "distâncias, o espectro da vizinha galáxia de *Andrômeda* (M31, situada a cerca de "
            "$0{,}78\\,\\text{Mpc}$) apresenta desvio para o azul, indicando aproximação a cerca de "
            "$110\\,\\text{km/s}$. Como esse fato se concilia com a expansão do universo?"
        ),
        [
            ("A", "Na escala do Grupo Local, a atração gravitacional mútua entre galáxias vizinhas supera a expansão de fundo"),
            ("B", "A Lei de Hubble deixou de valer recentemente e o universo inteiro já começou a encolher"),
            ("C", "O desvio para o azul de *Andrômeda* é apenas uma ilusão criada pela refração atmosférica"),
            ("D", "*Andrômeda* não contém matéria bariônica e, por isso, ignora a expansão do espaço"),
            ("E", "A expansão cósmica atua somente sobre estrelas isoladas, nunca sobre aglomerados"),
        ],
        "A",
        "Compare a intensidade da atração gravitacional entre duas galáxias vizinhas com a pequena velocidade de expansão a menos de $1\\,\\text{Mpc}$.",
        (
            "A $0{,}78\\,\\text{Mpc}$, o fluxo cosmológico de expansão seria de apenas "
            "$v \\approx 70 \\times 0{,}78 \\approx 55\\,\\text{km/s}$, valor facilmente superado pela "
            "atração gravitacional mútua dentro do Grupo Local.\n\n"
            "Assim, sistemas ligados gravitacionalmente (como átomos, planetas, galáxias individuais "
            "e pequenos grupos locais) mantêm-se coesos; a expansão cósmica domina nas escalas de "
            "dezenas e centenas de megaparsecs.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'gravidade_local_supera_expansao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'gravidade_local_supera_expansao', 'B': 'encolhendo', 'C': 'refracao', 'D': 'sem_barions', 'E': 'so_estrelas'}",
        "gravidade_local_supera_expansao",
    )

    # 19 (B) — N4 Q07 — ondas-espectro-eletromagnetico-doppler (SVG)
    add_item(
        19,
        "oba:2019:Fase Única:Nível 4:Q07",
        "astronomia",
        "astronomia-ensino-medio",
        "ondas-espectro-eletromagnetico-doppler",
        "Nível 4",
        "dificil",
        "faixas_espectro_eletromagnetico",
        "Classificação da faixa espectral do máximo de radiação estelar comparado ao espectro visível",
        "Identificar a região eletromagnética de um pico em 0,29 μm (290 nm) e compará-la ao Sol (~500 nm).",
        "290 nm < 400 nm pertence ao ultravioleta; pico em λ menor indica temperatura fotosférica superior à solar.",
        "Curva espectral com pico marcado em 0,29 μm e faixa visível entre 0,40 μm e 0,70 μm.",
        "Faixa eletromagnética do pico de emissão e comparação qualitativa de temperatura com o Sol.",
        "Explorar leitura de faixa espectral (UV vs visível vs IV) a partir da curva de Planck.",
        "Faixa espectral do pico de radiação estelar",
        (
            "O espectro visível ao olho humano abrange comprimentos de onda de aproximadamente "
            "$0{,}40\\,\\mu\\text{m}$ (violeta) até $0{,}70\\,\\mu\\text{m}$ (vermelho), e o Sol tem "
            "seu pico de emissão próximo a $0{,}50\\,\\mu\\text{m}$. Observando a curva de emissão "
            "da estrela representada no gráfico (pico em $0{,}29\\,\\mu\\text{m}$), em qual faixa "
            "eletromagnética encontra-se esse máximo e como se compara sua temperatura à do Sol?"
        ),
        [
            ("A", "Infravermelho, indicando superfície bem mais fria que a solar"),
            ("B", "Ultravioleta, indicando superfície significativamente mais quente que a solar"),
            ("C", "Ondas de rádio, indicando ausência de fusão nuclear no núcleo"),
            ("D", "Micro-ondas, indicando que a estrela possui exatamente a mesma temperatura do Sol"),
            ("E", "Luz vermelha visível, indicando fotosfera com metade da temperatura solar"),
        ],
        "B",
        "Compare $0{,}29\\,\\mu\\text{m}$ com o limite violeta ($0{,}40\\,\\mu\\text{m}$): comprimentos de onda menores que o violeta pertencem ao ultravioleta e correspondem a corpos mais quentes.",
        (
            "Como $0{,}29\\,\\mu\\text{m}$ ($290\\,\\text{nm}$) é menor do que o limite violeta do "
            "espectro visível ($0{,}40\\,\\mu\\text{m}$), o pico de radiação dessa estrela situa-se na "
            "faixa do **ultravioleta**.\n\n"
            "Pelo deslocamento térmico do espectro, quanto menor o comprimento de onda do pico, maior "
            "é a temperatura da fotosfera — logo, essa estrela é muito mais quente que o Sol.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'ultravioleta_mais_quente_que_sol'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'iv_fria', 'B': 'ultravioleta_mais_quente_que_sol', 'C': 'radio', 'D': 'microondas', 'E': 'vermelha'}",
        "ultravioleta_mais_quente_que_sol",
        figure=QuestionFigure(
            url="/figures/oba-b9-19-curva-planck-wien.svg",
            alt="Curva de radiação de corpo negro com eixo horizontal de comprimento de onda em micrômetros e pico marcado em 0,29 micrômetro.",
            caption="Curva espectral de corpo negro com pico de emissão em 0,29 μm.",
        ),
        figure_archetype="curva_wien",
    )

    # 20 (C) — N4 Q08 — calor-magnetismo-manchas-solares
    add_item(
        20,
        "oba:2019:Fase Única:Nível 4:Q08",
        "astronomia",
        "astronomia-ensino-medio",
        "calor-magnetismo-manchas-solares",
        "Nível 4",
        "medio",
        "clima_espacial",
        "Impactos tecnológicos de ejeções de massa coronal e tempestades geomagnéticas",
        "Relacionar máximos de atividade solar a perturbações na magnetosfera e sistemas tecnológicos terrestres.",
        "Ejeções de massa coronal perturbam a magnetosfera, induzindo correntes em redes elétricas e afetando satélites.",
        "Período de máximo solar com intensas ejeções de plasma magnetizado direcionadas à Terra.",
        "Consequência tecnológica e geofísica esperada durante uma forte tempestade geomagnética.",
        "Abordar clima espacial e tempestades geomagnéticas em vez da temperatura da umbra.",
        "Tempestades geomagnéticas no máximo solar",
        (
            "Durante os máximos do ciclo solar de aproximadamente $11\\,\\text{anos}$, tornam-se mais "
            "frequentes as ejeções de massa coronal: nuvens de plasma magnetizado lançadas pelo Sol "
            "a centenas de quilômetros por segundo. Quando uma ejeção intensa atinge a magnetosfera "
            "terrestre, qual conjunto de efeitos pode ocorrer?"
        ),
        [
            ("A", "Paralisação imediata do movimento planetário e fim das marés oceânicas"),
            ("B", "Aumento de $20\\,^\\circ\\text{C}$ na temperatura média dos oceanos em um único dia"),
            ("C", "Auroras em latitudes mais baixas, falhas em satélites e correntes induzidas em redes elétricas"),
            ("D", "Desaparecimento temporário da gravidade sobre os polos geográficos"),
            ("E", "Congelamento súbito das camadas superiores da troposfera equatorial"),
        ],
        "C",
        "Pense na interação entre partículas carregadas velozes, o campo magnético terrestre e longas linhas condutoras ou eletrônica orbital.",
        (
            "Partículas carregadas guiadas pelo campo magnético terrestre excitam gases da alta "
            "atmosfera, expandindo as **auroras** para latitudes menores.\n\n"
            "Simultaneamente, variações rápidas do campo geomagnético induzem correntes elétricas em "
            "linhas de transmissão e oleodutos, além de elevar o risco de danos eletrônicos e maior "
            "arrasto atmosférico sobre satélites.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'auroras_satelites_redes_eletricas'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'rotacao', 'B': 'oceanos', 'C': 'auroras_satelites_redes_eletricas', 'D': 'gravidade', 'E': 'congelamento'}",
        "auroras_satelites_redes_eletricas",
    )

    # 21 (D) — N4 Q09 — evolucao-estelar-estagios-finais
    add_item(
        21,
        "oba:2019:Fase Única:Nível 4:Q09",
        "astronomia",
        "astronomia-ensino-medio",
        "evolucao-estelar-estagios-finais",
        "Nível 4",
        "dificil",
        "diagrama_hr",
        "Leitura de regiões de gigantes vermelhas e anãs brancas no Diagrama H-R",
        "Associar combinações de luminosidade e temperatura superficial às regiões do Diagrama H-R.",
        "No diagrama H-R (T cresce para a esquerda, L para cima), anãs brancas têm alta T e baixa L (canto inferior esquerdo).",
        "Estrela com fotosfera muito quente (25 000 K), mas luminosidade total mil vezes menor que a solar.",
        "Classe evolutiva dessa estrela e justificativa geométrica de sua baixa luminosidade.",
        "Usar diagnóstico físico via Diagrama H-R sem repetir destino do Sol.",
        "Quente, porém pouco luminosa no Diagrama H-R",
        (
            "Ao posicionar uma estrela recém-observada no Diagrama Hertzsprung-Russell (H-R), os "
            "astrônomos constatam que sua superfície é extremamente quente ($T \\approx 25\\,000\\,\\text{K}$), "
            "mas sua luminosidade total corresponde a apenas um milésimo da potência irradiada pelo Sol. A qual classe "
            "evolutiva essa estrela pertence e por que ela emite pouca energia total apesar de tão quente?"
        ),
        [
            ("A", "Supergigante azul, pois seu raio é centenas de vezes maior que o raio solar"),
            ("B", "Gigante vermelha, pois sua atmosfera fria bloqueia toda a radiação azul"),
            ("C", "Protoestrela gasosa, pois ainda não atingiu temperatura suficiente para brilhar"),
            ("D", "Anã branca, pois seu raio diminuto (comparável ao da Terra) implica área emissora muito pequena"),
            ("E", "Estrela da sequência principal tipo O, pois queima hidrogênio muito lentamente"),
        ],
        "D",
        "Lembre-se de que $L = 4\\pi R^2 \\sigma T^4$: se $T$ é muito alto e mesmo assim $L$ é muito baixo, o raio $R$ precisa ser minúsculo.",
        (
            "Pela relação $L = 4\\pi R^2 \\sigma T^4$, uma estrela com temperatura muito elevada "
            "($25\\,000\\,\\text{K}$) só pode apresentar baixa luminosidade total se tiver área "
            "superficial — e portanto raio $R$ — extremamente reduzida.\n\n"
            "Essas são exatamente as características das **anãs brancas**, posicionadas no canto "
            "inferior esquerdo do Diagrama H-R.\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'ana_branca_raio_pequeno'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'supergigante', 'B': 'gigante_vermelha', 'C': 'protoestrela', 'D': 'ana_branca_raio_pequeno', 'E': 'tipo_o'}",
        "ana_branca_raio_pequeno",
    )

    # 22 (E) — N4 Q10 — origem-sistema-solar-universo
    add_item(
        22,
        "oba:2019:Fase Única:Nível 4:Q10",
        "astronomia",
        "astronomia-ensino-medio",
        "origem-sistema-solar-universo",
        "Nível 4",
        "medio",
        "dinamica_galactica",
        "Curvas planas de rotação galáctica estudadas por Vera Rubin como evidência de matéria escura",
        "Relacionar a velocidade orbital elevada na periferia das galáxias espirais à existência de matéria escura.",
        "Se toda a massa fosse luminosa e concentrada no bojo, v cairia como 1/√r; v constante indica halo invisível massivo.",
        "Observação de que estrelas periféricas de galáxias espirais giram quase tão rápido quanto estrelas internas.",
        "Conclusão astrofísica principal proposta para explicar esse comportamento dinâmico.",
        "Explorar curvas de rotação galáctica e matéria escura.",
        "Curvas de rotação galáctica e matéria invisível",
        (
            "Na década de 1970, medições precisas conduzidas por Vera Rubin e colaboradores mostraram "
            "que, nas regiões periféricas de galáxias espirais, as estrelas e nuvens de gás orbitam o "
            "centro galáctico com velocidade quase constante, em vez de diminuírem rapidamente com a "
            "distância como previsto apenas pela massa luminosa visível. Qual hipótese astrofísica "
            "consolida-se a partir dessa descoberta?"
        ),
        [
            ("A", "As estrelas periféricas são empurradas por ventos atmosféricos entre galáxias"),
            ("B", "A Lei da Gravitação deixa de atuar sobre objetos situados fora do Sistema Solar"),
            ("C", "As galáxias espirais giram como discos rígidos sólidos unidos por gelo"),
            ("D", "Os telescópios ópticos não conseguem detectar estrelas azuis na borda das galáxias"),
            ("E", "As galáxias estão envoltas por extensos halos de matéria escura que exercem atração gravitacional"),
        ],
        "E",
        "Para manter estrelas periféricas em órbita tão veloz sem que escapem da galáxia, é necessária muito mais massa gravitacional do que a observada em estrelas e gás.",
        (
            "Pela dinâmica orbital ($v = \\sqrt{GM(r)/r}$), manter $v$ aproximadamente constante em "
            "grandes raios $r$ exige que a massa encerrada $M(r)$ continue crescendo mesmo onde quase "
            "não há estrelas brilhantes.\n\n"
            "A explicação padrão é a presença de um vasto halo de **matéria escura** — componente que "
            "não emite nem absorve luz de forma detectável, mas interage gravitacionalmente.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'halo_materia_escura'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'ventos', 'B': 'sem_gravidade', 'C': 'disco_rigido', 'D': 'estrelas_azuis', 'E': 'halo_materia_escura'}",
        "halo_materia_escura",
    )

    # 23 (A) — N4 Q11 — corrida-espacial-guerra-fria
    add_item(
        23,
        "oba:2019:Fase Única:Nível 4:Q11",
        "astronautica",
        "astronautica-ensino-medio",
        "corrida-espacial-guerra-fria",
        "Nível 4",
        "facil",
        "historia_estacoes_espaciais",
        "Inauguração das primeiras estações orbitais Salyut 1 e Skylab nos anos 1970",
        "Identificar a mudança estratégica da década de 1970 das missões lunares para estações orbitais.",
        "Salyut 1 (1971, URSS) e Skylab (1973, EUA) inauguraram a pesquisa científica prolongada em órbita baixa.",
        "Projetos Salyut 1 (1971) e Skylab (1973) após o auge da corrida lunar.",
        "Inovação operacional central introduzida por esses dois programas.",
        "Explorar a era das estações espaciais pioneiras dos anos 1970.",
        "Salyut 1 e Skylab: laboratórios em órbita",
        (
            "No início da década de 1970, logo após a conquista da Lua, a União Soviética colocou em "
            "órbita a *Salyut 1* (1971) e os Estados Unidos lançaram o *Skylab* (1973). Qual marco "
            "fundamental da história da astronáutica foi inaugurado por essas duas missões?"
        ),
        [
            ("A", "A operação das primeiras estações espaciais habitáveis para pesquisa científica de longa duração"),
            ("B", "O envio das primeiras tripulações humanas para orbitar o planeta Marte"),
            ("C", "A substituição definitiva dos foguetes químicos por elevadores espaciais"),
            ("D", "O primeiro pouso controlado de um módulo robótico na superfície de Vênus"),
            ("E", "A construção do primeiro radiotelescópio instalado no polo sul lunar"),
        ],
        "A",
        "Tanto a *Salyut 1* quanto o *Skylab* funcionavam como módulos amplos em órbita terrestre visitados por tripulações por semanas ou meses.",
        (
            "A *Salyut 1* (primeira estação espacial da história) e o *Skylab* (construído a partir "
            "do estágio superior adaptado de um *Saturno V*) abriram a era dos laboratórios orbitais "
            "habitáveis, permitindo experimentos solares, observação da Terra e estudos médicos em "
            "permanências prolongadas.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'primeiras_estacoes_espaciais_longa_duracao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'primeiras_estacoes_espaciais_longa_duracao', 'B': 'marte', 'C': 'elevador', 'D': 'venus', 'E': 'lunar'}",
        "primeiras_estacoes_espaciais_longa_duracao",
    )

    # 24 (B) — N4 Q12 — comunicacao-de-astronautas
    add_item(
        24,
        "oba:2019:Fase Única:Nível 4:Q12",
        "astronautica",
        "astronautica-ensino-medio",
        "comunicacao-de-astronautas",
        "Nível 4",
        "medio",
        "comunicacoes_opticas_laser",
        "Vantagem dos enlaces ópticos a laser no espaço profundo em relação às frequências de rádio",
        "Explicar por que comunicações espaciais a laser infravermelho transmitem muito mais dados por segundo que rádio.",
        "Frequências ópticas mais elevadas permitem maior largura de banda e feixes mais colimados (menor dispersão).",
        "Experimento de telecomunicação espacial por laser infravermelho substituindo parcialmente enlaces de rádio.",
        "Principal ganho operacional proporcionado pela comunicação óptica a laser em missões interplanetárias.",
        "Abordar comunicações ópticas a laser (DSOC) em vez de antenas parabólicas da Voyager.",
        "Enlaces ópticos a laser no espaço profundo",
        (
            "Missões interplanetárias recentes vêm testando sistemas de comunicação óptica por feixe "
            "laser no infravermelho próximo em vez de depender exclusivamente de ondas de rádio "
            "convencionais. Embora tanto pulsos infravermelhos quanto sinais de rádio cruzem o espaço "
            "sideral com a mesma rapidez eletromagnética ($300\\,000\\,\\text{km/s}$), qual ganho "
            "operacional motiva a adoção do enlace óptico a laser?"
        ),
        [
            ("A", "Atravessar facilmente nuvens densas de tempestade sem qualquer atenuação"),
            ("B", "Permitir feixes muito mais concentrados e taxas de transferência de dados dezenas de vezes maiores"),
            ("C", "Chegar à Terra antes da luz visível por viajar acima da velocidade da luz"),
            ("D", "Dispensar completamente o apontamento preciso entre a sonda e o telescópio receptor"),
            ("E", "Converter automaticamente a gravidade lunar em energia elétrica para a sonda"),
        ],
        "B",
        "Comprimentos de onda muito menores permitem empacotar muito mais bits por segundo na onda portadora e reduzem o espalhamento do feixe.",
        (
            "Como os feixes laser no infravermelho possuem frequência muito superior à das ondas de "
            "rádio, conseguem transportar uma largura de banda muito maior (enviando imagens e vídeos "
            "em alta definição muito mais rápido) com menor divergência geométrica do feixe.\n\n"
            "Em contrapartida, exigem apontamento ultrapreciso e céus livres de nuvens nas estações "
            "ópticas em solo.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'feixes_concentrados_alta_taxa_dados'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'nuvens', 'B': 'feixes_concentrados_alta_taxa_dados', 'C': 'acima_c', 'D': 'sem_apontamento', 'E': 'gravidade'}",
        "feixes_concentrados_alta_taxa_dados",
    )

    # 25 (C) — N4 Q13 — velocidades-espaciais-escape (SVG)
    add_item(
        25,
        "oba:2019:Fase Única:Nível 4:Q13",
        "astronautica",
        "astronautica-ensino-medio",
        "velocidades-espaciais-escape",
        "Nível 4",
        "dificil",
        "mecanica_orbital_circular",
        "Comparação das velocidades orbitais de dois satélites em raios r e 4r",
        "Aplicar a relação v_c = √(GM/r) para comparar velocidades em órbitas circulares concêntricas.",
        "Velocidade orbital circular decresce como 1/√r; ao quadruplicar o raio, a velocidade cai pela metade.",
        "Diagrama de satélites S1 (raio r, velocidade 8,0 km/s) e S2 (raio 4r) em torno do planeta P.",
        "Velocidade orbital circular do satélite externo S2.",
        "Mostrar explicitamente que órbitas mais altas têm menor velocidade tangencial.",
        "Velocidade orbital em duas altitudes distintas",
        (
            "O diagrama mostra dois satélites em órbitas circulares concêntricas ao redor de um planeta "
            "$P$: o satélite $S_1$ orbita a uma distância $r$ do centro do planeta com velocidade "
            "$v_1 = 8{,}0\\,\\text{km/s}$, enquanto o satélite $S_2$ mantém órbita circular de raio $4r$. "
            "Sabendo que a velocidade orbital circular satisfaz $v = \\sqrt{\\dfrac{GM}{r}}$, qual é "
            "a velocidade $v_2$ do satélite $S_2$?"
        ),
        [
            ("A", "$16{,}0\\,\\text{km/s}$"),
            ("B", "$2{,}0\\,\\text{km/s}$"),
            ("C", "$4{,}0\\,\\text{km/s}$"),
            ("D", "$8{,}0\\,\\text{km/s}$"),
            ("E", "$1{,}0\\,\\text{km/s}$"),
        ],
        "C",
        "Como $v$ é inversamente proporcional a $\\sqrt{r}$, multiplicar o raio por $4$ divide a velocidade por $\\sqrt{4} = 2$.",
        (
            "Comparando as velocidades circulares pela expressão $v = \\sqrt{\\dfrac{GM}{r}}$:\n"
            "$$\\frac{v_2}{v_1} = \\sqrt{\\frac{r_1}{r_2}} = \\sqrt{\\frac{r}{4r}} = \\frac{1}{2}.$$\n\n"
            "Portanto:\n"
            "$$v_2 = \\frac{8{,}0}{2} = 4{,}0\\,\\text{km/s}.$$\n\n"
            "Alternativa correta: **C**."
        ),
        "v1 = 8.0\nRESULT = round(v1 / (4 ** 0.5), 1)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 16.0, 'B': 2.0, 'C': 4.0, 'D': 8.0, 'E': 1.0}",
        "4.0",
        figure=QuestionFigure(
            url="/figures/oba-b9-25-velocidade-orbital-altitude.svg",
            alt="Dois satélites S1 e S2 em órbitas circulares concêntricas de raios r e 4r ao redor do planeta P.",
            caption="Satélites S1 (raio r) e S2 (raio 4r) em órbitas circulares concêntricas.",
        ),
        figure_archetype="orbita_circular_raios",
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
