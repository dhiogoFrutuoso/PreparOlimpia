"""Gerador autoral do lote oba_b5 (25 questões — OBA Níveis 3, 4 e 1)."""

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

BATCH_ID = "oba_b5"
S = THEMES["oba_espacial"]
STARS = [
    (24, 22, 1.2), (88, 36, 1.4), (172, 20, 1.1), (268, 26, 1.5),
    (352, 22, 1.2), (390, 56, 1.0), (42, 198, 1.3), (144, 212, 1.1),
    (306, 208, 1.4), (376, 190, 1.2),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_camadas_sol() -> str:
    s = space_canvas(420, 240, "Corte esquemático das camadas do Sol: núcleo, zona radiativa, zona convectiva, fotosfera e coroa solar.")
    cx, cy = 148, 124
    # Coroa, fotosfera, convectiva, radiativa, núcleo
    s.circle(cx, cy, 86, fill=S["sun_glow"], fill_opacity=0.22, stroke=S["sun_glow"], stroke_width=1.2, dash="4 3")
    s.circle(cx, cy, 68, fill=S["sun_mid"], stroke=S["sun_core"], stroke_width=1.6)
    s.circle(cx, cy, 52, fill="#f97316", stroke="none")
    s.circle(cx, cy, 34, fill="#facc15", stroke="none")
    s.circle(cx, cy, 17, fill="#fef9c3", stroke="none")
    # Legendas à direita
    labels = [
        (52, "Núcleo (~15×10⁶ K)", "#fef9c3", (cx + 12, cy - 8)),
        (88, "Zona Radiativa", "#facc15", (cx + 26, cy - 16)),
        (124, "Zona Convectiva", "#f97316", (cx + 46, cy)),
        (160, "Fotosfera (~5 800 K)", S["sun_core"], (cx + 64, cy + 20)),
        (196, "Coroa (>10⁶ K)", "#fca5a5", (cx + 80, cy + 36)),
    ]
    for ly, txt, col, (px, py) in labels:
        s.line(px, py, 248, ly - 4, stroke=col, stroke_width=1.3, dash="3 2")
        s.text(254, ly, txt, size=11, weight=700, fill=col, anchor="start")
    s.text(148, 24, "Estrutura Interna e Atmosfera Solar", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_rede_dsn() -> str:
    s = space_canvas(400, 240, "Terra vista do polo com três estações de antenas parabólicas espaçadas em 120 graus de longitude para cobertura contínua.")
    cx, cy, r = 200, 140, 46
    s.circle(cx, cy, r, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.0)
    s.circle(cx, cy, 4, fill=S["sun_core"])
    stations = [
        (90, "Espanha (Madri)", 58, 4),
        (210, "Califórnia (EUA)", -32, 22),
        (330, "Austrália (Camberra)", 32, 22),
    ]
    for deg, name, ox, oy in stations:
        rad = math.radians(-deg)
        sx = cx + r * math.cos(rad)
        sy = cy + r * math.sin(rad)
        ex = cx + (r + 28) * math.cos(rad)
        ey = cy + (r + 28) * math.sin(rad)
        s.line(cx, cy, sx, sy, stroke=S["orbit"], stroke_width=1.3, dash="3 2")
        s.arrow(sx, sy, ex, ey, stroke=S["sun_core"], stroke_width=1.8, head_size=6)
        s.circle(sx, sy, 5, fill=S["rocket_gold"], stroke=S["ink_light"], stroke_width=1.1)
        s.text(ex + ox, ey + oy, name, size=11, weight=700, fill=S["ink_light"])
    s.text(cx, 26, "Rede de Espaço Profundo: 3 estações a 120°", size=12, weight=700, fill=S["sun_core"])
    s.text(cx, cy + 16, "120°", size=10, weight=700, fill=S["ink_light"])
    return s.render()


def svg_hohmann() -> str:
    s = space_canvas(420, 230, "Transferência elíptica de Hohmann ligando tangencialmente uma órbita circular interna a uma órbita circular externa com duas queimas de motor.")
    cx, cy = 190, 120
    r1, r2 = 34, 86
    s.circle(cx, cy, r2, fill="none", stroke=S["orbit"], stroke_width=1.6, dash="4 3")
    s.circle(cx, cy, r1, fill="none", stroke=S["earth_atmo"], stroke_width=1.6, dash="4 3")
    # Elipse de Hohmann: tangente em (cx - r1, cy) e (cx + r2, cy)
    ex = cx + (r2 - r1) / 2
    ea = (r1 + r2) / 2
    eb = math.sqrt(r1 * r2)
    s.ellipse(ex, cy, ea, eb, fill="none", stroke=S["sun_core"], stroke_width=2.3)
    s.circle(cx, cy, 14, fill=S["earth_ocean"], stroke=S["ink_light"], stroke_width=1.2)
    p1 = (cx - r1, cy)
    p2 = (cx + r2, cy)
    s.circle(p1[0], p1[1], 5, fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.1)
    s.circle(p2[0], p2[1], 5, fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.1)
    s.text(p1[0] - 46, p1[1] - 12, "1ª queima", size=11, weight=700, fill="#fca5a5")
    s.text(p2[0] + 54, p2[1] + 4, "2ª queima", size=11, weight=700, fill="#fca5a5")
    s.text(210, 26, "Órbita de Transferência de Hohmann", size=13, weight=700, fill=S["ink_light"])
    s.text(336, 174, "Menor gasto Δv", size=11, weight=700, fill=S["sun_core"])
    return s.render()


FIGURES = {
    "oba-b5-13-camadas-sol.svg": svg_camadas_sol,
    "oba-b5-17-rede-dsn.svg": svg_rede_dsn,
    "oba-b5-19-hohmann.svg": svg_hohmann,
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
        # 01 - Nível 3 | astronautica-aprofundamento | conquista-espaco-exploracao-marte | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q08",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "conquista-espaco-exploracao-marte",
            "skill": "Escolha da Cratera Jezero em Marte pela presença de antigo delta fluvial.",
            "mech": "Rochas sedimentares de antigos lagos preservam eventuais bioassinaturas microbianas.",
            "given": "Escolha do local de pouso do rover Perseverance em Marte (Cratera Jezero).",
            "asked": "Critério geológico e astrobiológico que motivou essa escolha.",
            "inv": "Planejamento de coleta de amostras rochosas em Marte.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "exploração geológica da Cratera Jezero em Marte",
            "title": "Por que o rover Perseverance pousou na Cratera Jezero",
            "stmt": "Ao definir o local de pouso do rover **Perseverance** em Marte, os cientistas escolheram a **Cratera Jezero**, onde imagens orbitais revelaram um antigo delta fluvial esculpido há bilhões de anos.\n\nQual é o principal motivo astrobiológico para investigar um antigo delta de rio em Marte?",
            "opts": opt(
                "Sedimentos depositados por água líquida em antigos lagos são ambientes ideais para preservar eventuais sinais de vida microbiana passada",
                "A cratera contém atualmente um oceano profundo de água líquida navegável",
                "É o único ponto de Marte onde existe atmosfera respirável para humanos",
                "O local fica protegido contra toda a radiação do Sol por uma floresta fóssil",
                "A gravidade dentro da cratera é igual à da Terra",
            ),
            "ans": "A",
            "hint": "Na Terra, rochas sedimentares formadas no fundo de antigos lagos e deltas fluviais são os melhores arquivos naturais de fósseis microscópicos.",
            "sol": "A água líquida é fundamental para a vida como a conhecemos, e depósitos sedimentares de antigos **deltas fluviais** preservam com eficiência minerais hidratados e possíveis **bioassinaturas microbianas**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'sedimentos_agua_bioassinaturas'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "sedimentos_agua_bioassinaturas",
        },
        # 02 - Nível 3 | astronautica-aprofundamento | programa-espacial-brasileiro | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q09",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "programa-espacial-brasileiro",
            "skill": "Papel dos foguetes de sondagem brasileiros (VS-30 e VSB-30) em voos suborbitais.",
            "mech": "Voos parabólicos acima de 100 km oferecem vários minutos de microgravidade para experimentos científicos.",
            "given": "Lançamento de foguete de sondagem brasileiro VSB-30 usado no Brasil e na Europa.",
            "asked": "Finalidade científica principal de um foguete de sondagem suborbital.",
            "inv": "Operação científica de foguetes de sondagem do programa espacial brasileiro.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "experimentos de microgravidade em foguete de sondagem VSB-30",
            "title": "Experimentos de microgravidade no foguete brasileiro VSB-30",
            "stmt": "Desenvolvido pela engenharia aeroespacial brasileira (IAE) em parceria internacional, o foguete de sondagem **VSB-30** já realizou dezenas de lançamentos bem-sucedidos no Brasil e na Europa.\n\nQual é a finalidade científica típica de um foguete de sondagem suborbital como o VSB-30?",
            "opts": opt(
                "Colocar satélites geoestacionários de 5 toneladas a 36 000 km",
                "Transportar tripulações humanas em missões até Marte",
                "Elevar cargas científicas acima da atmosfera densa em trajetória parabólica, proporcionando minutos de ambiente de microgravidade antes da recuperação por paraquedas",
                "Derrubar meteoroides antes que entrem na órbita de Júpiter",
                "Manter-se em órbita permanente por 20 anos sem retornar ao solo",
            ),
            "ans": "C",
            "hint": "Foguetes de sondagem não entram em órbita permanente: sobem acima de $100\\text{ km}$ em voo suborbital e retornam trazendo os experimentos.",
            "sol": "Foguetes de sondagem como o **VSB-30** realizam voos **suborbitais** acima da atmosfera, oferecendo cerca de $6\\text{ minutos}$ de microgravidade de alta qualidade para experimentos de física, materiais e biologia, retornando depois com paraquedas.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'suborbital_microgravidade'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "suborbital_microgravidade",
        },
        # 03 - Nível 3 | astronautica-aprofundamento | efeito-estufa-camada-ozonio | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q10",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "efeito-estufa-camada-ozonio",
            "skill": "Impacto dos gases CFC sobre o ozônio estratosférico e sucesso do Protocolo de Montreal.",
            "mech": "Átomos de cloro liberados de CFCs catalisam a destruição de O3; proibição global permitiu recuperação.",
            "given": "Monitoramento por satélite do afinamento da camada de ozônio sobre a Antártida.",
            "asked": "Substâncias químicas banidas internacionalmente pelo Protocolo de Montreal para recuperar o ozônio.",
            "inv": "Acompanhamento orbital da recuperação da camada de ozônio.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "recuperação da camada de ozônio monitorada por satélites",
            "title": "O Protocolo de Montreal e a recuperação do ozônio",
            "stmt": "Desde a década de 1980, satélites ambientais acompanham o afinamento sazonal da camada de ozônio sobre a Antártida. Graças a um tratado internacional assinado em 1987 (Protocolo de Montreal), medições recentes confirmam a recuperação gradual dessa proteção atmosférica.\n\nQual grupo de substâncias artificiais teve sua produção banida por esse tratado por destruir moléculas de ozônio ($\\text{O}_3$) na estratosfera?",
            "opts": opt(
                "Vapor de água destilada e oxigênio medicinal",
                "Gás hélio usado em balões festivos",
                "Nitrogênio molecular natural do ar",
                "Poeira vulcânica de silício",
                "Clorofluorcarbonetos (CFCs) e compostos halogenados semelhantes",
            ),
            "ans": "E",
            "hint": "Esses gases eram usados em antigos aerossóis e refrigeradores e liberavam átomos de cloro na alta atmosfera.",
            "sol": "Os **clorofluorcarbonetos (CFCs)** atingiam a estratosfera, onde a radiação ultravioleta liberava radicais de cloro que destruíam cataliticamente milhares de moléculas de $\\text{O}_3$. Seu banimento pelo Protocolo de Montreal é um dos maiores sucessos da cooperação científica ambiental.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'CFCs'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "CFCs",
        },
        # 04 - Nível 3 | astronautica-aprofundamento | corpo-humano-no-espaco | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q11",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "corpo-humano-no-espaco",
            "skill": "Impacto dos 16 amanheceres diários na ISS sobre o ciclo circadiano (sono) dos astronautas.",
            "mech": "Período orbital de ~90 min gera 16 voltas em 24 horas, exigindo controle artificial de luz e rotina UTC.",
            "given": "A Estação Espacial Internacional completa uma órbita a cada 90 minutos.",
            "asked": "Quantos nasceres do Sol um astronauta pode presenciar em 24 horas e qual o efeito no sono.",
            "inv": "Gestão do ciclo sono-vigília de tripulações na ISS.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "ciclo circadiano e 16 amanheceres diários na ISS",
            "title": "Dormindo com 16 amanheceres por dia na estação espacial",
            "stmt": "Em sua órbita baixa a cerca de $400\\text{ km}$ de altitude, a Estação Espacial Internacional completa uma volta em torno do planeta a cada $90\\text{ minutos}$ ($1{,}5\\text{ hora}$).\n\nQuantas voltas completas (e quantos nasceres do Sol) os astronautas presenciam em um período de $24\\text{ horas}$, e como lidam com isso para dormir?",
            "opts": opt(
                "4 voltas; dormem apenas uma vez por semana",
                "16 voltas; seguem um relógio padrão de 24 horas (UTC) com iluminação interna controlada e cabines escuras",
                "24 voltas; acordam a cada 30 minutos para acompanhar cada amanhecer",
                "1 volta; vivem exatamente o mesmo dia e noite de Brasília",
                "48 voltas; não precisam dormir em microgravidade",
            ),
            "ans": "B",
            "hint": "Divida $24\\text{ horas}$ por $1{,}5\\text{ hora}$ (ou $1\\,440\\text{ minutos}$ por $90\\text{ minutos}$).",
            "sol": "Dividindo $24\\text{ h}$ por $1{,}5\\text{ h}$ por órbita, obtemos $\\frac{24}{1{,}5} = 16$ órbitas (e $16$ amanheceres) por dia. Para proteger o **ritmo circadiano**, a tripulação segue um cronograma fixo de $24\\text{ h}$ (tempo UTC) com iluminação LED regulável e compartimentos escurecidos.\n\nAlternativa correta: B.",
            "proof": "orbits = (24 * 60) // 90\nRESULT = str(orbits)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({4, orbits, 24, 1, 48}) == 5\n",
            "exp": "16",
        },
        # 05 - Nível 3 | astronautica-aprofundamento | foguetes-historicos-e-atuais | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 3:Q12",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "foguetes-historicos-e-atuais",
            "skill": "Identificação histórica do foguete Saturn V no programa lunar Apollo.",
            "mech": "Lançador superpesado de três estágios que levou os astronautas das missões Apollo à Lua.",
            "given": "Descrição do veículo lançador de 110 m e cinco motores F-1 no primeiro estágio.",
            "asked": "Nome do foguete histórico e do programa espacial ao qual pertenceu.",
            "inv": "Estudo comparativo entre Saturn V e lançadores lunares contemporâneos (SLS/Starship).",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "características técnicas do foguete Saturn V",
            "title": "O gigante de 110 metros que levou humanos à Lua",
            "stmt": "Com aproximadamente $110\\text{ metros}$ de altura, três estágios propulsivos e cinco gigantescos motores F-1 no primeiro estágio, um célebre foguete superpesado foi responsável por lançar todas as missões tripuladas que pousaram na Lua entre 1969 e 1972.\n\nQual é o nome desse foguete e do programa espacial que ele impulsionou?",
            "opts": opt(
                "Vostok-K, do programa Mir",
                "Ariane 5, do programa Voyager",
                "Sputnik-2, do programa Gemini",
                "Saturn V, do programa Apollo",
                "VLS-1, do programa Skylab",
            ),
            "ans": "D",
            "hint": "O nome do foguete homenageia o sexto planeta do Sistema Solar seguido do algarismo romano V.",
            "sol": "O foguete superpesado que impulsionou as missões tripuladas à Lua foi o **Saturn V**, peça central do **programa Apollo**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Saturn_V:Apollo'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Saturn_V:Apollo",
        },
        # 06 - Nível 4 | astronomia-ensino-medio | coordenadas-solsticios-equinocios-mares | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q01",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Conversão de Ascensão Reta (em horas) para graus na esfera celeste.",
            "mech": "24 horas de Ascensão Reta correspondem a 360° => 1 hora = 15°.",
            "given": "Duas estrelas sobre o equador celeste com ascensões retas AR1 = 4h e AR2 = 10h.",
            "asked": "Separação angular em graus entre essas duas estrelas ao longo do equador celeste.",
            "inv": "Planejamento de apontamento telescópico em coordenadas equatoriais.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "conversão de ascensão reta em graus no equador celeste",
            "title": "Separação angular em ascensão reta no equador celeste",
            "stmt": "No sistema de coordenadas equatoriais celestes, a **ascensão reta** ($\\alpha$) é medida ao longo do equador celeste de $0\\text{ h}$ a $24\\text{ h}$, completando os $360^\\circ$ da circunferência.\n\nDuas estrelas situadas sobre o equador celeste ($\\delta = 0^\\circ$) possuem ascensões retas $\\alpha_1 = 4\\text{ h}$ e $\\alpha_2 = 10\\text{ h}$. Qual é a separação angular entre elas, em graus?",
            "opts": opt("$60^\\circ$", "$90^\\circ$", "$75^\\circ$", "$105^\\circ$", "$120^\\circ$"),
            "ans": "B",
            "hint": "Como $24\\text{ h} = 360^\\circ$, cada $1\\text{ h}$ de ascensão reta equivale a $15^\\circ$; multiplique a diferença $\\Delta \\alpha = 6\\text{ h}$ por $15^\\circ/\\text{h}$.",
            "sol": "Cada hora de ascensão reta corresponde a $\\frac{360^\\circ}{24} = 15^\\circ$.\n\nComo $\\Delta \\alpha = 10\\text{ h} - 4\\text{ h} = 6\\text{ h}$, a separação angular sobre o equador celeste é:\n\n$$\\Delta \\theta = 6 \\cdot 15^\\circ = 90^\\circ$$\n\nAlternativa correta: B.",
            "proof": "ang = (10 - 4) * (360 // 24)\nRESULT = str(ang)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({60, ang, 75, 105, 120}) == 5\n",
            "exp": "90",
        },
        # 07 - Nível 4 | astronomia-ensino-medio | leis-de-kepler | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q02",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "leis-de-kepler",
            "skill": "Conservação do momento angular orbital r_p * v_p = r_a * v_a entre periélio e afélio.",
            "mech": "Razão inversa entre velocidades e distâncias nos extremos da elipse.",
            "given": "Cometa com r_a = 3 r_p e velocidade no afélio v_a = 12 km/s.",
            "asked": "Velocidade do cometa ao passar pelo periélio em km/s.",
            "inv": "Cálculo dinâmico de passagem periélica de cometa excêntrico.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "conservação do momento angular orbital em cometa",
            "title": "Velocidade no periélio por conservação do momento angular",
            "stmt": "Em qualquer trajetória fechada em volta de uma estrela, a conservação do momento angular assegura que nos dois extremos vale $r_p \\cdot v_p = r_a \\cdot v_a$.\n\nUm cometa passa pelo afélio a uma distância $r_a$ igual ao triplo de sua distância no periélio ($r_a = 3r_p$), movendo-se no afélio com rapidez $v_a = 12\\text{ km/s}$. Qual é sua rapidez $v_p$ ao cruzar o periélio?",
            "opts": opt("$4\\text{ km/s}$", "$12\\text{ km/s}$", "$24\\text{ km/s}$", "$36\\text{ km/s}$", "$108\\text{ km/s}$"),
            "ans": "D",
            "hint": "Substitua $r_a = 3r_p$ em $r_p v_p = r_a v_a$ e cancele $r_p$.",
            "sol": "Da relação $r_p v_p = r_a v_a$ com $r_a = 3r_p$:\n\n$$r_p v_p = (3r_p) \\cdot 12 \\implies v_p = 3 \\cdot 12 = 36\\text{ km/s}$$\n\nAlternativa correta: D.",
            "proof": "vp = 3 * 12\nRESULT = str(vp)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({4, 12, 24, vp, 108}) == 5\n",
            "exp": "36",
        },
        # 08 - Nível 4 | astronomia-ensino-medio | gravitacao-forca-peso | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q03",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "gravitacao-forca-peso",
            "skill": "Análise proporcional da Lei da Gravitação Universal F = G M m / d^2.",
            "mech": "Quadruplicar uma massa e dobrar a distância mantém o módulo da força inalterado (4 / 2^2 = 1).",
            "given": "Dois corpos celestes inicialmente atraídos por força F; uma massa quadruplica e a separação dobra.",
            "asked": "Nova intensidade da força gravitacional em função de F.",
            "inv": "Comparação entre dois sistemas binários hipotéticos.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "escalonamento da Lei da Gravitação Universal em sistema binário",
            "title": "Escalonamento da atração gravitacional em sistema binário",
            "stmt": "Dois asteroides de massas $M$ e $m$, separados por uma distância $d$, atraem-se com força gravitacional de intensidade $F$. Considere um segundo par de asteroides cujas massas são $4M$ e $m$, separados por uma distância $2d$.\n\nQual é a intensidade $F'$ da força gravitacional nesse segundo par, em termos de $F$?",
            "opts": opt("$F$", "$2F$", "$4F$", "$\\frac{F}{2}$", "$\\frac{F}{4}$"),
            "ans": "A",
            "hint": "Substitua $M' = 4M$ e $d' = 2d$ na lei $F' = G\\frac{M'm}{(d')^2}$ e simplifique o fator $\\frac{4}{2^2}$.",
            "sol": "Aplicando a Lei da Gravitação Universal ao segundo par:\n\n$$F' = G\\frac{(4M)m}{(2d)^2} = G\\frac{4Mm}{4d^2} = G\\frac{Mm}{d^2} = F$$\n\nA força permanece exatamente igual a $F$.\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nratio = Fraction(4, 2**2)\nRESULT = str(int(ratio)) + 'F'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '2F', '4F', 'F/2', 'F/4'}) == 5\n",
            "exp": "1F",
        },
        # 09 - Nível 4 | astronomia-ensino-medio | brilho-fluxo-magnitude-luminosidade | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q04",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Definição padronizada de magnitude absoluta estelar à distância de referência de 10 parsecs.",
            "mech": "Magnitude absoluta M remove o efeito da distância padronizando todas as estrelas a d = 10 pc.",
            "given": "Necessidade de comparar o brilho intrínseco real de estrelas situadas a distâncias diversas.",
            "asked": "Distância padrão de referência usada na definição de magnitude absoluta.",
            "inv": "Padronização fotométrica de catálogos estelares em astrofísica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "definição da distância padrão da magnitude absoluta estelar",
            "title": "A distância padrão na definição de magnitude absoluta",
            "stmt": "Para comparar o brilho real de estrelas que estão a distâncias muito diferentes da Terra, os astrofísicos definem a **magnitude absoluta** ($M$): ela corresponde à magnitude aparente que uma estrela exibiria caso fosse imaginariamente colocada a uma mesma distância padrão de referência.\n\nQual é essa distância padrão adotada internacionalmente para definir a magnitude absoluta?",
            "opts": opt("$1\\text{ UA}$", "$1\\text{ ano-luz}$", "$1\\text{ parsec}$", "$100\\text{ anos-luz}$", "$10\\text{ parsecs}$"),
            "ans": "E",
            "hint": "Essa distância de referência equivale a aproximadamente $32{,}6\\text{ anos-luz}$, sendo uma potência inteira de $10$ em parsecs.",
            "sol": "Por convenção internacional da União Astronômica Internacional, a **magnitude absoluta** ($M$) é a magnitude aparente que um astro teria se estivesse posicionado exatamente a **$10\\text{ parsecs}$** ($\\approx 32{,}6\\text{ anos-luz}$) do observador.\n\nAlternativa correta: E.",
            "proof": "RESULT = '10_parsecs'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "10_parsecs",
        },
        # 10 - Nível 4 | astronomia-ensino-medio | unidades-de-distancia | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q05",
            "level": "Nível 4", "area": "astronomia", "diff": "facil", "topic": "astronomia-ensino-medio", "sub": "unidades-de-distancia",
            "skill": "Conversão de distância extragaláctica de megaparsecs para milhões de anos-luz.",
            "mech": "Multiplicação de 0,8 Mpc por 3,26 anos-luz/pc.",
            "given": "Galáxia vizinha a 0,8 Mpc adotando 1 pc = 3,26 anos-luz.",
            "asked": "Distância em milhões de anos-luz.",
            "inv": "Conversão de catálogo extragaláctico para divulgação científica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "conversão de distância da galáxia de Andrômeda de Mpc para anos-luz",
            "title": "Convertendo megaparsecs em milhões de anos-luz",
            "stmt": "Em catálogos astronômicos modernos, a separação até uma galáxia espiral vizinha aparece registrada como $0{,}80\\text{ Mpc}$ ($0{,}80$ milhão de parsecs). Empregando a conversão $1\\text{ pc} = 3{,}26\\text{ al}$, determine esse valor aproximado em **milhões de anos-luz**.",
            "opts": opt("$0{,}25$", "$1{,}63$", "$2{,}61$", "$3{,}26$", "$4{,}08$"),
            "ans": "C",
            "hint": "Multiplique $0{,}80$ por $3{,}26$ (já que ambos os fatores estão na escala de milhões).",
            "sol": "Convertendo diretamente de milhões de parsecs para milhões de anos-luz:\n\n$$d = 0{,}80 \\cdot 3{,}26 = 2{,}608 \\approx 2{,}61\\text{ milhões de anos-luz}$$\n\nAlternativa correta: C.",
            "proof": "val = round(0.80 * 3.26, 2)\nRESULT = f'{val:.2f}'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({'0.25', '1.63', RESULT, '3.26', '4.08'}) == 5\n",
            "exp": "2.61",
        },
        # 11 - Nível 4 | astronomia-ensino-medio | lei-de-hubble | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q06",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "lei-de-hubble",
            "skill": "Interpretação dimensional do inverso da constante de Hubble (Tempo de Hubble).",
            "mech": "Como H_0 tem dimensão [velocidade]/[distância] = [tempo]^-1, 1/H_0 fornece uma escala de tempo da idade cósmica.",
            "given": "Análise dimensional de H_0 = v / d em cosmologia.",
            "asked": "Grandeza física representada pelo inverso 1/H_0 e seu significado cosmológico.",
            "inv": "Estimativa da idade cósmica por análise dimensional da expansão.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "análise dimensional do Tempo de Hubble em cosmologia",
            "title": "O significado físico do inverso da constante de Hubble",
            "stmt": "Na Lei de Hubble-Lemaître ($v = H_0 \\cdot d$), a constante $H_0$ é expressa usualmente em $\\text{km/(s}\\cdot\\text{Mpc)}$. Como tanto o quilômetro quanto o megaparsec são unidades de comprimento, ao cancelar as unidades de comprimento obtém-se que $H_0$ tem dimensão de inverso de tempo ($\\text{s}^{-1}$).\n\nQual grandeza física fundamental é estimada diretamente pelo inverso $t_H = \\frac{1}{H_0}$ (chamado Tempo de Hubble)?",
            "opts": opt(
                "A massa total dos buracos negros da Via Láctea",
                "A temperatura atual da superfície solar",
                "A separação média entre nosso planeta e o Sol",
                "A ordem de grandeza da idade do Universo em expansão (cerca de 14 bilhões de anos)",
                "A densidade média da atmosfera terrestre",
            ),
            "ans": "D",
            "hint": "Em movimento uniforme de afastamento ($d = v \\cdot t$), o quociente $\\frac{d}{v} = \\frac{1}{H_0}$ estima há quanto tempo as galáxias estavam todas juntas.",
            "sol": "Se $v = H_0 d$, então em expansão aproximada constante o tempo decorrido desde o início da expansão é $t_H = \\frac{d}{v} = \\frac{1}{H_0}$. Para $H_0 \\approx 70\\text{ km/(s}\\cdot\\text{Mpc)}$, obtém-se $t_H \\approx 14\\text{ bilhões de anos}$ — a escala da **idade do Universo**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'idade_do_Universo'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "idade_do_Universo",
        },
        # 12 - Nível 4 | astronomia-ensino-medio | ondas-espectro-eletromagnetico-doppler | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q07",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "ondas-espectro-eletromagnetico-doppler",
            "skill": "Cálculo da frequência de rádio da linha de 21 cm do hidrogênio neutro via c = λ f.",
            "mech": "f = c / λ com c = 3,0 x 10^8 m/s e λ = 0,20 m (aproximação limpa) => 1,5 GHz.",
            "given": "Sinal de radioastronomia com comprimento de onda λ = 20 cm (0,20 m).",
            "asked": "Frequência sintonizada no radiotelescópio em gigahertz (GHz).",
            "inv": "Sintonia de radiotelescópio para mapeamento de nuvens de hidrogênio galáctico.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo de frequência em radioastronomia galáctica",
            "title": "Sintonia de frequência em um radiotelescópio",
            "stmt": "Um radiotelescópio mapeia nuvens frias de hidrogênio na Via Láctea captando ondas de rádio de comprimento de onda $\\lambda = 20\\text{ cm}$ ($0{,}20\\text{ m}$). Adotando $c = 3{,}0 \\times 10^8\\text{ m/s}$ na relação $c = \\lambda \\cdot f$, qual frequência $f$ o receptor deve sintonizar, em gigahertz ($1\\text{ GHz} = 10^9\\text{ Hz}$)?",
            "opts": opt("$1{,}5\\text{ GHz}$", "$0{,}6\\text{ GHz}$", "$1{,}0\\text{ GHz}$", "$6{,}0\\text{ GHz}$", "$15{,}0\\text{ GHz}$"),
            "ans": "A",
            "hint": "Calcule $f = \\frac{3{,}0 \\times 10^8}{0{,}20}$ em hertz e divida por $10^9$ para expressar em GHz.",
            "sol": "Usando $f = \\frac{c}{\\lambda}$:\n\n$$f = \\frac{3{,}0 \\times 10^8}{0{,}20} = 1{,}5 \\times 10^9\\text{ Hz} = 1{,}5\\text{ GHz}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nf_ghz = Fraction(3 * 10**8, Fraction(2, 10)) / 10**9\nRESULT = f'{float(f_ghz):.1f}'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '0.6', '1.0', '6.0', '15.0'}) == 5\n",
            "exp": "1.5",
        },
        # 13 - Nível 4 | astronomia-ensino-medio | calor-magnetismo-manchas-solares | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q08",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "calor-magnetismo-manchas-solares",
            "skill": "Estrutura física das camadas solares e aquecimento da coroa solar.",
            "mech": "Fotosfera (~5.800 K) emite a luz visível; coroa externa atinge milhões de kelvin visível em eclipses totais.",
            "given": "Esquema das camadas do Sol: núcleo, zona radiativa, zona convectiva, fotosfera e coroa.",
            "asked": "Camada mais externa da atmosfera solar observada como halo perolado durante eclipses solares totais.",
            "inv": "Estudo da atmosfera solar por coronógrafos e sondas solares.",
            "fig": ("oba-b5-13-camadas-sol.svg", "Corte das camadas do Sol destacando núcleo, zona radiativa, zona convectiva, fotosfera e coroa solar.", "Camadas internas e atmosfera externa do Sol."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "estrutura em camadas do Sol e observação da coroa solar",
            "title": "A coroa solar e a estrutura térmica do Sol",
            "stmt": "O esquema ilustra as principais camadas do Sol, desde o núcleo onde ocorre a fusão nuclear até sua atmosfera mais externa, que surpreendentemente ultrapassa $1\\text{ milhão de kelvin}$ (muito mais quente que a fotosfera de $\\sim 5\\,800\\text{ K}$).\n\nComo se denomina essa camada atmosférica externa e em qual ocasião ela torna-se perceptível a olho nu da Terra?",
            "opts": opt(
                "Núcleo convectivo; perceptível durante qualquer meio-dia comum",
                "Fotosfera interna; perceptível durante eclipses lunares",
                "Coroa solar; perceptível como um halo perolado durante a fase total de um ocultamento solar pela Lua",
                "Litosfera solar; perceptível apenas no solstício de inverno",
                "Cinturão de Kuiper; perceptível durante a fase de Lua Nova",
            ),
            "ans": "C",
            "hint": "Essa camada tem o mesmo nome de um ornamento real e só deixa de ser ofuscada pela fotosfera quando a Lua cobre todo o disco solar.",
            "sol": "A camada mais externa e rarefeita da atmosfera do Sol é a **coroa solar**. Embora muito quente (milhões de kelvin), seu brilho é fraco comparado ao da fotosfera, tornando-se visível a olho nu apenas durante a totalidade de um **eclipse solar total** (ou com coronógrafos).\n\nAlternativa correta: C.",
            "proof": "RESULT = 'coroa_solar_eclipse_total'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "coroa_solar_eclipse_total",
        },
        # 14 - Nível 4 | astronomia-ensino-medio | evolucao-estelar-estagios-finais | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q09",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "evolucao-estelar-estagios-finais",
            "skill": "Natureza física dos pulsares como estrelas de nêutrons magnetizadas em rápida rotação.",
            "mech": "Feixes eletromagnéticos emitidos pelos polos magnéticos varrem o espaço periodicamente como um farol.",
            "given": "Detecção de pulsos de rádio extremamente regulares a cada fração de segundo (descoberta de Jocelyn Bell Burnell).",
            "asked": "Objeto astrofísico responsável por esse efeito de farol cósmico.",
            "inv": "História da radioastronomia e física dos pulsares.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "descoberta e física dos pulsares na radioastronomia",
            "title": "Os faróis cósmicos descobertos pela radioastronomia",
            "stmt": "Em 1967, a astrofísica **Jocelyn Bell Burnell** detectou pulsos de rádio com regularidade impressionante (precisão comparável à de relógios atômicos) vindos de um ponto fixo do céu. Hoje sabemos que tais sinais são produzidos por remanescentes ultradensos de supernovas cujo eixo magnético inclinado varre o espaço como um farol marítimo.\n\nQue tipo de objeto astrofísico produz esse fenômeno?",
            "opts": opt(
                "Planetas rochosos com atmosfera de metano",
                "Cometas periódicos do Cinturão de Asteroides",
                "Anãs marrons recém-formadas em berçários estelares",
                "Galáxias espirais inteiras girando a cada milissegundo",
                "Pulsares (estrelas de nêutrons fortemente magnetizadas em rápida rotação)",
            ),
            "ans": "E",
            "hint": "O nome desses objetos vem de \"pulsating radio source\", e eles são estrelas de nêutrons de cerca de $20\\text{ km}$ de diâmetro girando velozmente.",
            "sol": "Os **pulsares** são **estrelas de nêutrons** altamente magnetizadas resultantes de supernovas. Por conservação do momento angular durante o colapso, giram muito depressa e emitem feixes de radiação pelos polos magnéticos, gerando pulsos periódicos cada vez que o feixe cruza a Terra.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'pulsares_estrelas_neutrons'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "pulsares_estrelas_neutrons",
        },
        # 15 - Nível 4 | astronomia-ensino-medio | origem-sistema-solar-universo | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q10",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "origem-sistema-solar-universo",
            "skill": "Papel da Radiação Cósmica de Fundo em Micro-ondas (CMB) como prova do Big Bang.",
            "mech": "Fótons primordiais da recombinação (~380 mil anos após Big Bang) estirados pela expansão até ~2,7 K.",
            "given": "Sinal isotrópico de micro-ondas (~2,7 K) detectado em todas as direções do céu por Penzias e Wilson.",
            "asked": "Interpretação cosmológica correta da Radiação Cósmica de Fundo.",
            "inv": "Estudo da cosmologia observacional e do mapa térmico da CMB.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "interpretação cosmológica da Radiação Cósmica de Fundo",
            "title": "O eco térmico primordial do Universo em micro-ondas",
            "stmt": "Em 1964, Arno Penzias e Robert Wilson detectaram um ruído uniforme de micro-ondas vindo de todas as direções do espaço, correspondente a um corpo negro com temperatura de aproximadamente $2{,}7\\text{ K}$: o **fundo cósmico em micro-ondas (CMB)**.\n\nQual é o significado cosmológico desse sinal?",
            "opts": opt(
                "É o calor refletido exclusivamente pelos oceanos da Terra para o espaço",
                "É a luz remanescente do Universo primordial quente e denso (liberada nos primórdios cósmicos) que foi resfriada e estirada para micro-ondas pela expansão do espaço",
                "É um sinal artificial emitido por satélites de GPS em órbita média",
                "É a radiação produzida apenas pelas manchas solares em anos de máximo solar",
                "É a prova de que o Universo nunca se expandiu nem mudou de temperatura",
            ),
            "ans": "B",
            "hint": "Quando o Universo tinha cerca de $380\\,000$ anos, tornou-se transparente à luz; com a expansão espacial desde então, o comprimento de onda dessa luz esticou até a faixa de micro-ondas.",
            "sol": "A **Radiação Cósmica de Fundo** é o fóssil luminoso do Universo primordial (época da recombinação). A expansão do espaço alongou seus comprimentos de onda ao longo de bilhões de anos, reduzindo sua temperatura equivalente para cerca de $2{,}7\\text{ K}$ — constituindo um dos pilares observacionais do Big Bang.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'luz_primordial_resfriada_expansao'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "luz_primordial_resfriada_expansao",
        },
        # 16 - Nível 4 | astronautica-ensino-medio | corrida-espacial-guerra-fria | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q11",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "corrida-espacial-guerra-fria",
            "skill": "Significado histórico da missão conjunta Apollo-Soyuz (1975).",
            "mech": "Primeiro acoplamento orbital internacional entre espaçonaves dos EUA e da URSS.",
            "given": "Aperto de mãos em órbita entre astronautas americanos e cosmonautas soviéticos em julho de 1975.",
            "asked": "Marco histórico simbolizado pelo Projeto de Teste Apollo-Soyuz.",
            "inv": "Transição da competição da Guerra Fria para a cooperação espacial internacional.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "cooperação orbital na missão Apollo-Soyuz de 1975",
            "title": "O aperto de mãos em órbita da missão Apollo-Soyuz",
            "stmt": "Em julho de 1975, uma cápsula americana **Apollo** e uma cápsula soviética **Soyuz** acoplaram-se em órbita terrestre usando um módulo adaptador especial, permitindo que astronautas e cosmonautas visitassem as naves uns dos outros e realizassem experimentos conjuntos.\n\nO que essa missão simbolizou na história da astronáutica?",
            "opts": opt(
                "O primeiro pouso humano simultâneo em Marte",
                "A inauguração da Estação Espacial Internacional no ano de 1975",
                "A colocação orbital do primeiro artefato Sputnik 1",
                "A proibição definitiva de voos espaciais tripulados",
                "O primeiro voo orbital internacional conjunto entre EUA e URSS, marcando a transição da Corrida Espacial para a cooperação em órbita",
            ),
            "ans": "E",
            "hint": "Unindo as duas grandes potências rivais da Guerra Fria em um acoplamento orbital inédito, a missão abriu caminho para projetos cooperativos futuros como a ISS.",
            "sol": "O **Projeto de Teste Apollo-Soyuz (1975)** realizou o primeiro acoplamento internacional em órbita entre EUA e URSS, simbolizando o encerramento da fase mais aguda da Corrida Espacial e o início da cooperação internacional que culminaria na ISS.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'primeiro_acoplamento_EUA_URSS'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "primeiro_acoplamento_EUA_URSS",
        },
        # 17 - Nível 4 | astronautica-ensino-medio | comunicacao-de-astronautas | Key B
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q12",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "comunicacao-de-astronautas",
            "skill": "Arquitetura geométrica da Rede de Espaço Profundo (3 estações espaçadas em ~120°).",
            "mech": "Espaçamento longitudinal de 120° garante linha de visada contínua com sondas distantes apesar da rotação da Terra.",
            "given": "Esquema polar mostrando três complexos de antenas (Califórnia, Espanha e Austrália) separados por ~120°.",
            "asked": "Motivo geométrico dessa distribuição global em três longitudes equidistantes.",
            "inv": "Engenharia de comunicações da Deep Space Network (DSN).",
            "fig": ("oba-b5-17-rede-dsn.svg", "Terra vista do polo com três estações de antenas parabólicas espaçadas em 120 graus na Califórnia, Espanha e Austrália.", "Distribuição longitudinal a cada 120° na Rede de Espaço Profundo."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "cobertura contínua de antenas na Rede de Espaço Profundo",
            "title": "Por que a Rede de Espaço Profundo usa três estações a 120°",
            "stmt": "Para manter contato com sondas distantes como as Voyager e os rovers em Marte, utiliza-se a **Rede de Espaço Profundo (DSN)**, composta por três grandes complexos de antenas parabólicas situados na Califórnia (EUA), em Madri (Espanha) e em Camberra (Austrália) — separados aproximadamente por $120^\\circ$ de longitude, como mostra o esquema.\n\nPor que essas estações foram distribuídas com cerca de $120^\\circ$ de separação ao redor do globo?",
            "opts": opt(
                "Porque ondas de rádio só conseguem sair da atmosfera em países de clima seco",
                "Para garantir que, conforme a Terra gira, sempre haja pelo menos uma estação com linha de visada direta para qualquer sonda distante 24 horas por dia",
                "Para somar a gravidade dos três continentes e puxar as sondas de volta",
                "Porque cada antena só pode funcionar durante 1 hora por mês",
                "Para evitar que a Lua bloqueie os cabos submarinos entre os continentes",
            ),
            "ans": "B",
            "hint": "Quando uma antena gira para o lado oposto da Terra e perde a visada de uma sonda, outra estação $120^\\circ$ adiante já tem a sonda acima do seu horizonte.",
            "sol": "Como a Terra completa $360^\\circ$ em $24\\text{ h}$, posicionar três complexos de antenas espaçados em $\\frac{360^\\circ}{3} = 120^\\circ$ assegura que, assim que uma sonda se põe no horizonte de uma estação, outra estação assume imediatamente a comunicação — garantindo cobertura ininterrupta **24 horas por dia**.\n\nAlternativa correta: B.",
            "proof": "sep = 360 // 3\nRESULT = f'{sep}deg'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "120deg",
        },
        # 18 - Nível 4 | astronautica-ensino-medio | velocidades-espaciais-escape | Key D
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q13",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "velocidades-espaciais-escape",
            "skill": "Dependência da velocidade orbital circular com o raio: v_c = sqrt(GM/r).",
            "mech": "Quadruplicar o raio orbital reduz a velocidade orbital circular pela metade.",
            "given": "Satélite A em órbita circular de raio r com velocidade 8,0 km/s e satélite B em raio 4r.",
            "asked": "Velocidade orbital circular do satélite B em km/s.",
            "inv": "Comparação cinemática de satélites em órbitas circulares concêntricas.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "comparação de velocidades orbitais em raios distintos",
            "title": "Velocidade orbital circular em função do raio da órbita",
            "stmt": "A rapidez tangencial de um artefato em trajetória circular concêntrica de raio $r$ ao redor de um astro obedece à expressão $v = \\sqrt{\\frac{\\mu}{r}}$, onde $\\mu$ é o parâmetro gravitacional constante do astro central.\n\nSe um satélite $A$ percorre trajetória de raio $r$ com rapidez $v_A = 8{,}0\\text{ km/s}$, qual será a rapidez orbital $v_B$ de um segundo satélite $B$ em trajetória circular de raio $4r$ ao redor do mesmo astro?",
            "opts": opt("$1{,}0\\text{ km/s}$", "$2{,}0\\text{ km/s}$", "$3{,}2\\text{ km/s}$", "$4{,}0\\text{ km/s}$", "$16{,}0\\text{ km/s}$"),
            "ans": "D",
            "hint": "Como $v \\propto \\frac{1}{\\sqrt{r}}$, multiplicar o raio $r$ por $4$ divide a velocidade por $\\sqrt{4} = 2$.",
            "sol": "Comparando as duas órbitas:\n\n$$\\frac{v_B}{v_A} = \\sqrt{\\frac{r}{4r}} = \\frac{1}{2} \\implies v_B = \\frac{8{,}0}{2} = 4{,}0\\text{ km/s}$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nvb = Fraction(8, 2)\nRESULT = f'{float(vb):.1f}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'1.0', '2.0', '3.2', RESULT, '16.0'}) == 5\n",
            "exp": "4.0",
        },
        # 19 - Nível 4 | astronautica-ensino-medio | tipos-de-orbita-controle-orbital | Key A
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q14",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "tipos-de-orbita-controle-orbital",
            "skill": "Compreensão da órbita de transferência de Hohmann com dois impulsos.",
            "mech": "Elipse tangente às órbitas inicial e final economiza propelente com queimas no periastro e apoastro.",
            "given": "Esquema da transferência elíptica de Hohmann entre duas órbitas circulares coplanares.",
            "asked": "Papel das duas queimas propulsivas na transferência de Hohmann.",
            "inv": "Planejamento de manobra orbital eficiente para elevar satélite de LEO para GEO.",
            "fig": ("oba-b5-19-hohmann.svg", "Esquema de transferência elíptica de Hohmann tangente a duas órbitas circulares com primeira e segunda queimas de motor.", "Transferência elíptica de Hohmann com dois impulsos propulsivos."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "manobra de transferência orbital de Hohmann",
            "title": "As duas queimas da transferência orbital de Hohmann",
            "stmt": "Para transferir um satélite de uma órbita circular baixa para uma órbita circular mais alta gastando o mínimo possível de propelente, os engenheiros utilizam a **transferência de Hohmann** ilustrada.\n\nComo atuam os dois acionamentos (queimas) do motor nessa manobra?",
            "opts": opt(
                "A 1ª queima acelera o satélite para colocá-lo na elipse de transferência; ao atingir o ponto mais alto (apogeu), a 2ª queima acelera novamente para circularizar a órbita superior",
                "O motor permanece ligado com potência máxima durante toda a viagem em linha reta",
                "A 1ª queima desliga a gravidade e a 2ª queima faz o satélite cair de volta ao solo",
                "Apenas uma única queima no início já deixa o satélite automaticamente na órbita circular alta",
                "As duas queimas servem apenas para girar o satélite em torno do próprio eixo sem mudar de altitude",
            ),
            "ans": "A",
            "hint": "Sem a 2ª queima no apogeu, o satélite permaneceria na elipse e voltaria a descer até a órbita baixa original.",
            "sol": "Na **transferência de Hohmann**:\n1. A **1ª queima** aumenta a velocidade na órbita baixa, inserindo o satélite na elipse cujo apogeu tangencia a órbita alta;\n2. Ao alcançar o apogeu, a **2ª queima** fornece o impulso adicional necessário para **circularizar** a órbita superior.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'elipse_e_circularizacao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "elipse_e_circularizacao",
        },
        # 20 - Nível 4 | astronautica-ensino-medio | reentrada-atmosferica | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q15",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "reentrada-atmosferica",
            "skill": "Importância do estreito corredor angular de reentrada atmosférica.",
            "mech": "Ângulo muito íngreme gera sobrecarga térmica/G destrutiva; ângulo muito raso faz a cápsula escapar sem capturar.",
            "given": "Planejamento do ângulo de entrada de uma cápsula retornando da Lua (~11 km/s).",
            "asked": "Consequências físicas de errar o corredor de reentrada para mais (muito íngreme) ou para menos (muito raso).",
            "inv": "Controle de trajetória de retorno lunar em cápsula tripulada.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "controle do ângulo do corredor de reentrada lunar",
            "title": "O estreito corredor angular de reentrada atmosférica",
            "stmt": "Uma cápsula tripulada retornando da Lua aproxima-se da atmosfera terrestre a quase $40\\,000\\text{ km/h}$ e precisa acertar um estreito **corredor de reentrada** com precisão de poucos graus.\n\nO que acontece, respectivamente, se o ângulo de entrada na atmosfera for **íngreme demais** ou **raso demais**?",
            "opts": opt(
                "Em ambos os casos a cápsula pousa suavemente no mesmo ponto sem problemas",
                "Se íngreme demais, ela congela; se raso demais, ela derrete instantaneamente",
                "Se íngreme demais, sofre aquecimento e desaceleração (força G) excessivos e destrutivos; se raso demais, não freia o suficiente e pode 'ricochetear' de volta ao espaço",
                "Se íngreme demais, volta para a Lua; se raso demais, atravessa o centro da Terra",
                "O ângulo de entrada é irrelevante porque a atmosfera só começa a 5 km de altitude",
            ),
            "ans": "C",
            "hint": "Pense em uma pedra achatada arremessada sobre a água de um lago: muito inclinada ela afunda bruscamente; rasa demais ela quica na superfície.",
            "sol": "Um ângulo **íngreme demais** mergulha a cápsula rapidamente no ar denso, gerando cargas térmicas e desaceleração (força G) letais. Um ângulo **raso demais** impede frenagem suficiente, podendo fazer a nave ricochetear para uma órbita longa sem suprimentos.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'ingreme_calor_G:raso_ricochete'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "ingreme_calor_G:raso_ricochete",
        },
        # 21 - Nível 4 | astronautica-ensino-medio | proporcao-combustivel-propelente | Key C
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q16",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "proporcao-combustivel-propelente",
            "skill": "Diferença entre motores aeronáuticos (respiradores de ar) e motores-foguete (carregam oxidante próprio).",
            "mech": "No vácuo espacial não há oxigênio atmosférico, obrigando foguetes a transportar combustível + oxidante (propelente).",
            "given": "Comparação entre um avião comercial a jato e um foguete espacial de propelente líquido.",
            "asked": "Por que foguetes carregam tanques gigantescos de oxigênio líquido (LOX) além do combustível.",
            "inv": "Engenharia de propulsão química criogênica em lançadores.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "papel do oxidante líquido em motores-foguete químicos",
            "title": "Por que foguetes carregam seu próprio oxigênio líquido",
            "stmt": "Enquanto um avião a jato carrega apenas combustível (querosene de aviação) em suas asas, um foguete espacial de propulsão química dedica a maior parte de seu volume interno a um enorme tanque de **oxidante** — frequentemente oxigênio líquido (LOX) a $-183^\\circ\\text{C}$.\n\nPor que o foguete precisa transportar seu próprio oxidante junto com o combustível?",
            "opts": opt(
                "Apenas para manter a cabine dos astronautas refrigerada durante o lançamento",
                "Porque o querosene espacial não precisa queimar, apenas congelar",
                "Porque o foguete precisa manter a combustão química mesmo nas camadas rarefeitas da alta atmosfera e no vácuo espacial, onde não há oxigênio livre disponível",
                "Porque o oxigênio da atmosfera terrestre é inflamável demais para foguetes",
                "Para aumentar o peso do foguete e dificultar que ele se desvie com o vento",
            ),
            "ans": "C",
            "hint": "Uma turbina de avião suga oxigênio do ar ao redor para queimar o combustível; o que acontece quando o veículo sobe além da atmosfera?",
            "sol": "A combustão exige **combustível + oxidante**. Diferente de aviões que respiram oxigênio atmosférico, foguetes operam no **vácuo espacial**, precisando carregar a bordo tanto o combustível quanto o oxidante (o conjunto chama-se **propelente**).\n\nAlternativa correta: C.",
            "proof": "RESULT = 'combustao_no_vacuo_sem_ar'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "combustao_no_vacuo_sem_ar",
        },
        # 22 - Nível 4 | astronautica-ensino-medio | satelites-iss-telescopios-espaciais | Key E
        {
            "ref": "oba:2023:Fase Única:Nível 4:Q17",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "satelites-iss-telescopios-espaciais",
            "skill": "Risco físico do lixo espacial em alta velocidade orbital e Síndrome de Kessler.",
            "mech": "Pequenos fragmentos a ~7,8 km/s possuem energia cinética imensa, podendo destruir satélites ativos em cascata.",
            "given": "Monitoramento de dezenas de milhares de detritos orbitais (parafusos, lascas, estágios antigos).",
            "asked": "Por que até fragmentos de poucos centímetros representam grave perigo em órbita baixa.",
            "inv": "Gestão de tráfego orbital e mitigação de detritos espaciais.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "risco de colisões de alta velocidade com lixo espacial",
            "title": "O perigo dos pequenos detritos de lixo espacial em órbita",
            "stmt": "Agências espaciais rastreiam dezenas de milhares de fragmentos de **lixo espacial** (satélites desativados, estágios usados e estilhaços) orbitando a Terra em altitudes baixas, obrigando a ISS e satélites ativos a realizarem manobras periódicas de desvio.\n\nPor que até um pequeno parafuso ou fragmento metálico de poucos centímetros representa risco severo em órbita baixa?",
            "opts": opt(
                "Porque os detritos em órbita ficam parados como nuvens de poeira inofensivas",
                "Porque o lixo espacial bloqueia completamente a gravidade da Lua",
                "Porque cada parafuso emite radiação nuclear capaz de desligar o Sol",
                "Porque os detritos atraem meteoros de fora da Via Láctea",
                "Porque trafegam a velocidades orbitais próximas de 28 000 km/h (~7,8 km/s), carregando energia cinética capaz de perfurar e destruir espaçonaves, podendo gerar colisões em cascata",
            ),
            "ans": "E",
            "hint": "Lembre-se de que a energia cinética cresce com o quadrado da velocidade ($E_c = \\frac{1}{2}mv^2$); a $7\\,800\\text{ m/s}$, até poucos gramas causam impacto catastrófico.",
            "sol": "Em órbita baixa, detritos viajam a cerca de **$7{,}8\\text{ km/s}$** ($\\approx 28\\,000\\text{ km/h}$). Mesmo fragmentos diminutos têm energia cinética destrutiva e podem desencadear uma reação em cadeia de colisões conhecida como **Síndrome de Kessler**.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'alta_velocidade_energia_cinetica_Kessler'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "alta_velocidade_energia_cinetica_Kessler",
        },
        # 23 - Nível 1 | astronomia-base | forma-e-atmosfera-da-terra | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q01",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Reconhecimento da Terra como 'Planeta Azul' coberto majoritariamente por água líquida.",
            "mech": "Cerca de 70% da superfície terrestre é recoberta por oceanos e mares.",
            "given": "Fotografias da Terra tiradas do espaço por astronautas.",
            "asked": "Motivo pelo qual nosso planeta exibe coloração predominantemente azulada visto do espaço.",
            "inv": "Observação da célebre fotografia 'Blue Marble' (Bolinha Azul) em sala de aula.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "aspecto visual da Terra fotografada do espaço",
            "title": "Por que a Terra é chamada de Planeta Azul",
            "stmt": "Quando os astronautas fotografaram nosso planeta inteiro lá do espaço, chamaram-no carinhosamente de \"Bolinha Azul\" (Planeta Azul).\n\nQual característica da superfície da Terra explica essa aparência predominantemente azul vista do espaço?",
            "opts": opt(
                "A maior parte do planeta é coberta por florestas de folhas azuis",
                "Cerca de 70% da superfície terrestre é coberta por água líquida em oceanos e mares, além do espalhamento da luz na atmosfera",
                "O solo de todos os continentes é feito de pedras azuis brilhantes",
                "A Lua pinta o céu da Terra de azul durante a madrugada",
                "Os polos Norte e Sul cobrem 95% de toda a superfície do globo",
            ),
            "ans": "B",
            "hint": "Pense no que ocupa a maior área de um mapa-múndi: continentes ou oceanos?",
            "sol": "Aproximadamente **$70\\%$** da superfície da Terra é coberta por **oceanos e mares** de água líquida, que, somados ao espalhamento da luz solar na atmosfera, conferem ao planeta sua cor azul característica.\n\nAlternativa correta: B.",
            "proof": "RESULT = '70pct_oceanos_agua'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "70pct_oceanos_agua",
        },
        # 24 - Nível 1 | astronomia-base | rotacao-polos-equador-dia-noite | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q02",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Diferença do amanhecer entre cidades a Leste e a Oeste no Brasil.",
            "mech": "Como a Terra gira de oeste para leste, cidades mais a leste (como Recife) amanhecem antes das mais a oeste (como Rio Branco).",
            "given": "Comparação entre Recife (litoral leste) e Rio Branco no Acre (extremo oeste).",
            "asked": "Em qual das duas cidades o Sol nasce primeiro a cada manhã.",
            "inv": "Comparação de horários matinais entre Nordeste e Norte do Brasil.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "diferença do nascer do Sol entre Leste e Oeste do Brasil",
            "title": "Onde o Sol nasce primeiro no Brasil: Recife ou Rio Branco?",
            "stmt": "Nosso território brasileiro estende-se amplamente da costa atlântica até a fronteira amazônica ocidental. Enquanto **Recife** (PE) situa-se bem perto do limite oriental do país, **Rio Branco** (AC) fica próxima ao extremo ocidental.\n\nEm qual dessas duas cidades o Sol nasce primeiro todos os dias, e por quê?",
            "opts": opt(
                "Em Rio Branco, porque o Sol nasce no Oeste",
                "Nas duas exatamente no mesmo minuto, porque ficam no mesmo país",
                "Em Rio Branco, porque fica mais perto do Oceano Atlântico",
                "Em Recife, porque a Terra gira de oeste para leste e as regiões mais a leste entram primeiro na parte iluminada pelo Sol",
                "Alterna-se a cada semana: uma semana em Recife e outra em Rio Branco",
            ),
            "ans": "D",
            "hint": "O Sol aparece primeiro no lado Leste (Nascente); qual das duas cidades fica mais a Leste no mapa do Brasil?",
            "sol": "Como a Terra gira de **oeste para leste**, as cidades situadas mais a **leste** (como **Recife**) recebem a luz solar do amanhecer antes das cidades mais a oeste (como Rio Branco).\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Recife_leste_primeiro'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Recife_leste_primeiro",
        },
        # 25 - Nível 1 | astronomia-base | translacao-ano-estacoes | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q03",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Divisão do ano civil em quatro estações de aproximadamente três meses cada.",
            "mech": "12 meses / 4 estações = 3 meses por estação.",
            "given": "Um ano completo com 12 meses e 4 estações (Verão, Outono, Inverno e Primavera).",
            "asked": "Duração aproximada, em meses, de cada estação do ano.",
            "inv": "Planejamento de mural escolar das quatro estações.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "duração aproximada de cada estação no calendário anual",
            "title": "Quantos meses dura cada estação do ano",
            "stmt": "Ao longo de uma volta completa do nosso planeta ao redor do Sol ($12\\text{ meses}$), passamos pelas quatro estações: Verão, Outono, Inverno e Primavera.\n\nAproximadamente quantos meses dura cada uma dessas quatro estações?",
            "opts": opt("$3\\text{ meses}$", "$2\\text{ meses}$", "$4\\text{ meses}$", "$6\\text{ meses}$", "$12\\text{ meses}$"),
            "ans": "A",
            "hint": "Divida os $12\\text{ meses}$ do ano igualmente pelas $4$ estações.",
            "sol": "Dividindo $12\\text{ meses}$ em $4$ estações, cada estação dura aproximadamente $\\frac{12}{4} = 3\\text{ meses}$ (cerca de $90$ a $93$ dias).\n\nAlternativa correta: A.",
            "proof": "m = 12 // 4\nRESULT = str(m)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({m, 2, 4, 6, 12}) == 5\n",
            "exp": "3",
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
