"""Gerador autoral do lote oba_b3 (25 questões — OBA Níveis 2, 3 e 4)."""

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

BATCH_ID = "oba_b3"
S = THEMES["oba_espacial"]
STARS = [
    (24, 24, 1.2), (90, 34, 1.4), (170, 20, 1.1), (260, 26, 1.5),
    (348, 22, 1.2), (392, 54, 1.0), (42, 200, 1.4), (144, 212, 1.1),
    (306, 208, 1.3), (376, 190, 1.5),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_mare_quadratura() -> str:
    s = space_canvas(420, 240, "Configuração de quadratura com Sol à esquerda, Terra ao centro e Lua acima formando ângulo de 90 graus.")
    sun_g = s.radial_gradient("sunQ", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(58, 148, 30, fill=sun_g, stroke="none")
    ex, ey = 236, 148
    lx, ly = 236, 52
    s.line(92, ey, ex, ey, stroke=S["sun_core"], stroke_width=1.6, dash="4 3")
    s.line(ex, ey, lx, ly + 14, stroke=S["orbit"], stroke_width=1.6, dash="4 3")
    s.rect(ex - 12, ey - 12, 12, 12, fill="none", stroke=S["ink_light"], stroke_width=1.2)
    s.ellipse(ex, ey, 36, 32, fill=S["earth_atmo"], fill_opacity=0.35, stroke=S["orbit"], stroke_width=1.4)
    s.circle(ex, ey, 22, fill=S["earth_ocean"], stroke=S["ink_light"], stroke_width=1.4)
    s.circle(lx, ly, 12, fill=S["moon_dark"], stroke=S["moon_lit"], stroke_width=1.3)
    s.path(f"M {lx} {ly - 12} A 12 12 0 0 0 {lx} {ly + 12} Z", fill=S["moon_lit"], stroke="none")
    s.text(58, 198, "Sol", size=12, weight=700, fill=S["sun_core"])
    s.text(ex, ey + 46, "Terra", size=12, weight=700, fill=S["ink_light"])
    s.text(lx + 58, ly + 4, "Lua (90°)", size=12, weight=700, fill=S["moon_lit"])
    s.text(210, 22, "Quadratura: Maré Morta (menor amplitude)", size=12, weight=700, fill=S["orbit"])
    return s.render()


def svg_pouso_propulsivo() -> str:
    s = space_canvas(400, 240, "Primeiro estágio de foguete reutilizável realizando pouso vertical propulsivo em plataforma marítima.")
    # Plataforma
    s.rect(96, 196, 148, 14, fill="#334155", stroke=S["orbit"], stroke_width=1.5, rx=3)
    s.text(170, 224, "Plataforma de pouso", size=11, weight=700, fill=S["orbit"])
    # Estágio descendo
    cx = 170
    s.rect(cx - 14, 72, 28, 86, fill=S["rocket_body"], stroke=S["rocket_shade"], stroke_width=1.4, rx=3)
    s.rect(cx - 14, 92, 28, 10, fill="#1e293b", stroke="none")
    # Pernas de pouso
    s.line(cx - 14, 148, cx - 34, 174, stroke=S["rocket_shade"], stroke_width=2.6)
    s.line(cx + 14, 148, cx + 34, 174, stroke=S["rocket_shade"], stroke_width=2.6)
    # Chama de retropropulsão
    s.polygon([(cx - 9, 158), (cx, 190), (cx + 9, 158)], fill=S["flame_outer"], stroke="none")
    s.polygon([(cx - 4, 158), (cx, 178), (cx + 4, 158)], fill=S["flame_inner"], stroke="none")
    s.arrow(102, 74, 102, 134, stroke=S["orbit"], stroke_width=2.0, head_size=6)
    s.text(64, 106, "Descida", size=11, weight=700, fill=S["orbit"])
    s.text(294, 92, "1º estágio", size=12, weight=700, fill=S["ink_light"])
    s.text(294, 112, "reutilizável", size=12, weight=700, fill=S["sun_core"])
    s.text(294, 138, "Retropropulsão", size=11, weight=600, fill=S["muted_light"])
    s.text(294, 156, "reduz custos", size=11, weight=600, fill=S["muted_light"])
    return s.render()


def svg_excentricidade() -> str:
    s = space_canvas(420, 230, "Órbita elíptica com periélio de 2 UA e afélio de 8 UA, eixo maior total de 10 UA e Sol no foco.")
    cx, cy, rx, ry = 210, 118, 148, 70
    # e = 0.6 -> c = 0.6 * rx = 88.8
    fx = cx - 89
    s.ellipse(cx, cy, rx, ry, fill="none", stroke=S["orbit"], stroke_width=2.0)
    s.line(cx - rx, cy, cx + rx, cy, stroke=S["orbit"], stroke_width=1.2, dash="4 3")
    sun_g = s.radial_gradient("sunEx", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(fx, cy, 15, fill=sun_g, stroke="none")
    s.circle(cx - rx, cy, 7, fill=S["earth_atmo"], stroke=S["ink_light"], stroke_width=1.2)
    s.circle(cx + rx, cy, 7, fill=S["earth_atmo"], stroke=S["ink_light"], stroke_width=1.2)
    s.text(fx, cy + 30, "Sol", size=11, weight=700, fill=S["sun_core"])
    s.text((cx - rx + fx) / 2, cy - 12, "2 UA", size=11, weight=700, fill=S["rocket_gold"])
    s.text((fx + cx + rx) / 2, cy - 12, "8 UA", size=11, weight=700, fill=S["orbit"])
    s.text(210, 28, "Eixo maior: 2a = 2 + 8 = 10 UA", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_curva_planck() -> str:
    s = space_canvas(420, 230, "Curva de radiação de corpo negro de uma estrela quente com pico espectral em 290 nm.")
    ox, oy = 56.0, 186.0
    s.arrow(ox, oy, 386, oy, stroke=S["orbit"], stroke_width=1.8, head_size=6)
    s.arrow(ox, oy, ox, 30, stroke=S["orbit"], stroke_width=1.8, head_size=6)
    s.text(364, oy + 20, "λ (nm)", size=11, weight=700, fill=S["orbit"])
    s.text(ox + 38, 38, "Intensidade", size=11, weight=700, fill=S["orbit"])
    # Curva suave com pico em x=150
    pts = [
        (76, 184), (96, 174), (116, 134), (134, 78), (150, 56),
        (170, 74), (200, 114), (240, 148), (290, 168), (350, 178),
    ]
    s.polyline(pts, stroke=S["sun_core"], stroke_width=2.6)
    s.line(150, 56, 150, oy, stroke=S["rocket_accent"], stroke_width=1.6, dash="4 3")
    s.circle(150, 56, 4.5, fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.0)
    s.text(150, oy + 20, "290 nm", size=11, weight=700, fill="#fca5a5")
    s.text(280, 72, "Lei de Wien:", size=12, weight=700, fill=S["ink_light"])
    s.text(280, 92, "λ_máx · T = 2,9×10⁶ nm·K", size=11, weight=600, fill=S["sun_core"])
    return s.render()


FIGURES = {
    "oba-b3-02-mare-quadratura.svg": svg_mare_quadratura,
    "oba-b3-13-pouso-propulsivo.svg": svg_pouso_propulsivo,
    "oba-b3-15-excentricidade.svg": svg_excentricidade,
    "oba-b3-20-curva-planck.svg": svg_curva_planck,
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
        # 01 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q07",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Fonte primária de energia elétrica de satélites artificiais em órbita terrestre.",
            "mech": "Painéis fotovoltaicos convertem radiação solar diretamente em eletricidade.",
            "given": "Imagem de satélite com grandes abas azuladas abertas no espaço.",
            "asked": "Função principal dessas abas instaladas em satélites e na estação orbital.",
            "inv": "Estudo dos subsistemas de energia elétrica de satélites artificiais.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "geração de eletricidade por painéis solares em satélites",
            "title": "Para que servem as grandes abas azuis dos satélites",
            "stmt": "Em fotografias da Estação Espacial Internacional e de satélites artificiais, destacam-se enormes estruturas planas e azuladas estendidas lateralmente como se fossem asas.\n\nQual é a principal função dessas estruturas no espaço?",
            "opts": opt(
                "Bater no ar para manter o satélite flutuando sem cair",
                "Frear o satélite usando ventos espaciais",
                "Armazenar água líquida coletada das nuvens",
                "Captar luz solar e convertê-la em energia elétrica por meio de células fotovoltaicas",
                "Refletir meteoros gigantes de volta para Marte",
            ),
            "ans": "D",
            "hint": "Sem tomadas ou fios ligados ao chão, os computadores, câmeras e antenas do satélite precisam gerar sua própria eletricidade continuamente.",
            "sol": "Essas grandes abas são **painéis solares fotovoltaicos**, responsáveis por transformar a luz do Sol em energia elétrica para alimentar os equipamentos de bordo.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'paineis_fotovoltaicos'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "paineis_fotovoltaicos",
        },
        # 02 - Nível 3 | astronomia-aprofundamento | coordenadas-solsticios-equinocios-mares | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q01",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Mecanismo das marés de quadratura (marés mortas) sob ângulo reto Sol–Terra–Lua.",
            "mech": "Cancelamento parcial das ações de maré solar e lunar quando formam 90°.",
            "given": "Esquema com Sol, Terra e Lua formando ângulo de 90°.",
            "asked": "Efeito observado na amplitude das marés oceânicas nessa configuração.",
            "inv": "Comparação entre marés de quadratura e sizígia em relatório oceânico.",
            "fig": ("oba-b3-02-mare-quadratura.svg", "Sol, Terra e Lua formando ângulo de 90 graus caracterizando maré de quadratura.", "Configuração de quadratura (ângulo de 90° entre Sol e Lua)."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "marés de quadratura no litoral em configuração de 90 graus",
            "title": "Marés de quadratura sob ângulo reto Sol–Terra–Lua",
            "stmt": "Na configuração ilustrada, as direções que ligam a Terra ao Sol e à Lua formam um ângulo de $90^\\circ$ (quadratura). Nesses dias do mês, ocorrem as chamadas **marés mortas** (ou de quadratura).\n\nO que caracteriza as marés oceânicas durante a quadratura?",
            "opts": opt(
                "A amplitude entre preamar e baixa-mar atinge seus menores valores do mês, pois as ações de maré solar e lunar atuam em direções perpendiculares",
                "As ondas desaparecem completamente e o mar congela nas praias",
                "A maré alta atinge seu recorde máximo anual de elevação",
                "Ocorre apenas uma única maré alta por semana",
                "A gravidade lunar inverte de sentido e empurra a água para o espaço",
            ),
            "ans": "A",
            "hint": "Quando Sol e Lua puxam as águas em direções perpendiculares ($90^\\circ$), parte do efeito solar atenua o efeito lunar.",
            "sol": "Em quadratura (fases Crescente e Minguante), o Sol e a Lua atuam a $90^\\circ$ um do outro em relação à Terra. Assim, suas forças de maré se compensam parcialmente, gerando **menor amplitude** entre maré alta e maré baixa.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'menor_amplitude_90_graus'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "menor_amplitude_90_graus",
        },
        # 03 - Nível 3 | astronomia-aprofundamento | origem-astronomia-e-universo | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q02",
            "level": "Nível 3", "area": "astronomia", "diff": "facil", "topic": "astronomia-aprofundamento", "sub": "origem-astronomia-e-universo",
            "skill": "Importância histórica das observações telescópicas de Galileu Galilei em 1610.",
            "mech": "Descoberta das quatro luas galileanas de Júpiter refutou a ideia de que tudo orbitava a Terra.",
            "given": "Observação histórica de quatro satélites orbitando Júpiter em 1610.",
            "asked": "Consequência científica decisiva dessa descoberta para o debate geocentrismo vs heliocentrismo.",
            "inv": "Estudo da revolução científica e das observações de Galileu.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "descoberta das luas de Júpiter por Galileu Galilei",
            "title": "O impacto histórico das luas de Júpiter observadas por Galileu",
            "stmt": "Em 1610, ao apontar sua luneta para Júpiter, Galileu Galilei acompanhou durante várias noites quatro pontos luminosos que giravam em torno daquele planeta — hoje chamados satélites galileanos (Io, Europa, Ganimedes e Calisto).\n\nPor que essa observação foi decisiva na história da astronomia?",
            "opts": opt(
                "Mostrou que Júpiter é menor que a nossa Lua",
                "Provou que estrelas não existem além da órbita de Saturno",
                "Confirmou que todos os corpos celestes giram exclusivamente ao redor da Terra",
                "Revelou que Júpiter possui oceanos de água doce na superfície externa",
                "Evidenciou diretamente que existem astros orbitando outro centro que não a Terra, enfraquecendo o geocentrismo",
            ),
            "ans": "E",
            "hint": "O modelo geocêntrico tradicional afirmava que todos os corpos do Universo deveriam girar em torno da Terra como único centro.",
            "sol": "Observar quatro luas orbitando Júpiter provou visualmente que **nem todos os astros giram ao redor da Terra**, derrubando um pilar central do geocentrismo e fortalecendo o modelo heliocêntrico de Copérnico.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'refutou_centro_unico_Terra'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "refutou_centro_unico_Terra",
        },
        # 04 - Nível 3 | astronomia-aprofundamento | elementos-quimicos-fenomenos | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q03",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "elementos-quimicos-fenomenos",
            "skill": "Origem astrofísica dos elementos químicos pesados (ferro, ouro, cálcio).",
            "mech": "Nucleossíntese estelar, explosões de supernovas e fusões de estrelas de nêutrons.",
            "given": "Presença de ferro no sangue e ouro na crosta terrestre.",
            "asked": "Origem cósmica dos elementos mais pesados que o hidrogênio e o hélio.",
            "inv": "Conexão entre química do corpo humano e evolução estelar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "nucleossíntese estelar e origem cósmica dos elementos",
            "title": "De onde vêm o ferro e o ouro presentes na Terra",
            "stmt": "O Big Bang primordial produziu quase exclusivamente hidrogênio, hélio e traços de lítio. No entanto, nosso planeta e nosso corpo contêm grandes quantidades de carbono, oxigênio, ferro e até elementos muito pesados como ouro e platina.\n\nOnde foram sintetizados esses elementos químicos mais pesados antes de formarem a Terra?",
            "opts": opt(
                "No interior frio dos cometas que orbitam Netuno",
                "No núcleo de estrelas antigas, em explosões de supernovas e em colisões de estrelas de nêutrons",
                "Apenas em reações químicas dentro dos oceanos terrestres primitivos",
                "Na superfície rochosa da Lua durante eclipses solares",
                "Exclusivamente pela ação dos raios elétricos nas nuvens da troposfera",
            ),
            "ans": "B",
            "hint": "Lembre-se da célebre frase de Carl Sagan: somos literalmente feitos de \"poeira de estrelas\".",
            "sol": "Elementos como carbono, oxigênio e ferro são forjados por **fusão nuclear em estrelas** e dispersos pelo espaço em **supernovas**; elementos ainda mais pesados (como ouro e urânio) formam-se em eventos extremos como **fusões de estrelas de nêutrons** e supernovas.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'estrelas_supernovas_neutrons'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "estrelas_supernovas_neutrons",
        },
        # 05 - Nível 3 | astronomia-aprofundamento | leis-de-kepler | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q04",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "leis-de-kepler",
            "skill": "Conservação da velocidade areolar em trajetórias excêntricas.",
            "mech": "Variação inversa entre rapidez tangencial e separação focal.",
            "given": "Corpo celeste em elipse alongada passando pelos extremos orbitais.",
            "asked": "Comparação qualitativa da rapidez nos dois extremos.",
            "inv": "Estudo cinemático de cometa periódico em órbita alongada.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "variação de velocidade orbital de cometa pela 2ª Lei de Kepler",
            "title": "Rapidez orbital de cometa nos extremos da elipse",
            "stmt": "Um cometa descreve uma órbita elíptica bem alongada ao redor do Sol. Como o raio vetor que une o astro ao Sol varre setores de áreas idênticas em durações idênticas, como varia a rapidez do cometa ao longo do trajeto?",
            "opts": opt(
                "A rapidez mantém-se idêntica em todos os pontos da elipse",
                "Atinge o máximo no ponto mais afastado e o mínimo na máxima aproximação",
                "Atinge o máximo no periélio (ponto mais próximo) e o mínimo no afélio (ponto mais distante)",
                "Zera completamente ao cruzar o ponto de maior aproximação",
                "Depende somente da coloração da cauda de poeira",
            ),
            "ans": "C",
            "hint": "Para varrer a mesma área em um setor mais curto (perto do Sol), o astro precisa percorrer um arco mais longo no mesmo tempo.",
            "sol": "Pela Lei das Áreas, quanto menor a distância ao Sol, maior o arco percorrido no mesmo intervalo de tempo para conservar a área varrida (conservação do momento angular). Logo, a velocidade é **máxima no periélio** e **mínima no afélio**.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'max_perielio:min_afelio'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "max_perielio:min_afelio",
        },
        # 06 - Nível 3 | astronomia-aprofundamento | gravitacao-forca-peso | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q05",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "gravitacao-forca-peso",
            "skill": "Cálculo da força peso de astronauta equipado na superfície lunar.",
            "mech": "P_Lua = m * g_Lua com m = 150 kg (astronauta + traje) e g_Lua = 1,6 m/s^2.",
            "given": "Massa total de 150 kg e gravidade lunar 1,6 m/s^2.",
            "asked": "Peso sentido pelo conjunto na superfície da Lua em newtons.",
            "inv": "Planejamento de caminhada lunar do programa Artemis.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo do peso de astronauta equipado na superfície lunar",
            "title": "Peso de um astronauta com traje na superfície lunar",
            "stmt": "Somando seu próprio corpo ao traje espacial e à mochila de suporte à vida, uma astronauta de uma missão lunar possui massa total igual a $150\\text{ kg}$. Sabendo que a gravidade na superfície da Lua vale aproximadamente $g_{\\text{Lua}} = 1{,}6\\text{ m/s}^2$, qual é o peso total desse conjunto na Lua?",
            "opts": opt("$90\\text{ N}$", "$150\\text{ N}$", "$180\\text{ N}$", "$210\\text{ N}$", "$240\\text{ N}$"),
            "ans": "E",
            "hint": "Aplique diretamente $P = m \\cdot g_{\\text{Lua}} = 150 \\cdot 1{,}6$.",
            "sol": "Calculando a força peso na superfície lunar:\n\n$$P_{\\text{Lua}} = m \\cdot g_{\\text{Lua}} = 150 \\cdot 1{,}6 = 240\\text{ N}$$\n\n(Na Terra, esse mesmo conjunto pesaria cerca de $1\\,500\\text{ N}$, mais de seis vezes mais.)\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\np = int(150 * Fraction(16, 10))\nRESULT = str(p)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({90, 150, 180, 210, p}) == 5\n",
            "exp": "240",
        },
        # 07 - Nível 3 | astronomia-aprofundamento | brilho-fluxo-magnitude-luminosidade | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q06",
            "level": "Nível 3", "area": "astronomia", "diff": "dificil", "topic": "astronomia-aprofundamento", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Relação entre cor superficial e temperatura efetiva das estrelas.",
            "mech": "Estrelas azuladas são as mais quentes (~25.000 K), seguidas pelas brancas, amarelas e avermelhadas (~3.000 K).",
            "given": "Três estrelas famosas de cores distintas: Rigel (azulada), Sol (amarelo-esbranquiçado) e Betelgeuse (avermelhada).",
            "asked": "Ordenação decrescente de temperatura superficial.",
            "inv": "Observação da constelação de Órion destacando Rigel e Betelgeuse.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cores estelares e temperatura superficial em Órion",
            "title": "Classificação espectral e cor das estrelas no céu austral",
            "stmt": "Ao catalogar estrelas visíveis do Hemisfério Sul, astrônomos registram três astros de cores marcantes: **Spica** (tom azulado intenso), **Capella** (tom amarelo-dourado) e **Antares** (tom vermelho-alaranjado).\n\nQual alternativa organiza corretamente esses três astros da fotosfera mais quente para a menos quente?",
            "opts": opt(
                "Antares, Capella e Spica",
                "Spica, Capella e Antares",
                "Capella, Antares e Spica",
                "Spica, Antares e Capella",
                "As três exibem idêntica temperatura fotosférica",
            ),
            "ans": "B",
            "hint": "Na sequência espectral O-B-A-F-G-K-M, corpos azulados são muito mais quentes que amarelados, e estes mais quentes que avermelhados.",
            "sol": "Pela radiação térmica estelar, quanto mais curta a cor predominante (azul/violeta), mais alta é a temperatura fotosférica. Logo, em ordem decrescente: **Spica** (azul, $\\sim 22\\,000\\text{ K}$), **Capella** (amarela, $\\sim 5\\,000\\text{ K}$) e **Antares** (vermelha, $\\sim 3\\,600\\text{ K}$).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Spica>Capella>Antares'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Spica>Capella>Antares",
        },
        # 08 - Nível 3 | astronomia-aprofundamento | unidades-de-distancia | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q07",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "unidades-de-distancia",
            "skill": "Interpretação correta do ano-luz como unidade de distância e olhar para o passado.",
            "mech": "Luz de estrela a 25 anos-luz viajou durante 25 anos antes de atingir nossos telescópios.",
            "given": "Estrela Vega localizada a aproximadamente 25 anos-luz da Terra.",
            "asked": "Significado físico de observar Vega hoje à noite.",
            "inv": "Observação da estrela Vega na constelação de Lira.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "significado físico do ano-luz ao observar a estrela Vega",
            "title": "Olhando para o passado ao observar a estrela Vega",
            "stmt": "A brilhante estrela Vega, na constelação de Lira, está localizada a aproximadamente $25\\text{ anos-luz}$ do nosso Sistema Solar.\n\nO que significa fisicamente essa medida de $25\\text{ anos-luz}$?",
            "opts": opt(
                "Que Vega tem exatamente 25 anos de idade desde sua formação",
                "Que Vega completará 25 revoluções visíveis neste século",
                "Que um foguete comum chegaria a Vega em exatamente 25 anos",
                "Que Vega está a uma distância tal que a luz que vemos hoje partiu de lá há 25 anos",
                "Que Vega brilha 25 vezes menos que a Lua Cheia",
            ),
            "ans": "D",
            "hint": "O ano-luz é uma unidade de **distância** (não de tempo): equivale ao trajeto percorrido pela luz no vácuo durante $1$ ano.",
            "sol": "Um **ano-luz** é a distância que a luz percorre no vácuo em um ano. Dizer que Vega está a $25\\text{ anos-luz}$ significa que a luz que chega hoje aos nossos olhos viajou durante **$25\\text{ anos}$** pelo espaço.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'distancia_luz_25_anos'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "distancia_luz_25_anos",
        },
        # 09 - Nível 3 | astronautica-aprofundamento | conquista-espaco-exploracao-marte | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q08",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "conquista-espaco-exploracao-marte",
            "skill": "Desafios aerodinâmicos do voo do helicóptero Ingenuity em Marte.",
            "mech": "Atmosfera marciana ~1% tão densa quanto a terrestre exige pás muito leves e rotação altíssima.",
            "given": "Voo histórico do helicóptero Ingenuity acompanhando o rover Perseverance em Marte.",
            "asked": "Principal desafio atmosférico superado pelo projeto do Ingenuity.",
            "inv": "Engenharia de voo motorizado na atmosfera rarefeita de Marte.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "engenharia do helicóptero Ingenuity em Marte",
            "title": "O desafio aerodinâmico de voar em Marte",
            "stmt": "O pequeno helicóptero robótico **Ingenuity** realizou dezenas de voos controlados em Marte, inaugurando a aviação motorizada em outro planeta. Para conseguir decolar lá, suas pás de fibra de carbono precisavam girar muito mais rápido (acima de $2\\,500\\text{ rpm}$) do que as de um helicóptero equivalente na Terra.\n\nQual característica de Marte tornou essa engenharia indispensável?",
            "opts": opt(
                "A atmosfera marciana é extremamente rarefeita (cerca de 1% da densidade atmosférica terrestre), gerando pouquíssima sustentação aerodinâmica",
                "A gravidade em Marte é cinco vezes maior que a da Terra",
                "Chove ácido sulfúrico continuamente sobre a superfície marciana",
                "Os oceanos de Marte criam tempestades elétricas que impedem voos lentos",
                "Não existe luz solar suficiente em Marte para carregar baterias",
            ),
            "ans": "A",
            "hint": "Um helicóptero se sustenta empurrando ar para baixo; quando o ar é muito fino (baixa pressão e densidade), as pás precisam girar muito mais depressa.",
            "sol": "Embora a gravidade marciana seja menor que a terrestre ($\\approx 38\\%$), a **densidade atmosférica** de Marte é cerca de **$1\\%$** da terrestre. Por isso, o Ingenuity precisou ser ultraleve e girar seus rotores em altíssima velocidade para gerar sustentação.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'atmosfera_rarefeita_1_pct'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "atmosfera_rarefeita_1_pct",
        },
        # 10 - Nível 3 | astronautica-aprofundamento | programa-espacial-brasileiro | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q09",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "programa-espacial-brasileiro",
            "skill": "Missão do satélite brasileiro Amazônia-1 e da família CBERS (INPE).",
            "mech": "Sensoriamento remoto óptico para monitorar desmatamento, queimadas e agricultura no Brasil.",
            "given": "Lançamento do satélite Amazônia-1 projetado e integrado pelo INPE.",
            "asked": "Finalidade principal desse satélite brasileiro de observação da Terra.",
            "inv": "Estudo do satélite Amazônia-1 no Programa Espacial Brasileiro.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "monitoramento ambiental pelo satélite brasileiro Amazônia-1",
            "title": "A missão do satélite brasileiro Amazônia-1",
            "stmt": "Projetado, integrado e testado inteiramente no Brasil pelo INPE, o satélite **Amazônia-1** entrou em órbita polar em 2021 para reforçar a constelação nacional de sensoriamento remoto ao lado dos satélites CBERS.\n\nQual é o principal objetivo operacional do Amazônia-1?",
            "opts": opt(
                "Transportar astronautas brasileiros até a superfície da Lua",
                "Desviar asteroides próximos da órbita de Júpiter",
                "Gerar imagens periódicas do território para monitorar o desmatamento, queimadas, recursos hídricos e áreas agrícolas",
                "Substituir os radares de controle de tráfego aéreo em todos os aeroportos",
                "Transmitir sinal de televisão em órbita geoestacionária a 36 000 km",
            ),
            "ans": "C",
            "hint": "O próprio nome do satélite e sua órbita polar com câmera óptica de visada larga remetem ao monitoramento ambiental e territorial.",
            "sol": "O **Amazônia-1** é um satélite de **observação da Terra (sensoriamento remoto)** dedicado a produzir imagens frequentes de todo o planeta, com foco no monitoramento do desmatamento na Amazônia, queimadas e uso do solo agrícola.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'sensoriamento_remoto_desmatamento'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "sensoriamento_remoto_desmatamento",
        },
        # 11 - Nível 3 | astronautica-aprofundamento | efeito-estufa-camada-ozonio | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q10",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "efeito-estufa-camada-ozonio",
            "skill": "Comparação planetária do efeito estufa extremo em Vênus vs Mercúrio.",
            "mech": "Atmosfera densa rica em CO2 (~96%) torna Vênus mais quente (~460 °C) que Mercúrio.",
            "given": "Vênus é mais distante do Sol que Mercúrio, mas tem temperatura superficial mais elevada.",
            "asked": "Mecanismo atmosférico que explica o calor extremo de Vênus.",
            "inv": "Comparação climática planetária obtida por sondas espaciais em Vênus.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "efeito estufa extremo medido por sondas em Vênus",
            "title": "O aquecimento extremo na superfície venusiana",
            "stmt": "Embora Mercúrio orbite bem mais perto do Sol, sondas que desceram em Vênus registraram temperaturas acima de $460^\\circ\\text{C}$ — suficientes para fundir chumbo —, fazendo desse vizinho o planeta mais escaldante do Sistema Solar.\n\nQual fator físico explica essa temperatura extrema em Vênus?",
            "opts": opt(
                "Sua atmosfera densíssima, composta por cerca de 96% de dióxido de carbono (CO₂), produz um efeito estufa descontrolado",
                "Vênus realiza fusão nuclear em seu núcleo metálico como uma pequena estrela",
                "Vênus gira muito mais rápido que Júpiter, aquecendo-se por atrito",
                "A ausência total de nuvens faz o gelo superficial evaporar",
                "A proximidade com a órbita de Marte transfere calor para Vênus",
            ),
            "ans": "A",
            "hint": "Mercúrio quase não tem atmosfera para reter calor, enquanto Vênus possui um cobertor atmosférico espesso e riquíssimo em gás carbônico.",
            "sol": "A atmosfera venusiana tem pressão superficial cerca de $90$ vezes maior que a terrestre e é composta por $\\sim 96\\%$ de $\\text{CO}_2$, aprisionando a radiação infravermelha em um **efeito estufa extremo**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'efeito_estufa_CO2_Venus'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "efeito_estufa_CO2_Venus",
        },
        # 12 - Nível 3 | astronautica-aprofundamento | corpo-humano-no-espaco | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q11",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "corpo-humano-no-espaco",
            "skill": "Redistribuição cefálica de fluidos corporais em ambiente de microgravidade.",
            "mech": "Sem o peso puxando sangue e linfa para as pernas, fluidos deslocam-se para tronco e cabeça.",
            "given": "Relato recorrente de astronautas sobre rosto inchado e sensação de nariz entupido nos primeiros dias em órbita.",
            "asked": "Causa fisiológica desse fenômeno em microgravidade.",
            "inv": "Adaptação cardiovascular humana nos primeiros dias na ISS.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "redistribuição de fluidos corporais em microgravidade",
            "title": "Por que astronautas sentem o rosto inchado nos primeiros dias em órbita",
            "stmt": "Nos primeiros dias após chegarem à estação espacial, astronautas frequentemente apresentam o rosto levemente inchado, pernas mais finas e sensação de congestão nasal.\n\nO que provoca essa mudança temporária no corpo humano em microgravidade?",
            "opts": opt(
                "Alergia causada pela poeira lunar presente na cabine da estação",
                "Falta total de oxigênio nos módulos habitáveis",
                "A ausência da puxada gravitacional habitual para os pés faz sangue e fluidos corporais redistribuírem-se em maior volume para o tórax e a cabeça",
                "Aumento súbito da pressão atmosférica interna para 10 vezes a da Terra",
                "Congelamento parcial da água no interior dos músculos das pernas",
            ),
            "ans": "C",
            "hint": "Na Terra, a gravidade puxa boa parte dos líquidos corporais em direção às pernas; em queda livre orbital, essa pressão hidrostática desaparece.",
            "sol": "Em microgravidade, desaparece o gradiente de pressão hidrostática que puxa o sangue para os membros inferiores. Os fluidos corporais deslocam-se em direção ao tronco e à cabeça, causando inchaço facial e congestão nasal temporária até o organismo regular seu volume plasmático.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'redistribuicao_fluidos_cabeca'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "redistribuicao_fluidos_cabeca",
        },
        # 13 - Nível 3 | astronautica-aprofundamento | foguetes-historicos-e-atuais | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 3:Q12",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "foguetes-historicos-e-atuais",
            "skill": "Inovação da reutilização propulsiva de primeiros estágios em foguetes modernos.",
            "mech": "Retorno vertical com retropropulsão reduz drasticamente o custo por quilograma em órbita.",
            "given": "Ilustração de primeiro estágio pousando verticalmente em plataforma marítima.",
            "asked": "Principal impacto econômico e operacional da reutilização de lançadores.",
            "inv": "Evolução dos foguetes descartáveis históricos para lançadores reutilizáveis.",
            "fig": ("oba-b3-13-pouso-propulsivo.svg", "Primeiro estágio de foguete reutilizável executando pouso vertical propulsivo sobre plataforma.", "Pouso vertical propulsivo de primeiro estágio reutilizável."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "reutilização de primeiros estágios em foguetes orbitais modernos",
            "title": "A revolução dos foguetes orbitais reutilizáveis",
            "stmt": "Durante décadas, quase todos os foguetes orbitais eram descartáveis: após cada lançamento, seus estágios queimavam na reentrada ou afundavam no oceano. Nos últimos anos, foguetes modernos passaram a realizar pousos verticais controlados de seus primeiros estágios (como ilustrado).\n\nQual é o principal avanço trazido pela reutilização desses estágios?",
            "opts": opt(
                "Eliminar totalmente a necessidade de propelente na decolagem",
                "Reduzir drasticamente o custo por lançamento e aumentar a frequência de missões espaciais",
                "Permitir que o foguete ultrapasse o limite luminoso relativístico",
                "Dispensar o uso de escudos térmicos em cápsulas tripuladas",
                "Fazer o primeiro estágio pousar diretamente na superfície de Saturno",
            ),
            "ans": "B",
            "hint": "O primeiro estágio concentra a maior parte dos motores e da estrutura cara do lançador; recuperá-lo evita construir um foguete novo a cada voo.",
            "sol": "Recuperar e reutilizar o primeiro estágio (a parte mais cara do veículo lançador) reduz drasticamente o **custo por quilograma colocado em órbita** e permite cadência muito maior de lançamentos.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'reducao_custo_lancamento'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "reducao_custo_lancamento",
        },
        # 14 - Nível 4 | astronomia-ensino-medio | coordenadas-solsticios-equinocios-mares | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q01",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Sol no zênite ao meio-dia solar no Trópico de Capricórnio durante o solstício de dezembro.",
            "mech": "Quando phi = delta = -23,5°, distância zenital z = |phi - delta| = 0° e altura h = 90°.",
            "given": "Cidade sobre o Trópico de Capricórnio (23,5° S) no solstício de verão austral (declinação solar -23,5°).",
            "asked": "Altura angular do Sol e comprimento da sombra de uma haste vertical ao meio-dia solar.",
            "inv": "Observação do fenômeno de sombra nula ao meio-dia em cidade paulista sobre o trópico.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "medição de sombra nula de gnômon no Trópico de Capricórnio",
            "title": "Sol a pino no Trópico de Capricórnio em dezembro",
            "stmt": "Por volta de $21$ de dezembro (início do verão austral), a declinação do Sol atinge $\\delta = -23{,}5^\\circ$. Um observador posiciona-se exatamente sobre o Trópico de Capricórnio (latitude $\\varphi = 23{,}5^\\circ\\text{ S}$) com uma haste vertical fincada em piso plano.\n\nAo meio-dia solar verdadeiro desse dia, quais são a altura angular do Sol e o comprimento da sombra da haste?",
            "opts": opt(
                "$45^\\circ$ e sombra igual à altura da haste",
                "$66{,}5^\\circ$ e sombra apontando para o sul",
                "$23{,}5^\\circ$ e sombra longa para o norte",
                "$0^\\circ$ e sombra infinita",
                "$90^\\circ$ (Sol no zênite) e sombra praticamente nula sob a haste",
            ),
            "ans": "E",
            "hint": "Calcule a distância zenital $z = |\\varphi - \\delta|$ usando $\\varphi = -23{,}5^\\circ$ e $\\delta = -23{,}5^\\circ$.",
            "sol": "Como $\\varphi = -23{,}5^\\circ$ coincide com a declinação solar $\\delta = -23{,}5^\\circ$, a distância zenital é $z = |-23{,}5^\\circ - (-23{,}5^\\circ)| = 0^\\circ$, logo a altura é $h = 90^\\circ - 0^\\circ = 90^\\circ$ (Sol exatamente no zênite, \"a pino\"). Assim, a haste vertical não projeta sombra lateral.\n\nAlternativa correta: E.",
            "proof": "h = 90 - abs(-23.5 - (-23.5))\nRESULT = str(int(h))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "90",
        },
        # 15 - Nível 4 | astronomia-ensino-medio | leis-de-kepler | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q02",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "leis-de-kepler",
            "skill": "Cálculo da excentricidade orbital a partir do periélio e do afélio.",
            "mech": "Fórmula e = (r_a - r_p) / (r_a + r_p) = c / a.",
            "given": "Asteroide com periélio r_p = 2 UA e afélio r_a = 8 UA.",
            "asked": "Excentricidade orbital e dessa trajetória elíptica.",
            "inv": "Determinação de parâmetros orbitais de asteroide excêntrico.",
            "fig": ("oba-b3-15-excentricidade.svg", "Órbita elíptica com periélio de 2 UA e afélio de 8 UA, destacando eixo maior de 10 UA.", "Parâmetros geométricos da órbita elíptica com r_p = 2 UA e r_a = 8 UA."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo da excentricidade orbital de um asteroide",
            "title": "Excentricidade orbital a partir do periélio e do afélio",
            "stmt": "Um asteroide descreve uma trajetória elíptica em torno do Sol com distância mínima (periélio) $r_p = 2\\text{ UA}$ e distância máxima (afélio) $r_a = 8\\text{ UA}$, como ilustrado.\n\nQual é a excentricidade $e$ dessa órbita elíptica?",
            "opts": opt("$0{,}25$", "$0{,}40$", "$0{,}50$", "$0{,}60$", "$0{,}75$"),
            "ans": "D",
            "hint": "O semieixo maior é $a = \\frac{r_a + r_p}{2}$, a semidistância focal é $c = \\frac{r_a - r_p}{2}$, e a excentricidade vale $e = \\frac{c}{a} = \\frac{r_a - r_p}{r_a + r_p}$.",
            "sol": "Calculando os parâmetros da elipse:\n- Semieixo maior: $a = \\frac{8 + 2}{2} = 5\\text{ UA}$;\n- Semidistância focal: $c = a - r_p = 5 - 2 = 3\\text{ UA}$.\n\nLogo, a excentricidade é:\n\n$$e = \\frac{c}{a} = \\frac{3}{5} = 0{,}60$$\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\ne = Fraction(8 - 2, 8 + 2)\nRESULT = f'{float(e):.2f}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'0.25', '0.40', '0.50', RESULT, '0.75'}) == 5\n",
            "exp": "0.60",
        },
        # 16 - Nível 4 | astronomia-ensino-medio | gravitacao-forca-peso | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q03",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "gravitacao-forca-peso",
            "skill": "Decaimento quadrático do campo gravitacional com a distância ao centro planetário.",
            "mech": "A altitude h = R_T corresponde à distância r = 2 R_T do centro => g' = g_0 / 4.",
            "given": "Satélite posicionado a uma altitude igual ao raio da Terra (h = R_T), com g_0 = 10 m/s^2.",
            "asked": "Intensidade do campo gravitacional terrestre nessa altitude.",
            "inv": "Cálculo da gravidade atuante em satélite de órbita média.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "variação da gravidade com a altitude orbital",
            "title": "Gravidade terrestre a uma altitude igual ao raio da Terra",
            "stmt": "Um satélite artificial orbita a uma altitude $h$ exatamente igual ao raio da Terra ($h = R_T$), de modo que sua distância até o **centro** do planeta mede $r = 2R_T$. Adotando a aceleração gravitacional ao nível do mar como $g_0 = 10\\text{ m/s}^2$, qual é a intensidade da aceleração gravitacional terrestre na órbita desse satélite?",
            "opts": opt("$0\\text{ m/s}^2$", "$1{,}25\\text{ m/s}^2$", "$2{,}5\\text{ m/s}^2$", "$5{,}0\\text{ m/s}^2$", "$10{,}0\\text{ m/s}^2$"),
            "ans": "C",
            "hint": "Pela Lei da Gravitação Universal, $g(r) = \\frac{GM}{r^2}$: dobrando a distância ao centro ($r = 2R_T$), o campo gravitacional divide-se por $2^2 = 4$.",
            "sol": "Como a gravidade varia com o inverso do quadrado da distância ao centro da Terra:\n\n$$g(2R_T) = \\frac{g_0}{2^2} = \\frac{10}{4} = 2{,}5\\text{ m/s}^2$$\n\nAlternativa correta: C.",
            "proof": "from fractions import Fraction\ng = Fraction(10, 2**2)\nRESULT = str(float(g))\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({0.0, 1.25, float(g), 5.0, 10.0}) == 5\n",
            "exp": "2.5",
        },
        # 17 - Nível 4 | astronomia-ensino-medio | brilho-fluxo-magnitude-luminosidade | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q04",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Aplicação da Lei de Stefan-Boltzmann L = 4 pi R^2 sigma T^4 para luminosidade estelar.",
            "mech": "Mesma temperatura efetiva e raio 3 vezes maior implica luminosidade 3^2 = 9 vezes maior.",
            "given": "Duas estrelas com mesma temperatura superficial, uma com raio 3 vezes o da outra.",
            "asked": "Razão entre as luminosidades totais emitidas pelas duas estrelas.",
            "inv": "Comparação entre anã e gigante de mesma classe espectral no diagrama HR.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "luminosidade estelar pela Lei de Stefan-Boltzmann",
            "title": "Potência irradiada ao dobrar a temperatura fotosférica",
            "stmt": "Considere dois astros esféricos de mesmo raio físico ($R_1 = R_2$) irradiando como corpos negros segundo $P = 4\\pi R^2 \\sigma T^4$. Se a temperatura efetiva do primeiro astro for exatamente o dobro da do segundo ($T_1 = 2T_2$), por qual fator a potência total irradiada pelo primeiro supera a do segundo?",
            "opts": opt("$2$ vezes", "$4$ vezes", "$8$ vezes", "$12$ vezes", "$16$ vezes"),
            "ans": "E",
            "hint": "Como os raios são iguais, a razão das potências depende da quarta potência da razão das temperaturas: $\\left(\\frac{T_1}{T_2}\\right)^4$.",
            "sol": "Mantendo o raio constante na lei de Stefan-Boltzmann ($P \\propto T^4$), ao dobrar a temperatura temos:\n\n$$\\frac{P_1}{P_2} = \\left(\\frac{2T_2}{T_2}\\right)^4 = 2^4 = 16$$\n\nAlternativa correta: E.",
            "proof": "res = 2**4\nRESULT = str(res)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({2, 4, 8, 12, res}) == 5\n",
            "exp": "16",
        },
        # 18 - Nível 4 | astronomia-ensino-medio | unidades-de-distancia | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q05",
            "level": "Nível 4", "area": "astronomia", "diff": "facil", "topic": "astronomia-ensino-medio", "sub": "unidades-de-distancia",
            "skill": "Conversão quantitativa de 1 ano-luz em quilômetros usando notação científica.",
            "mech": "d = c * t com c = 3,0 x 10^5 km/s e t = 3,15 x 10^7 s.",
            "given": "Rapidez da luz no vácuo e duração aproximada de um ano em segundos.",
            "asked": "Extensão de 1 ano-luz expressa em quilômetros em notação científica.",
            "inv": "Cálculo fundamental de conversão astronômica em notação científica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "conversão de ano-luz para quilômetros em notação científica",
            "title": "Quantos quilômetros cabem em um ano-luz",
            "stmt": "Adotando $c = 3{,}0 \\times 10^5\\text{ km/s}$ para a propagação da luz no vácuo e aproximando a duração de um ano por $t = 3{,}15 \\times 10^7\\text{ segundos}$, quanto mede $1\\text{ ano-luz}$ em quilômetros?",
            "opts": opt(
                "$9{,}45 \\times 10^{12}\\text{ km}$",
                "$9{,}45 \\times 10^{11}\\text{ km}$",
                "$6{,}15 \\times 10^{12}\\text{ km}$",
                "$9{,}45 \\times 10^{13}\\text{ km}$",
                "$3{,}15 \\times 10^{12}\\text{ km}$",
            ),
            "ans": "A",
            "hint": "Multiplique os coeficientes $3{,}0 \\cdot 3{,}15$ e some os expoentes $5 + 7$.",
            "sol": "Calculando $d = c \\cdot t$:\n\n$$d = (3{,}0 \\times 10^5) \\cdot (3{,}15 \\times 10^7) = 9{,}45 \\times 10^{12}\\text{ km}$$\n\n(Quase $9{,}5$ trilhões de quilômetros!)\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nd = Fraction(3, 1) * Fraction(315, 100)\nRESULT = f'{float(d):.2f}e12'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '9.45e11', '6.15e12', '9.45e13', '3.15e12'}) == 5\n",
            "exp": "9.45e12",
        },
        # 19 - Nível 4 | astronomia-ensino-medio | lei-de-hubble | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q06",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "lei-de-hubble",
            "skill": "Cálculo da velocidade de recessão galáctica pela Lei de Hubble v = H_0 * d.",
            "mech": "Multiplicação direta de H_0 = 70 km/(s·Mpc) por distância d = 150 Mpc.",
            "given": "Aglomerado galáctico situado a 150 Mpc e constante cosmológica H_0 = 70 km/(s·Mpc).",
            "asked": "Velocidade média de recessão do aglomerado em km/s.",
            "inv": "Observação cosmológica de aglomerado de galáxias distante.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "velocidade de recessão de aglomerado galáctico",
            "title": "Proporcionalidade cosmológica entre dois aglomerados",
            "stmt": "Em um levantamento extragaláctico, um aglomerado $A$ situado a $40\\text{ Mpc}$ apresenta velocidade de recessão de $2\\,800\\text{ km/s}$. Admitindo expansão linear uniforme do espaço ($v \\propto d$), qual velocidade de recessão é esperada para um segundo aglomerado $B$ situado a $150\\text{ Mpc}$?",
            "opts": opt(
                "$2\\,140\\text{ km/s}$",
                "$7\\,500\\text{ km/s}$",
                "$9\\,800\\text{ km/s}$",
                "$10\\,500\\text{ km/s}$",
                "$15\\,000\\text{ km/s}$",
            ),
            "ans": "D",
            "hint": "Use a regra de proporcionalidade direta: $\\frac{v_B}{150} = \\frac{2\\,800}{40}$.",
            "sol": "Pela proporcionalidade direta da expansão cósmica:\n\n$$v_B = 2\\,800 \\cdot \\frac{150}{40} = 70 \\cdot 150 = 10\\,500\\text{ km/s}$$\n\nAlternativa correta: D.",
            "proof": "v = 70 * 150\nRESULT = str(v)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({2140, 7500, 9800, v, 15000}) == 5\n",
            "exp": "10500",
        },
        # 20 - Nível 4 | astronomia-ensino-medio | ondas-espectro-eletromagnetico-doppler | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q07",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "ondas-espectro-eletromagnetico-doppler",
            "skill": "Determinação de temperatura estelar pela Lei do Deslocamento de Wien.",
            "mech": "Cálculo T = b / lambda_max com b = 2,9 x 10^6 nm·K e lambda_max = 290 nm.",
            "given": "Curva de corpo negro de estrela quente com pico em 290 nm.",
            "asked": "Temperatura superficial estimada da estrela em kelvin.",
            "inv": "Espectrofotometria de estrela branca-azulada usando Lei de Wien.",
            "fig": ("oba-b3-20-curva-planck.svg", "Curva de intensidade espectral com pico em 290 nm indicando aplicação da Lei de Wien.", "Curva espectral com pico de emissão em 290 nm."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo de temperatura estelar pela Lei de Wien",
            "title": "Temperatura superficial estelar pela Lei de Wien",
            "stmt": "A espectrofotometria de uma estrela branca-azulada revelou que o pico de emissão de sua curva de radiação (ilustrada) ocorre em $\\lambda_{\\text{máx}} = 290\\text{ nm}$ (no ultravioleta próximo). Aplicando a Lei de Wien $\\lambda_{\\text{máx}} \\cdot T = 2{,}9 \\times 10^6\\text{ nm}\\cdot\\text{K}$, qual valor de temperatura efetiva $T$ corresponde a esse pico?",
            "opts": opt("$5\\,800\\text{ K}$", "$10\\,000\\text{ K}$", "$8\\,400\\text{ K}$", "$14\\,500\\text{ K}$", "$29\\,000\\text{ K}$"),
            "ans": "B",
            "hint": "Isole $T = \\frac{2{,}9 \\times 10^6}{290}$ escrevendo $290 = 2{,}9 \\times 10^2$.",
            "sol": "Usando a Lei de Wien:\n\n$$T = \\frac{2{,}9 \\times 10^6}{2{,}9 \\times 10^2} = 10^4 = 10\\,000\\text{ K}$$\n\nAlternativa correta: B.",
            "proof": "T = int(2.9e6 // 290)\nRESULT = str(T)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({5800, T, 8400, 14500, 29000}) == 5\n",
            "exp": "10000",
        },
        # 21 - Nível 4 | astronomia-ensino-medio | calor-magnetismo-manchas-solares | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q08",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "calor-magnetismo-manchas-solares",
            "skill": "Mecanismo físico das auroras polares (vento solar + magnetosfera + gases atmosféricos).",
            "mech": "Partículas carregadas solares canalizadas pelas linhas de campo magnético excitam átomos de O e N.",
            "given": "Tempestade geomagnética solar gerando cortinas luminosas verdes e vermelhas em altas latitudes.",
            "asked": "Explicação física correta da formação das auroras boreal e austral.",
            "inv": "Monitoramento de clima espacial e auroras durante máximo solar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "formação de auroras polares por tempestades solares",
            "title": "A física das auroras polares em tempestades solares",
            "stmt": "Após intensas ejeções de massa coronal do Sol, observadores em regiões de alta latitude testemunham cortinas luminosas esverdeadas e avermelhadas dançando no céu noturno — as auroras polares.\n\nQual processo físico gera essa luminosidade na alta atmosfera terrestre?",
            "opts": opt(
                "Reflexo direto da luz da Lua sobre icebergs flutuantes no Ártico",
                "Partículas eletricamente carregadas do vento solar são guiadas pelo campo magnético terrestre até os polos e colidem com átomos de oxigênio e nitrogênio da alta atmosfera, fazendo-os emitir luz",
                "Queima de meteoros de gelo exclusivamente acima dos polos geográficos",
                "Refração da luz solar em nuvens baixas de chuva congelada",
                "Descargas elétricas emitidas pelos oceanos polares para o espaço",
            ),
            "ans": "B",
            "hint": "O campo magnético da Terra desvia o vento solar na maior parte do planeta, mas suas linhas de campo convergem perto dos polos magnéticos.",
            "sol": "As auroras resultam da interação entre **partículas carregadas do vento solar** (prótons e elétrons) canalizadas pela **magnetosfera terrestre** para as regiões polares, onde excitam átomos de oxigênio e nitrogênio da alta atmosfera; ao desexcitarem-se, esses átomos emitem fótons em cores características.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'vento_solar_magnetosfera_O_N'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "vento_solar_magnetosfera_O_N",
        },
        # 22 - Nível 4 | astronomia-ensino-medio | evolucao-estelar-estagios-finais | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q09",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "evolucao-estelar-estagios-finais",
            "skill": "Colapso de núcleo de ferro em estrelas massivas (> 8 M_sol) e explosão de supernova.",
            "mech": "Fusão de ferro absorve energia em vez de liberar => perda de pressão => colapso gravitacional.",
            "given": "Estrela supergigante de 20 massas solares formando núcleo de ferro.",
            "asked": "Por que a formação do núcleo de ferro desencadeia o colapso em supernova.",
            "inv": "Física nuclear do fim de vida de estrelas supermassivas.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "colapso do núcleo de ferro em supernovas de estrelas massivas",
            "title": "O papel do núcleo de ferro nas explosões de supernova",
            "stmt": "Estrelas muito massivas ($M > 8\\,M_\\odot$) fundem elementos sucessivamente mais pesados em seu interior (hidrogênio, hélio, carbono, neônio, oxigênio e silício) até acumularem um núcleo central de **ferro**. Em poucos instantes após atingir esse estágio, a estrela sofre um colapso catastrófico seguido de uma explosão de supernova.\n\nPor que o núcleo de ferro interrompe o equilíbrio hidrostático da estrela?",
            "opts": opt(
                "Porque o ferro é leve demais e flutua instantaneamente para fora da estrela",
                "Porque o ferro solidifica a estrela inteira em um bloco magnético imóvel",
                "Porque o ferro reage com a água espacial apagando a estrela",
                "Porque reações de fusão envolvendo ferro não liberam energia (são endotérmicas), cessando a sustentação térmica contra o colapso gravitacional",
                "Porque o ferro transforma toda a estrela imediatamente em uma anã branca fria",
            ),
            "ans": "D",
            "hint": "O núcleo de ferro-56 possui energia de ligação por núcleon máxima: fundir ferro consome energia em vez de gerar calor para sustentar a gravidade.",
            "sol": "Enquanto fusões de elementos mais leves que o ferro liberam energia que sustenta a estrela contra a gravidade, **fundir ferro absorve energia** (reação endotérmica). Sem geração de energia no núcleo, a gravidade vence abruptamente, desencadeando o colapso em **supernova**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'fusao_ferro_endotermica'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "fusao_ferro_endotermica",
        },
        # 23 - Nível 4 | astronomia-ensino-medio | origem-sistema-solar-universo | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q10",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "origem-sistema-solar-universo",
            "skill": "Papel da linha de gelo (frost line) na diferenciação entre planetas internos e externos.",
            "mech": "Gradiente térmico no disco protoplanetário permitiu apenas rochas/metais perto do Sol e gelos/gases longe.",
            "given": "Distribuição composicional do Sistema Solar: rochosos perto do Sol, gigantes gasosos/gelados longe.",
            "asked": "Explicação física baseada na temperatura do disco protoplanetário.",
            "inv": "Estudo da linha de gelo em sistemas planetários jovens.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "linha de gelo e diferenciação planetária no Sistema Solar",
            "title": "A linha de gelo e a arquitetura do Sistema Solar",
            "stmt": "Na arquitetura do nosso Sistema Solar, os mundos próximos ao Sol são pequenos e ricos em metais e silicatos, enquanto além do cinturão de asteroides formaram-se gigantes compostos majoritariamente por hidrogênio, hélio e gelos voláteis (água, metano e amônia).\n\nQual mecanismo físico no disco protoplanetário explica essa divisão?",
            "opts": opt(
                "Os planetas gasosos foram empurrados para longe apenas pela gravidade da Lua",
                "Metais e rochas não existiam na região externa da nebulosa solar",
                "O gradiente de temperatura do disco: perto do Sol jovem, apenas metais e silicatos condensavam sólidos; além da 'linha de gelo', compostos voláteis congelavam e permitiam núcleos massivos capazes de reter gases leves",
                "A luz solar transformou rochas sólidas em gás hidrogênio perto de Júpiter",
                "Os planetas internos formaram-se bilhões de anos depois dos externos",
            ),
            "ans": "C",
            "hint": "Perto do Sol recém-nascido era quente demais para água e metano congelarem em grãos sólidos; além da linha de gelo, havia muito mais material sólido disponível.",
            "sol": "O forte **gradiente térmico** do disco protoplanetário criou a chamada **linha de gelo**: na região interna quente, apenas silicatos e metais condensavam (formando planetas rochosos compactos); na região externa fria, água, amônia e metano congelaram, formando núcleos massivos capazes de capturar enormes envoltórios de hidrogênio e hélio.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'gradiente_termico_linha_de_gelo'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "gradiente_termico_linha_de_gelo",
        },
        # 24 - Nível 4 | astronautica-ensino-medio | corrida-espacial-guerra-fria | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q11",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "corrida-espacial-guerra-fria",
            "skill": "Reconhecimento de pioneiros da astronáutica: Valentina Tereshkova e Alexei Leonov.",
            "mech": "Associação correta entre pioneiros espaciais da década de 1960 e seus feitos históricos.",
            "given": "Feitos históricos de 1963 (Vostok 6) e 1965 (Voskhod 2).",
            "asked": "Identificação correta dos dois feitos pioneiros.",
            "inv": "Exposição histórica sobre pioneirismo em voos tripulados.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "pioneirismo em voos tripulados na década de 1960",
            "title": "Pioneiros dos voos tripulados na década de 1960",
            "stmt": "Na década de 1960, dois marcos memoráveis ampliaram a presença humana no espaço: o voo solo da cosmonauta **Valentina Tereshkova** a bordo da Vostok 6 (1963) e a saída de **Alexei Leonov** da cápsula Voskhod 2 (1965).\n\nEsses dois marcos correspondem, respectivamente, a:",
            "opts": opt(
                "Primeira mulher a viajar ao espaço e primeira caminhada espacial (atividade extraveicular)",
                "Primeiro pouso em Marte e primeiro acoplamento com a ISS",
                "Primeira órbita lunar tripulada e lançamento do telescópio Hubble",
                "Primeiro lançamento do foguete Saturn V e pouso da Apollo 11",
                "Primeiro satélite brasileiro e primeira sonda a cruzar Plutão",
            ),
            "ans": "A",
            "hint": "Tereshkova completou 48 órbitas em 1963 e Leonov flutuou por cerca de 12 minutos fora da espaçonave em 1965.",
            "sol": "**Valentina Tereshkova** (Vostok 6, junho de 1963) tornou-se a **primeira mulher no espaço**, e **Alexei Leonov** (Voskhod 2, março de 1965) realizou a **primeira caminhada espacial** da história.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'primeira_mulher:primeira_EVA'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "primeira_mulher:primeira_EVA",
        },
        # 25 - Nível 4 | astronautica-ensino-medio | comunicacao-de-astronautas | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 4:Q12",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "comunicacao-de-astronautas",
            "skill": "Latência bidirecional de telecomunicações eletromagnéticas espaciais.",
            "mech": "Divisão da distância dobrada pela rapidez luminosa no vácuo.",
            "given": "Separação média de 384 mil km e propagação eletromagnética.",
            "asked": "Intervalo mínimo de resposta completa ida e retorno.",
            "inv": "Planejamento de telemetria com estação selenográfica.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "latência de comunicação por rádio entre Terra e base lunar",
            "title": "Tempo de propagação de telemetria desde Vênus",
            "stmt": "Durante a aproximação máxima entre Vênus e a Terra, uma sonda em órbita venusiana envia um pacote de telemetria por micro-ondas percorrendo $4{,}5 \\times 10^7\\text{ km}$ no vácuo até uma antena receptora terrestre. Adotando $c = 3{,}0 \\times 10^5\\text{ km/s}$, quantos segundos esse pacote leva na viagem de ida até a Terra?",
            "opts": opt("$45\\text{ s}$", "$75\\text{ s}$", "$90\\text{ s}$", "$120\\text{ s}$", "$150\\text{ s}$"),
            "ans": "E",
            "hint": "Divida a separação $4{,}5 \\times 10^7\\text{ km}$ pela rapidez eletromagnética $3{,}0 \\times 10^5\\text{ km/s}$.",
            "sol": "Calculando o tempo de viagem unidirecional:\n\n$$t = \\frac{4{,}5 \\times 10^7}{3{,}0 \\times 10^5} = 1{,}5 \\times 10^2 = 150\\text{ segundos}$$\n\nAlternativa correta: E.",
            "proof": "t = int(4.5e7 // 3.0e5)\nRESULT = str(t)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({45, 75, 90, 120, t}) == 5\n",
            "exp": "150",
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
