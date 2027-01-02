"""Toolkit SVG do PreparOlímpia com Autonomia Editorial por Olimpíada.

Suporta tanto:
  1. Ilustrações contextualizadas coloridas e temáticas (OBMEP, Canguru, Mandacaru,
     Cactus, OBA N1–N3 e cenários aplicados) — com gradientes suaves, cenas ricas,
     alto contraste, tipografia nítida e zero poluição visual;
  2. Esquemas técnicos e geométricos formais/sóbrios (OBM, demonstrações avançadas,
     gráficos de precisão da OBA N4 / OMIF).

Mantém compatibilidade retroativa com `PALETTE` e a API base de `EditorialSvg`.
"""

from __future__ import annotations

import math
from typing import Sequence
from xml.sax.saxutils import escape

# Paleta base editorial (compatibilidade + modo formal)
PALETTE = {
    "bg": "#ffffff",
    "ink": "#0f2452",          # traço principal e rótulos primários
    "fill_light": "#f7f9fd",   # preenchimento suave de polígonos
    "fill_blue": "#eef3fc",    # preenchimento suave azulado
    "gold_fill": "#f2b418",    # destaque sombreado
    "gold_stroke": "#b57c00",  # contorno de destaque
    "gold_dash": "#c98a00",    # altura / marca auxiliar dourada
    "gold_text": "#9a6800",    # rótulos secundários / pontos médios / incógnitas
    "grid": "#8ea3c9",         # malhas e linhas auxiliares tracejadas
    "muted_text": "#3d527d",   # legendas internas de medidas
    "accent_blue": "#1d4ed8",  # órbitas / trajetórias científicas
    "orbit_soft": "#dbeafe",   # atmosfera / cone de sombra suave
    "slate": "#475569",        # estrutura metálica / sombra
}

# Paletas temáticas harmoniosas por perfil de olimpíada
THEMES: dict[str, dict[str, str]] = {
    "editorial_formal": {
        "bg": "#ffffff",
        "surface": "#f8fafc",
        "border": "#cbd5e1",
        "ink": "#0f2452",
        "muted": "#3d527d",
        "primary": "#1d4ed8",
        "primary_soft": "#e0e7ff",
        "accent": "#b57c00",
        "accent_soft": "#fef3c7",
        "secondary": "#0f766e",
        "secondary_soft": "#ccfbf1",
    },
    "canguru_ludico": {
        "bg": "#fffdf8",
        "surface": "#f8fafc",
        "border": "#e2e8f0",
        "ink": "#1e293b",
        "muted": "#475569",
        "cobalt": "#2563eb",
        "cobalt_soft": "#dbeafe",
        "coral": "#ea580c",
        "coral_soft": "#ffedd5",
        "emerald": "#059669",
        "emerald_soft": "#d1fae5",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "plum": "#7c3aed",
        "plum_soft": "#ede9fe",
        "rose": "#e11d48",
        "rose_soft": "#ffe4e6",
    },
    "obmep_ilustrado": {
        "bg": "#fdfcf9",
        "surface": "#f8fafc",
        "border": "#cbd5e1",
        "ink": "#0f2452",
        "muted": "#475569",
        "teal": "#0d9488",
        "teal_soft": "#ccfbf1",
        "wood_dark": "#92400e",
        "wood_mid": "#d97706",
        "wood_light": "#fde68a",
        "wood_warm": "#fed7aa",
        "leaf": "#15803d",
        "leaf_soft": "#dcfce7",
        "sky": "#0284c7",
        "sky_soft": "#e0f2fe",
        "terracotta": "#c2410c",
    },
    "mandacaru_nordeste": {
        "bg": "#fffdf5",
        "surface": "#fefce8",
        "border": "#fde68a",
        "ink": "#1c1917",
        "muted": "#57534e",
        "sun": "#eab308",
        "sun_soft": "#fef9c3",
        "terracotta": "#c2410c",
        "terracotta_soft": "#ffedd5",
        "cactus": "#15803d",
        "cactus_soft": "#dcfce7",
        "sky": "#0369a1",
        "sky_soft": "#e0f2fe",
        "crimson": "#dc2626",
        "crimson_soft": "#fee2e2",
    },
    "cactus_escolar": {
        "bg": "#fbfdff",
        "surface": "#f1f5f9",
        "border": "#cbd5e1",
        "ink": "#0f2452",
        "muted": "#475569",
        "emerald": "#059669",
        "emerald_soft": "#d1fae5",
        "blue": "#2563eb",
        "blue_soft": "#dbeafe",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "berry": "#db2777",
        "berry_soft": "#fce7f3",
        "violet": "#7c3aed",
        "violet_soft": "#ede9fe",
        "orange": "#ea580c",
        "orange_soft": "#ffedd5",
    },
    "omif_tecnico": {
        "bg": "#f8fafc",
        "surface": "#ffffff",
        "border": "#94a3b8",
        "ink": "#0f172a",
        "muted": "#334155",
        "blueprint": "#1d4ed8",
        "blueprint_soft": "#dbeafe",
        "cyan": "#0891b2",
        "cyan_soft": "#cffafe",
        "circuit": "#059669",
        "circuit_soft": "#d1fae5",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "steel": "#475569",
        "steel_soft": "#e2e8f0",
    },
    "oba_espacial": {
        "space_top": "#071026",
        "space_mid": "#0f1f44",
        "space_bot": "#172d5e",
        "star": "#f8fafc",
        "orbit": "#93c5fd",
        "sun_core": "#fef08a",
        "sun_mid": "#f59e0b",
        "sun_glow": "#f97316",
        "earth_ocean": "#2563eb",
        "earth_ocean_deep": "#1d4ed8",
        "earth_land": "#22c55e",
        "earth_atmo": "#60a5fa",
        "moon_lit": "#f1f5f9",
        "moon_dark": "#64748b",
        "moon_crater": "#94a3b8",
        "rocket_body": "#f8fafc",
        "rocket_shade": "#cbd5e1",
        "rocket_accent": "#ef4444",
        "rocket_gold": "#f59e0b",
        "flame_outer": "#f97316",
        "flame_inner": "#fef08a",
        "ink_light": "#f8fafc",
        "muted_light": "#cbd5e1",
        "card_bg": "#0f1f44",
        "card_border": "#3b82f6",
    },
}

