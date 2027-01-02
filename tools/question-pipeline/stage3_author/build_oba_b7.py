"""Gerador autoral do lote oba_b7 (25 questões — OBA Níveis 4, 2 e 3)."""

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

BATCH_ID = "oba_b7"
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


def svg_janelas_atmosfericas() -> str:
    s = space_canvas(420, 230, "Esquema das faixas do espectro eletromagnético indicando janelas abertas (visível e rádio) e bloqueadas (raios gama e raios X) pela atmosfera.")
    s.text(210, 26, "Janelas Atmosféricas no Espectro Eletromagnético", size=12, weight=700, fill=S["ink_light"])
    bands = [
        ("Gama/X", "Bloqueado", "#ef4444", 0.35),
        ("UV", "Parcial", "#f59e0b", 0.55),
        ("Visível", "Aberta", "#22c55e", 1.0),
        ("IV", "Parcial", "#f59e0b", 0.55),
        ("Rádio", "Aberta", "#38bdf8", 1.0),
    ]
    x0 = 32
    bw = 66
    gap = 6
    for i, (name, st, col, hfrac) in enumerate(bands):
        bx = x0 + i * (bw + gap)
        s.rect(bx, 54, bw, 118, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.1, rx=5)
        bar_h = int(78 * hfrac)
        s.rect(bx + 10, 54 + 10, bw - 20, bar_h, fill=col, fill_opacity=0.85, stroke="none", rx=3)
        s.text(bx + bw / 2, 152, name, size=11, weight=700, fill=S["ink_light"])
        s.text(bx + bw / 2, 166, st, size=10, weight=600, fill=col)
    s.text(210, 204, "Apenas luz visível e ondas de rádio chegam livremente ao solo", size=11, weight=600, fill=S["orbit"])
    return s.render()


def svg_assistencia_gravitacional() -> str:
    s = space_canvas(420, 230, "Sonda espacial realizando manobra de assistência gravitacional ao passar próxima a Júpiter para ganhar velocidade.")
    px, py = 210, 120
    s.circle(px, py, 32, fill=S["rocket_gold"], stroke=S["sun_core"], stroke_width=2.0)
    s.line(px - 28, py - 8, px + 28, py - 8, stroke="#b45309", stroke_width=4.0)
    s.line(px - 30, py + 8, px + 30, py + 8, stroke="#92400e", stroke_width=4.0)
    # Trajetória hiperbólica da sonda
    s.path("M 48 184 Q 190 198 258 112 Q 290 66 376 48", fill="none", stroke=S["orbit"], stroke_width=2.2, dash="5 3")
    s.arrow(320, 62, 368, 50, stroke=S["sun_core"], stroke_width=2.4, head_size=7)
    s.circle(78, 184, 5, fill=S["ink_light"], stroke=S["orbit"], stroke_width=1.2)
    s.text(px, py + 52, "Júpiter em movimento", size=11, weight=700, fill=S["sun_core"])
    s.text(84, 168, "Sonda (chegada)", size=11, weight=700, fill=S["orbit"])
    s.text(328, 36, "Saída acelerada", size=11, weight=700, fill=S["sun_core"])
    s.text(210, 24, "Assistência Gravitacional (Estilingue)", size=12, weight=700, fill=S["ink_light"])
    return s.render()


