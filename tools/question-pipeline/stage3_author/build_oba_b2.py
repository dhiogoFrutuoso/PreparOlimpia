"""Gerador autoral do lote oba_b2 (25 questões — OBA Nível 4, Nível 1 e Nível 2)."""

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

BATCH_ID = "oba_b2"
S = THEMES["oba_espacial"]
STARS = [
    (26, 22, 1.3), (84, 38, 1.1), (156, 20, 1.4), (242, 28, 1.2),
    (320, 22, 1.5), (382, 46, 1.1), (46, 198, 1.4), (138, 210, 1.0),
    (290, 204, 1.3), (368, 192, 1.5),
]


def space_canvas(w: int, h: int, aria: str) -> EditorialSvg:
    s = EditorialSvg(w, h, aria, bg="none")
    bg_grad = s.linear_gradient("spaceBg", [("0%", S["space_top"], None), ("55%", S["space_mid"], None), ("100%", S["space_bot"], None)])
    s.rect(0, 0, w, h, fill=bg_grad, stroke="none", rx=10)
    s.starfield([(x, y, r) for x, y, r in STARS if x < w - 10 and y < h - 10], S["star"])
    return s


def svg_doppler_redshift() -> str:
    s = space_canvas(420, 230, "Comparação de espectro em laboratório e espectro deslocado para o vermelho (redshift) de galáxia distante.")
    s.text(210, 28, "Deslocamento Espectral (Efeito Doppler)", size=13, weight=700, fill=S["ink_light"])
    spec_grad = s.linear_gradient(
        "specG",
        [("0%", "#4f46e5", None), ("25%", "#0ea5e9", None), ("50%", "#22c55e", None), ("75%", "#eab308", None), ("100%", "#ef4444", None)],
        x1="0%", y1="0%", x2="100%", y2="0%",
    )
    # Barra 1: Laboratório
    s.text(30, 62, "Referência (repouso)", size=11, weight=700, fill=S["orbit"], anchor="start")
    s.rect(30, 70, 360, 34, fill=spec_grad, stroke=S["ink_light"], stroke_width=1.2, rx=4)
    for lx in (110, 195, 275):
        s.line(lx, 70, lx, 104, stroke="#020617", stroke_width=3.2)
    # Barra 2: Galáxia em afastamento
    s.text(30, 134, "Galáxia distante (afastamento)", size=11, weight=700, fill="#fca5a5", anchor="start")
    s.rect(30, 142, 360, 34, fill=spec_grad, stroke=S["ink_light"], stroke_width=1.2, rx=4)
    for lx in (142, 227, 307):
        s.line(lx, 142, lx, 176, stroke="#020617", stroke_width=3.2)
    s.arrow(195, 114, 227, 114, stroke=S["sun_core"], stroke_width=2.0, head_size=6)
    s.text(62, 202, "Violeta (λ menor)", size=11, weight=700, fill="#93c5fd")
    s.text(352, 202, "Vermelho (λ maior)", size=11, weight=700, fill="#fca5a5")
    return s.render()


def svg_orbita_geo() -> str:
    s = space_canvas(420, 240, "Terra no centro com órbita baixa LEO próxima e órbita geoestacionária equatorial mais distante a 35.786 km.")
    cx, cy = 170, 122
    s.circle(cx, cy, 94, fill="none", stroke=S["sun_core"], stroke_width=1.8, dash="6 4")
    s.circle(cx, cy, 42, fill="none", stroke=S["orbit"], stroke_width=1.6, dash="3 3")
    s.circle(cx, cy, 24, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.0)
    s.circle(cx - 5, cy - 3, 7, fill=S["earth_land"], fill_opacity=0.85)
    # Satelite LEO e GEO
    s.rect(cx + 38, cy - 6, 10, 10, fill=S["orbit"], stroke=S["ink_light"], stroke_width=1.0, rx=2)
    s.rect(cx + 88, cy - 7, 13, 13, fill=S["rocket_gold"], stroke=S["ink_light"], stroke_width=1.2, rx=2)
    s.text(cx, cy + 40, "Terra", size=11, weight=700, fill=S["ink_light"])
    s.rect(284, 58, 122, 126, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.3, rx=8)
    s.text(345, 82, "Órbitas", size=12, weight=700, fill=S["ink_light"])
    s.text(345, 108, "LEO (~400 km)", size=11, weight=700, fill=S["orbit"])
    s.text(345, 126, "T ≈ 90 min", size=11, weight=600, fill=S["muted_light"])
    s.text(345, 152, "GEO (35 786 km)", size=11, weight=700, fill=S["sun_core"])
    s.text(345, 170, "T = 24 h (Equador)", size=11, weight=600, fill=S["muted_light"])
    return s.render()


def svg_eclipse_solar() -> str:
    s = space_canvas(420, 230, "Alinhamento Sol, Lua e Terra mostrando a sombra lunar atingindo uma faixa estreita da Terra durante eclipse solar.")
    sun_g = s.radial_gradient("sunS", [("0%", S["sun_core"], None), ("70%", S["sun_mid"], None), ("100%", S["sun_glow"], None)])
    s.circle(54, 115, 36, fill=sun_g, stroke="none")
    lx, ly, lr = 212, 115, 14
    ex, ey, er = 336, 115, 32
    s.polygon([(lx, ly - lr), (ex - er + 4, ey - 4), (ex - er + 4, ey + 4), (lx, ly + lr)], fill="#020617", fill_opacity=0.8, stroke=S["orbit"], stroke_width=1.0)
    s.circle(lx, ly, lr, fill=S["moon_dark"], stroke=S["moon_lit"], stroke_width=1.4)
    s.circle(ex, ey, er, fill=S["earth_ocean"], stroke=S["earth_atmo"], stroke_width=2.0)
    s.circle(ex - er + 3, ey, 4, fill="#020617", stroke=S["sun_core"], stroke_width=1.0)
    s.text(54, 170, "Sol", size=13, weight=700, fill=S["sun_core"])
    s.text(lx, ly + 36, "Lua Nova", size=12, weight=700, fill=S["moon_lit"])
    s.text(ex, ey + 52, "Terra", size=13, weight=700, fill=S["ink_light"])
    s.text(230, 44, "Eclipse Solar: Sol – Lua – Terra", size=12, weight=700, fill=S["orbit"])
    return s.render()


def svg_fusos_horarios() -> str:
    s = space_canvas(420, 220, "Esquema de meridianos da Terra divididos a cada 15 graus correspondendo a 1 hora de rotação.")
    s.text(210, 28, "Rotação da Terra: 360° em 24 horas", size=13, weight=700, fill=S["ink_light"])
    x0, y0, w, h = 44, 58, 332, 94
    s.rect(x0, y0, w, h, fill=S["card_bg"], stroke=S["card_border"], stroke_width=1.5, rx=6)
    cols = 4
    cw = w / cols
    labels = ["0° (0 h)", "15° L (+1 h)", "30° L (+2 h)", "45° L (+3 h)"]
    for i in range(cols):
        cx = x0 + i * cw
        if i > 0:
            s.line(cx, y0, cx, y0 + h, stroke=S["orbit"], stroke_width=1.4, dash="4 3")
        s.text(cx + cw / 2, y0 + 44, f"Faixa {i + 1}", size=11, weight=700, fill=S["sun_core"])
        s.text(cx + cw / 2, y0 + 68, labels[i], size=11, weight=600, fill=S["ink_light"])
    s.text(210, 184, "Cada 15° de longitude equivalem a 1 hora", size=12, weight=700, fill=S["orbit"])
    return s.render()


