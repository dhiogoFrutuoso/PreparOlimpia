"""Gerador autoral do lote oba_b1 (25 questões — OBA Níveis 1 a 4, Astronomia e Astronáutica)."""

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

BATCH_ID = "oba_b1"
S = THEMES["oba_espacial"]
STARS = [
    (28, 24, 1.3), (74, 42, 1.0), (140, 18, 1.5), (210, 32, 1.1),
    (295, 22, 1.6), (362, 40, 1.2), (388, 92, 1.0), (42, 188, 1.4),
    (118, 204, 1.0), (268, 208, 1.3), (344, 186, 1.5), (392, 212, 1.1),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_rotacao_dia_noite() -> str:
    s = space_canvas(420, 240, "Ilustração espacial do Sol iluminando metade da Terra em rotação, mostrando lado diurno e lado noturno.")
    sun_g = s.radial_gradient("sunG", [("0%", S["sun_core"], None), ("65%", S["sun_mid"], None), ("100%", S["sun_glow"], 0.9)])
    s.circle(54, 120, 38, fill=sun_g, stroke="none")
    for ang in (-24, -12, 0, 12, 24):
        y = 120 + ang * 2.1
        s.arrow(102, y, 174, y, stroke=S["sun_core"], stroke_width=1.8, head_size=6)
    cx, cy, r = 258, 120, 56
    # Terra inteira (lado noturno) + metade esquerda iluminada
    s.circle(cx, cy, r, fill="#1e3a8a", stroke=S["earth_atmo"], stroke_width=2.2)
    s.path(f"M {cx} {cy - r} A {r} {r} 0 0 0 {cx} {cy + r} Z", fill=S["earth_ocean"], stroke="none")
    s.path(f"M {cx - 26} {cy - 24} Q {cx - 12} {cy - 34} {cx - 4} {cy - 10} Q {cx - 16} {cy + 14} {cx - 32} {cy + 4} Z", fill=S["earth_land"], fill_opacity=0.85, stroke="none")
    s.line(cx, cy - r - 18, cx, cy + r + 18, stroke=S["orbit"], stroke_width=1.8, dash="4 3")
    s.text(54, 176, "Sol", size=13, weight=700, fill=S["sun_core"])
    s.text(cx - 28, cy + 5, "DIA", size=12, weight=700, fill=S["ink_light"])
    s.text(cx + 28, cy + 5, "NOITE", size=12, weight=700, fill=S["muted_light"])
    s.text(cx, cy - r - 24, "Eixo de rotação", size=11, weight=700, fill=S["orbit"])
    s.text(358, 120, "Giro: 24 h", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_eclipse_lunar() -> str:
    s = space_canvas(420, 230, "Alinhamento Sol, Terra e Lua mostrando a Lua mergulhada no cone de sombra da Terra durante um eclipse lunar total.")
    sun_g = s.radial_gradient("sunE", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(56, 115, 34, fill=sun_g, stroke="none")
    # Cone de umbra da Terra
    ex, ey, er = 210, 115, 28
    s.polygon([(ex, ey - er), (382, ey - 10), (382, ey + 10), (ex, ey + er)], fill="#020617", fill_opacity=0.72, stroke=S["orbit"], stroke_width=1.0)
    s.circle(ex, ey, er, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.0)
    s.circle(ex - 6, ey - 4, 8, fill=S["earth_land"], fill_opacity=0.8)
    lx, ly = 330, 115
    s.circle(lx, ly, 13, fill="#b91c1c", stroke="#fca5a5", stroke_width=1.5)
    s.text(56, 168, "Sol", size=13, weight=700, fill=S["sun_core"])
    s.text(ex, ey + 48, "Terra", size=13, weight=700, fill=S["ink_light"])
    s.text(lx, ly + 36, "Lua (na umbra)", size=12, weight=700, fill="#fca5a5")
    s.text(285, 58, "Alinhamento Sol–Terra–Lua", size=12, weight=700, fill=S["orbit"])
    return s.render()


def svg_foguete_estagios() -> str:
    s = space_canvas(400, 240, "Foguete espacial de dois estágios com coifa de carga útil, tanques de propelente e chama na base.")
    # Foguete centralizado em x=140
    cx = 136
    # Coifa
    s.polygon([(cx, 30), (cx - 18, 66), (cx + 18, 66)], fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.4)
    # 2o estagio
    s.rect(cx - 18, 66, 36, 42, fill=S["rocket_body"], stroke=S["rocket_shade"], stroke_width=1.4)
    # 1o estagio
    s.rect(cx - 22, 108, 44, 66, fill=S["rocket_body"], stroke=S["rocket_shade"], stroke_width=1.4)
    s.rect(cx - 22, 134, 44, 12, fill=S["rocket_gold"], stroke="none")
    # Aletas
    s.polygon([(cx - 22, 150), (cx - 38, 178), (cx - 22, 174)], fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.1)
    s.polygon([(cx + 22, 150), (cx + 38, 178), (cx + 22, 174)], fill=S["rocket_accent"], stroke=S["ink_light"], stroke_width=1.1)
    # Chama
    s.polygon([(cx - 14, 174), (cx, 214), (cx + 14, 174)], fill=S["flame_outer"], stroke="none")
    s.polygon([(cx - 7, 174), (cx, 198), (cx + 7, 174)], fill=S["flame_inner"], stroke="none")
    # Setas explicativas
    s.line(cx + 22, 48, 224, 48, stroke=S["orbit"], stroke_width=1.4, dash="3 2")
    s.text(230, 52, "Carga útil (satélite)", size=12, weight=700, fill=S["ink_light"], anchor="start")
    s.line(cx + 22, 86, 224, 86, stroke=S["orbit"], stroke_width=1.4, dash="3 2")
    s.text(230, 90, "2º estágio", size=12, weight=700, fill=S["orbit"], anchor="start")
    s.line(cx + 26, 140, 224, 140, stroke=S["rocket_gold"], stroke_width=1.4, dash="3 2")
    s.text(230, 144, "1º estágio (descartável)", size=12, weight=700, fill=S["rocket_gold"], anchor="start")
    s.line(cx + 16, 194, 224, 194, stroke=S["flame_outer"], stroke_width=1.4, dash="3 2")
    s.text(230, 198, "Empuxo dos gases", size=12, weight=700, fill=S["flame_inner"], anchor="start")
    return s.render()


def svg_estacoes_inclinacao() -> str:
    s = space_canvas(420, 240, "Terra em dois lados opostos da órbita solar com eixo inclinado em 23,5 graus ilustrando estações opostas nos hemisférios.")
    s.ellipse(210, 120, 138, 62, fill="none", stroke=S["orbit"], stroke_width=1.6, dash="5 4")
    sun_g = s.radial_gradient("sunEst", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(210, 120, 24, fill=sun_g, stroke="none")
    # Terra esquerda (dezembro: Hemisfério Sul inclinado para o Sol)
    for tx, ty, lbl_top, lbl_bot in [
        (72, 120, "Junho", "Sul: Inverno"),
        (348, 120, "Dezembro", "Sul: Verão"),
    ]:
        s.circle(tx, ty, 20, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=1.8)
        # Eixo inclinado para a direita (23.5 deg)
        s.line(tx - 11, ty + 26, tx + 11, ty - 26, stroke=S["sun_core"], stroke_width=2.0)
        s.text(tx, ty - 38, lbl_top, size=12, weight=700, fill=S["ink_light"])
        s.text(tx, ty + 46, lbl_bot, size=11, weight=700, fill=S["orbit"])
    s.text(210, 162, "Sol", size=12, weight=700, fill=S["sun_core"])
    s.text(210, 32, "Inclinação axial de 23,5° gera as estações", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_mare_sizigia() -> str:
    s = space_canvas(420, 230, "Esquema de maré de sizígia com Sol, Terra e Lua alinhados, destacando os bojos oceânicos alongados.")
    sun_g = s.radial_gradient("sunM", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(54, 115, 30, fill=sun_g, stroke="none")
    # Bojo de maré alongado em torno da Terra
    ex, ey = 216, 115
    s.ellipse(ex, ey, 54, 30, fill=S["earth_atmo"], fill_opacity=0.38, stroke=S["orbit"], stroke_width=1.6)
    s.circle(ex, ey, 24, fill=S["earth_ocean"], stroke=S["ink_light"], stroke_width=1.4)
    s.circle(344, 115, 13, fill=S["moon_lit"], stroke=S["moon_crater"], stroke_width=1.5)
    s.line(88, 115, 326, 115, stroke=S["orbit"], stroke_width=1.2, dash="4 3")
    s.text(54, 164, "Sol", size=12, weight=700, fill=S["sun_core"])
    s.text(ex, ey + 52, "Terra + bojos de maré", size=12, weight=700, fill=S["ink_light"])
    s.text(344, 148, "Lua Cheia", size=12, weight=700, fill=S["moon_lit"])
    s.text(216, 36, "Alinhamento de Sizígia (Maré Viva)", size=13, weight=700, fill=S["sun_core"])
    return s.render()


def svg_kepler_orbita() -> str:
    s = space_canvas(420, 230, "Órbita elíptica de um planeta em torno do Sol em um foco, marcando periélio e afélio.")
    cx, cy, rx, ry = 210, 120, 144, 72
    s.ellipse(cx, cy, rx, ry, fill="none", stroke=S["orbit"], stroke_width=2.0)
    fx = cx - 86
    sun_g = s.radial_gradient("sunK", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(fx, cy, 18, fill=sun_g, stroke="none")
    # Planeta no periélio e no afélio
    px_per = cx - rx
    px_afe = cx + rx
    s.circle(px_per, cy, 8, fill=S["earth_atmo"], stroke=S["ink_light"], stroke_width=1.4)
    s.circle(px_afe, cy, 8, fill=S["earth_atmo"], stroke=S["ink_light"], stroke_width=1.4)
    s.text(fx, cy + 34, "Sol (foco)", size=11, weight=700, fill=S["sun_core"])
    s.text(px_per + 6, cy - 20, "Periélio", size=12, weight=700, fill=S["ink_light"])
    s.text(px_per + 8, cy + 28, "v máxima", size=11, weight=700, fill=S["rocket_gold"])
    s.text(px_afe - 10, cy - 20, "Afélio", size=12, weight=700, fill=S["ink_light"])
    s.text(px_afe - 10, cy + 28, "v mínima", size=11, weight=700, fill=S["muted_light"])
    s.text(210, 30, "1ª e 2ª Leis de Kepler", size=13, weight=700, fill=S["ink_light"])
    return s.render()


FIGURES = {
    "oba-b1-02-rotacao-dia-noite.svg": svg_rotacao_dia_noite,
    "oba-b1-04-eclipse-lunar.svg": svg_eclipse_lunar,
    "oba-b1-06-foguete-estagios.svg": svg_foguete_estagios,
    "oba-b1-09-estacoes-inclinacao.svg": svg_estacoes_inclinacao,
    "oba-b1-13-mare-sizigia.svg": svg_mare_sizigia,
    "oba-b1-16-kepler-orbita.svg": svg_kepler_orbita,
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
        # 01 - Nível 1 | astronomia-base | forma-e-atmosfera-da-terra | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q01",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Reconhecimento das funções protetoras da camada gasosa que envolve o planeta.",
            "mech": "Associação entre atmosfera terrestre, retenção térmica e queima de meteoroides por atrito.",
            "given": "Descrição observacional do céu azul e da desintegração de estrelas cadentes.",
            "asked": "Identificação do papel protetor da atmosfera terrestre.",
            "inv": "Observação noturna de chuva de meteoros em clube infantil de astronomia.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação de meteoros e proteção atmosférica terrestre",
            "title": "Escudo invisível contra meteoroides no céu noturno",
            "stmt": "Durante um acampamento de observação do céu, crianças viram pequenos riscos brilhantes cruzarem a escuridão — as chamadas estrelas cadentes (meteoros). A monitora explicou que quase todos esses fragmentos rochosos se vaporizam antes de atingir o solo graças a uma camada gasosa que envolve nosso planeta.\n\nQual é o nome dessa camada protetora e outro benefício essencial que ela proporciona à vida na Terra?",
            "opts": opt(
                "Litosfera; impede a formação de nuvens",
                "Hidrosfera; bloqueia totalmente a luz visível do Sol",
                "Atmosfera; retém parte do calor solar e fornece gases respiráveis",
                "Crostasfera; faz a Lua girar em torno da Terra",
                "Magnetosfera sólida; transforma rochas espaciais em gelo",
            ),
            "ans": "C",
            "hint": "Pense na camada de ar onde voam aviões, formam-se nuvens e ocorre o atrito que aquece meteoroides.",
            "sol": "A camada gasosa que envolve a Terra é a **atmosfera**. Além de vaporizar pequenos meteoroides pelo atrito com o ar, ela retém parte do calor (efeito estufa natural), filtra radiações nocivas e fornece oxigênio para a respiração.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'atmosfera'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "atmosfera",
        },
        # 02 - Nível 1 | astronomia-base | rotacao-polos-equador-dia-noite | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q02",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Relação entre o movimento de rotação da Terra e a sucessão de dias e noites.",
            "mech": "Giro axial de aproximadamente 24 horas alternando face iluminada e face sombreada.",
            "given": "Ilustração do Sol iluminando metade do globo terrestre em giro contínuo.",
            "asked": "Causa astronômica da alternância entre dia e noite e sua duração aproximada.",
            "inv": "Comparação de horários entre Brasil e Japão via videochamada escolar.",
            "fig": ("oba-b1-02-rotacao-dia-noite.svg", "Sol iluminando metade da Terra em rotação de 24 horas, separando dia e noite.", "Alternância entre dia e noite causada pela rotação terrestre."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "alternância de dia e noite em globo giratório",
            "title": "Por que é dia aqui e noite do outro lado da Terra",
            "stmt": "Ao conversar por vídeo com um amigo no Japão, uma estudante brasileira percebeu que, enquanto no Brasil o Sol brilhava ao meio-dia, no Japão já era madrugada escura. A ilustração mostra como a luz solar ilumina apenas metade da Terra de cada vez.\n\nQual movimento da Terra explica a alternância diária entre dia e noite e quanto tempo leva uma volta completa?",
            "opts": opt(
                "Translação, com duração aproximada de 365 dias",
                "Precessão, com duração aproximada de 12 horas",
                "Translação, com duração aproximada de 24 horas",
                "Rotação, com duração aproximada de 29 dias",
                "Rotação, com duração aproximada de 24 horas",
            ),
            "ans": "E",
            "hint": "O movimento da Terra girando em torno de seu próprio eixo como um pião completa uma volta a cada dia.",
            "sol": "A sucessão entre dias e noites ocorre por causa da **rotação** da Terra em torno de seu próprio eixo imaginário, que leva cerca de **24 horas** para completar um giro.\n\nAlternativa correta: E.",
            "proof": "hours = 24\nRESULT = f'rotacao:{hours}h'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "rotacao:24h",
        },
        # 03 - Nível 1 | astronomia-base | translacao-ano-estacoes | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q03",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Associação entre translação terrestre, ano calendário e ano bissexto.",
            "mech": "Acúmulo de ~6 horas extras por ano gerando 1 dia extra a cada 4 anos.",
            "given": "Duração aproximada da órbita terrestre de 365 dias e 6 horas.",
            "asked": "Motivo astronômico da existência do dia 29 de fevereiro a cada quatro anos.",
            "inv": "Planejamento de calendário escolar em turma de iniciação científica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "compreensão astronômica do ano bissexto",
            "title": "O segredo astronômico do dia 29 de fevereiro",
            "stmt": "O percurso orbital completo do nosso planeta em volta da estrela central dura aproximadamente $365$ dias e $6$ horas. Como os calendários civis adotam $365$ dias inteiros, essas $6$ horas excedentes acumulam-se a cada ano.\n\nPassados $4$ anos, quantas horas foram acumuladas e qual ajuste o calendário faz?",
            "opts": opt(
                "24 horas; acrescentando o dia 29 de fevereiro no ano bissexto",
                "12 horas; retirando uma data de março",
                "48 horas; criando dois dias extras em dezembro",
                "6 horas; atrasando os relógios em todo o país",
                "30 horas; trocando o verão pelo inverno",
            ),
            "ans": "A",
            "hint": "Multiplique $6$ horas por $4$ anos e veja a quantos dias inteiros esse total equivale.",
            "sol": "Em $4$ anos, acumulam-se $4 \\cdot 6 = 24\\text{ horas}$, o equivalente a $1$ dia inteiro. Para manter as estações alinhadas ao calendário, adiciona-se o dia **29 de fevereiro** nos anos bissextos.\n\nAlternativa correta: A.",
            "proof": "hrs = 4 * 6\ndays = hrs // 24\nRESULT = f'{hrs}h={days}d'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "24h=1d",
        },
        # 04 - Nível 1 | astronomia-base | fases-da-lua-meses-eclipses | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q04",
            "level": "Nível 1", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Identificação da configuração geométrica e da fase lunar em um eclipse lunar.",
            "mech": "Alinhamento Sol–Terra–Lua com a Lua entrando na sombra terrestre na fase Cheia.",
            "given": "Ilustração espacial da Lua atravessando a umbra da Terra.",
            "asked": "Fase da Lua obrigatória para que ocorra um eclipse lunar.",
            "inv": "Observação de Lua avermelhada durante eclipse lunar total.",
            "fig": ("oba-b1-04-eclipse-lunar.svg", "Alinhamento Sol, Terra e Lua com a Lua no interior da sombra da Terra.", "Configuração geométrica de um eclipse lunar total."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação de eclipse lunar total em clube de astronomia",
            "title": "Em qual fase a Lua pode sofrer um eclipse lunar",
            "stmt": "Em uma noite especial, estudantes observaram a Lua ficar gradualmente escura e avermelhada ao atravessar a região de umbra da Terra no espaço, conforme representado na ilustração.\n\nPara que nosso planeta fique posicionado exatamente entre o astro-rei e nosso satélite natural durante esse eclipse, em qual fase lunar o fenômeno acontece?",
            "opts": opt(
                "Fase Nova (face voltada para nós escura)",
                "Fase Crescente (metade visível iluminada)",
                "Fase Minguante (metade visível iluminada)",
                "Fase Cheia (disco voltado para nós totalmente iluminado)",
                "Independe da fase lunar observada",
            ),
            "ans": "D",
            "hint": "Quando a Terra fica entre o Sol e a Lua, toda a face lunar voltada para nós está voltada para o Sol.",
            "sol": "No alinhamento Sol–Terra–Lua, a luz solar ilumina toda a face da Lua voltada para a Terra — o que corresponde exatamente à fase de **Lua Cheia**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Lua Cheia'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Lua Cheia",
        },
        # 05 - Nível 1 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q05",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Diferenciação entre planetas rochosos internos e gigantes gasosos/gelados externos.",
            "mech": "Ordenamento dos planetas a partir do Sol e identificação do maior planeta.",
            "given": "Comparação entre planetas do Sistema Solar em maquete escolar.",
            "asked": "Identificação correta dos quatro planetas rochosos mais próximos do Sol.",
            "inv": "Montagem de maquete do Sistema Solar em feira escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "classificação dos planetas em maquete do Sistema Solar",
            "title": "Identificando o gigante gasoso entre mundos rochosos",
            "stmt": "Ao organizar cartões astronômicos sobre os oito planetas que orbitam o Sol, uma turma separou quatro mundos de superfície sólida rochosa e misturou por engano um gigante gasoso sem superfície sólida definida.\n\nEntre as cinco opções abaixo, qual planeta é um gigante gasoso (e **não** um planeta rochoso)?",
            "opts": opt("Mercúrio", "Júpiter", "Vênus", "Terra", "Marte"),
            "ans": "B",
            "hint": "Os quatro mundos mais próximos do Sol possuem crosta rochosa; logo após o cinturão de asteroides encontra-se o maior planeta de todos, composto majoritariamente por hidrogênio e hélio.",
            "sol": "Mercúrio, Vênus, Terra e Marte são planetas rochosos (telúricos). Já **Júpiter** é o maior gigante gasoso do Sistema Solar.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Jupiter'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Jupiter",
        },
        # 06 - Nível 1 | astronautica-base | foguetes-sondas-satelites | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 1:Q06",
            "level": "Nível 1", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Compreensão funcional de foguetes de múltiplos estágios e descarte de massa morta.",
            "mech": "Desacoplamento de tanques vazios reduz a massa total e economiza propelente.",
            "given": "Ilustração de foguete multiestágio com carga útil no topo e 1º estágio descartável.",
            "asked": "Razão principal pela qual foguetes espaciais descartam estágios durante a subida.",
            "inv": "Acompanhamento de transmissão ao vivo de lançamento espacial.",
            "fig": ("oba-b1-06-foguete-estagios.svg", "Foguete de dois estágios mostrando coifa de satélite, segundo estágio, primeiro estágio descartável e chama de empuxo.", "Estrutura básica de um foguete lançador de dois estágios."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "lançamento de foguete multiestágio com separação de estágios",
            "title": "Por que foguetes soltam partes durante a subida",
            "stmt": "Ao assistir à transmissão de um lançamento espacial, estudantes notaram que o foguete soltou sua parte inferior poucos minutos após decolar, enquanto a parte superior continuou subindo até colocar o satélite em órbita.\n\nPor que os engenheiros projetam foguetes com estágios separáveis?",
            "opts": opt(
                "Para descartar tanques vazios e reduzir a massa que o foguete precisa continuar acelerando",
                "Para deixar o foguete mais pesado e impedir que ele saia da atmosfera",
                "Porque os motores espaciais só funcionam se o foguete quebrar ao meio",
                "Para usar as asas do primeiro estágio como paraquedas no vácuo",
                "Para diminuir a velocidade do satélite antes de chegar ao espaço",
            ),
            "ans": "A",
            "hint": "Carregar um tanque enorme já vazio desperdiça muito propelente; soltá-lo torna o restante do veículo muito mais leve.",
            "sol": "Quando o propelente do primeiro estágio acaba, sua estrutura vira peso morto. Descartá-lo reduz drasticamente a massa restante, permitindo que o estágio superior acelere o satélite até a velocidade orbital gastando muito menos energia.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'reduzir_massa'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "reduzir_massa",
        },
        # 07 - Nível 2 | astronomia-base | forma-e-atmosfera-da-terra | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q01",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Evidências observacionais diretas da esfericidade da Terra.",
            "mech": "Análise da sombra circular da Terra na Lua e do desaparecimento gradual de navios no horizonte.",
            "given": "Relatos de observação marítima e de eclipses lunares.",
            "asked": "Identificação do conjunto de evidências científicas da forma esférica terrestre.",
            "inv": "Expedição de observação costeira e astronômica no Fundamental.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "evidências observacionais da esfericidade terrestre",
            "title": "Evidências clássicas da forma esférica da Terra",
            "stmt": "Muito antes das fotografias feitas por satélites, astrônomos da Antiguidade já sabiam que a Terra tem forma aproximadamente esférica observando fenômenos cotidianos e celestes.\n\nQual observação confirma diretamente que a superfície da Terra é curva e esférica?",
            "opts": opt(
                "O vento sempre sopra na mesma direção em todas as praias",
                "As nuvens mudam de cor ao entardecer",
                "A água dos rios corre sempre para o norte",
                "A sombra projetada pela Terra sobre a Lua em eclipses lunares é sempre curva (circular)",
                "Todas as estrelas do céu são visíveis simultaneamente de qualquer cidade",
            ),
            "ans": "D",
            "hint": "Qual é o único sólido tridimensional que projeta sombra com contorno circular independentemente de como esteja girado?",
            "sol": "A esfera é o único corpo que projeta sombra circular em qualquer orientação. Durante os eclipses lunares, a borda da sombra da Terra sobre o disco lunar é sempre um arco de círculo — uma das provas clássicas da esfericidade terrestre.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'sombra_circular_eclipse'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "sombra_circular_eclipse",
        },
        # 08 - Nível 2 | astronomia-base | rotacao-polos-equador-dia-noite | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q02",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Orientação pelos pontos cardeais usando o movimento aparente do Sol.",
            "mech": "Rotação de oeste para leste faz o Sol nascer aproximadamente a leste e se pôr a oeste.",
            "given": "Caminhante voltado para o nascer do Sol pela manhã.",
            "asked": "Direção cardeal situada à direita e à esquerda do observador.",
            "inv": "Orientação em trilha matinal usando o nascimento solar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "orientação pelos pontos cardeais ao amanhecer",
            "title": "Orientação pelos pontos cardeais ao amanhecer",
            "stmt": "Em uma manhã de equinócio, uma escoteira posiciona-se em campo aberto olhando diretamente para o ponto do horizonte onde o Sol está nascendo (Leste).\n\nNessa posição, quais pontos cardeais ficam, respectivamente, à sua **esquerda** e à sua **direita**?",
            "opts": opt("Sul e Norte", "Norte e Sul", "Oeste e Norte", "Sul e Oeste", "Oeste e Sul"),
            "ans": "B",
            "hint": "Imagine-se de frente para o Leste em um mapa padrão (onde o Norte fica em cima e o Sul embaixo): qual lado fica na sua mão esquerda?",
            "sol": "Olhando para o **Leste**, o **Oeste** fica às costas, o **Norte** fica à mão **esquerda** e o **Sul** fica à mão **direita**.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Norte:Sul'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Norte:Sul",
        },
        # 09 - Nível 2 | astronomia-base | translacao-ano-estacoes | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q03",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Causa física real das estações do ano (inclinação axial + translação).",
            "mech": "Inclinação de 23,5° altera a incidência solar nos hemisférios, gerando estações opostas.",
            "given": "Ilustração da órbita terrestre com eixo inclinado em junho e dezembro.",
            "asked": "Explicação correta para ser verão no Hemisfério Sul quando é inverno no Hemisfério Norte.",
            "inv": "Comparação climática entre dezembro no Brasil e na Europa.",
            "fig": ("oba-b1-09-estacoes-inclinacao.svg", "Terra em junho e dezembro em órbita ao redor do Sol com eixo inclinado 23,5 graus.", "Eixo inclinado da Terra produzindo estações opostas nos hemisférios."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "inclinação do eixo terrestre e estações opostas",
            "title": "Por que as estações são opostas nos dois hemisférios",
            "stmt": "Em dezembro, enquanto praias do Brasil vivem o início do verão com dias longos e calor intenso, cidades da Europa e da América do Norte enfrentam neve e dias curtos de inverno.\n\nDe acordo com a ilustração, qual é a principal causa das estações do ano na Terra?",
            "opts": opt(
                "A alteração constante na rapidez de giro do globo a cada semana",
                "As sombras projetadas pela Lua sobre o Hemisfério Norte em dezembro",
                "O fato de a Terra ficar muito mais perto do Sol em julho do que em janeiro",
                "A variação da quantidade de nuvens produzidas pelos oceanos",
                "A obliquidade de cerca de 23,5° do eixo terrestre combinada à translação anual ao redor do Sol",
            ),
            "ans": "E",
            "hint": "Se a distância ao Sol fosse a causa principal, os dois hemisférios teriam a mesma estação ao mesmo tempo.",
            "sol": "As estações resultam da **inclinação axial de aproximadamente $23{,}5^\\circ$** mantida pela Terra durante sua **translação** em torno do Sol. Em dezembro, o Hemisfério Sul inclina-se na direção do Sol (recebendo raios mais perpendiculares e dias mais longos), enquanto o Hemisfério Norte inclina-se para longe.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'inclinacao_axial_translacao'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "inclinacao_axial_translacao",
        },
        # 10 - Nível 2 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q05",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Hierarquia cósmica de escalas: satélite, planeta, estrela, galáxia.",
            "mech": "Ordenação crescente de tamanho/escala entre Lua, Terra, Sol e Via Láctea.",
            "given": "Quatro astros/estruturas astronômicas familiares.",
            "asked": "Sequência correta em ordem crescente de dimensões físicas.",
            "inv": "Cartões de escala cósmica em aula de astronomia observacional.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "ordenação de escalas astronômicas no Universo",
            "title": "Ordenando escalas cósmicas em tamanho crescente",
            "stmt": "Para comparar dimensões no Universo, um professor pediu aos alunos que ordenassem quatro objetos em ordem crescente de diâmetro físico: Via Láctea, Terra, Lua e Sol.\n\nQual alternativa apresenta essa sequência crescente corretamente?",
            "opts": opt(
                "Terra, Lua, Sol e Via Láctea",
                "Lua, Sol, Terra e Via Láctea",
                "Lua, Terra, Sol e Via Láctea",
                "Sol, Terra, Lua e Via Láctea",
                "Via Láctea, Sol, Terra e Lua",
            ),
            "ans": "C",
            "hint": "A Lua é um satélite menor que a Terra; a Terra é muito menor que a estrela Sol; e a Via Láctea contém bilhões de estrelas como o Sol.",
            "sol": "Em ordem crescente de tamanho:\n1. **Lua** (diâmetro $\\approx 3\\,474\\text{ km}$);\n2. **Terra** (diâmetro $\\approx 12\\,742\\text{ km}$);\n3. **Sol** (diâmetro $\\approx 1\\,392\\,000\\text{ km}$);\n4. **Via Láctea** (galáxia com cerca de $100\\,000$ anos-luz de extensão).\n\nAlternativa correta: C.",
            "proof": "order = ['Lua', 'Terra', 'Sol', 'Via Lactea']\nRESULT = '<'.join(order)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "Lua<Terra<Sol<Via Lactea",
        },
        # 11 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q06",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Diferenciação entre satélites artificiais, sondas espaciais e foguetes lançadores.",
            "mech": "Função de cada veículo espacial em missões orbitais e interplanetárias.",
            "given": "Descrição de missão não tripulada enviada para estudar Júpiter e suas luas.",
            "asked": "Classificação correta do equipamento enviado além da órbita terrestre.",
            "inv": "Notícia sobre missão robótica explorando planetas externos.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "diferença entre sonda interplanetária, satélite e foguete",
            "title": "Satélite, foguete ou sonda interplanetária?",
            "stmt": "Uma agência espacial enviou um veículo robótico não tripulado equipado com câmeras, painéis solares e espectrômetros para viajar por vários anos até o sistema de Júpiter, fotografar suas luas geladas e enviar os dados por ondas de rádio para a Terra.\n\nComo é denominado esse tipo de espaçonave projetada para explorar outros mundos além da órbita terrestre?",
            "opts": opt(
                "Balão estratosférico meteorológico",
                "Sonda espacial",
                "Telescópio refrator terrestre",
                "Base de lançamento móvel",
                "Módulo de reentrada submarina",
            ),
            "ans": "B",
            "hint": "Diferente de um satélite artificial da Terra, esse robô viaja pelo espaço profundo para investigar outros planetas, cometas ou asteroides.",
            "sol": "Espaçonaves robóticas enviadas para explorar outros planetas, luas, asteroides ou cometas são chamadas de **sondas espaciais** (como Voyager, Juno e New Horizons).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'sonda_espacial'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "sonda_espacial",
        },
        # 12 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 2:Q07",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Princípio físico da propulsão de foguetes no vácuo (3ª Lei de Newton).",
            "mech": "Ação e reação pela ejeção de gases em alta velocidade, sem precisar de ar externo.",
            "given": "Pergunta frequente sobre como foguetes aceleram no vácuo espacial.",
            "asked": "Explicação física correta da propulsão no espaço sem atmosfera.",
            "inv": "Experimento de balão de ar e discussão sobre voo espacial no vácuo.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "propulsão por ação e reação no vácuo espacial",
            "title": "Como um foguete acelera no vácuo do espaço",
            "stmt": "No espaço exterior praticamente não existe ar. Mesmo assim, os motores de foguetes e sondas conseguem alterar sua velocidade e corrigir sua trajetória com precisão.\n\nPor que um motor-foguete funciona perfeitamente no vácuo espacial?",
            "opts": opt(
                "Porque suas asas empurram a luz solar para trás",
                "Porque ele puxa o oxigênio da atmosfera da Lua",
                "Porque a gravidade empurra o foguete sempre para cima",
                "Porque, pela Lei da Ação e Reação, ele expele jatos gasosos velozes pela tubeira traseira e recebe empuxo oposto",
                "Porque hélices giram mais rápido quando não há ar",
            ),
            "ans": "D",
            "hint": "Lembre-se do que acontece quando você solta um balão cheio de ar: o ar escapa para um lado e o balão dispara para o lado oposto.",
            "sol": "O motor-foguete carrega tanto o combustível quanto o oxidante e ejeta gases quentes em altíssima velocidade pela tubeira. Pela **3ª Lei de Newton (Ação e Reação)**, o foguete recebe uma força de empuxo na direção oposta, independentemente de haver ar ao redor.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'terceira_lei_newton'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "terceira_lei_newton",
        },
        # 13 - Nível 3 | astronomia-aprofundamento | coordenadas-solsticios-equinocios-mares | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q01",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Mecanismo gravitacional das marés de sizígia (marés vivas) e quadratura.",
            "mech": "Soma das ações de maré da Lua e do Sol durante alinhamento em Lua Nova ou Cheia.",
            "given": "Ilustração de alinhamento Sol–Terra–Lua gerando bojos oceânicos acentuados.",
            "asked": "Fases lunares associadas às marés de maior amplitude (sizígia).",
            "inv": "Planejamento de navegação costeira com tábua de marés.",
            "fig": ("oba-b1-13-mare-sizigia.svg", "Sol, Terra e Lua alinhados em sizígia mostrando bojos oceânicos alongados.", "Alinhamento Sol–Terra–Lua gerando maré viva (sizígia)."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "análise de marés de sizígia no litoral brasileiro",
            "title": "Marés de sizígia e o alinhamento Sol–Terra–Lua",
            "stmt": "Pescadores e oceanógrafos acompanham as chamadas **marés de sizígia** (ou marés vivas), ocasiões em que a diferença entre a preamar (maré alta) e a baixa-mar (maré baixa) atinge seus maiores valores do mês, como ilustrado na figura.\n\nEm quais fases da Lua ocorrem as marés de sizígia?",
            "opts": opt(
                "Apenas na fase de Quarto Crescente",
                "Apenas na fase de Quarto Minguante",
                "Nas quadraturas (Crescente e Minguante)",
                "Apenas quando ocorre um eclipse solar total",
                "Nas fases de Lua Nova e Lua Cheia",
            ),
            "ans": "E",
            "hint": "As forças de maré do Sol e da Lua se somam construtivamente quando os três astros ficam praticamente alinhados em uma mesma reta.",
            "sol": "Quando Sol, Terra e Lua estão alinhados — o que acontece tanto na **Lua Nova** quanto na **Lua Cheia** — os efeitos gravitacionais de maré do Sol e da Lua somam-se na mesma direção, gerando as marés de maior amplitude (sizígia).\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Nova_e_Cheia'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Nova_e_Cheia",
        },
        # 14 - Nível 3 | astronomia-aprofundamento | origem-astronomia-e-universo | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q02",
            "level": "Nível 3", "area": "astronomia", "diff": "facil", "topic": "astronomia-aprofundamento", "sub": "origem-astronomia-e-universo",
            "skill": "Interpretação física do modelo do Big Bang e evidência da radiação cósmica de fundo.",
            "mech": "Expansão do próprio espaço-tempo a partir de um estado denso e quente há ~13,8 bilhões de anos.",
            "given": "Síntese cosmológica sobre a origem e evolução do Universo.",
            "asked": "Afirmação cientificamente correta sobre a expansão cósmica e o Big Bang.",
            "inv": "Seminário estudantil sobre cosmologia observacional.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cosmologia observacional e modelo do Big Bang",
            "title": "O que o modelo do Big Bang realmente descreve",
            "stmt": "Em um seminário de astronomia, estudantes discutiram o modelo cosmológico do Big Bang, apoiado por observações como o afastamento das galáxias distantes e a radiação cósmica de fundo em micro-ondas.\n\nQual descrição representa corretamente esse modelo científico?",
            "opts": opt(
                "A expansão do próprio espaço a partir de um estado extremamente quente e denso há cerca de 13,8 bilhões de anos",
                "Uma explosão de fogo ocorrida no centro da Via Láctea há 4,5 bilhões de anos",
                "A colisão entre o Sol e uma estrela vizinha que gerou todas as galáxias",
                "Um processo já encerrado, pois o Universo hoje possui tamanho completamente fixo",
                "O nascimento exclusivo do Sistema Solar antes do surgimento de outras estrelas",
            ),
            "ans": "A",
            "hint": "O Big Bang não foi uma explosão em um ponto dentro de um espaço vazio pré-existente, mas a expansão do próprio tecido espacial.",
            "sol": "O modelo do Big Bang descreve a **expansão do espaço-tempo** a partir de um estado primordial extremamente denso e quente ocorrido há aproximadamente **$13{,}8$ bilhões de anos**, cuja assinatura térmica remanescente é a radiação cósmica de fundo.\n\nAlternativa correta: A.",
            "proof": "age_gyr = 13.8\nRESULT = f'big_bang:{age_gyr}Gyr'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "big_bang:13.8Gyr",
        },
        # 15 - Nível 3 | astronomia-aprofundamento | elementos-quimicos-fenomenos | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q03",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "elementos-quimicos-fenomenos",
            "skill": "Nucleossíntese estelar: fusão de hidrogênio em hélio no núcleo solar.",
            "mech": "Conversão termonuclear de núcleos de hidrogênio em hélio liberando energia radiante.",
            "given": "Fonte de energia que mantém o Sol brilhando por bilhões de anos.",
            "asked": "Processo nuclear predominante no núcleo solar atual.",
            "inv": "Estudo da composição química estelar em física astronômica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "fusão termonuclear no núcleo do Sol",
            "title": "A usina nuclear natural no núcleo do Sol",
            "stmt": "O Sol irradia energia continuamente há cerca de $4{,}6$ bilhões de anos, mantendo temperaturas na ordem de $15$ milhões de kelvin em seu núcleo central.\n\nQual reação física é a responsável principal pela geração dessa enorme quantidade de energia no núcleo solar?",
            "opts": opt(
                "Combustão química de carvão e oxigênio em altas pressões",
                "Fissão nuclear de átomos de urânio em ferro",
                "Fusão nuclear de núcleos de hidrogênio formando núcleos de hélio",
                "Atrito mecânico entre cometas que caem na fotosfera solar",
                "Evaporação de água líquida presente nas manchas solares",
            ),
            "ans": "C",
            "hint": "As estrelas da sequência principal fundem o elemento químico mais leve e abundante do Universo para formar o segundo elemento da tabela periódica.",
            "sol": "No núcleo solar, sob altíssima temperatura e pressão, ocorre a **fusão nuclear de núcleos de hidrogênio em hélio** (cadeia próton-próton), convertendo uma pequena fração de massa diretamente em energia segundo $E = mc^2$.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'fusao_H_em_He'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "fusao_H_em_He",
        },
        # 16 - Nível 3 | astronomia-aprofundamento | leis-de-kepler | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q04",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "leis-de-kepler",
            "skill": "Relação harmônica entre período translacional e raio médio de trajetória elíptica.",
            "mech": "Equivalência quadrático-cúbica entre anos terrestres e unidades astronômicas.",
            "given": "Semieixo maior igual a 4 UA em sistema estelar solar.",
            "asked": "Tempo necessário para completar uma volta orbital.",
            "inv": "Determinação de ano planetário em corpo transmarciano hipotético.",
            "fig": ("oba-b1-16-kepler-orbita.svg", "Órbita elíptica de planeta ao redor do Sol em um foco, marcando periélio e afélio.", "Órbita elíptica planetária regida pelas Leis de Kepler."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo do período orbital pela 3ª Lei de Kepler",
            "title": "Semieixo maior de cometa pela relação harmônica",
            "stmt": "Um cometa periódico percorre sua trajetória elíptica fechada em torno da estrela central completando uma revolução a cada $T = 27$ anos terrestres. Usando a relação harmônica de Kepler $T^2 = a^3$ (com $T$ em anos e o semieixo maior $a$ em unidades astronômicas), quanto mede o semieixo maior $a$ dessa órbita, em UA?",
            "opts": opt("$3$", "$4$", "$6$", "$8$", "$9$"),
            "ans": "E",
            "hint": "Substitua $T = 27$ em $a^3 = 27^2 = 729$ e extraia a raiz cúbica (ou escreva $27^2 = (3^3)^2 = (3^2)^3$).",
            "sol": "Como $T = 27 = 3^3$, temos:\n\n$$a^3 = T^2 = (3^3)^2 = 3^6 = (3^2)^3 = 9^3 \\implies a = 9\\text{ UA}$$\n\nAlternativa correta: E.",
            "proof": "a = round((27**2) ** (1/3))\nassert a**3 == 27**2\nRESULT = str(a)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({3, 4, 6, 8, a}) == 5\n",
            "exp": "9",
        },
        # 17 - Nível 3 | astronomia-aprofundamento | gravitacao-forca-peso | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q05",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "gravitacao-forca-peso",
            "skill": "Distinção entre massa (invariante) e peso (dependente da gravidade local) em Marte.",
            "mech": "Cálculo de P = m * g com g_Marte = 3,7 m/s^2 e massa constante de 60 kg.",
            "given": "Massa de um robô explorador (60 kg) e gravidade marciana aproximada (3,7 m/s^2).",
            "asked": "Massa e peso do robô na superfície de Marte.",
            "inv": "Especificação de peso de rover científico na superfície de Marte.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "diferença entre massa e peso de rover em Marte",
            "title": "Massa e peso de um rover na superfície de Marte",
            "stmt": "Um pequeno robô explorador tem massa de $60\\text{ kg}$ na Terra (onde $g \\approx 10\\text{ m/s}^2$). Ao pousar na superfície de Marte, onde a aceleração da gravidade vale aproximadamente $g_{\\text{Marte}} = 3{,}7\\text{ m/s}^2$, quais serão, respectivamente, a **massa** e o **peso** desse robô em Marte?",
            "opts": opt(
                "$60\\text{ kg}$ e $222\\text{ N}$",
                "$22{,}2\\text{ kg}$ e $222\\text{ N}$",
                "$60\\text{ kg}$ e $600\\text{ N}$",
                "$22{,}2\\text{ kg}$ e $600\\text{ N}$",
                "$60\\text{ kg}$ e $370\\text{ N}$",
            ),
            "ans": "A",
            "hint": "A massa de um corpo não muda ao trocar de planeta; já o peso é calculado por $P = m \\cdot g_{\\text{Marte}}$.",
            "sol": "A massa é uma propriedade intrínseca do corpo e continua sendo **$60\\text{ kg}$** em Marte.\n\nO peso na superfície marciana é:\n\n$$P_{\\text{Marte}} = m \\cdot g_{\\text{Marte}} = 60 \\cdot 3{,}7 = 222\\text{ N}$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\nm = 60\np = int(m * Fraction(37, 10))\nRESULT = f'{m}kg:{p}N'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '22.2kg:222N', '60kg:600N', '22.2kg:600N', '60kg:370N'}) == 5\n",
            "exp": "60kg:222N",
        },
        # 18 - Nível 3 | astronomia-aprofundamento | brilho-fluxo-magnitude-luminosidade | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q06",
            "level": "Nível 3", "area": "astronomia", "diff": "dificil", "topic": "astronomia-aprofundamento", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Lei do inverso do quadrado da distância para fluxo luminoso estelar.",
            "mech": "F = L / (4 pi d^2): triplicar a distância reduz o fluxo aparente a 1/9.",
            "given": "Duas estrelas de mesma luminosidade intrínseca, uma 3 vezes mais distante que a outra.",
            "asked": "Razão entre os fluxos aparentes recebidos na Terra.",
            "inv": "Fotometria comparativa de estrelas gêmeas em observatório escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação de fluxo aparente de estrelas idênticas",
            "title": "Brilho aparente e a lei do inverso do quadrado",
            "stmt": "Duas estrelas, $\\alpha$ e $\\beta$, possuem exatamente a mesma luminosidade intrínseca (emitem a mesma potência luminosa total). Contudo, a estrela $\\beta$ encontra-se a uma distância da Terra $3$ vezes maior que a distância da estrela $\\alpha$.\n\nDesprezando absorção interestelar, quantas vezes o fluxo luminoso aparente recebido da estrela $\\alpha$ é maior que o recebido da estrela $\\beta$?",
            "opts": opt("$3$ vezes", "$6$ vezes", "$9$ vezes", "$12$ vezes", "$27$ vezes"),
            "ans": "C",
            "hint": "O fluxo luminoso aparente varia inversamente com o quadrado da distância: $F \\propto \\frac{1}{d^2}$.",
            "sol": "Pela lei do inverso do quadrado da distância, $F = \\frac{L}{4\\pi d^2}$. Como $L_\\alpha = L_\\beta$ e $d_\\beta = 3 d_\\alpha$:\n\n$$\\frac{F_\\alpha}{F_\\beta} = \\left(\\frac{d_\\beta}{d_\\alpha}\\right)^2 = 3^2 = 9$$\n\nLogo, a estrela $\\alpha$ apresenta brilho aparente $9$ vezes maior.\n\nAlternativa correta: C.",
            "proof": "ratio = 3 ** 2\nRESULT = str(ratio)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({3, 6, ratio, 12, 27}) == 5\n",
            "exp": "9",
        },
        # 19 - Nível 3 | astronomia-aprofundamento | unidades-de-distancia | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q07",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "unidades-de-distancia",
            "skill": "Cálculo de tempo de propagação da luz em Unidades Astronômicas.",
            "mech": "Uso de c = 300.000 km/s para distância de 1,5 x 10^8 km (1 UA) e múltiplos.",
            "given": "Distância de Júpiter ao Sol ~5,2 UA e tempo-luz de 1 UA igual a 500 segundos.",
            "asked": "Tempo aproximado que a luz solar leva para atingir Júpiter em minutos.",
            "inv": "Atraso de comunicação por rádio com sonda em órbita de Júpiter.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo do tempo-luz entre o Sol e Júpiter",
            "title": "Quanto tempo a luz do Sol leva até Júpiter",
            "stmt": "A luz emitida pelo Sol percorre $1\\text{ UA}$ ($1{,}5 \\times 10^8\\text{ km}$) em aproximadamente $500\\text{ segundos}$ (cerca de $8{,}33\\text{ minutos}$). Sabendo que a separação média entre Júpiter e o Sol equivale a $5{,}2\\text{ UA}$, quantos segundos a radiação solar gasta nesse trajeto até o gigante gasoso?",
            "opts": opt("$1\\,560\\text{ s}$", "$2\\,600\\text{ s}$", "$2\\,800\\text{ s}$", "$3\\,200\\text{ s}$", "$5\\,200\\text{ s}$"),
            "ans": "B",
            "hint": "Como a velocidade da luz no vácuo é constante, multiplique $5{,}2$ por $500\\text{ s}$.",
            "sol": "Sendo a velocidade da luz constante no vácuo, o tempo é diretamente proporcional à distância:\n\n$$t = 5{,}2 \\cdot 500\\text{ s} = 2\\,600\\text{ s}$$\n\n(Isso corresponde a cerca de $43\\text{ minutos}$ e $20\\text{ segundos}$.)\n\nAlternativa correta: B.",
            "proof": "from fractions import Fraction\nt = int(Fraction(52, 10) * 500)\nRESULT = str(t)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({1560, t, 2800, 3200, 5200}) == 5\n",
            "exp": "2600",
        },
        # 20 - Nível 3 | astronautica-aprofundamento | conquista-espaco-exploracao-marte | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q08",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "conquista-espaco-exploracao-marte",
            "skill": "Conhecimento histórico e técnico da exploração robótica de Marte.",
            "mech": "Desafios da atmosfera rarefeita de CO2 e atraso de comunicação no pouso autônomo em Marte.",
            "given": "Descrição da entrada atmosférica e pouso de rovers como Perseverance.",
            "asked": "Motivo técnico pelo qual o pouso em Marte precisa ser totalmente autônomo.",
            "inv": "Estudo de telemetria e atraso de sinais na exploração marciana.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "pouso autônomo de sondas e rovers em Marte",
            "title": "Por que rovers pousam em Marte de forma autônoma",
            "stmt": "Durante os chamados \"sete minutos de terror\" da descida de um rover até a superfície de Marte, os engenheiros na Terra não podem controlar a nave em tempo real com um joystick, dependendo inteiramente do computador de bordo.\n\nQual razão física torna impossível o controle manual em tempo real a partir da Terra?",
            "opts": opt(
                "Ondas de rádio não conseguem viajar no vácuo interplanetário",
                "Marte não possui gravidade suficiente para manter o rover no solo",
                "A atmosfera marciana bloqueia completamente qualquer sinal de rádio",
                "A grande distância faz o sinal de rádio levar vários minutos para viajar entre Marte e a Terra",
                "O campo magnético de Marte desliga os computadores da Terra",
            ),
            "ans": "D",
            "hint": "Mesmo viajando à velocidade da luz ($300\\,000\\text{ km/s}$), um comando de rádio demora de $4$ a $22$ minutos para cruzar a distância Terra–Marte.",
            "sol": "Como a distância entre a Terra e Marte varia de dezenas a centenas de milhões de quilômetros, o sinal de rádio (que viaja à velocidade da luz) leva vários minutos apenas na ida — tempo longo demais para reagir em tempo real a uma descida que dura cerca de $7$ minutos.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'atraso_sinal_luz'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "atraso_sinal_luz",
        },
        # 21 - Nível 3 | astronautica-aprofundamento | programa-espacial-brasileiro | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q09",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "programa-espacial-brasileiro",
            "skill": "Vantagem física e geográfica do Centro de Lançamento de Alcântara (MA).",
            "mech": "Proximidade da Linha do Equador (~2,3° S) aproveita a maior velocidade linear de rotação terrestre.",
            "given": "Localização equatorial do Centro de Lançamento de Alcântara no Maranhão.",
            "asked": "Principal vantagem física para lançamentos orbitais voltados para leste.",
            "inv": "Estudo de bases de lançamento do Programa Espacial Brasileiro.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "vantagem equatorial do Centro de Lançamento de Alcântara",
            "title": "A vantagem equatorial de Alcântara nos lançamentos",
            "stmt": "O Centro de Lançamento de Alcântara (CLA), no Maranhão, está situado a apenas $2^\\circ 18'$ ao sul da Linha do Equador, sendo uma das bases espaciais mais bem localizadas do planeta.\n\nQual é a principal vantagem física de lançar um foguete para o leste a partir de uma latitude muito próxima ao Equador?",
            "opts": opt(
                "A gravidade no Equador é nula, dispensando motores de decolagem",
                "Não existe atmosfera acima do Equador",
                "Os foguetes lançados no Equador não sofrem resistência do ar",
                "Aproveita-se a maior velocidade tangencial de rotação da Terra, economizando propelente para atingir a órbita",
                "A distância até a Lua é metade da observada nos polos",
            ),
            "ans": "D",
            "hint": "Na superfície terrestre, pontos sobre o Equador movem-se para leste a cerca de $1\\,670\\text{ km/h}$ graças à rotação da Terra.",
            "sol": "No Equador, a velocidade linear da superfície devido à rotação terrestre é máxima (cerca de $465\\text{ m/s}$ para leste). Lançar o foguete nessa direção soma esse impulso inicial gratuito, reduzindo o consumo de propelente ou permitindo levar carga útil maior.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'velocidade_rotacao_equador'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "velocidade_rotacao_equador",
        },
        # 22 - Nível 3 | astronautica-aprofundamento | efeito-estufa-camada-ozonio | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q10",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "efeito-estufa-camada-ozonio",
            "skill": "Diferenciação científica entre camada de ozônio (UV) e efeito estufa (infravermelho).",
            "mech": "Ozônio estratosférico absorve radiação ultravioleta; gases de efeito estufa retêm radiação infravermelha.",
            "given": "Monitoramento atmosférico realizado por satélites de observação da Terra.",
            "asked": "Associação correta entre cada fenômeno atmosférico e o tipo de radiação envolvido.",
            "inv": "Análise de dados de satélites ambientais sobre a atmosfera terrestre.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "monitoramento por satélite da camada de ozônio e efeito estufa",
            "title": "Camada de ozônio e efeito estufa vistos por satélites",
            "stmt": "Satélites ambientais monitoram continuamente tanto a camada de ozônio na estratosfera quanto a concentração de gases de efeito estufa (como $\\text{CO}_2$ e $\\text{CH}_4$) na troposfera.\n\nQual alternativa associa corretamente o papel físico de cada um desses dois mecanismos atmosféricos?",
            "opts": opt(
                "A camada de ozônio gera o aquecimento global retendo ondas de rádio, e o efeito estufa bloqueia raios X",
                "A camada de ozônio absorve grande parte da radiação ultravioleta solar, enquanto os gases de efeito estufa retêm radiação infravermelha emitida pela superfície terrestre",
                "Ambos são exatamente o mesmo fenômeno e ocorrem apenas sobre os polos geográficos",
                "A camada de ozônio impede a entrada de luz visível, enquanto o efeito estufa elimina o oxigênio do ar",
                "O efeito estufa é sempre prejudicial e, sem ele, a temperatura média da Terra seria de 40 °C",
            ),
            "ans": "B",
            "hint": "Lembre-se de que o ozônio ($\\text{O}_3$) protege a pele contra radiação UV, enquanto o efeito estufa natural mantém a Terra aquecida retendo calor (infravermelho).",
            "sol": "A **camada de ozônio** ($\\text{O}_3$) absorve a maior parte da radiação **ultravioleta (UV)** nociva vinda do Sol. Já os **gases de efeito estufa** absorvem e reemitem parte da radiação **infravermelha** (calor) emitida pela superfície terrestre, mantendo a temperatura média do planeta habitável.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'ozonio_UV:estufa_IV'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "ozonio_UV:estufa_IV",
        },
        # 23 - Nível 3 | astronautica-aprofundamento | corpo-humano-no-espaco | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 3:Q11",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "corpo-humano-no-espaco",
            "skill": "Efeitos fisiológicos da microgravidade em missões prolongadas na ISS.",
            "mech": "Perda de massa óssea e atrofia muscular pela ausência de carga mecânica contínua.",
            "given": "Rotina diária de 2 horas de exercícios físicos obrigatórios a bordo da Estação Espacial Internacional.",
            "asked": "Razão fisiológica principal dessa rotina de exercícios em microgravidade.",
            "inv": "Rotina de saúde de astronautas em missão de longa duração na ISS.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "adaptação fisiológica de astronautas na Estação Espacial",
            "title": "Por que astronautas precisam se exercitar diariamente na ISS",
            "stmt": "A bordo da Estação Espacial Internacional (ISS), astronautas em ambiente de microgravidade dedicam cerca de $2\\text{ horas}$ por dia a exercícios em esteiras com cintos elásticos e aparelhos de resistência.\n\nQual é o principal objetivo médico dessa rotina diária em órbita?",
            "opts": opt(
                "Combater a perda de densidade óssea e a atrofia muscular causadas pela falta de esforço contra o próprio peso",
                "Aumentar a altitude da estação espacial gerando empuxo mecânico",
                "Impedir que o coração pare completamente de bater no vácuo",
                "Produzir oxigênio respirável pelo movimento das pernas",
                "Evitar que os ossos cresçam vários metros durante a viagem",
            ),
            "ans": "A",
            "hint": "Sem precisar sustentar o peso do corpo contra o chão, músculos e ossos recebem muito menos estímulo mecânico e enfraquecem rapidamente.",
            "sol": "Em microgravidade (queda livre contínua em órbita), o sistema musculoesquelético não precisa sustentar o peso corporal, levando à **atrofia muscular** e à **perda de massa óssea** (osteopenia espacial). Os exercícios resistidos diários mitigam esses efeitos.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'massa_ossea_muscular'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "massa_ossea_muscular",
        },
        # 24 - Nível 4 | astronomia-ensino-medio | coordenadas-solsticios-equinocios-mares | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q01",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Altura meridiana do Sol ao meio-dia solar no equinócio a partir da latitude.",
            "mech": "Fórmula h = 90° - |phi| quando a declinação solar delta = 0°.",
            "given": "Cidade localizada na latitude 23° S no dia do equinócio de outono.",
            "asked": "Altura angular máxima do Sol acima do horizonte norte ao meio-dia solar.",
            "inv": "Medição de altura meridiana do Sol com quadrante astronômico.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "altura meridiana do Sol em equinócio por latitude",
            "title": "Altura meridiana do Sol no equinócio em latitude 23° S",
            "stmt": "No dia do equinócio (quando a declinação solar é $\\delta = 0^\\circ$, ou seja, o Sol cruza o equador celeste), um observatório localizado na latitude $\\varphi = 23^\\circ\\text{ S}$ mede a altura angular máxima do Sol acima do horizonte ao meio-dia solar verdadeiro.\n\nQual é essa altura angular máxima $h$, em graus?",
            "opts": opt("$23^\\circ$", "$45^\\circ$", "$53^\\circ$", "$60^\\circ$", "$67^\\circ$"),
            "ans": "E",
            "hint": "A distância zenital ao meio-dia no equinócio é igual ao módulo da latitude ($z = |\\varphi|$), e a altura é $h = 90^\\circ - z$.",
            "sol": "No equinócio, $\\delta = 0^\\circ$. A distância zenital meridiana vale $z = |\\varphi - \\delta| = |{-23^\\circ} - 0^\\circ| = 23^\\circ$.\n\nComo a altura acima do horizonte é o complemento da distância zenital:\n\n$$h = 90^\\circ - 23^\\circ = 67^\\circ$$\n\nAlternativa correta: E.",
            "proof": "h = 90 - 23\nRESULT = str(h)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({23, 45, 53, 60, h}) == 5\n",
            "exp": "67",
        },
        # 25 - Nível 4 | astronomia-ensino-medio | gravitacao-forca-peso | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q03",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "gravitacao-forca-peso",
            "skill": "Escalonamento da aceleração gravitacional superficial g = GM/R^2 em exoplaneta.",
            "mech": "Razão g_p / g_T = (M_p/M_T) / (R_p/R_T)^2 para super-Terra.",
            "given": "Exoplaneta com massa 8 vezes a da Terra e raio 2 vezes o raio terrestre.",
            "asked": "Aceleração da gravidade na superfície do exoplaneta em relação a g_T = 10 m/s^2.",
            "inv": "Caracterização gravitacional de exoplaneta do tipo super-Terra.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "gravidade superficial em exoplaneta super-Terra",
            "title": "Gravidade superficial em uma super-Terra",
            "stmt": "Astrônomos descobriram um exoplaneta rochoso (super-Terra) cuja massa equivale a $8$ massas terrestres ($M_p = 8M_T$) e cujo raio equivale ao dobro do raio terrestre ($R_p = 2R_T$). Adotando a aceleração da gravidade na superfície da Terra como $g_T = 10\\text{ m/s}^2$, qual é a aceleração da gravidade na superfície desse exoplaneta?",
            "opts": opt("$5\\text{ m/s}^2$", "$10\\text{ m/s}^2$", "$20\\text{ m/s}^2$", "$40\\text{ m/s}^2$", "$80\\text{ m/s}^2$"),
            "ans": "C",
            "hint": "Use $g = \\frac{GM}{R^2}$ para montar a razão $\\frac{g_p}{g_T} = \\frac{M_p / M_T}{(R_p / R_T)^2}$.",
            "sol": "Da Lei da Gravitação Universal, $g = \\frac{GM}{R^2}$. Comparando o exoplaneta com a Terra:\n\n$$\\frac{g_p}{g_T} = \\frac{M_p / M_T}{(R_p / R_T)^2} = \\frac{8}{2^2} = \\frac{8}{4} = 2$$\n\nPortanto, $g_p = 2 \\cdot 10 = 20\\text{ m/s}^2$.\n\nAlternativa correta: C.",
            "proof": "gp = 10 * 8 // (2**2)\nRESULT = str(gp)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({5, 10, gp, 40, 80}) == 5\n",
            "exp": "20",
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
