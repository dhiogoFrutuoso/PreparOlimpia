"""Gerador autoral do lote oba_b4 (25 questões — OBA Níveis 4, 1, 2 e 3)."""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PIPELINE_ROOT.parents[1]
WORK_DIR = REPO_ROOT / ".pipeline-work"
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "oba_b4"
S = THEMES["oba_espacial"]
STARS = [
    (24, 22, 1.3), (88, 34, 1.1), (176, 20, 1.4), (272, 26, 1.2),
    (352, 20, 1.5), (390, 58, 1.0), (42, 196, 1.3), (144, 210, 1.1),
    (306, 206, 1.4), (376, 188, 1.2),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_fracao_propelente() -> str:
    s = space_canvas(420, 230, "Gráfico de barras horizontais mostrando composição de massa de um foguete de 500 toneladas: 440 t propelente, 45 t estrutura, 15 t carga útil.")
    s.text(210, 28, "Composição de Massa de um Lançador (500 t)", size=13, weight=700, fill=S["ink_light"])
    bars = [
        ("Propelente (440 t)", 440 / 500, S["flame_outer"]),
        ("Estrutura (45 t)", 45 / 500, S["orbit"]),
        ("Carga útil (15 t)", 15 / 500, S["sun_core"]),
    ]
    y = 66
    for lbl, frac, col in bars:
        s.text(30, y + 18, lbl, size=11, weight=700, fill=S["ink_light"], anchor="start")
        s.rect(164, y, 224, 26, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.1, rx=4)
        s.rect(164, y, max(12, 224 * frac), 26, fill=col, stroke="none", rx=4)
        s.text(164 + max(12, 224 * frac) + 6, y + 18, f"{int(round(frac * 100))}%", size=11, weight=700, fill=S["ink_light"], anchor="start")
        y += 48
    s.text(210, 212, "Quase toda a massa inicial corresponde ao propelente", size=11, weight=600, fill=S["muted_light"])
    return s.render()


def svg_gravidade_centro() -> str:
    s = space_canvas(400, 240, "Terra esférica com setas gravitacionais apontando de quatro pontos opostos da superfície para o centro do planeta.")
    cx, cy, r = 200, 124, 58
    s.circle(cx, cy, r, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.2)
    s.circle(cx - 14, cy - 12, 16, fill=S["earth_land"], fill_opacity=0.8)
    s.circle(cx + 16, cy + 12, 14, fill=S["earth_land"], fill_opacity=0.8)
    s.circle(cx, cy, 4, fill=S["sun_core"])
    for ang in (0, 90, 180, 270):
        rad = math.radians(ang)
        x1, y1 = cx + (r + 34) * math.cos(rad), cy + (r + 34) * math.sin(rad)
        x2, y2 = cx + (r + 6) * math.cos(rad), cy + (r + 6) * math.sin(rad)
        s.arrow(x1, y1, x2, y2, stroke=S["sun_core"], stroke_width=2.2, head_size=7)
    s.text(cx, 26, "A gravidade aponta sempre para o centro da Terra", size=12, weight=700, fill=S["ink_light"])
    s.text(cx, cy + 5, "Centro", size=10, weight=700, fill=S["ink_light"])
    return s.render()


def svg_gnomon_sombra() -> str:
    s = space_canvas(420, 230, "Haste vertical (gnômon) sobre piso plano com o Sol a leste pela manhã projetando sombra longa para oeste.")
    # Chão
    s.rect(24, 174, 372, 34, fill="#1e293b", stroke=S["orbit"], stroke_width=1.2, rx=4)
    sun_g = s.radial_gradient("sunGno", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(346, 62, 22, fill=sun_g, stroke="none")
    # Haste no centro
    gx = 226
    s.line(gx, 174, gx, 114, stroke=S["ink_light"], stroke_width=3.2)
    # Raio solar e sombra
    s.line(324, 74, 112, 174, stroke=S["sun_core"], stroke_width=1.6, dash="5 3")
    s.line(gx, 174, 112, 174, stroke=S["rocket_gold"], stroke_width=4.0)
    s.text(346, 102, "Sol (manhã - Leste)", size=11, weight=700, fill=S["sun_core"])
    s.text(168, 196, "Sombra apontando para Oeste", size=11, weight=700, fill=S["rocket_gold"])
    s.text(gx + 34, 144, "Gnômon", size=11, weight=700, fill=S["ink_light"])
    s.text(210, 28, "Relógio de Sol: sombra oposta à posição solar", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_escala_ua() -> str:
    s = space_canvas(420, 220, "Linha de escala em Unidades Astronômicas mostrando Sol em 0 UA, Terra em 1 UA, Júpiter em 5,2 UA, Saturno em 9,5 UA e Netuno em 30 UA.")
    s.text(210, 28, "Distâncias Médias ao Sol em Unidades Astronômicas (UA)", size=12, weight=700, fill=S["ink_light"])
    x0, x1, y = 44, 378, 126
    s.line(x0, y, x1, y, stroke=S["orbit"], stroke_width=2.0)
    pts = [
        (0.0, "Sol", "0 UA", S["sun_core"], 11),
        (1.0, "Terra", "1 UA", S["earth_ocean"], 6),
        (5.2, "Júpiter", "5,2 UA", S["rocket_gold"], 9),
        (9.5, "Saturno", "9,5 UA", S["sun_mid"], 8),
        (30.0, "Netuno", "30 UA", "#38bdf8", 7),
    ]
    # Posições visuais espaçadas legivelmente
    xs = [44, 108, 184, 264, 368]
    for px, (_, name, ua, col, rad) in zip(xs, pts):
        s.circle(px, y, rad, fill=col, stroke=S["ink_light"], stroke_width=1.1)
        s.text(px, y - 20, name, size=11, weight=700, fill=S["ink_light"])
        s.text(px, y + 28, ua, size=11, weight=600, fill=S["orbit"])
    s.text(210, 192, "1 UA ≈ 150 milhões de km (tempo-luz ≈ 8,33 min)", size=11, weight=600, fill=S["muted_light"])
    return s.render()


FIGURES = {
    "oba-b4-04-fracao-propelente.svg": svg_fracao_propelente,
    "oba-b4-06-gravidade-centro.svg": svg_gravidade_centro,
    "oba-b4-13-gnomon-sombra.svg": svg_gnomon_sombra,
    "oba-b4-25-escala-ua.svg": svg_escala_ua,
}


def opt(a: str, b: str, c: str, d: str, e: str) -> list[dict[str, str]]:
    return [
        {"label": "A", "text": a},
        {"label": "B", "text": b},
        {"label": "C", "text": c},
        {"label": "D", "text": d},
        {"label": "E", "text": e},
    ]


def build_items() -> tuple[list[dict], list[dict]]:
    now = datetime.now(timezone.utc).isoformat()
    specs = [
        # 01 - Nível 4 | astronautica-ensino-medio | velocidades-espaciais-escape | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q13",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "velocidades-espaciais-escape",
            "skill": "Escalonamento da velocidade de escape v_e = sqrt(2gR) em corpos celestes menores.",
            "mech": "Reduzir tanto g quanto R por fator 4 reduz v_e por fator 4.",
            "given": "Lua hipotética com gravidade superficial g_T/4 e raio R_T/4, sendo v_e da Terra 11,2 km/s.",
            "asked": "Velocidade de escape na superfície dessa lua em km/s.",
            "inv": "Planejamento de decolagem de módulo lunar em satélite de baixa gravidade.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "cálculo da velocidade de escape em lua rochosa",
            "title": "Velocidade de escape em uma lua de baixa gravidade",
            "stmt": "A velocidade mínima para um foguete escapar da atração gravitacional a partir do solo de um astro esférico é dada por $v_e = \\sqrt{2gR}$. Considere uma lua rochosa cujo raio mede um quarto do raio terrestre ($R_L = \\frac{R_T}{4}$) e cuja gravidade superficial vale um quarto da terrestre ($g_L = \\frac{g_T}{4}$).\n\nAdotando $v_{e,T} = 11{,}2\\text{ km/s}$ na Terra, qual é a velocidade de escape nessa lua?",
            "opts": opt("$0{,}7\\text{ km/s}$", "$1{,}4\\text{ km/s}$", "$2{,}8\\text{ km/s}$", "$5{,}6\\text{ km/s}$", "$8{,}4\\text{ km/s}$"),
            "ans": "C",
            "hint": "Substitua $g_L = g_T/4$ e $R_L = R_T/4$ dentro da raiz quadrada $\\sqrt{2 g_L R_L}$.",
            "sol": "Substituindo os fatores na expressão da velocidade de escape:\n\n$$v_{e,L} = \\sqrt{2 \\cdot \\frac{g_T}{4} \\cdot \\frac{R_T}{4}} = \\sqrt{\\frac{1}{16} \\cdot 2g_T R_T} = \\frac{1}{4} v_{e,T}$$\n\nLogo, $v_{e,L} = \\frac{11{,}2}{4} = 2{,}8\\text{ km/s}$.\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\nve = Fraction(112, 10) / 4\nRESULT = f'{float(ve):.1f}'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({'0.7', '1.4', RESULT, '5.6', '8.4'}) == 5\n",
            "exp": "2.8",
        },
        # 02 - Nível 4 | astronautica-ensino-medio | tipos-de-orbita-controle-orbital | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q14",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "tipos-de-orbita-controle-orbital",
            "skill": "Vantagem da órbita heliossíncrona (SSO) para satélites de imageamento óptico.",
            "mech": "Precessão nodal sincronizada com o ano solar faz o satélite cruzar cada latitude sempre na mesma hora solar local.",
            "given": "Satélite de monitoramento florestal em órbita quase polar (~98° de inclinação).",
            "asked": "Vantagem fotográfica específica da órbita heliossíncrona.",
            "inv": "Planejamento orbital de satélite óptico de monitoramento ambiental.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "escolha de órbita heliossíncrona para sensoriamento remoto",
            "title": "A vantagem da órbita heliossíncrona no sensoriamento remoto",
            "stmt": "Satélites de monitoramento ambiental e cartografia, como o Amazônia-1 e os satélites Landsat, utilizam a chamada **órbita heliossíncrona** (quase polar, com inclinação próxima a $98^\\circ$).\n\nQual é a principal vantagem técnica dessa órbita para comparar imagens de uma mesma região ao longo dos meses?",
            "opts": opt(
                "O satélite passa sobre determinada latitude sempre no mesmo horário solar local, mantendo iluminação e sombras consistentes entre fotos de datas diferentes",
                "O satélite permanece permanentemente estacionado acima de uma única fazenda",
                "O satélite orbita diretamente o Sol entre Mercúrio e Vênus",
                "O satélite dispensa completamente câmeras ópticas porque fotografa apenas no escuro",
                "A órbita heliossíncrona elimina qualquer necessidade de ajuste orbital por décadas",
            ),
            "ans": "A",
            "hint": "O nome \"heliossíncrona\" indica sincronia com a posição aparente do Sol: ao cruzar sempre no mesmo horário local (por exemplo, 10h30), a inclinação da luz solar se repete.",
            "sol": "Na órbita **heliossíncrona**, o plano orbital precessiona cerca de $1^\\circ$ por dia acompanhando a translação terrestre. Assim, o satélite sobrevoa cada região sempre no **mesmo horário solar local**, garantindo condições semelhantes de iluminação e facilitando a detecção de mudanças no terreno.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'mesmo_horario_solar_iluminacao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "mesmo_horario_solar_iluminacao",
        },
        # 03 - Nível 4 | astronautica-ensino-medio | reentrada-atmosferica | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q15",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "reentrada-atmosferica",
            "skill": "Causa física do apagão de rádio (blackout) durante a reentrada atmosférica.",
            "mech": "Ionização do ar comprimido forma camada de plasma eletricamente condutor que reflete/absorve rádio.",
            "given": "Perda temporária de contato de rádio por alguns minutos durante a descida hipersônica.",
            "asked": "Fenômeno físico responsável por bloquear os sinais de comunicação nessa etapa.",
            "inv": "Análise de telemetria durante a janela de blackout da reentrada.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "blackout de rádio por plasma na reentrada atmosférica",
            "title": "O apagão de rádio durante a reentrada hipersônica",
            "stmt": "Durante os minutos mais críticos da descida de uma cápsula tripulada através da alta atmosfera, as comunicações diretas por rádio com o centro de controle em solo costumam ser interrompidas no chamado **blackout de reentrada**.\n\nQual fenômeno físico bloqueia as ondas de rádio ao redor da cápsula nesse trecho?",
            "opts": opt(
                "A cápsula desliga propositalmente todas as baterias elétricas durante a descida",
                "As nuvens de chuva da troposfera absorvem completamente qualquer onda de rádio",
                "A gravidade terrestre dobra as ondas de rádio para fora do planeta",
                "O paraquedas metálico cobre todas as antenas logo a 100 km de altitude",
                "O aquecimento extremo ioniza o ar ao redor da nave, formando uma camada de plasma com elétrons livres que reflete e atenua ondas de rádio",
            ),
            "ans": "E",
            "hint": "Em temperaturas de milhares de graus, os gases atmosféricos perdem elétrons e formam um quarto estado da matéria eletricamente condutor.",
            "sol": "A onda de choque hipersônica aquece o ar a temperaturas tão elevadas que seus átomos se ionizam, envolvendo a cápsula em um envelope de **plasma**. Os elétrons livres desse plasma refletem e absorvem sinais de rádio convencionais, causando o blackout temporário.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'camada_plasma_ionizado'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "camada_plasma_ionizado",
        },
        # 04 - Nível 4 | astronautica-ensino-medio | proporcao-combustivel-propelente | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q16",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "proporcao-combustivel-propelente",
            "skill": "Análise da fração de massa de propelente e carga útil em foguetes orbitais.",
            "mech": "Cálculo percentual de propelente e carga útil em lançador de 500 toneladas.",
            "given": "Gráfico de composição de massa: 440 t propelente, 45 t estrutura e 15 t carga útil.",
            "asked": "Porcentagens correspondentes ao propelente e à carga útil na massa total de decolagem.",
            "inv": "Orçamento de massa de um veículo lançador orbital.",
            "fig": ("oba-b4-04-fracao-propelente.svg", "Gráfico de barras mostrando 440 t de propelente (88%), 45 t de estrutura (9%) e 15 t de carga útil (3%) em lançador de 500 t.", "Distribuição percentual de massa na decolagem de um foguete orbital."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "fração de propelente e carga útil em foguete lançador",
            "title": "Orçamento percentual de massa na decolagem",
            "stmt": "Na plataforma de lançamento, um foguete orbital de massa total igual a $500\\text{ toneladas}$ é composto por $440\\text{ toneladas}$ de propelente (combustível + oxidante), $45\\text{ toneladas}$ de estrutura (tanques, motores e aviônica) e $15\\text{ toneladas}$ de carga útil (satélite), conforme o gráfico.\n\nQuais porcentagens da massa inicial correspondem, respectivamente, ao **propelente** e à **carga útil**?",
            "opts": opt(
                "$80\\%$ e $5\\%$",
                "$88\\%$ e $3\\%$",
                "$85\\%$ e $9\\%$",
                "$90\\%$ e $3\\%$",
                "$88\\%$ e $9\\%$",
            ),
            "ans": "B",
            "hint": "Divida $440$ por $500$ e $15$ por $500$, multiplicando cada razão por $100\\%$.",
            "sol": "Calculando as frações percentuais sobre o total de $500\\text{ t}$:\n\n- Propelente: $\\frac{440}{500} = 0{,}88 = 88\\%$;\n- Carga útil: $\\frac{15}{500} = 0{,}03 = 3\\%$.\n\n(Essa altíssima proporção de propelente reflete a exigência exponencial da Equação de Tsiolkovsky para alcançar a órbita.)\n\nAlternativa correta: B.",
            "proof": "p_prop = 440 * 100 // 500\np_pay = 15 * 100 // 500\nRESULT = f'{p_prop}%:{p_pay}%'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({'80%:5%', RESULT, '85%:9%', '90%:3%', '88%:9%'}) == 5\n",
            "exp": "88%:3%",
        },
        # 05 - Nível 4 | astronautica-ensino-medio | satelites-iss-telescopios-espaciais | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q17",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "satelites-iss-telescopios-espaciais",
            "skill": "Função do escudo solar e da posição em L2 para observatórios infravermelhos espaciais.",
            "mech": "Observatórios infravermelhos precisam operar muito frios (~40 K) com Sol, Terra e Lua no mesmo lado atrás do escudo.",
            "given": "Posicionamento do observatório infravermelho JWST ao redor do ponto de Lagrange L2.",
            "asked": "Motivo térmico pelo qual ele fica em L2 a 1,5 milhão de km com escudo solar de cinco camadas.",
            "inv": "Engenharia criogênica de observatório infravermelho no ponto L2.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "controle térmico de observatório infravermelho no ponto L2",
            "title": "Por que observatórios infravermelhos operam no ponto L2",
            "stmt": "Diferente de observatórios em órbita baixa, o observatório infravermelho JWST foi posicionado em órbita ao redor do ponto de Lagrange $L_2$, a cerca de $1{,}5\\text{ milhão de km}$ no lado oposto ao Sol, equipado com um grande parasol de cinco camadas.\n\nPor que essa localização e esse escudo térmico são essenciais para observar no infravermelho?",
            "opts": opt(
                "Para aquecer os espelhos acima de 500 °C e derreter poeira estelar",
                "Para manter o telescópio sempre dentro da atmosfera superior da Lua",
                "Para facilitar visitas semanais de manutenção por ônibus espaciais",
                "Para manter Sol, Terra e Lua sempre atrás do escudo, permitindo que os instrumentos operem criogenicamente frios sem que o próprio calor ofusque sinais infravermelhos fracos",
                "Para capturar vento solar e transformá-lo em combustível sólido",
            ),
            "ans": "D",
            "hint": "Qualquer corpo quente emite radiação infravermelha; um telescópio infravermelho aquecido ficaria \"cego\" pelo seu próprio brilho térmico.",
            "sol": "No ponto $L_2$, Sol, Terra e Lua permanecem sempre do mesmo lado do observatório. O parasol bloqueia o calor dessas três fontes, permitindo que o espelho e os detectores operem abaixo de $50\\text{ K}$ e captem sinais infravermelhos tênues de galáxias primordiais.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'escudo_frio_infravermelho_L2'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "escudo_frio_infravermelho_L2",
        },
        # 06 - Nível 1 | astronomia-base | forma-e-atmosfera-da-terra | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q01",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Direção da força gravitacional apontando sempre para o centro da Terra.",
            "mech": "Pessoas em qualquer ponto do globo são puxadas em direção ao centro planetário.",
            "given": "Ilustração do globo terrestre com setas apontando de quatro pontos opostos para o centro.",
            "asked": "Razão pela qual moradores do Hemisfério Sul ou do outro lado do globo não caem no espaço.",
            "inv": "Explicação lúdica de \"em cima\" e \"embaixo\" em um planeta esférico.",
            "fig": ("oba-b4-06-gravidade-centro.svg", "Terra esférica com setas gravitacionais apontando de quatro lados opostos para o centro do planeta.", "Direção radial da gravidade terrestre apontando sempre para o centro."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "compreensão da gravidade em um planeta esférico",
            "title": "Por que ninguém cai da parte de baixo da Terra",
            "stmt": "Ao olhar um globo na escola, uma criança perguntou por que as pessoas que moram na Austrália ou perto do Polo Sul não caem no espaço.\n\nObservando as setas da ilustração, qual resposta explica corretamente esse fenômeno?",
            "opts": opt(
                "Porque existem ímãs escondidos dentro dos calçados das pessoas",
                "Porque o vento sopra sempre de baixo para cima no Hemisfério Sul",
                "Porque a cola natural do solo prende tudo que toca o chão",
                "Porque a Lua empurra as pessoas de volta para as cidades",
                "Porque a gravidade da Terra puxa todos os corpos sempre em direção ao centro do planeta",
            ),
            "ans": "E",
            "hint": "Em um planeta esférico, \"para baixo\" significa sempre na direção do centro da esfera.",
            "sol": "A **gravidade** da Terra atrai todos os objetos e pessoas sempre em direção ao **centro do planeta**. Por isso, em qualquer continente do globo, o chão está sempre sob os pés e o céu está acima da cabeça.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'gravidade_centro_Terra'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "gravidade_centro_Terra",
        },
        # 07 - Nível 1 | astronomia-base | rotacao-polos-equador-dia-noite | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q02",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Movimento aparente diário do Sol de Leste para Oeste no céu.",
            "mech": "Como a Terra gira de oeste para leste, vemos o Sol nascer no lado Leste e pôr-se no lado Oeste.",
            "given": "Observação do pôr do Sol no horizonte ao final da tarde.",
            "asked": "Lado do horizonte onde o Sol desaparece ao entardecer.",
            "inv": "Observação do entardecer em praia ou praça escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "trajetória aparente diária do Sol entre nascente e poente",
            "title": "Sentido aparente do Sol entre nascente e poente",
            "stmt": "Ao acompanhar o céu em um dia sem nuvens, percebemos o disco solar surgir pela manhã de um lado do horizonte, alcançar o ponto mais alto perto do meio-dia e sumir ao entardecer no lado oposto.\n\nQuais direções cardeais correspondem, respectivamente, ao lado do **amanhecer** e ao lado do **entardecer**?",
            "opts": opt(
                "Norte (manhã) e Sul (tarde)",
                "Oeste (manhã) e Leste (tarde)",
                "Leste (manhã) e Oeste (tarde)",
                "Sul (manhã) e Leste (tarde)",
                "Norte (manhã) e Oeste (tarde)",
            ),
            "ans": "C",
            "hint": "O lado onde o Sol nasce é chamado de Nascente (Oriente) e o lado onde ele se põe é o Poente (Ocidente).",
            "sol": "Por causa da rotação da Terra de oeste para leste, o Sol aparece diariamente próximo ao **Leste** (Nascente) e desaparece ao entardecer próximo ao **Oeste** (Poente).\n\nAlternativa correta: C.",
            "proof": "RESULT = 'Leste:Oeste'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "Leste:Oeste",
        },
        # 08 - Nível 1 | astronomia-base | translacao-ano-estacoes | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q03",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Variação sazonal da duração do dia claro entre verão e inverno.",
            "mech": "No verão os dias claros são mais longos e o Sol sobe mais alto; no inverno ocorre o oposto.",
            "given": "Comparação entre um dia de verão e um dia de inverno na mesma cidade brasileira.",
            "asked": "Diferença observável correta entre o verão e o inverno.",
            "inv": "Anotação dos horários de amanhecer e anoitecer pela turma.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação da duração do dia claro entre verão e inverno",
            "title": "Dias mais longos no verão e mais curtos no inverno",
            "stmt": "Uma turma do Ensino Fundamental anotou o horário em que escurecia em sua cidade em janeiro (verão no Brasil) e voltou a anotar em julho (inverno no Brasil).\n\nO que a turma observou ao comparar as duas estações?",
            "opts": opt(
                "No inverno o Sol fica acima do horizonte por 20 horas seguidas no Brasil",
                "No verão o período iluminado (dia claro) é mais longo e o Sol sobe mais alto ao meio-dia do que no inverno",
                "No verão escurece sempre duas horas mais cedo do que no inverno",
                "Não existe nenhuma diferença na altura do Sol nem no horário do pôr do Sol",
                "No inverno o disco solar inverte completamente sua trajetória no céu",
            ),
            "ans": "B",
            "hint": "Pense em quando anoitece mais tarde no Brasil: nas férias de janeiro ou nas férias de julho?",
            "sol": "No **verão**, o hemisfério inclina-se na direção do Sol, fazendo o astro descrever um arco mais alto no céu e permanecer mais horas acima do horizonte do que no **inverno**.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'verao_dia_mais_longo'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "verao_dia_mais_longo",
        },
        # 09 - Nível 1 | astronomia-base | fases-da-lua-meses-eclipses | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q04",
            "level": "Nível 1", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Rotação sincronizada da Lua explicando por que vemos sempre a mesma face lunar.",
            "mech": "Período de rotação lunar (~27,3 dias) igual ao período de revolução ao redor da Terra.",
            "given": "Observação de que as manchas escuras (mares lunares) formam sempre o mesmo desenho.",
            "asked": "Motivo pelo qual a Lua mostra sempre praticamente a mesma face voltada para a Terra.",
            "inv": "Observação das manchas da Lua Cheia com binóculo escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "rotação síncrona da Lua e sua face visível",
            "title": "Por que vemos sempre o mesmo lado da Lua",
            "stmt": "Sempre que olhamos para a Lua Cheia no céu, reconhecemos exatamente o mesmo conjunto de manchas escuras (chamadas \"mares lunares\"). A face oculta só foi fotografada pela primeira vez por sondas espaciais.\n\nPor que enxergamos invariavelmente o mesmo hemisfério lunar a partir do nosso planeta?",
            "opts": opt(
                "Porque nosso satélite completa um giro sobre si mesmo no exato período de sua revolução mensal",
                "Porque nosso satélite permanece totalmente imóvel sem orbitar nosso planeta",
                "Porque o hemisfério oposto é invisível e transparente",
                "Porque a atmosfera lunar esconde o lado oposto com nuvens permanentes",
                "Porque a luz solar nunca atinge o hemisfério afastado",
            ),
            "ans": "A",
            "hint": "Experimente caminhar em círculo ao redor de uma cadeira mantendo o rosto sempre virado para ela: você dará exatamente $1$ giro sobre si mesmo a cada volta!",
            "sol": "A Lua possui **rotação síncrona**: o tempo que ela gasta para girar uma vez em torno do próprio eixo é igual ao tempo que leva para completar uma órbita em torno da Terra ($\\approx 27{,}3\\text{ dias}$). Assim, mantém sempre a mesma face voltada para nós.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'rotacao_sincrona'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "rotacao_sincrona",
        },
        # 10 - Nível 1 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q05",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Identificação de Saturno e da composição física de seus anéis.",
            "mech": "Anéis de Saturno são formados por bilhões de fragmentos de gelo de água e poeira rochosa.",
            "given": "Observação telescópica do planeta mais famoso por seu amplo sistema de anéis brilhantes.",
            "asked": "Nome do planeta e do que são feitos seus anéis.",
            "inv": "Noite de observação de Saturno em planetário comunitário.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação dos anéis de Saturno em telescópio",
            "title": "Do que são feitos os anéis brilhantes de Saturno",
            "stmt": "Em uma noite de telescópios abertos ao público, o astro que mais encantou as crianças foi um gigante gasoso cercado por um sistema largo e brilhante de anéis visíveis até em pequenos instrumentos.\n\nQual é esse planeta e qual é a composição principal de seus anéis?",
            "opts": opt(
                "Marte; anéis de lava vulcânica sólida",
                "Mercúrio; anéis de nuvens de oxigênio",
                "Vênus; um único arco sólido de ouro puro",
                "Saturno; bilhões de fragmentos de gelo de água e rocha em órbita",
                "Plutão; faixas de fogo permanente",
            ),
            "ans": "D",
            "hint": "Os anéis não são uma placa inteiriça sólida, mas milhões de pedaços brilhantes de gelo e poeira girando como pequenas luas.",
            "sol": "O planeta é **Saturno**, e seus famosos anéis são compostos por bilhões de partículas e blocos de **gelo de água misturado com poeira rochosa** orbitando o planeta.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Saturno:gelo_rocha'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Saturno:gelo_rocha",
        },
        # 11 - Nível 1 | astronautica-base | foguetes-sondas-satelites | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 1:Q06",
            "level": "Nível 1", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Inviabilidade de paraquedas na Lua devido à ausência de atmosfera.",
            "mech": "Paraquedas dependem da resistência do ar; na Lua o pouso exige motores retropropulsores.",
            "given": "Comparação entre pouso de cápsula na Terra (com paraquedas) e pouso lunar (com foguetes de frenagem).",
            "asked": "Razão pela qual paraquedas não servem para frear uma nave na Lua.",
            "inv": "Planejamento de pouso lunar em atividade escolar de astronáutica.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "por que pousos lunares usam retrofoguetes em vez de paraquedas",
            "title": "Por que naves não usam paraquedas para pousar na Lua",
            "stmt": "Quando cápsulas espaciais retornam à Terra, grandes paraquedas se abrem para frear a queda suavemente sobre o mar ou o solo. Porém, nas missões que pousam na Lua, os engenheiros usam motores de frenagem em vez de paraquedas.\n\nPor que um paraquedas não funcionaria para frear uma nave pousando na Lua?",
            "opts": opt(
                "Porque a gravidade lunar é cem vezes mais forte que a da Terra",
                "Porque a Lua praticamente não possui atmosfera (ar) para encher o paraquedas e gerar resistência aerodinâmica",
                "Porque o tecido do paraquedas vira líquido instantaneamente na Lua",
                "Porque a Lua gira rápido demais para abrir cordas",
                "Porque não há espaço plano suficiente na superfície lunar",
            ),
            "ans": "B",
            "hint": "O paraquedas freia a queda empurrando e segurando o ar ao redor; o que falta na Lua em comparação com a Terra?",
            "sol": "Um paraquedas depende da **resistência do ar (arrasto atmosférico)** para abrir e reduzir a velocidade de queda. Como a Lua não possui atmosfera significativa (vácuo), o paraquedas cairia murcho junto com a nave, sendo obrigatória a frenagem por **motores retropropulsores**.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'sem_atmosfera_Lua'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "sem_atmosfera_Lua",
        },
        # 12 - Nível 2 | astronomia-base | forma-e-atmosfera-da-terra | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q01",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Função protetora do campo magnético terrestre (magnetosfera).",
            "mech": "Núcleo metálico gera magnetosfera que desvia partículas carregadas do vento solar.",
            "given": "Escudo invisível gerado pelo interior da Terra que também orienta bússolas.",
            "asked": "Papel protetor desempenhado pela magnetosfera terrestre.",
            "inv": "Estudo da proteção planetária contra radiação solar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "proteção da magnetosfera contra o vento solar",
            "title": "O escudo magnético invisível que protege a Terra",
            "stmt": "Além da camada de gases da atmosfera, nosso planeta possui um enorme campo magnético gerado pelo movimento de ferro líquido em seu interior, formando uma região protetora ao redor da Terra chamada **magnetosfera**.\n\nQual é uma função protetora essencial da magnetosfera terrestre?",
            "opts": opt(
                "Impedir que a luz visível do Sol chegue até as florestas",
                "Manter os oceanos congelados no Equador",
                "Atrair cometas de gelo para colidir com a Lua",
                "Gerar as fases lunares a cada sete dias",
                "Desviar grande parte dos íons e elétrons energéticos emanados pela coroa solar, protegendo a atmosfera e os seres vivos",
            ),
            "ans": "E",
            "hint": "O campo magnético atua sobre cargas elétricas em movimento vindas do Sol (o vento solar), funcionando como um defletor natural.",
            "sol": "A **magnetosfera** desvia a maior parte das partículas carregadas de alta energia do **vento solar**, ajudando a preservar a atmosfera terrestre da erosão espacial e reduzindo a radiação que atinge a superfície.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'desvia_vento_solar'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "desvia_vento_solar",
        },
        # 13 - Nível 2 | astronomia-base | rotacao-polos-equador-dia-noite | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q02",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Direção da sombra de um gnômon pela manhã e à tarde.",
            "mech": "Sombra projeta-se sempre no sentido oposto ao Sol: manhã (Sol a Leste -> sombra a Oeste); tarde (Sol a Oeste -> sombra a Leste).",
            "given": "Ilustração de gnômon com Sol nascendo a Leste projetando sombra para Oeste.",
            "asked": "Direção para onde apontará a sombra do mesmo gnômon no final da tarde.",
            "inv": "Experimento escolar com relógio de Sol no pátio.",
            "fig": ("oba-b4-13-gnomon-sombra.svg", "Haste vertical (gnômon) com o Sol a leste pela manhã projetando sombra longa para oeste.", "Sombra matinal de um gnômon apontando para Oeste."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "acompanhamento da sombra de um gnômon ao longo do dia",
            "title": "Movimento da sombra de um gnômon da manhã à tarde",
            "stmt": "Na ilustração, uma haste vertical (gnômon) fincada em um pátio projeta uma sombra longa apontando para o **Oeste** às $8\\text{ h}$ da manhã, quando o Sol está baixo no lado Leste.\n\nQuando forem $16\\text{ h}$ da tarde do mesmo dia (com o Sol baixo no lado Oeste), para qual direção apontará a sombra dessa haste?",
            "opts": opt("Para o Oeste", "Para o Sul exato", "Para o Norte exato", "Para o Leste", "A sombra desaparecerá totalmente"),
            "ans": "D",
            "hint": "A sombra de qualquer objeto iluminado aponta sempre para o lado exatamente oposto ao da fonte de luz.",
            "sol": "Como a sombra forma-se sempre no lado oposto ao Sol, às $16\\text{ h}$ (quando o Sol está no lado **Oeste**) a sombra do gnômon apontará para o **Leste**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Leste'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Leste",
        },
        # 14 - Nível 2 | astronomia-base | translacao-ano-estacoes | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q03",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Fenômeno do Sol da Meia-Noite nas regiões polares durante o verão.",
            "mech": "Inclinação axial mantém o polo voltado para o Sol por meses, impedindo o ocaso solar.",
            "given": "Relato de viagem ao norte da Noruega em junho, onde o Sol não se põe durante 24 horas.",
            "asked": "Onde ocorre o fenômeno do Sol da Meia-Noite e em qual estação local.",
            "inv": "Estudo das zonas polares e do fenômeno do Sol da Meia-Noite.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "fenômeno do Sol da Meia-Noite em altas latitudes",
            "title": "O fenômeno do Sol da Meia-Noite nos círculos polares",
            "stmt": "Em cidades situadas além do Círculo Polar Ártico, como Tromsø (Noruega), há semanas em junho nas quais o Sol nunca desce abaixo do horizonte, brilhando mesmo à meia-noite.\n\nEm quais regiões do planeta e em qual estação local ocorre esse fenômeno do \"Sol da Meia-Noite\"?",
            "opts": opt(
                "No paralelo zero (latitude 0°) durante o inverno",
                "Em todas as capitais brasileiras durante o outono",
                "Nas regiões polares (além dos Círculos Polares Ártico e Antártico) durante o verão de cada respectivo hemisfério",
                "Apenas no deserto do Saara durante eclipses lunares",
                "Em qualquer cidade costeira durante a primavera",
            ),
            "ans": "C",
            "hint": "Esse fenômeno acontece nas regiões de altíssima latitude onde o polo inclinado fica continuamente iluminado durante o verão local.",
            "sol": "Devido à inclinação axial de $23{,}5^\\circ$, regiões situadas além dos **Círculos Polares** ($66{,}5^\\circ\\text{ N}$ ou $66{,}5^\\circ\\text{ S}$) experimentam o **Sol da Meia-Noite** durante o **verão** do seu respectivo hemisfério.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'regioes_polares_verao'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "regioes_polares_verao",
        },
        # 15 - Nível 2 | astronomia-base | fases-da-lua-meses-eclipses | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q04",
            "level": "Nível 2", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Motivo geométrico de não ocorrerem eclipses em toda Lua Nova e toda Lua Cheia.",
            "mech": "Inclinação de ~5° entre o plano da órbita lunar e o plano da órbita terrestre (eclíptica).",
            "given": "Temos Lua Nova e Lua Cheia todos os meses, mas eclipses são eventos menos frequentes.",
            "asked": "Causa astronômica dessa ausência mensal de eclipses.",
            "inv": "Discussão em clube de astronomia sobre o calendário de eclipses.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "inclinação da órbita lunar e frequência de eclipses",
            "title": "Por que não acontecem eclipses todos os meses",
            "stmt": "Todo mês a Lua passa pelas fases Nova e Cheia. Mesmo assim, não observamos um eclipse solar e um eclipse lunar a cada mês do calendário.\n\nPor que os eclipses não ocorrem mensalmente?",
            "opts": opt(
                "Porque a trajetória mensal de nosso satélite inclina-se cerca de 5° frente à eclíptica, fazendo-o passar geralmente acima ou abaixo do alinhamento das sombras",
                "Porque a Lua desaparece do Sistema Solar na maioria dos meses",
                "Porque o Sol apaga sua luz durante metade do ano",
                "Porque eclipses só acontecem em anos bissextos",
                "Porque as nuvens escondem todos os eclipses mensais do planeta inteiro",
            ),
            "ans": "A",
            "hint": "Pense em dois bambolês levemente inclinados um em relação ao outro: eles só se cruzam em dois pontos opostos chamados nodos.",
            "sol": "O plano orbital da Lua tem uma **inclinação aproximada de $5^\\circ$** em relação ao plano da eclíptica. Assim, na maioria das Luas Novas e Cheias, a Lua passa ligeiramente acima ou abaixo do alinhamento exato com o Sol e a Terra, não havendo eclipse.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'inclinacao_5_graus_orbita_lunar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "inclinacao_5_graus_orbita_lunar",
        },
        # 16 - Nível 2 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q05",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Diferenciação precisa entre meteoroide, meteoro e meteorito.",
            "mech": "Nomenclatura conforme a localização/etapa: espaço (meteoroide), rastro luminoso na atmosfera (meteoro), rocha no chão (meteorito).",
            "given": "Trajetória de um fragmento rochoso espacial que atravessa o céu brilhando e cai em uma fazenda.",
            "asked": "Denominação correta da rocha encontrada no solo após a queda.",
            "inv": "Notícia sobre resgate científico de fragmento espacial no solo brasileiro.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "classificação correta de meteoroide, meteoro e meteorito",
            "title": "Meteoroide, meteoro ou meteorito: qual é a diferença",
            "stmt": "Um pequeno fragmento rochoso vagava pelo espaço interplanetário, entrou na atmosfera terrestre deixando um forte rastro luminoso no céu noturno e parte dele sobreviveu à queima, sendo recolhida no solo por cientistas.\n\nQual é o nome científico correto dado a esse fragmento **depois que ele atinge o solo**?",
            "opts": opt("Cometa", "Nebulosa", "Estrela cadente gasosa", "Meteorito", "Asteroide lunar"),
            "ans": "D",
            "hint": "No espaço chama-se meteoroide; o fenômeno luminoso no ar é o meteoro; o pedaço sólido que chega ao chão termina com o sufixo \"-ito\" (de rocha/mineral).",
            "sol": "A terminologia astronômica distingue: **meteoroide** (fragmento no espaço), **meteoro** (fenômeno luminoso na atmosfera) e **meteorito** (fragmento sólido que sobrevive e atinge a superfície).\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Meteorito'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Meteorito",
        },
        # 17 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q06",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Explicação correta da flutuação de astronautas em órbita (queda livre contínua).",
            "mech": "A 400 km de altitude a gravidade ainda é ~89% da superfície; astronautas flutuam porque caem junto com a estação.",
            "given": "Cena de astronautas flutuando dentro da ISS a cerca de 400 km de altitude.",
            "asked": "Explicação física correta para a sensação de ausência de peso em órbita.",
            "inv": "Desmistificação da ideia de \"gravidade zero\" na estação espacial.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "queda livre orbital e microgravidade na ISS",
            "title": "Por que os astronautas flutuam dentro da estação espacial",
            "stmt": "A Estação Espacial Internacional (ISS) orbita a cerca de $400\\text{ km}$ de altitude, onde a força da gravidade da Terra ainda vale quase $90\\%$ do valor medido na superfície. Mesmo assim, os astronautas e objetos flutuam livremente em seu interior.\n\nQual é a explicação física correta para essa flutuação?",
            "opts": opt(
                "Os motores internos da estação desligam a gravidade da Terra dentro dos módulos",
                "A estação e os astronautas estão juntos em estado contínuo de queda livre ao redor da Terra",
                "O ar dentro da estação é tão denso quanto a água de uma piscina",
                "A gravidade da Terra desaparece completamente acima de 100 km de altitude",
                "Botas magnéticas repelem os astronautas do piso metálico",
            ),
            "ans": "B",
            "hint": "Pense no que aconteceria com objetos soltos dentro de um elevador em queda livre: eles flutuam em relação às paredes porque caem juntos com a mesma aceleração.",
            "sol": "A gravidade terrestre é justamente o que mantém a ISS em órbita! Tanto a estação quanto os astronautas estão em **queda livre contínua** ao redor do planeta (com velocidade tangencial alta o suficiente para \"errar\" o chão conforme a Terra se curva), gerando a sensação de microgravidade.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'queda_livre_continua'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "queda_livre_continua",
        },
        # 18 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 2:Q07",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Função aerodinâmica da coifa (nariz afilado) na ponta de foguetes.",
            "mech": "Reduzir o arrasto aerodinâmico e proteger a carga útil durante a passagem pela atmosfera densa.",
            "given": "Formato cônico/ogival da ponta superior dos veículos lançadores.",
            "asked": "Dupla função da coifa pontiaguda durante o lançamento.",
            "inv": "Projeto aerodinâmico da ponta de um foguete lançador.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "função aerodinâmica da coifa no topo de foguetes",
            "title": "Para que serve a coifa pontiaguda no topo do foguete",
            "stmt": "Quase todos os foguetes espaciais possuem uma extremidade superior com formato cônico ou arredondado suave, chamada **coifa**, que se abre e é descartada assim que o veículo ultrapassa as camadas mais densas da atmosfera.\n\nQual é a finalidade principal da coifa durante os primeiros minutos do voo?",
            "opts": opt(
                "Reduzir a resistência do ar (arrasto aerodinâmico) e proteger o satélite contra pressão, vibração e aquecimento atmosférico",
                "Funcionar como antena para captar eletricidade das nuvens",
                "Armazenar o combustível sólido do primeiro estágio",
                "Aumentar o peso do topo para impedir que o foguete alcance o espaço",
                "Servir de escudo definitivo contra asteroides em Marte",
            ),
            "ans": "A",
            "hint": "Depois que o foguete chega ao vácuo espacial, não há mais ar para empurrar contra o satélite — por isso a coifa pode ser descartada!",
            "sol": "A **coifa** tem formato aerodinâmico para **diminuir o arrasto do ar** na subida atmosférica e **proteger a carga útil** (satélite ou sonda) contra forças aerodinâmicas e aquecimento. No vácuo, ela é ejetada para reduzir massa.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'reduzir_arrasto_proteger_carga'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "reduzir_arrasto_proteger_carga",
        },
        # 19 - Nível 3 | astronomia-aprofundamento | coordenadas-solsticios-equinocios-mares | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q01",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Leitura e interpretação de coordenadas geográficas (latitude e longitude).",
            "mech": "Latitude varia de 0° a 90° N/S (a partir do Equador); longitude varia de 0° a 180° L/O (a partir de Greenwich).",
            "given": "Coordenadas de um observatório brasileiro (22° S, 45° O).",
            "asked": "Hemisférios geográficos corretos associados a essas coordenadas.",
            "inv": "Localização de observatório astronômico no mapa mundial.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "localização de observatório por latitude e longitude",
            "title": "Localizando um observatório por latitude e longitude",
            "stmt": "As coordenadas geográficas de um observatório astronômico de montanha são registradas como **latitude $22^\\circ\\text{ S}$** e **longitude $45^\\circ\\text{ O}$**.\n\nCom base nessas coordenadas, em quais hemisférios (em relação ao Equador e ao Meridiano de Greenwich, respectivamente) esse observatório está situado?",
            "opts": opt(
                "Hemisfério Norte e Hemisfério Oriental (Leste)",
                "Hemisfério Norte e Hemisfério Ocidental (Oeste)",
                "Hemisfério Sul e Hemisfério Oriental (Leste)",
                "Sobre o Polo Sul e sobre Greenwich",
                "Hemisfério Sul e Hemisfério Ocidental (Oeste)",
            ),
            "ans": "E",
            "hint": "A letra \"S\" indica Sul do Equador, e a letra \"O\" indica Oeste de Greenwich (Hemisfério Ocidental).",
            "sol": "Latitude $22^\\circ\\text{ S}$ significa $22^\\circ$ ao sul da Linha do Equador (**Hemisfério Sul**). Longitude $45^\\circ\\text{ O}$ significa $45^\\circ$ a oeste do Meridiano de Greenwich (**Hemisfério Ocidental**).\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Sul:Ocidental'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Sul:Ocidental",
        },
        # 20 - Nível 3 | astronomia-aprofundamento | origem-astronomia-e-universo | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q02",
            "level": "Nível 3", "area": "astronomia", "diff": "facil", "topic": "astronomia-aprofundamento", "sub": "origem-astronomia-e-universo",
            "skill": "Papel das medições de Tycho Brahe na descoberta das órbitas elípticas por Kepler.",
            "mech": "Observações meticulosas de Marte feitas por Tycho Brahe permitiram a Kepler abandonar órbitas circulares.",
            "given": "Parceria histórica entre dados observacionais precisos e modelagem matemática no século XVII.",
            "asked": "Descoberta geométrica fundamental feita por Johannes Kepler com os dados de Marte.",
            "inv": "História do método científico na transição de Tycho Brahe para Kepler.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "descoberta das órbitas elípticas por Johannes Kepler",
            "title": "Como os dados de Marte revelaram as órbitas elípticas",
            "stmt": "Durante décadas, o astrônomo dinamarquês **Tycho Brahe** registrou a olho nu, com precisão sem precedentes, as posições de Marte no céu. Analisando matematicamente essas tabelas, **Johannes Kepler** percebeu um pequeno desvio de $8$ minutos de arco que nenhuma órbita circular conseguia explicar.\n\nA qual conclusão revolucionária Kepler chegou em 1609?",
            "opts": opt(
                "Que Marte gira em quadrado perfeito em torno da Lua",
                "Que os planetas se movem em linha reta infinita sem retornar",
                "Que as órbitas planetárias são elipses, com o Sol posicionado em um dos focos",
                "Que a Terra está completamente imóvel no centro de todas as órbitas",
                "Que Marte não possui órbita definida por falta de gravidade",
            ),
            "ans": "C",
            "hint": "Essa descoberta constitui a Primeira Lei de Kepler, rompendo com dois mil anos de crença exclusiva em órbitas perfeitamente circulares.",
            "sol": "Recusando-se a ignorar o erro de $8'$ nos dados precisos de Tycho Brahe, **Johannes Kepler** formulou sua **Primeira Lei**: os planetas descrevem **órbitas elípticas** tendo o Sol em um dos focos.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'orbitas_elipticas_Sol_foco'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "orbitas_elipticas_Sol_foco",
        },
        # 21 - Nível 3 | astronomia-aprofundamento | elementos-quimicos-fenomenos | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q03",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "elementos-quimicos-fenomenos",
            "skill": "Uso da espectroscopia (linhas espectrais) para identificar elementos químicos em estrelas.",
            "mech": "Cada elemento químico absorve e emite comprimentos de onda específicos únicos.",
            "given": "Análise da luz de estrelas distantes a centenas de anos-luz sem envio de sondas.",
            "asked": "Técnica física que permite saber de quais elementos químicos uma estrela é feita.",
            "inv": "Espectroscopia estelar em laboratório de astrofísica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "identificação química de estrelas por espectroscopia",
            "title": "Como sabemos de que são feitas estrelas tão distantes",
            "stmt": "Nenhuma sonda humana jamais visitou outra estrela além do Sol, mas os astrofísicos conhecem com grande precisão quais elementos químicos (hidrogênio, hélio, ferro, cálcio, sódio) existem nas atmosferas de estrelas a milhares de anos-luz.\n\nQual técnica científica permite essa descoberta analisando apenas a luz estelar?",
            "opts": opt(
                "Espectroscopia: decomposição da luz em um espectro para identificar as linhas características de absorção ou emissão, que funcionam como 'impressões digitais' de cada elemento químico",
                "Pesagem direta da estrela usando balanças de precisão em telescópios",
                "Escuta do som emitido pela estrela através do vácuo espacial",
                "Medição exclusiva da rapidez de giro axial do planeta",
                "Coleta de amostras sólidas trazidas pela luz solar",
            ),
            "ans": "A",
            "hint": "Ao passar a luz de uma estrela por um prisma ou rede de difração, surgem riscas escuras em posições exatas que correspondem a cada elemento químico.",
            "sol": "Cada elemento químico possui níveis eletrônicos únicos e, portanto, absorve e emite fótons em comprimentos de onda exclusivos. A **espectroscopia** compara essas linhas espectrais com padrões de laboratório para revelar a composição química das estrelas.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'espectroscopia_linhas_absorcao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "espectroscopia_linhas_absorcao",
        },
        # 22 - Nível 3 | astronomia-aprofundamento | leis-de-kepler | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q04",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "leis-de-kepler",
            "skill": "Interpretação da 3ª Lei de Kepler: planetas mais distantes têm períodos mais longos e velocidades médias menores.",
            "mech": "Como T^2 = a^3, quanto maior a distância média a, maior o período T e menor a velocidade orbital média.",
            "given": "Comparação entre Mercúrio (mais próximo) e Netuno (mais distante) no Sistema Solar.",
            "asked": "Relação correta entre distância ao Sol, período orbital e velocidade orbital média.",
            "inv": "Comparação orbital entre planetas internos e externos.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação de períodos e velocidades orbitais planetárias",
            "title": "Por que Mercúrio completa o ano em 88 dias e Netuno em 165 anos",
            "stmt": "Enquanto Mercúrio leva apenas $88\\text{ dias}$ terrestres para completar uma volta em torno do Sol, Netuno precisa de quase $165\\text{ anos}$ terrestres.\n\nDe acordo com as leis da mecânica celeste, por que astros em órbitas bem mais afastadas têm anos muito mais longos?",
            "opts": opt(
                "Apenas porque o caminho orbital é maior, já que todos os planetas viajam com a mesma velocidade em km/s",
                "Porque planetas mais distantes giram no sentido oposto ao do Sol",
                "Porque não existe força gravitacional atuando sobre Netuno",
                "Tanto porque o perímetro da órbita é muito maior quanto porque a velocidade orbital média diminui com o aumento da distância ao Sol",
                "Porque Mercúrio possui massa maior que a de Netuno",
            ),
            "ans": "D",
            "hint": "Pela gravitação e 3ª Lei de Kepler, $v \\propto 1/\\sqrt{r}$: planetas mais afastados percorrem uma pista muito mais comprida E se movem mais devagar!",
            "sol": "Em órbitas keplerianas, além de o perímetro orbital crescer proporcionalmente a $r$, a velocidade orbital média cai proporcionalmente a $1/\\sqrt{r}$ (pois a atração solar é mais fraca longe do Sol). Os dois efeitos combinam-se resultando em $T \\propto r^{3/2}$.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'perimetro_maior_e_velocidade_menor'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "perimetro_maior_e_velocidade_menor",
        },
        # 23 - Nível 3 | astronomia-aprofundamento | gravitacao-forca-peso | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q05",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "gravitacao-forca-peso",
            "skill": "Simetria da força gravitacional entre corpos de massas muito diferentes (par ação-reação).",
            "mech": "F = G M m / d^2 tem exatamente o mesmo módulo na Terra e na Lua.",
            "given": "A massa da Terra é cerca de 81 vezes maior que a massa da Lua.",
            "asked": "Comparação entre o módulo da força gravitacional da Terra sobre a Lua e da Lua sobre a Terra.",
            "inv": "Análise conceitual da Lei da Gravitação Universal no par Terra–Lua.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "par ação e reação na atração gravitacional Terra–Lua",
            "title": "Atração gravitacional mútua no sistema Terra–Lua",
            "stmt": "A Terra possui massa aproximadamente $81$ vezes maior que a massa da Lua. Comparando a intensidade (módulo) da força gravitacional $F_{T\\to L}$ que a Terra exerce sobre a Lua com a força $F_{L\\to T}$ que a Lua exerce sobre a Terra, o que afirma corretamente a Física?",
            "opts": opt(
                "$F_{T\\to L}$ é 81 vezes maior que $F_{L\\to T}$",
                "$F_{T\\to L}$ é 9 vezes maior que $F_{L\\to T}$",
                "Ambas têm exatamente a mesma intensidade ($F_{T\\to L} = F_{L\\to T}$), com sentidos opostos",
                "$F_{L\\to T}$ é nula, pois apenas corpos maiores atraem corpos menores",
                "$F_{L\\to T}$ só existe durante a Lua Cheia",
            ),
            "ans": "C",
            "hint": "Lembre-se da 3ª Lei de Newton e da simetria da fórmula $F = G\\frac{M_T M_L}{d^2}$: o produto $M_T M_L$ é igual para os dois astros!",
            "sol": "Pela Lei da Gravitação Universal e pela 3ª Lei de Newton, a atração mútua constitui um par ação-reação com exatamente o **mesmo módulo** $F = G\\frac{M_T M_L}{d^2}$ e sentidos opostos (a Lua sofre aceleração $81\\times$ maior justamente por ter massa $81\\times$ menor).\n\nAlternativa correta: C.",
            "proof": "RESULT = 'mesma_intensidade'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "mesma_intensidade",
        },
        # 24 - Nível 3 | astronomia-aprofundamento | brilho-fluxo-magnitude-luminosidade | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q06",
            "level": "Nível 3", "area": "astronomia", "diff": "dificil", "topic": "astronomia-aprofundamento", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Distinção entre brilho aparente (dependente da distância) e luminosidade intrínseca.",
            "mech": "Uma estrela muito luminosa e distante pode parecer menos brilhante no céu que uma estrela menos potente, porém próxima.",
            "given": "Sirius (brilho aparente máximo no céu noturno, 8,6 anos-luz) vs Rigel (milhares de vezes mais luminosa, ~860 anos-luz).",
            "asked": "Por que Sirius parece mais brilhante que Rigel vista da Terra.",
            "inv": "Comparação observacional entre Sirius e Rigel no céu de verão brasileiro.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação entre brilho aparente e luminosidade de Sirius e Rigel",
            "title": "Por que Sirius brilha mais no céu do que a gigante Rigel",
            "stmt": "Em nossas noites de verão, **Sirius** lidera em brilho aparente entre todas as estrelas visíveis sem telescópio. Entretanto, a supergigante azul **Rigel** emite milhares de vezes mais energia por segundo (tem luminosidade intrínseca muito superior) do que Sirius.\n\nPor que Sirius parece mais brilhante para nossos olhos do que Rigel?",
            "opts": opt(
                "Porque Rigel não emite luz visível, apenas ondas de rádio",
                "Porque Sirius é uma estrela mais fria que Rigel",
                "Porque a atmosfera da Terra amplia seletivamente a luz de Sirius",
                "Porque Rigel fica atrás da Lua durante todo o ano",
                "Porque Sirius está cerca de 100 vezes mais próxima da Terra (~8,6 anos-luz) do que Rigel (~860 anos-luz), aumentando enormemente seu fluxo aparente",
            ),
            "ans": "E",
            "hint": "Um farol de carro a $10\\text{ metros}$ ofusca muito mais nossos olhos do que um holofote de estádio a $10\\text{ quilômetros}$ de distância.",
            "sol": "O brilho aparente depende tanto da luminosidade quanto do inverso do quadrado da distância ($F \\propto L/d^2$). Como **Sirius** está cerca de $100$ vezes mais próxima da Terra que **Rigel**, seu fluxo aparente recebido aqui é maior.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Sirius_muito_mais_proxima'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Sirius_muito_mais_proxima",
        },
        # 25 - Nível 3 | astronomia-aprofundamento | unidades-de-distancia | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q07",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "unidades-de-distancia",
            "skill": "Cálculo de tempo-luz até Netuno usando a escala em Unidades Astronômicas.",
            "mech": "30 UA multiplicado por ~8,3 minutos por UA resulta em ~250 minutos (~4 horas e 10 minutos).",
            "given": "Escala ilustrada mostrando Netuno a 30 UA e tempo-luz de 1 UA ≈ 8,33 minutos.",
            "asked": "Tempo aproximado que a luz solar gasta para alcançar Netuno, em horas.",
            "inv": "Planejamento de comunicações com sonda nos confins do Sistema Solar.",
            "fig": ("oba-b4-25-escala-ua.svg", "Escala em Unidades Astronômicas mostrando Sol (0 UA), Terra (1 UA), Júpiter (5,2 UA), Saturno (9,5 UA) e Netuno (30 UA).", "Escala de distâncias médias ao Sol em Unidades Astronômicas."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo do tempo-luz do Sol até Netuno em horas",
            "title": "Quanto tempo a luz solar demora para chegar a Netuno",
            "stmt": "Conforme a escala ilustrada, Netuno está situado a cerca de $30\\text{ UA}$ do Sol. Sabendo que a luz percorre $1\\text{ UA}$ em aproximadamente $8{,}33\\text{ minutos}$ (ou seja, $\\frac{25}{3}\\text{ minutos}$), quanto tempo a luz solar demora aproximadamente para viajar do Sol até Netuno?",
            "opts": opt(
                "$0\\text{ h } 30\\text{ min}$",
                "$4\\text{ h } 10\\text{ min}$",
                "$1\\text{ h } 20\\text{ min}$",
                "$8\\text{ h } 20\\text{ min}$",
                "$24\\text{ h } 00\\text{ min}$",
            ),
            "ans": "B",
            "hint": "Multiplique $30$ por $\\frac{25}{3}\\text{ minutos}$ para obter $250\\text{ minutos}$ e converta em horas e minutos.",
            "sol": "Calculando o tempo total em minutos:\n\n$$t = 30 \\cdot \\frac{25}{3} = 250\\text{ minutos}$$\n\nComo $240\\text{ minutos} = 4\\text{ horas}$, temos **$4\\text{ horas e } 10\\text{ minutos}$**.\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nmins = int(30 * Fraction(25, 3))\nh, m = divmod(mins, 60)\nRESULT = f'{h}h{m:02d}'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({'0h30', RESULT, '1h20', '8h20', '24h00'}) == 5\n",
            "exp": "4h10",
        },
    ]

    cards: list[dict] = []
    candidates: list[dict] = []

    for idx, spc in enumerate(specs, start=1):
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = spc["fig"] is not None
        vis_style = "ilustracao_contextualizada" if has_fig else "texto_puro"
        cards.append(
            {
                "officialRefId": spc["ref"],
                "olympiad": "oba",
                "area": spc["area"],
                "targetLevel": spc["level"],
                "targetPhase": "Fase Única",
                "targetType": "multipla_escolha",
                "topic": spc["topic"],
                "subtopic": spc["sub"],
                "difficulty": spc["diff"],
                "coreSkill": spc["skill"],
                "mathematicalOrScientificMechanism": spc["mech"],
                "givenStructure": spc["given"],
                "askedStructure": spc["asked"],
                "inversionDirective": spc["inv"],
                "requiresFigure": has_fig,
                "figureArchetype": "ilustracao_espacial_oba" if has_fig else "",
                "visualStyle": vis_style,
                "abstractionProfile": "astronomia_astronautica_contextualizada",
                "sourceKind": "metadata_only",
                "createdAt": now,
            }
        )

        fig_obj = None
        if has_fig:
            fname, alt, cap = spc["fig"]
            fig_obj = {"url": f"/figures/oba/{fname}", "alt": alt, "caption": cap}

        candidates.append(
            {
                "candidateId": cid,
                "officialRefId": spc["ref"],
                "batchId": BATCH_ID,
                "contextDomain": spc["ctx_dom"],
                "contextScenario": spc["ctx_scen"],
                "question": {
                    "title": spc["title"],
                    "statement": spc["stmt"],
                    "olympiad": "oba",
                    "level": spc["level"],
                    "topic": spc["topic"],
                    "subtopic": spc["sub"],
                    "competency": "",
                    "difficulty": spc["diff"],
                    "type": "multipla_escolha",
                    "options": spc["opts"],
                    "correctOption": spc["ans"],
                    "hint": spc["hint"],
                    "authorSolution": spc["sol"],
                    "figure": fig_obj,
                    "isOriginal": True,
                    "sourceNote": "Questão autoral PreparOlímpia.",
                    "published": False,
                },
                "proofCode": spc["proof"],
                "proofExpectedAnswer": spc["exp"],
                "figureSpec": {"file": spc["fig"][0]} if has_fig else None,
                "validationStatus": "pending",
                "validationNotes": [],
                "visualQaStatus": "pending" if has_fig else "not_applicable",
                "visualQaNotes": [],
                "auditStatus": "pending",
                "auditResult": None,
                "createdAt": now,
            }
        )

    return cards, candidates


def main() -> None:
    cards, candidates = build_items()
    cards_dir = WORK_DIR / "02_abstract_cards"
    staging_dir = WORK_DIR / "03_staging_candidates" / BATCH_ID
    figures_dir = staging_dir / "figures" / "oba"
    cards_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    (cards_dir / f"{BATCH_ID}_cards.json").write_text(
        json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (staging_dir / f"{BATCH_ID}.json").write_text(
        json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for fname, builder in FIGURES.items():
        (figures_dir / fname).write_text(builder(), encoding="utf-8")

    print(json.dumps({"batchId": BATCH_ID, "cards": len(cards), "candidates": len(candidates), "figures": len(FIGURES)}))


if __name__ == "__main__":
    main()
