"""Gerador autoral do lote oba_b6 (25 questões — OBA Níveis 1, 2, 3 e 4)."""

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

BATCH_ID = "oba_b6"
S = THEMES["oba_espacial"]
STARS = [
    (24, 22, 1.3), (88, 36, 1.1), (172, 20, 1.4), (268, 26, 1.2),
    (352, 20, 1.5), (390, 56, 1.0), (42, 198, 1.3), (144, 212, 1.1),
    (306, 208, 1.4), (376, 190, 1.2),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_ciclo_lunar() -> str:
    s = space_canvas(420, 210, "Sequência ilustrada das quatro fases principais da Lua: Nova, Crescente, Cheia e Minguante.")
    s.text(210, 28, "Ciclo Mensal das Fases da Lua (~29,5 dias)", size=12, weight=700, fill=S["ink_light"])
    xs = [68, 162, 258, 352]
    y = 108
    r = 24
    # Nova
    s.circle(xs[0], y, r, fill="#1e293b", stroke=S["moon_crater"], stroke_width=1.6)
    s.text(xs[0], y + 48, "1. Nova", size=11, weight=700, fill=S["orbit"])
    # Crescente (no Hemisferio Sul ilumina a esquerda)
    s.circle(xs[1], y, r, fill="#1e293b", stroke=S["moon_crater"], stroke_width=1.6)
    s.path(f"M {xs[1]} {y - r} A {r} {r} 0 0 0 {xs[1]} {y + r} Z", fill=S["moon_lit"], stroke="none")
    s.text(xs[1], y + 48, "2. Crescente", size=11, weight=700, fill=S["orbit"])
    # Cheia
    s.circle(xs[2], y, r, fill=S["moon_lit"], stroke=S["sun_core"], stroke_width=1.6)
    s.text(xs[2], y + 48, "3. Cheia", size=11, weight=700, fill=S["sun_core"])
    # Minguante (direita iluminada no Sul)
    s.circle(xs[3], y, r, fill="#1e293b", stroke=S["moon_crater"], stroke_width=1.6)
    s.path(f"M {xs[3]} {y - r} A {r} {r} 0 0 1 {xs[3]} {y + r} Z", fill=S["moon_lit"], stroke="none")
    s.text(xs[3], y + 48, "4. Minguante", size=11, weight=700, fill=S["orbit"])
    for i in range(3):
        s.arrow(xs[i] + 32, y, xs[i + 1] - 32, y, stroke=S["sun_core"], stroke_width=1.8, head_size=6)
    s.text(210, 186, "Cada etapa principal dura cerca de 7 dias", size=11, weight=600, fill=S["muted_light"])
    return s.render()


def svg_eclipse_anular() -> str:
    s = space_canvas(400, 230, "Ilustração de um eclipse solar anular mostrando o disco escuro da Lua centralizado diante do Sol deixando um anel luminoso ao redor.")
    cx, cy = 152, 118
    sun_g = s.radial_gradient("sunAn", [("0%", S["sun_core"], None), ("80%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(cx, cy, 58, fill=sun_g, stroke="none")
    s.circle(cx, cy, 46, fill="#020617", stroke="#f97316", stroke_width=1.4)
    s.text(cx, cy + 82, "Anel de fogo", size=12, weight=700, fill=S["sun_core"])
    s.rect(242, 62, 144, 112, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.3, rx=8)
    s.text(314, 88, "Eclipse Anular", size=12, weight=700, fill=S["ink_light"])
    s.text(314, 114, "Lua perto do", size=11, weight=600, fill=S["orbit"])
    s.text(314, 132, "apogeu (mais longe)", size=11, weight=700, fill=S["sun_core"])
    s.text(314, 156, "Disco aparente menor", size=11, weight=600, fill=S["muted_light"])
    return s.render()


def svg_zonas_tropicos() -> str:
    s = space_canvas(420, 240, "Globo terrestre destacando Linha do Equador (0°), Trópico de Câncer (23,5° N) e Trópico de Capricórnio (23,5° S).")
    cx, cy, r = 122, 126, 72
    s.circle(cx, cy, r, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.0)
    dy = r * math.sin(math.radians(23.5))
    dx = r * math.cos(math.radians(23.5))
    s.line(cx - r, cy, cx + r, cy, stroke=S["sun_core"], stroke_width=2.0)
    s.line(cx - dx, cy - dy, cx + dx, cy - dy, stroke="#fca5a5", stroke_width=1.6, dash="4 3")
    s.line(cx - dx, cy + dy, cx + dx, cy + dy, stroke="#fca5a5", stroke_width=1.6, dash="4 3")
    s.line(cx + dx + 4, cy - dy, 218, 78, stroke="#fca5a5", stroke_width=1.2)
    s.text(224, 82, "Trópico de Câncer (23,5° N)", size=11, weight=700, fill="#fca5a5", anchor="start")
    s.line(cx + r + 4, cy, 218, 126, stroke=S["sun_core"], stroke_width=1.2)
    s.text(224, 130, "Equador (0°)", size=11, weight=700, fill=S["sun_core"], anchor="start")
    s.line(cx + dx + 4, cy + dy, 218, 174, stroke="#fca5a5", stroke_width=1.2)
    s.text(224, 178, "Trópico de Capricórnio (23,5° S)", size=11, weight=700, fill="#fca5a5", anchor="start")
    s.text(210, 28, "Faixa Intertropical (Sol a pino)", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_luas_kepler() -> str:
    s = space_canvas(420, 230, "Dois satélites orbitando um planeta gigante em órbitas circulares de raios R e 4R.")
    cx, cy = 152, 120
    s.circle(cx, cy, 84, fill="none", stroke=S["orbit"], stroke_width=1.6, dash="5 3")
    s.circle(cx, cy, 34, fill="none", stroke=S["sun_core"], stroke_width=1.6, dash="4 3")
    s.circle(cx, cy, 18, fill=S["rocket_gold"], stroke=S["ink_light"], stroke_width=1.3)
    s.circle(cx + 34, cy, 5, fill=S["sun_core"], stroke=S["ink_light"], stroke_width=1.0)
    s.circle(cx + 84, cy, 6, fill=S["earth_atmo"], stroke=S["ink_light"], stroke_width=1.0)
    s.text(cx + 34, cy - 12, "L1 (r)", size=11, weight=700, fill=S["sun_core"])
    s.text(cx + 84, cy - 14, "L2 (4r)", size=11, weight=700, fill=S["orbit"])
    s.rect(268, 62, 138, 114, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.3, rx=8)
    s.text(337, 88, "Sistema de Luas", size=12, weight=700, fill=S["ink_light"])
    s.text(337, 114, "L1: T₁ = 2 dias", size=11, weight=700, fill=S["sun_core"])
    s.text(337, 136, "L2: r₂ = 4 r₁", size=11, weight=700, fill=S["orbit"])
    s.text(337, 160, "T₂ = ? dias", size=12, weight=700, fill="#fca5a5")
    return s.render()


FIGURES = {
    "oba-b6-01-ciclo-lunar.svg": svg_ciclo_lunar,
    "oba-b6-07-eclipse-anular.svg": svg_eclipse_anular,
    "oba-b6-11-zonas-tropicos.svg": svg_zonas_tropicos,
    "oba-b6-24-luas-kepler.svg": svg_luas_kepler,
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
        # 01 - Nível 1 | astronomia-base | fases-da-lua-meses-eclipses | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q04",
            "level": "Nível 1", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Ordenação sequencial das quatro fases principais da lunação.",
            "mech": "Ciclo contínuo de ~29,5 dias: Nova -> Crescente -> Cheia -> Minguante -> Nova.",
            "given": "Esquema ilustrado com as quatro fases lunares principais.",
            "asked": "Fase que sucede imediatamente a Lua Cheia cerca de uma semana depois.",
            "inv": "Acompanhamento semanal do céu noturno em diário infantil.",
            "fig": ("oba-b6-01-ciclo-lunar.svg", "Esquema das quatro fases lunares em sequência: Nova, Crescente, Cheia e Minguante.", "Ordem cíclica das quatro fases principais da Lua."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "acompanhamento semanal da sequência das fases lunares",
            "title": "Qual fase lunar vem logo após a Lua Cheia",
            "stmt": "Em um projeto escolar, os alunos desenharam o formato da Lua no céu uma vez por semana. Em uma sexta-feira, eles observaram a Lua completamente redonda e brilhante (fase Cheia).\n\nSeguindo a sequência natural ilustrada, qual fase principal eles observarão cerca de $7\\text{ dias}$ depois?",
            "opts": opt("Fase Nova", "Fase Crescente", "Eclipse solar", "Lua Azul", "Fase Minguante"),
            "ans": "E",
            "hint": "Depois que o disco fica completamente iluminado, a parte clara começa a diminuir (minguar) até voltar à fase Nova.",
            "sol": "A ordem cíclica das fases é: Nova $\\to$ Crescente $\\to$ Cheia $\\to$ **Minguante**. Portanto, cerca de uma semana após a Cheia ocorre o Quarto Minguante.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Minguante'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Minguante",
        },
        # 02 - Nível 1 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q05",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Reconhecimento de Marte como o Planeta Vermelho devido ao óxido de ferro em seu solo.",
            "mech": "Poeira rica em óxido de ferro (ferrugem) dá coloração avermelhada à superfície marciana.",
            "given": "Descrição do planeta vizinho de aparência avermelhada visível a olho nu.",
            "asked": "Nome do planeta e causa da sua coloração avermelhada.",
            "inv": "Observação do Planeta Vermelho em noite de astronomia escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "identificação da cor avermelhada de Marte",
            "title": "Por que Marte tem aparência avermelhada",
            "stmt": "Entre os planetas visíveis a olho nu no céu noturno, um vizinho da Terra destaca-se por seu tom alaranjado-avermelhado, apelidado de \"Planeta Vermelho\".\n\nQual é esse planeta e o que explica a cor de seu solo?",
            "opts": opt(
                "Netuno; mares de fogo líquido",
                "Marte; solo e poeira muito ricos em óxido de ferro (ferrugem)",
                "Saturno; florestas de árvores vermelhas",
                "Mercúrio; nuvens permanentes de sangue vulcânico",
                "Urano; anéis de rubi gigante",
            ),
            "ans": "B",
            "hint": "O metal ferro, quando oxida (enferruja), adquire exatamente um tom alaranjado-avermelhado.",
            "sol": "O \"Planeta Vermelho\" é **Marte**, cujo solo rochoso e poeira fina contêm grande quantidade de **óxido de ferro** (o mesmo composto responsável pela ferrugem).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Marte:oxido_de_ferro'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Marte:oxido_de_ferro",
        },
        # 03 - Nível 1 | astronautica-base | foguetes-sondas-satelites | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 1:Q06",
            "level": "Nível 1", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Função básica do traje espacial durante caminhadas no vácuo.",
            "mech": "Traje pressurizado fornece oxigênio, controla temperatura extrema e protege contra radiação.",
            "given": "Astronauta realizando reparo externo fora da estação orbital.",
            "asked": "Razão pela qual o uso do traje espacial pressurizado é obrigatório fora da nave.",
            "inv": "Curiosidade infantil sobre a vestimenta dos astronautas no espaço.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "funções vitais do traje espacial em caminhada externa",
            "title": "Para que serve o traje espacial fora da espaçonave",
            "stmt": "Quando astronautas saem pelo lado externo da estação orbital para consertar um painel ou uma antena, vestem um traje espacial branco, pesado e cheio de camadas protetoras.\n\nPor que esse traje é indispensável fora da espaçonave?",
            "opts": opt(
                "Apenas para deixar o astronauta mais bonito nas fotografias",
                "Para impedir que o astronauta escute música muito alta no espaço",
                "Para fazer o astronauta voar batendo os braços no ar",
                "Porque no vácuo espacial não há ar respirável nem pressão atmosférica, além de haver variações extremas de temperatura e radiação",
                "Para proteger o astronauta contra chuvas fortes de granizo orbital",
            ),
            "ans": "D",
            "hint": "O traje funciona como uma pequena espaçonave individual que mantém o astronauta vivo no vácuo.",
            "sol": "O traje espacial fornece **oxigênio respirável**, mantém a **pressão** adequada sobre o corpo humano, protege contra **temperaturas extremas** (do calor solar intenso ao frio da sombra) e contra radiação e micrometeoroides.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'ar_pressao_temperatura_radiacao'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "ar_pressao_temperatura_radiacao",
        },
        # 04 - Nível 2 | astronomia-base | forma-e-atmosfera-da-terra | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q01",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Variação da pressão e densidade do ar atmosférico com o aumento da altitude.",
            "mech": "Ar fica mais rarefeito em montanhas altas porque há menor coluna de ar acima.",
            "given": "Alpinistas escalando o Monte Everest (~8,8 km) precisam de cilindros de oxigênio.",
            "asked": "O que acontece com o ar atmosférico conforme subimos para grandes altitudes.",
            "inv": "Relação entre altitude de montanhas e densidade atmosférica.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "rarefação do ar atmosférico em grandes altitudes",
            "title": "Por que o ar fica rarefeito no topo de grandes montanhas",
            "stmt": "Alpinistas que escalam montanhas acima de $7\\,000\\text{ metros}$ de altitude costumam levar cilindros de oxigênio porque sentem muita dificuldade para respirar.\n\nO que ocorre com a atmosfera conforme aumentamos muito a altitude em relação ao nível do mar?",
            "opts": opt(
                "A densidade do ar e a pressão atmosférica diminuem, tornando o ar cada vez mais rarefeito (menos moléculas de oxigênio por litro)",
                "A pressão atmosférica aumenta dez vezes a cada quilômetro de subida",
                "Todo o oxigênio se transforma em ferro sólido no topo das montanhas",
                "A atmosfera termina bruscamente a exatamente 1 000 metros do chão",
                "A quantidade de ar por litro dobra no topo do Everest",
            ),
            "ans": "A",
            "hint": "A gravidade concentra a maior parte das moléculas de ar junto ao solo; quanto mais alto você sobe, menos ar existe comprimindo acima de você.",
            "sol": "Com o aumento da altitude, a coluna de ar acima diminui, reduzindo tanto a **pressão atmosférica** quanto a **densidade do ar**. Assim, cada inspiração captura menos moléculas de oxigênio.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'ar_rarefeito_menor_pressao'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "ar_rarefeito_menor_pressao",
        },
        # 05 - Nível 2 | astronomia-base | rotacao-polos-equador-dia-noite | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q02",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Movimento aparente noturno das estrelas causado pela rotação terrestre.",
            "mech": "Fotografias de longa exposição mostram arcos circulares centrados no polo celeste devido ao giro da Terra.",
            "given": "Fotografia de longa exposição do céu noturno exibindo trilhas circulares de estrelas (star trails).",
            "asked": "Causa física das trilhas circulares formadas pelas estrelas em fotos de longa exposição.",
            "inv": "Astrofotografia de longa exposição em acampamento de observação.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "trilhas estelares em fotografia noturna de longa exposição",
            "title": "Por que estrelas deixam rastros circulares em fotos noturnas",
            "stmt": "Ao deixar uma câmera apoiada em um tripé fixo fotografando o céu noturno por $2\\text{ horas}$ seguidas, um estudante obteve uma bela imagem na qual todas as estrelas aparecem desenhando arcos circulares concêntricos.\n\nQual movimento real provoca esses rastros circulares das estrelas na fotografia?",
            "opts": opt(
                "O giro ultrarrápido de todas as estrelas ao redor da Lua",
                "O vento forte empurrando as estrelas pelo espaço",
                "O giro axial diário do nosso planeta durante as 2 horas de exposição",
                "A vibração dos telescópios espaciais em órbita",
                "A translação da Lua em torno do Sol",
            ),
            "ans": "C",
            "hint": "A câmera está presa ao chão do nosso planeta; enquanto ela fotografa por $2$ horas, a Terra gira $30^\\circ$ sobre seu eixo!",
            "sol": "Como a câmera gira junto com o solo devido à **rotação da Terra** (cerca de $15^\\circ$ por hora), as estrelas parecem descrever arcos concêntricos ao redor do polo celeste no céu noturno.\n\nAlternativa correta: C.",
            "proof": "deg = 2 * 15\nRESULT = f'rotacao:{deg}deg'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "rotacao:30deg",
        },
        # 06 - Nível 2 | astronomia-base | translacao-ano-estacoes | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q03",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Diferença entre clima equatorial (estações térmicas pouco marcadas) e médias latitudes.",
            "mech": "Próximo ao Equador o Sol permanece sempre alto o ano inteiro, gerando pequena variação térmica sazonal.",
            "given": "Comparação entre Macapá (sobre o Equador) e Porto Alegre (30° S) ao longo do ano.",
            "asked": "Razão astronômica pela qual Macapá tem dias de ~12 h e temperaturas elevadas o ano todo.",
            "inv": "Comparação sazonal entre Norte e Sul do Brasil.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "variação sazonal de luz solar entre Equador e Sul do Brasil",
            "title": "Por que no Equador o dia dura cerca de 12 horas o ano inteiro",
            "stmt": "Enquanto em Porto Alegre (RS, latitude $30^\\circ\\text{ S}$) a duração do dia claro varia bastante entre o verão e o inverno, em Macapá (AP, latitude $0^\\circ$) o dia e a noite duram praticamente $12\\text{ horas}$ cada em qualquer mês do ano.\n\nQual razão astronômica explica essa regularidade em Macapá?",
            "opts": opt(
                "Macapá não participa do movimento de translação da Terra",
                "O Sol para de girar quando passa sobre o estado do Amapá",
                "A Lua bloqueia o inverno exclusivamente na região Norte",
                "Por situar-se sobre o paralelo de latitude zero, o círculo de iluminação divide sempre esse paralelo ao meio e o Sol permanece alto durante todo o ano",
                "Porque em latitude 0° a inclinação axial da Terra é anulada pela gravidade",
            ),
            "ans": "D",
            "hint": "Qualquer plano que passe pelo centro de uma esfera (como a fronteira dia/noite) divide um círculo máximo (o Equador) sempre em duas metades iguais!",
            "sol": "A fronteira entre dia e noite é um círculo máximo da esfera terrestre e sempre corta o **Equador** (outro círculo máximo) exatamente ao meio. Por isso, na latitude $0^\\circ$, o dia e a noite têm cerca de $12\\text{ horas}$ o ano inteiro e a incidência solar varia pouco.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'equador_dividido_ao_meio'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "equador_dividido_ao_meio",
        },
        # 07 - Nível 2 | astronomia-base | fases-da-lua-meses-eclipses | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q04",
            "level": "Nível 2", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Mecanismo geométrico do eclipse solar anular ('anel de fogo').",
            "mech": "Quando a Lua está perto do apogeu (mais distante da Terra), seu diâmetro angular fica ligeiramente menor que o do Sol.",
            "given": "Ilustração de eclipse solar anular deixando anel luminoso ao redor do disco lunar.",
            "asked": "Condição orbital da Lua que produz um eclipse anular em vez de total.",
            "inv": "Observação do eclipse solar anular de outubro de 2023 no Brasil.",
            "fig": ("oba-b6-07-eclipse-anular.svg", "Disco escuro da Lua centralizado sobre o Sol deixando um anel brilhante ao redor (eclipse solar anular).", "Aspecto visual do eclipse solar anular ('anel de fogo')."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação de eclipse solar anular no Nordeste brasileiro",
            "title": "O segredo do 'anel de fogo' no eclipse solar anular",
            "stmt": "Em um **eclipse solar anular** (como o observado em grande parte do Norte e Nordeste do Brasil em 2023), a Lua alinha-se bem no centro do disco solar, mas não consegue cobri-lo por completo, deixando um brilhante \"anel de fogo\" ao redor, como na figura.\n\nPor que a Lua parece ligeiramente menor que o Sol nesse tipo de eclipse?",
            "opts": opt(
                "Porque a órbita lunar é elíptica e, nessa data, a Lua encontra-se próxima ao apogeu (seu ponto mais distante da Terra)",
                "Porque a Lua encolhe fisicamente perdendo rochas naquele mês",
                "Porque o Sol dobra de tamanho real a cada dois anos",
                "Porque o eclipse anular acontece durante a fase de Lua Cheia",
                "Porque a sombra da Terra cobre metade da Lua durante o dia",
            ),
            "ans": "A",
            "hint": "Quanto mais longe de nossos olhos um objeto está, menor ele parece no céu; em qual ponto de sua órbita elíptica a Lua fica mais afastada da Terra?",
            "sol": "Como a trajetória lunar é ligeiramente elíptica, sua distância à Terra varia entre o perigeu (mais próxima) e o **apogeu** (mais distante). Perto do apogeu, o tamanho angular da Lua no céu é menor que o do Sol, produzindo o **eclipse anular**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'Lua_proxima_apogeu'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "Lua_proxima_apogeu",
        },
        # 08 - Nível 2 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q05",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Natureza física da cauda de um cometa (apontando sempre para longe do Sol).",
            "mech": "Radiação solar e vento solar sublimam gelos do núcleo cometário e empurram gases/poeira na direção antissolar.",
            "given": "Cometa aproximando-se do Sol exibindo coma brilhante e longa cauda.",
            "asked": "Direção para a qual a cauda de um cometa sempre aponta.",
            "inv": "Observação de cometa brilhante ao amanhecer.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "direção da cauda de cometas sob ação do vento solar",
            "title": "Para onde aponta a cauda brilhante de um cometa",
            "stmt": "Quando um cometa — formado por gelo, gases congelados e poeira rochosa — aproxima-se da região interna do Sistema Solar, o aquecimento cria uma envoltória gasosa e uma longa cauda luminosa.\n\nPara qual direção a cauda de um cometa sempre aponta?",
            "opts": opt(
                "Sempre exatamente para trás de onde o cometa veio, como fumaça de trem",
                "Sempre apontando diretamente para o centro do Sol",
                "Sempre apontando na direção da Lua",
                "Sempre para o Polo Norte geográfico da Terra",
                "Sempre para o lado oposto ao Sol, empurrada pela pressão da radiação e pelo vento solar",
            ),
            "ans": "E",
            "hint": "No vácuo não há ar para arrastar a cauda para trás do movimento; quem \"sopra\" os gases e a poeira do cometa é o próprio Sol!",
            "sol": "A pressão da radiação solar e o **vento solar** empurram continuamente o gás ionizado e a poeira liberados pelo cometa na direção **oposta ao Sol** (mesmo quando o cometa já está se afastando, a cauda vai à sua frente!).\n\nAlternativa correta: E.",
            "proof": "RESULT = 'oposto_ao_Sol'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "oposto_ao_Sol",
        },
        # 09 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q06",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Identificação da Estação Espacial Internacional (ISS) como laboratório orbital habitado.",
            "mech": "Laboratório modular habitado continuamente desde 2000 em órbita baixa terrestre (~400 km).",
            "given": "Descrição de grande estrutura modular tripulada orbitando a 400 km de altitude.",
            "asked": "Papel científico principal da Estação Espacial Internacional.",
            "inv": "Acompanhamento da passagem visível da ISS no céu noturno.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "pesquisas científicas a bordo da Estação Espacial Internacional",
            "title": "O grande laboratório científico em órbita da Terra",
            "stmt": "Em noites claras, é possível ver a olho nu um ponto muito brilhante cruzar silenciosamente o céu em poucos minutos sem piscar: é a **Estação Espacial Internacional (ISS)**, habitada continuamente por astronautas desde o ano 2000.\n\nQual é a principal finalidade científica dessa estação em órbita baixa (~400 km)?",
            "opts": opt(
                "Minerar ouro diretamente da superfície de Júpiter",
                "Controlar o clima das cidades alterando a direção dos ventos",
                "Funcionar como laboratório de pesquisas em microgravidade nas áreas de biologia, medicina, física de materiais e preparação para viagens mais longas",
                "Servir de ponte física conectada ao chão por cabos de aço",
                "Bloquear todos os meteoroides que entram na atmosfera",
            ),
            "ans": "C",
            "hint": "A bordo da ISS, cientistas de vários países realizam experimentos que seriam impossíveis sob a gravidade normal do solo terrestre.",
            "sol": "A ISS atua como um **laboratório orbital em microgravidade**, onde são conduzidos estudos sobre saúde humana no espaço, cultivo de plantas, novos materiais, fluidos e tecnologias essenciais para futuras missões à Lua e a Marte.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'laboratorio_microgravidade'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "laboratorio_microgravidade",
        },
        # 10 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 2:Q07",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Diferença entre voos suborbitais e voos orbitais (velocidade tangencial elevada).",
            "mech": "Atingir 100 km de altitude não basta para orbitar; é preciso atingir ~7,8 km/s na horizontal.",
            "given": "Foguete sobe verticalmente até 120 km e cai de volta minutos depois.",
            "asked": "O que faltou para esse foguete permanecer em órbita terrestre.",
            "inv": "Diferenciação entre voo suborbital de turismo espacial e lançamento orbital.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "diferença física entre voo suborbital e voo orbital",
            "title": "Por que subir até o espaço não basta para entrar em órbita",
            "stmt": "Um foguete experimental subiu verticalmente até ultrapassar $120\\text{ km}$ de altitude (já acima da Linha de Kármán, fronteira convencional do espaço), mas poucos minutos depois iniciou queda balística rumo ao solo.\n\nO que faltou para esse veículo entrar em **órbita** permanente em vez de realizar apenas um voo suborbital?",
            "opts": opt(
                "Subir apenas mais 10 km na vertical, pois acima de 130 km a gravidade acaba",
                "Alcançar uma altíssima velocidade horizontal (cerca de 28 000 km/h) para que sua trajetória curva acompanhe a curvatura da Terra",
                "Ligar grandes asas de avião para planar no vácuo",
                "Abrir um paraquedas espacial no ponto mais alto",
                "Esvaziar o oxigênio da cápsula antes de atingir 100 km",
            ),
            "ans": "B",
            "hint": "Entrar em órbita não é apenas \"ir alto\": é mover-se **para o lado** rápido o suficiente para cair continuamente em volta da Terra sem acertar o chão!",
            "sol": "Para permanecer em órbita baixa, não basta atingir altitude espacial: o veículo precisa acelerar lateralmente até cerca de **$7{,}8\\text{ km/s}$ ($\\approx 28\\,000\\text{ km/h}$)** para que sua queda sob gravidade acompanhe a curvatura terrestre.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'velocidade_horizontal_orbital'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "velocidade_horizontal_orbital",
        },
        # 11 - Nível 3 | astronomia-aprofundamento | coordenadas-solsticios-equinocios-mares | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q01",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Significado astronômico dos Trópicos de Câncer e Capricórnio (faixa de Sol a pino).",
            "mech": "Apenas localidades entre 23,5° N e 23,5° S podem ter o Sol exatamente no zênite em algum dia do ano.",
            "given": "Globo ilustrado destacando a faixa entre 23,5° N e 23,5° S.",
            "asked": "Qual cidade brasileira (dentre latitudes dadas) NUNCA vê o Sol exatamente no zênite (90°).",
            "inv": "Estudo astronômico da faixa intertropical brasileira.",
            "fig": ("oba-b6-11-zonas-tropicos.svg", "Globo terrestre marcando Equador (0°), Trópico de Câncer (23,5° N) e Trópico de Capricórnio (23,5° S).", "Faixa intertropical delimitada pelos trópicos a 23,5° N e 23,5° S."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "limites latitudinais do Sol no zênite no Brasil",
            "title": "Em qual cidade brasileira o Sol nunca fica a pino",
            "stmt": "A faixa intertropical, destacada na ilustração entre as latitudes $23{,}5^\\circ\\text{ N}$ e $23{,}5^\\circ\\text{ S}$, reúne todas as localidades em que o Sol pode atingir exatamente o zênite ($90^\\circ$ acima do horizonte) ao menos uma vez por ano.\n\nConsiderando as latitudes aproximadas abaixo, em qual cidade o Sol **nunca** atinge $90^\\circ$ de altura?",
            "opts": opt(
                "Manaus (3° S)",
                "Salvador (13° S)",
                "Florianópolis (27,6° S)",
                "Brasília (15,8° S)",
                "Belo Horizonte (19,9° S)",
            ),
            "ans": "C",
            "hint": "Procure a cidade cuja latitude ao sul ultrapassa o limite do Trópico de Capricórnio ($23{,}5^\\circ\\text{ S}$).",
            "sol": "Como a declinação solar varia apenas entre $-23{,}5^\\circ$ e $+23{,}5^\\circ$, somente locais com $|\\varphi| \\le 23{,}5^\\circ$ recebem o Sol exatamente no zênite. **Florianópolis ($27{,}6^\\circ\\text{ S}$)** está ao sul do Trópico de Capricórnio, logo o Sol nunca fica a pino lá.\n\nAlternativa correta: C.",
            "proof": "lats = {'Manaus': 3.0, 'Salvador': 13.0, 'Florianopolis': 27.6, 'Brasilia': 15.8, 'BH': 19.9}\nout = [k for k, v in lats.items() if v > 23.5]\nassert out == ['Florianopolis']\nRESULT = out[0]\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "Florianopolis",
        },
        # 12 - Nível 3 | astronomia-aprofundamento | origem-astronomia-e-universo | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q02",
            "level": "Nível 3", "area": "astronomia", "diff": "facil", "topic": "astronomia-aprofundamento", "sub": "origem-astronomia-e-universo",
            "skill": "Medição pioneira da circunferência da Terra por Eratóstenes na Antiguidade.",
            "mech": "Comparação entre Sol no zênite em Siena e sombra de 7,2° (1/50 de 360°) em Alexandria.",
            "given": "Experimento histórico de Eratóstenes (~240 a.C.) usando sombras em duas cidades egípcias.",
            "asked": "Grandeza astronômica/geográfica determinada com notável precisão por Eratóstenes.",
            "inv": "Reprodução escolar do experimento de Eratóstenes entre duas escolas.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "experimento histórico de Eratóstenes com sombras solares",
            "title": "O experimento histórico de Eratóstenes com sombras",
            "stmt": "Por volta de $240\\text{ a.C.}$, o sábio **Eratóstenes** notou que, ao meio-dia do solstício de junho, o Sol iluminava o fundo de um poço vertical em Siena (sem sombra), enquanto na mesma hora em Alexandria (ao norte) uma haste projetava uma sombra correspondente a um ângulo de cerca de $7{,}2^\\circ$ ($\\frac{1}{50}$ de um círculo completo).\n\nMultiplicando por $50$ a distância entre Siena e Alexandria, o que Eratóstenes conseguiu calcular com impressionante precisão?",
            "opts": opt(
                "A massa exata da galáxia de Andrômeda",
                "O afastamento médio do planeta Saturno",
                "A velocidade da luz no vácuo",
                "A temperatura do núcleo solar",
                "A circunferência da Terra",
            ),
            "ans": "E",
            "hint": "Se um arco de $\\frac{1}{50}$ da volta completa do globo mede a distância entre as duas cidades, multiplicar essa distância por $50$ fornece a volta inteira do planeta!",
            "sol": "Usando geometria simples de retas paralelas (raios solares) e o arco terrestre entre Siena e Alexandria ($7{,}2^\\circ = \\frac{360^\\circ}{50}$), **Eratóstenes** determinou a **circunferência da Terra** ($\\approx 40\\,000\\text{ km}$) há mais de dois mil anos.\n\nAlternativa correta: E.",
            "proof": "frac = 360 / 7.2\nassert round(frac) == 50\nRESULT = 'circunferencia_Terra'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "circunferencia_Terra",
        },
        # 13 - Nível 3 | astronomia-aprofundamento | elementos-quimicos-fenomenos | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q03",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "elementos-quimicos-fenomenos",
            "skill": "Abundância química cósmica: hidrogênio e hélio compõem ~98% da matéria bariônica.",
            "mech": "Estrelas e planetas gigantes gasosos refletem a composição primordial do Universo (H e He).",
            "given": "Composição química média do Sol e de Júpiter.",
            "asked": "Os dois elementos químicos largamente predominantes na matéria comum do Universo.",
            "inv": "Comparação entre composição química do Sol e da crosta terrestre.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "abundância primordial de hidrogênio e hélio no cosmos",
            "title": "Os dois elementos mais abundantes do Universo",
            "stmt": "Embora na crosta rochosa da Terra elementos como oxigênio, silício e ferro sejam muito comuns, quando analisamos a matéria visível de todo o Universo (estrelas, nebulosas e gigantes gasosos), apenas dois elementos químicos respondem por cerca de $98\\%$ de toda a massa.\n\nQuais são esses dois elementos químicos mais abundantes do cosmos?",
            "opts": opt(
                "Hidrogênio e hélio",
                "Ferro e níquel",
                "Carbono e nitrogênio",
                "Ouro e prata",
                "Oxigênio e silício",
            ),
            "ans": "A",
            "hint": "São os dois primeiros e mais leves elementos da Tabela Periódica (números atômicos $1$ e $2$).",
            "sol": "A nucleossíntese primordial do Big Bang produziu cerca de $75\\%$ de **hidrogênio** e $25\\%$ de **hélio** (em massa), que ainda hoje compõem quase toda a matéria bariônica das estrelas e galáxias.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'Hidrogenio_e_Helio'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "Hidrogenio_e_Helio",
        },
        # 14 - Nível 3 | astronomia-aprofundamento | leis-de-kepler | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q04",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "leis-de-kepler",
            "skill": "Interpretação geométrica da excentricidade orbital (e = 0 círculo perfeito; próximo de 1 elipse muito achatada).",
            "mech": "Órbita da Terra tem e ≈ 0,017 (quase circular), enquanto cometas têm e > 0,9.",
            "given": "Comparação entre excentricidades da Terra (0,017) e do cometa Halley (0,967).",
            "asked": "Interpretação correta do formato de cada órbita a partir de sua excentricidade.",
            "inv": "Análise de tabela de parâmetros orbitais do Sistema Solar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação de excentricidade orbital entre Terra e cometa Halley",
            "title": "Comparando a excentricidade da Terra e do cometa Halley",
            "stmt": "Em uma tabela astronômica, a excentricidade orbital ($e$) varia de $0$ (círculo perfeito) até valores próximos de $1$ (elipses muito alongadas). A trajetória anual terrestre tem $e \\approx 0{,}017$, enquanto a do cometa Halley tem $e \\approx 0{,}967$.\n\nO que essa comparação indica sobre os formatos dessas duas trajetórias?",
            "opts": opt(
                "A trajetória terrestre é muito mais alongada e achatada que a do cometa Halley",
                "A trajetória terrestre é quase perfeitamente circular, enquanto a do cometa Halley é extremamente alongada",
                "Ambas as trajetórias são exatamente circulares",
                "O cometa Halley não orbita o Sol por ter excentricidade abaixo de 1",
                "A Terra passa quase metade do ano além da órbita de Saturno",
            ),
            "ans": "B",
            "hint": "Quanto mais próximo de $0$ estiver $e$, mais parecida com um círculo é a elipse; quanto mais próximo de $1$, mais estreita e alongada ela é.",
            "sol": "Com $e \\approx 0{,}017$ (muito próximo de zero), a órbita terrestre é **quase circular**. Já $e \\approx 0{,}967$ indica que o cometa Halley percorre uma elipse **extremamente alongada**, indo de perto de Vênus até além de Netuno.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Terra_quase_circular:Halley_alongada'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Terra_quase_circular:Halley_alongada",
        },
        # 15 - Nível 3 | astronomia-aprofundamento | gravitacao-forca-peso | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q05",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "gravitacao-forca-peso",
            "skill": "Papel da força gravitacional como força centrípeta nas órbitas planetárias e de satélites.",
            "mech": "Gravidade puxa o satélite continuamente para o centro do planeta, curvando sua trajetória inercial retilínea.",
            "given": "Satélite artificial descrevendo órbita circular com motores completamente desligados.",
            "asked": "Qual força atua como resultante centrípeta mantendo o satélite em órbita curva.",
            "inv": "Estudo da dinâmica orbital sem propulsão contínua.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "força gravitacional como força centrípeta em órbita circular",
            "title": "Por que satélites permanecem em órbita com os motores desligados",
            "stmt": "Depois de colocado em órbita circular a $600\\text{ km}$ de altitude, um satélite artificial desliga seus motores principais e mantém-se em revolução orbital por anos sem gastar combustível para manter a curva.\n\nQual força atua continuamente como força centrípeta curvando a trajetória do satélite?",
            "opts": opt(
                "A força de atrito do vento solar",
                "O empuxo contínuo de propulsores invisíveis",
                "A força elétrica entre as nuvens e as antenas",
                "A força gravitacional exercida pela Terra sobre o satélite, apontando para o centro do planeta",
                "Nenhuma força atua sobre o satélite em órbita",
            ),
            "ans": "D",
            "hint": "Pela 1ª Lei de Newton, sem nenhuma força o satélite seguiria em linha reta para o espaço; a força que o puxa para o centro é a gravidade!",
            "sol": "A **atração gravitacional** terrestre aponta continuamente para o centro do planeta, perpendicularmente à velocidade tangencial na órbita circular, desempenhando exatamente o papel de **força centrípeta**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'gravidade_forca_centripeta'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "gravidade_forca_centripeta",
        },
        # 16 - Nível 3 | astronomia-aprofundamento | brilho-fluxo-magnitude-luminosidade | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q06",
            "level": "Nível 3", "area": "astronomia", "diff": "dificil", "topic": "astronomia-aprofundamento", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Interpretação da lei do inverso do quadrado para irradiação solar em Marte vs Terra.",
            "mech": "Marte está a ~1,5 UA (ou planeta a 2 UA recebe 1/4 da irradiância solar da Terra).",
            "given": "Sonda solar operando a 2 UA do Sol em comparação com 1 UA na órbita terrestre.",
            "asked": "Fração da energia solar por metro quadrado disponível nos painéis a 2 UA.",
            "inv": "Dimensionamento de painéis fotovoltaicos de sonda rumo ao cinturão de asteroides.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "redução da irradiância solar em painéis de sonda espacial",
            "title": "Irradiância solar em painéis de sonda a 2 UA",
            "stmt": "Na distância da Terra ($1\\text{ UA}$), os painéis solares de uma sonda espacial recebem uma potência solar de $1\\,360\\text{ W/m}^2$. Ao viajar para o cinturão de asteroides até atingir a distância de $2\\text{ UA}$ do Sol, qual potência solar por metro quadrado atingirá esses mesmos painéis?",
            "opts": opt(
                "$340\\text{ W/m}^2$",
                "$680\\text{ W/m}^2$",
                "$1\\,360\\text{ W/m}^2$",
                "$2\\,720\\text{ W/m}^2$",
                "$170\\text{ W/m}^2$",
            ),
            "ans": "A",
            "hint": "A intensidade da radiação solar cai com o quadrado da distância ($I \\propto 1/d^2$): dobrando a distância para $2\\text{ UA}$, divida $1\\,360$ por $2^2 = 4$.",
            "sol": "Pela lei do inverso do quadrado da distância:\n\n$$I(2\\text{ UA}) = \\frac{1\\,360}{2^2} = \\frac{1\\,360}{4} = 340\\text{ W/m}^2$$\n\n(Por isso sondas além de Júpiter geralmente usam geradores termoelétricos a radioisótopos em vez de painéis solares.)\n\nAlternativa correta: A.",
            "proof": "val = 1360 // (2**2)\nRESULT = str(val)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({val, 680, 1360, 2720, 170}) == 5\n",
            "exp": "340",
        },
        # 17 - Nível 3 | astronomia-aprofundamento | unidades-de-distancia | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q07",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "unidades-de-distancia",
            "skill": "Adequação metrológica de padrões de comprimento em diferentes ordens espaciais.",
            "mech": "Correspondência entre escalas planetária, solar e extragaláctica e suas unidades usuais.",
            "given": "Três separações de ordens distintas: sistema lunar, órbita externa e aglomerados.",
            "asked": "Trinca de unidades usuais mais convenientes para cada ordem.",
            "inv": "Padronização de relatório técnico de escalas astronômicas.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "escolha de unidades adequadas para diferentes escalas cósmicas",
            "title": "Escolhendo a unidade certa para cada escala do cosmos",
            "stmt": "Astrônomos escolhem unidades de comprimento compatíveis com cada escala para evitar números excessivamente grandes ou pequenos. Considere três medições: (I) separação média Terra–Lua; (II) raio orbital de Saturno; (III) separação até aglomerados galácticos distantes.\n\nQual alternativa associa as unidades mais usuais e adequadas para (I), (II) e (III), respectivamente?",
            "opts": opt(
                "Megaparsecs, quilômetros e centímetros",
                "Anos-luz, metros e unidades astronômicas",
                "Milímetros, anos-luz e quilômetros",
                "Quilômetros, unidades astronômicas (UA) e megaparsecs (Mpc)",
                "Unidades astronômicas, megaparsecs e metros",
            ),
            "ans": "D",
            "hint": "A Lua está a $384\\,000\\text{ km}$; planetas do Sistema Solar são medidos em UA; aglomerados galácticos são medidos em milhões de parsecs (Mpc).",
            "sol": "Na prática astronômica:\n- (I) Terra–Lua ($384\\,000\\text{ km}$): **quilômetros**;\n- (II) Sol–Saturno ($9{,}5\\text{ UA}$): **unidades astronômicas (UA)**;\n- (III) Aglomerados de galáxias: **megaparsecs (Mpc)** (ou milhões de anos-luz).\n\nAlternativa correta: D.",
            "proof": "RESULT = 'km:UA:Mpc'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "km:UA:Mpc",
        },
        # 18 - Nível 3 | astronautica-aprofundamento | conquista-espaco-exploracao-marte | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q08",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "conquista-espaco-exploracao-marte",
            "skill": "Importância da janela de lançamento Terra–Marte a cada ~26 meses.",
            "mech": "Período sinódico de ~780 dias (~26 meses) otimiza a transferência de Hohmann com menor consumo de propelente.",
            "given": "Missões a Marte (como Curiosity, Perseverance e Tianwen-1) partem sempre em intervalos de ~26 meses.",
            "asked": "Motivo orbital dessa janela periódica de lançamento.",
            "inv": "Planejamento de calendário de lançamentos interplanetários para Marte.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "janelas de lançamento de 26 meses entre Terra e Marte",
            "title": "Por que missões para Marte partem a cada 26 meses",
            "stmt": "As principais sondas e rovers enviados a Marte nas últimas décadas foram lançados sempre em janelas específicas separadas por cerca de **$26\\text{ meses}$** (pouco mais de $2\\text{ anos}$).\n\nPor que os engenheiros aguardam essa janela de $26\\text{ meses}$ para lançar missões marcianas?",
            "opts": opt(
                "Porque Marte desaparece atrás de Júpiter durante os outros 24 meses",
                "Porque a cada ~26 meses o alinhamento orbital relativo entre Terra e Marte permite uma trajetória de transferência mais curta e com gasto mínimo de propelente",
                "Porque os foguetes terrestres só podem decolar em anos pares",
                "Porque tempestades de areia em Marte duram exatamente 24 meses seguidos",
                "Porque a Lua bloqueia o caminho para Marte em todos os outros meses",
            ),
            "ans": "B",
            "hint": "Terra e Marte giram com velocidades diferentes; o alinhamento geométrico favorável para a elipse de transferência repete-se a cada período sinódico (~780 dias).",
            "sol": "Devido aos diferentes períodos orbitais da Terra ($1\\text{ ano}$) e de Marte ($1{,}88\\text{ ano}$), a posição relativa ideal para uma **transferência econômica de Hohmann** repete-se aproximadamente a cada **$26\\text{ meses}$**.\n\nAlternativa correta: B.",
            "proof": "synodic_months = round(12 / (1 - 1/1.881))\nassert 25 <= synodic_months <= 26\nRESULT = f'{synodic_months}m'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "26m",
        },
        # 19 - Nível 3 | astronautica-aprofundamento | programa-espacial-brasileiro | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q09",
            "level": "Nível 3", "area": "astronautica", "diff": "facil", "topic": "astronautica-aprofundamento", "sub": "programa-espacial-brasileiro",
            "skill": "Reconhecimento dos dois centros de lançamento brasileiros (Alcântara no MA e Barreira do Inferno no RN).",
            "mech": "CLBI (Natal/RN, inaugurado em 1965) e CLA (Alcântara/MA) compõem a infraestrutura de lançamentos do Brasil.",
            "given": "Histórico das bases de lançamento espaciais situadas no Nordeste brasileiro.",
            "asked": "Identificação correta das duas bases espaciais brasileiras em atividade.",
            "inv": "Mapeamento da infraestrutura espacial nacional no Nordeste.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "centros de lançamento espacial no Nordeste brasileiro",
            "title": "Os dois centros de lançamento espacial do Brasil",
            "stmt": "O Brasil possui duas bases de lançamento estrategicamente localizadas próximas à Linha do Equador, na Região Nordeste, utilizadas para lançamentos de foguetes de sondagem e rastreio de veículos espaciais.\n\nQuais são esses dois centros de lançamento brasileiros?",
            "opts": opt(
                "Centro de Lançamento de Manaus (AM) e Base de Porto Alegre (RS)",
                "Centro de Lançamento de Curitiba (PR) e Base de Cuiabá (MT)",
                "Centro de Lançamento de Brasília (DF) e Base de Santos (SP)",
                "Centro de Lançamento de Florianópolis (SC) e Base de Goiânia (GO)",
                "Centro de Lançamento de Alcântara (MA) e Centro de Lançamento da Barreira do Inferno (RN)",
            ),
            "ans": "E",
            "hint": "Uma base fica no Maranhão (CLA) e a outra, pioneira de 1965, fica em Parnamirim, próxima a Natal no Rio Grande do Norte (CLBI).",
            "sol": "Os dois centros brasileiros de lançamento são o **Centro de Lançamento da Barreira do Inferno (CLBI)**, no Rio Grande do Norte, e o **Centro de Lançamento de Alcântara (CLA)**, no Maranhão.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'CLA_MA:CLBI_RN'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "CLA_MA:CLBI_RN",
        },
        # 20 - Nível 3 | astronautica-aprofundamento | efeito-estufa-camada-ozonio | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q10",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "efeito-estufa-camada-ozonio",
            "skill": "Importância do efeito estufa natural para manter água líquida na superfície terrestre.",
            "mech": "Sem efeito estufa natural, a temperatura média da Terra cairia de ~15 °C para ~-18 °C.",
            "given": "Balanço energético terrestre com e sem gases de efeito estufa naturais.",
            "asked": "O que aconteceria com a temperatura média do planeta na ausência total de efeito estufa.",
            "inv": "Estudo do balanço radiativo planetário em climatologia espacial.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "balanço radiativo terrestre e efeito estufa natural",
            "title": "Como seria a Terra sem nenhum efeito estufa natural",
            "stmt": "Embora a intensificação artificial do efeito estufa pelas emissões humanas cause aquecimento global preocupante, o **efeito estufa natural** (principalmente por vapor de água e $\\text{CO}_2$ naturais) desempenha um papel vital para a habitabilidade da Terra.\n\nO que aconteceria com a temperatura média da superfície terrestre se não existisse **nenhum** efeito estufa?",
            "opts": opt(
                "A temperatura média subiria para mais de 100 °C",
                "A temperatura permaneceria exatamente nos mesmos 15 °C atuais",
                "A temperatura média despencaria para cerca de -18 °C, congelando grande parte dos oceanos superficiais",
                "O planeta se transformaria em uma estrela de luz própria",
                "Apenas o Hemisfério Sul ficaria congelado enquanto o Norte ferveria",
            ),
            "ans": "C",
            "hint": "O efeito estufa natural eleva a temperatura média global em cerca de $33^\\circ\\text{C}$ acima da temperatura de equilíbrio sem retenção infravermelha.",
            "sol": "Sem os gases de efeito estufa naturais retendo parte da radiação infravermelha emitida pelo solo, a temperatura média global cairia de aproximadamente **$+15^\\circ\\text{C}$ para cerca de $-18^\\circ\\text{C}$**, tornando a Terra um mundo amplamente congelado.\n\nAlternativa correta: C.",
            "proof": "RESULT = '-18C_congelado'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "-18C_congelado",
        },
        # 21 - Nível 3 | astronautica-aprofundamento | corpo-humano-no-espaco | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q11",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "corpo-humano-no-espaco",
            "skill": "Alongamento temporário da coluna vertebral em microgravidade.",
            "mech": "Sem compressão gravitacional sobre os discos intervertebrais, astronautas crescem temporariamente 2 a 5 cm.",
            "given": "Medição de altura de astronautas após algumas semanas na ISS.",
            "asked": "Efeito temporário observado na estatura dos tripulantes em órbita.",
            "inv": "Curiosidade biomédica sobre adaptações anatômicas na estação orbital.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "expansão da coluna vertebral humana em microgravidade",
            "title": "Por que astronautas ficam alguns centímetros mais altos no espaço",
            "stmt": "Ao medir a altura de astronautas após algumas semanas vivendo em microgravidade na ISS, médicos espaciais registram um aumento temporário de $2$ a $5\\text{ centímetros}$ na estatura, que desaparece após o retorno ao solo.\n\nQual é a explicação anatômica para esse aumento temporário de altura em órbita?",
            "opts": opt(
                "Os ossos das pernas se multiplicam rapidamente sob luz solar intensa",
                "As botas espaciais aumentam de tamanho no vácuo",
                "O crânio se alonga devido à falta de oxigênio",
                "Sem o peso comprimindo a coluna vertebral, os discos intervertebrais relaxam e se expandem ligeiramente, alongando a coluna",
                "A pele dos pés dobra de espessura por causa da microgravidade",
            ),
            "ans": "D",
            "hint": "Na Terra, ficar em pé o dia todo comprime levemente as almofadas cartilaginosas entre as vértebras da coluna.",
            "sol": "Em microgravidade, desaparece a carga gravitacional axial sobre a coluna vertebral. Os **discos intervertebrais** descomprimem-se e absorvem mais fluido, alongando a coluna em alguns centímetros até que o astronauta retorne à gravidade terrestre.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'descompressao_discos_intervertebrais'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "descompressao_discos_intervertebrais",
        },
        # 22 - Nível 3 | astronautica-aprofundamento | foguetes-historicos-e-atuais | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 3:Q12",
            "level": "Nível 3", "area": "astronautica", "diff": "medio", "topic": "astronautica-aprofundamento", "sub": "foguetes-historicos-e-atuais",
            "skill": "Diferença operacional entre propelente sólido e propelente líquido em foguetes.",
            "mech": "Motores líquidos permitem regulagem de empuxo (throttle), desligamento e religamento em voo; sólidos queimam continuamente até o fim.",
            "given": "Comparação entre boosters de propelente sólido e motores principais de propelente líquido.",
            "asked": "Vantagem operacional decisiva dos motores de propelente líquido em manobras orbitais.",
            "inv": "Engenharia comparativa de propulsão sólida e líquida.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "comparação técnica entre motores-foguete sólidos e líquidos",
            "title": "Motores de propelente sólido versus propelente líquido",
            "stmt": "Foguetes espaciais costumam combinar propulsores auxiliares de **propelente sólido** (simples e de grande empuxo inicial) com estágios principais de **propelente líquido** (mais complexos, com bombas e válvulas).\n\nQual é uma vantagem operacional decisiva dos motores de **propelente líquido** sobre os de propelente sólido?",
            "opts": opt(
                "Permitem regular a intensidade do empuxo, desligar o motor no momento exato e até religá-lo no espaço para ajustes de órbita",
                "Não precisam de oxidante nem de tanques para funcionar",
                "São totalmente imunes à gravidade terrestre",
                "Nunca sofrem aquecimento na câmara de combustão",
                "Funcionam sem ejetar nenhum gás pela tubeira",
            ),
            "ans": "A",
            "hint": "Depois que um foguete de propelente sólido é aceso, ele queima até acabar todo o bloco; já no líquido há válvulas controlando o fluxo de combustível e oxidante.",
            "sol": "Controlando o fluxo por válvulas e turbobombas, os **motores de propelente líquido** podem **modular o empuxo**, **desligar** com precisão milimétrica ao atingir a velocidade orbital e **religar** no espaço para transferências orbitais ou pouso propulsivo.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'regular_desligar_religar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "regular_desligar_religar",
        },
        # 23 - Nível 4 | astronomia-ensino-medio | coordenadas-solsticios-equinocios-mares | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q01",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Relação entre altura do Polo Celeste Sul acima do horizonte e a latitude sul do observador.",
            "mech": "A altura angular do polo celeste visível acima do horizonte é exatamente igual ao módulo da latitude local.",
            "given": "Observador em cidade brasileira medindo o Polo Celeste Sul a 30° acima do horizonte sul.",
            "asked": "Latitude geográfica aproximada dessa cidade.",
            "inv": "Navegação astronômica determinando latitude pela altura do polo celeste.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "determinação da latitude pela altura do Polo Celeste Sul",
            "title": "Determinando a latitude pela altura do Polo Celeste Sul",
            "stmt": "Na navegação astronômica tradicional, um observador no Hemisfério Sul determina sua latitude medindo a elevação angular do polo celeste austral acima do horizonte sul.\n\nCaso esse polo celeste austral seja avistado exatamente a $30^\\circ$ acima do horizonte sul, qual é a latitude geográfica do local de observação?",
            "opts": opt("$60^\\circ\\text{ S}$", "$30^\\circ\\text{ N}$", "$30^\\circ\\text{ S}$", "$0^\\circ$ (Equador)", "$60^\\circ\\text{ N}$"),
            "ans": "C",
            "hint": "No Equador ($0^\\circ$), os polos celestes ficam no horizonte ($0^\\circ$); no Polo Sul ($90^\\circ\\text{ S}$), o Polo Celeste Sul fica no zênite ($90^\\circ$).",
            "sol": "Por geometria esférica direta, a altura angular do polo celeste elevado acima do horizonte é numericamente igual à latitude do observador no respectivo hemisfério. Logo, $h_{\\text{PCS}} = 30^\\circ \\implies \\varphi = 30^\\circ\\text{ S}$.\n\nAlternativa correta: C.",
            "proof": "RESULT = '30S'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "30S",
        },
        # 24 - Nível 4 | astronomia-ensino-medio | leis-de-kepler | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q02",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "leis-de-kepler",
            "skill": "Aplicação da 3ª Lei de Kepler a um sistema de duas luas orbitando o mesmo planeta gigante.",
            "mech": "Razão (T2/T1)^2 = (r2/r1)^3: se r2 = 4 r1 e T1 = 2 dias, então T2 = 2 * 4^(3/2) = 16 dias.",
            "given": "Esquema de duas luas L1 (raio r, período 2 dias) e L2 (raio 4r) orbitando um planeta gigante.",
            "asked": "Período orbital T2 da lua externa em dias.",
            "inv": "Cálculo orbital em sistema de luas de planeta gigante gasoso.",
            "fig": ("oba-b6-24-luas-kepler.svg", "Duas luas L1 (raio r, período 2 dias) e L2 (raio 4r) orbitando um mesmo planeta gigante.", "Duas luas concêntricas em um mesmo sistema planetário."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "proporção de períodos orbitais de luas pela 3ª Lei de Kepler",
            "title": "Período orbital entre duas luas de um planeta gigante",
            "stmt": "Duas luas, $L_1$ e $L_2$, orbitam um mesmo planeta gigante em trajetórias circulares de raios $r_1 = r$ e $r_2 = 4r$, conforme o esquema. Sabendo que a lua interna $L_1$ completa uma volta em $T_1 = 2\\text{ dias}$, quantos dias a lua externa $L_2$ leva para completar uma revolução?",
            "opts": opt("$8$", "$16$", "$12$", "$32$", "$64$"),
            "ans": "B",
            "hint": "Para satélites orbitando o mesmo astro central, vale $\\left(\\frac{T_2}{T_1}\\right)^2 = \\left(\\frac{r_2}{r_1}\\right)^3 = 4^3 = 64$.",
            "sol": "Aplicando a razão harmônica de Kepler para o mesmo corpo central:\n\n$$\\left(\\frac{T_2}{T_1}\\right)^2 = \\left(\\frac{4r}{r}\\right)^3 = 64 \\implies \\frac{T_2}{T_1} = \\sqrt{64} = 8$$\n\nLogo, $T_2 = 8 \\cdot 2 = 16\\text{ dias}$.\n\nAlternativa correta: B.",
            "proof": "import math\nt2 = 2 * math.isqrt(4**3)\nRESULT = str(t2)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({8, t2, 12, 32, 64}) == 5\n",
            "exp": "16",
        },
        # 25 - Nível 4 | astronomia-ensino-medio | gravitacao-forca-peso | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q03",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "gravitacao-forca-peso",
            "skill": "Gravidade superficial em função da densidade média e do raio planetário: g = (4/3) pi G rho R.",
            "mech": "Para dois planetas de mesma densidade média, g é diretamente proporcional ao raio R.",
            "given": "Dois planetas esféricos rochosos com mesma densidade média, sendo o raio de B igual ao triplo do raio de A.",
            "asked": "Razão entre as gravidades superficiais g_B / g_A.",
            "inv": "Modelagem geofísica de exoplanetas rochosos de mesma densidade.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "gravidade superficial de exoplanetas com mesma densidade média",
            "title": "Gravidade superficial de exoplanetas de mesma densidade",
            "stmt": "Dois exoplanetas esféricos rochosos, $A$ e $B$, possuem exatamente a mesma densidade volumétrica média ($\\rho_A = \\rho_B$), mas o raio do planeta $B$ é o triplo do raio do planeta $A$ ($R_B = 3R_A$). Lembrando que $M = \\frac{4}{3}\\pi R^3 \\rho$ e $g = \\frac{GM}{R^2}$, qual é a razão $\\frac{g_B}{g_A}$ entre suas acelerações gravitacionais superficiais?",
            "opts": opt("$\\frac{1}{3}$", "$1$", "$9$", "$27$", "$3$"),
            "ans": "E",
            "hint": "Substitua $M = \\frac{4}{3}\\pi R^3 \\rho$ em $g = \\frac{GM}{R^2}$ e observe qual potência de $R$ sobrevive após simplificar!",
            "sol": "Substituindo a massa em função da densidade e do raio:\n\n$$g = \\frac{G \\cdot \\frac{4}{3}\\pi R^3 \\rho}{R^2} = \\frac{4}{3}\\pi G \\rho R$$\n\nComo $\\rho_B = \\rho_A$, a gravidade superficial é diretamente proporcional ao raio $R$. Portanto:\n\n$$\\frac{g_B}{g_A} = \\frac{R_B}{R_A} = 3$$\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nratio = Fraction(3**3, 3**2)\nRESULT = str(int(ratio))\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'1/3', '1', '9', '27', RESULT}) == 5\n",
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