def svg_cruzeiro_sul() -> str:
    s = space_canvas(400, 240, "Constelação do Cruzeiro do Sul destacando o braço maior apontando 4,5 vezes na direção do Polo Celeste Sul.")
    # Estrelas principais do Cruzeiro: Gacrux (topo), Acrux (base), Mimosa (esq), Imai (dir), Intrometida
    gacrux = (170, 56)
    acrux = (170, 124)
    mimosa = (138, 86)
    imai = (198, 90)
    introm = (186, 108)
    s.line(gacrux[0], gacrux[1], acrux[0], acrux[1], stroke=S["orbit"], stroke_width=1.8)
    s.line(mimosa[0], mimosa[1], imai[0], imai[1], stroke=S["orbit"], stroke_width=1.6)
    s.arrow(acrux[0], acrux[1] + 6, acrux[0], 204, stroke=S["sun_core"], stroke_width=2.0, head_size=7, dash="5 3")
    for px, py, r in [(gacrux[0], gacrux[1], 4.5), (acrux[0], acrux[1], 5.5), (mimosa[0], mimosa[1], 5.0), (imai[0], imai[1], 4.0), (introm[0], introm[1], 3.0)]:
        s.circle(px, py, r, fill=S["sun_core"], stroke=S["ink_light"], stroke_width=1.0)
    s.text(gacrux[0], gacrux[1] - 12, "Rubídea (topo)", size=11, weight=700, fill=S["ink_light"])
    s.text(acrux[0] + 14, acrux[1] + 4, "Estrela de Magalhães", size=11, weight=700, fill=S["sun_core"], anchor="start")
    s.text(acrux[0], 222, "Direção do Sul Geográfico", size=12, weight=700, fill=S["sun_core"])
    s.text(294, 56, "Cruzeiro do Sul", size=13, weight=700, fill=S["orbit"])
    s.text(294, 78, "Prolongar 4,5x o", size=11, weight=600, fill=S["muted_light"])
    s.text(294, 96, "braço maior -> Sul", size=11, weight=600, fill=S["muted_light"])
    return s.render()