FONT_FAMILY = "Plus Jakarta Sans, Arial, sans-serif"


class EditorialSvg:
    """Construtor vetorial determinístico para diagramas formais e ilustrações temáticas."""

    def __init__(
        self,
        width: int = 360,
        height: int = 220,
        aria_label: str = "",
        *,
        bg: str = PALETTE["bg"],
        bg_rx: float = 0,
    ) -> None:
        self.width = width
        self.height = height
        self.aria_label = aria_label
        self.defs: list[str] = []
        self.elements: list[str] = []
        if bg and bg != "none":
            rx_attr = f' rx="{bg_rx:g}"' if bg_rx > 0 else ""
            self.elements.append(
                f'  <rect width="{width}" height="{height}"{rx_attr} fill="{bg}"/>'
            )

    def add_def(self, snippet: str) -> None:
        self.defs.append(f"    {snippet}")

    def linear_gradient(
        self,
        grad_id: str,
        stops: Sequence[tuple[str, str, float | None]],
        *,
        x1: str = "0%",
        y1: str = "0%",
        x2: str = "0%",
        y2: str = "100%",
    ) -> str:
        parts = [f'<linearGradient id="{grad_id}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">']
        for offset, color, opacity in stops:
            op = f' stop-opacity="{opacity:g}"' if opacity is not None else ""
            parts.append(f'  <stop offset="{offset}" stop-color="{color}"{op}/>')
        parts.append("</linearGradient>")
        self.add_def("\n    ".join(parts))
        return f"url(#{grad_id})"

    def radial_gradient(
        self,
        grad_id: str,
        stops: Sequence[tuple[str, str, float | None]],
        *,
        cx: str = "50%",
        cy: str = "50%",
        r: str = "50%",
        fx: str | None = None,
        fy: str | None = None,
    ) -> str:
        f_attrs = ""
        if fx is not None:
            f_attrs += f' fx="{fx}"'
        if fy is not None:
            f_attrs += f' fy="{fy}"'
        parts = [f'<radialGradient id="{grad_id}" cx="{cx}" cy="{cy}" r="{r}"{f_attrs}>']
        for offset, color, opacity in stops:
            op = f' stop-opacity="{opacity:g}"' if opacity is not None else ""
            parts.append(f'  <stop offset="{offset}" stop-color="{color}"{op}/>')
        parts.append("</radialGradient>")
        self.add_def("\n    ".join(parts))
        return f"url(#{grad_id})"

    def add_soft_shadow(self, filter_id: str = "softShadow", dy: float = 2, blur: float = 3, opacity: float = 0.14) -> str:
        self.add_def(
            f'<filter id="{filter_id}" x="-15%" y="-15%" width="130%" height="130%">'
            f'<feDropShadow dx="0" dy="{dy:g}" stdDeviation="{blur:g}" flood-color="#0f172a" flood-opacity="{opacity:g}"/>'
            f"</filter>"
        )
        return f"url(#{filter_id})"

    def raw(self, snippet: str) -> None:
        self.elements.append(f"  {snippet}")

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        *,
        fill: str = PALETTE["fill_light"],
        stroke: str = PALETTE["ink"],
        stroke_width: float = 2.5,
        fill_opacity: float | None = None,
        rx: float = 0,
        dash: str = "",
        extra: str = "",
    ) -> None:
        attrs = [
            f'x="{x:g}"',
            f'y="{y:g}"',
            f'width="{w:g}"',
            f'height="{h:g}"',
            f'fill="{fill}"',
        ]
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fill_opacity:g}"')
        if stroke != "none":
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{stroke_width:g}"')
        if rx > 0:
            attrs.append(f'rx="{rx:g}"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if extra:
            attrs.append(extra)
        self.raw(f"<rect {' '.join(attrs)}/>")

    def path(
        self,
        d: str,
        *,
        fill: str = "none",
        stroke: str = "none",
        stroke_width: float = 2.0,
        fill_opacity: float | None = None,
        stroke_opacity: float | None = None,
        dash: str = "",
        linecap: str = "round",
        linejoin: str = "round",
        extra: str = "",
    ) -> None:
        attrs = [f'd="{d}"', f'fill="{fill}"']
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fill_opacity:g}"')
        if stroke != "none":
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{stroke_width:g}"')
            attrs.append(f'stroke-linecap="{linecap}"')
            attrs.append(f'stroke-linejoin="{linejoin}"')
            if stroke_opacity is not None:
                attrs.append(f'stroke-opacity="{stroke_opacity:g}"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if extra:
            attrs.append(extra)
        self.raw(f"<path {' '.join(attrs)}/>")

    def polygon(
        self,
        points: list[tuple[float, float]],
        *,
        fill: str = PALETTE["fill_blue"],
        stroke: str = PALETTE["ink"],
        stroke_width: float = 2.5,
        fill_opacity: float | None = None,
        extra: str = "",
    ) -> None:
        pts = " ".join(f"{x:g},{y:g}" for x, y in points)
        attrs = [f'points="{pts}"', f'fill="{fill}"']
        if stroke != "none":
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{stroke_width:g}"')
            attrs.append('stroke-linejoin="round"')
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fill_opacity:g}"')
        if extra:
            attrs.append(extra)
        self.raw(f"<polygon {' '.join(attrs)}/>")

    def polyline(
        self,
        points: list[tuple[float, float]],
        *,
        stroke: str = PALETTE["ink"],
        stroke_width: float = 1.8,
        dash: str = "",
        linecap: str = "round",
    ) -> None:
        pts = " ".join(f"{x:g},{y:g}" for x, y in points)
        attrs = [
            f'points="{pts}"',
            'fill="none"',
            f'stroke="{stroke}"',
            f'stroke-width="{stroke_width:g}"',
            f'stroke-linecap="{linecap}"',
            'stroke-linejoin="round"',
        ]
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        self.raw(f"<polyline {' '.join(attrs)}/>")

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        stroke: str = PALETTE["ink"],
        stroke_width: float = 2.0,
        dash: str = "",
        linecap: str = "round",
        stroke_opacity: float | None = None,
    ) -> None:
        attrs = [
            f'x1="{x1:g}"',
            f'y1="{y1:g}"',
            f'x2="{x2:g}"',
            f'y2="{y2:g}"',
            f'stroke="{stroke}"',
            f'stroke-width="{stroke_width:g}"',
            f'stroke-linecap="{linecap}"',
        ]
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if stroke_opacity is not None:
            attrs.append(f'stroke-opacity="{stroke_opacity:g}"')
        self.raw(f"<line {' '.join(attrs)}/>")

    def arrow(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        stroke: str = PALETTE["ink"],
        stroke_width: float = 2.0,
        head_size: float = 7.0,
        dash: str = "",
    ) -> None:
        self.line(x1, y1, x2, y2, stroke=stroke, stroke_width=stroke_width, dash=dash)
        angle = math.atan2(y2 - y1, x2 - x1)
        a1 = angle + math.pi * 0.82
        a2 = angle - math.pi * 0.82
        p1 = (x2 + head_size * math.cos(a1), y2 + head_size * math.sin(a1))
        p2 = (x2 + head_size * math.cos(a2), y2 + head_size * math.sin(a2))
        self.polygon([(x2, y2), p1, p2], fill=stroke, stroke="none", stroke_width=0)

    def circle(
        self,
        cx: float,
        cy: float,
        r: float,
        *,
        fill: str = PALETTE["ink"],
        stroke: str = "none",
        stroke_width: float = 2.0,
        fill_opacity: float | None = None,
        stroke_opacity: float | None = None,
        dash: str = "",
        extra: str = "",
    ) -> None:
        attrs = [
            f'cx="{cx:g}"',
            f'cy="{cy:g}"',
            f'r="{r:g}"',
            f'fill="{fill}"',
        ]
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fill_opacity:g}"')
        if stroke != "none":
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{stroke_width:g}"')
            if stroke_opacity is not None:
                attrs.append(f'stroke-opacity="{stroke_opacity:g}"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        if extra:
            attrs.append(extra)
        self.raw(f"<circle {' '.join(attrs)}/>")

    def ellipse(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        *,
        fill: str = "none",
        stroke: str = PALETTE["ink"],
        stroke_width: float = 2.0,
        fill_opacity: float | None = None,
        dash: str = "",
    ) -> None:
        attrs = [
            f'cx="{cx:g}"',
            f'cy="{cy:g}"',
            f'rx="{rx:g}"',
            f'ry="{ry:g}"',
            f'fill="{fill}"',
        ]
        if fill_opacity is not None:
            attrs.append(f'fill-opacity="{fill_opacity:g}"')
        if stroke != "none":
            attrs.append(f'stroke="{stroke}"')
            attrs.append(f'stroke-width="{stroke_width:g}"')
        if dash:
            attrs.append(f'stroke-dasharray="{dash}"')
        self.raw(f"<ellipse {' '.join(attrs)}/>")

    def vertex(self, x: float, y: float, *, highlight: bool = False, r: float = 3.5, fill: str | None = None) -> None:
        color = fill or (PALETTE["gold_stroke"] if highlight else PALETTE["ink"])
        self.circle(x, y, r, fill=color, stroke="#ffffff", stroke_width=1.2)

    def badge(
        self,
        cx: float,
        cy: float,
        content: str,
        *,
        w: float = 0,
        h: float = 22,
        fill: str = "#ffffff",
        stroke: str = "#cbd5e1",
        text_fill: str = PALETTE["ink"],
        size: int = 12,
        weight: int = 700,
        rx: float = 10,
    ) -> None:
        box_w = w if w > 0 else max(32, len(content) * (size * 0.62) + 18)
        self.rect(
            cx - box_w / 2,
            cy - h / 2,
            box_w,
            h,
            fill=fill,
            stroke=stroke,
            stroke_width=1.3,
            rx=rx,
        )
        self.text(cx, cy + size * 0.36, content, size=size, weight=weight, fill=text_fill)

    def starfield(self, coords: Sequence[tuple[float, float, float]], color: str = "#f8fafc") -> None:
        for sx, sy, sr in coords:
            op = 0.85 if sr >= 1.4 else 0.55
            self.circle(sx, sy, sr, fill=color, fill_opacity=op)

    def text(
        self,
        x: float,
        y: float,
        content: str,
        *,
        size: int = 14,
        weight: int = 700,
        fill: str = PALETTE["ink"],
        anchor: str = "middle",
    ) -> None:
        safe = escape(content)
        self.raw(
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" '
            f'font-family="{FONT_FAMILY}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{safe}</text>'
        )

    def render(self) -> str:
        safe_aria = escape(self.aria_label, {'"': "&quot;"})
        header = (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {self.width} {self.height}" '
            f'width="{self.width}" height="{self.height}" '
            f'role="img" aria-label="{safe_aria}">'
        )
        lines = [header]
        if self.defs:
            lines.append("  <defs>")
            lines.extend(self.defs)
            lines.append("  </defs>")
        lines.extend(self.elements)
        lines.append("</svg>\n")
        return "\n".join(lines)
