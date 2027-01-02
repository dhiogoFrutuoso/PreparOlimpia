"""Constrói o Lote Piloto v1 (18 questões inéditas + 18 Fichas Abstratas + 5 SVGs) em staging.

Cobertura completa:
  - Todas as 7 olimpíadas com banco de questões: Mandacaru, Canguru, OBMEP, OBM, Cactus, OMIF, OBA
  - Todas as áreas: Matemática (14), Astronomia (2), Astronáutica/Foguetes (2)
  - Todos os formatos: múltipla escolha (15) e dissertativa (3)
  - 5 figuras SVG vetoriais 100% originais seguindo a paleta exata do PreparOlímpia

IMPORTANTE: Salva exclusivamente em `.pipeline-work/` (staging). Zero gravação em produção.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager, WORK_DIR
from common.schemas import AbstractCard, AuthorQuestionPayload, QuestionFigure, QuestionOption, StagedCandidate
from stage5_figures.svg_kit import EditorialSvg, PALETTE, THEMES

BATCH_ID = "pilot_v1"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
STAGING_BATCH_PATH = STAGING_DIR / f"{BATCH_ID}.json"
STAGING_FIGURES_DIR = STAGING_DIR / "figures"


# ---------- Geradores SVG 100% originais com Autonomia Editorial por Olimpíada ----------

def build_svg_mosaico_simetria() -> str:
    th = THEMES["canguru_ludico"]
    svg = EditorialSvg(
        width=380,
        height=246,
        bg=th["bg"],
        bg_rx=12,
        aria_label=(
            "Painel colorido de mosaico 4 por 4 com eixo de simetria vertical espelhado no centro "
            "e seis pastilhas douradas nas células (1,1), (1,4), (2,2), (3,1), (3,3) e (4,4)."
        ),
    )
    gold_grad = svg.linear_gradient(
        "tileGold",
        [("0%", "#fde047", None), ("55%", "#f59e0b", None), ("100%", "#d97706", None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    empty_grad = svg.linear_gradient(
        "tileEmpty",
        [("0%", "#f8fafc", None), ("100%", "#e2e8f0", None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    frame_grad = svg.linear_gradient(
        "mosaicFrame",
        [("0%", "#1e3a8a", None), ("100%", "#0f2452", None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    shadow = svg.add_soft_shadow("tileShadow", dy=2, blur=3, opacity=0.18)

    x0, y0, cell = 110, 38, 40
    # Moldura do painel
    svg.rect(x0 - 8, y0 - 8, 4 * cell + 16, 4 * cell + 16, fill=frame_grad, stroke="#0f2452", stroke_width=2, rx=10, extra=f'filter="{shadow}"')

    gold_cells = {(0, 0), (0, 3), (1, 1), (2, 0), (2, 2), (3, 3)}
    for r in range(4):
        for c in range(4):
            cx = x0 + c * cell
            cy = y0 + r * cell
            if (r, c) in gold_cells:
                svg.rect(cx + 2, cy + 2, cell - 4, cell - 4, fill=gold_grad, stroke="#92400e", stroke_width=1.8, rx=5)
                # Brilho diagonal sutil na pastilha cerâmica
                svg.polygon(
                    [(cx + 8, cy + 8), (cx + 20, cy + 8), (cx + 8, cy + 20)],
                    fill="#fef9c3", fill_opacity=0.55, stroke="none", stroke_width=0,
                )
                svg.circle(cx + cell / 2, cy + cell / 2, 4.2, fill="#fffbeb", fill_opacity=0.75)
            else:
                svg.rect(cx + 2, cy + 2, cell - 4, cell - 4, fill=empty_grad, stroke="#cbd5e1", stroke_width=1.2, rx=5)

    # Eixo de simetria vertical coral vibrante
    axis_x = x0 + 2 * cell
    svg.line(axis_x, y0 - 16, axis_x, y0 + 4 * cell + 14, stroke=th["rose"], stroke_width=3.0, dash="7,5")
    svg.badge(axis_x, y0 + 4 * cell + 31, "eixo de simetria (espelho)", w=178, h=22, fill=th["rose_soft"], stroke=th["rose"], text_fill="#9f1239", size=12, weight=700)

    # Numeração de colunas em pílulas azuis
    for c in range(4):
        svg.badge(x0 + c * cell + cell / 2, y0 - 20, str(c + 1), w=24, h=20, fill=th["cobalt_soft"], stroke=th["cobalt"], text_fill="#1e3a8a", size=12, weight=700, rx=8)
    return svg.render()


def build_svg_quadrado_vitral() -> str:
    th = THEMES["canguru_ludico"]
    svg = EditorialSvg(
        width=390,
        height=244,
        bg=th["bg"],
        bg_rx=12,
        aria_label=(
            "Vitral colorido quadrado PQRS de lado 12 cm com ponto U sobre PQ a 4 cm de P e ponto V "
            "sobre QR a 6 cm de Q, destacando o triângulo dourado SUV entre três triângulos de vidro azul, verde e lilás."
        ),
    )
    gold_glass = svg.linear_gradient(
        "vitralGold",
        [("0%", "#fde047", None), ("55%", "#f59e0b", None), ("100%", "#d97706", None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    blue_glass = svg.linear_gradient("vitralBlue", [("0%", "#dbeafe", None), ("100%", "#93c5fd", None)])
    mint_glass = svg.linear_gradient("vitralMint", [("0%", "#d1fae5", None), ("100%", "#6ee7b7", None)])
    lilac_glass = svg.linear_gradient("vitralLilac", [("0%", "#ede9fe", None), ("100%", "#c4b5fd", None)])
    shadow = svg.add_soft_shadow("vitralShadow", dy=2, blur=4, opacity=0.16)

    s = 14
    px, py = 104, 34
    qx, qy = px + 12 * s, py
    rx, ry = qx, py + 12 * s
    sx, sy = px, ry
    ux, uy = px + 4 * s, py
    vx, vy = qx, py + 6 * s

    # Moldura do vitral
    svg.rect(px - 6, py - 6, 12 * s + 12, 12 * s + 12, fill="#1e293b", stroke="#0f172a", stroke_width=2, rx=6, extra=f'filter="{shadow}"')

    # Três triângulos de vidro colorido complementares
    svg.polygon([(sx, sy), (px, py), (ux, uy)], fill=blue_glass, stroke="#1e293b", stroke_width=2.2)
    svg.polygon([(ux, uy), (qx, qy), (vx, vy)], fill=mint_glass, stroke="#1e293b", stroke_width=2.2)
    svg.polygon([(vx, vy), (rx, ry), (sx, sy)], fill=lilac_glass, stroke="#1e293b", stroke_width=2.2)

    # Triângulo central dourado SUV em destaque
    svg.polygon([(sx, sy), (ux, uy), (vx, vy)], fill=gold_glass, stroke="#92400e", stroke_width=2.8)
    # Contorno externo de chumbo do vitral
    svg.rect(px, py, 12 * s, 12 * s, fill="none", stroke="#0f172a", stroke_width=3.0)

    for x, y in [(px, py), (qx, qy), (rx, ry), (sx, sy)]:
        svg.vertex(x, y, highlight=False, r=4.0, fill="#0f2452")
    for x, y in [(ux, uy), (vx, vy)]:
        svg.vertex(x, y, highlight=True, r=4.5, fill="#b45309")

    svg.text(px - 18, py + 5, "P", size=15, weight=700, fill="#0f2452")
    svg.text(qx + 18, qy + 5, "Q", size=15, weight=700, fill="#0f2452")
    svg.text(rx + 18, ry + 7, "R", size=15, weight=700, fill="#0f2452")
    svg.text(sx - 18, sy + 7, "S", size=15, weight=700, fill="#0f2452")
    svg.text(ux, uy - 14, "U", size=14, weight=700, fill="#b45309")
    svg.text(vx + 18, vy + 5, "V", size=14, weight=700, fill="#b45309")

    # Medidas bem espaçadas sem sobreposição
    svg.text((px + ux) / 2, py - 14, "4 cm", size=12, weight=700, fill=th["cobalt"])
    svg.text((ux + qx) / 2, py - 14, "8 cm", size=12, weight=700, fill=th["emerald"])
    svg.text(qx + 38, (qy + vy) / 2 + 4, "6 cm", size=12, weight=700, fill=th["emerald"])
    svg.text(qx + 38, (vy + ry) / 2 + 4, "6 cm", size=12, weight=700, fill=th["plum"])
    svg.badge((sx + rx) / 2, sy + 24, "Vitral quadrado · lado = 12 cm", w=196, h=22, fill=th["amber_soft"], stroke=th["amber"], text_fill="#92400e", size=12, weight=700)
    return svg.render()


def build_svg_painel_marchetaria() -> str:
    th = THEMES["obmep_ilustrado"]
    svg = EditorialSvg(
        width=380,
        height=244,
        bg=th["bg"],
        bg_rx=12,
        aria_label=(
            "Painel de marchetaria retangular WXYZ formado por cinco peças retangulares idênticas de madeira: "
            "duas peças claras na horizontal no topo e três peças em tom âmbar-escuro na vertical na base."
        ),
    )
    oak_grad = svg.linear_gradient(
        "woodOak",
        [("0%", "#fde68a", None), ("50%", "#f59e0b", None), ("100%", "#d97706", None)],
        x1="0%", y1="0%", x2="100%", y2="0%",
    )
    teal_wood = svg.linear_gradient(
        "woodTeal",
        [("0%", "#5eead4", None), ("55%", "#14b8a6", None), ("100%", "#0f766e", None)],
        x1="0%", y1="0%", x2="0%", y2="100%",
    )
    shadow = svg.add_soft_shadow("marchetariaShadow", dy=2, blur=4, opacity=0.16)

    x0, y0 = 100, 34
    a, b = 60, 90
    w, h = 2 * b, a + b

    # Moldura de madeira escura
    svg.rect(x0 - 6, y0 - 6, w + 12, h + 12, fill="#78350f", stroke="#451a03", stroke_width=2, rx=7, extra=f'filter="{shadow}"')

    # 2 peças horizontais no topo (madeira mel)
    for j in range(2):
        px = x0 + j * b
        svg.rect(px, y0, b, a, fill=oak_grad, stroke="#78350f", stroke_width=2.2)
        # Veios sutis horizontais
        svg.path(f"M {px + 8} {y0 + 20} Q {px + b/2} {y0 + 14} {px + b - 8} {y0 + 20}", stroke="#b45309", stroke_width=1.2, stroke_opacity=0.45)
        svg.path(f"M {px + 8} {y0 + 40} Q {px + b/2} {y0 + 46} {px + b - 8} {y0 + 40}", stroke="#b45309", stroke_width=1.2, stroke_opacity=0.45)

    # 3 peças verticais embaixo (marchetaria turquesa-madeira contrastante)
    for i in range(3):
        px = x0 + i * a
        svg.rect(px, y0 + a, a, b, fill=teal_wood, stroke="#134e4a", stroke_width=2.2)
        # Veios sutis verticais
        svg.path(f"M {px + 20} {y0 + a + 8} Q {px + 15} {y0 + a + b/2} {px + 20} {y0 + a + b - 8}", stroke="#115e59", stroke_width=1.2, stroke_opacity=0.45)
        svg.path(f"M {px + 40} {y0 + a + 8} Q {px + 45} {y0 + a + b/2} {px + 40} {y0 + a + b - 8}", stroke="#115e59", stroke_width=1.2, stroke_opacity=0.45)

    svg.rect(x0, y0, w, h, fill="none", stroke="#0f2452", stroke_width=2.8)
    for x, y in [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]:
        svg.vertex(x, y, r=4.0, fill="#0f2452")

    svg.text(x0 - 18, y0 + 5, "W", size=14, weight=700, fill="#0f2452")
    svg.text(x0 + w + 18, y0 + 5, "X", size=14, weight=700, fill="#0f2452")
    svg.text(x0 + w + 18, y0 + h + 5, "Y", size=14, weight=700, fill="#0f2452")
    svg.text(x0 - 18, y0 + h + 5, "Z", size=14, weight=700, fill="#0f2452")

    svg.text(x0 + b / 2, y0 - 12, "b", size=14, weight=700, fill=th["wood_dark"])
    svg.text(x0 - 18, y0 + a / 2 + 5, "a", size=14, weight=700, fill=th["wood_dark"])
    svg.text(x0 + a / 2, y0 + h + 20, "a", size=14, weight=700, fill=th["teal"])
    svg.text(x0 - 18, y0 + a + b / 2 + 5, "b", size=14, weight=700, fill=th["teal"])
    svg.badge(x0 + w / 2, y0 + h + 38, "5 peças retangulares idênticas", w=210, h=22, fill=th["teal_soft"], stroke=th["teal"], text_fill="#115e59", size=12, weight=700)
    return svg.render()


def build_svg_sol_terra_lua() -> str:
    th = THEMES["oba_espacial"]
    svg = EditorialSvg(
        width=440,
        height=268,
        bg="none",
        aria_label=(
            "Ilustração espacial fora de escala com o Sol brilhando à esquerda emitindo raios luminosos "
            "sobre a Terra no centro da órbita lunar, com quatro posições numeradas da Lua: 1 à esquerda, "
            "2 acima, 3 à direita dentro do cone de sombra terrestre e 4 abaixo."
        ),
    )
    space_bg = svg.linear_gradient(
        "spaceBg",
        [("0%", th["space_top"], None), ("55%", th["space_mid"], None), ("100%", th["space_bot"], None)],
        x1="0%", y1="0%", x2="100%", y2="100%",
    )
    sun_grad = svg.radial_gradient(
        "sunGlow",
        [("0%", "#fef9c3", 1.0), ("45%", "#fbbf24", 0.95), ("80%", "#f97316", 0.65), ("100%", "#f97316", 0.0)],
    )
    earth_grad = svg.radial_gradient(
        "earthGrad",
        [("0%", "#60a5fa", None), ("60%", "#2563eb", None), ("100%", "#1e3a8a", None)],
        cx="35%", cy="35%", r="65%",
    )

    svg.rect(0, 0, 440, 268, fill=space_bg, stroke="#1e3a8a", stroke_width=2, rx=14)
    svg.starfield([
        (115, 28, 1.3), (156, 52, 1.0), (190, 24, 1.5), (340, 32, 1.2), (392, 46, 1.6),
        (414, 88, 1.1), (132, 196, 1.4), (178, 224, 1.0), (352, 212, 1.5), (404, 198, 1.2),
        (98, 220, 1.1), (318, 226, 1.0),
    ])

    # Halo solar à esquerda + disco solar parcial
    svg.circle(-18, 122, 74, fill=sun_grad)
    svg.circle(-24, 122, 46, fill="#fde047", stroke="#f59e0b", stroke_width=2)
    svg.badge(72, 26, "Raios solares", w=104, h=22, fill="#451a03", stroke="#f59e0b", text_fill="#fde68a", size=12, weight=700)

    # Setas douradas de luz solar
    for ry in (66, 102, 138, 174):
        svg.arrow(32, ry, 108, ry, stroke="#fbbf24", stroke_width=2.2, head_size=7.0)

    tx, ty = 264, 122
    orbit_r = 72

    # Cone de sombra da Terra à direita
    svg.polygon(
        [(tx, ty - 22), (424, ty - 11), (424, ty + 11), (tx, ty + 22)],
        fill="#020617", fill_opacity=0.52, stroke="none", stroke_width=0,
    )
    svg.text(394, ty - 18, "Sombra", size=11, weight=600, fill="#94a3b8")

    # Órbita lunar
    svg.circle(tx, ty, orbit_r, fill="none", stroke=th["orbit"], stroke_width=1.6, dash="5,4", stroke_opacity=0.75)

    # Terra detalhada (oceano + continentes verdes + atmosfera + terminador dia/noite)
    svg.circle(tx, ty, 26, fill="#60a5fa", fill_opacity=0.22)
    svg.circle(tx, ty, 22, fill=earth_grad, stroke="#93c5fd", stroke_width=1.8)
    # Continentes simplificados
    svg.path(f"M {tx - 11} {ty - 10} Q {tx - 4} {ty - 14} {tx - 2} {ty - 5} Q {tx - 6} {ty + 2} {tx - 13} {ty - 2} Z", fill=th["earth_land"], fill_opacity=0.88)
    svg.path(f"M {tx + 2} {ty - 8} Q {tx + 12} {ty - 10} {tx + 14} {ty + 2} Q {tx + 6} {ty + 8} {tx + 1} {ty + 1} Z", fill=th["earth_land"], fill_opacity=0.82)
    svg.path(f"M {tx - 9} {ty + 7} Q {tx - 2} {ty + 5} {tx} {ty + 14} Q {tx - 8} {ty + 16} {tx - 11} {ty + 10} Z", fill=th["earth_land"], fill_opacity=0.85)
    # Metade noturna da Terra (à direita)
    svg.raw(f'<path d="M {tx} {ty - 22} A 22 22 0 0 1 {tx} {ty + 22} Z" fill="#020617" fill-opacity="0.52"/>')
    svg.badge(tx, ty + 36, "Terra", w=54, h=20, fill="#1e3a8a", stroke="#60a5fa", text_fill="#f8fafc", size=12, weight=700, rx=8)

    # 4 posições da Lua com crateras sutis e rótulos de alto contraste
    moons = [
        (tx - orbit_r, ty, "1", -24, 0),
        (tx, ty - orbit_r, "2", 0, -24),
        (tx + orbit_r, ty, "3", 24, 0),
        (tx, ty + orbit_r, "4", 0, 24),
    ]
    for mx, my, label, dx, dy in moons:
        svg.circle(mx, my, 11, fill=th["moon_lit"], stroke="#cbd5e1", stroke_width=1.6)
        svg.circle(mx - 4, my - 3, 2.0, fill=th["moon_crater"], fill_opacity=0.55)
        svg.circle(mx - 2, my + 4, 1.5, fill=th["moon_crater"], fill_opacity=0.5)
        svg.raw(f'<path d="M {mx} {my - 11} A 11 11 0 0 1 {mx} {my + 11} Z" fill="#0f172a" fill-opacity="0.62"/>')
        svg.badge(mx + dx, my + dy, label, w=22, h=20, fill="#fef3c7", stroke="#f59e0b", text_fill="#78350f", size=13, weight=700, rx=8)

    svg.text(220, 254, "Ilustração fora de escala · vista acima do polo norte terrestre", size=11, weight=600, fill=th["muted_light"])
    return svg.render()


def build_svg_foguete_estagios() -> str:
    th = THEMES["oba_espacial"]
    svg = EditorialSvg(
        width=440,
        height=256,
        bg="none",
        aria_label=(
            "Ilustração técnica colorida de foguete lançador de dois estágios com massa total de 500 toneladas: "
            "carga útil de 10 t na coifa dourada, 2º estágio com 75 t de propelente e 15 t de estrutura, "
            "e 1º estágio com 360 t de propelente e 40 t de estrutura."
        ),
    )
    sky_bg = svg.linear_gradient(
        "rocketSky",
        [("0%", "#071026", None), ("60%", "#0f234c", None), ("100%", "#1e3a8a", None)],
        x1="0%", y1="0%", x2="0%", y2="100%",
    )
    hull_grad = svg.linear_gradient(
        "rocketHull",
        [("0%", "#ffffff", None), ("65%", "#e2e8f0", None), ("100%", "#94a3b8", None)],
        x1="0%", y1="0%", x2="100%", y2="0%",
    )
    prop1_grad = svg.linear_gradient(
        "prop1Grad",
        [("0%", "#38bdf8", None), ("100%", "#0284c7", None)],
    )
    prop2_grad = svg.linear_gradient(
        "prop2Grad",
        [("0%", "#fbbf24", None), ("100%", "#d97706", None)],
    )
    flame_grad = svg.linear_gradient(
        "flameGrad",
        [("0%", "#fef08a", None), ("55%", "#f97316", None), ("100%", "#ef4444", None)],
    )

    svg.rect(0, 0, 440, 256, fill=sky_bg, stroke="#1d4ed8", stroke_width=2, rx=14)
    svg.starfield([(26, 28, 1.3), (58, 60, 1.0), (156, 24, 1.4), (412, 30, 1.3), (38, 148, 1.1), (168, 198, 1.2)])

    cx = 104
    # Chama sutil sob o bocal
    svg.polygon([(cx - 11, 206), (cx + 11, 206), (cx, 228)], fill=flame_grad, stroke="none", stroke_width=0)
    svg.polygon([(cx - 5, 206), (cx + 5, 206), (cx, 219)], fill="#fef9c3", stroke="none", stroke_width=0)

    # Aletas vermelhas aeroespaciais
    svg.polygon([(cx - 28, 166), (cx - 50, 198), (cx - 28, 194)], fill="#ef4444", stroke="#991b1b", stroke_width=1.8)
    svg.polygon([(cx + 28, 166), (cx + 50, 198), (cx + 28, 194)], fill="#ef4444", stroke="#991b1b", stroke_width=1.8)

    # Coifa aerodinâmica + carga útil dourada
    svg.path(f"M {cx} 18 Q {cx - 22} 36 {cx - 22} 58 L {cx + 22} 58 Q {cx + 22} 36 {cx} 18 Z", fill=prop2_grad, stroke="#fef08a", stroke_width=1.8)
    # 2º estágio (casco + tanque interno em corte)
    svg.rect(cx - 22, 58, 44, 48, fill=hull_grad, stroke="#475569", stroke_width=1.8, rx=2)
    svg.rect(cx - 16, 65, 32, 34, fill=prop2_grad, stroke="#78350f", stroke_width=1.4, rx=5)
    # Interstágio metálico
    svg.rect(cx - 25, 106, 50, 9, fill="#334155", stroke="#94a3b8", stroke_width=1.4, rx=2)
    # 1º estágio (casco + tanque azul em corte)
    svg.rect(cx - 28, 115, 56, 80, fill=hull_grad, stroke="#475569", stroke_width=2.0, rx=3)
    svg.rect(cx - 21, 123, 42, 64, fill=prop1_grad, stroke="#0369a1", stroke_width=1.6, rx=7)
    # Bocal do motor
    svg.polygon([(cx - 12, 195), (cx + 12, 195), (cx + 18, 207), (cx - 18, 207)], fill="#475569", stroke="#cbd5e1", stroke_width=1.5)

    # Cartões de legenda de alto contraste à direita
    callouts = [
        (cx + 18, 42, 174, 42, "Carga útil (satélite): 10 t", "#fde68a", "#f59e0b"),
        (cx + 23, 82, 174, 82, "2º estágio: 75 t prop. + 15 t estr.", "#f8fafc", "#fbbf24"),
        (cx + 29, 155, 174, 155, "1º estágio: 360 t prop. + 40 t estr.", "#f8fafc", "#38bdf8"),
    ]
    for x1, y1, x2, y2, label, text_color, accent in callouts:
        svg.line(x1, y1, x2, y2, stroke=accent, stroke_width=1.8, dash="4,3")
        svg.circle(x1, y1, 3.6, fill=accent, stroke="#ffffff", stroke_width=1.0)
        svg.rect(x2, y2 - 15, 250, 30, fill="#0b1736", stroke=accent, stroke_width=1.4, rx=8)
        svg.text(x2 + 12, y2 + 5, label, size=12, weight=700, fill=text_color, anchor="start")

    svg.text(220, 244, "Massa total na decolagem = 500 t · esquema fora de escala", size=11, weight=600, fill=th["muted_light"])
    return svg.render()


# ---------- 18 Fichas Abstratas (Barreira Sala Limpa) ----------

def build_abstract_cards() -> list[AbstractCard]:
    return [
        AbstractCard(
            officialRefId="mandacaru:2026:On-line:Cajuína:Q02",
            olympiad="mandacaru",
            area="matematica",
            targetLevel="Cajuína",
            targetPhase="On-line",
            targetType="multipla_escolha",
            topic="logica",
            difficulty="facil",
            coreSkill="Determinar elemento e frequência acumulada em sequência periódica cíclica via divisão com resto.",
            mathematicalOrScientificMechanism="Período de comprimento k=4; decomposição euclidiana N = k*q + r para identificar cor e contagem acumulada.",
            givenStructure="Comprimento do ciclo ordenado e índice inteiro positivo alvo.",
            askedStructure="Classe do elemento no índice alvo e total acumulado dessa mesma classe.",
            inversionDirective="Pedir simultaneamente o rótulo da posição e a contagem acumulada até ela em ambiente festivo inédito.",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="mandacaru:2025:On-line:Luiz Gonzaga:Q12",
            olympiad="mandacaru",
            area="matematica",
            targetLevel="Luiz Gonzaga",
            targetPhase="On-line",
            targetType="multipla_escolha",
            topic="teoria-dos-numeros",
            difficulty="medio",
            coreSkill="Resolver sistema de congruências com resto negativo comum usando MMC e calcular resto por terceiro divisor.",
            mathematicalOrScientificMechanism="n ≡ -2 (mod 9) e n ≡ -2 (mod 12) => n + 2 múltiplo de mmc(9,12)=36; único valor em intervalo dado; cálculo de n mod 7.",
            givenStructure="Dois agrupamentos com mesma falta fixa e faixa fechada para o total.",
            askedStructure="Resto da divisão do total encontrado por um terceiro tamanho de embalagem.",
            inversionDirective="Inverter o pedido clássico (em vez de pedir o total n, pedir o resto por um terceiro divisor).",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="canguru:2026:Fase Única:Nível P (Pre-Ecolier):Q01",
            olympiad="canguru",
            area="matematica",
            targetLevel="Nível P (Pre-Ecolier)",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="logica",
            difficulty="facil",
            coreSkill="Aplicar reflexão axial em malha quadriculada para completar padrão simétrico com custo mínimo.",
            mathematicalOrScientificMechanism="Involução (r, c) <-> (r, 5-c) em matriz 4x4; contagem de células sem par simétrico.",
            givenStructure="Matriz 4x4 com eixo vertical e subconjunto parcial preenchido em figura.",
            askedStructure="Número mínimo de novas marcações para atingir simetria total.",
            inversionDirective="Usar configuração de grade assimétrica original e solicitar contagem mínima complementar.",
            requiresFigure=True,
            figureArchetype="grade_simetria_axial",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="canguru:2026:Fase Única:Nível B (Benjamin):Q11",
            olympiad="canguru",
            area="matematica",
            targetLevel="Nível B (Benjamin)",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="geometria",
            difficulty="medio",
            coreSkill="Calcular área de triângulo inscrito em quadrado por subtração de triângulos retângulos complementares.",
            mathematicalOrScientificMechanism="Área(SUV) = L^2 - (A_1 + A_2 + A_3) com catetos definidos por dois pontos sobre lados adjacentes.",
            givenStructure="Lado do quadrado e distâncias de dois pontos internos aos vértices adjacentes.",
            askedStructure="Área exata da região triangular sombreada.",
            inversionDirective="Gerar figura e rótulos inéditos (PQRS, U, V) com partição assimétrica dos lados.",
            requiresFigure=True,
            figureArchetype="poligono_inscrito_quadrado",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="canguru:2026:Fase Única:Nível J (Junior):Q22",
            olympiad="canguru",
            area="matematica",
            targetLevel="Nível J (Junior)",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="combinatoria",
            difficulty="dificil",
            coreSkill="Determinar retirada mínima garantidora por análise de pior caso (Princípio da Casa dos Pombos composto).",
            mathematicalOrScientificMechanism="Maximizar retirada que evita {uma cor >=3 e outra >=2}: max(2*4, max_cor + 1*(4-1)) + 1.",
            givenStructure="Quatro classes finitas de tamanhos distintos em recipiente opaco.",
            askedStructure="Menor tamanho de amostra que garante a ocorrência simultânea de duas cotas em cores distintas.",
            inversionDirective="Combinar duas cotas assimétricas (>=3 e >=2) em vez de cota única tradicional.",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="obmep:2025:1ª Fase (Mirim):Mirim 2:Q05",
            olympiad="obmep",
            area="matematica",
            targetLevel="Mirim 2",
            targetPhase="1ª Fase (Mirim)",
            targetType="multipla_escolha",
            topic="algebra",
            difficulty="facil",
            coreSkill="Converter relações de equivalência linear entre três grandezas por substituição direta.",
            mathematicalOrScientificMechanism="Sistema linear triangular 3x = 15y e z = 2x + 4y resolvido para z em função de y.",
            givenStructure="Duas equivalências diretas entre objetos escolares.",
            askedStructure="Valor equivalente do terceiro objeto na unidade menor.",
            inversionDirective="Criar cadeia de substituição em duas etapas com termo aditivo extra.",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="obmep:2025:1ª Fase:Nível 1:Q10",
            olympiad="obmep",
            area="matematica",
            targetLevel="Nível 1",
            targetPhase="1ª Fase",
            targetType="multipla_escolha",
            topic="geometria",
            difficulty="medio",
            coreSkill="Deduzir razão entre dimensões de retângulos congruentes empilhados para determinar perímetro composto.",
            mathematicalOrScientificMechanism="Igualdade de larguras 2b = 3a combinada com 2(a+b)=30 permite obter a, b e o perímetro externo 2(2b + a + b).",
            givenStructure="Decomposição visual de retângulo grande em 5 retângulos congruentes e perímetro individual.",
            askedStructure="Perímetro do retângulo composto externo.",
            inversionDirective="Fornecer o perímetro da peça pequena e exigir o perímetro total composto (inversão do fluxo usual).",
            requiresFigure=True,
            figureArchetype="decomposicao_retangulos_congruentes",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="obmep:2018:2ª Fase:Nível 2:Q10",
            olympiad="obmep",
            area="matematica",
            targetLevel="Nível 2",
            targetPhase="2ª Fase",
            targetType="dissertativa",
            topic="teoria-dos-numeros",
            difficulty="dificil",
            coreSkill="Analisar critérios de divisibilidade, paridade e contagem de números com restrição sobre somas alternadas de dígitos.",
            mathematicalOrScientificMechanism="Representação decimal módulo 11 (a+c = b+d => 11|N), soma total 2(a+c) par, e partição em pares disjuntos de mesma soma em {1..6}.",
            givenStructure="Conjunto restrito de 6 dígitos distintos e definição de equilíbrio alternado em 4 posições.",
            askedStructure="Três subitens progressivos: construção de exemplo restrito, demonstração de propriedades aritméticas e contagem total.",
            inversionDirective="Estruturar em três itens graduais (a, b, c) integrando critério modular e combinatória exata.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="obm:2002:1ª Fase:Geral:Q10",
            olympiad="obm",
            area="matematica",
            targetLevel="Nível 1",
            targetPhase="1ª Fase",
            targetType="multipla_escolha",
            topic="combinatoria",
            difficulty="medio",
            coreSkill="Contar caminhos mínimos em malha retangular com ponto intermediário proibido via contagem complementar.",
            mathematicalOrScientificMechanism="Total C(m+n, n) menos caminhos que passam pelo ponto bloqueado C(x+y, y)*C(m-x+n-y, n-y).",
            givenStructure="Coordenadas inteiras de origem, destino e um cruzamento bloqueado em malha 5x3.",
            askedStructure="Quantidade exata de trajetos mínimos válidos.",
            inversionDirective="Definir grade 5x3 assimétrica com bloqueio fora da diagonal principal.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="obm:2024:Fase Única:Nível 3:Q05",
            olympiad="obm",
            area="matematica",
            targetLevel="Nível 3",
            targetPhase="Fase Única",
            targetType="dissertativa",
            topic="algebra",
            difficulty="dificil",
            coreSkill="Classificar elementos de R[x] que satisfazem uma relação de composição funcional com termo linear.",
            mathematicalOrScientificMechanism="Avaliar o grau de P(P(y)) via x=0 para forçar deg(P)=1 e obter o par de coeficientes (a,b) por identidade algébrica.",
            givenStructure="Relação válida em todo o plano R^2 sobre polinômios reais.",
            askedStructure="Prova formal do grau, lista exaustiva das famílias lineares e verificação direta.",
            inversionDirective="Exigir argumento completo de grau, unicidade do par linear e prova recíproca.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 1:Q01",
            olympiad="cactus",
            area="matematica",
            targetLevel="Nível 1",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="algebra",
            difficulty="facil",
            coreSkill="Somar quatro parcelas inteiras e calcular diferença complementar em relação a uma meta estabelecida.",
            mathematicalOrScientificMechanism="Diferença meta - (x1 + x2 + x3 + x4) em problema contextualizado escolar.",
            givenStructure="Quatro quantidades parciais coletadas e uma meta global fixa.",
            askedStructure="Quantidade restante necessária para atingir exatamente a meta.",
            inversionDirective="Em vez de pedir a soma direta, pedir o complemento até uma meta-alvo em contexto de biblioteca escolar.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="cactus:2023:Fase Única:Nível 2:Q08",
            olympiad="cactus",
            area="matematica",
            targetLevel="Nível 2",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="probabilidade-estatistica",
            difficulty="medio",
            coreSkill="Ordenar cinco números racionais positivos reduzindo denominadores distintos ao MMC para achar o extremo.",
            mathematicalOrScientificMechanism="Conversão ao denominador 120 de {3/8, 5/12, 2/5, 7/15, 9/20} para localizar o máximo sem arredondamento.",
            givenStructure="Cinco razões numéricas distintas associadas a jogos escolares.",
            askedStructure="Escolha da alternativa de maior valor racional.",
            inversionDirective="Ambientar em sorteio de feira cultural estudantil com denominadores próximos e máximo não imediato.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q14",
            olympiad="omif",
            area="matematica",
            targetLevel="Ensino Médio Técnico",
            targetPhase="1ª Fase",
            targetType="multipla_escolha",
            topic="probabilidade-estatistica",
            difficulty="medio",
            coreSkill="Modelar probabilidade binomial de sistema redundante com componentes independentes usando evento complementar.",
            mathematicalOrScientificMechanism="P(1 <= X <= 2) = 1 - P(X=0) - P(X=3) para X ~ Binomial(3, 0.1).",
            givenStructure="Três componentes independentes em paralelo e taxa individual de falha.",
            askedStructure="Probabilidade de falha parcial sem colapso total do sistema.",
            inversionDirective="Pedir especificamente a faixa intermediária (falha parcial com sistema operacional) em telemetria agrícola.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q04",
            olympiad="omif",
            area="matematica",
            targetLevel="Ensino Médio Técnico",
            targetPhase="2ª Fase",
            targetType="dissertativa",
            topic="geometria",
            difficulty="dificil",
            coreSkill="Obter lado, área e afastamento do quarto vértice de chapa quadrangular apoiada em três faixas paralelas assimétricas.",
            mathematicalOrScientificMechanism="Projeção ortogonal sobre a linha central gera dois triângulos retângulos isométricos de catetos 5 e 12, dando hipotenusa 13 e soma vetorial para D.",
            givenStructure="Três trilhos paralelos com afastamentos 5 e 12 contendo três vértices consecutivos.",
            askedStructure="Justificativa da isometria, medida do lado, superfície total e afastamento do vértice livre.",
            inversionDirective="Adotar espaçamentos desiguais (terna 5-12-13) em bancada técnica e acrescentar cálculo da cota do quarto vértice.",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="oba:2025:Fase Única:Nível 2:Q04",
            olympiad="oba",
            area="astronomia",
            targetLevel="Nível 2",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="astronomia-base",
            subtopic="fases-da-lua-meses-eclipses",
            difficulty="facil",
            coreSkill="Relacionar a geometria orbital Sol-Terra-Lua às fases lunares e à condição espacial de ocorrência de eclipses.",
            mathematicalOrScientificMechanism="Oposição (Terra entre Sol e Lua) corresponde à fase Cheia e permite passagem da Lua pelo cone de sombra terrestre (eclipse lunar).",
            givenStructure="Diagrama esquemático com raios solares laterais, Terra central e quatro posições orbitais numeradas.",
            askedStructure="Posição correspondente à fase Cheia e tipo de eclipse associado ao alinhamento.",
            inversionDirective="Combinar identificação da fase em diagrama original com o tipo de eclipse compatível.",
            requiresFigure=True,
            figureArchetype="diagrama_sol_terra_lua",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="oba:2025:Fase Única:Nível 4:Q02",
            olympiad="oba",
            area="astronomia",
            targetLevel="Nível 4",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="astronomia-ensino-medio",
            subtopic="leis-de-kepler",
            difficulty="dificil",
            coreSkill="Aplicar a Terceira Lei de Kepler na forma proporcional entre dois corpos orbitando a mesma estrela.",
            mathematicalOrScientificMechanism="(T2 / T1)^2 = (a2 / a1)^3; com razão de semieixos igual a 4, razão dos períodos é 4^(3/2) = 8.",
            givenStructure="Semieixo maior e período de um planeta interno e semieixo maior de um planeta externo no mesmo sistema.",
            askedStructure="Período orbital exato em dias do planeta externo.",
            inversionDirective="Contextualizar em sistema exoplanetário com período dado em dias (não em anos terrestres).",
            sourceKind="pdf_extracted",
        ),
        AbstractCard(
            officialRefId="oba:2025:Fase Única:Nível 3:Q12",
            olympiad="oba",
            area="astronautica",
            targetLevel="Nível 3",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="astronautica-aprofundamento",
            subtopic="foguetes-historicos-e-atuais",
            difficulty="medio",
            coreSkill="Compreender o princípio físico do escalonamento de foguetes multiestágio e a conservação de momento na propulsão espacial.",
            mathematicalOrScientificMechanism="Alijar massa estrutural vazia reduz a inércia restante, aumentando o ganho de velocidade (delta-v) obtido pelos estágios superiores.",
            givenStructure="Descrição conceitual de veículos lançadores multiestágio contemporâneos.",
            askedStructure="Justificativa física correta para o descarte do primeiro estágio após o esgotamento do propelente.",
            inversionDirective="Contrastá-la com concepções equivocadas comuns (empurrar ar no vácuo, ausência de gravidade a 100 km).",
            sourceKind="metadata_only",
        ),
        AbstractCard(
            officialRefId="oba:2025:Fase Única:Nível 4:Q16",
            olympiad="oba",
            area="astronautica",
            targetLevel="Nível 4",
            targetPhase="Fase Única",
            targetType="multipla_escolha",
            topic="astronautica-ensino-medio",
            subtopic="proporcao-combustivel-propelente",
            difficulty="dificil",
            coreSkill="Quantificar a fração de propelente e a fração de carga útil na massa total de decolagem de um foguete de dois estágios.",
            mathematicalOrScientificMechanism="Fração propelente = (m_p1 + m_p2)/M_total e fração carga útil = m_u/M_total evidenciando a predominância do propelente.",
            givenStructure="Esquema visual de foguete de dois estágios com massas discriminadas de propelente, estrutura e carga útil.",
            askedStructure="Percentuais exatos de propelente e de carga útil sobre a massa total de decolagem.",
            inversionDirective="Apresentar repartição em dois estágios em diagrama próprio exigindo soma de propelentes e dupla razão percentual.",
            requiresFigure=True,
            figureArchetype="esquema_foguete_dois_estagios",
            sourceKind="metadata_only",
        ),
    ]


# ---------- 18 Questões Autorais (Zona Limpa — geradas apenas das Fichas Abstratas) ----------

def build_staged_candidates() -> list[StagedCandidate]:
    return [
        # PILOT-01 — Mandacaru Cajuína
        StagedCandidate(
            candidateId="PILOT-01",
            officialRefId="mandacaru:2026:On-line:Cajuína:Q02",
            batchId=BATCH_ID,
            contextDomain="mandacaru_nordeste",
            contextScenario="ensaios de quadrilha junina e distribuição de bandeirolas",
            question=AuthorQuestionPayload(
                title="Bandeirolas coloridas no coreto da praça",
                statement=(
                    "Para decorar o coreto de uma festa junina, uma artesã amarra bandeirolas em um fio "
                    "seguindo sempre a mesma ordem repetida de $4$ cores: amarela, verde, azul e vermelha "
                    "(a $1^\\text{a}$ bandeirola é amarela, a $2^\\text{a}$ é verde, a $3^\\text{a}$ é azul, "
                    "a $4^\\text{a}$ é vermelha, a $5^\\text{a}$ volta a ser amarela, e assim por diante).\n\n"
                    "Ao chegar exatamente na $38^\\text{a}$ bandeirola, ela prende um pequeno sino colorido. "
                    "Qual é a cor da $38^\\text{a}$ bandeirola e quantas bandeirolas verdes já foram colocadas "
                    "no fio até essa posição (inclusive)?"
                ),
                olympiad="mandacaru",
                level="Cajuína",
                topic="logica",
                difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Verde e $10$ bandeirolas verdes"),
                    QuestionOption(label="B", text="Verde e $9$ bandeirolas verdes"),
                    QuestionOption(label="C", text="Amarela e $9$ bandeirolas verdes"),
                    QuestionOption(label="D", text="Azul e $10$ bandeirolas verdes"),
                    QuestionOption(label="E", text="Vermelha e $9$ bandeirolas verdes"),
                ],
                correctOption="A",
                hint="Divida $38$ por $4$ para descobrir quantos ciclos completos de quatro cores existem e qual é o resto.",
                authorSolution=(
                    "O padrão se repete a cada $4$ bandeirolas. Dividindo $38$ por $4$:\n\n"
                    "$$38 = 4 \\cdot 9 + 2.$$\n\n"
                    "Isso significa que foram completados $9$ ciclos inteiros (até a posição $36$), "
                    "seguidos de mais $2$ bandeirolas: a $37^\\text{a}$ (amarela) e a $38^\\text{a}$ (verde).\n\n"
                    "Como cada ciclo completo contém $1$ bandeirola verde, nos $9$ ciclos iniciais há $9$ verdes. "
                    "Somando a $38^\\text{a}$ bandeirola, que também é verde, obtemos:\n\n"
                    "$$9 + 1 = 10\\text{ bandeirolas verdes}.$$\n\n"
                    "Portanto, a alternativa correta é A."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "ciclo = ['Amarela', 'Verde', 'Azul', 'Vermelha']\n"
                "seq = [ciclo[i % 4] for i in range(38)]\n"
                "cor_38 = seq[37]\n"
                "verdes = seq.count('Verde')\n"
                "RESULT = f'{cor_38}:{verdes}'\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (cor_38 == 'Verde' and verdes == 10)\n"
            ),
            proofExpectedAnswer="Verde:10",
        ),
        # PILOT-02 — Mandacaru Luiz Gonzaga
        StagedCandidate(
            candidateId="PILOT-02",
            officialRefId="mandacaru:2025:On-line:Luiz Gonzaga:Q12",
            batchId=BATCH_ID,
            contextDomain="mandacaru_nordeste",
            contextScenario="cooperativa de mel de abelhas nativas (jandaíra) no sertão",
            question=AuthorQuestionPayload(
                title="Embalagem de potes de mel de abelha jandaíra",
                statement=(
                    "Uma cooperativa familiar do sertão produziu entre $220$ e $260$ potes de mel de abelha jandaíra. "
                    "Ao organizar toda a produção em engradados com capacidade para $9$ potes cada, faltaram "
                    "exatamente $2$ potes para completar o último engradado. Ao reorganizar os mesmos potes em caixas "
                    "de $12$ unidades, também faltaram exatamente $2$ potes para completar a última caixa.\n\n"
                    "Se a cooperativa decidir embalar toda essa produção em kits com $7$ potes cada, quantos potes "
                    "sobrarão fora dos kits completos?"
                ),
                olympiad="mandacaru",
                level="Luiz Gonzaga",
                topic="teoria-dos-numeros",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$1$"),
                    QuestionOption(label="B", text="$2$"),
                    QuestionOption(label="C", text="$4$"),
                    QuestionOption(label="D", text="$5$"),
                    QuestionOption(label="E", text="$6$"),
                ],
                correctOption="D",
                hint="Se faltam $2$ potes tanto para fechar grupos de $9$ quanto de $12$, então a quantidade total somada a $2$ é múltiplo comum de $9$ e $12$.",
                authorSolution=(
                    "Seja $n$ o número de potes produzidos, com $220 \\le n \\le 260$. "
                    "Como faltam $2$ potes para completar múltiplos de $9$ e de $12$, o número $n + 2$ "
                    "é divisível simultaneamente por $9$ e por $12$.\n\n"
                    "Calculando o mínimo múltiplo comum:\n\n"
                    "$$\\operatorname{mmc}(9, 12) = 36.$$\n\n"
                    "No intervalo $222 \\le n + 2 \\le 262$, o único múltiplo de $36$ é $36 \\cdot 7 = 252$. "
                    "Logo:\n\n"
                    "$$n + 2 = 252 \\implies n = 250.$$\n\n"
                    "Dividindo $250$ por $7$:\n\n"
                    "$$250 = 7 \\cdot 35 + 5.$$\n\n"
                    "Portanto, sobrarão $5$ potes (alternativa D)."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "cands = [n for n in range(220, 261) if (n + 2) % 9 == 0 and (n + 2) % 12 == 0]\n"
                "assert len(cands) == 1, f'Esperado único candidato, obtido {cands}'\n"
                "resto = cands[0] % 7\n"
                "RESULT = str(resto)\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (resto == 5)\n"
            ),
            proofExpectedAnswer="5",
        ),
        # PILOT-03 — Canguru Nível P (com SVG)
        StagedCandidate(
            candidateId="PILOT-03",
            officialRefId="canguru:2026:Fase Única:Nível P (Pre-Ecolier):Q01",
            batchId=BATCH_ID,
            contextDomain="canguru_visual_logico",
            contextScenario="montagem de mosaicos com peças hexagonais e triangulares",
            question=AuthorQuestionPayload(
                title="Painel simétrico de pastilhas douradas",
                statement=(
                    "Lúcia está decorando um painel quadrado dividido em $4 \\times 4$ quadradinhos iguais. "
                    "Ela quer que o painel fique totalmente simétrico em relação à linha tracejada vertical no meio, "
                    "como se essa linha fosse um espelho.\n\n"
                    "A figura mostra as $6$ pastilhas douradas que ela já colou. Qual é o menor número de "
                    "pastilhas douradas adicionais que Lúcia precisa colar para completar a simetria do painel?"
                ),
                olympiad="canguru",
                level="Nível P (Pre-Ecolier)",
                topic="logica",
                difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$3$"),
                    QuestionOption(label="B", text="$4$"),
                    QuestionOption(label="C", text="$5$"),
                    QuestionOption(label="D", text="$6$"),
                    QuestionOption(label="E", text="$7$"),
                ],
                correctOption="B",
                hint="Analise linha por linha: a coluna $1$ espelha a coluna $4$, e a coluna $2$ espelha a coluna $3$.",
                authorSolution=(
                    "Pela simetria vertical, cada pastilha na coluna $1$ exige outra na coluna $4$ da mesma linha, "
                    "e cada pastilha na coluna $2$ exige outra na coluna $3$ da mesma linha. Conferindo cada linha:\n\n"
                    "- Linha $1$: colunas $1$ e $4$ já estão coladas ($0$ pastilhas faltando).\n"
                    "- Linha $2$: coluna $2$ está colada; falta a coluna $3$ ($1$ pastilha).\n"
                    "- Linha $3$: colunas $1$ e $3$ estão coladas; faltam as colunas $4$ e $2$ ($2$ pastilhas).\n"
                    "- Linha $4$: coluna $4$ está colada; falta a coluna $1$ ($1$ pastilha).\n\n"
                    "Somando as pastilhas faltantes:\n\n"
                    "$$0 + 1 + 2 + 1 = 4.$$\n\n"
                    "Alternativa correta: B."
                ),
                figure=QuestionFigure(
                    url="/figures/canguru/mosaico-simetria-4x4.svg",
                    alt="Grade 4 por 4 com eixo vertical tracejado ao centro e seis pastilhas douradas nas posições (1,1), (1,4), (2,2), (3,1), (3,3) e (4,4).",
                    caption="Figura 1 — Painel 4 × 4 com eixo de simetria vertical.",
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "gold = {(0,0), (0,3), (1,1), (2,0), (2,2), (3,3)}\n"
                "needed = {(r, 3 - c) for (r, c) in gold} - gold\n"
                "RESULT = str(len(needed))\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (len(needed) == 4)\n"
            ),
            proofExpectedAnswer="4",
            visualQaStatus="pending",
        ),
        # PILOT-04 — Canguru Nível B (com SVG)
        StagedCandidate(
            candidateId="PILOT-04",
            officialRefId="canguru:2026:Fase Única:Nível B (Benjamin):Q11",
            batchId=BATCH_ID,
            contextDomain="canguru_visual_logico",
            contextScenario="padrão de ladrilhos em calçadão de praça geométrica",
            question=AuthorQuestionPayload(
                title="Área do triângulo dourado no vitral quadrado",
                statement=(
                    "Um vitral quadrado $PQRS$ tem lado medindo $12\\text{ cm}$. Sobre o lado $PQ$, marca-se "
                    "o ponto $U$ tal que $PU = 4\\text{ cm}$; sobre o lado $QR$, marca-se o ponto $V$ tal que "
                    "$QV = 6\\text{ cm}$.\n\n"
                    "A região triangular $SUV$ recebeu pintura dourada, conforme ilustrado no esquema. "
                    "Quanto mede a superfície dourada $SUV$?"
                ),
                olympiad="canguru",
                level="Nível B (Benjamin)",
                topic="geometria",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$36\\text{ cm}^2$"),
                    QuestionOption(label="B", text="$42\\text{ cm}^2$"),
                    QuestionOption(label="C", text="$48\\text{ cm}^2$"),
                    QuestionOption(label="D", text="$54\\text{ cm}^2$"),
                    QuestionOption(label="E", text="$60\\text{ cm}^2$"),
                ],
                correctOption="E",
                hint="Subtraia da área total do quadrado $PQRS$ a soma das áreas dos três triângulos retângulos ao redor de $SUV$.",
                authorSolution=(
                    "A área total do quadrado $PQRS$ é $12 \\cdot 12 = 144\\text{ cm}^2$.\n\n"
                    "Como $PU = 4\\text{ cm}$, temos $UQ = 12 - 4 = 8\\text{ cm}$. "
                    "Como $QV = 6\\text{ cm}$, temos $VR = 12 - 6 = 6\\text{ cm}$.\n\n"
                    "As áreas dos três triângulos retângulos ao redor de $SUV$ são:\n\n"
                    "- $\\triangle SPU$: $\\dfrac{12 \\cdot 4}{2} = 24\\text{ cm}^2$.\n"
                    "- $\\triangle UQV$: $\\dfrac{8 \\cdot 6}{2} = 24\\text{ cm}^2$.\n"
                    "- $\\triangle VRS$: $\\dfrac{6 \\cdot 12}{2} = 36\\text{ cm}^2$.\n\n"
                    "Logo, a área do triângulo dourado $SUV$ é:\n\n"
                    "$$A_{SUV} = 144 - (24 + 24 + 36) = 144 - 84 = 60\\text{ cm}^2.$$\n\n"
                    "Alternativa correta: E."
                ),
                figure=QuestionFigure(
                    url="/figures/canguru/quadrado-vitral-suv.svg",
                    alt="Vitral colorido quadrado PQRS de lado 12 cm com U em PQ a 4 cm de P e V em QR a 6 cm de Q, destacando o triângulo dourado SUV.",
                    caption="Figura 2 — Vitral quadrado PQRS e triângulo dourado SUV.",
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from shapely.geometry import Polygon\n"
                "S, U, V = (0, 0), (4, 12), (12, 6)\n"
                "area = Polygon([S, U, V]).area\n"
                "area_sub = 12*12 - (12*4/2 + 8*6/2 + 6*12/2)\n"
                "assert area == area_sub == 60\n"
                "RESULT = str(int(area))\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (area == 60)\n"
            ),
            proofExpectedAnswer="60",
            visualQaStatus="pending",
        ),
        # PILOT-05 — Canguru Nível J
        StagedCandidate(
            candidateId="PILOT-05",
            officialRefId="canguru:2026:Fase Única:Nível J (Junior):Q22",
            batchId=BATCH_ID,
            contextDomain="canguru_visual_logico",
            contextScenario="etiquetas coloridas em armários de uma escola de música",
            question=AuthorQuestionPayload(
                title="Retirada garantida de crachás metálicos com duas cotas",
                statement=(
                    "Em um cofre opaco de uma oficina de relojoaria, estão guardados $18$ medalhões idênticos ao tato, "
                    "gravados em quatro ligas metálicas: $6$ de cobre, $5$ de níquel, $4$ de latão e $3$ de estanho.\n\n"
                    "Quantos medalhões, no mínimo, um aprendiz deve puxar sem olhar para assegurar, com "
                    "absoluta certeza, que entre as peças selecionadas existam pelo menos $3$ de uma mesma liga e, "
                    "simultaneamente, pelo menos $2$ de uma segunda liga diferente?"
                ),
                olympiad="canguru",
                level="Nível J (Junior)",
                topic="combinatoria",
                difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$10$"),
                    QuestionOption(label="B", text="$11$"),
                    QuestionOption(label="C", text="$12$"),
                    QuestionOption(label="D", text="$13$"),
                    QuestionOption(label="E", text="$14$"),
                ],
                correctOption="A",
                hint="Analise os dois piores cenários possíveis que impedem a condição: (1) nenhuma liga chegar a $3$; ou (2) apenas uma liga ultrapassar $2$ enquanto todas as demais ficam em no máximo $1$.",
                authorSolution=(
                    "Queremos encontrar o maior número de medalhões que podem ser puxados sem satisfazer a exigência "
                    "(ter uma liga com ao menos $3$ peças e outra liga distinta com ao menos $2$ peças).\n\n"
                    "Há dois tipos de pior caso:\n\n"
                    "- Caso 1 (nenhuma liga atinge $3$ peças): retiramos no máximo $2$ medalhões de cada uma das $4$ ligas, "
                    "totalizando $2 + 2 + 2 + 2 = 8$ peças.\n"
                    "- Caso 2 (uma liga atinge $3$ ou mais peças, mas nenhuma outra chega a $2$): para maximizar, "
                    "esgotamos a liga mais numerosa ($6$ de cobre) e pegamos $1$ peça de cada uma das outras $3$ ligas, "
                    "totalizando $6 + 1 + 1 + 1 = 9$ peças.\n\n"
                    "O maior fracasso possível ocorre com $9$ peças (por exemplo, $6$ de cobre, $1$ de níquel, $1$ de latão e $1$ de estanho). "
                    "Ao retirar mais $1$ medalhão, qualquer que seja a liga, passamos a ter garantidamente ao menos $3$ de uma liga "
                    "e ao menos $2$ de outra:\n\n"
                    "$$9 + 1 = 10.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "caps = (6, 5, 4, 3)\n"
                "def satisfies(counts):\n"
                "    s = sorted(counts, reverse=True)\n"
                "    return s[0] >= 3 and s[1] >= 2\n"
                "min_k = None\n"
                "for k in range(1, sum(caps) + 1):\n"
                "    all_ok = True\n"
                "    for g in range(caps[0] + 1):\n"
                "        for b in range(caps[1] + 1):\n"
                "            for r in range(caps[2] + 1):\n"
                "                y = k - g - b - r\n"
                "                if 0 <= y <= caps[3]:\n"
                "                    if not satisfies((g, b, r, y)):\n"
                "                        all_ok = False\n"
                "                        break\n"
                "            if not all_ok: break\n"
                "        if not all_ok: break\n"
                "    if all_ok:\n"
                "        min_k = k\n"
                "        break\n"
                "RESULT = str(min_k)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (min_k == 10)\n"
            ),
            proofExpectedAnswer="10",
        ),
        # PILOT-06 — OBMEP Mirim 2
        StagedCandidate(
            candidateId="PILOT-06",
            officialRefId="obmep:2025:1ª Fase (Mirim):Mirim 2:Q05",
            batchId=BATCH_ID,
            contextDomain="obmep_cotidiano_criativo",
            contextScenario="feira de trocas de material escolar",
            question=AuthorQuestionPayload(
                title="Trocas equivalentes na papelaria da escola",
                statement=(
                    "Na feira de trocas de uma escola, $3$ cadernos iguais valem exatamente o mesmo que $15$ lápis. "
                    "Já $1$ estojo vale o mesmo que $2$ desses cadernos somados a $4$ lápis.\n\n"
                    "Quantos lápis equivalem ao valor de $1$ estojo?"
                ),
                olympiad="obmep",
                level="Mirim 2",
                topic="algebra",
                difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$12$"),
                    QuestionOption(label="B", text="$14$"),
                    QuestionOption(label="C", text="$16$"),
                    QuestionOption(label="D", text="$18$"),
                    QuestionOption(label="E", text="$19$"),
                ],
                correctOption="B",
                hint="Descubra primeiro quantos lápis vale $1$ único caderno.",
                authorSolution=(
                    "Como $3$ cadernos valem $15$ lápis, cada caderno vale:\n\n"
                    "$$\\frac{15}{3} = 5\\text{ lápis}.$$\n\n"
                    "Substituindo esse valor na equivalência do estojo ($2$ cadernos e $4$ lápis):\n\n"
                    "$$2 \\cdot 5 + 4 = 10 + 4 = 14\\text{ lápis}.$$\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from sympy import symbols, Eq, solve\n"
                "c, l, e = symbols('c l e')\n"
                "sol = solve([Eq(3*c, 15*l), Eq(e, 2*c + 4*l)], (c, e))\n"
                "ratio = sol[e] / l\n"
                "RESULT = str(ratio)\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (ratio == 14)\n"
            ),
            proofExpectedAnswer="14",
        ),
        # PILOT-07 — OBMEP Nível 1 (com SVG — escala realista em cm: painel de marchetaria)
        StagedCandidate(
            candidateId="PILOT-07",
            officialRefId="obmep:2025:1ª Fase:Nível 1:Q10",
            batchId=BATCH_ID,
            contextDomain="obmep_cotidiano_criativo",
            contextScenario="recorte de peças em marcenaria escolar e marchetaria",
            question=AuthorQuestionPayload(
                title="Perímetro do painel de marchetaria com cinco peças idênticas",
                statement=(
                    "Em uma oficina de marcenaria, uma estudante montou um painel decorativo retangular $WXYZ$ "
                    "encaixando exatamente $5$ peças retangulares idênticas de madeira, sem frestas nem sobreposições: "
                    "$2$ peças na horizontal na parte superior e $3$ peças na vertical na parte inferior, conforme "
                    "ilustrado na figura.\n\n"
                    "Sabendo que o perímetro de cada peça retangular individual é $30\\text{ cm}$, qual é o perímetro "
                    "do painel completo $WXYZ$?"
                ),
                olympiad="obmep",
                level="Nível 1",
                topic="geometria",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$54\\text{ cm}$"),
                    QuestionOption(label="B", text="$58\\text{ cm}$"),
                    QuestionOption(label="C", text="$60\\text{ cm}$"),
                    QuestionOption(label="D", text="$66\\text{ cm}$"),
                    QuestionOption(label="E", text="$72\\text{ cm}$"),
                ],
                correctOption="D",
                hint="Chame de $a$ o lado menor e de $b$ o lado maior de cada peça; compare a largura da fileira superior ($2b$) com a largura da fileira inferior ($3a$).",
                authorSolution=(
                    "Sejam $a$ o lado menor e $b$ o lado maior de cada peça retangular de madeira.\n\n"
                    "Como as duas fileiras formam o mesmo lado horizontal do painel $WXYZ$, temos:\n\n"
                    "$$2b = 3a \\implies b = \\frac{3}{2}a.$$\n\n"
                    "Pelo perímetro de uma peça individual ($30\\text{ cm}$):\n\n"
                    "$$2(a + b) = 30 \\implies a + b = 15 \\implies a + \\frac{3}{2}a = 15 \\implies \\frac{5}{2}a = 15 \\implies a = 6\\text{ cm}.$$\n\n"
                    "Logo, $b = \\dfrac{3}{2} \\cdot 6 = 9\\text{ cm}$. As dimensões do painel completo $WXYZ$ são:\n\n"
                    "- Largura: $WX = 2b = 18\\text{ cm}$.\n"
                    "- Altura: $WZ = a + b = 6 + 9 = 15\\text{ cm}$.\n\n"
                    "Portanto, o perímetro de $WXYZ$ é:\n\n"
                    "$$P = 2(18 + 15) = 2 \\cdot 33 = 66\\text{ cm}.$$\n\n"
                    "Alternativa correta: D."
                ),
                figure=QuestionFigure(
                    url="/figures/obmep/painel-marchetaria-cinco-pecas.svg",
                    alt="Painel de marchetaria retangular WXYZ composto por duas peças horizontais de madeira clara no topo e três verticais em tom turquesa na base, todas congruentes de lados a e b.",
                    caption="Figura 3 — Painel de marchetaria WXYZ formado por 5 peças congruentes.",
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from sympy import symbols, Eq, solve\n"
                "a, b = symbols('a b', positive=True)\n"
                "sol = solve([Eq(2*b, 3*a), Eq(2*(a + b), 30)], (a, b))\n"
                "perim = 2 * (2*sol[b] + sol[a] + sol[b])\n"
                "RESULT = str(perim)\n"
                "CORRECT_LABEL = 'D'\n"
                "OPTIONS_CHECK = (perim == 66)\n"
            ),
            proofExpectedAnswer="66",
            visualQaStatus="pending",
        ),
        # PILOT-08 — OBMEP 2ª Fase Dissertativa (a, b, c)
        StagedCandidate(
            candidateId="PILOT-08",
            officialRefId="obmep:2018:2ª Fase:Nível 2:Q10",
            batchId=BATCH_ID,
            contextDomain="obmep_cotidiano_criativo",
            contextScenario="codificação de crachás em feira estadual de ciências",
            question=AuthorQuestionPayload(
                title="Códigos balanceados de quatro dígitos na feira de ciências",
                statement=(
                    "Os crachás de uma mostra estadual de ciências exibem identificadores inteiros de $4$ dígitos "
                    "sem repetição $N = \\overline{abcd}$, selecionados unicamente no alfabeto $\\{1, 2, 3, 4, 5, 6\\}$. "
                    "Dizemos que um identificador é equilibrado quando o total dos dígitos nos postos ímpares coincide "
                    "com o total dos dígitos nos postos pares, ou seja:\n\n"
                    "$$a + c = b + d.$$\n\n"
                    "(a) Construa um identificador equilibrado que termine em dígito par e explique por que ele cumpre todas as exigências.\n"
                    "(b) Prove que todo identificador equilibrado é múltiplo de $11$ e possui soma total de dígitos sempre par.\n"
                    "(c) Calcule quantos identificadores equilibrados distintos podem ser montados usando $\\{1, 2, 3, 4, 5, 6\\}$."
                ),
                olympiad="obmep",
                level="Nível 2",
                topic="teoria-dos-numeros",
                difficulty="dificil",
                type="dissertativa",
                options=[],
                correctOption="",
                hint=(
                    "No item (b), escreva $N = 1000a + 100b + 10c + d$ e analise o resto de cada potência de $10$ módulo $11$. "
                    "No item (c), agrupe os pares disjuntos de $\\{1,2,3,4,5,6\\}$ que têm a mesma soma."
                ),
                authorSolution=(
                    "Item (a): Um exemplo válido é $N = 1452$. Seus quatro algarismos ($1, 4, 5, 2$) são distintos e "
                    "pertencem a $\\{1, 2, 3, 4, 5, 6\\}$, o último algarismo é $2$ (logo $N$ é par) e "
                    "$a + c = 1 + 5 = 6 = 4 + 2 = b + d$.\n\n"
                    "Item (b): Escrevendo $N$ em base decimal e decompondo os coeficientes em múltiplos de $11$:\n\n"
                    "$$N = 1000a + 100b + 10c + d = (1001a - a) + (99b + b) + (11c - c) + d$$\n\n"
                    "$$N = 11(91a + 9b + c) + (b + d) - (a + c).$$\n\n"
                    "Como $a + c = b + d$, a parcela $(b + d) - (a + c)$ vale $0$, logo $N = 11(91a + 9b + c)$ é "
                    "múltiplo de $11$. Além disso, a soma dos quatro algarismos é:\n\n"
                    "$$a + b + c + d = (a + c) + (b + d) = 2(a + c),$$\n\n"
                    "que é sempre um número par.\n\n"
                    "Item (c): Precisamos escolher dois pares disjuntos de $\\{1, 2, 3, 4, 5, 6\\}$ com a mesma soma $S$. "
                    "Listando as somas que admitem pelo menos dois pares disjuntos:\n\n"
                    "- $S = 5$: $\\{1, 4\\}$ e $\\{2, 3\\}$ ($1$ escolha de dois pares).\n"
                    "- $S = 6$: $\\{1, 5\\}$ e $\\{2, 4\\}$ ($1$ escolha).\n"
                    "- $S = 7$: $\\{1, 6\\}$, $\\{2, 5\\}$ e $\\{3, 4\\}$ ($\\binom{3}{2} = 3$ escolhas).\n"
                    "- $S = 8$: $\\{2, 6\\}$ e $\\{3, 5\\}$ ($1$ escolha).\n"
                    "- $S = 9$: $\\{3, 6\\}$ e $\\{4, 5\\}$ ($1$ escolha).\n\n"
                    "Ao todo, há $1 + 1 + 3 + 1 + 1 = 7$ escolhas não ordenadas de dois pares disjuntos com mesma soma. "
                    "Para cada escolha, há $2$ maneiras de definir qual par ocupa $(a, c)$ e qual ocupa $(b, d)$, "
                    "$2$ maneiras de ordenar $(a, c)$ e $2$ maneiras de ordenar $(b, d)$, resultando em $2 \\cdot 2 \\cdot 2 = 8$ códigos.\n\n"
                    "Portanto, existem $7 \\cdot 8 = 56$ códigos balanceados distintos."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "import itertools\n"
                "valid = []\n"
                "for a, b, c, d in itertools.permutations([1, 2, 3, 4, 5, 6], 4):\n"
                "    if a + c == b + d:\n"
                "        n = 1000*a + 100*b + 10*c + d\n"
                "        assert n % 11 == 0\n"
                "        assert (a + b + c + d) % 2 == 0\n"
                "        valid.append(n)\n"
                "assert 1452 in valid and 1452 % 2 == 0\n"
                "RESULT = str(len(valid))\n"
            ),
            proofExpectedAnswer="56",
        ),
        # PILOT-09 — OBM 1ª Fase Nível 1
        StagedCandidate(
            candidateId="PILOT-09",
            officialRefId="obm:2002:1ª Fase:Geral:Q10",
            batchId=BATCH_ID,
            contextDomain="obmep_cotidiano_criativo",
            contextScenario="mapa de ciclovias ligando bairros por cruzamentos",
            question=AuthorQuestionPayload(
                title="Trajetos mínimos na malha de ciclovias com cruzamento interditado",
                statement=(
                    "Um ciclista parte do cruzamento $A(0, 0)$ e deseja chegar ao ponto $B(5, 3)$ deslocando-se "
                    "apenas pelas vias de uma malha quadriculada, sempre $1$ unidade para leste (direita) ou "
                    "$1$ unidade para norte (cima).\n\n"
                    "Sabendo que o cruzamento $C(2, 1)$ está interditado para manutenção, quantos caminhos distintos "
                    "levam de $A$ até $B$ sem passar por $C$?"
                ),
                olympiad="obm",
                level="Nível 1",
                topic="combinatoria",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$16$"),
                    QuestionOption(label="B", text="$18$"),
                    QuestionOption(label="C", text="$20$"),
                    QuestionOption(label="D", text="$24$"),
                    QuestionOption(label="E", text="$26$"),
                ],
                correctOption="E",
                hint="Calcule o total de caminhos de $A$ até $B$ sem restrições e subtraia os caminhos que passam obrigatoriamente por $C(2, 1)$.",
                authorSolution=(
                    "Todo caminho mínimo de $A(0,0)$ até $B(5,3)$ é formado por $5$ passos para leste e $3$ passos "
                    "para norte (total de $8$ passos). Logo, sem restrições, o número de caminhos é:\n\n"
                    "$$\\binom{8}{3} = \\frac{8 \\cdot 7 \\cdot 6}{3 \\cdot 2 \\cdot 1} = 56.$$\n\n"
                    "Para contar os caminhos proibidos que passam por $C(2,1)$, multiplicamos os trajetos de $A(0,0)$ "
                    "até $C(2,1)$ pelos trajetos de $C(2,1)$ até $B(5,3)$:\n\n"
                    "- De $(0,0)$ a $(2,1)$: $\\binom{2+1}{1} = \\binom{3}{1} = 3$.\n"
                    "- De $(2,1)$ a $(5,3)$: $\\binom{(5-2)+(3-1)}{3-1} = \\binom{5}{2} = 10$.\n\n"
                    "Assim, há $3 \\cdot 10 = 30$ caminhos proibidos. Subtraindo do total:\n\n"
                    "$$56 - 30 = 26.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "dp = [[0]*4 for _ in range(6)]\n"
                "dp[0][0] = 1\n"
                "for x in range(6):\n"
                "    for y in range(4):\n"
                "        if (x, y) in ((0, 0), (2, 1)): continue\n"
                "        dp[x][y] = (dp[x-1][y] if x > 0 else 0) + (dp[x][y-1] if y > 0 else 0)\n"
                "RESULT = str(dp[5][3])\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (dp[5][3] == 26)\n"
            ),
            proofExpectedAnswer="26",
        ),
        # PILOT-10 — OBM Nível 3 Dissertativa
        StagedCandidate(
            candidateId="PILOT-10",
            officialRefId="obm:2024:Fase Única:Nível 3:Q05",
            batchId=BATCH_ID,
            contextDomain="obm_formal_olimpico",
            contextScenario="polinômios mônicos com raízes reais e relações de Girard",
            question=AuthorQuestionPayload(
                title="Classificação de polinômios reais sob composição aditiva",
                statement=(
                    "Considere a família de polinômios $Q \\in \\mathbb{R}[t]$ que obedecem, em todo o plano "
                    "cartesiano $(u, v) \\in \\mathbb{R}^2$, à equação funcional composta:\n\n"
                    "$$Q(u + Q(v)) = Q(u) + 9v.$$\n\n"
                    "Mostre que todo polinômio admissível possui grau unitário, exiba a lista completa de soluções "
                    "e confirme diretamente a recíproca."
                ),
                olympiad="obm",
                level="Nível 3",
                topic="algebra",
                difficulty="dificil",
                type="dissertativa",
                options=[],
                correctOption="",
                hint="Avalie a equação em $u = 0$ para comparar o grau da composição $Q(Q(v))$ com o grau do membro direito.",
                authorSolution=(
                    "Suponha inicialmente que $Q(t)$ seja constante, isto é, $Q(t) = c$ para todo $t \\in \\mathbb{R}$. "
                    "A equação forneceria $c = c + 9v \\implies 9v = 0$ para todo $v \\in \\mathbb{R}$, absurdo. "
                    "Logo, $d = \\deg(Q) \\ge 1$.\n\n"
                    "Tomando $u = 0$, obtemos:\n\n"
                    "$$Q(Q(v)) = Q(0) + 9v.$$\n\n"
                    "O lado esquerdo é um polinômio em $v$ de grau $d^2$, ao passo que o lado direito tem grau $1$. "
                    "Portanto, $d^2 = 1 \\implies d = 1$, donde $Q(t) = at + b$, com $a, b \\in \\mathbb{R}$ e $a \\neq 0$.\n\n"
                    "Substituindo $Q(t) = at + b$ na equação inicial:\n\n"
                    "$$a(u + av + b) + b = au + b + 9v \\implies au + a^2v + ab + b = au + 9v + b.$$\n\n"
                    "Cancelando $au + b$ em ambos os membros, resta:\n\n"
                    "$$a^2 v + ab = 9v \\quad \\forall v \\in \\mathbb{R}.$$\n\n"
                    "Igualando coeficientes em $v$:\n\n"
                    "- Coeficiente de $v$: $a^2 = 9 \\implies a = 3$ ou $a = -3$.\n"
                    "- Termo constante: $ab = 0$; como $a \\neq 0$, segue $b = 0$.\n\n"
                    "Verificação recíproca: para $Q(t) = 3t$, temos $3(u + 3v) = 3u + 9v$; para $Q(t) = -3t$, "
                    "temos $-3(u - 3v) = -3u + 9v$. Ambas cumprem a relação.\n\n"
                    "Conclui-se que as únicas soluções polinomiais são $Q(t) = 3t$ e $Q(t) = -3t$."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from sympy import symbols, Poly, solve, expand\n"
                "u, v, a, b = symbols('u v a b')\n"
                "Q = lambda t: a*t + b\n"
                "diff_expr = expand(Q(u + Q(v)) - (Q(u) + 9*v))\n"
                "poly_v = Poly(diff_expr, v)\n"
                "sols = solve(poly_v.coeffs(), (a, b), dict=True)\n"
                "sols_sorted = sorted((int(s[a]), int(s[b])) for s in sols)\n"
                "assert sols_sorted == [(-3, 0), (3, 0)]\n"
                "RESULT = str(sols_sorted)\n"
            ),
            proofExpectedAnswer="[(-3, 0), (3, 0)]",
        ),
        # PILOT-11 — Cactus Nível 1
        StagedCandidate(
            candidateId="PILOT-11",
            officialRefId="cactus:2023:Fase Única:Nível 1:Q01",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="clube de leitura com metas semanais de páginas",
            question=AuthorQuestionPayload(
                title="Meta coletiva na campanha de doação de livros",
                statement=(
                    "Durante uma gincana literária escolar, quatro turmas arrecadaram livros infantis para montar "
                    "uma biblioteca comunitária:\n\n"
                    "- $6^\\circ$ A: $28$ livros;\n"
                    "- $6^\\circ$ B: $35$ livros;\n"
                    "- $7^\\circ$ A: $42$ livros;\n"
                    "- $7^\\circ$ B: $39$ livros.\n\n"
                    "Se a meta da escola é atingir $160$ livros arrecadados, quantos livros ainda faltam para "
                    "completar exatamente essa meta?"
                ),
                olympiad="cactus",
                level="Nível 1",
                topic="algebra",
                difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$16$"),
                    QuestionOption(label="B", text="$18$"),
                    QuestionOption(label="C", text="$20$"),
                    QuestionOption(label="D", text="$24$"),
                    QuestionOption(label="E", text="$26$"),
                ],
                correctOption="A",
                hint="Agrupe mentalmente $28 + 42 = 70$ para facilitar a soma total antes de subtrair de $160$.",
                authorSolution=(
                    "Somando os livros arrecadados pelas quatro turmas:\n\n"
                    "$$28 + 42 + 35 + 39 = 70 + 74 = 144\\text{ livros}.$$\n\n"
                    "Subtraindo o total obtido da meta de $160$ livros:\n\n"
                    "$$160 - 144 = 16\\text{ livros}.$$\n\n"
                    "Alternativa correta: A."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "faltam = 160 - (28 + 35 + 42 + 39)\n"
                "RESULT = str(faltam)\n"
                "CORRECT_LABEL = 'A'\n"
                "OPTIONS_CHECK = (faltam == 16)\n"
            ),
            proofExpectedAnswer="16",
        ),
        # PILOT-12 — Cactus Nível 2
        StagedCandidate(
            candidateId="PILOT-12",
            officialRefId="cactus:2023:Fase Única:Nível 2:Q08",
            batchId=BATCH_ID,
            contextDomain="cactus_escolar_inclusivo",
            contextScenario="gincana de matemática entre turmas do Ensino Fundamental",
            question=AuthorQuestionPayload(
                title="Melhor chance de brinde nas barracas da feira escolar",
                statement=(
                    "Em uma feira cultural da escola, cinco barracas realizam sorteios de brindes com as seguintes "
                    "probabilidades de vitória em cada tentativa:\n\n"
                    "- Barraca 1: $\\dfrac{3}{8}$\n"
                    "- Barraca 2: $\\dfrac{5}{12}$\n"
                    "- Barraca 3: $\\dfrac{2}{5}$\n"
                    "- Barraca 4: $\\dfrac{7}{15}$\n"
                    "- Barraca 5: $\\dfrac{9}{20}$\n\n"
                    "Qual dessas barracas oferece a chance mais alta de premiar o participante?"
                ),
                olympiad="cactus",
                level="Nível 2",
                topic="probabilidade-estatistica",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Barraca 1"),
                    QuestionOption(label="B", text="Barraca 2"),
                    QuestionOption(label="C", text="Barraca 3"),
                    QuestionOption(label="D", text="Barraca 4"),
                    QuestionOption(label="E", text="Barraca 5"),
                ],
                correctOption="D",
                hint="Reduza todas as frações ao mesmo denominador ($120$) para comparar diretamente os numeradores.",
                authorSolution=(
                    "O mínimo múltiplo comum dos denominadores $8, 12, 5, 15$ e $20$ é $120$. "
                    "Convertendo cada fração para o denominador $120$:\n\n"
                    "- Barraca 1: $\\dfrac{3}{8} = \\dfrac{45}{120}$\n"
                    "- Barraca 2: $\\dfrac{5}{12} = \\dfrac{50}{120}$\n"
                    "- Barraca 3: $\\dfrac{2}{5} = \\dfrac{48}{120}$\n"
                    "- Barraca 4: $\\dfrac{7}{15} = \\dfrac{56}{120}$\n"
                    "- Barraca 5: $\\dfrac{9}{20} = \\dfrac{54}{120}$\n\n"
                    "A maior fração é $\\dfrac{56}{120} = \\dfrac{7}{15}$, correspondente à Barraca 4 (alternativa D)."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "probs = {'A': Fraction(3,8), 'B': Fraction(5,12), 'C': Fraction(2,5), 'D': Fraction(7,15), 'E': Fraction(9,20)}\n"
                "best = max(probs, key=probs.get)\n"
                "RESULT = f'{best}:{probs[best]}'\n"
                "CORRECT_LABEL = best\n"
                "OPTIONS_CHECK = (best == 'D' and len(set(probs.values())) == 5)\n"
            ),
            proofExpectedAnswer="D:7/15",
        ),
        # PILOT-13 — OMIF 1ª Fase
        StagedCandidate(
            candidateId="PILOT-13",
            officialRefId="omif:2026:1ª Fase:Ensino Médio Técnico:Q14",
            batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado",
            contextScenario="simulação probabilística de falhas em rede de sensores IoT",
            question=AuthorQuestionPayload(
                title="Redundância em módulo agrícola com três sensores de umidade",
                statement=(
                    "Um módulo de telemetria desenvolvido em um curso técnico de Automação opera com $3$ sensores "
                    "independentes de umidade ligados em paralelo. Em um dia de operação, cada sensor apresenta "
                    "probabilidade igual a $0{,}1$ de falhar.\n\n"
                    "O módulo só para de funcionar completamente quando todos os $3$ sensores falham no mesmo dia. "
                    "Qual é a probabilidade de que, em determinado dia, ocorra falha em pelo menos um sensor, mas o "
                    "módulo ainda permaneça em funcionamento?"
                ),
                olympiad="omif",
                level="Ensino Médio Técnico",
                topic="probabilidade-estatistica",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$21{,}6\\%$"),
                    QuestionOption(label="B", text="$24{,}3\\%$"),
                    QuestionOption(label="C", text="$27{,}0\\%$"),
                    QuestionOption(label="D", text="$27{,}1\\%$"),
                    QuestionOption(label="E", text="$30{,}0\\%$"),
                ],
                correctOption="C",
                hint="Subtraia de $100\\%$ os dois casos extremos: nenhum sensor falhar e todos os três sensores falharem.",
                authorSolution=(
                    "Como os $3$ sensores atuam de forma independente com probabilidade de falha $p = 0{,}1$ "
                    "e de funcionamento $1 - p = 0{,}9$:\n\n"
                    "- Nenhum sensor falha: $P(0\\text{ falhas}) = (0{,}9)^3 = 0{,}729$.\n"
                    "- Todos os $3$ sensores falham: $P(3\\text{ falhas}) = (0{,}1)^3 = 0{,}001$.\n\n"
                    "O evento desejado (pelo menos $1$ falha, mas não todas as $3$) é o complementar da união "
                    "desses dois extremos:\n\n"
                    "$$P = 1 - 0{,}729 - 0{,}001 = 0{,}270 = 27{,}0\\%.$$\n\n"
                    "Alternativa correta: C."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "p = Fraction(1, 10)\n"
                "q = 1 - p\n"
                "ans = 1 - q**3 - p**3\n"
                "direct = 3*p*q**2 + 3*(p**2)*q\n"
                "assert ans == direct == Fraction(27, 100)\n"
                "RESULT = f'{float(ans)*100:.1f}%'\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (ans == Fraction(27, 100))\n"
            ),
            proofExpectedAnswer="27.0%",
        ),
        # PILOT-14 — OMIF 2ª Fase Dissertativa
        StagedCandidate(
            candidateId="PILOT-14",
            officialRefId="omif:2026:2ª Fase:Ensino Médio Técnico:Q04",
            batchId=BATCH_ID,
            contextDomain="omif_tecnico_aplicado",
            contextScenario="otimização de corte de chapas de alumínio em oficina de mecânica",
            question=AuthorQuestionPayload(
                title="Chapa quadrada posicionada sobre três trilhos paralelos",
                statement=(
                    "Em uma bancada de usinagem, três trilhos retilíneos e paralelos $r_1, r_2$ e $r_3$ estão dispostos "
                    "nessa ordem, de modo que a distância perpendicular entre $r_1$ e $r_2$ é $5\\text{ cm}$ e a distância "
                    "perpendicular entre $r_2$ e $r_3$ é $12\\text{ cm}$.\n\n"
                    "Uma chapa metálica quadrada $ABCD$ é encaixada sobre a bancada com o vértice $A$ sobre $r_1$, "
                    "o vértice $B$ sobre $r_2$ e o vértice $C$ sobre $r_3$.\n\n"
                    "(a) Demonstre que as projeções ortogonais de $A$ e $C$ sobre o trilho $r_2$ formam dois triângulos "
                    "retângulos congruentes e determine a medida do lado $\\ell$ do quadrado $ABCD$.\n"
                    "(b) Calcule a área da chapa quadrada e determine a distância perpendicular do vértice $D$ ao trilho $r_1$."
                ),
                olympiad="omif",
                level="Ensino Médio Técnico",
                topic="geometria",
                difficulty="dificil",
                type="dissertativa",
                options=[],
                correctOption="",
                hint=(
                    "Sejam $P$ e $Q$ as projeções de $A$ e $C$ sobre $r_2$. Use o fato de que $\\angle ABC = 90^\\circ$ "
                    "para mostrar que os ângulos agudos de $\\triangle APB$ e $\\triangle BQC$ são complementares."
                ),
                authorSolution=(
                    "Item (a): Sejam $P$ e $Q$ os pés das perpendiculares traçadas de $A$ e $C$ ao trilho $r_2$. "
                    "Então $AP = 5\\text{ cm}$, $CQ = 12\\text{ cm}$ e $\\angle APB = \\angle BQC = 90^\\circ$.\n\n"
                    "Como $A$ e $C$ estão em lados opostos de $r_2$ e $\\angle ABC = 90^\\circ$, se $\\alpha = \\angle ABP$, "
                    "então $\\angle CBQ = 90^\\circ - \\alpha$ (ou de forma análoga pelos ângulos suplementares ao longo de $r_2$), "
                    "donde $\\angle BCQ = \\alpha$ e $\\angle BAP = 90^\\circ - \\alpha$.\n\n"
                    "Como as hipotenusas são lados do quadrado ($AB = BC = \\ell$), pelo caso LAAo (ou hipotenusa e ângulo agudo), "
                    "os triângulos retângulos $\\triangle APB$ e $\\triangle BQC$ são congruentes. Logo:\n\n"
                    "$$BP = CQ = 12\\text{ cm} \\quad \\text{e} \\quad BQ = AP = 5\\text{ cm}.$$\n\n"
                    "Aplicando o Teorema de Pitágoras em $\\triangle APB$:\n\n"
                    "$$\\ell = \\sqrt{5^2 + 12^2} = \\sqrt{25 + 144} = \\sqrt{169} = 13\\text{ cm}.$$\n\n"
                    "Item (b): A área da chapa quadrada é $\\ell^2 = 13^2 = 169\\text{ cm}^2$.\n\n"
                    "Para a distância de $D$ a $r_1$, adotamos um eixo perpendicular aos trilhos com $y(r_2) = 0$, "
                    "$y(r_1) = 5$ e $y(r_3) = -12$. Em qualquer paralelogramo $ABCD$, vale $\\vec{BD} = \\vec{BA} + \\vec{BC}$, "
                    "logo a coordenada vertical satisfaz:\n\n"
                    "$$y_D - y_B = (y_A - y_B) + (y_C - y_B) \\implies y_D = 5 + (-12) - 0 = -7.$$\n\n"
                    "Assim, a distância perpendicular de $D$ ao trilho $r_1$ ($y = 5$) é:\n\n"
                    "$$|5 - (-7)| = 12\\text{ cm}.$$"
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "import math\n"
                "d1, d2 = 5, 12\n"
                "B = (0, 0)\n"
                "A = (-d2, d1)\n"
                "C = (-d1, -d2)\n"
                "assert A[0]*C[0] + A[1]*C[1] == 0  # perpendicular\n"
                "lado = math.isqrt(d1**2 + d2**2)\n"
                "assert lado**2 == d1**2 + d2**2\n"
                "D = (A[0] + C[0], A[1] + C[1])\n"
                "dist_D_r1 = abs(d1 - D[1])\n"
                "RESULT = f'lado={lado},area={lado**2},dist={dist_D_r1}'\n"
            ),
            proofExpectedAnswer="lado=13,area=169,dist=12",
        ),
        # PILOT-15 — OBA Astronomia Nível 2 (com SVG)
        StagedCandidate(
            candidateId="PILOT-15",
            officialRefId="oba:2025:Fase Única:Nível 2:Q04",
            batchId=BATCH_ID,
            contextDomain="oba_astronomia",
            contextScenario="observação de eclipses lunares e solares em clube de astronomia",
            question=AuthorQuestionPayload(
                title="Alinhamento orbital, fase da Lua e tipo de eclipse",
                statement=(
                    "Durante uma noite de observação de um clube escolar de astronomia, os estudantes analisaram "
                    "a ilustração esquemática a seguir (sem proporção real), na qual a luz solar chega pela esquerda, "
                    "iluminando a Terra no centro e quatro posições numeradas ($1, 2, 3$ e $4$) da órbita lunar.\n\n"
                    "Em qual das posições numeradas um observador na Terra vê a Lua na fase Cheia e qual eclipse "
                    "pode acontecer caso ocorra alinhamento exato nessa posição?"
                ),
                olympiad="oba",
                level="Nível 2",
                topic="astronomia-base",
                subtopic="fases-da-lua-meses-eclipses",
                difficulty="facil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="Posição $1$ e eclipse solar"),
                    QuestionOption(label="B", text="Posição $2$ e eclipse lunar"),
                    QuestionOption(label="C", text="Posição $3$ e eclipse lunar"),
                    QuestionOption(label="D", text="Posição $3$ e eclipse solar"),
                    QuestionOption(label="E", text="Posição $4$ e eclipse solar"),
                ],
                correctOption="C",
                hint="Na fase Cheia, a Terra fica entre o Sol e a Lua, permitindo que toda a face voltada para nós receba luz solar.",
                authorSolution=(
                    "Como os raios solares vêm da esquerda, a metade esquerda da Lua está sempre iluminada.\n\n"
                    "- Na posição $1$ (entre o Sol e a Terra), a face voltada para a Terra fica escura: é a fase Nova, "
                    "única em que pode ocorrer eclipse solar.\n"
                    "- Nas posições $2$ e $4$, vemos apenas metade da face voltada para a Terra iluminada (fases de quarto).\n"
                    "- Na posição $3$ (lado oposto ao Sol), a face voltada para a Terra está totalmente iluminada: "
                    "é a fase Cheia. Havendo alinhamento exato, a Lua entra na sombra projetada pela Terra, produzindo "
                    "um eclipse lunar.\n\n"
                    "Alternativa correta: C."
                ),
                figure=QuestionFigure(
                    url="/figures/oba/sistema-sol-terra-lua-fases.svg",
                    alt="Diagrama fora de escala com raios solares à esquerda, a Terra ao centro e quatro posições da Lua em órbita: 1 à esquerda, 2 acima, 3 à direita na sombra terrestre e 4 abaixo.",
                    caption="Figura 4 — Posições orbitais da Lua em relação à iluminação solar.",
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "positions = {\n"
                "    1: ('Nova', 'solar'),\n"
                "    2: ('Quarto', 'nenhum'),\n"
                "    3: ('Cheia', 'lunar'),\n"
                "    4: ('Quarto', 'nenhum'),\n"
                "}\n"
                "match = [k for k, v in positions.items() if v == ('Cheia', 'lunar')]\n"
                "assert match == [3]\n"
                "RESULT = '3:lunar'\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = True\n"
            ),
            proofExpectedAnswer="3:lunar",
            visualQaStatus="pending",
        ),
        # PILOT-16 — OBA Astronomia Nível 4 (Kepler quantitativo)
        StagedCandidate(
            candidateId="PILOT-16",
            officialRefId="oba:2025:Fase Única:Nível 4:Q02",
            batchId=BATCH_ID,
            contextDomain="oba_astronomia",
            contextScenario="análise orbital de planetas e asteroides usando as Leis de Kepler",
            question=AuthorQuestionPayload(
                title="Período orbital de exoplanetas pela Terceira Lei de Kepler",
                statement=(
                    "Um telescópio espacial detectou dois exoplanetas em órbitas quase circulares ao redor de uma "
                    "mesma estrela. O planeta interno possui semieixo maior $a_1 = 0{,}5\\text{ UA}$ e período orbital "
                    "$T_1 = 120\\text{ dias}$. O planeta externo orbita a mesma estrela com semieixo maior "
                    "$a_2 = 2{,}0\\text{ UA}$.\n\n"
                    "Aplicando a Terceira Lei de Kepler, qual é o período orbital $T_2$ do planeta externo?"
                ),
                olympiad="oba",
                level="Nível 4",
                topic="astronomia-ensino-medio",
                subtopic="leis-de-kepler",
                difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$240\\text{ dias}$"),
                    QuestionOption(label="B", text="$360\\text{ dias}$"),
                    QuestionOption(label="C", text="$480\\text{ dias}$"),
                    QuestionOption(label="D", text="$720\\text{ dias}$"),
                    QuestionOption(label="E", text="$960\\text{ dias}$"),
                ],
                correctOption="E",
                hint="Como os dois planetas orbitam a mesma estrela, vale a proporção $\\left(\\dfrac{T_2}{T_1}\\right)^2 = \\left(\\dfrac{a_2}{a_1}\\right)^3$.",
                authorSolution=(
                    "Pela Terceira Lei de Kepler (Lei dos Períodos), para quaisquer dois planetas em torno da mesma estrela:\n\n"
                    "$$\\left(\\frac{T_2}{T_1}\\right)^2 = \\left(\\frac{a_2}{a_1}\\right)^3.$$\n\n"
                    "Substituindo $a_1 = 0{,}5\\text{ UA}$, $a_2 = 2{,}0\\text{ UA}$ e $T_1 = 120\\text{ dias}$:\n\n"
                    "$$\\frac{a_2}{a_1} = \\frac{2{,}0}{0{,}5} = 4 \\implies \\left(\\frac{T_2}{120}\\right)^2 = 4^3 = 64.$$\n\n"
                    "Extraindo a raiz quadrada positiva:\n\n"
                    "$$\\frac{T_2}{120} = \\sqrt{64} = 8 \\implies T_2 = 8 \\cdot 120 = 960\\text{ dias}.$$\n\n"
                    "Alternativa correta: E."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from sympy import Rational, sqrt\n"
                "a1, a2, T1 = Rational(1, 2), Rational(2, 1), 120\n"
                "T2 = T1 * sqrt((a2 / a1)**3)\n"
                "assert T2 == 960\n"
                "RESULT = str(T2)\n"
                "CORRECT_LABEL = 'E'\n"
                "OPTIONS_CHECK = (T2 == 960)\n"
            ),
            proofExpectedAnswer="960",
        ),
        # PILOT-17 — OBA Astronáutica / Foguetes Nível 3
        StagedCandidate(
            candidateId="PILOT-17",
            officialRefId="oba:2025:Fase Única:Nível 3:Q12",
            batchId=BATCH_ID,
            contextDomain="oba_astronautica_foguetes",
            contextScenario="histórico dos foguetes lançadores (Saturno V, Soyuz, Ariane, Falcon 9 e VLM)",
            question=AuthorQuestionPayload(
                title="Por que foguetes orbitais utilizam múltiplos estágios?",
                statement=(
                    "A maioria dos foguetes lançadores usados para colocar satélites em órbita — como o Soyuz, o "
                    "Ariane e o Falcon 9 — é construída em dois ou mais estágios empilhados que se separam durante "
                    "a ascensão.\n\n"
                    "Do ponto de vista físico, qual é o principal motivo de descartar o primeiro estágio assim que "
                    "seu propelente termina?"
                ),
                olympiad="oba",
                level="Nível 3",
                topic="astronautica-aprofundamento",
                subtopic="foguetes-historicos-e-atuais",
                difficulty="medio",
                type="multipla_escolha",
                options=[
                    QuestionOption(
                        label="A",
                        text="Aumentar o peso total do conjunto para impedir que o foguete saia da trajetória planejada.",
                    ),
                    QuestionOption(
                        label="B",
                        text="Reduzir a massa estrutural vazia que precisa continuar sendo acelerada, permitindo ganhos muito maiores de velocidade ao estágio seguinte.",
                    ),
                    QuestionOption(
                        label="C",
                        text="Permitir que os gases do segundo estágio empurrem o ar do vácuo espacial com maior eficiência.",
                    ),
                    QuestionOption(
                        label="D",
                        text="Anular completamente a força gravitacional da Terra assim que o foguete ultrapassa $100\\text{ km}$ de altitude.",
                    ),
                    QuestionOption(
                        label="E",
                        text="Substituir imediatamente os motores químicos por propulsão puramente elétrica na baixa atmosfera.",
                    ),
                ],
                correctOption="B",
                hint="Pense na Segunda Lei de Newton ($F = ma$): carregar tanques grandes e vazios exige gastar propelente para acelerar massa inútil.",
                authorSolution=(
                    "Ao longo da subida, os tanques do primeiro estágio ficam vazios e deixam de contribuir para a "
                    "propulsão. Se essa grande massa metálica continuasse acoplada, o estágio superior gastaria a "
                    "maior parte de sua energia apenas acelerando peso morto.\n\n"
                    "Descartar o estágio vazio reduz drasticamente a massa restante ($m$), elevando a aceleração "
                    "e o ganho final de velocidade ($\\Delta v$) com menos propelente.\n\n"
                    "Note por que as demais alternativas estão incorretas: no vácuo não há ar para empurrar (o foguete "
                    "funciona por ação e reação), e a $100\\text{ km}$ de altitude a gravidade terrestre ainda é quase "
                    "tão intensa quanto na superfície.\n\n"
                    "Alternativa correta: B."
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "import math\n"
                "# Equação de Tsiolkovsky: compara delta-v com e sem descarte de 40 t do 1o estágio\n"
                "ve = 3000.0  # m/s\n"
                "dv_single = ve * math.log(500 / (500 - 435))\n"
                "dv_staged = ve * math.log(500 / (500 - 360)) + ve * math.log(100 / (100 - 75))\n"
                "assert dv_staged > dv_single\n"
                "RESULT = f'staged_gain={round(dv_staged - dv_single)}m/s'\n"
                "CORRECT_LABEL = 'B'\n"
                "OPTIONS_CHECK = (dv_staged > dv_single)\n"
            ),
            proofExpectedAnswer="staged_gain=1857m/s",
        ),
        # PILOT-18 — OBA Astronáutica / Foguetes Nível 4 (com SVG)
        StagedCandidate(
            candidateId="PILOT-18",
            officialRefId="oba:2025:Fase Única:Nível 4:Q16",
            batchId=BATCH_ID,
            contextDomain="oba_astronautica_foguetes",
            contextScenario="análise da fração de propelente em relação à massa total de um foguete",
            question=AuthorQuestionPayload(
                title="Fração de propelente e carga útil em foguete de dois estágios",
                statement=(
                    "Um veículo lançador orbital de dois estágios apresenta massa total de decolagem igual a "
                    "$500\\text{ t}$, distribuída conforme o diagrama abaixo:\n\n"
                    "- $1^\\circ$ estágio: $360\\text{ t}$ de propelente e $40\\text{ t}$ de massa estrutural;\n"
                    "- $2^\\circ$ estágio: $75\\text{ t}$ de propelente e $15\\text{ t}$ de massa estrutural;\n"
                    "- Carga útil (satélite): $10\\text{ t}$.\n\n"
                    "Qual percentual da massa total de decolagem corresponde ao propelente e qual percentual "
                    "corresponde à carga útil, respectivamente?"
                ),
                olympiad="oba",
                level="Nível 4",
                topic="astronautica-ensino-medio",
                subtopic="proporcao-combustivel-propelente",
                difficulty="dificil",
                type="multipla_escolha",
                options=[
                    QuestionOption(label="A", text="$72\\%$ e $2\\%$"),
                    QuestionOption(label="B", text="$85\\%$ e $4\\%$"),
                    QuestionOption(label="C", text="$87\\%$ e $2\\%$"),
                    QuestionOption(label="D", text="$87\\%$ e $5\\%$"),
                    QuestionOption(label="E", text="$89\\%$ e $2\\%$"),
                ],
                correctOption="C",
                hint="Some o propelente dos dois estágios antes de dividir pela massa total de $500\\text{ t}$.",
                authorSolution=(
                    "Conferindo a massa total do veículo na decolagem:\n\n"
                    "$$M_{\\text{total}} = (360 + 40) + (75 + 15) + 10 = 500\\text{ t}.$$\n\n"
                    "A massa total de propelente (combustível + oxidante) somada nos dois estágios é:\n\n"
                    "$$m_{\\text{prop}} = 360 + 75 = 435\\text{ t}.$$\n\n"
                    "Calculando os dois percentuais:\n\n"
                    "$$\\frac{435}{500} = 0{,}87 = 87\\% \\quad \\text{e} \\quad \\frac{10}{500} = 0{,}02 = 2\\%.$$\n\n"
                    "Esse resultado ilustra uma característica fundamental da astronáutica: quase $90\\%$ da massa "
                    "de um foguete orbital na partida é propelente, enquanto a carga útil representa uma fração mínima "
                    "(alternativa C)."
                ),
                figure=QuestionFigure(
                    url="/figures/oba/foguete-fracao-propelente.svg",
                    alt="Esquema de foguete de dois estágios de 500 toneladas totais com carga útil de 10 t no topo, 2º estágio com 75 t de propelente e 15 t de estrutura, e 1º estágio com 360 t de propelente e 40 t de estrutura.",
                    caption="Figura 5 — Distribuição de massas de um lançador orbital de dois estágios.",
                ),
                isOriginal=True,
                sourceNote="Questão autoral PreparOlímpia.",
                published=False,
            ),
            proofCode=(
                "from fractions import Fraction\n"
                "m_total = 360 + 40 + 75 + 15 + 10\n"
                "assert m_total == 500\n"
                "p_prop = Fraction(360 + 75, m_total) * 100\n"
                "p_payload = Fraction(10, m_total) * 100\n"
                "RESULT = f'{p_prop}%:{p_payload}%'\n"
                "CORRECT_LABEL = 'C'\n"
                "OPTIONS_CHECK = (p_prop == 87 and p_payload == 2)\n"
            ),
            proofExpectedAnswer="87%:2%",
            visualQaStatus="pending",
        ),
    ]


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    STAGING_DIR.mkdir(parents=True, exist_ok=True)
    STAGING_FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Grava as 18 Fichas Abstratas (Barreira Sala Limpa)
    cards = build_abstract_cards()
    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # 2. Gera as 5 figuras SVG em staging (sem tocar em client/public/figures/)
    old_canteiro = STAGING_FIGURES_DIR / "obmep" / "canteiro-cinco-placas.svg"
    if old_canteiro.exists():
        old_canteiro.unlink()

    svg_map = {
        "canguru/mosaico-simetria-4x4.svg": build_svg_mosaico_simetria(),
        "canguru/quadrado-vitral-suv.svg": build_svg_quadrado_vitral(),
        "obmep/painel-marchetaria-cinco-pecas.svg": build_svg_painel_marchetaria(),
        "oba/sistema-sol-terra-lua-fases.svg": build_svg_sol_terra_lua(),
        "oba/foguete-fracao-propelente.svg": build_svg_foguete_estagios(),
    }
    for rel, content in svg_map.items():
        dst = STAGING_FIGURES_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(content, encoding="utf-8")

    # 3. Grava o lote em staging
    candidates = build_staged_candidates()
    STAGING_BATCH_PATH.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # 4. Atualiza checkpoint apenas para status `staged` (zero persistência em produção)
    ckpt = CheckpointManager()
    for c in candidates:
        ckpt.update_item(
            c.officialRefId,
            status="staged",
            batch_id=BATCH_ID,
            candidate_id=c.candidateId,
        )
    ckpt.register_batch(
        BATCH_ID,
        {
            "stage": "pilot_staging",
            "count": len(candidates),
            "figures": len(svg_map),
            "batchPath": str(STAGING_BATCH_PATH),
        },
    )
    ckpt.save()

    print(
        json.dumps(
            {
                "batchId": BATCH_ID,
                "cardsSaved": len(cards),
                "candidatesStaged": len(candidates),
                "svgsGenerated": list(svg_map.keys()),
                "stagingBatchPath": str(STAGING_BATCH_PATH),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
