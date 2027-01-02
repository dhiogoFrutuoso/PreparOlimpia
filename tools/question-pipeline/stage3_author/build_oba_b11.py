"""Construtor do lote final oba_b11 (8 questões autorais OBA 2018 Nível 4 — fecha OBA 100%)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "oba_b11"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_PATH = STAGING_DIR / f"{BATCH_ID}.json"
FIGURES_DIR = STAGING_DIR / "figures"


def generate_svgs() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    th = THEMES["oba_espacial"]

    # 1. Assistência gravitacional (oba-b11-04-estilingue-gravitacional.svg)
    svg1 = EditorialSvg(520, 260, "Trajetória hiperbólica de uma sonda passando atrás de um planeta em movimento para ganhar velocidade", bg=th["space_top"])
    svg1.text(260, 24, "Manobra de assistência gravitacional (estilingue)", fill=th["ink_light"], size=13, weight=700)
    # Órbita do planeta (linha horizontal para a esquerda)
    svg1.line(70, 120, 450, 120, stroke=th["muted_light"], stroke_width=1.6, dash="6,4")
    # Planeta gigante
    px, py = 260, 120
    svg1.circle(px, py, 24, fill="#d97706", stroke=th["sun_core"], stroke_width=2)
    svg1.text(px, py + 4, "J", fill=th["ink_light"], size=14, weight=700)
    # Seta de movimento do planeta (para esquerda)
    svg1.line(px - 32, py - 34, px - 92, py - 34, stroke=th["sun_core"], stroke_width=2.4)
    svg1.polygon([(px - 92, py - 34), (px - 82, py - 39), (px - 82, py - 29)], fill=th["sun_core"], stroke="none")
    svg1.text(px - 62, py - 44, "v_planeta", fill=th["sun_core"], size=12, weight=700)
    # Trajetória da sonda entrando pela parte inferior direita, contornando atrás do planeta e saindo acelerada à esquerda
    svg1.path(
        "M 445,215 Q 325,185 295,120 Q 275,65 100,62",
        fill="none",
        stroke="#38bdf8",
        stroke_width=2.6,
    )
    svg1.polygon([(100, 62), (112, 57), (111, 67)], fill="#38bdf8", stroke="none")
    svg1.text(405, 232, "Entrada (v_inicial)", fill="#7dd3fc", size=12, weight=700)
    svg1.text(145, 50, "Saída (v_final > v_inicial)", fill="#7dd3fc", size=12, weight=700)
    (FIGURES_DIR / "oba-b11-04-estilingue-gravitacional.svg").write_text(svg1.render(), encoding="utf-8")

    # 2. Órbita Molniya (oba-b11-05-orbita-molniya.svg)
    svg2 = EditorialSvg(520, 270, "Órbita Molniya muito excêntrica com perigeu baixo no Hemisfério Sul e apogeu elevado sobre o Hemisfério Norte", bg=th["space_top"])
    svg2.text(260, 24, "Órbita Molniya: apogeu alto sobre o Hemisfério Norte", fill=th["ink_light"], size=13, weight=700)
    # Elipse vertical alongada centrada em (245, 150) -> rx=68, ry=98; Terra no foco inferior (245, 212)
    svg2.ellipse(245, 148, 68, 98, fill="none", stroke=th["sun_mid"], stroke_width=2.4)
    # Terra no foco inferior
    tx, ty = 245, 212
    svg2.circle(tx, ty, 24, fill=th["earth_ocean"], stroke=th["earth_atmo"], stroke_width=2)
    svg2.line(tx - 24, ty, tx + 24, ty, stroke=th["ink_light"], stroke_width=1.2, dash="3,2")
    svg2.text(tx, ty - 6, "N", fill=th["ink_light"], size=10, weight=700)
    svg2.text(tx, ty + 14, "S", fill=th["ink_light"], size=10, weight=700)
    # Satélite perto do apogeu
    svg2.circle(245, 50, 6, fill="#38bdf8", stroke=th["ink_light"], stroke_width=1.5)
    svg2.text(325, 56, "Apogeu (~40.000 km)", fill=th["sun_core"], size=12, weight=700, anchor="start")
    svg2.text(325, 76, "Movimento lento:", fill="#7dd3fc", size=12, weight=700, anchor="start")
    svg2.text(325, 94, "longa permanência", fill="#7dd3fc", size=12, weight=600, anchor="start")
    svg2.text(325, 246, "Perigeu rápido (~600 km)", fill=th["muted_light"], size=12, weight=700, anchor="start")
    (FIGURES_DIR / "oba-b11-05-orbita-molniya.svg").write_text(svg2.render(), encoding="utf-8")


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

    # 01 (A) — 2018 N4 Q10 — origem-sistema-solar-universo
    add_item(
        1,
        "oba:2018:Fase Única:Nível 4:Q10",
        "astronomia",
        "astronomia-ensino-medio",
        "origem-sistema-solar-universo",
        "Nível 4",
        "medio",
        "cosmoquimica_meteoritos",
        "Uso de datação radiométrica em meteoritos condritos para medir a idade do Sistema Solar",
        "Explicar por que meteoritos primitivos fornecem a idade exata do Sistema Solar (~4,56 bilhões de anos) melhor que rochas da superfície terrestre.",
        "Tectônica de placas, vulcanismo e erosão reciclam a crosta terrestre, enquanto condritos preservam minerais intactos da nebulosa primordial.",
        "Amostras de meteoritos condritos carbonáceos datadas por decaimento radioativo em ~4,56 bilhões de anos.",
        "Razão geológica pela qual meteoritos primitivos superam rochas superficiais terrestres nessa datação.",
        "Explorar a datação radiométrica de condritos na cronologia do Sistema Solar.",
        "Meteoritos condritos e o relógio do Sistema Solar",
        (
            "Para determinar com precisão a idade de formação do Sistema Solar (cerca de "
            "$4{,}56\\,\\text{bilhões de anos}$), geoquímicos aplicam datação radiométrica sobretudo "
            "em **meteoritos condritos** primitivos, em vez de usar rochas comuns coletadas nos "
            "continentes terrestres. Por que esses meteoritos constituem registros mais fiéis da "
            "origem do Sistema Solar?"
        ),
        [
            ("A", "Porque preservaram minerais originais sem sofrer reciclagem por tectônica de placas, vulcanismo ou erosão"),
            ("B", "Porque meteoritos são compostos apenas de hidrogênio puro imune ao decaimento radioativo"),
            ("C", "Porque nenhuma rocha terrestre contém elementos químicos presentes na tabela periódica"),
            ("D", "Porque condritos vêm de fora da Via Láctea e são duas vezes mais antigos que o universo"),
            ("E", "Porque o atrito na atmosfera terrestre rejuvenesce os átomos do interior dos meteoritos"),
        ],
        "A",
        "A Terra é um planeta geologicamente ativo que funde, dobra e erode continuamente sua crosta ao longo de bilhões de anos.",
        (
            "Na Terra, a **tectônica de placas**, o vulcanismo e o intemperismo renovaram "
            "repetidamente a crosta primitiva, apagando a maior parte das rochas mais antigas.\n\n"
            "Os **meteoritos condritos**, originários de asteroides pequenos que nunca se fundiram "
            "internamente, guardam inclusões minerais intactas desde a condensação da nebulosa "
            "solar, funcionando como cápsulas do tempo precisas.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'preservaram_minerais_sem_tectonica_erosao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'preservaram_minerais_sem_tectonica_erosao', 'B': 'hidrogenio', 'C': 'sem_elementos', 'D': 'fora_galaxia', 'E': 'atrito'}",
        "preservaram_minerais_sem_tectonica_erosao",
    )

    # 02 (B) — 2018 N4 Q11 — corrida-espacial-guerra-fria
    add_item(
        2,
        "oba:2018:Fase Única:Nível 4:Q11",
        "astronautica",
        "astronautica-ensino-medio",
        "corrida-espacial-guerra-fria",
        "Nível 4",
        "facil",
        "pioneirismo_voo_tripulado",
        "Voo histórico de Valentina Tereshkova a bordo da Vostok 6 em junho de 1963",
        "Reconhecer o feito histórico de Valentina Tereshkova como primeira mulher a viajar ao espaço.",
        "Em junho de 1963, Valentina Tereshkova completou 48 órbitas na Vostok 6 em voo solo de quase três dias.",
        "Missão Vostok 6 realizada em junho de 1963 completando 48 voltas ao redor da Terra.",
        "Marco pioneiro da astronáutica associado à cosmonauta Valentina Tereshkova.",
        "Valorizar o marco histórico de Valentina Tereshkova na Corrida Espacial.",
        "Vostok 6 e o pioneirismo de Valentina Tereshkova",
        (
            "Em junho de 1963, a cosmonauta **Valentina Tereshkova** decolou a bordo da cápsula "
            "*Vostok 6* e permaneceu quase três dias no espaço, completando $48$ voltas ao redor do "
            "planeta em voo solo. Qual marco pioneiro da história da exploração espacial foi "
            "alcançado por essa missão?"
        ),
        [
            ("A", "O primeiro pouso humano em solo marciano com retorno seguro"),
            ("B", "O primeiro voo espacial realizado por uma mulher na história da astronáutica"),
            ("C", "A primeira caminhada extraveicular realizada fora da Estação Espacial Internacional"),
            ("D", "O primeiro acoplamento automático entre dois ônibus espaciais reutilizáveis"),
            ("E", "A primeira transmissão de televisão em cores a partir da superfície lunar"),
        ],
        "B",
        "O voo de *Vostok 6* em 1963 ocorreu dois anos após Yuri Gagarin e marcou a entrada das mulheres nos voos orbitais.",
        (
            "Em 16 de junho de 1963, **Valentina Tereshkova** tornou-se a **primeira mulher a ir ao "
            "espaço** (e até hoje a única a realizar uma missão orbital inteiramente solo), somando "
            "mais tempo de voo em uma única missão do que todos os astronautas norte-americanos "
            "haviam acumulado juntos até aquela data.\n\n"
            "Alternativa correta: **B**."
        ),
        "RESULT = 'primeira_mulher_no_espaco'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 'marte', 'B': 'primeira_mulher_no_espaco', 'C': 'eva_iss', 'D': 'onibus', 'E': 'tv_lua'}",
        "primeira_mulher_no_espaco",
    )

    # 03 (C) — 2018 N4 Q12 — comunicacao-de-astronautas
    add_item(
        3,
        "oba:2018:Fase Única:Nível 4:Q12",
        "astronautica",
        "astronautica-ensino-medio",
        "comunicacao-de-astronautas",
        "Nível 4",
        "medio",
        "redes_retransmissao_tdrs",
        "Uso de satélites geoestacionários retransmissores (TDRS) para comunicação contínua com a ISS",
        "Explicar como satélites retransmissores em órbita alta eliminam zonas cegas de comunicação da ISS.",
        "Estações em solo só veem satélites em órbita baixa por poucos minutos; retransmissores geoestacionários mantêm visada quase contínua.",
        "Necessidade de manter telemetria e voz contínuas com uma estação orbital a 400 km mesmo sobre oceanos.",
        "Arquitetura de telecomunicações empregada para superar o horizonte curto de antenas em solo.",
        "Explorar o sistema de retransmissão orbital (TDRS) em vez de latência lunar ou laser.",
        "Contato contínuo com a estação sobre os oceanos",
        (
            "Como uma estação espacial em órbita baixa ($\\approx 400\\,\\text{km}$) cruza o horizonte "
            "de uma antena terrestre fixa em apenas cerca de $10\\,\\text{minutos}$, depender apenas "
            "de antenas em solo deixaria a tripulação sem comunicação durante a maior parte de cada "
            "volta sobre os oceanos. Qual arquitetura de comunicação resolve esse problema?"
        ),
        [
            ("A", "Estender cabos submarinos flutuantes presos à estrutura inferior da estação"),
            ("B", "Emitir sinais ultrassônicos que ricocheteiam nas nuvens de chuva sobre o Atlântico"),
            ("C", "Retransmitir os sinais da estação através de satélites em órbita geoestacionária até centros em solo"),
            ("D", "Desligar os transmissores sempre que a estação passa sobre os oceanos por falta de sinal"),
            ("E", "Aumentar a altitude da estação para $36\\,000\\,\\text{km}$ toda vez que há chamada de voz"),
        ],
        "C",
        "Um satélite muito mais alto (a $36\\,000\\,\\text{km}$) enxerga quase um hemisfério inteiro de uma só vez e pode servir de ponte entre a estação baixa e o controle em solo.",
        (
            "Sistemas como a rede **TDRS** (*Tracking and Data Relay Satellite*) posicionam satélites "
            "retransmissores em órbita geoestacionária.\n\n"
            "A partir dessa altitude elevada, eles enxergam simultaneamente a estação em órbita baixa "
            "e as estações terrestres de controle, garantindo cobertura de voz, vídeo e telemetria "
            "durante quase $100\\%$ de cada órbita.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'retransmissao_satelites_geoestacionarios'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'cabos', 'B': 'ultrassom', 'C': 'retransmissao_satelites_geoestacionarios', 'D': 'desligar', 'E': 'subir_iss'}",
        "retransmissao_satelites_geoestacionarios",
    )

    # 04 (D) — 2018 N4 Q13 — velocidades-espaciais-escape (SVG)
    add_item(
        4,
        "oba:2018:Fase Única:Nível 4:Q13",
        "astronautica",
        "astronautica-ensino-medio",
        "velocidades-espaciais-escape",
        "Nível 4",
        "dificil",
        "conicas_trajetoria_hiperbolica",
        "Classificação da curva cônica aberta descrita por uma sonda acima da velocidade de escape planetária",
        "Relacionar a energia mecânica positiva (v > v_escape) ao formato hiperbólico aberto da trajetória de sobrevoo.",
        "Velocidades acima da velocidade de escape local resultam em energia total E > 0 e trajetória aberta (hipérbole, e > 1).",
        "Diagrama de sobrevoo de uma sonda que passa perto de Júpiter sem ficar presa em órbita fechada.",
        "Tipo de seção cônica e sinal da energia mecânica no referencial de Júpiter durante esse sobrevoo.",
        "Focar na classificação cônica (elipse vs parábola vs hipérbole) vinculada à velocidade de escape.",
        "Trajetória hiperbólica em sobrevoo planetário",
        (
            "O desenho mostra uma sonda aproximando-se de Júpiter com velocidade estritamente "
            "superior à velocidade de escape local do planeta, contornando-o sem jamais ficar "
            "aprisionada em órbita fechada. No referencial centrado em Júpiter, qual curva geométrica "
            "e qual condição de energia mecânica total $E$ caracterizam esse sobrevoo?"
        ),
        [
            ("A", "Círculo perfeito ($e = 0$) com energia mecânica total estritamente negativa ($E < 0$)"),
            ("B", "Elipse fechada ($0 < e < 1$) com energia mecânica total estritamente negativa ($E < 0$)"),
            ("C", "Parábola limite ($e = 1$) com velocidade igual a zero durante toda a passagem"),
            ("D", "Hipérbole aberta ($e > 1$) com energia mecânica total estritamente positiva ($E > 0$)"),
            ("E", "Linha reta sem qualquer desvio, pois a gravidade não curva trajetórias com $v > v_e$"),
        ],
        "D",
        "Lembre a classificação das órbitas keplerianas pela energia mecânica: $E < 0$ (elipse), $E = 0$ (parábola, $v = v_e$) e $E > 0$ (hipérbole, $v > v_e$).",
        (
            "Em um campo gravitacional newtoniano, trajetórias fechadas (círculos e elipses) têm "
            "energia mecânica negativa ($E < 0$). A velocidade de escape exata ($v = v_e$) corresponde "
            "à parábola ($E = 0$, $e = 1$).\n\n"
            "Quando a sonda chega com $v > v_e$, sua energia mecânica é positiva ($E > 0$) e a "
            "trajetória de sobrevoo é uma **hipérbole aberta** ($e > 1$).\n\n"
            "Alternativa correta: **D**."
        ),
        "RESULT = 'hiperbole_e_maior_1_energia_positiva'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = {'A': 'circulo', 'B': 'elipse', 'C': 'parabola', 'D': 'hiperbole_e_maior_1_energia_positiva', 'E': 'reta'}",
        "hiperbole_e_maior_1_energia_positiva",
        figure=QuestionFigure(
            url="/figures/oba-b11-04-estilingue-gravitacional.svg",
            alt="Diagrama de sobrevoo hiperbólico mostrando uma sonda aproximando-se de Júpiter, curvando sua trajetória e afastando-se novamente sem entrar em órbita fechada.",
            caption="Trajetória aberta de sobrevoo planetário acima da velocidade de escape local.",
        ),
        figure_archetype="assistencia_gravitacional",
    )

    # 05 (E) — 2018 N4 Q14 — tipos-de-orbita-controle-orbital (SVG)
    add_item(
        5,
        "oba:2018:Fase Única:Nível 4:Q14",
        "astronautica",
        "astronautica-ensino-medio",
        "tipos-de-orbita-controle-orbital",
        "Nível 4",
        "medio",
        "orbitas_molniya",
        "Emprego da órbita Molniya altamente excêntrica para telecomunicações em altas latitudes boreais",
        "Relacionar a alta excentricidade da órbita Molniya e a Segunda Lei de Kepler ao tempo prolongado sobre o Hemisfério Norte.",
        "No apogeu elevado (~40 000 km) sobre o norte, a velocidade orbital é baixa, mantendo o satélite visível por ~8h em cada órbita de 12h.",
        "Esquema de órbita Molniya com apogeu alto sobre o Hemisfério Norte e perigeu baixo no Hemisfério Sul.",
        "Razão dinâmica pela qual esse satélite permanece a maior parte de sua órbita sobre o Hemisfério Norte.",
        "Conectar a Segunda Lei de Kepler à engenharia real das órbitas Molniya.",
        "Órbita Molniya: cobertura em altas latitudes",
        (
            "Em regiões muito próximas do Ártico, satélites geoestacionários sobre o Equador ficam "
            "quase rasantes ao horizonte. Para contornar isso, engenheiros criaram a **órbita Molniya** "
            "(esquematizada na figura): uma elipse muito alongada com perigeu baixo no Sul "
            "($\\sim 600\\,\\text{km}$) e apogeu altíssimo sobre o Norte ($\\sim 40\\,000\\,\\text{km}$). "
            "Por que um satélite nessa órbita passa a maior parte de seu período de $12\\,\\text{horas}$ "
            "atendendo o Hemisfério Norte?"
        ),
        [
            ("A", "Porque ele liga motores de freio ao chegar ao Norte e para completamente no espaço"),
            ("B", "Porque a gravidade terrestre desaparece acima do paralelo $60^\\circ\\,\\text{N}$"),
            ("C", "Porque o ar denso no apogeu a $40\\,000\\,\\text{km}$ retarda o movimento do satélite"),
            ("D", "Porque o satélite inverte o sentido da órbita toda vez que cruza a linha do Equador"),
            ("E", "Porque, pela Segunda Lei de Kepler, ele move-se muito mais devagar próximo ao apogeu elevado do que no perigeu"),
        ],
        "E",
        "Lembre-se de como varia a velocidade de um corpo em órbita elíptica entre o ponto mais próximo (perigeu) e o mais distante (apogeu).",
        (
            "Pela **Segunda Lei de Kepler** (conservação do momento angular), o satélite acelera "
            "fortemente ao passar rápido pelo perigeu baixo no Hemisfério Sul e desacelera bastante "
            "ao subir até o apogeu de $\\sim 40\\,000\\,\\text{km}$ sobre o Hemisfério Norte.\n\n"
            "Assim, ele passa cerca de $8$ das $12\\,\\text{horas}$ de cada volta pairando alto no céu "
            "das latitudes boreais.\n\n"
            "Alternativa correta: **E**."
        ),
        "RESULT = 'mais_devagar_no_apogeu_kepler'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = {'A': 'freio', 'B': 'sem_gravidade', 'C': 'ar_denso', 'D': 'inverte', 'E': 'mais_devagar_no_apogeu_kepler'}",
        "mais_devagar_no_apogeu_kepler",
        figure=QuestionFigure(
            url="/figures/oba-b11-05-orbita-molniya.svg",
            alt="Órbita elíptica Molniya alongada verticalmente com perigeu baixo de 600 km no Sul e apogeu elevado de 40.000 km sobre o Hemisfério Norte.",
            caption="Órbita Molniya: passagem rápida no perigeu sul e longa permanência no apogeu norte.",
        ),
        figure_archetype="orbita_molniya",
    )

    # 06 (A) — 2018 N4 Q15 — reentrada-atmosferica
    add_item(
        6,
        "oba:2018:Fase Única:Nível 4:Q15",
        "astronautica",
        "astronautica-ensino-medio",
        "reentrada-atmosferica",
        "Nível 4",
        "medio",
        "aerofrenagem_planetaria",
        "Técnica de aerofrenagem gradual para circularizar órbitas em torno de Marte",
        "Compreender o objetivo energético da técnica de aerofrenagem (aerobraking) em sondas orbitais.",
        "Mergulhos rasos repetidos no periastro dentro da alta atmosfera dissipam energia orbital pelo arrasto, economizando propelente.",
        "Sonda recém-capturada em órbita muito elíptica ao redor de Marte executando dezenas de passagens rasas pela alta atmosfera.",
        "Benefício principal dessa técnica de aerofrenagem em comparação com frear somente usando motores.",
        "Abordar aerofrenagem orbital (aerobraking) em Marte em vez de pouso ou blackout.",
        "Aerofrenagem: usando o ar de Marte como freio",
        (
            "Quando sondas como a *Mars Reconnaissance Orbiter* chegam a Marte, entram primeiro em "
            "uma órbita extremamente alongada. Em vez de acionar motores continuamente para reduzir "
            "o apoastro, os engenheiros aplicam a **aerofrenagem** (*aerobraking*), fazendo a sonda "
            "roçar suavemente a alta atmosfera marciana durante dezenas de passagens pelo periastro. "
            "Qual é a principal vantagem dessa técnica?"
        ),
        [
            ("A", "Economizar centenas de quilogramas de propelente usando o arrasto atmosférico para circularizar a órbita"),
            ("B", "Aumentar a velocidade da sonda no apoastro para enviá-la rapidamente até Júpiter"),
            ("C", "Recarregar os tanques de combustível aspirando gás nitrogênio puro da exosfera"),
            ("D", "Permitir o pouso imediato da sonda no solo marciano em menos de cinco minutos"),
            ("E", "Eliminar completamente o aquecimento sobre os painéis solares durante toda a missão"),
        ],
        "A",
        "Cada raspada controlada na atmosfera rarefeita retira um pouco de energia cinética no periastro, abaixando o ponto mais distante da órbita sem gastar propelente.",
        (
            "Na **aerofrenagem**, o arrasto aerodinâmico controlado nas camadas altas da atmosfera "
            "atua como um freio natural a cada passagem pelo periastro, diminuindo gradualmente o "
            "apoastro até a órbita científica circular desejada.\n\n"
            "Isso economiza grandes massas de propelente que, de outra forma, teriam de ser lançadas "
            "da Terra, abrindo espaço para mais instrumentos científicos.\n\n"
            "Alternativa correta: **A**."
        ),
        "RESULT = 'economizar_propelente_arrasto_circularizar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = {'A': 'economizar_propelente_arrasto_circularizar', 'B': 'jupiter', 'C': 'aspirar_n2', 'D': 'pouso', 'E': 'sem_calor'}",
        "economizar_propelente_arrasto_circularizar",
    )

    # 07 (B) — 2018 N4 Q16 — proporcao-combustivel-propelente
    add_item(
        7,
        "oba:2018:Fase Única:Nível 4:Q16",
        "astronautica",
        "astronautica-ensino-medio",
        "proporcao-combustivel-propelente",
        "Nível 4",
        "dificil",
        "dinamica_empuxo_motor",
        "Cálculo do empuxo de um motor foguete a partir da vazão mássica e velocidade de exaustão",
        "Aplicar a relação E = (Δm / Δt) · v_e para determinar o empuxo gerado por um motor em quilonewtons.",
        "Empuxo no vácuo iguala a taxa de variação do momento dos gases ejetados: E = m_ponto * v_e.",
        "Motor líquido com taxa de consumo de propelente de 200 kg/s e velocidade efetiva de exaustão de 3 000 m/s.",
        "Módulo do empuxo gerado pelo motor expresso em quilonewtons (kN).",
        "Trabalhar a equação fundamental de empuxo de foguete no Nível 4.",
        "Calculando o empuxo pela vazão de propelente",
        (
            "Em testes no vácuo, o empuxo $E$ produzido por um motor foguete relaciona-se à taxa de "
            "queima mássica $\\dot{m}$ (em $\\text{kg/s}$) e à velocidade efetiva de exaustão dos "
            "gases $v_e$ (em $\\text{m/s}$) pela expressão $E = \\dot{m} \\cdot v_e$. Se um motor "
            "queima $200\\,\\text{kg/s}$ de propelente e ejeta os gases a $3\\,000\\,\\text{m/s}$, "
            "qual empuxo ele desenvolve em quilonewtons ($1\\,\\text{kN} = 1\\,000\\,\\text{N}$)?"
        ),
        [
            ("A", "$60\\,\\text{kN}$"),
            ("B", "$600\\,\\text{kN}$"),
            ("C", "$15\\,\\text{kN}$"),
            ("D", "$6\\,000\\,\\text{kN}$"),
            ("E", "$300\\,\\text{kN}$"),
        ],
        "B",
        "Multiplique $200\\,\\text{kg/s}$ por $3\\,000\\,\\text{m/s}$ para obter o empuxo em newtons e divida por $1\\,000$ para converter em $\\text{kN}$.",
        (
            "Aplicando $E = \\dot{m} \\cdot v_e$:\n"
            "$$E = 200\\,\\text{kg/s} \\times 3\\,000\\,\\text{m/s} = 600\\,000\\,\\text{N}.$$\n\n"
            "Convertendo para quilonewtons:\n"
            "$$E = \\frac{600\\,000}{1\\,000} = 600\\,\\text{kN}.$$\n\n"
            "Alternativa correta: **B**."
        ),
        "E_n = 200 * 3000\nRESULT = E_n // 1000\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = {'A': 60, 'B': 600, 'C': 15, 'D': 6000, 'E': 300}",
        "600",
    )

    # 08 (C) — 2018 N4 Q17 — satelites-iss-telescopios-espaciais
    add_item(
        8,
        "oba:2018:Fase Única:Nível 4:Q17",
        "astronautica",
        "astronautica-ensino-medio",
        "satelites-iss-telescopios-espaciais",
        "Nível 4",
        "facil",
        "sustentabilidade_orbital",
        "Risco de colisões em cascata de detritos espaciais na órbita baixa (Síndrome de Kessler)",
        "Compreender o conceito de Síndrome de Kessler e a importância da mitigação de lixo espacial.",
        "Fragmentos orbitais a ~7,5 km/s têm alta energia cinética; colisões geram novos detritos em efeito cascata.",
        "Aumento exponencial de satélites inativos e fragmentos em órbita baixa terrestre.",
        "Cenário crítico descrito pela Síndrome de Kessler caso não haja controle de detritos orbitais.",
        "Abordar sustentabilidade espacial e Síndrome de Kessler.",
        "Detritos orbitais e a Síndrome de Kessler",
        (
            "Em órbita baixa terrestre, até um pequeno parafuso ou lasca de tinta move-se a cerca de "
            "$7{,}5\\,\\text{km/s}$ ($27\\,000\\,\\text{km/h}$), carregando energia cinética suficiente "
            "para perfurar módulos ou destruir satélites ativos. Em 1978, o cientista Donald Kessler "
            "alertou para um cenário crítico conhecido como **Síndrome de Kessler**. O que caracteriza "
            "esse fenômeno?"
        ),
        [
            ("A", "O resfriamento rápido dos satélites causado pelo excesso de lixo congelado"),
            ("B", "A queda simultânea de todos os satélites geoestacionários sobre o oceano Índico"),
            ("C", "Uma reação em cascata na qual colisões entre detritos geram cada vez mais fragmentos, ameaçando o uso de certas órbitas"),
            ("D", "A perda permanente do campo magnético terrestre pela presença de antenas metálicas"),
            ("E", "O bloqueio total da luz do Sol na Terra pela sombra dos satélites de comunicação"),
        ],
        "C",
        "Pense em um efeito dominó: uma colisão entre dois objetos produz centenas de estilhaços, elevando a probabilidade de novas colisões.",
        (
            "A **Síndrome de Kessler** descreve um regime autossustentado de colisões em cascata: "
            "quando a densidade de objetos em órbita baixa ultrapassa certo patamar, cada impacto "
            "produz dezenas ou centenas de novos fragmentos que desencadeiam novas colisões.\n\n"
            "Para prevenir esse cenário, agências espaciais exigem hoje planos de desorbitação segura "
            "ao fim da vida útil dos satélites.\n\n"
            "Alternativa correta: **C**."
        ),
        "RESULT = 'colisoes_em_cascata_detritos'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = {'A': 'resfriamento', 'B': 'queda_geo', 'C': 'colisoes_em_cascata_detritos', 'D': 'magnetico', 'E': 'sombra_sol'}",
        "colisoes_em_cascata_detritos",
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
