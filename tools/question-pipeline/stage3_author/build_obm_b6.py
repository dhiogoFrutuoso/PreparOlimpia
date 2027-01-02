"""Gera o lote obm_b6 (25 questões dissertativas da OBM + 2 SVGs formais)."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PIPELINE_DIR = ROOT / "tools" / "question-pipeline"
sys.path.insert(0, str(PIPELINE_DIR))

from common.schemas import (
    AbstractCard,
    AuthorQuestionPayload,
    QuestionFigure,
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b6"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_potencia_ponto() -> str:
    """Diagrama formal: tangente PT e secante PAB a uma circunferência de centro O."""
    svg = EditorialSvg(
        520,
        290,
        aria_label="Circunferência de centro O, tangente PT e secante PAB com ponto médio M da corda AB",
        bg=T["bg"],
    )
    # Centro O=(340, 155), raio R=92
    ox, oy, r = 340.0, 155.0, 92.0
    svg.circle(ox, oy, r, fill=T["surface"], stroke=T["ink"], stroke_width=2.0)

    # Secante horizontal passando por A e B em y = oy + 46 (metade do raio -> chord bem visível)
    # y_sec = 201 -> dx = sqrt(92^2 - 46^2) = 79.67
    y_sec = oy + 46.0
    dx = math.sqrt(r * r - 46.0 * 46.0)
    ax, ay = ox - dx, y_sec
    bx, by = ox + dx, y_sec
    mx, my = ox, y_sec
    px, py = 78.0, y_sec

    # Tangente superior a partir de P=(78, 201) para o círculo O=(340, 155), r=92
    vx, vy = ox - px, oy - py
    d_po = math.hypot(vx, vy)
    alpha = math.atan2(vy, vx)
    beta = math.asin(r / d_po)
    # Tangente superior -> ângulo alpha - beta
    ang_pt = alpha - beta
    l_pt = math.sqrt(d_po * d_po - r * r)
    tx = px + l_pt * math.cos(ang_pt)
    ty = py + l_pt * math.sin(ang_pt)

    # Segmentos auxiliares (raios OT, OA, altura OM)
    svg.line(ox, oy, tx, ty, stroke=T["primary"], stroke_width=1.6, dash="5,4")
    svg.line(ox, oy, mx, my, stroke=T["accent"], stroke_width=1.6, dash="4,4")
    svg.line(ox, oy, ax, ay, stroke=T["muted"], stroke_width=1.4, dash="4,4")

    # Secante PAB e tangente PT
    svg.line(px, py, bx, by, stroke=T["ink"], stroke_width=2.2)
    svg.line(px, py, tx, ty, stroke=T["primary"], stroke_width=2.3)

    # Marca de ângulo reto em M
    s = 10.0
    svg.line(mx - s, my, mx - s, my - s, stroke=T["accent"], stroke_width=1.4)
    svg.line(mx - s, my - s, mx, my - s, stroke=T["accent"], stroke_width=1.4)

    # Marca de ângulo reto em T
    ux_to, uy_to = (ox - tx) / r, (oy - ty) / r
    ux_tp, uy_tp = (px - tx) / l_pt, (py - ty) / l_pt
    p1x, p1y = tx + s * ux_to, ty + s * uy_to
    p2x, p2y = tx + s * ux_tp, ty + s * uy_tp
    pcx, pcy = p1x + s * ux_tp, p1y + s * uy_tp
    svg.line(p1x, p1y, pcx, pcy, stroke=T["primary"], stroke_width=1.4)
    svg.line(pcx, pcy, p2x, p2y, stroke=T["primary"], stroke_width=1.4)

    # Pontos
    for x, y in [(px, py), (ax, ay), (bx, by), (mx, my), (tx, ty), (ox, oy)]:
        svg.circle(x, y, 3.8, fill=T["ink"], stroke="none")

    # Rótulos bem afastados
    svg.text(px - 14, py + 5, "P", size=14, weight=700, fill=T["ink"])
    svg.text(ax - 12, ay + 20, "A", size=14, weight=700, fill=T["ink"])
    svg.text(mx, my + 20, "M", size=13, weight=700, fill=T["accent"], anchor="middle")
    svg.text(bx + 12, by + 20, "B", size=14, weight=700, fill=T["ink"])
    svg.text(tx - 6, ty - 12, "T", size=14, weight=700, fill=T["primary"], anchor="end")
    svg.text(ox + 12, oy - 6, "O", size=14, weight=700, fill=T["ink"])

    # Cotas
    svg.text((px + ax) / 2, py + 19, "8", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((ax + mx) / 2, py - 8, "5", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text((mx + bx) / 2, py - 8, "5", size=12, weight=700, fill=T["muted"], anchor="middle")
    svg.text(ox + 14, (oy + my) / 2 + 4, "d", size=13, weight=700, fill=T["accent"])
    svg.text((ox + tx) / 2 + 14, (oy + ty) / 2 + 4, "R = 13", size=12, weight=700, fill=T["primary"])
    svg.text((px + tx) / 2 - 14, (py + ty) / 2 - 10, "PT", size=13, weight=700, fill=T["primary"], anchor="end")

    fname = "obm-b6-01-potencia-ponto-secante.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_estrela_hexagonal() -> str:
    """Diagrama formal: hexágono regular com 6 triângulos equiláteros externos (estrela de 6 pontas)."""
    svg = EditorialSvg(
        420,
        340,
        aria_label="Hexágono regular de lado 6 cm com seis triângulos equiláteros construídos sobre seus lados formando uma estrela de seis pontas",
        bg=T["bg"],
    )
    cx, cy = 210.0, 170.0
    r_hex = 74.0
    r_tip = r_hex * math.sqrt(3.0)

    hex_pts = []
    for k in range(6):
        ang = math.radians(60 * k)
        hex_pts.append((cx + r_hex * math.cos(ang), cy + r_hex * math.sin(ang)))

    tip_pts = []
    for k in range(6):
        ang = math.radians(60 * k + 30)
        tip_pts.append((cx + r_tip * math.cos(ang), cy + r_tip * math.sin(ang)))

    # 6 pontas externas sombreadas
    for k in range(6):
        p1 = hex_pts[k]
        p2 = hex_pts[(k + 1) % 6]
        tip = tip_pts[k]
        svg.polygon(
            [p1, tip, p2],
            fill=T["accent_soft"],
            fill_opacity=0.65,
            stroke=T["ink"],
            stroke_width=1.8,
        )

    # Hexágono central
    svg.polygon(hex_pts, fill=T["surface"], stroke=T["ink"], stroke_width=2.2)

    # Linhas radiais suaves para evidenciar os 6 triângulos internos
    for p in hex_pts:
        svg.line(cx, cy, p[0], p[1], stroke=T["muted"], stroke_width=1.1, dash="4,4")

    # Destaque de um lado do hexágono (lado superior horizontal: k=4 para k=5 -> 240° a 300°)
    p_top_l = hex_pts[4]
    p_top_r = hex_pts[5]
    svg.line(p_top_l[0], p_top_l[1], p_top_r[0], p_top_r[1], stroke=T["accent"], stroke_width=2.8)
    svg.text(cx, p_top_l[1] + 18, "6 cm", size=13, weight=700, fill=T["accent"], anchor="middle")

    # Cota em uma aresta da ponta superior (entre p_top_r e tip_pts[4])
    tip_top = tip_pts[4]
    svg.text(
        (p_top_r[0] + tip_top[0]) / 2 + 24,
        (p_top_r[1] + tip_top[1]) / 2 + 2,
        "6 cm",
        size=12,
        weight=700,
        fill=T["ink"],
        anchor="start",
    )

    svg.circle(cx, cy, 3.2, fill=T["muted"], stroke="none")
    svg.text(cx, cy + 16, "O", size=12, weight=700, fill=T["muted"], anchor="middle")

    fname = "obm-b6-19-estrela-hexagonal.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_01 = build_svg_potencia_ponto()
    fig_19 = build_svg_estrela_hexagonal()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        topic: str,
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
                olympiad="obm",
                area="matematica",
                targetPhase="Fase Única",
                targetLevel=level,
                targetType="dissertativa",
                topic=topic,
                subtopic="",
                difficulty=difficulty,
                coreSkill=core_skill,
                mathematicalOrScientificMechanism=mechanism,
                givenStructure=given,
                askedStructure=asked,
                inversionDirective=inversion,
                requiresFigure=has_fig,
                figureArchetype=figure_archetype,
                visualStyle="esquema_tecnico_formal" if has_fig else "texto_puro",
                abstractionProfile="formal_olimpico",
                sourceKind="metadata_only",
            )
        )
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="obm",
            level=level,
            topic=topic,
            subtopic="",
            difficulty=difficulty,
            type="dissertativa",
            options=[],
            correctOption="",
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

    # 01 — 2020 N3 Q04 — geometria (SVG)
    add_item(
        1,
        "obm:2020:Fase Única:Nível 3:Q04",
        "geometria",
        "Nível 3",
        "dificil",
        "potencia_ponto_corda_tangente",
        "Tangente e secante traçadas de um ponto externo a uma circunferência de raio 13 com corda de comprimento 10",
        "Combinar potência de ponto (PT² = PA·PB) com Pitágoras no triângulo retângulo OMA.",
        "PB = PA + AB = 8 + 10 = 18 => PT² = 8·18 = 144 => PT = 12; AM = 5 e R = 13 => d = OM = sqrt(13² - 5²) = 12.",
        "Raio R = 13, segmento externo PA = 8 e corda interna AB = 10 com ponto médio M.",
        "Comprimento da tangente PT e distância d do centro O à reta secante PAB.",
        "Conectar potência de ponto e distância de corda ao centro com valores inteiros exatos.",
        "Potência de ponto e distância de corda ao centro",
        (
            "No esquema ao lado, uma secante traçada a partir do ponto externo $P$ atravessa a curva circular "
            "centrada em $O$ (raio $R = 13$) nos pontos $A$ e $B$, tais que $PA = 8$ e $AB = 10$. "
            "O segmento $PT$ tangencia essa curva em $T$, enquanto $M$ divide a corda $AB$ em duas metades congruentes.\n\n"
            "a) Empregando potência de ponto, obtenha o comprimento do segmento tangente $PT$.\n"
            "b) Calcule o afastamento perpendicular $d = OM$ entre o centro $O$ e a secante $PAB$."
        ),
        "Em (a), note que $PB = PA + AB$ e $PT^2 = PA \\cdot PB$. Em (b), como $M$ é ponto médio da corda $AB$, o segmento $OM$ é perpendicular a $AB$ e $\\triangle OMA$ é retângulo em $M$.",
        (
            "**a)** Como $A$ situa-se entre $P$ e $B$, temos $PB = PA + AB = 8 + 10 = 18$. "
            "Pelo Teorema da Potência de Ponto em relação a $P$:\n"
            "$$PT^2 = PA \\cdot PB = 8 \\cdot 18 = 144 \\implies PT = 12.$$\n\n"
            "**b)** Sendo $M$ o ponto médio da corda $AB = 10$, temos $AM = 5$ e $OM \\perp AB$. "
            "Aplicando o Teorema de Pitágoras ao triângulo retângulo $OMA$ de hipotenusa $OA = R = 13$:\n"
            "$$d = OM = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12.$$\n\n"
            "**Resposta:** a) $PT = 12$; b) $d = 12$."
        ),
        "import math\npt = math.isqrt(8 * (8 + 10))\nd = math.isqrt(13**2 - 5**2)\nRESULT = (pt, d)",
        "(12, 12)",
        figure=QuestionFigure(
            url=fig_01,
            alt="Circunferência de centro O e raio 13 com tangente PT e secante PAB",
            caption="Secante PAB (PA = 8, AB = 10) e tangente PT em circunferência de raio 13.",
        ),
        figure_archetype="circunferencia_tangente_secante",
    )

    # 02 — 2020 N3 Q05 — teoria-dos-numeros
    add_item(
        2,
        "obm:2020:Fase Única:Nível 3:Q05",
        "teoria-dos-numeros",
        "Nível 3",
        "dificil",
        "divisibilidade_quinta_potencia_mod30",
        "Prova da divisibilidade de n⁵ - n por 30 para todo inteiro n e resto de 7¹⁰² módulo 30",
        "Fatorar n⁵ - n e usar Pequeno Teorema de Fermat para primos 2, 3 e 5.",
        "n⁵ - n = n(n-1)(n+1)(n²+1) é múltiplo de 2, 3 e 5 => divisível por 30; como 7⁴ ≡ 1 (mod 30), 7¹⁰² ≡ 7² = 49 ≡ 19 (mod 30).",
        "Expressão polinomial n⁵ - n para n inteiro e potência 7¹⁰² módulo 30.",
        "Demonstração de que 30 divide n⁵ - n e resto da divisão de 7¹⁰² por 30.",
        "Relacionar a fatoração de n⁵ - n com redução exponencial módulo 30.",
        "Divisibilidade de $n^5 - n$ por 30 e congruência modular",
        (
            "a) Demonstre que o polinômio aritmético $n^5 - n$ deixa resto nulo ao ser dividido por $30$, "
            "qualquer que seja o inteiro $n$.\n"
            "b) Empregando congruências modulares, obtenha o resíduo mínimo não negativo de $7^{102}$ módulo $30$."
        ),
        "Em (a), fatore $n^5 - n = n(n - 1)(n + 1)(n^2 + 1)$ e analise separadamente os fatores primos $2$, $3$ e $5$ (ou use Fermat). Em (b), observe quanto vale $7^4 \\pmod{30}$.",
        (
            "**a)** Fatorando a expressão:\n"
            "$$n^5 - n = n(n^4 - 1) = n(n - 1)(n + 1)(n^2 + 1).$$\n"
            "- **Múltiplo de $2$ e $3$:** $(n - 1)n(n + 1)$ é produto de três inteiros consecutivos, "
            "logo divisível por $2$ e por $3$ (portanto por $6$).\n"
            "- **Múltiplo de $5$:** pelo Pequeno Teorema de Fermat, $n^5 \\equiv n \\pmod 5$ para todo $n \\in \\mathbb{Z}$ "
            "(ou testando os restos $0, \\pm 1, \\pm 2$ módulo $5$, em que $n^2 + 1 \\equiv 0$ para $n \\equiv \\pm 2$).\n"
            "Como $\\operatorname{mdc}(6, 5) = 1$, concluímos que $30 \\mid (n^5 - n)$.\n\n"
            "**b)** Como $7^2 = 49 \\equiv 19 \\pmod{30}$ e $7^4 \\equiv 19^2 = 361 \\equiv 1 \\pmod{30}$, "
            "escrevendo $102 = 4 \\cdot 25 + 2$:\n"
            "$$7^{102} = (7^4)^{25} \\cdot 7^2 \\equiv 1^{25} \\cdot 49 \\equiv 19 \\pmod{30}.$$\n\n"
            "**Resposta:** a) Demonstrado; b) $19$."
        ),
        "ok = all((n**5 - n) % 30 == 0 for n in range(-50, 51))\nRESULT = (ok, pow(7, 102, 30))",
        "(True, 19)",
    )

    # 03 — 2020 N3 Q06 — algebra
    add_item(
        3,
        "obm:2020:Fase Única:Nível 3:Q06",
        "algebra",
        "Nível 3",
        "dificil",
        "equacao_funcional_involucao",
        "Resolução da equação funcional f(x) + 2f(1 - x) = 3x² + 3 via substituição involutiva x -> 1 - x",
        "Aplicar involução algébrica x -> 1 - x e eliminar termo conjugado por combinação linear.",
        "Substituição simétrica gera sistema linear 2x2 resolvido em f(x) = x² - 4x + 3; avaliação f(5) = 8.",
        "Identidade funcional acoplando valores em pontos simétricos em torno de 1/2.",
        "Fórmula fechada da função, conferência algébrica e imagem no argumento 5.",
        "Usar simetria involutiva sem assumir forma polinomial prévia.",
        "Equação funcional por substituição involutiva",
        (
            "Considere um mapeamento $g: \\mathbb{R} \\to \\mathbb{R}$ submetido, para qualquer escalar real $u$, "
            "à relação funcional:\n"
            "$$g(u) + 2g(1 - u) = 3u^2 + 3.$$\n\n"
            "a) Deduza a expressão fechada de $g(u)$ e confirme diretamente sua validade na identidade acima.\n"
            "b) Calcule a imagem $g(5)$."
        ),
        "Substitua $x$ por $1 - x$ na identidade para obter uma segunda equação linear nas incógnitas $f(x)$ e $f(1 - x)$.",
        (
            "**a)** Trocando $x$ por $1 - x$ na equação original:\n"
            "$$f(1 - x) + 2f(x) = 3(1 - x)^2 + 3 = 3x^2 - 6x + 6.$$\n"
            "Multiplicando essa nova equação por $2$ e subtraindo a equação inicial para eliminar $f(1 - x)$:\n"
            "$$3f(x) = 2(3x^2 - 6x + 6) - (3x^2 + 3) = 3x^2 - 12x + 9 \\implies f(x) = x^2 - 4x + 3.$$\n"
            "**Verificação:** $f(1 - x) = (1 - x)^2 - 4(1 - x) + 3 = x^2 + 2x$, logo "
            "$f(x) + 2f(1 - x) = (x^2 - 4x + 3) + 2(x^2 + 2x) = 3x^2 + 3$.\n\n"
            "**b)** $f(5) = 5^2 - 4(5) + 3 = 25 - 20 + 3 = 8$.\n\n"
            "**Resposta:** a) $f(x) = x^2 - 4x + 3$; b) $f(5) = 8$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nf = x**2 - 4*x + 3\nassert sp.simplify(f + 2*f.subs(x, 1 - x) - (3*x**2 + 3)) == 0\nRESULT = int(f.subs(x, 5))",
        "8",
    )

    # 04 — 2020 Universitário Q01 — teoria-dos-numeros
    add_item(
        4,
        "obm:2020:Fase Única:Universitário:Q01",
        "teoria-dos-numeros",
        "Universitário",
        "medio",
        "residuos_quadraticos_mod11",
        "Classificação dos resíduos quadráticos não nulos módulo 11 e solubilidade de x² ≡ 7 (mod 11)",
        "Enumerar k² mod 11 explorando simetria (-k)² = k² e analisar soma e existência de raiz quadrada de 7.",
        "Quadrados de 1..5 mod 11 dão {1, 4, 9, 5, 3}; soma = 22 = 2·11; 7 não pertence ao conjunto, logo x² ≡ 7 (mod 11) não tem solução.",
        "Corpo finito Z/11Z e congruência quadrática x² ≡ 7 (mod 11).",
        "Conjunto completo dos resíduos quadráticos não nulos módulo 11, sua soma e decisão sobre x² ≡ 7 (mod 11).",
        "Explorar a simetria k ↔ 11 - k e o critério de Euler para quadraticidade módulo 11.",
        "Resíduos quadráticos no corpo $\\mathbb{Z}/11\\mathbb{Z}$",
        (
            "No anel residual módulo $11$, chama-se *resíduo quadrático não nulo* toda classe "
            "$a \\in \\{1, 2, \\dots, 10\\}$ para a qual existe $k$ inteiro satisfazendo $k^2 \\equiv a \\pmod{11}$.\n\n"
            "a) Explorando a simetria $(11 - k)^2 \\equiv k^2 \\pmod{11}$, liste todos os resíduos "
            "quadráticos não nulos módulo $11$ e verifique que a soma deles é divisível por $11$.\n"
            "b) Decida, justificando pelo item anterior ou pelo critério de Euler ($7^5 \\pmod{11}$), "
            "se existe inteiro $x$ tal que $x^2 \\equiv 7 \\pmod{11}$."
        ),
        "Basta calcular $k^2 \\pmod{11}$ para $k = 1, 2, 3, 4, 5$, pois os demais valores repetem os mesmos quadrados por simetria.",
        (
            "**a)** Como $(11 - k)^2 \\equiv (-k)^2 = k^2 \\pmod{11}$, basta avaliar $k \\in \\{1, 2, 3, 4, 5\\}$:\n"
            "- $1^2 \\equiv 1$, $2^2 \\equiv 4$, $3^2 \\equiv 9$, $4^2 = 16 \\equiv 5$, $5^2 = 25 \\equiv 3 \\pmod{11}$.\n"
            "Portanto, o conjunto dos resíduos quadráticos não nulos módulo $11$ é $Q = \\{1, 3, 4, 5, 9\\}$, "
            "cuja soma vale $1 + 3 + 4 + 5 + 9 = 22 = 2 \\cdot 11$ (divisível por $11$).\n\n"
            "**b)** Como $7 \\notin Q$, a congruência $x^2 \\equiv 7 \\pmod{11}$ **não admite solução inteira** "
            "(equivalentemente, pelo critério de Euler, $7^{(11-1)/2} = 7^5 \\equiv -1 \\pmod{11}$).\n\n"
            "**Resposta:** a) $\\{1, 3, 4, 5, 9\\}$ com soma $22$; b) Não existe solução."
        ),
        "q = sorted({(k*k) % 11 for k in range(1, 11)})\nRESULT = (q, sum(q), 7 in q)",
        "([1, 3, 4, 5, 9], 22, False)",
    )

    # 05 — 2020 Universitário Q02 — algebra
    add_item(
        5,
        "obm:2020:Fase Única:Universitário:Q02",
        "algebra",
        "Universitário",
        "medio",
        "matriz_projecao_ortogonal_r2",
        "Construção da matriz de projeção ortogonal sobre a reta gerada por u = (3, 4) em R² e verificação de idempotência",
        "Montar P = (1/||u||²) u u^T, provar P² = P e projetar v = (10, 5)^T.",
        "||u||² = 25 => P = (1/25)[[9,12],[12,16]]; P² = P, tr(P) = 1, det(P) = 0; Pv = (1/25)(150, 200)^T = (6, 8)^T.",
        "Vetor diretor u = (3, 4)^T em R² e vetor v = (10, 5)^T.",
        "Matriz P da projeção ortogonal sobre span(u), verificação de P² = P e imagem Pv.",
        "Unir álgebra linear matricial (idempotência e posto 1) à interpretação geométrica da projeção.",
        "Matriz de projeção ortogonal em $\\mathbb{R}^2$ e idempotência",
        (
            "Em $\\mathbb{R}^2$, considere o vetor $u = \\begin{pmatrix} 3 \\\\ 4 \\end{pmatrix}$ e a "
            "matriz de projeção ortogonal sobre a reta gerada por $u$, definida por "
            "$P = \\dfrac{1}{\\|u\\|^2}\\,u u^{\\mathsf{T}}$.\n\n"
            "a) Escreva explicitamente as entradas da matriz $2 \\times 2$ dada por $P$ e verifique que $P^2 = P$.\n"
            "b) Calcule o vetor projetado $w = P v$ para $v = \\begin{pmatrix} 10 \\\\ 5 \\end{pmatrix}$ "
            "e confirme que $v - w$ é ortogonal a $u$."
        ),
        "Como $\\|u\\|^2 = 3^2 + 4^2 = 25$, forme o produto externo $u u^{\\mathsf{T}}$ ($2 \\times 1$ por $1 \\times 2$) e multiplique por $\\frac{1}{25}$.",
        (
            "**a)** Temos $\\|u\\|^2 = 3^2 + 4^2 = 25$, logo:\n"
            "$$P = \\frac{1}{25}\\begin{pmatrix} 3 \\\\ 4 \\end{pmatrix}\\begin{pmatrix} 3 & 4 \\end{pmatrix} = \\frac{1}{25}\\begin{pmatrix} 9 & 12 \\\\ 12 & 16 \\end{pmatrix}.$$\n"
            "Verificando a idempotência (usando $u^{\\mathsf{T}} u = \\|u\\|^2 = 25$):\n"
            "$$P^2 = \\frac{1}{25^2}\\,u(u^{\\mathsf{T}} u)u^{\\mathsf{T}} = \\frac{25}{25^2}\\,u u^{\\mathsf{T}} = P.$$\n\n"
            "**b)** Aplicando $P$ a $v = (10, 5)^{\\mathsf{T}}$:\n"
            "$$w = Pv = \\frac{1}{25}\\begin{pmatrix} 90 + 60 \\\\ 120 + 80 \\end{pmatrix} = \\frac{1}{25}\\begin{pmatrix} 150 \\\\ 200 \\end{pmatrix} = \\begin{pmatrix} 6 \\\\ 8 \\end{pmatrix}.$$\n"
            "Logo, $v - w = (4, -3)^{\\mathsf{T}}$, cujo produto interno com $u = (3, 4)^{\\mathsf{T}}$ vale "
            "$4 \\cdot 3 + (-3)\\cdot 4 = 0$, confirmando a ortogonalidade.\n\n"
            "**Resposta:** a) $P = \\dfrac{1}{25}\\begin{pmatrix} 9 & 12 \\\\ 12 & 16 \\end{pmatrix}$; b) $w = \\begin{pmatrix} 6 \\\\ 8 \\end{pmatrix}$."
        ),
        "import sympy as sp\nu = sp.Matrix([3, 4])\nP = (u * u.T) / (u.dot(u))\nv = sp.Matrix([10, 5])\nw = P * v\nassert P * P == P and (v - w).dot(u) == 0\nRESULT = (int(w[0]), int(w[1]))",
        "(6, 8)",
    )

    # 06 — 2020 Universitário Q03 — algebra
    add_item(
        6,
        "obm:2020:Fase Única:Universitário:Q03",
        "algebra",
        "Universitário",
        "dificil",
        "serie_aritmetico_geometrica_soma",
        "Avaliação exata da série aritmético-geométrica Σ n / 3^n por deslocamento de índices",
        "Multiplicar a soma parcial por 1/3, subtrair para reduzir a uma PG e passar ao limite.",
        "S - S/3 = Σ 1/3^n = (1/3)/(2/3) = 1/2 => (2/3)S = 1/2 => S = 3/4; soma parcial S_4 = 58/81.",
        "Série aritmético-geométrica infinita Σ_{n=1}^∞ n / 3^n.",
        "Soma exata da série infinita S e fração irredutível correspondente à soma parcial S_4.",
        "Demonstrar a convergência por deslocamento algébrico sem apelar a séries de potências prontas.",
        "Soma exata da série aritmético-geométrica $\\sum \\frac{n}{3^n}$",
        (
            "Considere a série aritmético-geométrica convergente $S = \\displaystyle\\sum_{n=1}^{\\infty} \\frac{n}{3^n}$.\n\n"
            "a) Calculando $S - \\dfrac{S}{3}$ por deslocamento de índices, obtenha o valor exato de $S$.\n"
            "b) Determine a fração irredutível correspondente à quarta soma parcial $S_4 = \\displaystyle\\sum_{n=1}^{4} \\frac{n}{3^n}$."
        ),
        "Escreva $S = \\frac{1}{3} + \\frac{2}{9} + \\frac{3}{27} + \\dots$ e $\\frac{S}{3} = \\frac{1}{9} + \\frac{2}{27} + \\frac{3}{81} + \\dots$, depois subtraia termo a termo os denominadores iguais.",
        (
            "**a)** Subtraindo $\\dfrac{S}{3}$ de $S$ e agrupando potências idênticas de $3$:\n"
            "$$\\frac{2}{3}S = S - \\frac{S}{3} = \\frac{1}{3} + \\frac{2 - 1}{3^2} + \\frac{3 - 2}{3^3} + \\dots = \\sum_{n=1}^{\\infty} \\frac{1}{3^n}.$$\n"
            "A série à direita é uma PG infinita de razão $q = \\dfrac{1}{3}$ e primeiro termo $\\dfrac{1}{3}$, cuja soma vale "
            "$\\dfrac{1/3}{1 - 1/3} = \\dfrac{1}{2}$. Portanto:\n"
            "$$\\frac{2}{3}S = \\frac{1}{2} \\implies S = \\frac{3}{4}.$$\n\n"
            "**b)** Somando os quatro primeiros termos com denominador $81$:\n"
            "$$S_4 = \\frac{1}{3} + \\frac{2}{9} + \\frac{3}{27} + \\frac{4}{81} = \\frac{27 + 18 + 9 + 4}{81} = \\frac{58}{81}.$$\n\n"
            "**Resposta:** a) $S = \\dfrac{3}{4}$; b) $S_4 = \\dfrac{58}{81}$."
        ),
        "from fractions import Fraction\ns4 = sum(Fraction(n, 3**n) for n in range(1, 5))\nRESULT = (Fraction(3, 4), s4)",
        "(Fraction(3, 4), Fraction(58, 81))",
    )

    # 07 — 2020 Universitário Q04 — algebra
    add_item(
        7,
        "obm:2020:Fase Única:Universitário:Q04",
        "algebra",
        "Universitário",
        "dificil",
        "recorrencia_integral_por_partes_exponencial",
        "Fórmula de redução por integração por partes para a família J_n = ∫_0^1 x^n e^x dx",
        "Aplicar integração por partes em J_n para obter J_n = e - n J_{n-1} e iterar até J_3.",
        "J_0 = e - 1; J_1 = e - (e - 1) = 1; J_2 = e - 2; J_3 = e - 3(e - 2) = 6 - 2e.",
        "Sequência de integrais definidas J_n = ∫_0^1 x^n e^x dx para inteiros n >= 0.",
        "Demonstração da recorrência J_n = e - n J_{n-1} (n >= 1) e avaliação exata de J_3 em função de e.",
        "Conectar integração por partes a recorrência linear de primeira ordem.",
        "Fórmula de redução para a integral $\\int_0^1 x^n e^x\\,dx$",
        (
            "Dado um índice inteiro $n \\ge 0$, introduza a família de integrais definidas:\n"
            "$$J_n = \\int_{0}^{1} x^n e^x\\,dx.$$\n\n"
            "a) Empregando integração por partes, estabeleça a relação de recorrência $J_n = e - n\\,J_{n-1}$ "
            "para todo $n \\ge 1$.\n"
            "b) Partindo de $J_0$, itere a recorrência para expressar $J_3$ em termos do número $e$."
        ),
        "Escolha $u = x^n$ ($du = n x^{n-1}\\,dx$) e $dv = e^x\\,dx$ ($v = e^x$) na fórmula $\\int_0^1 u\\,dv = [uv]_0^1 - \\int_0^1 v\\,du$.",
        (
            "**a)** Integrando por partes com $u = x^n$ e $dv = e^x\\,dx$ ($n \\ge 1$):\n"
            "$$J_n = \\bigl[x^n e^x\\bigr]_0^1 - \\int_{0}^{1} n x^{n-1} e^x\\,dx = (1^n e^1 - 0) - n\\,J_{n-1} = e - n\\,J_{n-1}.$$\n\n"
            "**b)** Calculando a base $J_0 = \\int_0^1 e^x\\,dx = e - 1$ e iterando:\n"
            "- $J_1 = e - 1 \\cdot (e - 1) = 1$;\n"
            "- $J_2 = e - 2 \\cdot 1 = e - 2$;\n"
            "- $J_3 = e - 3(e - 2) = 6 - 2e$.\n\n"
            "**Resposta:** a) $J_n = e - n\\,J_{n-1}$; b) $J_3 = 6 - 2e$."
        ),
        "import sympy as sp\nx = sp.Symbol('x')\nj3 = sp.integrate(x**3 * sp.exp(x), (x, 0, 1))\nRESULT = sp.simplify(j3 - (6 - 2*sp.E)) == 0",
        "True",
    )

    # 08 — 2020 Universitário Q05 — combinatoria
    add_item(
        8,
        "obm:2020:Fase Única:Universitário:Q05",
        "combinatoria",
        "Universitário",
        "dificil",
        "permutacoes_caoticas_desarranjos",
        "Contagem de permutações sem pontos fixos (desarranjos) para 5 revisores avaliando 5 manuscritos distintos",
        "Aplicar o Princípio da Inclusão-Exclusão para calcular D_5 e sua proporção em 5!.",
        "D_5 = 5!(1 - 1/1! + 1/2! - 1/3! + 1/4! - 1/5!) = 120 - 120 + 60 - 20 + 5 - 1 = 44; proporção = 44/120 = 11/30.",
        "Conjunto de 5 autores submetendo 1 manuscrito cada um para revisão cega cruzada.",
        "Total de distribuições bijetoras em que nenhum autor revisa o próprio manuscrito e fração correspondente sobre todas as permutações.",
        "Exigir derivação explícita pelo Princípio da Inclusão-Exclusão.",
        "Desarranjos na revisão cruzada de cinco manuscritos",
        (
            "Cinco pesquisadores submetem, cada qual, um artigo distinto para um seminário. "
            "A comissão organizadora deseja distribuir os $5$ artigos de modo que cada pesquisador "
            "avalie exatamente um trabalho e ninguém receba o próprio manuscrito.\n\n"
            "a) Utilizando o Princípio da Inclusão-Exclusão, calcule o total $D_5$ de distribuições válidas.\n"
            "b) Expresse como quociente simplificado entre inteiros coprimos a proporção $D_5 / 5!$."
        ),
        "Seja $A_i$ o conjunto das permutações em que o $i$-ésimo pesquisador recebe o próprio artigo; conte $\\left|\\bigcup_{i=1}^5 A_i\\right|$ somando e subtraindo interseções de $k$ conjuntos ($1 \\le k \\le 5$).",
        (
            "**a)** Para cada $i \\in \\{1, 2, 3, 4, 5\\}$, seja $A_i$ o conjunto das permutações em que o "
            "pesquisador $i$ recebe o próprio artigo. A interseção de $k$ desses conjuntos fixa $k$ posições "
            "e permuta livremente as $5 - k$ restantes, contendo $(5 - k)!$ elementos. "
            "Pelo Princípio da Inclusão-Exclusão:\n"
            "$$D_5 = 5! - \\binom{5}{1}4! + \\binom{5}{2}3! - \\binom{5}{3}2! + \\binom{5}{4}1! - \\binom{5}{5}0!$$\n"
            "$$D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44.$$\n\n"
            "**b)** A razão pedida é:\n"
            "$$\\frac{D_5}{5!} = \\frac{44}{120} = \\frac{11}{30}.$$\n\n"
            "**Resposta:** a) $D_5 = 44$; b) $\\dfrac{11}{30}$."
        ),
        "from itertools import permutations\nfrom fractions import Fraction\nd5 = sum(1 for p in permutations(range(5)) if all(p[i] != i for i in range(5)))\nRESULT = (d5, Fraction(d5, 120))",
        "(44, Fraction(11, 30))",
    )

    # 09 — 2020 Universitário Q06 — algebra
    add_item(
        9,
        "obm:2020:Fase Única:Universitário:Q06",
        "algebra",
        "Universitário",
        "dificil",
        "unicidade_raiz_real_derivada",
        "Demonstração da unicidade da raiz real do polinômio P(x) = x⁵ + 3x³ + 7x - 11 via Teorema de Rolle",
        "Demonstrar crescimento estrito pela derivada positiva e concluir unicidade do zero real.",
        "Derivada 5x⁴ + 9x² + 7 >= 7 impede dois zeros distintos via Rolle; P(1) = 0 garante unicidade.",
        "Expressão quíntica com coeficientes ímpares positivos e termo independente -11.",
        "Cota inferior uniforme da derivada e demonstração de que x = 1 é o único zero.",
        "Associar monotonicidade global à verificação direta do zero unitário.",
        "Unicidade de raiz real por monotonicidade estrita",
        (
            "Considere a função polinomial $P(x) = x^5 + 3x^3 + 7x - 11$ definida em $\\mathbb{R}$.\n\n"
            "a) Calcule $P'(x)$ e demonstre que $P'(x) \\ge 7$ para todo $x \\in \\mathbb{R}$.\n"
            "b) Utilizando o item anterior (ou o Teorema de Rolle), prove que $P(x) = 0$ possui "
            "exatamente uma raiz real e identifique-a."
        ),
        "Derive termo a termo para verificar que $P'(x)$ é uma soma de potências pares não negativas com a constante $7$. Se houvesse duas raízes reais distintas, o Teorema de Rolle exigiria um ponto onde $P'(c) = 0$.",
        (
            "**a)** Derivando termo a termo:\n"
            "$$P'(x) = 5x^4 + 9x^2 + 7.$$\n"
            "Como $x^4 \\ge 0$ e $x^2 \\ge 0$ para todo $x \\in \\mathbb{R}$, resulta imediatamente "
            "$P'(x) \\ge 0 + 0 + 7 = 7 > 0$.\n\n"
            "**b)** Por inspeção direta, $P(1) = 1 + 3 + 7 - 11 = 0$, portanto $x = 1$ é uma raiz real.\n"
            "Suponha, por absurdo, que existisse outra raiz real $r \\ne 1$. Como $P$ é contínua e "
            "derivável em $\\mathbb{R}$, o Teorema de Rolle aplicado ao intervalo fechado de extremos $1$ e $r$ "
            "garantiria a existência de $c$ entre $1$ e $r$ com $P'(c) = 0$, contradizendo $P'(c) \\ge 7$.\n"
            "Logo, $x = 1$ é a única raiz real de $P$.\n\n"
            "**Resposta:** a) $P'(x) = 5x^4 + 9x^2 + 7 \\ge 7$; b) Raiz real única $x = 1$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nP = x**5 + 3*x**3 + 7*x - 11\nroots = sp.real_roots(P)\nRESULT = (len(roots), int(roots[0]))",
        "(1, 1)",
    )

    # 10 — 2019 Geral Q01 — Nível 1 — logica — facil
    add_item(
        10,
        "obm:2019:Fase Única:Geral:Q01",
        "logica",
        "Nível 1",
        "facil",
        "deducao_ordem_chegada_corrida",
        "Dedução da ordem exata de chegada de quatro ciclistas a partir de três restrições posicionais",
        "Eliminar posições impossíveis e construir a única permutação compatível com todas as pistas.",
        "Clues: Diego chegou logo antes de Bruno (DB consecutivo); Ana não foi 1ª nem 4ª; Clara chegou antes de Diego => única ordem: Clara, Diego, Bruno, Ana? Não, Ana não foi 4ª -> Clara, Ana, Diego, Bruno!",
        "Quatro ciclistas (Ana, Bruno, Clara, Diego) chegam sem empates sob três pistas de ordem relativa.",
        "Classificação completa do 1º ao 4º lugar com justificativa passo a passo.",
        "Garantir unicidade estrita da solução por eliminação lógica.",
        "Ordem de chegada em uma prova de ciclismo",
        (
            "Quatro ciclistas — Ana, Bruno, Clara e Diego — concluíram uma prova sem empates. "
            "Sabe-se que:\n"
            "I. Diego cruzou a linha imediatamente antes de Bruno.\n"
            "II. Ana não terminou em 1º nem em 4º lugar.\n"
            "III. Clara superou tanto Ana quanto Diego na linha final.\n\n"
            "Deduza, justificando cada eliminação, a classificação exata do 1º ao 4º colocado."
        ),
        "Comece identificando quem pode ocupar o 1º lugar (usando II e III) e depois posicione o bloco consecutivo (Diego, Bruno) levando em conta que Ana não pode ficar em 4º.",
        (
            "1. **Quem ficou em 1º lugar?** Pela pista II, Ana não foi 1ª; pela pista I, Bruno chegou após Diego "
            "(não foi 1º); pela pista III, Diego chegou após Clara (não foi 1º). Logo, **Clara foi 1ª**.\n\n"
            "2. **Posição do bloco (Diego, Bruno):** Restam as posições 2ª, 3ª e 4ª para Ana, Diego e Bruno. "
            "Como Diego chegou imediatamente antes de Bruno (pista I), o par (Diego, Bruno) ocupa ou (2º, 3º) ou (3º, 4º).\n"
            "- Se ocupasse (2º, 3º), Ana ficaria em 4º lugar, contradizendo a pista II.\n"
            "- Portanto, **Diego foi 3º** e **Bruno foi 4º**, restando o **2º lugar para Ana**.\n\n"
            "Todas as três pistas ficam satisfeitas.\n\n"
            "**Resposta:** 1º Clara, 2º Ana, 3º Diego, 4º Bruno."
        ),
        "from itertools import permutations\nsols = []\nfor p in permutations(['Ana', 'Bruno', 'Clara', 'Diego']):\n    iA, iB, iC, iD = p.index('Ana'), p.index('Bruno'), p.index('Clara'), p.index('Diego')\n    if iD + 1 == iB and iA not in (0, 3) and iC < iA and iC < iD:\n        sols.append(p)\nassert len(sols) == 1\nRESULT = sols[0]",
        "('Clara', 'Ana', 'Diego', 'Bruno')",
    )

    # 11 — 2019 Geral Q02 — Nível 2 — logica — facil
    add_item(
        11,
        "obm:2019:Fase Única:Geral:Q02",
        "logica",
        "Nível 2",
        "facil",
        "invariante_paridade_lampadas_painel",
        "Análise de paridade em um painel de 25 lâmpadas com interruptores acionados dois a dois",
        "Identificar que a paridade do número de lâmpadas acesas é invariante sob alternâncias em pares.",
        "Cada operação altera o número de lâmpadas acesas em -2, 0 ou +2 (sempre par). Começando em 0 (par), nunca atinge 25 (ímpar); máximo alcançável é 24 (12 acionamentos).",
        "Painel com 25 lâmpadas inicialmente todas apagadas; cada comando alterna exatamente 2 lâmpadas distintas.",
        "Prova de impossibilidade de acender todas as 25 lâmpadas e determinação do máximo alcançável.",
        "Introduzir argumento de invariante de paridade de modo rigoroso e construtivo.",
        "Invariante de paridade em um painel de 25 lâmpadas",
        (
            "Um painel de controle possui $25$ lâmpadas inicialmente apagadas. Cada comando válido "
            "seleciona exatamente $2$ lâmpadas distintas e inverte o estado de ambas (acesa passa a "
            "apagada e vice-versa).\n\n"
            "a) Existe alguma sequência finita de comandos capaz de deixar todas as $25$ lâmpadas "
            "simultaneamente acesas? Justifique.\n"
            "b) Qual é o número máximo de lâmpadas acesas que esse painel pode exibir simultaneamente?"
        ),
        "Acompanhe a variação da quantidade $k$ de lâmpadas acesas nos três tipos possíveis de pares selecionados: (apagada, apagada), (acesa, acesa) e (acesa, apagada).",
        (
            "**a)** Seja $k$ o número de lâmpadas acesas. Inicialmente $k = 0$ (par). "
            "Ao alternar $2$ lâmpadas distintas, há três possibilidades:\n"
            "- duas apagadas acendem: $k$ aumenta em $2$;\n"
            "- duas acesas apagam: $k$ diminui em $2$;\n"
            "- uma acesa e uma apagada trocam de estado: $k$ permanece inalterado.\n\n"
            "Em todos os casos, a variação $\\Delta k \\in \\{-2, 0, +2\\}$ é sempre **par**, de modo que "
            "$k$ permanece eternamente par. Como $25$ é ímpar, é **impossível** acender todas as $25$ lâmpadas.\n\n"
            "**b)** Como $k$ é par e $k \\le 25$, temos $k \\le 24$. O valor $24$ é atingido "
            "agrupando $24$ lâmpadas em $12$ pares disjuntos e aplicando um comando em cada par.\n\n"
            "**Resposta:** a) Não existe; b) $24$ lâmpadas."
        ),
        "reachable = {k for k in range(26) if k % 2 == 0}\nRESULT = (25 in reachable, max(reachable))",
        "(False, 24)",
    )

    # 12 — 2019 Geral Q03 — Nível 3 — algebra — facil
    add_item(
        12,
        "obm:2019:Fase Única:Geral:Q03",
        "algebra",
        "Nível 3",
        "facil",
        "relacoes_girard_somas_potencias",
        "Cálculo de somas de quadrados e cubos das raízes de t² - 7t + 5 = 0 pelas relações de Girard",
        "Aplicar somas simétricas elementares r + s = 7 e rs = 5 sem extrair radicais.",
        "r² + s² = (r+s)² - 2rs = 49 - 10 = 39; r³ + s³ = (r+s)³ - 3rs(r+s) = 343 - 105 = 238.",
        "Equação quadrática t² - 7t + 5 = 0 com raízes reais r e s.",
        "Valores exatos de r² + s² e r³ + s³ via relações entre coeficientes e raízes.",
        "Evitar o cálculo explícito de raízes irracionais usando identidades simétricas.",
        "Somas de potências das raízes via Girard",
        (
            "Sejam $r$ e $s$ as duas raízes reais da equação quadrática $t^2 - 7t + 5 = 0$. "
            "Sem utilizar a fórmula de Bhaskara para isolar $r$ e $s$, calcule os valores exatos de:\n\n"
            "a) $r^2 + s^2$;\n"
            "b) $r^3 + s^3$."
        ),
        "Pelas relações de Girard, $r + s = 7$ e $rs = 5$. Reescreva $r^2 + s^2$ e $r^3 + s^3$ em função apenas da soma $r + s$ e do produto $rs$.",
        (
            "Pelas relações de Girard aplicadas a $t^2 - 7t + 5 = 0$, temos $r + s = 7$ e $rs = 5$.\n\n"
            "**a)** Usando $(r + s)^2 = r^2 + 2rs + s^2$:\n"
            "$$r^2 + s^2 = (r + s)^2 - 2rs = 7^2 - 2(5) = 49 - 10 = 39.$$\n\n"
            "**b)** Usando $(r + s)^3 = r^3 + s^3 + 3rs(r + s)$:\n"
            "$$r^3 + s^3 = (r + s)^3 - 3rs(r + s) = 7^3 - 3(5)(7) = 343 - 105 = 238.$$\n\n"
            "**Resposta:** a) $39$; b) $238$."
        ),
        "import sympy as sp\nt = sp.Symbol('t')\nr, s = sp.solve(t**2 - 7*t + 5, t)\nRESULT = (int(sp.simplify(r**2 + s**2)), int(sp.simplify(r**3 + s**3)))",
        "(39, 238)",
    )

    # 13 — 2019 Geral Q04 — Nível 1 — algebra — facil
    add_item(
        13,
        "obm:2019:Fase Única:Geral:Q04",
        "algebra",
        "Nível 1",
        "facil",
        "sistema_linear_estojos_laboratorio",
        "Modelagem por sistema linear de caixas de 6 e 10 frascos em um estoque de laboratório",
        "Montar e resolver sistema linear 2×2 com verificação da consistência.",
        "x + y = 14 e 6x + 10y = 108 => 6(14 - y) + 10y = 108 => 4y = 24 => y = 6 caixas grandes e x = 8 caixas pequenas.",
        "14 estojos fechados (com 6 ou 10 frascos cada) totalizando 108 frascos.",
        "Quantidade de estojos de cada capacidade.",
        "Exigir modelagem algébrica explícita e verificação.",
        "Distribuição de frascos em estojos de laboratório",
        (
            "Um almoxarifado de química recebeu $108$ frascos de reagente acondicionados em $14$ estojos "
            "completamente cheios, de dois modelos: estojos compactos, com capacidade para $6$ frascos, "
            "e estojos amplos, com capacidade para $10$ frascos.\n\n"
            "Monte um sistema de equações e calcule quantos estojos de cada modelo compõem o lote."
        ),
        "Indique por $x$ o número de estojos compactos e por $y$ o número de estojos amplos; escreva uma equação para o total de estojos e outra para o total de frascos.",
        (
            "Sejam $x$ o número de estojos compactos e $y$ o número de estojos amplos:\n"
            "$$\\begin{cases} x + y = 14 \\\\ 6x + 10y = 108 \\end{cases}$$\n"
            "Multiplicando a primeira equação por $6$, obtemos $6x + 6y = 84$. Subtraindo-a da segunda:\n"
            "$$4y = 108 - 84 = 24 \\implies y = 6.$$\n"
            "Substituindo em $x + y = 14$, resulta $x = 8$.\n"
            "Conferência: $8 + 6 = 14$ estojos e $8 \\cdot 6 + 6 \\cdot 10 = 48 + 60 = 108$ frascos.\n\n"
            "**Resposta:** $8$ estojos compactos e $6$ estojos amplos."
        ),
        "import sympy as sp\nx, y = sp.symbols('x y')\nsol = sp.solve([x + y - 14, 6*x + 10*y - 108], [x, y])\nRESULT = (int(sol[x]), int(sol[y]))",
        "(8, 6)",
    )

    # 14 — 2019 Geral Q05 — Nível 2 — algebra — facil
    add_item(
        14,
        "obm:2019:Fase Única:Geral:Q05",
        "algebra",
        "Nível 2",
        "facil",
        "progressao_geometrica_soma_finita",
        "Determinação da razão, primeiro termo e soma dos 6 primeiros termos de uma PG real",
        "Usar a_5 / a_2 = q³ para encontrar a razão e aplicar a fórmula da soma finita de PG.",
        "q³ = 96/12 = 8 => q = 2; a_1 = 12/2 = 6; S_6 = 6(2⁶ - 1)/(2 - 1) = 6·63 = 378.",
        "Progressão geométrica real com a_2 = 12 e a_5 = 96.",
        "Razão q, primeiro termo a_1 e soma S_6 dos seis primeiros termos.",
        "Combinar termo geral e soma finita de PG com verificação termo a termo.",
        "Termo geral e soma finita de sucessão geométrica",
        (
            "Numa sucessão geométrica real $(u_n)_{n \\ge 1}$, os termos de índices $2$ e $5$ valem "
            "$u_2 = 12$ e $u_5 = 96$.\n\n"
            "a) Obtenha a razão $q$ e o termo inicial $u_1$.\n"
            "b) Obtenha o somatório $S_6 = \\sum_{k=1}^{6} u_k$."
        ),
        "Divida $a_5 = a_1 q^4$ por $a_2 = a_1 q$ para isolar $q^3$, depois aplique $S_6 = a_1 \\dfrac{q^6 - 1}{q - 1}$.",
        (
            "**a)** Como $a_5 = a_2 \\cdot q^3$, temos:\n"
            "$$q^3 = \\frac{a_5}{a_2} = \\frac{96}{12} = 8 \\implies q = 2$$\n"
            "(única raiz real). Logo, $a_1 = \\dfrac{a_2}{q} = \\dfrac{12}{2} = 6$.\n\n"
            "**b)** Aplicando a fórmula da soma dos $6$ primeiros termos de uma PG:\n"
            "$$S_6 = a_1 \\frac{q^6 - 1}{q - 1} = 6 \\cdot \\frac{64 - 1}{2 - 1} = 6 \\cdot 63 = 378.$$\n\n"
            "**Resposta:** a) $q = 2$ e $a_1 = 6$; b) $S_6 = 378$."
        ),
        "a = [6 * (2**k) for k in range(6)]\nassert a[1] == 12 and a[4] == 96\nRESULT = (2, 6, sum(a))",
        "(2, 6, 378)",
    )

    # 15 — 2019 Geral Q06 — Nível 3 — probabilidade-estatistica — facil
    add_item(
        15,
        "obm:2019:Fase Única:Geral:Q06",
        "probabilidade-estatistica",
        "Nível 3",
        "facil",
        "probabilidade_total_bayes_urnas",
        "Probabilidade total e Teorema de Bayes para sorteio em duas caixas de esferas coloridas",
        "Aplicar probabilidade total para esfera azul e atualizar a probabilidade da caixa II via Bayes.",
        "P(azul) = (1/2)(4/10) + (1/2)(7/10) = 11/20; P(II | azul) = (7/20)/(11/20) = 7/11.",
        "Caixa I (4 azuis, 6 âmbar) e Caixa II (7 azuis, 3 âmbar), escolhidas equiprovavelmente.",
        "Probabilidade de sortear esfera azul e probabilidade condicional de ter vindo da Caixa II.",
        "Integrar probabilidade total e inversão bayesiana em frações irredutíveis.",
        "Probabilidade total e atualização de Bayes em duas caixas",
        (
            "Duas caixas opacas contêm esferas idênticas ao tato: a Caixa I guarda $4$ esferas azuis e "
            "$6$ esferas âmbar, enquanto a Caixa II guarda $7$ esferas azuis e $3$ esferas âmbar. "
            "Lança-se uma moeda honesta para escolher uma das caixas e, em seguida, retira-se ao acaso "
            "uma única esfera da caixa sorteada.\n\n"
            "a) Calcule a probabilidade de a esfera retirada ser azul.\n"
            "b) Sabendo-se que a esfera retirada foi azul, calcule a probabilidade de ela ter sido "
            "extraída da Caixa II."
        ),
        "Em (a), some $P(I)\\cdot P(\\text{azul}\\mid I) + P(II)\\cdot P(\\text{azul}\\mid II)$. Em (b), divida a parcela correspondente à Caixa II pela probabilidade total encontrada em (a).",
        (
            "**a)** Como cada caixa tem probabilidade $\\dfrac{1}{2}$ de ser escolhida, pela Lei da Probabilidade Total:\n"
            "$$P(\\text{azul}) = \\frac{1}{2} \\cdot \\frac{4}{10} + \\frac{1}{2} \\cdot \\frac{7}{10} = \\frac{4 + 7}{20} = \\frac{11}{20}.$$\n\n"
            "**b)** Pelo Teorema de Bayes:\n"
            "$$P(\\text{II} \\mid \\text{azul}) = \\frac{P(\\text{II}) \\cdot P(\\text{azul} \\mid \\text{II})}{P(\\text{azul})} = \\frac{\\frac{1}{2} \\cdot \\frac{7}{10}}{\\frac{11}{20}} = \\frac{7/20}{11/20} = \\frac{7}{11}.$$\n\n"
            "**Resposta:** a) $\\dfrac{11}{20}$; b) $\\dfrac{7}{11}$."
        ),
        "from fractions import Fraction\np_blue = Fraction(1,2)*Fraction(4,10) + Fraction(1,2)*Fraction(7,10)\np_ii_given_blue = (Fraction(1,2)*Fraction(7,10)) / p_blue\nRESULT = (p_blue, p_ii_given_blue)",
        "(Fraction(11, 20), Fraction(7, 11))",
    )

    # 16 — 2019 Geral Q08 — Nível 1 — geometria — facil
    add_item(
        16,
        "obm:2019:Fase Única:Geral:Q08",
        "geometria",
        "Nível 1",
        "facil",
        "angulos_diagonais_octogono_regular",
        "Cálculo do ângulo interno e do número total de diagonais de um octógono regular",
        "Aplicar S_i = 180°(n - 2) e D = n(n - 3)/2 para n = 8 com justificativa combinatória.",
        "n = 8 => ângulo externo 360°/8 = 45° => ângulo interno 135°; diagonais = 8·5/2 = 20.",
        "Polígono convexo regular de 8 lados (octógono regular).",
        "Medida de cada ângulo interno e quantidade total de diagonais.",
        "Exigir justificativa geométrica/combinatória das duas fórmulas.",
        "Ângulos internos e diagonais de um octógono regular",
        (
            "Considere um octógono convexo regular (polígono de $8$ arestas congruentes e $8$ vértices simétricos).\n\n"
            "a) Empregando a soma dos ângulos externos, justifique qual é a abertura interna de cada vértice desse octógono.\n"
            "b) Calcule quantas diagonais internas distintas ligam pares de vértices não adjacentes."
        ),
        "Em (a), cada ângulo externo de um polígono regular de $n$ lados mede $\\dfrac{360^\\circ}{n}$ e é suplementar ao ângulo interno. Em (b), de cada um dos $8$ vértices partem $8 - 3 = 5$ diagonais, mas cada diagonal é contada duas vezes.",
        (
            "**a)** Em qualquer polígono convexo, a soma dos ângulos externos vale $360^\\circ$. "
            "Sendo regular com $8$ vértices, cada ângulo externo mede $\\dfrac{360^\\circ}{8} = 45^\\circ$, "
            "e portanto cada ângulo interno mede:\n"
            "$$180^\\circ - 45^\\circ = 135^\\circ.$$\n\n"
            "**b)** De cada um dos $8$ vértices podemos traçar diagonais para todos os outros vértices, "
            "exceto ele mesmo e seus $2$ vizinhos, ou seja, $8 - 3 = 5$ diagonais. Como cada segmento "
            "conecta dois vértices e é contado duas vezes:\n"
            "$$D = \\frac{8 \\times 5}{2} = 20.$$\n\n"
            "**Resposta:** a) $135^\\circ$; b) $20$ diagonais."
        ),
        "n = 8\nRESULT = (180 - 360 // n, n * (n - 3) // 2)",
        "(135, 20)",
    )

    # 17 — 2019 Geral Q09 — Nível 2 — algebra — medio
    add_item(
        17,
        "obm:2019:Fase Única:Geral:Q09",
        "algebra",
        "Nível 2",
        "medio",
        "otimizacao_quadratica_cercado_dividido",
        "Maximização da área de um viveiro retangular dividido em três faixas paralelas com 240 m de tela",
        "Expressar a área como função quadrática de uma variável e localizar seu vértice.",
        "2x + 4y = 240 => x = 120 - 2y; A(y) = (120 - 2y)y = -2(y - 30)² + 1800 => máximo 1800 m² em y = 30 m, x = 60 m.",
        "240 metros de tela para cercar perímetro externo e 2 divisórias internas paralelas a um dos lados.",
        "Dimensões x e y que maximizam a área total e valor dessa área máxima.",
        "Exigir completamento de quadrados ou vértice da parábola sem cálculo diferencial.",
        "Área máxima de um viveiro dividido em três faixas",
        (
            "Com exatamente $240\\,\\text{m}$ de tela metálica, deseja-se cercar um terreno retangular "
            "plano e acrescentar duas divisórias internas paralelas a um dos lados, repartindo o espaço "
            "em três faixas retangulares idênticas.\n\n"
            "a) Chamando de $y$ o comprimento de cada uma das $4$ extensões paralelas (os dois lados "
            "opostos e as duas divisórias) e de $x$ o comprimento total do lado perpendicular, expresse "
            "a área total $A(y)$ em função apenas de $y$.\n"
            "b) Encontre as dimensões $x$ e $y$ que maximizam a área e o valor máximo obtido."
        ),
        "A tela total satisfaz $2x + 4y = 240$; isole $x$ em função de $y$, substitua em $A = xy$ e complete o quadrado.",
        (
            "**a)** O consumo total de tela é $2x + 4y = 240 \\implies x = 120 - 2y$ (com $0 < y < 60$). "
            "Logo, a área total vale:\n"
            "$$A(y) = x \\cdot y = (120 - 2y)y = -2y^2 + 120y.$$\n\n"
            "**b)** Completando o quadrado:\n"
            "$$A(y) = -2(y^2 - 60y) = -2\\bigl((y - 30)^2 - 900\\bigr) = 1800 - 2(y - 30)^2.$$\n"
            "Como $-2(y - 30)^2 \\le 0$, o máximo ocorre exclusivamente em $y = 30\\,\\text{m}$, "
            "fornecendo $x = 120 - 2(30) = 60\\,\\text{m}$ e área máxima $A_{\\max} = 1800\\,\\text{m}^2$.\n\n"
            "**Resposta:** a) $A(y) = -2y^2 + 120y$; b) $x = 60\\,\\text{m}$, $y = 30\\,\\text{m}$ e área máxima $1800\\,\\text{m}^2$."
        ),
        "import sympy as sp\ny = sp.Symbol('y')\nA = (120 - 2*y)*y\ny_opt = sp.solve(sp.diff(A, y), y)[0]\nRESULT = (int(120 - 2*y_opt), int(y_opt), int(A.subs(y, y_opt)))",
        "(60, 30, 1800)",
    )

    # 18 — 2019 Geral Q10 — Nível 3 — logica — medio
    add_item(
        18,
        "obm:2019:Fase Única:Geral:Q10",
        "logica",
        "Nível 3",
        "medio",
        "principio_casas_pombos_restos_mod12",
        "Aplicação do Princípio das Casas dos Pombos sobre classes residuais módulo 12",
        "Associar 13 inteiros às 12 classes de resto módulo 12 e exibir contraexemplo com 12 elementos.",
        "Há 12 restos possíveis módulo 12; entre 13 inteiros, ao menos dois compartilham resto => diferença divisível por 12. Com 12 inteiros, {0,1,...,11} não possui par com diferença múltipla de 12.",
        "Conjunto arbitrário de 13 números inteiros distintos.",
        "Prova de existência de um par cuja diferença é múltipla de 12 e contraexemplo explícito para 12 inteiros.",
        "Exigir prova de suficiência e contraexemplo de minimalidade.",
        "Diferença múltipla de 12 pelo Princípio das Casas dos Pombos",
        (
            "a) Demonstre que, em qualquer coleção de $13$ inteiros distintos, existem sempre dois "
            "elementos cuja diferença é múltipla de $12$.\n"
            "b) Exiba um conjunto explícito de $12$ inteiros distintos no qual nenhuma diferença entre "
            "dois elementos seja divisível por $12$, mostrando que $13$ é a menor quantidade com essa garantia."
        ),
        "Classifique cada inteiro pelo seu resto na divisão euclidiana por $12$: há exatamente $12$ restos possíveis ($0, 1, \\dots, 11$).",
        (
            "**a)** Na divisão euclidiana por $12$, todo inteiro deixa um resto pertencente ao conjunto "
            "$\\{0, 1, 2, \\dots, 11\\}$, que contém exatamente $12$ valores possíveis (*casas*). "
            "Ao distribuir $13$ inteiros (*pombos*) nessas $12$ classes de resto, o Princípio das Casas dos "
            "Pombos garante que ao menos dois elementos distintos $a$ e $b$ pertencem à mesma classe, isto é:\n"
            "$$a \\equiv b \\pmod{12} \\implies 12 \\mid (a - b).$$\n\n"
            "**b)** Considere o conjunto $S = \\{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11\\}$, que possui $12$ "
            "inteiros distintos. Para quaisquer $u, v \\in S$ com $u > v$, temos $1 \\le u - v \\le 11$, "
            "logo nenhuma diferença é divisível por $12$.\n\n"
            "**Resposta:** a) Demonstrado; b) Por exemplo, $\\{0, 1, 2, \\dots, 11\\}$."
        ),
        "S = list(range(12))\nno_mult12 = all((b - a) % 12 != 0 for i, a in enumerate(S) for b in S[i+1:])\nRESULT = (13, no_mult12)",
        "(13, True)",
    )

    # 19 — 2019 Geral Q11 — Nível 1 — geometria — medio (SVG)
    add_item(
        19,
        "obm:2019:Fase Única:Geral:Q11",
        "geometria",
        "Nível 1",
        "medio",
        "estrela_hexagonal_perimetro_area",
        "Perímetro e área de uma estrela de seis pontas formada sobre um hexágono regular de lado 6 cm",
        "Decompor o hexágono central em 6 triângulos equiláteros e somar com as 6 pontas externas.",
        "Perímetro = 12·6 = 72 cm; área total = 12 triângulos equiláteros de lado 6 => 12·(36√3/4) = 108√3 cm².",
        "Hexágono regular de lado 6 cm com 6 triângulos equiláteros externos sobre seus lados.",
        "Perímetro externo da estrela e sua área total exata em função de √3.",
        "Evidenciar a congruência entre os 6 triângulos internos e as 6 pontas externas.",
        "Perímetro e área de uma estrela hexagonal regular",
        (
            "A partir de cada aresta de um hexágono equilátero e equiângulo cuja aresta mede $6\\,\\text{cm}$, "
            "ergue-se exteriormente um triângulo equilátero, compondo a estrela de seis pontas exibida na figura.\n\n"
            "a) Calcule o perímetro do contorno externo dessa estrela.\n"
            "b) Particionando o núcleo hexagonal em triângulos equiláteros congruentes, obtenha a área "
            "exata da figura estrelada."
        ),
        "O contorno externo da estrela é formado por $2$ lados de cada um dos $6$ triângulos externos; já a estrela inteira pode ser particionada em $12$ triângulos equiláteros idênticos de lado $6\\,\\text{cm}$.",
        (
            "**a)** Cada uma das $6$ pontas contribui com $2$ segmentos externos de comprimento $6\\,\\text{cm}$ "
            "(os lados do hexágono ficam no interior). Portanto, o perímetro da estrela vale:\n"
            "$$P = 6 \\times 2 \\times 6 = 72\\,\\text{cm}.$$\n\n"
            "**b)** Ligando o centro $O$ aos $6$ vértices do hexágono regular, este se divide em $6$ triângulos "
            "equiláteros de lado $6\\,\\text{cm}$. Somando-se os $6$ triângulos equiláteros externos, a estrela "
            "completa é composta por $12$ triângulos equiláteros congruentes, cada um de área "
            "$\\dfrac{6^2\\sqrt{3}}{4} = 9\\sqrt{3}\\,\\text{cm}^2$. Logo:\n"
            "$$\\text{Área} = 12 \\times 9\\sqrt{3} = 108\\sqrt{3}\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $72\\,\\text{cm}$; b) $108\\sqrt{3}\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nperim = 12 * 6\narea = 12 * (6**2 * sp.sqrt(3) / 4)\nRESULT = (perim, str(area))",
        "(72, '108*sqrt(3)')",
        figure=QuestionFigure(
            url=fig_19,
            alt="Estrela de seis pontas composta por um hexágono regular de lado 6 cm e seis triângulos equiláteros externos",
            caption="Hexágono regular de lado 6 cm expandido em estrela hexagonal regular.",
        ),
        figure_archetype="hexagrama_regular_decomposicao",
    )

    # 20 — 2019 Geral Q12 — Nível 2 — teoria-dos-numeros — medio
    add_item(
        20,
        "obm:2019:Fase Única:Geral:Q12",
        "teoria-dos-numeros",
        "Nível 2",
        "medio",
        "divisores_positivos_540",
        "Fatoração prima, contagem e soma dos divisores positivos de 540",
        "Aplicar as fórmulas multiplicativas d(N) e σ(N) a partir de 540 = 2²·3³·5.",
        "d(540) = (2+1)(3+1)(1+1) = 24; σ(540) = (1+2+4)(1+3+9+27)(1+5) = 7·40·6 = 1680.",
        "Inteiro composto N = 540.",
        "Decomposição em fatores primos, contagem de divisores positivos e soma multiplicativa deles.",
        "Evitar listagem manual explorando a estrutura multiplicativa das funções aritméticas.",
        "Contagem e soma dos divisores positivos de 540",
        (
            "Considere o inteiro composto $N = 540$.\n\n"
            "a) Escreva a fatoração canônica de $540$ em primos e deduza quantos divisores positivos ele admite.\n"
            "b) Usando a fórmula multiplicativa da soma de divisores, avalie $\\sigma(540)$ sem enumerar "
            "todos os divisores um a um."
        ),
        "Se $N = p_1^{a_1} p_2^{a_2} p_3^{a_3}$, então a quantidade de divisores é $(a_1+1)(a_2+1)(a_3+1)$ e o somatório dos divisores é o produto das somas das potências de cada primo.",
        (
            "**a)** Fatorando $540 = 54 \\times 10 = (2 \\cdot 3^3)(2 \\cdot 5) = 2^2 \\cdot 3^3 \\cdot 5^1$. "
            "Todo divisor positivo tem a forma $2^a \\cdot 3^b \\cdot 5^c$ com $a \\in \\{0,1,2\\}$, "
            "$b \\in \\{0,1,2,3\\}$ e $c \\in \\{0,1\\}$. Logo, o total de divisores positivos é:\n"
            "$$d(540) = (2 + 1)(3 + 1)(1 + 1) = 3 \\times 4 \\times 2 = 24.$$\n\n"
            "**b)** Expandindo o produto das somas das potências de cada fator primo, obtemos exatamente "
            "o somatório dos $24$ divisores positivos:\n"
            "$$\\sigma(540) = (1 + 2 + 4)(1 + 3 + 9 + 27)(1 + 5) = 7 \\times 40 \\times 6 = 1680.$$\n\n"
            "**Resposta:** a) $2^2 \\cdot 3^3 \\cdot 5$ e $24$ divisores; b) $1680$."
        ),
        "divs = [d for d in range(1, 541) if 540 % d == 0]\nRESULT = (len(divs), sum(divs))",
        "(24, 1680)",
    )

    # 21 — 2019 Geral Q13 — Nível 3 — probabilidade-estatistica — medio
    add_item(
        21,
        "obm:2019:Fase Única:Geral:Q13",
        "probabilidade-estatistica",
        "Nível 3",
        "medio",
        "esperanca_soma_dados_octaedricos",
        "Valor esperado e probabilidade de múltiplo de 4 na soma de dois dados octaédricos honestos",
        "Usar linearidade da esperança e contagem uniforme módulo 4 no espaço amostral 8×8.",
        "E[X] = (1+...+8)/8 = 4,5 => E[X+Y] = 9; para cada x ∈ {1..8}, exatamente 2 valores de y ∈ {1..8} tornam x+y múltiplo de 4 => 16/64 = 1/4.",
        "Lançamento independente de dois dados octaédricos honestos numerados de 1 a 8.",
        "Esperança matemática da soma das faces e probabilidade de a soma ser múltipla de 4.",
        "Explorar linearidade da esperança e argumento de simetria modular sem listar os 64 pares.",
        "Soma de dois dados octaédricos: esperança e divisibilidade",
        (
            "Dois octaedros regulares balanceados ostentam em suas oito faces os dígitos $1, 2, \\dots, 8$, "
            "sem repetições. Ao lançá-los simultaneamente e de modo independente, registra-se a soma $S = X + Y$ "
            "das faces superiores.\n\n"
            "a) Calcule o valor esperado $E[S]$.\n"
            "b) Determine a probabilidade de que $S$ seja divisível por $4$."
        ),
        "Em (a), use a linearidade $E[X + Y] = E[X] + E[Y]$. Em (b), fixe qualquer resultado $X$ do primeiro dado e conte quantos dos $8$ resultados igualmente prováveis de $Y$ completam um múltiplo de $4$.",
        (
            "**a)** Para um único dado octaédrico honesto:\n"
            "$$E[X] = \\frac{1 + 2 + 3 + 4 + 5 + 6 + 7 + 8}{8} = \\frac{36}{8} = 4{,}5.$$\n"
            "Pela linearidade da esperança, $E[S] = E[X] + E[Y] = 4{,}5 + 4{,}5 = 9$.\n\n"
            "**b)** Fixado qualquer valor $x \\in \\{1, 2, \\dots, 8\\}$ do primeiro dado, o conjunto "
            "$\\{1, 2, \\dots, 8\\}$ do segundo dado contém exatamente $2$ representantes de cada resto "
            "módulo $4$. Assim, existem sempre $2$ escolhas de $y$ tais que $x + y \\equiv 0 \\pmod 4$. "
            "No espaço equiprovável de $8 \\times 8 = 64$ resultados, há $8 \\times 2 = 16$ pares favoráveis:\n"
            "$$P(4 \\mid S) = \\frac{16}{64} = \\frac{1}{4}.$$\n\n"
            "**Resposta:** a) $E[S] = 9$; b) $\\dfrac{1}{4}$."
        ),
        "from fractions import Fraction\npairs = [(x, y) for x in range(1, 9) for y in range(1, 9)]\nexp_s = Fraction(sum(x + y for x, y in pairs), len(pairs))\np_div4 = Fraction(sum(1 for x, y in pairs if (x + y) % 4 == 0), len(pairs))\nRESULT = (int(exp_s), p_div4)",
        "(9, Fraction(1, 4))",
    )

    # 22 — 2019 Geral Q14 — Nível 1 — algebra — medio
    add_item(
        22,
        "obm:2019:Fase Única:Geral:Q14",
        "algebra",
        "Nível 1",
        "medio",
        "velocidade_media_harmonica_percurso",
        "Velocidade escalar média em um trajeto de ida e volta com velocidades constantes distintas",
        "Expressar o tempo total em função da distância D e cancelar D na razão 2D / t_total.",
        "t_ida = D/40, t_volta = D/60 => t_total = D/24 => v_media = 2D/(D/24) = 48 km/h (média harmônica, menor que a aritmética 50).",
        "Percurso de ida a 40 km/h e retorno pelo mesmo caminho a 60 km/h.",
        "Demonstração de que a velocidade média independe da extensão D do percurso e seu valor exato em km/h.",
        "Contrastar a média harmônica com o equívoco comum da média aritmética.",
        "Velocidade escalar média em trajeto de regresso",
        (
            "Um trem percorre um trecho ferroviário de extensão $D$ (em quilômetros) com velocidade "
            "constante de $40\\,\\text{km/h}$ no sentido de saída e regressa imediatamente pelo mesmo trilho "
            "a $60\\,\\text{km/h}$.\n\n"
            "a) Mostre que a velocidade escalar média no percurso completo (saída somada ao regresso) "
            "independe do valor de $D$ e calcule-a.\n"
            "b) Explique brevemente por que o resultado é inferior à média aritmética $50\\,\\text{km/h}$."
        ),
        "Calcule o tempo da ida ($t_1 = D/40$) e o tempo da volta ($t_2 = D/60$), depois divida a distância total $2D$ pela soma $t_1 + t_2$.",
        (
            "**a)** Os tempos gastos em cada trecho são $t_1 = \\dfrac{D}{40}$ e $t_2 = \\dfrac{D}{60}$. "
            "O tempo total da viagem vale:\n"
            "$$t_{\\text{total}} = \\frac{D}{40} + \\frac{D}{60} = \\frac{3D + 2D}{120} = \\frac{5D}{120} = \\frac{D}{24}.$$\n"
            "Dividindo a distância total $2D$ pelo tempo total:\n"
            "$$v_m = \\frac{2D}{D / 24} = 48\\,\\text{km/h},$$\n"
            "independentemente de $D > 0$.\n\n"
            "**b)** Como a distância é a mesma nos dois sentidos, o trem passa **mais tempo** viajando à "
            "velocidade menor ($40\\,\\text{km/h}$) do que à velocidade maior ($60\\,\\text{km/h}$), "
            "puxando a média ponderada pelo tempo para abaixo de $50\\,\\text{km/h}$.\n\n"
            "**Resposta:** a) $48\\,\\text{km/h}$; b) Maior tempo gasto no trecho mais lento."
        ),
        "import sympy as sp\nD = sp.Symbol('D', positive=True)\nvm = sp.simplify(2*D / (D/40 + D/60))\nRESULT = int(vm)",
        "48",
    )

    # 23 — 2019 Geral Q15 — Nível 2 — algebra — medio
    add_item(
        23,
        "obm:2019:Fase Única:Geral:Q15",
        "algebra",
        "Nível 2",
        "medio",
        "equacao_irracional_raiz_estranha",
        "Resolução completa da equação irracional √(2x + 7) = x - 4 com descarte da raiz estranha",
        "Impor condição de não negatividade x >= 4, elevar ao quadrado e validar cada raiz candidata.",
        "x - 4 >= 0 => x >= 4; 2x + 7 = x² - 8x + 16 => x² - 10x + 9 = 0 => x ∈ {1, 9}; apenas x = 9 satisfaz.",
        "Equação irracional √(2x + 7) = x - 4 no conjunto dos números reais.",
        "Conjunto solução real com justificativa explícita do descarte da raiz estranha.",
        "Avaliar cuidado lógico na implicação não equivalente ao elevar ambos os membros ao quadrado.",
        "Equação irracional e análise de raiz estranha",
        (
            "Resolva no conjunto $\\mathbb{R}$ a equação irracional:\n"
            "$$\\sqrt{2x + 7} = x - 4.$$\n"
            "Indique explicitamente as condições de existência e explique por que uma das raízes "
            "obtidas ao elevar os dois membros ao quadrado deve ser descartada."
        ),
        "Como a raiz quadrada principal é sempre não negativa, o membro direito exige $x - 4 \\ge 0$ (isto é, $x \\ge 4$).",
        (
            "Para que a igualdade faça sentido em $\\mathbb{R}$, devemos impor $2x + 7 \\ge 0$ e, "
            "principalmente, $x - 4 \\ge 0 \\implies x \\ge 4$ (pois $\\sqrt{2x + 7} \\ge 0$).\n\n"
            "Elevando ambos os membros ao quadrado:\n"
            "$$2x + 7 = (x - 4)^2 = x^2 - 8x + 16 \\implies x^2 - 10x + 9 = 0 \\implies (x - 1)(x - 9) = 0.$$\n"
            "Testando as duas raízes candidatas:\n"
            "- $x = 1$: gera $\\sqrt{9} = 3 \\ne 1 - 4 = -3$ (raiz estranha, viola $x \\ge 4$).\n"
            "- $x = 9$: gera $\\sqrt{25} = 5 = 9 - 4$ (válida).\n\n"
            "**Resposta:** $S = \\{9\\}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nsol = sp.solve(sp.sqrt(2*x + 7) - (x - 4), x)\nRESULT = [int(v) for v in sol]",
        "[9]",
    )

    # 24 — 2019 Geral Q16 — Nível 3 — algebra — medio
    add_item(
        24,
        "obm:2019:Fase Única:Geral:Q16",
        "algebra",
        "Nível 3",
        "medio",
        "equacao_logaritmica_dominio",
        "Resolução da equação logarítmica log₂(x - 1) + log₂(x + 5) = 4 com restrição de domínio",
        "Combinar logaritmos da mesma base, resolver a quadrática e filtrar pelo domínio x > 1.",
        "Domínio x > 1; log₂((x-1)(x+5)) = 4 => (x-1)(x+5) = 16 => x² + 4x - 21 = 0 => x = 3 (descarta x = -7).",
        "Equação logarítmica log₂(x - 1) + log₂(x + 5) = 4 em R.",
        "Domínio de validade da equação e sua única raiz real.",
        "Exigir validação rigorosa dos logaritmandos positivos.",
        "Equação logarítmica e restrição de domínio",
        (
            "Considere a equação real:\n"
            "$$\\log_2(x - 1) + \\log_2(x + 5) = 4.$$\n\n"
            "a) Estabeleça a condição de domínio para que ambos os logaritmos estejam definidos em $\\mathbb{R}$.\n"
            "b) Encontre o conjunto solução da equação."
        ),
        "Exija $x - 1 > 0$ e $x + 5 > 0$; depois use $\\log_2 A + \\log_2 B = \\log_2(AB)$ e converta para forma exponencial $AB = 2^4$.",
        (
            "**a)** Para que ambos os logaritmos existam em $\\mathbb{R}$, exigimos simultaneamente "
            "$x - 1 > 0$ e $x + 5 > 0$, o que equivale a $x > 1$.\n\n"
            "**b)** Aplicando a propriedade da soma de logaritmos de mesma base:\n"
            "$$\\log_2\\bigl((x - 1)(x + 5)\\bigr) = 4 \\implies (x - 1)(x + 5) = 2^4 = 16.$$\n"
            "Expandindo:\n"
            "$$x^2 + 4x - 5 = 16 \\implies x^2 + 4x - 21 = 0 \\implies (x + 7)(x - 3) = 0.$$\n"
            "Como $x = -7$ viola o domínio $x > 1$, apenas $x = 3$ satisfaz a equação "
            "($\\log_2 2 + \\log_2 8 = 1 + 3 = 4$).\n\n"
            "**Resposta:** a) $x > 1$; b) $S = \\{3\\}$."
        ),
        "import sympy as sp\nx = sp.Symbol('x', real=True)\nsol = [int(v) for v in sp.solve((x - 1)*(x + 5) - 16, x) if v > 1]\nRESULT = sol",
        "[3]",
    )

    # 25 — 2019 Geral Q17 — Nível 1 — teoria-dos-numeros — medio
    add_item(
        25,
        "obm:2019:Fase Única:Geral:Q17",
        "teoria-dos-numeros",
        "Nível 1",
        "medio",
        "mmc_sinais_farois_costeiros",
        "Sincronização periódica de três faróis costeiros com ciclos de 18 s, 24 s e 30 s via MMC",
        "Calcular mmc(18, 24, 30) pela fatoração prima e contar coincidências em uma janela de 60 minutos.",
        "mmc(18, 24, 30) = 2³·3²·5 = 360 s = 6 min => próxima coincidência às 20h06; entre 20h00 e 21h00 inclusive são 60/6 + 1 = 11 coincidências.",
        "Três faróis com períodos 18 s, 24 s e 30 s que emitem clarão simultâneo às 20:00:00.",
        "Horário da próxima coincidência e total de clarões simultâneos no intervalo fechado [20:00, 21:00].",
        "Incluir contagem inclusiva de extremos para evitar erro de +1/-1.",
        "Sincronização de três faróis por mínimo múltiplo comum",
        (
            "Três faróis instalados ao longo de uma baía emitem sinais luminosos periódicos a cada "
            "$18$ segundos, $24$ segundos e $30$ segundos, respectivamente. Às $20\\text{h}00\\text{min}$ "
            "exatas, os três piscaram simultaneamente.\n\n"
            "a) Em que horário ocorrerá o próximo clarão simultâneo dos três faróis?\n"
            "b) Quantas vezes os três faróis piscarão juntos no intervalo fechado das $20\\text{h}00\\text{min}$ "
            "às $21\\text{h}00\\text{min}$ (incluindo os dois extremos)?"
        ),
        "O intervalo entre coincidências consecutivas é $\\operatorname{mmc}(18, 24, 30)$ em segundos; converta para minutos e lembre-se de somar $1$ na contagem inclusiva dos extremos.",
        (
            "**a)** Fatorando os três períodos:\n"
            "$$18 = 2 \\cdot 3^2, \\qquad 24 = 2^3 \\cdot 3, \\qquad 30 = 2 \\cdot 3 \\cdot 5.$$\n"
            "Tomando os maiores expoentes de cada primo:\n"
            "$$\\operatorname{mmc}(18, 24, 30) = 2^3 \\cdot 3^2 \\cdot 5 = 8 \\cdot 9 \\cdot 5 = 360\\,\\text{segundos} = 6\\,\\text{minutos}.$$\n"
            "Logo, o próximo clarão simultâneo ocorre às $20\\text{h}06\\text{min}$.\n\n"
            "**b)** Em $1\\,\\text{hora} = 60\\,\\text{minutos}$, cabem $\\dfrac{60}{6} = 10$ intervalos de $6$ minutos. "
            "Incluindo tanto o clarão inicial das $20\\text{h}00$ quanto o final das $21\\text{h}00$, há "
            "$10 + 1 = 11$ coincidências.\n\n"
            "**Resposta:** a) $20\\text{h}06\\text{min}$; b) $11$ vezes."
        ),
        "import math\nperiod_s = math.lcm(18, 24, 30)\nperiod_min = period_s // 60\nRESULT = (period_min, 60 // period_min + 1)",
        "(6, 11)",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões dissertativas geradas.")


if __name__ == "__main__":
    main()