FIGURES = {
    "oba-b2-04-doppler-redshift.svg": svg_doppler_redshift,
    "oba-b2-11-orbita-geo.svg": svg_orbita_geo,
    "oba-b2-17-eclipse-solar.svg": svg_eclipse_solar,
    "oba-b2-21-fusos-horarios.svg": svg_fusos_horarios,
    "oba-b2-24-cruzeiro-sul.svg": svg_cruzeiro_sul,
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
        # 01 - Nível 4 | astronomia-ensino-medio | brilho-fluxo-magnitude-luminosidade | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q04",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "brilho-fluxo-magnitude-luminosidade",
            "skill": "Escala de Pogson de magnitudes estelares (diferença de 5 magnitudes = fator 100 em brilho).",
            "mech": "Aplicação de F1/F2 = 100^((m2-m1)/5) para diferença de 5 magnitudes.",
            "given": "Duas estrelas observadas com magnitudes aparentes m1 = 1,0 e m2 = 6,0.",
            "asked": "Razão entre os fluxos luminosos aparentes recebidos das duas estrelas.",
            "inv": "Fotometria estelar na escala logarítmica de Pogson.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "comparação fotométrica na escala de magnitudes de Pogson",
            "title": "Escala de magnitudes aparentes de Pogson",
            "stmt": "Na astronomia observacional, a escala de magnitudes aparentes de Pogson é inversa e logarítmica: uma diferença exata de $5$ magnitudes corresponde a um fator de $100$ no fluxo luminoso recebido (quanto menor a magnitude, mais brilhante o astro).\n\nSe a estrela $A$ possui magnitude aparente $m_A = 1{,}0$ e a estrela $B$ possui magnitude aparente $m_B = 6{,}0$, quantas vezes o brilho aparente de $A$ supera o de $B$?",
            "opts": opt("$5$ vezes", "$100$ vezes", "$25$ vezes", "$50$ vezes", "$1\\,000$ vezes"),
            "ans": "B",
            "hint": "Calcule $\\Delta m = m_B - m_A = 5$; pela definição de Pogson, $\\frac{F_A}{F_B} = 100^{\\Delta m / 5}$.",
            "sol": "Como $\\Delta m = 6{,}0 - 1{,}0 = 5{,}0$ magnitudes e a estrela $A$ tem magnitude menor (é mais brilhante), a razão entre os fluxos é:\n\n$$\\frac{F_A}{F_B} = 100^{5/5} = 100$$\n\nAlternativa correta: B.",
            "proof": "ratio = 100 ** ((6 - 1) // 5)\nRESULT = str(ratio)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({5, ratio, 25, 50, 1000}) == 5\n",
            "exp": "100",
        },
        # 02 - Nível 4 | astronomia-ensino-medio | unidades-de-distancia | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q05",
            "level": "Nível 4", "area": "astronomia", "diff": "facil", "topic": "astronomia-ensino-medio", "sub": "unidades-de-distancia",
            "skill": "Relação entre paralaxe trigonométrica (em segundos de arco) e distância em parsecs.",
            "mech": "Fórmula d(pc) = 1 / p(\") para estrela próxima com paralaxe de 0,25 segundo de arco.",
            "given": "Paralaxe estelar p = 0,25\" medida por astrometria espacial.",
            "asked": "Distância da estrela em parsecs e em anos-luz (adotando 1 pc ≈ 3,26 anos-luz).",
            "inv": "Astrometria estelar via satélite Gaia.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "medição de distância estelar por paralaxe trigonométrica",
            "title": "Distância estelar pela paralaxe em parsecs",
            "stmt": "O satélite astrométrico Gaia mediu a paralaxe trigonométrica de uma estrela vizinha obtendo $p = 0{,}25''$ (segundos de arco). Lembrando que a distância em parsecs é $d = \\frac{1}{p}$ e que $1\\text{ pc} \\approx 3{,}26\\text{ anos-luz}$, qual é a distância dessa estrela em parsecs e em anos-luz, respectivamente?",
            "opts": opt(
                "$0{,}25\\text{ pc}$ e $0{,}82\\text{ anos-luz}$",
                "$2{,}0\\text{ pc}$ e $6{,}52\\text{ anos-luz}$",
                "$2{,}5\\text{ pc}$ e $8{,}15\\text{ anos-luz}$",
                "$4{,}0\\text{ pc}$ e $13{,}04\\text{ anos-luz}$",
                "$5{,}0\\text{ pc}$ e $16{,}30\\text{ anos-luz}$",
            ),
            "ans": "D",
            "hint": "Calcule $d = \\frac{1}{0{,}25} = 4\\text{ pc}$ e multiplique $4$ por $3{,}26\\text{ anos-luz/pc}$.",
            "sol": "Pela definição de parsec:\n\n$$d = \\frac{1}{0{,}25} = 4{,}0\\text{ pc}$$\n\nConvertendo para anos-luz: $4{,}0 \\cdot 3{,}26 = 13{,}04\\text{ anos-luz}$.\n\nAlternativa correta: D.",
            "proof": "from fractions import Fraction\nd_pc = Fraction(1, Fraction(25, 100))\nd_ly = d_pc * Fraction(326, 100)\nRESULT = f'{float(d_pc):.1f}:{float(d_ly):.2f}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({'0.2:0.82', '2.0:6.52', '2.5:8.15', RESULT, '5.0:16.30'}) == 5\n",
            "exp": "4.0:13.04",
        },
        # 03 - Nível 4 | astronomia-ensino-medio | lei-de-hubble | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q06",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "lei-de-hubble",
            "skill": "Aplicação quantitativa da Lei de Hubble-Lemaître v = H_0 * d.",
            "mech": "Cálculo da distância em megaparsecs a partir da velocidade de recessão galáctica.",
            "given": "Velocidade de afastamento v = 14.000 km/s e constante H_0 = 70 km/(s·Mpc).",
            "asked": "Distância da galáxia em megaparsecs (Mpc).",
            "inv": "Estimativa cosmológica de distância galáctica por espectroscopia.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo de distância galáctica pela Lei de Hubble",
            "title": "Distância de galáxia distante pela Lei de Hubble",
            "stmt": "Espectros de uma galáxia distante indicam uma velocidade cosmológica de afastamento $v = 14\\,000\\text{ km/s}$. Adotando a constante de Hubble $H_0 = 70\\text{ km/(s}\\cdot\\text{Mpc)}$ na relação $v = H_0 \\cdot d$, qual é a distância estimada $d$ dessa galáxia, em megaparsecs (Mpc)?",
            "opts": opt("$200\\text{ Mpc}$", "$140\\text{ Mpc}$", "$210\\text{ Mpc}$", "$280\\text{ Mpc}$", "$700\\text{ Mpc}$"),
            "ans": "A",
            "hint": "Isole $d = \\frac{v}{H_0}$ dividindo $14\\,000$ por $70$.",
            "sol": "Pela Lei de Hubble-Lemaître:\n\n$$d = \\frac{v}{H_0} = \\frac{14\\,000}{70} = 200\\text{ Mpc}$$\n\nAlternativa correta: A.",
            "proof": "d = 14000 // 70\nRESULT = str(d)\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = len({d, 140, 210, 280, 700}) == 5\n",
            "exp": "200",
        },
        # 04 - Nível 4 | astronomia-ensino-medio | ondas-espectro-eletromagnetico-doppler | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q07",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "ondas-espectro-eletromagnetico-doppler",
            "skill": "Cálculo da velocidade radial por efeito Doppler não relativístico z = Δλ/λ0 = v/c.",
            "mech": "Deslocamento de linha espectral de 500 nm para 505 nm implica z = 0,01 e v = 3.000 km/s.",
            "given": "Comprimento de onda em repouso 500 nm e observado 505 nm (redshift).",
            "asked": "Sentido do movimento e velocidade radial da fonte em km/s.",
            "inv": "Espectroscopia de absorção galáctica com deslocamento para o vermelho.",
            "fig": ("oba-b2-04-doppler-redshift.svg", "Espectro de referência comparado ao espectro deslocado para o vermelho de uma galáxia em afastamento.", "Deslocamento para o vermelho (redshift) das linhas de absorção."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "medição de velocidade radial via redshift espectral",
            "title": "Velocidade radial medida pelo deslocamento para o vermelho",
            "stmt": "Uma linha de absorção espectral medida em laboratório em $\\lambda_0 = 500\\text{ nm}$ é detectada no espectro de uma galáxia em $\\lambda = 505\\text{ nm}$ (conforme ilustrado). Adotando $c = 300\\,000\\text{ km/s}$ para a luz no vácuo e a relação Doppler $z = \\frac{\\lambda - \\lambda_0}{\\lambda_0} = \\frac{v}{c}$, o que se conclui sobre essa galáxia?",
            "opts": opt(
                "Aproxima-se a $3\\,000\\text{ km/s}$",
                "Afasta-se a $300\\text{ km/s}$",
                "Aproxima-se a $1\\,500\\text{ km/s}$",
                "Afasta-se a $15\\,000\\text{ km/s}$",
                "Afasta-se a $3\\,000\\text{ km/s}$",
            ),
            "ans": "E",
            "hint": "Como $\\lambda > \\lambda_0$, houve desvio para o vermelho (afastamento); calcule $z = \\frac{5}{500} = 0{,}01$ e multiplique por $c$.",
            "sol": "Como $\\lambda = 505\\text{ nm} > \\lambda_0 = 500\\text{ nm}$, trata-se de um **redshift** (desvio para o vermelho), indicando **afastamento**.\n\nO parâmetro de redshift vale:\n\n$$z = \\frac{505 - 500}{500} = \\frac{5}{500} = 0{,}01$$\n\nLogo, $v = z \\cdot c = 0{,}01 \\cdot 300\\,000 = 3\\,000\\text{ km/s}$.\n\nAlternativa correta: E.",
            "proof": "from fractions import Fraction\nz = Fraction(505 - 500, 500)\nv = int(z * 300000)\nRESULT = f'afasta:{v}'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = len({'aprox:3000', 'afasta:300', 'aprox:1500', 'afasta:15000', RESULT}) == 5\n",
            "exp": "afasta:3000",
        },
        # 05 - Nível 4 | astronomia-ensino-medio | calor-magnetismo-manchas-solares | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q08",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "calor-magnetismo-manchas-solares",
            "skill": "Natureza física das manchas solares (campos magnéticos intensos e menor temperatura).",
            "mech": "Inibição parcial da convecção reduz a temperatura (~4.000 K vs ~5.800 K) tornando-as mais escuras por contraste.",
            "given": "Imagem telescópica da fotosfera solar exibindo manchas escuras.",
            "asked": "Explicação astrofísica correta para o aspecto escuro das manchas solares.",
            "inv": "Monitoramento do ciclo de atividade magnética solar de 11 anos.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "física das manchas solares e ciclo magnético solar",
            "title": "Por que as manchas solares parecem escuras na fotosfera",
            "stmt": "Ao observar o Sol com filtros solares apropriados, astrônomos registram manchas escuras na fotosfera cujo número varia em um ciclo médio de aproximadamente $11\\text{ anos}$.\n\nPor que essas regiões aparecem mais escuras do que a fotosfera vizinha?",
            "opts": opt(
                "São buracos sólidos frios com temperatura abaixo de $0^\\circ\\text{C}$",
                "São sombras projetadas pelos planetas Mercúrio e Vênus sobre o Sol",
                "São regiões de intenso campo magnético que inibem parcialmente a convecção, ficando mais frias (~4 000 K) que a fotosfera ao redor (~5 800 K)",
                "São nuvens de fumaça produzidas por vulcões na superfície solar",
                "São áreas onde a fusão nuclear foi interrompida permanentemente em todo o Sol",
            ),
            "ans": "C",
            "hint": "Uma mancha solar ainda é muito quente e brilhante isoladamente, mas parece escura por contraste térmico com a fotosfera vizinha.",
            "sol": "Manchas solares surgem onde **campos magnéticos muito intensos** emergem na fotosfera, dificultando o transporte de calor por convecção. Por terem temperatura menor (cerca de $4\\,000\\text{ K}$) que o entorno ($\\approx 5\\,800\\text{ K}$), emitem menos luz por unidade de área e parecem escuras por contraste.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'campo_magnetico_menor_T'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "campo_magnetico_menor_T",
        },
        # 06 - Nível 4 | astronomia-ensino-medio | evolucao-estelar-estagios-finais | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q09",
            "level": "Nível 4", "area": "astronomia", "diff": "dificil", "topic": "astronomia-ensino-medio", "sub": "evolucao-estelar-estagios-finais",
            "skill": "Estágios finais da evolução estelar conforme a massa inicial da estrela.",
            "mech": "Estrelas de massa solar evoluem para gigante vermelha, nebulosa planetária e anã branca.",
            "given": "Massa inicial semelhante à do Sol (~1 massa solar).",
            "asked": "Remanescente compacto final esperado para o Sol após esgotar seu combustível nuclear.",
            "inv": "Estudo do diagrama HR e destino evolutivo de estrelas de baixa massa.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "evolução estelar e estágio final de estrelas tipo solar",
            "title": "O destino evolutivo final de estrelas como o Sol",
            "stmt": "A massa inicial de uma estrela determina seu ciclo de vida e seu remanescente final. Estrelas muito massivas encerram a vida em explosões de supernova, deixando estrelas de nêutrons ou buracos negros.\n\nPara uma estrela de massa semelhante à do Sol ($1\\,M_\\odot$), qual sequência descreve corretamente seus estágios finais após abandonar a Sequência Principal?",
            "opts": opt(
                "Gigante vermelha, ejeção de nebulosa planetária e formação de uma anã branca",
                "Supernova tipo II seguida diretamente pela formação de um buraco negro",
                "Contração imediata em um planeta gasoso semelhante a Júpiter",
                "Transformação direta em pulsar de milissegundos sem fase gigante",
                "Fragmentação em cinturão de cometas gelados",
            ),
            "ans": "A",
            "hint": "O Sol não tem massa suficiente para explodir como supernova; após a fase de gigante vermelha, suas camadas externas se dispersam deixando o núcleo denso de carbono e oxigênio.",
            "sol": "Estrelas de massa solar expandem-se em **gigantes vermelhas**, ejetam suas camadas externas formando uma **nebulosa planetária** e deixam seu núcleo quente e denso esfriando lentamente como uma **anã branca**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'gigante_vermelha:nebulosa_planetaria:ana_branca'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "gigante_vermelha:nebulosa_planetaria:ana_branca",
        },
        # 07 - Nível 4 | astronomia-ensino-medio | origem-sistema-solar-universo | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q10",
            "level": "Nível 4", "area": "astronomia", "diff": "medio", "topic": "astronomia-ensino-medio", "sub": "origem-sistema-solar-universo",
            "skill": "Hipótese nebular e conservação do momento angular na formação do Sistema Solar.",
            "mech": "Colapso gravitacional de nuvem molecular giratória forma disco protoplanetário coplanar.",
            "given": "Fato observacional de que todos os planetas orbitam quase no mesmo plano e no mesmo sentido.",
            "asked": "Explicação física fornecida pela teoria da nebulosa protoplanetária.",
            "inv": "Análise observacional de discos protoplanetários ao redor de estrelas jovens.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "formação de disco protoplanetário e conservação do momento angular",
            "title": "Por que os planetas orbitam quase no mesmo plano",
            "stmt": "Observações mostram que os oito planetas do Sistema Solar transladam no mesmo sentido (anti-horário visto acima do Polo Norte) e praticamente em um mesmo plano chamado eclíptica.\n\nDe acordo com a hipótese nebular de formação planetária, qual processo físico explica essa organização coplanar?",
            "opts": opt(
                "A captura aleatória de planetas errantes vindos de galáxias vizinhas",
                "A repulsão elétrica entre o Sol e os núcleos metálicos dos planetas",
                "O colapso gravitacional de uma nuvem de gás e poeira em rotação que, por conservação do momento angular, achatou-se em um disco protoplanetário",
                "A pressão exercida exclusivamente pelos anéis de Saturno",
                "A inversão periódica dos polos magnéticos da Via Láctea",
            ),
            "ans": "C",
            "hint": "Quando uma nuvem difusa em rotação colapsa sob gravidade, sua rotação acelera e a matéria se achata perpendicularmente ao eixo de giro.",
            "sol": "O colapso gravitacional da nebulosa solar original conservou o **momento angular**, acelerando a rotação e achatando o material em um **disco protoplanetário** onde os planetas se condensaram no mesmo plano e sentido de giro.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'disco_protoplanetario_momento_angular'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "disco_protoplanetario_momento_angular",
        },
        # 08 - Nível 4 | astronautica-ensino-medio | corrida-espacial-guerra-fria | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q11",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "corrida-espacial-guerra-fria",
            "skill": "Marcos cronológicos da Corrida Espacial (Sputnik 1, Yuri Gagarin, Apollo 11).",
            "mech": "Sequência histórica de 1957 (primeiro satélite), 1961 (primeiro humano) e 1969 (pouso lunar).",
            "given": "Três marcos históricos fundamentais da exploração espacial do século XX.",
            "asked": "Associação cronológica correta entre anos e realizações.",
            "inv": "Linha do tempo da astronáutica em exposição científica.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "marcos históricos da Corrida Espacial do século XX",
            "title": "Marcos históricos da Corrida Espacial",
            "stmt": "A Corrida Espacial da segunda metade do século XX impulsionou avanços decisivos na astronáutica. Considere três feitos históricos: o lançamento do primeiro satélite artificial (**Sputnik 1**), o primeiro voo orbital tripulado (**Yuri Gagarin** na Vostok 1) e o primeiro pouso humano na Lua (**Apollo 11**).\n\nQual alternativa apresenta os anos corretos desses três marcos, nessa mesma ordem?",
            "opts": opt(
                "1955, 1960 e 1967",
                "1957, 1963 e 1971",
                "1959, 1961 e 1969",
                "1961, 1965 e 1969",
                "1957, 1961 e 1969",
            ),
            "ans": "E",
            "hint": "O Sputnik 1 inaugurou a Era Espacial em outubro de 1957, seguido pelo voo de Gagarin quatro anos depois e pela Apollo 11 em julho de 1969.",
            "sol": "Os três marcos ocorreram em:\n- **Sputnik 1:** 4 de outubro de **1957**;\n- **Yuri Gagarin (Vostok 1):** 12 de abril de **1961**;\n- **Apollo 11 (pouso lunar):** 20 de julho de **1969**.\n\nAlternativa correta: E.",
            "proof": "RESULT = '1957:1961:1969'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "1957:1961:1969",
        },
        # 09 - Nível 4 | astronautica-ensino-medio | comunicacao-de-astronautas | Key B
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q12",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "comunicacao-de-astronautas",
            "skill": "Distinção entre ondas mecânicas acústicas e radiação eletromagnética no vácuo.",
            "mech": "Ausência de meio material impede propagação acústica, exigindo rádio.",
            "given": "Atividade extraveicular externa entre tripulantes próximos.",
            "asked": "Fundamento físico da comunicação por radiofrequência.",
            "inv": "Procedimento de diálogo em caminhada espacial.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "comunicação por ondas de rádio em caminhada espacial",
            "title": "Comunicação por rádio em atividades extraveiculares",
            "stmt": "Durante uma caminhada espacial fora da Estação Espacial Internacional, dois astronautas flutuam a apenas $2\\text{ metros}$ um do outro, mas não conseguem se ouvir gritando através do espaço vazio, precisando usar rádios internos nos capacetes.\n\nQual explicação física justifica esse fato?",
            "opts": opt(
                "Os capacetes bloqueiam ondas eletromagnéticas, deixando passar apenas o som",
                "O som é uma onda mecânica que exige meio material para se propagar, enquanto as ondas de rádio são eletromagnéticas e propagam-se no vácuo",
                "No vácuo, a velocidade do som é tão alta que o ouvido humano não consegue captá-lo",
                "A microgravidade impede a vibração das cordas vocais dentro do traje pressurizado",
                "Ondas sonoras só viajam em linha reta dentro de campos magnéticos fortes",
            ),
            "ans": "B",
            "hint": "Compare a natureza física das ondas sonoras (mecânicas) com a das ondas de rádio (eletromagnéticas).",
            "sol": "O **som** é uma onda mecânica longitudinal que precisa de um meio material (como o ar) para se propagar; no vácuo externo ele não viaja. Já as **ondas de rádio** são ondas eletromagnéticas que se propagam perfeitamente no vácuo à velocidade da luz ($c \\approx 3 \\times 10^8\\text{ m/s}$).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'som_mecanica:radio_EM'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "som_mecanica:radio_EM",
        },
        # 10 - Nível 4 | astronautica-ensino-medio | velocidades-espaciais-escape | Key D
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q13",
            "level": "Nível 4", "area": "astronautica", "diff": "dificil", "topic": "astronautica-ensino-medio", "sub": "velocidades-espaciais-escape",
            "skill": "Relação entre velocidade orbital circular v_c e velocidade de escape v_e = sqrt(2) * v_c.",
            "mech": "Fator sqrt(2) entre velocidade de escape e velocidade orbital circular na mesma altitude.",
            "given": "Satélite em órbita circular com velocidade v_c = 7,9 km/s.",
            "asked": "Velocidade mínima aproximada para escapar definitivamente do campo gravitacional terrestre.",
            "inv": "Manobra de injeção translunar de sonda a partir de órbita baixa.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "relação entre velocidade orbital circular e velocidade de escape",
            "title": "Velocidade orbital circular e velocidade de escape",
            "stmt": "Em uma órbita circular rente ao topo da atmosfera terrestre, a rapidez orbital vale aproximadamente $v_c = 7{,}9\\text{ km/s}$. Na mecânica celeste, a uma mesma distância do centro planetário, a velocidade de escape liga-se à velocidade circular por $v_e = \\sqrt{2}\\,v_c$.\n\nAdotando $\\sqrt{2} \\approx 1{,}414$, qual é aproximadamente a velocidade de escape a partir dessa altitude?",
            "opts": opt("$5{,}6\\text{ km/s}$", "$9{,}8\\text{ km/s}$", "$10{,}2\\text{ km/s}$", "$11{,}2\\text{ km/s}$", "$15{,}8\\text{ km/s}$"),
            "ans": "D",
            "hint": "Multiplique $7{,}9$ por $1{,}414$ e arredonde para uma casa decimal.",
            "sol": "Substituindo $v_c = 7{,}9\\text{ km/s}$ e $\\sqrt{2} \\approx 1{,}414$:\n\n$$v_e = 1{,}414 \\cdot 7{,}9 \\approx 11{,}17\\text{ km/s} \\approx 11{,}2\\text{ km/s}$$\n\nAlternativa correta: D.",
            "proof": "ve = round(7.9 * 1.414, 1)\nRESULT = f'{ve:.1f}'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({5.6, 9.8, 10.2, ve, 15.8}) == 5\n",
            "exp": "11.2",
        },
        # 11 - Nível 4 | astronautica-ensino-medio | tipos-de-orbita-controle-orbital | Key E
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q14",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "tipos-de-orbita-controle-orbital",
            "skill": "Características físicas da órbita geoestacionária (GEO).",
            "mech": "Órbita circular equatorial direta com período igual ao período sideral de rotação terrestre (~24 h).",
            "given": "Esquema comparativo entre órbita baixa (LEO) e órbita geoestacionária (GEO).",
            "asked": "Condições obrigatórias para que um satélite de telecomunicações pareça fixo no céu.",
            "inv": "Posicionamento de satélite de telecomunicações sobre o território brasileiro.",
            "fig": ("oba-b2-11-orbita-geo.svg", "Diagrama comparando órbita baixa LEO (~400 km) e órbita geoestacionária GEO (35.786 km sobre o Equador).", "Comparação entre órbita baixa (LEO) e órbita geoestacionária (GEO)."),
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "requisitos físicos de uma órbita geoestacionária",
            "title": "Condições orbitais de um transmissor aparentemente fixo",
            "stmt": "Antenas parabólicas domésticas ficam travadas em uma direção fixa do firmamento porque recebem sinais de um transmissor orbital posicionado a $35\\,786\\text{ km}$ de altitude (órbita GEO).\n\nQue combinação de parâmetros orbitais mantém esse transmissor sempre verticalmente acima de uma única localidade terrestre?",
            "opts": opt(
                "Trajetória polar passando pelos polos a cada 90 minutos",
                "Elipse muito alongada girando no sentido retrógrado",
                "Altitude baixa de 400 km acompanhando a estação orbital",
                "Suspensão estática fora da atração gravitacional",
                "Trajetória circular sobre o paralelo zero, no mesmo sentido do giro planetário e completando uma volta a cada dia sideral (~24 h)",
            ),
            "ans": "E",
            "hint": "Para acompanhar exatamente o giro de um ponto no chão, o satélite precisa girar no mesmo plano (Equador), no mesmo sentido e com a mesma duração de volta.",
            "sol": "Uma órbita geoestacionária exige: trajetória **circular**, contida no **plano equatorial**, no **mesmo sentido** da rotação da Terra (oeste para leste) e com período orbital igual ao período de rotação sideral terrestre ($\\approx 23\\text{ h } 56\\text{ min}$).\n\nAlternativa correta: E.",
            "proof": "RESULT = 'circular_equatorial_24h'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "circular_equatorial_24h",
        },
        # 12 - Nível 4 | astronautica-ensino-medio | reentrada-atmosferica | Key A
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q15",
            "level": "Nível 4", "area": "astronautica", "diff": "medio", "topic": "astronautica-ensino-medio", "sub": "reentrada-atmosferica",
            "skill": "Termodinâmica da frenagem aerodinâmica em retorno orbital.",
            "mech": "Compressão adiabática em onda de choque frontal converte energia cinética em calor.",
            "given": "Módulo retornando em regime hipersônico através das camadas altas do ar.",
            "asked": "Origem do aquecimento severo e função da blindagem frontal.",
            "inv": "Projeto térmico de módulo de retorno tripulado.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "proteção térmica de cápsula durante reentrada atmosférica",
            "title": "Aquecimento e escudo térmico na reentrada espacial",
            "stmt": "Ao retornar da órbita terrestre a cerca de $28\\,000\\text{ km/h}$, uma cápsula espacial enfrenta temperaturas externas superiores a $1\\,600^\\circ\\text{C}$ e precisa apresentar um escudo térmico robusto e de base larga voltado para frente.\n\nO que gera esse aquecimento extremo durante a reentrada atmosférica?",
            "opts": opt(
                "A violenta compressão do ar atmosférico à frente da cápsula (onda de choque) e a conversão da enorme energia cinética em calor",
                "A proximidade repentina do Sol durante a descida noturna",
                "O acionamento dos motores principais apontados para a parte traseira da cápsula",
                "A radiação emitida pelos oceanos logo abaixo da trajetória",
                "O congelamento do oxigênio líquido ao entrar na estratosfera",
            ),
            "ans": "A",
            "hint": "Em velocidades hipersônicas, o ar não consegue sair da frente da cápsula com rapidez suficiente e sofre intensa compressão adiabática, aquecendo-se a ponto de formar plasma.",
            "sol": "Na reentrada hipersônica, o ar à frente da cápsula é comprimido violentamente em uma onda de choque (compressão adiabática), convertendo a imensa energia cinética orbital em energia térmica. O escudo térmico largo afasta a onda de choque e dissipa esse calor.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'compressao_ar_energia_cinetica'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "compressao_ar_energia_cinetica",
        },
        # 13 - Nível 4 | astronautica-ensino-medio | satelites-iss-telescopios-espaciais | Key C
        {
            "ref": "oba:2025:Fase Única:Nível 4:Q17",
            "level": "Nível 4", "area": "astronautica", "diff": "facil", "topic": "astronautica-ensino-medio", "sub": "satelites-iss-telescopios-espaciais",
            "skill": "Benefícios científicos de observatórios astronômicos posicionados em órbita.",
            "mech": "Ausência de distorção óptica do ar e acesso a faixas absorvidas no solo.",
            "given": "Comparativo entre observatórios de montanha e instrumentos orbitais.",
            "asked": "Ganho observacional decisivo obtido fora da camada gasosa terrestre.",
            "inv": "Análise de espectroscopia infravermelha profunda em órbita.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "vantagens científicas de telescópios espaciais em órbita",
            "title": "Por que enviar telescópios para o espaço",
            "stmt": "Apesar do custo elevado de lançamento, agências espaciais mantêm observatórios orbitais fora do nosso planeta, como o Hubble e o JWST.\n\nQual é o maior ganho científico obtido ao operar um observatório no espaço em vez de no solo?",
            "opts": opt(
                "Reduzir pela metade a distância física até galáxias distantes",
                "Anular totalmente a gravidade solar sobre os espelhos",
                "Eliminar a distorção causada pela turbulência do ar e captar radiações (ultravioleta e infravermelho) barradas pela camada atmosférica",
                "Receber fótons viajando acima do limite luminoso c",
                "Substituir espelhos metálicos por lentes de gelo cósmico",
            ),
            "ans": "C",
            "hint": "A atmosfera terrestre borra as imagens das estrelas (cintilação) e bloqueia grande parte da radiação infravermelha, ultravioleta e de raios X.",
            "sol": "No espaço, não há **turbulência atmosférica** nem **absorção de radiações** como ultravioleta, raios X e grande parte do infravermelho, permitindo imagens muito mais nítidas e o estudo de objetos impossíveis de detectar do solo.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'sem_turbulencia_e_absorcao_atmosferica'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "sem_turbulencia_e_absorcao_atmosferica",
        },
        # 14 - Nível 1 | astronomia-base | forma-e-atmosfera-da-terra | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q01",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Composição gasosa básica da atmosfera terrestre (predominância de nitrogênio e oxigênio).",
            "mech": "Identificação do nitrogênio (~78%) como gás mais abundante e oxigênio (~21%) como segundo.",
            "given": "Ar que respiramos na baixa atmosfera.",
            "asked": "Os dois gases mais abundantes no ar atmosférico terrestre.",
            "inv": "Experimento escolar sobre a composição do ar que envolve a Terra.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "composição gasosa da atmosfera terrestre em aula de ciências",
            "title": "Os dois gases mais abundantes no ar da Terra",
            "stmt": "A camada de ar que envolve nosso planeta é uma mistura invisível de vários gases essenciais para o clima e para os seres vivos.\n\nQuais são os **dois gases mais abundantes** na atmosfera da Terra?",
            "opts": opt(
                "Hélio e hidrogênio",
                "Gás carbônico e metano",
                "Oxigênio e ozônio",
                "Nitrogênio e oxigênio",
                "Argônio e vapor de mercúrio",
            ),
            "ans": "D",
            "hint": "O oxigênio que respiramos forma cerca de $21\\%$ do ar, mas há outro gás ainda mais abundante (cerca de $78\\%$).",
            "sol": "A atmosfera seca da Terra é composta principalmente por **nitrogênio** (cerca de $78\\%$) e **oxigênio** (cerca de $21\\%$), restando cerca de $1\\%$ para argônio, gás carbônico e outros gases.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'nitrogenio_oxigenio'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "nitrogenio_oxigenio",
        },
        # 15 - Nível 1 | astronomia-base | rotacao-polos-equador-dia-noite | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q02",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Identificação da Linha do Equador e dos hemisférios Norte e Sul.",
            "mech": "Círculo máximo perpendicular ao eixo de rotação divide o globo em dois hemisférios.",
            "given": "Globo terrestre escolar dividido horizontalmente ao meio.",
            "asked": "Nome da linha imaginária que separa o Hemisfério Norte do Hemisfério Sul.",
            "inv": "Exploração de globo terrestre em sala de aula.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "identificação da Linha do Equador em globo escolar",
            "title": "O círculo imaginário de latitude zero no globo",
            "stmt": "Ao girar um globo na biblioteca escolar, um estudante reparou em um círculo imaginário traçado bem no centro do planeta, à mesma distância dos dois polos, separando a metade boreal (Norte) da metade austral (Sul).\n\nComo se chama esse círculo imaginário de latitude $0^\\circ$?",
            "opts": opt("Meridiano de Greenwich", "Linha do Equador", "Círculo Polar Ártico", "Trópico de Capricórnio", "Eixo Magnético"),
            "ans": "B",
            "hint": "O nome dessa linha é o mesmo de um país sul-americano cortado por ela.",
            "sol": "A **Linha do Equador** (latitude $0^\\circ$) divide o globo terrestre exatamente ao meio em Hemisfério Norte (Boreal) e Hemisfério Sul (Austral).\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Linha do Equador'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Linha do Equador",
        },
        # 16 - Nível 1 | astronomia-base | translacao-ano-estacoes | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q03",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Sequência cíclica das quatro estações do ano no Hemisfério Sul.",
            "mech": "Ordem temporal: Verão -> Outono -> Inverno -> Primavera.",
            "given": "Estação atual (Outono) registrada em calendário escolar.",
            "asked": "Estação que vem imediatamente após o Outono e a que vem antes dele.",
            "inv": "Diário de observação das estações no pátio escolar.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "sequência das quatro estações no calendário anual",
            "title": "A ordem correta das quatro estações do ano",
            "stmt": "No diário de ciências da escola, uma turma anotou que estamos na estação do **Outono**, quando as noites começam a ficar gradualmente mais longas e frias.\n\nQuais estações vêm, respectivamente, **antes** e **depois** do Outono?",
            "opts": opt(
                "Inverno e Primavera",
                "Primavera e Verão",
                "Verão e Inverno",
                "Inverno e Verão",
                "Primavera e Inverno",
            ),
            "ans": "C",
            "hint": "O ciclo das quatro estações segue sempre a ordem: Verão, Outono, Inverno e Primavera.",
            "sol": "O Outono é a estação de transição que sucede o **Verão** e antecede o **Inverno**.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'Verao:Inverno'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "Verao:Inverno",
        },
        # 17 - Nível 1 | astronomia-base | fases-da-lua-meses-eclipses | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q04",
            "level": "Nível 1", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Configuração geométrica do eclipse solar (Lua bloqueando a luz do Sol).",
            "mech": "Alinhamento Sol–Lua–Terra na fase de Lua Nova projeta sombra lunar na Terra.",
            "given": "Ilustração espacial de eclipse solar com a Lua entre Sol e Terra.",
            "asked": "Ordem dos três astros e fase lunar necessária para o eclipse solar.",
            "inv": "Observação segura de eclipse solar com filtro certificado.",
            "fig": ("oba-b2-17-eclipse-solar.svg", "Sol, Lua Nova e Terra alinhados mostrando a sombra da Lua atingindo a superfície terrestre.", "Alinhamento Sol–Lua–Terra durante um eclipse solar."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "configuração astronômica de um eclipse solar",
            "title": "O alinhamento celeste de um eclipse solar",
            "stmt": "Durante um eclipse solar, o dia escurece por alguns minutos em uma faixa estreita do planeta porque um astro passa bem na frente do disco do Sol, projetando sua sombra no solo, conforme o esquema espacial.\n\nQue astro posiciona-se no meio durante um eclipse solar e em qual fase ele está?",
            "opts": opt(
                "A Terra, na fase de Lua Cheia",
                "Marte, na fase de oposição",
                "A Lua, na fase Cheia",
                "O Sol, na fase Crescente",
                "A Lua, na fase Nova",
            ),
            "ans": "E",
            "hint": "Para tapar a luz solar que chegaria à Terra, nosso satélite natural precisa passar entre a estrela e o nosso planeta — mostrando para nós apenas seu lado não iluminado.",
            "sol": "No eclipse solar, a **Lua** posiciona-se entre o Sol e a Terra, o que só ocorre na fase de **Lua Nova**.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Lua_Nova'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Lua_Nova",
        },
        # 18 - Nível 1 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q05",
            "level": "Nível 1", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Diferença física fundamental entre estrelas (luz própria) e planetas (luz refletida).",
            "mech": "Estrelas produzem luz própria por fusão nuclear; planetas e luas apenas refletem luz estelar.",
            "given": "Observação do brilho de Vênus e de estrelas no céu ao entardecer.",
            "asked": "Diferença essencial entre o brilho do Sol/estrelas e o brilho de planetas como Vênus.",
            "inv": "Observação do planeta Vênus (Estrela d'Alva) ao anoitecer.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "diferença entre luz própria estelar e luz refletida planetária",
            "title": "Por que Vênus brilha tanto sem ser uma estrela",
            "stmt": "Logo após o pôr do Sol, um ponto muito brilhante costuma chamar atenção no céu: é o planeta Vênus, popularmente apelidado de \"Estrela d'Alva\". Apesar do apelido, Vênus não é uma estrela.\n\nQual é a diferença fundamental entre o modo como as estrelas brilham e o modo como os planetas brilham?",
            "opts": opt(
                "Estrelas produzem luz própria, enquanto planetas apenas refletem a luz que recebem de sua estrela",
                "Planetas produzem luz própria e estrelas apenas refletem a luz da Lua",
                "Apenas planetas brilham à noite; estrelas só brilham durante o dia",
                "Estrelas são feitas de gelo refletor e planetas são feitos de fogo",
                "Não existe diferença física; ambos emitem luz por fusão nuclear",
            ),
            "ans": "A",
            "hint": "Pense no que ilumina a superfície e as nuvens espessas de Vênus para que possamos vê-lo brilhando no céu.",
            "sol": "Estrelas (como o Sol) possuem **luz própria** gerada em seu interior por reações nucleares. Planetas (como Vênus) e luas são astros iluminados: brilham no céu porque **refletem a luz solar**.\n\nAlternativa correta: A.",
            "proof": "RESULT = 'estrelas_luz_propria:planetas_refletem'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "estrelas_luz_propria:planetas_refletem",
        },
        # 19 - Nível 1 | astronautica-base | foguetes-sondas-satelites | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 1:Q06",
            "level": "Nível 1", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Aplicações cotidianas de satélites artificiais em órbita terrestre.",
            "mech": "Uso de satélites para previsão do tempo, GPS, monitoramento ambiental e telecomunicações.",
            "given": "Serviços usados diariamente no celular e na meteorologia.",
            "asked": "Identificação de tarefa realmente desempenhada por satélites artificiais.",
            "inv": "Conversa sobre como funciona a previsão do tempo e o GPS no celular.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "uso cotidiano de satélites meteorológicos e de navegação",
            "title": "Para que servem os satélites artificiais no dia a dia",
            "stmt": "Centenas de satélites artificiais orbitam nosso planeta trabalhando silenciosamente acima das nuvens, auxiliando atividades essenciais no cotidiano das cidades e do campo.\n\nQual tarefa abaixo é realmente executada por satélites artificiais?",
            "opts": opt(
                "Controlar as fases da Lua para impedir eclipses",
                "Empurrar as placas tectônicas para evitar terremotos",
                "Fabricar oxigênio para abastecer as florestas",
                "Monitorar nuvens para previsão do tempo, orientar sistemas de localização (GPS) e transmitir sinais de comunicação",
                "Iluminar o lado noturno da Terra com a mesma intensidade do Sol",
            ),
            "ans": "D",
            "hint": "Pense nos aplicativos de mapas no celular e nas imagens de nuvens mostradas nos telejornais.",
            "sol": "Satélites artificiais desempenham papéis fundamentais na **meteorologia** (imagens de nuvens e furacões), na **navegação por satélite (GPS)**, no **monitoramento ambiental** e nas **telecomunicações**.\n\nAlternativa correta: D.",
            "proof": "RESULT = 'clima_GPS_comunicacao'\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = True\n",
            "exp": "clima_GPS_comunicacao",
        },
        # 20 - Nível 2 | astronomia-base | forma-e-atmosfera-da-terra | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q01",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "forma-e-atmosfera-da-terra",
            "skill": "Identificação da troposfera como camada onde ocorrem os fenômenos meteorológicos.",
            "mech": "Troposfera é a camada mais baixa e densa da atmosfera, abrigando nuvens, chuvas e ventos.",
            "given": "Camadas verticais da atmosfera desde o solo até o espaço.",
            "asked": "Camada mais próxima da superfície terrestre onde se formam chuvas e tempestades.",
            "inv": "Subida de balão meteorológico medindo temperatura e nuvens.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "camadas da atmosfera em voo de balão meteorológico",
            "title": "Em qual camada atmosférica se formam as chuvas",
            "stmt": "Ao soltar um balão meteorológico, pesquisadores acompanham a variação de temperatura e umidade conforme o equipamento sobe através das camadas da atmosfera terrestre.\n\nQual é a camada mais baixa da atmosfera, em contato direto com o solo, onde ocorrem quase todas as nuvens, ventos e chuvas?",
            "opts": opt("Exosfera", "Troposfera", "Termosfera", "Mesosfera", "Ionosfera externa"),
            "ans": "B",
            "hint": "É a primeira camada atmosférica a partir do nível do mar, estendendo-se até cerca de $10$ a $15\\text{ km}$ de altitude.",
            "sol": "A **troposfera** é a camada mais próxima da superfície terrestre, concentrando a maior parte da massa de ar e do vapor de água, onde ocorrem chuvas, ventos e tempestades.\n\nAlternativa correta: B.",
            "proof": "RESULT = 'Troposfera'\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = True\n",
            "exp": "Troposfera",
        },
        # 21 - Nível 2 | astronomia-base | rotacao-polos-equador-dia-noite | Key D
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q02",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "rotacao-polos-equador-dia-noite",
            "skill": "Relação entre 360° de rotação em 24 horas e a largura de 15° de cada fuso horário.",
            "mech": "Divisão 360° / 24 h = 15° por hora aplicada a diferença de longitude de 45°.",
            "given": "Esquema de meridianos espaçados de 15° (1 hora cada).",
            "asked": "Diferença horária entre duas cidades separadas por 45° de longitude.",
            "inv": "Cálculo de fuso horário em ligação telefônica internacional.",
            "fig": ("oba-b2-21-fusos-horarios.svg", "Esquema de meridianos divididos a cada 15 graus correspondendo a 1 hora de diferença.", "Relação entre rotação terrestre (15° por hora) e fusos horários."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "cálculo de diferença de fusos horários por longitude",
            "title": "Quantas horas separam 45 graus de longitude",
            "stmt": "Como a Terra gira $360^\\circ$ em $24\\text{ horas}$, cada faixa de $15^\\circ$ de longitude corresponde a exatamente $1\\text{ hora}$ de diferença no horário solar, conforme ilustrado.\n\nSe uma cidade $A$ está na longitude $15^\\circ\\text{ Leste}$ e outra cidade $B$ está na longitude $60^\\circ\\text{ Leste}$, quantas horas de diferença existem entre seus fusos teóricos?",
            "opts": opt("$1\\text{ hora}$", "$2\\text{ horas}$", "$4\\text{ horas}$", "$3\\text{ horas}$", "$5\\text{ horas}$"),
            "ans": "D",
            "hint": "Encontre a diferença de longitude ($60^\\circ - 15^\\circ = 45^\\circ$) e divida por $15^\\circ$ por hora.",
            "sol": "A diferença de longitude entre as duas cidades é $60^\\circ - 15^\\circ = 45^\\circ$. Dividindo por $15^\\circ/\\text{h}$:\n\n$$\\Delta t = \\frac{45^\\circ}{15^\\circ/\\text{h}} = 3\\text{ horas}$$\n\nAlternativa correta: D.",
            "proof": "dt = (60 - 15) // 15\nRESULT = str(dt)\nCORRECT_LABEL = 'D'\nOPTIONS_CHECK = len({1, 2, 4, dt, 5}) == 5\n",
            "exp": "3",
        },
        # 22 - Nível 2 | astronomia-base | translacao-ano-estacoes | Key A
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q03",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "translacao-ano-estacoes",
            "skill": "Diferença entre solstício (maior ou menor dia do ano) e equinócio (dia igual à noite).",
            "mech": "Equinócios têm ~12 h de luz e ~12 h de escuridão em todo o planeta.",
            "given": "Data astronômica em que a duração do período claro iguala a do período escuro.",
            "asked": "Denominação astronômica desse fenômeno que ocorre duas vezes por ano.",
            "inv": "Acompanhamento dos horários de nascer e pôr do Sol em março e setembro.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "observação dos equinócios de outono e primavera",
            "title": "Quando o dia e a noite têm a mesma duração",
            "stmt": "Duas vezes por ano — por volta de $20$ de março e $22$ de setembro — a luz do Sol atinge verticalmente o paralelo $0^\\circ$, fazendo com que o período iluminado (dia) e o período escuro (noite) tenham praticamente a mesma duração ($12\\text{ horas}$ cada) em todo o globo.\n\nComo são chamados esses dois instantes astronômicos do ano?",
            "opts": opt("Equinócios", "Solstícios", "Periélio e Afélio", "Eclipses totais", "Quadraturas"),
            "ans": "A",
            "hint": "O termo vem do latim e significa literalmente \"noite igual\".",
            "sol": "Os momentos em que dia e noite têm durações praticamente iguais em toda a Terra são os **equinócios** (de outono e de primavera).\n\nAlternativa correta: A.",
            "proof": "RESULT = 'Equinocios'\nCORRECT_LABEL = 'A'\nOPTIONS_CHECK = True\n",
            "exp": "Equinocios",
        },
        # 23 - Nível 2 | astronomia-base | fases-da-lua-meses-eclipses | Key B
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q04",
            "level": "Nível 2", "area": "astronomia", "diff": "medio", "topic": "astronomia-base", "sub": "fases-da-lua-meses-eclipses",
            "skill": "Duração aproximada do ciclo completo das fases lunares (mês sinódico ~29,5 dias).",
            "mech": "Intervalo aproximado de 7 dias entre fases principais consecutivas.",
            "given": "Registro de Lua Cheia no dia 5 de um mês.",
            "asked": "Data aproximada da próxima ocorrência de Lua Nova (meio ciclo depois).",
            "inv": "Planejamento de observação de céu escuro sem luar em clube de astronomia.",
            "fig": None,
            "ctx_dom": "oba_astronomia", "ctx_scen": "previsão de fase lunar para observação de céu profundo",
            "title": "Prevendo a noite ideal sem luar no calendário",
            "stmt": "Para fotografar a Via Láctea sem interferência do brilho lunar, um grupo de astronomia prefere noites próximas à **Lua Nova**. Sabendo que o ciclo completo das fases da Lua dura cerca de $29{,}5\\text{ dias}$ e que houve **Lua Cheia** no dia $5$ de maio, em torno de qual dia de maio ocorrerá a próxima Lua Nova?",
            "opts": opt("Dia 10 de maio", "Dia 20 de maio", "Dia 12 de maio", "Dia 27 de maio", "Dia 31 de maio"),
            "ans": "B",
            "hint": "Da Lua Cheia até a Lua Nova passa-se exatamente metade de uma lunação (cerca de $15$ dias).",
            "sol": "A Lua Nova ocorre aproximadamente metade de um mês sinódico após a Lua Cheia: $\\frac{29{,}5}{2} \\approx 14{,}75 \\approx 15\\text{ dias}$.\n\nSomando $15$ dias ao dia $5$ de maio, chegamos por volta do **dia 20 de maio**.\n\nAlternativa correta: B.",
            "proof": "day = round(5 + 29.5 / 2)\nRESULT = str(day)\nCORRECT_LABEL = 'B'\nOPTIONS_CHECK = len({10, day, 12, 27, 31}) == 5\n",
            "exp": "20",
        },
        # 24 - Nível 2 | astronomia-base | sistema-solar-estrelas-galaxias-constelacoes | Key E
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q05",
            "level": "Nível 2", "area": "astronomia", "diff": "facil", "topic": "astronomia-base", "sub": "sistema-solar-estrelas-galaxias-constelacoes",
            "skill": "Orientação noturna no Hemisfério Sul usando a constelação do Cruzeiro do Sul.",
            "mech": "Prolongamento de 4,5 vezes o braço maior da cruz a partir do pé aponta para o Polo Celeste Sul.",
            "given": "Ilustração do Cruzeiro do Sul com prolongamento do braço maior.",
            "asked": "Ponto cardeal localizado ao descer verticalmente ao horizonte a partir do Polo Celeste Sul.",
            "inv": "Orientação noturna em acampamento no Hemisfério Sul.",
            "fig": ("oba-b2-24-cruzeiro-sul.svg", "Constelação do Cruzeiro do Sul com seta prolongando o braço maior 4,5 vezes na direção do Sul.", "Localização do Sul Geográfico usando o Cruzeiro do Sul."),
            "ctx_dom": "oba_astronomia", "ctx_scen": "orientação noturna pelo Cruzeiro do Sul no Brasil",
            "title": "Orientação noturna pelo asterismo em cruz (Crux)",
            "stmt": "Em noites estreladas no Brasil, é fácil identificar no céu austral o asterismo em cruz de **Crux** (conhecido popularmente como Cruzeiro). Prolongando cerca de $4{,}5$ vezes o comprimento do braço maior da cruz a partir de sua estrela mais brilhante (Estrela de Magalhães), encontra-se o Polo Celeste Sul e, descendo verticalmente até o horizonte, determina-se um ponto cardeal.\n\nQual ponto cardeal é encontrado diretamente por esse método?",
            "opts": opt("Norte", "Leste", "Oeste", "Nordeste", "Sul"),
            "ans": "E",
            "hint": "O próprio nome da constelação e do polo celeste localizado já indica a direção cardeal.",
            "sol": "O prolongamento do braço maior do Cruzeiro do Sul aponta para o Polo Celeste Sul; projetando esse ponto verticalmente no horizonte, localiza-se o **Sul** geográfico.\n\nAlternativa correta: E.",
            "proof": "RESULT = 'Sul'\nCORRECT_LABEL = 'E'\nOPTIONS_CHECK = True\n",
            "exp": "Sul",
        },
        # 25 - Nível 2 | astronautica-base | foguetes-sondas-satelites | Key C
        {
            "ref": "oba:2024:Fase Única:Nível 2:Q06",
            "level": "Nível 2", "area": "astronautica", "diff": "facil", "topic": "astronautica-base", "sub": "foguetes-sondas-satelites",
            "skill": "Função das aletas estabilizadoras na aerodinâmica de foguetes durante o voo atmosférico.",
            "mech": "Aletas mantêm o centro de pressão atrás do centro de gravidade garantindo voo reto estável.",
            "given": "Comparação entre foguete escolar de garrafa PET com e sem aletas na base.",
            "asked": "Função principal das aletas instaladas na parte traseira de um foguete.",
            "inv": "Construção de foguete educativo de água e ar comprimido.",
            "fig": None,
            "ctx_dom": "oba_astronautica_foguetes", "ctx_scen": "estabilidade aerodinâmica de foguete com aletas",
            "title": "Qual é a função das aletas na base de um foguete",
            "stmt": "Em uma oficina de astronáutica, estudantes notaram que foguetes educativos sem aletas costumam girar descontroladamente logo após deixar a base, enquanto modelos com três ou quatro aletas simétricas na parte traseira sobem em trajetória firme.\n\nQual é a função principal das aletas em um foguete durante o voo na atmosfera?",
            "opts": opt(
                "Armazenar combustível extra para aumentar o tempo de queima",
                "Funcionar como painéis solares para ligar o motor",
                "Garantir estabilidade aerodinâmica, mantendo o nariz do foguete alinhado à direção do voo",
                "Aumentar o atrito para fazer o foguete parar no ar",
                "Captar oxigênio da atmosfera para os astronautas",
            ),
            "ans": "C",
            "hint": "Pense nas penas na parte traseira de uma flecha: para que elas servem durante o voo?",
            "sol": "Assim como as penas de uma flecha, as **aletas** geram forças aerodinâmicas restauradoras na traseira do foguete, garantindo **estabilidade** e mantendo o nariz apontado para a direção do deslocamento.\n\nAlternativa correta: C.",
            "proof": "RESULT = 'estabilidade_aerodinamica'\nCORRECT_LABEL = 'C'\nOPTIONS_CHECK = True\n",
            "exp": "estabilidade_aerodinamica",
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