def svg_solsticio_junho() -> str:
    s = space_canvas(400, 230, "Terra em junho com o Hemisfério Norte inclinado para os raios solares e o Polo Norte iluminado 24 horas.")
    sun_g = s.radial_gradient("sunJ", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(52, 118, 30, fill=sun_g, stroke="none")
    for yy in (84, 118, 152):
        s.arrow(90, yy, 152, yy, stroke=S["sun_core"], stroke_width=1.8, head_size=6)
    cx, cy, r = 248, 118, 56
    s.circle(cx, cy, r, fill="#1e3a8a", stroke=S["earth_atmo"], stroke_width=2.0)
    s.path(f"M {cx} {cy - r} A {r} {r} 0 0 0 {cx} {cy + r} Z", fill=S["earth_ocean"], stroke="none")
    # Eixo inclinado para a esquerda (Norte voltado para o Sol)
    s.line(cx - 24, cy - 64, cx + 24, cy + 64, stroke=S["sun_core"], stroke_width=2.0)
    s.text(cx - 32, cy - 68, "Polo Norte", size=11, weight=700, fill=S["sun_core"])
    s.text(cx + 34, cy + 74, "Polo Sul (escuro)", size=11, weight=700, fill=S["muted_light"])
    s.text(52, 168, "Sol", size=12, weight=700, fill=S["sun_core"])
    s.text(248, 24, "Solstício de Junho (21/06)", size=12, weight=700, fill=S["ink_light"])
    return s.render()


FIGURES = {
    "oba-b7-04-janelas-atmosfericas.svg": svg_janelas_atmosfericas,
    "oba-b7-10-estilingue-gravitacional.svg": svg_assistencia_gravitacional,
    "oba-b7-22-solsticio-junho.svg": svg_solsticio_junho,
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
        # 01 - Nível 4 | astronomia-ensino-medio | brilho-fluxo-magnitude-luminosidade | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q04",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Interpretação física do albedo planetário (fração de luz solar refletida vs absorvida).",
            "mech": "Superfícies geladas como Encélado têm albedo ~0,99 (refletividade quase total), enquanto regolito basáltico lunar tem albedo ~0,12.",
            "given": "Valores de albedo de Encélado (0,99), Marte (0,17) e Lua (0,12).",
            "asked": "Significado físico de um astro apresentar albedo muito próximo de 1.",
            "inv": "Fotometria de reflectância superficial em luas geladas de Saturno.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "reflectância superficial e albedo de Encélado, Marte e Lua",
            "title": "Albedo planetário: por que Encélado brilha como neve fresca",
            "stmt": "Em fotometria planetária, o **albedo** mede a fração da radiação solar incidente que uma superfície reflete de volta ao espaço (variando de $0$ a $1$). Enquanto a Lua possui albedo baixo ($\\approx 0{,}12$, tão escuro quanto asfalto velho) e Marte tem albedo de $\\approx 0{,}17$, a lua gelada **Encélado** (de Saturno) exibe albedo de aproximadamente $0{,}99$.\n\nO que indica fisicamente um albedo próximo de $1$?",
            "opts": opt(
                "Que o corpo absorve 99% da luz solar e quase não reflete nada",
                "Que o astro produz luz própria por fusão nuclear interna",
                "Que o astro não possui superfície sólida nem gelo",
                "Que a superfície reflete quase toda a luz solar incidente, absorvendo apenas uma parcela mínima para aquecimento",
                "Que o corpo orbita mais perto do Sol do que Mercúrio",
            ),
            "ans": "D",
            "hint": "Albedo igual a $1$ ($100\\%$) representa um espelho ou neve perfeitamente branca; albedo $0$ representa um corpo perfeitamente negro.",
            "sol": "Um **albedo** de $0{,}99$ significa que **$99\\%$ da luz solar incidente é refletida** pela crosta de gelo renovado por gêiseres em Encélado, restando apenas $1\\%$ absorvido pela superfície.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'reflete_quase_toda_luz'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "reflete_quase_toda_luz",
        },
        # 02 - Nível 4 | astronomia-ensino-medio | unidades-de-distancia | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q05",
            "level": "Nível 4", "area": "astronomia", "diff": "facil", "topic": "astronomia-ensino-medio", "sub": "unidades-de-distancia",
            "skill": "Relação entre ângulo de paralaxe e distância (estrelas mais distantes têm paralaxe menor).",
            "mech": "Como p = 1/d, dobrar a distância reduz a paralaxe trigonométrica à metade.",
            "given": "Duas estrelas sendo a estrela B duas vezes mais distante que a estrela A (p_A = 0,40\").",
            "asked": "Paralaxe anual medida para a estrela B em segundos de arco.",
            "inv": "Comparação astrométrica de paralaxes estelares.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação inversa entre distância e paralaxe estelar",
            "title": "Comparando paralaxes de duas estrelas vizinhas",
            "stmt": "A paralaxe anual $p$ de uma estrela (em segundos de arco) é inversamente proporcional à sua distância $d$ (em parsecs): $p = \\frac{1}{d}$.\n\nSe a estrela $\\alpha$ exibe paralaxe $p_\\alpha = 0{,}40''$ e a estrela $\\beta$ encontra-se exatamente ao dobro da distância de $\\alpha$, qual é a paralaxe $p_\\beta$ medida para a estrela $\\beta$?",
            "opts": opt("$0{,}20''$", "$0{,}10''$", "$0{,}40''$", "$0{,}80''$", "$1{,}60''$"),
            "ans": "A",
            "hint": "Como $p$ é inversamente proporcional a $d$, multiplicar a distância por $2$ divide a paralaxe por $2$.",
            "sol": "Sendo $d_\\beta = 2 d_\\alpha$:\n\n$$p_\\beta = \\frac{1}{2 d_\\alpha} = \\frac{p_\\alpha}{2} = \\frac{0{,}40''}{2} = 0{,}20''$$\n\nAlternativa correta: A.",
            "proof": "from fractions import Fraction\npb = Fraction(40, 100) / 2\nRESULT = f'{float(pb):.2f}'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({RESULT, '0.10', '0.40', '0.80', '1.60'}) == 5\n",
            "exp": "0.20",
        },
        # 03 - Nível 4 | astronomia-ensino-medio | lei-de-hubble | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q06",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "lei-de-hubble",
            "skill": "Interpretação da ausência de centro privilegiado na expansão cosmológica.",
            "mech": "Analogia do pão de passas / superfície de balão: qualquer observador em qualquer galáxia vê todas as demais se afastando.",
            "given": "Descoberta de que quase todas as galáxias distantes afastam-se da Via Láctea.",
            "asked": "O que um astrônomo situado em outra galáxia distante observaria ao medir a Via Láctea e suas vizinhas.",
            "inv": "Princípio Cosmológico na expansão do espaço-tempo.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "princípio cosmológico e expansão isotrópica do Universo",
            "title": "A Via Láctea está no centro da expansão do Universo?",
            "stmt": "Observações extragalácticas mostram que quanto mais distante está uma galáxia da Via Láctea, mais depressa ela parece se afastar de nós. Um estudante concluiu apressadamente que a Via Láctea ocuparia o \"centro único\" da expansão cósmica.\n\nDe acordo com a cosmologia moderna (Princípio Cosmológico), o que observaria um astrônomo vivendo em uma galáxia distante a $100\\text{ Mpc}$ daqui?",
            "opts": opt(
                "Veria todas as galáxias do Universo se aproximando dele em alta velocidade",
                "Veria a Via Láctea completamente parada e todas as outras girando ao redor dela",
                "Veria a Via Láctea e todas as demais galáxias distantes se afastando dele segundo a mesma lei linear, pois a expansão ocorre uniformemente em todo o espaço sem um centro privilegiado",
                "Não conseguiria ver nenhuma outra galáxia por estar fora do espaço",
                "Veria metade do Universo se expandindo e metade encolhendo",
            ),
            "ans": "C",
            "hint": "Imagine pontos desenhados na superfície de um balão sendo inflado: quando o balão cresce, todo ponto vê todos os outros se afastando de si.",
            "sol": "A expansão cósmica ocorre no próprio tecido espacial de modo homogêneo e isotrópico. Assim, **não existe um centro privilegiado**: qualquer observador em qualquer galáxia vê todas as outras galáxias distantes se afastando segundo a mesma lei de Hubble.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'sem_centro_privilegiado'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "sem_centro_privilegiado",
        },
        # 04 - Nível 4 | astronomia-ensino-medio | ondas-espectro-eletromagnetico-doppler | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q07",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "ondas-espectro-eletromagnetico-doppler",
            "skill": "Transparência atmosférica (janelas óptica e de rádio) vs necessidade de observatórios orbitais para raios X e gama.",
            "mech": "Atmosfera terrestre bloqueia raios gama e raios X, exigindo telescópios espaciais como Chandra e Fermi.",
            "given": "Esquema das janelas atmosféricas no espectro eletromagnético.",
            "asked": "Faixas do espectro que atravessam livremente a atmosfera permitindo grandes observatórios construídos no solo.",
            "inv": "Planejamento de observatório astronômico em solo versus em órbita.",
            "fig": ("oba-b7-04-janelas-atmosfericas.svg", "Esquema mostrando janelas atmosféricas abertas no visível e rádio e bloqueio em raios gama e raios X.", "Transparência da atmosfera terrestre nas faixas do espectro eletromagnético."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "janelas atmosféricas para astronomia óptica e radioastronomia",
            "title": "Janelas atmosféricas para observatórios astronômicos no solo",
            "stmt": "A atmosfera terrestre funciona como um filtro seletivo para a radiação vinda do espaço, conforme ilustrado no esquema das janelas atmosféricas.\n\nQuais duas grandes faixas do espectro eletromagnético atravessam quase livremente a atmosfera até a superfície, permitindo construir grandes observatórios diretamente no solo?",
            "opts": opt(
                "Raios gama e raios X duros",
                "Ultravioleta extremo e raios gama",
                "Raios X moles e micro-ondas milimétricas de alta absorção",
                "Apenas raios cósmicos e raios X",
                "Luz visível (janela óptica) e grande parte das ondas de rádio (janela de rádio)",
            ),
            "ans": "E",
            "hint": "Pense nos dois tipos clássicos de observatórios construídos na superfície da Terra: telescópios ópticos em montanhas e grandes antenas de radiotelescópios.",
            "sol": "A atmosfera apresenta duas amplas janelas transparentes: a **janela óptica (luz visível)** e a **janela de rádio**. Já radiações de altíssima energia (raios gama e raios X) são totalmente absorvidas na alta atmosfera, exigindo observatórios espaciais.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'visivel_e_radio'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "visivel_e_radio",
        },
        # 05 - Nível 4 | astronomia-ensino-medio | calor-magnetismo-manchas-solares | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q08",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "calor-magnetismo-manchas-solares",
            "skill": "Impactos tecnológicos de tempestades geomagnéticas solares sobre infraestrutura terrestre e espacial.",
            "mech": "Ejeções de massa coronal induzem correntes geomagnéticas em redes elétricas e perturbam satélites e GPS.",
            "given": "Alerta de clima espacial após ejeção de massa coronal (CME) direcionada à Terra.",
            "asked": "Sistema tecnológico vulnerável a tempestades geomagnéticas intensas.",
            "inv": "Monitoramento operacional de clima espacial por agências de telecomunicações.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "efeitos de tempestades geomagnéticas em satélites e redes elétricas",
            "title": "Riscos tecnológicos das tempestades geomagnéticas solares",
            "stmt": "Centros de previsão de clima espacial monitoram o Sol 24 horas por dia em busca de **ejeções de massa coronal (CMEs)** voltadas para a Terra, capazes de desencadear fortes tempestades geomagnéticas.\n\nQual conjunto de sistemas tecnológicos está diretamente sujeito a falhas ou perturbações durante uma tempestade geomagnética severa?",
            "opts": opt(
                "Apenas relógios de areia e bússolas de madeira sem agulha",
                "Satélites em órbita, sinais de navegação GPS, comunicações de rádio de alta frequência e redes elétricas de longa distância",
                "Somente submarinos estacionados em fossas abissais",
                "Exclusivamente a rotação dos pneus de automóveis mecânicos",
                "Apenas os motores a vapor de museus ferroviários",
            ),
            "ans": "B",
            "hint": "Variações rápidas do campo magnético terrestre induzem correntes elétricas em linhas longas de transmissão e perturbam a ionosfera e eletrônica de satélites.",
            "sol": "Tempestades geomagnéticas perturbam a **ionosfera** (afetando rádio HF e precisão do **GPS**), danificam eletrônica e aumentam o arrasto de **satélites** em órbita baixa, além de induzirem correntes perigosas em **linhas de transmissão elétrica**.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'satelites_GPS_radio_redes_eletricas'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "satelites_GPS_radio_redes_eletricas",
        },
        # 06 - Nível 4 | astronomia-ensino-medio | evolucao-estelar-estagios-finais | Key C
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q09",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "evolucao-estelar-estagios-finais",
            "skill": "Relação inversa entre massa estelar e tempo de vida na Sequência Principal.",
            "mech": "Estrelas muito massivas consomem seu hidrogênio em taxa muito maior (L ~ M^3.5), vivendo milhões de anos, enquanto anãs vermelhas vivem trilhões.",
            "given": "Comparação entre estrela azul supermassiva (20 M_sol) e anã vermelha (0,3 M_sol).",
            "asked": "Qual das duas permanece muito menos tempo na Sequência Principal e por quê.",
            "inv": "Comparação de longevidade estelar no diagrama HR.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "longevidade estelar versus massa inicial na Sequência Principal",
            "title": "Por que estrelas gigantes azuis vivem muito menos que anãs vermelhas",
            "stmt": "Considere duas estrelas recém-formadas na Sequência Principal: uma estrela azul muito massiva ($20\\,M_\\odot$) e uma pequena anã vermelha ($0{,}3\\,M_\\odot$).\n\nQual delas esgota seu combustível nuclear muito mais depressa e qual é a razão física?",
            "opts": opt(
                "A anã vermelha, pois por ter menos massa queima hidrogênio em apenas 10 milhões de anos",
                "Ambas vivem exatamente os mesmos 10 bilhões de anos do Sol",
                "A estrela azul massiva, pois sua pressão e temperatura centrais extremas fazem com que ela consuma hidrogênio a uma taxa desproporcionalmente maior (luminosidade altíssima)",
                "A anã vermelha, pois estrelas frias explodem em supernova logo ao nascer",
                "Nenhuma das duas gasta hidrogênio durante a Sequência Principal",
            ),
            "ans": "C",
            "hint": "Embora a estrela massiva tenha mais combustível, ela \"queima\" esse combustível milhares ou milhões de vezes mais depressa!",
            "sol": "Na Sequência Principal, a luminosidade cresce muito mais depressa que a massa ($L \\propto M^{3{,}5}$), logo o tempo de vida cai como $t \\propto M/L \\propto M^{-2{,}5}$. Estrelas azuis massivas vivem apenas alguns **milhões de anos**, enquanto anãs vermelhas podem viver **trilhões de anos**.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'azul_massiva_queima_muito_mais_rapido'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "azul_massiva_queima_muito_mais_rapido",
        },
        # 07 - Nível 4 | astronomia-ensino-medio | origem-sistema-solar-universo | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q10",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "origem-sistema-solar-universo",
            "skill": "Hipótese do Grande Impacto (Theia) para a origem da Lua.",
            "mech": "Colisão oblíqua de um protoplaneta do tamanho de Marte com a Terra primitiva ejetou material do manto que se agregou formando a Lua.",
            "given": "Semelhança isotópica entre rochas lunares trazidas pela Apollo e o manto terrestre, mas núcleo metálico lunar pequeno.",
            "asked": "Teoria científica mais aceita atualmente para a formação da Lua.",
            "inv": "Análise geoquímica de rochas lunares das missões Apollo.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "hipótese do Grande Impacto na formação da Lua",
            "title": "A origem da Lua segundo as rochas trazidas pelas missões Apollo",
            "stmt": "Análises laboratoriais das rochas trazidas da Lua pelas missões Apollo revelaram que a crosta lunar possui composição isotópica de oxigênio praticamente idêntica à do manto da Terra, porém a Lua apresenta um núcleo metálico proporcionalmente muito pequeno.\n\nQual modelo científico explica melhor esse conjunto de evidências?",
            "opts": opt(
                "A Lua foi construída artificialmente por cometas de gelo há 1 milhão de anos",
                "A Lua desprendia-se todos os séculos dos anéis de Saturno",
                "A Lua surgiu de uma explosão vulcânica no fundo do Oceano Atlântico",
                "A Lua é um antigo planeta gasoso que perdeu hidrogênio ao passar perto de Vênus",
                "A Hipótese do Grande Impacto: a colisão oblíqua de um protoplaneta do tamanho de Marte (Theia) com a Terra primitiva ejetou detritos do manto em órbita que se aglutinaram formando a Lua",
            ),
            "ans": "E",
            "hint": "Uma colisão gigantesca no início da história do Sistema Solar arrancou principalmente material das camadas externas rochosas (manto), pobres em ferro.",
            "sol": "A **Hipótese do Grande Impacto** propõe que um protoplaneta (denominado *Theia*) colidiu obliquamente com a proto-Terra há cerca de $4{,}5$ bilhões de anos, lançando em órbita um disco de detritos principalmente do manto terrestre — explicando tanto a semelhança isotópica quanto o núcleo metálico reduzido da Lua.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Grande_Impacto_Theia'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Grande_Impacto_Theia",
        },
        # 08 - Nível 4 | astronautica-ensino-medio | corrida-espacial-guerra-fria | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q11",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "corrida-espacial-guerra-fria",
            "skill": "Papel decisivo da missão Apollo 8 (dezembro de 1968) na primeira órbita lunar tripulada.",
            "mech": "Apollo 8 levou humanos pela primeira vez para fora da órbita terrestre e registrou a foto 'Earthrise'.",
            "given": "Foto icônica 'Nascer da Terra' (Earthrise) sobre o horizonte lunar em dezembro de 1968.",
            "asked": "Qual missão espacial realizou pela primeira vez uma viagem tripulada até a órbita da Lua.",
            "inv": "História das missões preparatórias do programa Apollo.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "primeira órbita lunar tripulada pela missão Apollo 8",
            "title": "A primeira missão tripulada a orbitar a Lua e a foto Earthrise",
            "stmt": "Em dezembro de 1968 — sete meses antes do primeiro pouso lunar — três astronautas tornaram-se os primeiros seres humanos a deixar a órbita terrestre, entrar em órbita da Lua e fotografar a célebre imagem do \"Nascer da Terra\" (*Earthrise*) surgindo sobre o horizonte lunar.\n\nQual missão espacial realizou esse feito histórico?",
            "opts": opt("Apollo 1", "Apollo 8", "Apollo 13", "Gemini 4", "Vostok 1"),
            "ans": "B",
            "hint": "Essa missão ocorreu no Natal de 1968, três números antes da Apollo 11.",
            "sol": "A missão **Apollo 8** (Frank Borman, Jim Lovell e William Anders) realizou a primeira viagem tripulada até a órbita lunar em dezembro de 1968, testando a navegação translunar e registrando a icônica fotografia *Earthrise*.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Apollo_8'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Apollo_8",
        },
        # 09 - Nível 4 | astronautica-ensino-medio | comunicacao-de-astronautas | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q12",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "comunicacao-de-astronautas",
            "skill": "Uso de antenas parabólicas de alto ganho para concentrar sinais fracos de espaço profundo.",
            "mech": "Reflexão parabólica direciona ondas eletromagnéticas ao foco, compensando a atenuação 1/d^2.",
            "given": "Sonda Voyager 1 transmitindo com apenas ~20 W a mais de 24 bilhões de km.",
            "asked": "Função geométrica das grandes antenas parabólicas usadas na recepção desses sinais.",
            "inv": "Engenharia de recepção de sinais ultratênues da sonda Voyager 1.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "recepção de sinais fracos da Voyager 1 por antenas parabólicas",
            "title": "Como captamos sinais de 20 watts da Voyager 1 a bilhões de km",
            "stmt": "A sonda **Voyager 1**, já no espaço interestelar a mais de $24\\text{ bilhões de km}$, transmite seus dados para a Terra com uma potência de rádio de apenas cerca de $20\\text{ watts}$ (menos que uma lâmpada comum). Para captar esse sinal minúsculo, usam-se antenas parabólicas gigantes de até $70\\text{ metros}$ de diâmetro.\n\nQual é o princípio geométrico fundamental de uma antena parabólica?",
            "opts": opt(
                "Coletar ondas paralelas sobre uma grande área e refleti-las todas para um único ponto (o foco da parábola), onde fica o receptor de alto ganho",
                "Transformar ondas de rádio em ondas sonoras antes que cheguem à atmosfera",
                "Acelerar as ondas de rádio acima da velocidade da luz",
                "Atrair gravitacionalmente os fótons de rádio emitidos pela sonda",
                "Girar a 1 000 rpm para gerar energia elétrica própria",
            ),
            "ans": "A",
            "hint": "Qual propriedade geométrica clássica um espelho ou prato com perfil parabólico tem em relação a raios paralelos ao seu eixo?",
            "sol": "Pela propriedade refletora da parábola, ondas eletromagnéticas paralelas que incidem sobre a grande área coletora do prato são refletidas e concentradas exatamente no **foco**, amplificando drasticamente o sinal recebido (alto ganho).\n\nAlternativa correta: A.",
            "proof": "RESULT = 'concentracao_no_foco_parabola'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "concentracao_no_foco_parabola",
        },
        # 10 - Nível 4 | astronautica-ensino-medio | velocidades-espaciais-escape | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q13",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "velocidades-espaciais-escape",
            "skill": "Mecanismo físico da manobra de assistência gravitacional (estilingue gravitacional).",
            "mech": "Sonda troca momento com planeta em movimento orbital em torno do Sol, ganhando energia cinética heliocêntrica sem gastar propelente.",
            "given": "Esquema de sonda passando próxima a Júpiter e saindo com velocidade maior em relação ao Sol.",
            "asked": "Origem da energia cinética extra adquirida pela sonda na assistência gravitacional.",
            "inv": "Planejamento de trajetória interplanetária para os planetas exteriores.",
            "fig": ("oba-b7-10-estilingue-gravitacional.svg", "Sonda passando próxima a Júpiter em movimento para acelerar na direção de saída (assistência gravitacional).", "Manobra de assistência gravitacional em torno de Júpiter."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "manobra de assistência gravitacional em missões ao espaço profundo",
            "title": "De onde vem a energia na assistência gravitacional",
            "stmt": "Missões ao espaço profundo, como Voyager, Cassini e Juno, utilizam a manobra de **assistência gravitacional** (ou \"estilingue gravitacional\", ilustrada) passando bem perto de planetas massivos como Júpiter para ganhar rapidez heliocêntrica sem gastar propelente.\n\nDe acordo com a conservação de energia e momento, de onde provém a energia cinética extra ganha pela sonda?",
            "opts": opt(
                "É criada do nada dentro do campo gravitacional estático do planeta",
                "Vem da luz refletida pelas luas galileanas",
                "É gerada pelo atrito da sonda com os anéis de poeira",
                "É transferida da energia cinética orbital do próprio planeta em torno do Sol (causando uma desaceleração imperceptivelmente minúscula no planeta)",
                "Vem da fusão nuclear temporária nos painéis solares da sonda",
            ),
            "ans": "D",
            "hint": "Pense em uma bola de tênis quicando na frente de um trem em movimento: a bola sai muito mais rápida roubando uma fração minúscula do movimento do trem!",
            "sol": "Na assistência gravitacional, a sonda interage gravitacionalmente com um **planeta em movimento orbital ao redor do Sol**, roubando uma fração infinitesimal da imensa energia cinética orbital do planeta (cuja velocidade muda menos de um bilionésimo de milímetro por segundo!).\n\nAlternativa correta: D.",
            "proof": "RESULT = 'energia_orbital_planeta'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "energia_orbital_planeta",
        },
        # 11 - Nível 4 | astronautica-ensino-medio | tipos-de-orbita-controle-orbital | Key B
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q14",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "tipos-de-orbita-controle-orbital",
            "skill": "Controle de atitude de satélites sem gasto de propelente usando rodas de reação.",
            "mech": "Conservação do momento angular interno: girar um volante para um lado faz o satélite girar para o lado oposto.",
            "given": "Telescópio espacial precisando girar alguns graus para apontar para outra estrela sem gastar combustível.",
            "asked": "Princípio físico utilizado pelas rodas de reação internas.",
            "inv": "Sistema de controle de atitude (ADCS) em telescópios espaciais.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "controle de atitude por rodas de reação em satélites",
            "title": "Como telescópios espaciais giram sem gastar combustível",
            "stmt": "Para apontar seus espelhos com precisão extrema para diferentes estrelas sem esgotar tanques de gás propulsor, telescópios espaciais como o Hubble utilizam **rodas de reação** — discos metálicos giratórios movidos por eletricidade dos painéis solares no interior do satélite.\n\nQual princípio físico permite que o telescópio gire em uma direção quando a roda interna acelera na direção oposta?",
            "opts": opt(
                "Atrito aerodinâmico com a atmosfera espacial",
                "Conservação do momento angular do sistema isolado (satélite + roda)",
                "Empuxo hidrostático de Arquimedes no vácuo",
                "Refração da luz estelar nos espelhos internos",
                "Atração magnética exercida pela Lua",
            ),
            "ans": "B",
            "hint": "É o mesmo efeito que acontece quando você está sentado em uma cadeira giratória sem encostar os pés no chão e gira uma roda de bicicleta para um lado!",
            "sol": "Sem torques externos, o momento angular total do sistema (satélite + roda de reação) conserva-se. Ao acelerar a roda elétrica em um sentido, o corpo do satélite gira exatamente no sentido contrário por **conservação do momento angular**.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'conservacao_momento_angular'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "conservacao_momento_angular",
        },
        # 12 - Nível 4 | astronautica-ensino-medio | reentrada-atmosferica | Key D
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q15",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "reentrada-atmosferica",
            "skill": "Funcionamento da proteção térmica ablativa em escudos de reentrada.",
            "mech": "Camada ablativa carboniza e vaporiza de forma controlada, levando embora calor e afastando gases quentes da cápsula.",
            "given": "Escudo térmico ablativo usado nas cápsulas Apollo, Dragon e Orion.",
            "asked": "Como o material ablativo protege a estrutura interna da cápsula durante a reentrada.",
            "inv": "Engenharia de materiais térmicos ablativos na astronáutica.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "mecanismo de proteção térmica ablativa em cápsulas",
            "title": "Como funciona um escudo térmico ablativo na reentrada",
            "stmt": "Cápsulas espaciais que reentram na atmosfera a velocidades altíssimas (como Apollo, Crew Dragon e Orion) utilizam escudos térmicos **ablativos** feitos de resinas e compósitos fenólicos especiais.\n\nQual é o mecanismo de funcionamento de um escudo térmico ablativo?",
            "opts": opt(
                "Congela instantaneamente o ar externo transformando-o em gelo seco",
                "Conduz todo o calor externo diretamente para a cabine dos astronautas",
                "Usa hélices metálicas giratórias para soprar o calor para longe",
                "Absorve calor intenso enquanto sua camada superficial carboniza e vaporiza controladamente, dissipando energia térmica para o fluxo externo sem deixar o calor atingir a estrutura interna",
                "Reflete 100% da gravidade terrestre para diminuir o peso da cápsula",
            ),
            "ans": "D",
            "hint": "O termo \"ablação\" refere-se à remoção/queima controlada de camadas superficiais que consomem calor ao mudar de fase e carregam esse calor para fora.",
            "sol": "No escudo **ablativo**, a superfície externa é projetada para **carbonizar e vaporizar lentamente**, absorvendo enormes quantidades de calor latente e formando uma camada gasosa protetora que afasta o plasma quente da estrutura da cápsula.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'carbonizacao_vaporizacao_controlada'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "carbonizacao_vaporizacao_controlada",
        },
        # 13 - Nível 4 | astronautica-ensino-medio | proporcao-combustivel-propelente | Key E
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q16",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "proporcao-combustivel-propelente",
            "skill": "Aplicação da 2ª Lei de Newton na decolagem vertical de um foguete (empuxo > peso).",
            "mech": "Aceleração inicial a = (E - P)/m = (E - m*g)/m.",
            "given": "Foguete de massa 200 t (2 x 10^5 kg) com empuxo inicial E = 3,0 x 10^6 N e g = 10 m/s^2.",
            "asked": "Aceleração vertical inicial logo ao deixar a plataforma, em m/s^2.",
            "inv": "Cálculo da aceleração inicial de lançamento de veículo orbital.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "cálculo da aceleração vertical inicial de um foguete na decolagem",
            "title": "Aceleração inicial de um foguete na plataforma de lançamento",
            "stmt": "No instante exato da decolagem vertical, um foguete tem massa total $m = 2{,}0 \\times 10^5\\text{ kg}$ e seus motores geram um empuxo vertical para cima igual a $E = 3{,}0 \\times 10^6\\text{ N}$.\n\nAdotando $g = 10\\text{ m/s}^2$ e desprezando o arrasto inicial do ar, qual é a aceleração vertical para cima desse foguete ao sair da plataforma?",
            "opts": opt("$1{,}5\\text{ m/s}^2$", "$2{,}5\\text{ m/s}^2$", "$10\\text{ m/s}^2$", "$15\\text{ m/s}^2$", "$5{,}0\\text{ m/s}^2$"),
            "ans": "E",
            "hint": "Calcule primeiro o peso $P = m \\cdot g = 2{,}0 \\times 10^6\\text{ N}$, depois a força resultante $F_R = E - P$ e divida pela massa $m$.",
            "sol": "O peso inicial do foguete vale $P = m g = (2{,}0 \\times 10^5) \\cdot 10 = 2{,}0 \\times 10^6\\text{ N}$.\n\nA força resultante vertical para cima é $F_R = E - P = 3{,}0 \\times 10^6 - 2{,}0 \\times 10^6 = 1{,}0 \\times 10^6\\text{ N}$. Logo:\n\n$$a = \\frac{F_R}{m} = \\frac{1{,}0 \\times 10^6}{2{,}0 \\times 10^5} = 5{,}0\\text{ m/s}^2$$\n\nAlternativa correta: E.",
            "proof": "m = 200000\nE = 3000000\nP = m * 10\na = (E - P) / m\nRESULT = f'{a:.1f}'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'1.5', '2.5', '10.0', '15.0', RESULT}) == 5\n",
            "exp": "5.0",
        },
        # 14 - Nível 4 | astronautica-ensino-medio | satelites-iss-telescopios-espaciais | Key A
        {
            "ref": "oba:2022:Fase Única:Nível 4:Q17",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "satelites-iss-telescopios-espaciais",
            "skill": "Princípio da trilateração e uso de relógios atômicos no sistema GPS/GNSS.",
            "mech": "Receptor mede tempos de chegada de sinais de pelo menos 4 satélites com relógios atômicos precisos para determinar (x, y, z, t).",
            "given": "Funcionamento dos satélites de navegação global (GPS, Galileo, GLONASS).",
            "asked": "Por que satélites de GPS carregam relógios atômicos de altíssima precisão.",
            "inv": "Física da navegação por satélite (GPS) no celular.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "relógios atômicos e trilateração na constelação GPS",
            "title": "Por que satélites de GPS carregam relógios atômicos",
            "stmt": "Para determinar sua posição com precisão de poucos metros, o receptor GPS de um celular mede o tempo exato que sinais de rádio levam para viajar desde pelo menos quatro satélites até o aparelho. Cada satélite GPS carrega a bordo múltiplos **relógios atômicos**.\n\nPor que essa precisão temporal extrema (da ordem de nanossegundos) é indispensável no GPS?",
            "opts": opt(
                "Porque sinais de rádio propagam-se à rapidez luminosa (~30 cm por nanossegundo), de modo que um erro de apenas 1 microssegundo geraria um desvio de cerca de 300 metros na posição",
                "Para impedir que os satélites GPS caiam na órbita da Lua",
                "Para ajustar automaticamente o horário de verão nos relógios de pulso",
                "Porque sinais de GPS viajam mais devagar que o som na atmosfera",
                "Para aquecer as antenas dos celulares em dias frios",
            ),
            "ans": "A",
            "hint": "Multiplique $c = 3 \\times 10^8\\text{ m/s}$ por $1\\text{ microssegundo}$ ($10^{-6}\\text{ s}$): mesmo um erro minúsculo no tempo gera centenas de metros de erro na distância!",
            "sol": "Como a distância é obtida por $d = c \\cdot \\Delta t$ e a luz percorre $300\\text{ metros}$ em apenas $1\\text{ microssegundo}$ ($10^{-6}\\text{ s}$), sincronização por **relógios atômicos** (incluindo correções relativísticas!) é obrigatória para a precisão métrica do GPS.\n\nAlternativa correta: A.",
            "proof": "err_m = int(3e8 * 1e-6)\nRESULT = f'{err_m}m'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "300m",
        },
        # 15 - Nível 2 | astronomia-base | forma-e-atmosfera-da-terra | Key C
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q01",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Espalhamento de Rayleigh explicando a cor azul do céu diurno terrestre.",
            "mech": "Moléculas da atmosfera espalham mais fortemente a luz azul do espectro solar em todas as direções.",
            "given": "Contraste entre céu azul na Terra durante o dia e céu completamente preto na Lua mesmo sob Sol forte.",
            "asked": "Por que o céu da Lua é negro mesmo de dia enquanto o da Terra é azul.",
            "inv": "Comparação entre fotografias diurnas na Terra e nas missões Apollo na Lua.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação da cor do céu diurno na Terra e na Lua",
            "title": "Por que o céu da Lua é preto mesmo em pleno dia",
            "stmt": "Nas fotografias tiradas pelos astronautas caminhando sobre o solo lunar sob luz solar direta, o céu aparece completamente preto — diferente do céu azul que vemos na Terra.\n\nQual é a explicação para essa diferença?",
            "opts": opt(
                "Na Lua o Sol só emite luz preta durante o dia",
                "Os astronautas usavam óculos que pintavam o céu de preto",
                "A Terra possui camada gasosa que espalha a luz azul do Sol em todas as direções, enquanto nosso satélite natural carece de atmosfera para espalhar a radiação solar",
                "A Lua fica longe demais do Sol para receber luz visível",
                "O solo lunar absorve toda a cor azul do Universo",
            ),
            "ans": "C",
            "hint": "Sem ar acima do chão lunar, os raios solares não encontram moléculas gasosas para espalhar a luz azul pelo céu.",
            "sol": "Na Terra, as moléculas da **atmosfera** espalham preferencialmente a componente azul da luz solar (espalhamento de Rayleigh), iluminando o céu diurno de azul. Na Lua, sem atmosfera, não há espalhamento e o céu permanece **negro** mesmo sob luz solar direta.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'atmosfera_espalha_luz_azul'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "atmosfera_espalha_luz_azul",
        },
        # 16 - Nível 2 | astronomia-base | rotacao-polos-equador-dia-noite | Key E
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q02",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Diferença de velocidade de rotação entre planetas: Júpiter gira em ~10 horas.",
            "mech": "Dia planetário depende do período de rotação de cada planeta em torno de seu próprio eixo.",
            "given": "Comparação entre duração do dia na Terra (24 h) e em Júpiter (~10 h).",
            "asked": "Quantas voltas completas Júpiter dá em torno de si mesmo em 40 horas.",
            "inv": "Comparação da duração dos dias entre planetas do Sistema Solar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação da rotação rápida de Júpiter com a da Terra",
            "title": "O dia ultrarrápido no gigante gasoso Júpiter",
            "stmt": "Apesar de ser o mais colossal gigante gasoso que conhecemos em nossa vizinhança planetária, **Júpiter** tem a rotação mais rápida entre todos os oito planetas: um dia jupiteriano (um giro completo sobre o próprio eixo) dura apenas cerca de $10\\text{ horas}$.\n\nEm um intervalo de $40\\text{ horas}$, quantas voltas completas de rotação Júpiter executa?",
            "opts": opt("$1$ volta", "$2$ voltas", "$3$ voltas", "$10$ voltas", "$4$ voltas"),
            "ans": "E",
            "hint": "Divida $40\\text{ horas}$ pela duração de uma rotação de Júpiter ($10\\text{ horas}$).",
            "sol": "Dividindo o tempo total pelo período de rotação de Júpiter:\n\n$$N = \\frac{40\\text{ h}}{10\\text{ h/volta}} = 4\\text{ voltas completas}$$\n\nAlternativa correta: E.",
            "proof": "n = 40 // 10\nRESULT = str(n)\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({1, 2, 3, 10, n}) == 5\n",
            "exp": "4",
        },
        # 17 - Nível 2 | astronomia-base | translacao-ano-estacoes | Key C
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q03",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Comparação de duração do ano (translação) entre Terra e Marte (~687 dias).",
            "mech": "Marte orbita mais distante do Sol que a Terra, logo seu ano dura quase o dobro do ano terrestre.",
            "given": "Ano marciano de aproximadamente 687 dias terrestres (quase 2 anos terrestres).",
            "asked": "Quantos aniversários marcianos completos uma criança de 10 anos terrestres teria completado em Marte.",
            "inv": "Cálculo divertido da 'idade em Marte' em atividade de astronomia.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo da idade em anos marcianos",
            "title": "Quantos anos marcianos você teria com 10 anos na Terra",
            "stmt": "Enquanto o ano terrestre conta aproximadamente $365\\text{ dias}$, o ano marciano estende-se por $687\\text{ dias}$ terrestres (quase $1{,}9\\text{ ano}$ terrestre).\n\nSe um estudante acaba de completar $10\\text{ anos}$ terrestres, aproximadamente quantos anos marcianos completos ele já viveu?",
            "opts": opt("$1$ ano marciano", "$2$ anos marcianos", "$5$ anos marcianos", "$10$ anos marcianos", "$19$ anos marcianos"),
            "ans": "C",
            "hint": "Divida $10 \\cdot 365 = 3\\,650\\text{ dias}$ por $687\\text{ dias}$ (ou $10$ por $1{,}9$).",
            "sol": "Em $10\\text{ anos}$ terrestres há cerca de $3\\,650\\text{ dias}$. Dividindo pelo ano marciano:\n\n$$\\frac{3\\,650}{687} \\approx 5{,}3\\text{ anos marcianos}$$\n\nPortanto, ele completou aproximadamente **$5$ anos marcianos**.\n\nAlternativa correta: C.",
            "proof": "yrs = (10 * 365) // 687\nRESULT = str(yrs)\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = len({1, 2, yrs, 10, 19}) == 5\n",
            "exp": "5",
        },
        # 18 - Nível 2 | astronomia-base | fases-da-lua-meses-eclipses | Key B
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q04",
            "level": "Nível 2", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Visibilidade diurna da Lua no céu (a Lua também pode ser vista durante o dia!).",
            "mech": "Dependendo da fase (Crescente à tarde, Minguante pela manhã), a Lua brilha acima do horizonte em pleno dia.",
            "given": "Crianças observando a Lua branca visível no céu azul às 15h da tarde.",
            "asked": "Explicação correta para a Lua ser visível durante o dia.",
            "inv": "Observação diurna da Lua no pátio escolar durante o recreio.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação da Lua no céu azul durante a tarde",
            "title": "É possível enxergar a Lua em pleno céu azul de dia?",
            "stmt": "Durante o recreio das $15\\text{ h}$, alunos olharam para o céu azul sem nuvens e ficaram surpresos ao ver a Lua brilhando claramente bem antes do pôr do Sol.\n\nQual afirmação explica corretamente por que podemos ver a Lua durante o dia?",
            "opts": opt(
                "Isso só acontece durante um eclipse solar total",
                "A Lua está acima do horizonte durante parte do dia na maioria de suas fases e reflete luz solar suficiente para se destacar contra o céu azul",
                "A Lua só aparece de dia quando a Terra para de girar",
                "Trata-se sempre de um balão meteorológico confundido com a Lua",
                "A Lua acende uma luz interna azulada apenas à tarde",
            ),
            "ans": "B",
            "hint": "Na fase Crescente, a Lua nasce perto do meio-dia e fica visível toda a tarde; na Minguante, fica visível toda a manhã!",
            "sol": "A Lua orbita a Terra continuamente e passa cerca de metade do tempo acima do horizonte durante horas diurnas (por exemplo, à tarde na fase Crescente e de manhã na fase Minguante), refletindo bastante luz solar para ser vista facilmente a olho nu de dia.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Lua_visivel_de_dia_refletindo_Sol'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Lua_visivel_de_dia_refletindo_Sol",
        },
        # 19 - Nível 2 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key D
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q05",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Localização do Cinturão Principal de Asteroides entre Marte e Júpiter.",
            "mech": "Região povoada por milhões de corpos rochosos (incluindo o planeta anão Ceres) entre Marte e Júpiter.",
            "given": "Mapa esquemático das órbitas planetárias do Sistema Solar.",
            "asked": "Entre quais dois planetas encontra-se o Cinturão Principal de Asteroides.",
            "inv": "Exploração de asteroides no Sistema Solar intermediário.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "localização do Cinturão Principal de Asteroides",
            "title": "Onde fica o Cinturão Principal de Asteroides",
            "stmt": "Além dos oito planetas, nosso Sistema Solar abriga milhões de corpos rochosos remanescentes de sua formação, concentrados majoritariamente no chamado **Cinturão Principal de Asteroides** (onde também orbita o planeta anão Ceres).\n\nEntre as órbitas de quais dois planetas localiza-se esse cinturão?",
            "opts": opt(
                "Entre Mercúrio e Vênus",
                "Entre Vênus e a Terra",
                "Entre a Terra e Marte",
                "Entre Marte e Júpiter",
                "Entre Saturno e Urano",
            ),
            "ans": "D",
            "hint": "Esse cinturão marca exatamente a fronteira entre o último planeta rochoso e o primeiro gigante gasoso.",
            "sol": "O **Cinturão Principal de Asteroides** situa-se entre as órbitas de **Marte** e **Júpiter**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'Marte_e_Jupiter'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "Marte_e_Jupiter",
        },
        # 20 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key A
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q06",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Diferença entre rover (veículo com rodas) e orbitador (satélite em torno de outro astro).",
            "mech": "Rovers deslocam-se sobre o solo coletando amostras; orbitadores mapeiam o planeta a partir da órbita.",
            "given": "Comparação entre veículos robóticos enviados a Marte.",
            "asked": "Denominação correta de um robô espacial equipado com rodas para percorrer o solo de outro planeta.",
            "inv": "Estudo dos veículos robóticos de exploração planetária.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "função de rovers robóticos na exploração de solo planetário",
            "title": "O robô com rodas que explora o solo de outros mundos",
            "stmt": "Para investigar rochas, perfurar o solo e percorrer quilômetros pela superfície de Marte ou da Lua sem precisar levar astronautas, engenheiros constroem veículos robóticos motorizados sobre rodas, como o *Opportunity* e o *Yutu-2*.\n\nComo é denominado esse tipo específico de veículo espacial de exploração de superfície?",
            "opts": opt("Rover (jipe robótico)", "Estação geoestacionária", "Telescópio refrator", "Foguete de sondagem", "Cápsula submarina"),
            "ans": "A",
            "hint": "O nome em inglês (amplamente adotado na astronáutica) significa \"explorador/errante\" e designa jipes robóticos planetários.",
            "sol": "Veículos robóticos com rodas projetados para se locomover sobre a superfície de planetas ou luas são chamados de **rovers**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'Rover'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "Rover",
        },
        # 21 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key A
        {
            "ref": "oba:2021:Fase Única:Nível 2:Q07",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Importância da base de lançamento segura sobre o oceano ou áreas desabitadas.",
            "mech": "Lançamentos rumo ao oceano protegem populações contra eventual queda de estágios descartados ou falhas.",
            "given": "Localização litorânea de bases como Alcântara (MA), Cabo Canaveral (EUA) e Kourou (Guiana Francesa).",
            "asked": "Motivo de segurança para lançar foguetes com trajetória inicial sobre o oceano.",
            "inv": "Planejamento de segurança de voo em bases espaciais costeiras.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "segurança de voo em bases espaciais litorâneas",
            "title": "Por que bases espaciais costumam ficar perto do litoral",
            "stmt": "Grandes bases de lançamento espacial — como Alcântara (Brasil), Kourou (Guiana Francesa) e Cabo Canaveral (EUA) — foram construídas na costa litorânea com o oceano aberto voltado para o leste.\n\nQue razão de **segurança operacional** justifica essa localização geográfica?",
            "opts": opt(
                "Garantir que estágios descartados ou eventuais destroços de uma falha caiam no mar, longe de cidades e áreas habitadas",
                "Usar água salgada do mar diretamente como combustível sólido",
                "Permitir que o foguete nade debaixo da água antes de subir",
                "Porque a gravidade sobre o oceano é metade da gravidade sobre os continentes",
                "Para que os ventos marinhos empurrem o foguete até a Lua",
            ),
            "ans": "A",
            "hint": "Durante a subida, o foguete descarta partes vazias e pode sofrer anomalias; o que é mais seguro ter sob a rota de decolagem?",
            "sol": "Lançar sobre o **oceano aberto** garante máxima **segurança populacional**: tanto os primeiros estágios descartados quanto eventuais fragmentos em caso de abortamento caem em área marítima isolada.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'seguranca_descarte_no_mar'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "seguranca_descarte_no_mar",
        },
        # 22 - Nível 3 | astronomia-aprofundamento | coordenadas-solsticios-equinocios-mares | Key E
        {
            "ref": "oba:2021:Fase Única:Nível 3:Q01",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "coordenadas-solsticios-equinocios-mares",
            "skill": "Interpretação do Solstício de Junho: verão no Hemisfério Norte e inverno no Hemisfério Sul.",
            "mech": "Em 21 de junho, o Polo Norte inclina-se para o Sol (dia mais longo no Norte e noite mais longa no Sul).",
            "given": "Ilustração do Sol iluminando o Polo Norte e deixando o Polo Sul na sombra em 21 de junho.",
            "asked": "Estações que se iniciam em 21 de junho nos Hemisférios Norte e Sul, respectivamente.",
            "inv": "Análise da iluminação polar no solstício de junho.",
            "fig": ("oba-b7-22-solsticio-junho.svg", "Terra em 21 de junho com o Polo Norte voltado para a luz solar e o Polo Sul imerso na sombra.", "Iluminação da Terra no solstício de 21 de junho."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "iluminação hemisférica no solstício de 21 de junho",
            "title": "O que acontece nos dois hemisférios em 21 de junho",
            "stmt": "A ilustração retrata a iluminação solar sobre o globo por volta de **$21\\text{ de junho}$**, com o Polo Norte inteiramente iluminado e o Polo Sul mergulhado na escuridão.\n\nQuais estações iniciam-se nessa data nos hemisférios Boreal (Norte) e Austral (Sul), respectivamente?",
            "opts": opt(
                "Boreal: Inverno; Austral: Verão",
                "Boreal: Outono; Austral: Primavera",
                "Boreal: Primavera; Austral: Outono",
                "Boreal: Verão; Austral: Verão",
                "Boreal: Verão; Austral: Inverno",
            ),
            "ans": "E",
            "hint": "O hemisfério inclinado na direção do Sol inicia sua estação mais quente (Verão), enquanto o hemisfério oposto inicia o Inverno.",
            "sol": "Por volta de $21\\text{ de junho}$, o Hemisfério Norte recebe maior incidência solar iniciando o **Verão boreal**, enquanto o Hemisfério Sul (como o Brasil) tem sua noite mais longa e inicia o **Inverno austral**.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Norte_Verao:Sul_Inverno'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Norte_Verao:Sul_Inverno",
        },
        # 23 - Nível 3 | astronomia-aprofundamento | origem-astronomia-e-universo | Key D
        {
            "ref": "oba:2021:Fase Única:Nível 3:Q02",
            "level": "Nível 3", "area": "astronomia", "diff": "facil", "topic": "astronomia-aprofundamento", "sub": "origem-astronomia-e-universo",
            "skill": "Descoberta da existência de outras galáxias além da Via Láctea por Edwin Hubble (1924).",
            "mech": "Uso de estrelas variáveis Cefeidas em Andrômeda (relação período-luminosidade de Henrietta Leavitt) provou que ela é outra galáxia.",
            "given": "Debate histórico dos anos 1920 sobre se Andrômeda pertencia à Via Láctea ou era uma galáxia independente.",
            "asked": "Qual ferramenta astronômica (descoberta por Henrietta Leavitt) permitiu a Edwin Hubble medir a distância até Andrômeda.",
            "inv": "História da descoberta do Universo extragaláctico (Leavitt e Hubble).",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "estrelas Cefeidas de Henrietta Leavitt e a descoberta de outras galáxias",
            "title": "As estrelas pulsantes que revelaram outras galáxias",
            "stmt": "Até a década de 1920, muitos astrônomos acreditavam que a Via Láctea constituía o Universo inteiro. Essa visão mudou radicalmente quando Edwin Hubble mediu a distância até Andrômeda e provou que se tratava de outra galáxia gigantesca, utilizando a relação período–luminosidade descoberta anteriormente por **Henrietta Swan Leavitt**.\n\nQue tipo especial de estrelas pulsantes serviu como 'vela padrão' nessa medição histórica?",
            "opts": opt(
                "Buracos negros supermassivos",
                "Planetas errantes congelados",
                "Anãs marrons sem brilho próprio",
                "Estrelas variáveis Cefeidas",
                "Cometas de longo período",
            ),
            "ans": "D",
            "hint": "Essas estrelas gigantes pulsam variando seu brilho periodicamente; quanto mais longo o período de pulsação, maior sua luminosidade real.",
            "sol": "Henrietta Leavitt descobriu que **estrelas variáveis Cefeidas** possuem relação direta entre período de pulsação e luminosidade intrínseca. Medindo o período de Cefeidas em Andrômeda, Hubble obteve sua enorme distância e revelou o Universo extragaláctico.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'variaveis_Cefeidas'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "variaveis_Cefeidas",
        },
        # 24 - Nível 3 | astronomia-aprofundamento | elementos-quimicos-fenomenos | Key B
        {
            "ref": "oba:2021:Fase Única:Nível 3:Q03",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "elementos-quimicos-fenomenos",
            "skill": "Descoberta histórica do elemento Hélio no espectro solar antes de ser encontrado na Terra.",
            "mech": "Linha espectral amarela inédita observada no eclipse solar de 1868 levou ao nome Hélio (de Hélios, Sol em grego).",
            "given": "Elemento químico descoberto primeiro no espectro do Sol em 1868 e só décadas depois isolado na Terra.",
            "asked": "Qual elemento químico recebeu seu nome em homenagem ao Sol.",
            "inv": "História da descoberta espectroscópica do elemento Hélio.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "descoberta espectroscópica do elemento hélio no Sol",
            "title": "O elemento químico descoberto primeiro no Sol",
            "stmt": "Durante a análise espectroscópica de um eclipse solar em 1868, astrônomos detectaram uma linha amarela brilhante que não correspondia a nenhum elemento conhecido em laboratórios terrestres da época. Somente quase trinta anos depois esse gás nobre foi isolado em minerais na Terra.\n\nQual elemento químico foi batizado em homenagem ao Sol (*Hélios*, em grego) por causa dessa descoberta?",
            "opts": opt("Oxigênio", "Hélio", "Hidrogênio", "Carbono", "Argônio"),
            "ans": "B",
            "hint": "Seu nome vem diretamente da palavra grega *Hélios* e é o segundo elemento mais abundante do Universo.",
            "sol": "O **Hélio** (símbolo $\\text{He}$, número atômico $2$) foi identificado primeiro no espectro da cromosfera solar em 1868 por Janssen e Lockyer, recebendo o nome derivado de *Hélios* (Sol).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Helio'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Helio",
        },
        # 25 - Nível 3 | astronomia-aprofundamento | leis-de-kepler | Key C
        {
            "ref": "oba:2021:Fase Única:Nível 3:Q04",
            "level": "Nível 3", "area": "astronomia", "diff": "medio", "topic": "astronomia-aprofundamento", "sub": "leis-de-kepler",
            "skill": "Diferença entre periélio/afélio (em torno do Sol) e perigeu/apogeu (em torno da Terra).",
            "mech": "Nomenclatura astronômica: prefixo peri- (próximo) / apo- (distante) + radical -élio (Sol) ou -geu (Terra).",
            "given": "Satélite artificial ou a Lua atingindo sua maior e menor aproximação em relação à Terra.",
            "asked": "Termos corretos para o ponto mais próximo e o ponto mais distante em uma órbita ao redor da Terra.",
            "inv": "Vocabulário técnico de mecânica orbital terrestre.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "terminologia orbital de perigeu e apogeu terrestres",
            "title": "Perigeu e apogeu em órbitas ao redor da Terra",
            "stmt": "Na mecânica celeste, para órbitas em torno do Sol usamos os termos *periélio* e *afélio*. Quando um satélite artificial ou a Lua descreve trajetória elíptica geocêntrica (em volta da **Terra**), qual par de nomes designa, respectivamente, o ponto de **menor** separação e o ponto de **maior** separação até o nosso planeta?",
            "opts": opt(
                "Afélio e periélio",
                "Zênite e nadir",
                "Perigeu e apogeu",
                "Solstício e equinócio",
                "Apogeu e perigeu",
            ),
            "ans": "C",
            "hint": "O radical \"-geu\" vem do grego *geo* (Terra), \"peri-\" indica proximidade e \"apo-\" indica afastamento.",
            "sol": "Em órbitas geocêntricas (ao redor da Terra), o ponto mais próximo é o **perigeu** (*peri* = perto + *geo* = Terra) e o ponto mais distante é o **apogeu** (*apo* = longe + *geo* = Terra).\n\nAlternativa correta: C.",
            "proof": "RESULT = 'Perigeu:Apogeu'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "Perigeu:Apogeu",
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
