"""Gera o lote obm_b15 (6 objetivas + 19 dissertativas da OBM + 2 SVGs formais)."""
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
    QuestionOption,
    StagedCandidate,
)
from stage5_figures.svg_kit import EditorialSvg, THEMES

BATCH_ID = "obm_b15"
WORK_DIR = ROOT / ".pipeline-work"
CARDS_PATH = WORK_DIR / "02_abstract_cards" / f"{BATCH_ID}_cards.json"
STAGING_DIR = WORK_DIR / "03_staging_candidates" / BATCH_ID
FIGURES_DIR = STAGING_DIR / "figures"
STAGING_JSON = STAGING_DIR / f"{BATCH_ID}.json"

T = THEMES["editorial_formal"]


def build_svg_trapezio_retangulo() -> str:
    """Diagrama formal: trapézio retângulo EFGH com EF = 14 cm, HG = 8 cm, EH = 8 cm e altura auxiliar GJ."""
    svg = EditorialSvg(
        380,
        260,
        aria_label="Trapézio retângulo EFGH com base inferior EF = 14 cm, base superior HG = 8 cm, altura perpendicular EH = 8 cm e altura auxiliar tracejada GJ",
        bg=T["bg"],
    )
    # Escala: 1 cm = 18 px; E em (62, 196)
    s = 18.0
    pE = (62.0, 196.0)
    pF = (62.0 + 14 * s, 196.0)        # (314, 196)
    pH = (62.0, 196.0 - 8 * s)         # (62, 52)
    pG = (62.0 + 8 * s, 196.0 - 8 * s) # (206, 52)
    pJ = (206.0, 196.0)

    svg.polygon(
        [pE, pF, pG, pH],
        fill=T["primary_soft"],
        fill_opacity=0.65,
        stroke=T["ink"],
        stroke_width=2.2,
    )
    # Altura auxiliar GJ tracejada
    svg.line(pG[0], pG[1], pJ[0], pJ[1], stroke=T["primary"], stroke_width=1.6, dash="5,4")

    # Símbolos de ângulo reto em E e J
    ra = 12.0
    svg.line(pE[0] + ra, pE[1], pE[0] + ra, pE[1] - ra, stroke=T["ink"], stroke_width=1.4)
    svg.line(pE[0], pE[1] - ra, pE[0] + ra, pE[1] - ra, stroke=T["ink"], stroke_width=1.4)
    svg.line(pJ[0] + ra, pJ[1], pJ[0] + ra, pJ[1] - ra, stroke=T["primary"], stroke_width=1.4)
    svg.line(pJ[0], pJ[1] - ra, pJ[0] + ra, pJ[1] - ra, stroke=T["primary"], stroke_width=1.4)

    for p in [pE, pF, pG, pH, pJ]:
        svg.circle(p[0], p[1], 3.5, fill=T["ink"], stroke="none")

    # Rótulos dos vértices
    svg.text(pE[0] - 12, pE[1] + 6, "E", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pF[0] + 12, pF[1] + 6, "F", size=14, weight=700, fill=T["ink"])
    svg.text(pG[0] + 10, pG[1] - 8, "G", size=14, weight=700, fill=T["ink"])
    svg.text(pH[0] - 12, pH[1] + 4, "H", size=14, weight=700, fill=T["ink"], anchor="end")
    svg.text(pJ[0], pJ[1] + 18, "J", size=13, weight=700, fill=T["primary"], anchor="middle")

    # Cotas
    svg.text((pH[0] + pG[0]) / 2, pH[1] - 12, "8 cm", size=12, weight=700, fill=T["ink"], anchor="middle")
    svg.text(pE[0] - 14, (pE[1] + pH[1]) / 2 + 4, "8 cm", size=12, weight=700, fill=T["ink"], anchor="end")
    svg.text((pE[0] + pF[0]) / 2, pE[1] + 36, "EF = 14 cm", size=13, weight=700, fill=T["ink"], anchor="middle")
    svg.text((pG[0] + pF[0]) / 2 + 16, (pG[1] + pF[1]) / 2 - 4, "FG = ?", size=13, weight=700, fill=T["primary"])

    fname = "obm-b15-06-trapezio-retangulo-lateral.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def build_svg_hexagono_inscrito() -> str:
    """Diagrama formal: hexágono regular ABCDEF de lado 6 cm inscrito em circunferência de centro O com apótema OM."""
    svg = EditorialSvg(
        340,
        320,
        aria_label="Hexágono regular ABCDEF de lado 6 cm inscrito em uma circunferência de centro O e raio 6 cm, destacando o triângulo equilátero OAB e o apótema OM",
        bg=T["bg"],
    )
    cx, cy, R = 170.0, 160.0, 108.0
    # Vértices começando em -30° (para que base inferior DE fique horizontal e topo AB fique horizontal)
    # Ângulos: A=240° (topo esq), B=300° (topo dir), C=0° (dir), D=60° (inf dir), E=120° (inf esq), F=180° (esq)
    angles_deg = [240, 300, 0, 60, 120, 180]
    labels = ["A", "B", "C", "D", "E", "F"]
    pts = [
        (cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)))
        for a in angles_deg
    ]
    pA, pB = pts[0], pts[1]
    pM = ((pA[0] + pB[0]) / 2, (pA[1] + pB[1]) / 2)

    svg.circle(cx, cy, R, fill="none", stroke=T["muted"], stroke_width=1.6, dash="5,4")
    svg.polygon(pts, fill=T["primary_soft"], fill_opacity=0.45, stroke=T["ink"], stroke_width=2.2)

    # Destacar triângulo OAB
    svg.polygon([(cx, cy), pA, pB], fill=T["accent_soft"], fill_opacity=0.85, stroke=T["primary"], stroke_width=2.0)
    # Apótema OM
    svg.line(cx, cy, pM[0], pM[1], stroke=T["accent"], stroke_width=2.0, dash="4,3")

    # Símbolo de ângulo reto em M
    ra = 9.0
    svg.line(pM[0] + ra, pM[1], pM[0] + ra, pM[1] + ra, stroke=T["accent"], stroke_width=1.3)
    svg.line(pM[0], pM[1] + ra, pM[0] + ra, pM[1] + ra, stroke=T["accent"], stroke_width=1.3)

    for x, y in pts + [(cx, cy), pM]:
        svg.circle(x, y, 3.4, fill=T["ink"], stroke="none")

    # Rótulos dos vértices radialmente para fora
    for (x, y), a, lbl in zip(pts, angles_deg, labels):
        lx = cx + (R + 18) * math.cos(math.radians(a))
        ly = cy + (R + 18) * math.sin(math.radians(a)) + 5
        svg.text(lx, ly, lbl, size=14, weight=700, fill=T["ink"], anchor="middle")

    svg.text(cx, cy + 18, "O", size=14, weight=700, fill=T["primary"], anchor="middle")
    svg.text(pM[0], pM[1] - 10, "M", size=13, weight=700, fill=T["accent"], anchor="middle")
    svg.text(pM[0] + 18, (cy + pM[1]) / 2 + 4, "a", size=13, weight=700, fill=T["accent"])
    svg.text(cx, pts[3][1] + 26, "lado = 6 cm", size=12, weight=700, fill=T["ink"], anchor="middle")

    fname = "obm-b15-09-hexagono-regular-apotema.svg"
    (FIGURES_DIR / fname).write_text(svg.render(), encoding="utf-8")
    return f"/figures/{fname}"


def main() -> None:
    CARDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig_06 = build_svg_trapezio_retangulo()
    fig_09 = build_svg_hexagono_inscrito()

    cards: list[AbstractCard] = []
    candidates: list[StagedCandidate] = []

    def add_item(
        idx: int,
        ref_id: str,
        topic: str,
        level: str,
        qtype: str,
        difficulty: str,
        domain: str,
        scenario: str,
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
        options: list[tuple[str, str]] | None = None,
        correct_option: str = "",
        figure: QuestionFigure | None = None,
        figure_archetype: str = "",
    ) -> None:
        cid = f"{BATCH_ID}_q{idx:02d}"
        has_fig = figure is not None
        phase = ref_id.split(":")[2]
        cards.append(
            AbstractCard(
                officialRefId=ref_id,
                olympiad="obm",
                area="matematica",
                targetPhase=phase,
                targetLevel=level,
                targetType=qtype,
                topic=topic,
                subtopic="",
                difficulty=difficulty,
                coreSkill=scenario,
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
        opt_objs = [QuestionOption(label=lbl, text=txt) for lbl, txt in (options or [])]
        q = AuthorQuestionPayload(
            title=title,
            statement=statement,
            olympiad="obm",
            level=level,
            topic=topic,
            subtopic="",
            difficulty=difficulty,
            type=qtype,
            options=opt_objs,
            correctOption=correct_option,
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

    # 01 — 2000 1ª Fase Geral Q15 — N2 — ME — probabilidade-estatistica — dificil (Key C)
    add_item(
        1,
        "obm:2000:1ª Fase:Geral:Q15",
        "probabilidade-estatistica",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "media_ponderada_duas_turmas_avaliacao",
        "Cálculo da média aritmética global ao combinar duas turmas com tamanhos e médias distintos",
        "(20·7,5 + 30·6,0) / (20 + 30) = (150 + 180) / 50 = 330 / 50 = 6,6.",
        "Turma Alfa (20 estudantes, média 7,5) e Turma Beta (30 estudantes, média 6,0).",
        "Média aritmética global dos 50 estudantes reunidos.",
        "Combater o erro clássico de calcular a média simples das médias (6,75) ignorando os pesos.",
        "Média global ponderada de duas turmas",
        (
            "Em um simulado de Física, a Turma Alfa, composta por $20$ estudantes, alcançou média aritmética "
            "$7{,}5$, enquanto a Turma Beta, com $30$ estudantes, obteve média $6{,}0$. Reunindo todos os "
            "$50$ participantes em um único relatório, qual foi a média aritmética global da escola?"
        ),
        "Calcule a soma total de notas de cada turma ($20 \\times 7{,}5$ e $30 \\times 6{,}0$) e divida o total acumulado por $50$.",
        (
            "A soma das notas da Turma Alfa é $20 \\times 7{,}5 = 150$, e a da Turma Beta é $30 \\times 6{,}0 = 180$. "
            "Dividindo o total pelos $50$ participantes:\n"
            "$$\\bar{x} = \\frac{150 + 180}{50} = \\frac{330}{50} = 6{,}60.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "from fractions import Fraction\nCORRECT_LABEL = 'C'\nRESULT = Fraction(20*15//2 + 30*6, 50)",
        "33/5",
        options=[
            ("A", "$6{,}25$"),
            ("B", "$6{,}50$"),
            ("C", "$6{,}60$"),
            ("D", "$6{,}75$"),
            ("E", "$6{,}80$"),
        ],
        correct_option="C",
    )

    # 02 — 2000 1ª Fase Geral Q16 — N3 — ME — algebra — dificil (Key D)
    add_item(
        2,
        "obm:2000:1ª Fase:Geral:Q16",
        "algebra",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "soma_de_cubos_identidade_simetrica",
        "Avaliação de u³ + v³ conhecendo apenas a soma u + v = 5 e o produto uv = 4",
        "u³ + v³ = (u + v)³ - 3uv(u + v) = 5³ - 3·4·5 = 125 - 60 = 65.",
        "Dois reais u e v tais que u + v = 5 e uv = 4.",
        "Valor numérico de u³ + v³.",
        "Usar a identidade simétrica de Newton sem precisar resolver a equação quadrática.",
        "Identidade simétrica para soma de cubos",
        (
            "Dois números reais $u$ e $v$ satisfazem simultaneamente as relações $u + v = 5$ e $uv = 4$. "
            "Sem necessidade de isolar cada variável, quanto vale a soma de seus cubos $u^3 + v^3$?"
        ),
        "Use a identidade $(u + v)^3 = u^3 + v^3 + 3uv(u + v)$ para expressar $u^3 + v^3$ diretamente em função de $u + v$ e $uv$.",
        (
            "Pela expansão do cubo da soma:\n"
            "$$u^3 + v^3 = (u + v)^3 - 3uv(u + v) = 5^3 - 3(4)(5) = 125 - 60 = 65.$$\n\n"
            "**Alternativa correta:** D."
        ),
        "CORRECT_LABEL = 'D'\nRESULT = 5**3 - 3 * 4 * 5",
        "65",
        options=[("A", "$45$"), ("B", "$55$"), ("C", "$60$"), ("D", "$65$"), ("E", "$75$")],
        correct_option="D",
    )

    # 03 — 2000 1ª Fase Geral Q17 — N1 — ME — teoria-dos-numeros — dificil (Key E)
    add_item(
        3,
        "obm:2000:1ª Fase:Geral:Q17",
        "teoria-dos-numeros",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "teorema_chines_restos_mod_7_e_5",
        "Determinação do resto módulo 35 de um inteiro que deixa resto 4 por 7 e resto 1 por 5",
        "Candidatos com resto 4 por 7 menores que 35: {4, 11, 18, 25, 32}; o único com resto 1 por 5 é 11.",
        "Inteiro N com N ≡ 4 (mod 7) e N ≡ 1 (mod 5).",
        "Resto de N na divisão euclidiana por 35.",
        "Combinar congruências com módulos coprimos (5 e 7) em um único resto módulo 35.",
        "Sincronização de sinais periódicos de $7$ e $5$ minutos",
        (
            "Um farol emite um sinal luminoso a cada $7$ minutos (com primeiro disparo no minuto $4$) e "
            "uma boia sonora apita a cada $5$ minutos (com primeiro toque no minuto $1$). Em qual minuto "
            "entre $0$ e $34$ os dois sinais coincidem pela primeira vez?"
        ),
        "Liste os disparos do farol antes do minuto $35$ ($4, 11, 18, 25, 32$) e verifique qual deles deixa resto $1$ na divisão por $5$.",
        (
            "Os instantes de disparo do farol menores que $35$ satisfazem $t \\equiv 4 \\pmod{7}$, isto é, "
            "$4, 11, 18, 25$ e $32$. Testando a condição da boia ($t \\equiv 1 \\pmod{5}$), apenas "
            "$t = 11 = 2 \\cdot 5 + 1$ atende às duas periodicidades.\n\n"
            "**Alternativa correta:** E."
        ),
        "CORRECT_LABEL = 'E'\nRESULT = next(r for r in range(35) if r % 7 == 4 and r % 5 == 1)",
        "11",
        options=[("A", "$4$"), ("B", "$6$"), ("C", "$9$"), ("D", "$16$"), ("E", "$11$")],
        correct_option="E",
    )

    # 04 — 2000 1ª Fase Geral Q18 — N2 — ME — probabilidade-estatistica — dificil (Key A)
    add_item(
        4,
        "obm:2000:1ª Fase:Geral:Q18",
        "probabilidade-estatistica",
        "Nível 2",
        "multipla_escolha",
        "dificil",
        "mediana_amplitude_serie_temperaturas_seis_dias",
        "Cálculo da soma entre a mediana e a amplitude térmica de uma série de seis temperaturas diárias",
        "Rol ordenado: 18, 20, 21, 23, 24, 26 => mediana = (21 + 23)/2 = 22; amplitude = 26 - 18 = 8 => soma = 30.",
        "Seis temperaturas máximas diárias: 18, 23, 20, 26, 21 e 24 graus Celsius.",
        "Soma numérica da mediana com a amplitude da amostra.",
        "Ordenar primeiro o conjunto de tamanho par para obter a mediana como média dos dois termos centrais.",
        "Mediana e amplitude de série térmica semanal",
        (
            "Ao longo de seis dias, uma estação meteorológica registrou as temperaturas máximas "
            "$18^\\circ\\text{C}$, $23^\\circ\\text{C}$, $20^\\circ\\text{C}$, $26^\\circ\\text{C}$, "
            "$21^\\circ\\text{C}$ e $24^\\circ\\text{C}$. Somando o valor numérico da mediana com o da "
            "amplitude (máxima menos mínima) dessa série, obtém-se:"
        ),
        "Ordene os seis valores em ordem crescente ($18, 20, 21, 23, 24, 26$): a mediana é a média dos dois centrais e a amplitude é $26 - 18$.",
        (
            "Ordenando os registros: $18, 20, 21, 23, 24, 26$. A mediana vale $\\dfrac{21 + 23}{2} = 22$ "
            "e a amplitude vale $26 - 18 = 8$. A soma pedida é $22 + 8 = 30$.\n\n"
            "**Alternativa correta:** A."
        ),
        "vals = sorted([18, 23, 20, 26, 21, 24])\nmed = (vals[2] + vals[3]) // 2\namp = vals[-1] - vals[0]\nCORRECT_LABEL = 'A'\nRESULT = med + amp",
        "30",
        options=[
            ("A", "$30$"),
            ("B", "$29$"),
            ("C", "$31$"),
            ("D", "$28$"),
            ("E", "$32$"),
        ],
        correct_option="A",
    )

    # 05 — 2000 1ª Fase Geral Q19 — N3 — ME — teoria-dos-numeros — dificil (Key B)
    add_item(
        5,
        "obm:2000:1ª Fase:Geral:Q19",
        "teoria-dos-numeros",
        "Nível 3",
        "multipla_escolha",
        "dificil",
        "digito_das_unidades_soma_potencias_3_e_2",
        "Determinação do dígito das unidades de 3^47 + 2^47 pela periodicidade de período 4 módulo 10",
        "Ciclos mod 10: potências de 3 -> (3,9,7,1) e de 2 -> (2,4,8,6); como 47 = 4·11 + 3, 3^47 ≡ 7 e 2^47 ≡ 8 => 7 + 8 = 15 ≡ 5 (mod 10).",
        "Soma de potências elevadas 3^47 + 2^47.",
        "Algarismo das unidades do resultado decimal.",
        "Explorar o período comum de comprimento 4 dos últimos dígitos das potências de 2 e de 3.",
        "Último dígito da soma $3^{47} + 2^{47}$",
        (
            "Considerando a periodicidade dos dígitos finais das potências inteiras na base decimal, "
            "em qual dígito termina a soma $3^{47} + 2^{47}$?"
        ),
        "As potências de $3$ terminam no ciclo $(3, 9, 7, 1)$ e as de $2$ no ciclo $(2, 4, 8, 6)$, ambos de comprimento $4$; divida $47$ por $4$.",
        (
            "Como $47 = 4 \\times 11 + 3$, cada parcela ocupa a $3^\\text{a}$ posição de seu ciclo módulo $10$: "
            "$3^{47} \\equiv 3^3 = 27 \\equiv 7 \\pmod{10}$ e $2^{47} \\equiv 2^3 = 8 \\pmod{10}$. "
            "Somando, $7 + 8 = 15 \\equiv 5 \\pmod{10}$, logo o dígito das unidades é $5$.\n\n"
            "**Alternativa correta:** B."
        ),
        "CORRECT_LABEL = 'B'\nRESULT = (pow(3, 47, 10) + pow(2, 47, 10)) % 10",
        "5",
        options=[("A", "$1$"), ("B", "$5$"), ("C", "$3$"), ("D", "$7$"), ("E", "$9$")],
        correct_option="B",
    )

    # 06 — 2000 1ª Fase Geral Q20 — N1 — ME — geometria — dificil (Key C, SVG)
    add_item(
        6,
        "obm:2000:1ª Fase:Geral:Q20",
        "geometria",
        "Nível 1",
        "multipla_escolha",
        "dificil",
        "trapezio_retangulo_lado_inclinado_pitagoras",
        "Cálculo do lado oblíquo FG de um trapézio retângulo de bases 14 cm e 8 cm e altura 8 cm",
        "Traçando a altura auxiliar GJ = 8 cm, resta JF = 14 - 8 = 6 cm; por Pitágoras em ΔGJF, FG = sqrt(6² + 8²) = 10 cm.",
        "Trapézio retângulo EFGH com bases EF = 14 cm e HG = 8 cm, e altura perpendicular EH = 8 cm.",
        "Comprimento do lado oblíquo FG.",
        "Decompor o trapézio em um quadrado 8×8 e um triângulo retângulo 6-8-10.",
        "Lado inclinado de um trapézio retângulo",
        (
            "No trapézio retângulo $EFGH$ representado no diagrama, as bases paralelas medem $EF = 14\\,\\text{cm}$ "
            "e $HG = 8\\,\\text{cm}$, enquanto a aresta perpendicular às bases mede $EH = 8\\,\\text{cm}$. "
            "Traçando-se a altura auxiliar $GJ$, qual é o comprimento da borda inclinada $FG$?"
        ),
        "O quadrilátero $EJGH$ é um quadrado de lado $8\\,\\text{cm}$, deixando $JF = 14 - 8 = 6\\,\\text{cm}$ no triângulo retângulo $GJF$.",
        (
            "Baixando a perpendicular $GJ$ até a base $EF$, obtemos $GJ = EH = 8\\,\\text{cm}$ e $EJ = HG = 8\\,\\text{cm}$. "
            "Logo, $JF = 14 - 8 = 6\\,\\text{cm}$. No triângulo retângulo $GJF$:\n"
            "$$FG = \\sqrt{GJ^2 + JF^2} = \\sqrt{8^2 + 6^2} = \\sqrt{100} = 10\\,\\text{cm}.$$\n\n"
            "**Alternativa correta:** C."
        ),
        "import math\nCORRECT_LABEL = 'C'\nRESULT = math.isqrt(8**2 + (14 - 8)**2)",
        "10",
        options=[
            ("A", "$8\\,\\text{cm}$"),
            ("B", "$9\\,\\text{cm}$"),
            ("C", "$10\\,\\text{cm}$"),
            ("D", "$12\\,\\text{cm}$"),
            ("E", "$14\\,\\text{cm}$"),
        ],
        correct_option="C",
        figure=QuestionFigure(
            url=fig_06,
            alt="Trapézio retângulo EFGH com bases 14 cm e 8 cm, altura 8 cm e lado inclinado FG desconhecido",
            caption="Trapézio retângulo EFGH com altura auxiliar GJ destacando o triângulo retângulo GJF.",
        ),
        figure_archetype="trapezio_retangulo_altura_auxiliar",
    )

    # 07 — 2000 2ª Fase Geral Q01 — N2 — dissertativa — geometria — medio
    add_item(
        7,
        "obm:2000:2ª Fase:Geral:Q01",
        "geometria",
        "Nível 2",
        "dissertativa",
        "medio",
        "bloco_retangular_diagonal_espacial_3_4_12",
        "Cálculo da diagonal facial, da diagonal espacial interna e da área superficial de uma caixa prismática de dimensões 3 cm, 4 cm e 12 cm",
        "Diagonal da base = sqrt(3² + 4²) = 5 cm; diagonal espacial = sqrt(5² + 12²) = 13 cm; área das 6 faces = 2(12 + 36 + 48) = 192 cm².",
        "Bloco retangular reto (paralelepípedo) com dimensões 3 cm, 4 cm e 12 cm.",
        "Diagonal da base 3×4, diagonal espacial entre vértices opostos e superfície externa das seis faces.",
        "Encadear dois triângulos pitagóricos inteiros (3-4-5 e 5-12-13) na geometria espacial.",
        "Diagonal interna e faces de bloco de mármore",
        (
            "Um bloco sólido de mármore em formato de prisma retangular reto apresenta três arestas concorrentes "
            "medindo $3\\,\\text{cm}$, $4\\,\\text{cm}$ e $12\\,\\text{cm}$.\n\n"
            "a) Obtenha a diagonal da face retangular $3\\,\\text{cm} \\times 4\\,\\text{cm}$ e, partindo dela, "
            "determine a distância em linha reta entre dois vértices diametralmente opostos no interior do bloco.\n"
            "b) Calcule quantos centímetros quadrados correspondem à superfície externa reunindo as seis faces "
            "do bloco."
        ),
        "A diagonal espacial satisfaz $D = \\sqrt{a^2 + b^2 + c^2}$, encadeando os triângulos retângulos $3$-$4$-$5$ e $5$-$12$-$13$.",
        (
            "**a)** Na face inferior $3 \\times 4$, a diagonal mede $d = \\sqrt{3^2 + 4^2} = 5\\,\\text{cm}$. "
            "Combinando $d$ com a altura vertical de $12\\,\\text{cm}$, a diagonal espacial vale:\n"
            "$$D = \\sqrt{5^2 + 12^2} = \\sqrt{25 + 144} = \\sqrt{169} = 13\\,\\text{cm}.$$\n\n"
            "**b)** Somando os três pares de faces retangulares opostas:\n"
            "$$S = 2(3 \\cdot 4 + 3 \\cdot 12 + 4 \\cdot 12) = 2(12 + 36 + 48) = 2 \\times 96 = 192\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $d = 5\\,\\text{cm}$ e $D = 13\\,\\text{cm}$; b) $192\\,\\text{cm}^2$."
        ),
        "import math\nd = math.isqrt(3**2 + 4**2)\nD = math.isqrt(d**2 + 12**2)\nS = 2 * (3*4 + 3*12 + 4*12)\nRESULT = (d, D, S)",
        "(5, 13, 192)",
    )

    # 08 — 2000 2ª Fase Geral Q02 — N3 — dissertativa — geometria — medio
    add_item(
        8,
        "obm:2000:2ª Fase:Geral:Q02",
        "geometria",
        "Nível 3",
        "dissertativa",
        "medio",
        "lei_dos_cossenos_area_triangulo_60_graus",
        "Cálculo do terceiro lado e da área exata de um triângulo com lados 7 cm, 8 cm e ângulo compreendido de 60°",
        "c² = 7² + 8² - 2·7·8·cos(60°) = 49 + 64 - 56 = 57 => c = √57 cm; Área = (1/2)·7·8·sen(60°) = 14√3 cm².",
        "Triângulo com dois lados medindo 7 cm e 8 cm formando ângulo de 60° entre si.",
        "Comprimento exato do terceiro lado e superfície do triângulo.",
        "Combinar Lei dos Cossenos e fórmula trigonométrica da área para o ângulo notável de 60°.",
        "Lei dos Cossenos e área com ângulo de $60^\\circ$",
        (
            "Em um triângulo $RST$, dois lados adjacentes medem $RS = 7\\,\\text{cm}$ e $RT = 8\\,\\text{cm}$, "
            "formando entre si o ângulo $\\angle SRT = 60^\\circ$.\n\n"
            "a) Empregando a Lei dos Cossenos, calcule o comprimento exato do terceiro lado $ST$.\n"
            "b) Obtenha a medida exata da superfície de $\\triangle RST$ em função de $\\sqrt{3}$."
        ),
        "Lembre que $\\cos 60^\\circ = \\dfrac{1}{2}$ e $\\operatorname{sen} 60^\\circ = \\dfrac{\\sqrt{3}}{2}$.",
        (
            "**a)** Pela Lei dos Cossenos:\n"
            "$$ST^2 = 7^2 + 8^2 - 2(7)(8)\\cos 60^\\circ = 49 + 64 - 112 \\cdot \\frac{1}{2} = 113 - 56 = 57 \\implies ST = \\sqrt{57}\\,\\text{cm}.$$\n\n"
            "**b)** Pela fórmula trigonométrica da área:\n"
            "$$[RST] = \\frac{1}{2} \\cdot 7 \\cdot 8 \\cdot \\operatorname{sen} 60^\\circ = 28 \\cdot \\frac{\\sqrt{3}}{2} = 14\\sqrt{3}\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $ST = \\sqrt{57}\\,\\text{cm}$; b) $14\\sqrt{3}\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nc = sp.sqrt(7**2 + 8**2 - 2*7*8*sp.Rational(1, 2))\narea = sp.Rational(1, 2) * 7 * 8 * sp.sqrt(3) / 2\nRESULT = (str(c), str(area))",
        "('sqrt(57)', '14*sqrt(3)')",
    )

    # 09 — 2000 2ª Fase Geral Q03 — N1 — dissertativa — geometria — dificil (SVG)
    add_item(
        9,
        "obm:2000:2ª Fase:Geral:Q03",
        "geometria",
        "Nível 1",
        "dissertativa",
        "dificil",
        "hexagono_regular_apotema_decomposicao_equilateros",
        "Apótema e área total de um hexágono regular de lado 6 cm decomposto em seis triângulos equiláteros",
        "Cada um dos 6 setores centrais tem ângulo 60° e lados iguais ao raio 6 cm => triângulos equiláteros; apótema a = 6√3/2 = 3√3 cm; área = 6·(6·3√3/2) = 54√3 cm².",
        "Hexágono regular ABCDEF de lado 6 cm inscrito em circunferência de centro O.",
        "Medida exata do apótema OM e superfície total do hexágono em função de √3.",
        "Conectar a decomposição em seis triângulos equiláteros diretamente ao apótema.",
        "Apótema e superfície de um hexágono regular",
        (
            "O hexágono regular $ABCDEF$ desenhado no esquema possui arestas de $6\\,\\text{cm}$ e vértices "
            "apoiados sobre um círculo centrado em $O$. O apótema $OM$ parte perpendicularmente do centro "
            "até o ponto que bissecta a aresta $AB$.\n\n"
            "a) Justifique por que $\\triangle OAB$ é equilátero de lado $6\\,\\text{cm}$ e calcule a medida exata "
            "do apótema $a = OM$.\n"
            "b) Decompondo o hexágono em seis triângulos congruentes a $\\triangle OAB$, obtenha sua superfície total."
        ),
        "O ângulo central mede $\\dfrac{360^\\circ}{6} = 60^\\circ$ e $OA = OB$, logo $\\triangle OAB$ é equilátero; sua altura vale $\\dfrac{\\ell\\sqrt{3}}{2}$.",
        (
            "**a)** Ligando $O$ aos seis vértices, o ângulo central $\\angle AOB$ mede $\\dfrac{360^\\circ}{6} = 60^\\circ$. "
            "Como $OA = OB$ (raios), os ângulos da base também medem $60^\\circ$, logo $\\triangle OAB$ é equilátero "
            "de lado $6\\,\\text{cm}$. O apótema $OM$ é a altura desse triângulo:\n"
            "$$a = OM = \\frac{6\\sqrt{3}}{2} = 3\\sqrt{3}\\,\\text{cm}.$$\n\n"
            "**b)** A área de cada triângulo equilátero é $\\dfrac{6 \\cdot 3\\sqrt{3}}{2} = 9\\sqrt{3}\\,\\text{cm}^2$. "
            "Multiplicando por $6$, obtemos a superfície do hexágono:\n"
            "$$S = 6 \\times 9\\sqrt{3} = 54\\sqrt{3}\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $a = 3\\sqrt{3}\\,\\text{cm}$; b) $54\\sqrt{3}\\,\\text{cm}^2$."
        ),
        "import sympy as sp\na = 6 * sp.sqrt(3) / 2\nS = 6 * (6 * a / 2)\nRESULT = (str(a), str(S))",
        "('3*sqrt(3)', '54*sqrt(3)')",
        figure=QuestionFigure(
            url=fig_09,
            alt="Hexágono regular ABCDEF de lado 6 cm inscrito em circunferência de centro O com apótema OM destacado",
            caption="Hexágono regular ABCDEF (lado 6 cm) com triângulo equilátero OAB e apótema OM.",
        ),
        figure_archetype="hexagono_regular_inscrito_apotema",
    )

    # 10 — 2000 2ª Fase Geral Q04 — N2 — dissertativa — geometria — dificil
    add_item(
        10,
        "obm:2000:2ª Fase:Geral:Q04",
        "geometria",
        "Nível 2",
        "dissertativa",
        "dificil",
        "cilindro_reto_volume_superficie_total",
        "Cálculo do volume, da superfície lateral e da superfície total de um reservatório cilíndrico reto (r = 5 cm, h = 12 cm)",
        "V = π·5²·12 = 300π cm³; A_lat = 2π·5·12 = 120π cm²; A_tot = 120π + 2·25π = 170π cm².",
        "Cilindro circular reto fechado com raio da base r = 5 cm e altura h = 12 cm.",
        "Volume exato e superfícies lateral e total em termos de π.",
        "Distinguir claramente área lateral planificada (retângulo 2πr × h) e adição das duas bases circulares.",
        "Volume e planificação de um cilindro circular reto",
        (
            "Um reservatório fechado tem formato de cilindro circular reto com raio da base $r = 5\\,\\text{cm}$ "
            "e altura $h = 12\\,\\text{cm}$.\n\n"
            "a) Calcule o volume $V$ desse cilindro, mantendo a constante $\\pi$ indicada.\n"
            "b) Planificando a casca externa, calcule separadamente a superfície lateral e a superfície total "
            "(incluindo tampa e fundo) do reservatório."
        ),
        "Use $V = \\pi r^2 h$ para o volume; ao planificar a lateral, surge um retângulo de largura $2\\pi r$ e altura $h$, somado às duas tampas circulares de área $\\pi r^2$ cada.",
        (
            "**a)** O volume do cilindro vale:\n"
            "$$V = \\pi r^2 h = \\pi \\cdot 5^2 \\cdot 12 = 300\\pi\\,\\text{cm}^3.$$\n\n"
            "**b)** A superfície lateral mede $A_{\\text{lat}} = 2\\pi r h = 2\\pi(5)(12) = 120\\pi\\,\\text{cm}^2$. "
            "Cada base circular tem área $\\pi \\cdot 5^2 = 25\\pi\\,\\text{cm}^2$. Somando a lateral e as duas bases:\n"
            "$$A_{\\text{tot}} = 120\\pi + 2(25\\pi) = 170\\pi\\,\\text{cm}^2.$$\n\n"
            "**Resposta:** a) $V = 300\\pi\\,\\text{cm}^3$; b) $A_{\\text{lat}} = 120\\pi\\,\\text{cm}^2$ e $A_{\\text{tot}} = 170\\pi\\,\\text{cm}^2$."
        ),
        "import sympy as sp\nr, h = 5, 12\nV = sp.pi * r**2 * h\nAlat = 2 * sp.pi * r * h\nAtot = Alat + 2 * sp.pi * r**2\nRESULT = (str(V), str(Alat), str(Atot))",
        "('300*pi', '120*pi', '170*pi')",
    )

    # 11 — 2000 2ª Fase Geral Q05 — N3 — dissertativa — probabilidade-estatistica — dificil
    add_item(
        11,
        "obm:2000:2ª Fase:Geral:Q05",
        "probabilidade-estatistica",
        "Nível 3",
        "dissertativa",
        "dificil",
        "lancamentos_moeda_binomial_cinco_vezes",
        "Contagem de sequências binárias e probabilidade de ao menos 4 caras em 5 lançamentos de moeda equilibrada",
        "Espaço amostral = 2⁵ = 32; exatamente 3 caras = C(5,3) = 10; ao menos 4 caras = C(5,4) + C(5,5) = 5 + 1 = 6 => P = 6/32 = 3/16.",
        "Moeda honesta lançada 5 vezes sucessivamente e independentemente.",
        "Total de resultados equiprováveis, sequências com exatamente 3 caras e probabilidade de ocorrerem ao menos 4 caras.",
        "Relacionar coeficientes binomiais C(5, k) ao espaço amostral equiprovável de tamanho 2⁵.",
        "Lançamentos sucessivos de moeda equilibrada",
        (
            "Uma moeda perfeitamente equilibrada (faces *cara* e *coroa*) é lançada $5$ vezes consecutivas, "
            "registrando-se a sequência ordenada de resultados.\n\n"
            "a) Quantas sequências distintas compõem o espaço amostral, e quantas delas exibem exatamente $3$ caras?\n"
            "b) Calcule a probabilidade exata (como fração simplificada) de surgirem **pelo menos $4$ caras** "
            "nesses cinco lançamentos."
        ),
        "Cada lançamento possui $2$ opções ($2^5$ sequências). Escolher $k$ posições para as caras entre $5$ lançamentos equivale a $\\binom{5}{k}$.",
        (
            "**a)** Há $2^5 = 32$ sequências equiprováveis. As sequências com exatamente $3$ caras correspondem "
            "à escolha de $3$ posições entre as $5$ disponíveis:\n"
            "$$\\binom{5}{3} = \\frac{5 \\times 4}{2} = 10\\text{ sequências.}$$\n\n"
            "**b)** Ocorrerem pelo menos $4$ caras significa exatamente $4$ caras ou exatamente $5$ caras:\n"
            "$$\\binom{5}{4} + \\binom{5}{5} = 5 + 1 = 6\\text{ sequências favoráveis.}$$\n"
            "Logo, a probabilidade vale $\\dfrac{6}{32} = \\dfrac{3}{16}$.\n\n"
            "**Resposta:** a) $32$ sequências e $10$ com exatamente $3$ caras; b) $\\dfrac{3}{16}$."
        ),
        "import math\nfrom fractions import Fraction\nRESULT = (2**5, math.comb(5, 3), Fraction(math.comb(5, 4) + math.comb(5, 5), 32))",
        "(32, 10, Fraction(3, 16))",
    )

    # 12 — 2000 2ª Fase Geral Q06 — N1 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        12,
        "obm:2000:2ª Fase:Geral:Q06",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "dificil",
        "completamento_quadrado_perfeito_fatoracao_180",
        "Decomposição prima de 180 e determinação do menor multiplicador natural k que transforma 180k em quadrado perfeito",
        "180 = 2²·3²·5¹ => expoente ímpar apenas no fator 5 => k = 5 dá 180·5 = 900 = 30².",
        "Inteiro composto 180.",
        "Fatoração prima de 180, menor fator natural k para que 180k seja quadrado perfeito e raiz quadrada do produto.",
        "Usar a paridade dos expoentes na decomposição canônica em fatores primos.",
        "Fatoração prima e completamento de quadrado perfeito",
        (
            "Considere o inteiro composto $M = 180$.\n\n"
            "a) Escreva a decomposição canônica de $180$ em fatores primos.\n"
            "b) Sabendo que um inteiro é quadrado perfeito exatamente quando todos os expoentes de sua "
            "fatoração prima são pares, encontre o menor natural $k \\ge 1$ para o qual $180k$ seja um "
            "quadrado perfeito e informe o valor de $\\sqrt{180k}$."
        ),
        "Fatore $180 = 2^2 \\cdot 3^2 \\cdot 5^1$ e observe qual primo aparece com expoente ímpar.",
        (
            "**a)** Dividindo sucessivamente por primos: $180 = 4 \\times 45 = 2^2 \\cdot 3^2 \\cdot 5^1$.\n\n"
            "**b)** Apenas o fator primo $5$ apresenta expoente ímpar ($1$). Multiplicando por **$k = 5$**, "
            "todos os expoentes tornam-se pares: $180 \\times 5 = 2^2 \\cdot 3^2 \\cdot 5^2 = 900$, "
            "cuja raiz quadrada vale $\\sqrt{900} = 2 \\cdot 3 \\cdot 5 = 30$.\n\n"
            "**Resposta:** a) $2^2 \\cdot 3^2 \\cdot 5$; b) $k = 5$ e $\\sqrt{900} = 30$."
        ),
        "import math\nk = next(i for i in range(1, 100) if math.isqrt(180 * i)**2 == 180 * i)\nRESULT = (k, math.isqrt(180 * k))",
        "(5, 30)",
    )

    # 13 — 1999 2ª Fase Nível 1 Q01 — N1 — dissertativa — teoria-dos-numeros — medio
    add_item(
        13,
        "obm:1999:2ª Fase:Nível 1:Q01",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "medio",
        "criterio_divisibilidade_11_algarismo_oculto",
        "Determinação do dígito oculto 'a' em 4a725 pelo critério de divisibilidade por 11 e quociente exato",
        "(5 + 7 + 4) - (2 + a) = 14 - a ≡ 0 (mod 11) => a = 3; 43725 / 11 = 3975.",
        "Número de cinco dígitos 4a725 divisível por 11, com 'a' entre 0 e 9.",
        "Algarismo 'a' e quociente exato da divisão por 11.",
        "Aplicar soma alternada das posições ímpares e pares para o critério do 11.",
        "Regra de múltiplos de $11$ e dígito oculto",
        (
            "Um código numérico de cinco dígitos tem a forma $4a725$, onde a letra $a$ representa um único "
            "algarismo de $0$ a $9$, e sabe-se que esse código é múltiplo exato de $11$.\n\n"
            "a) Aplicando a regra da soma alternada das posições ímpares e pares para múltiplos de $11$, encontre o "
            "único valor possível de $a$.\n"
            "b) Calcule o quociente exato da divisão do código completo por $11$."
        ),
        "Some os dígitos das posições ímpares ($4 + 7 + 5 = 16$) e subtraia a soma das posições pares ($a + 2$); a diferença $14 - a$ deve ser múltipla de $11$.",
        (
            "**a)** Pela regra de divisibilidade por $11$, a diferença entre a soma dos dígitos em posições "
            "ímpares e a soma em posições pares deve ser múltipla de $11$:\n"
            "$$(4 + 7 + 5) - (a + 2) = 16 - a - 2 = 14 - a.$$\n"
            "Como $0 \\le a \\le 9$, temos $5 \\le 14 - a \\le 14$; o único múltiplo de $11$ nesse intervalo é "
            "$11$, donde $14 - a = 11 \\implies a = 3$.\n\n"
            "**b)** O número é $43\\,725$, e seu quociente por $11$ vale:\n"
            "$$\\frac{43\\,725}{11} = 3\\,975.$$\n\n"
            "**Resposta:** a) $a = 3$; b) $3\\,975$."
        ),
        "a = next(d for d in range(10) if int(f'4{d}725') % 11 == 0)\nq = int(f'4{a}725') // 11\nRESULT = (a, q)",
        "(3, 3975)",
    )

    # 14 — 1999 2ª Fase Nível 1 Q02 — N1 — dissertativa — logica — medio
    add_item(
        14,
        "obm:1999:2ª Fase:Nível 1:Q02",
        "logica",
        "Nível 1",
        "dissertativa",
        "medio",
        "principio_casas_pombos_gaveta_meias_tres_cores",
        "Análise de pior caso (Princípio da Casa dos Pombos) para retiradas no escuro em uma gaveta com 7 meias azuis, 5 verdes e 4 amarelas",
        "Par de mesma cor: 3 cores => 3 + 1 = 4 meias; ao menos uma azul: esgotar todas as não-azuis (5 + 4 = 9) + 1 = 10 meias.",
        "Gaveta no escuro com 7 meias azuis, 5 verdes e 4 amarelas idênticas no formato.",
        "Mínimo de retiradas que garante (a) um par da mesma cor e (b) pelo menos uma meia azul.",
        "Contrastar o pior caso sem cor especificada (4) com o pior caso para uma cor fixa (10).",
        "Análise de pior caso em retiradas no escuro",
        (
            "Em uma gaveta completamente escura encontram-se misturadas $7$ meias azuis, $5$ verdes e $4$ amarelas, "
            "todas do mesmo modelo e tamanho.\n\n"
            "a) Retirando meias ao acaso sem enxergar, qual é o número mínimo de peças necessário para garantir "
            "com certeza absoluta a formação de um par da mesma cor? Justifique pelo pior caso.\n"
            "b) E quantas meias precisam ser retiradas, no mínimo, para garantir com certeza a presença de "
            "pelo menos uma meia **azul**?"
        ),
        "Pense sempre no cenário mais desfavorável: em (a), puxar uma meia de cada cor antes de repetir; em (b), esgotar todas as meias verdes e amarelas antes da primeira azul.",
        (
            "**a)** Como existem $3$ cores distintas, no pior caso as três primeiras meias saem uma de cada cor "
            "(azul, verde, amarela). A **$4^\\text{a}$ meia** obrigatoriamente repetirá uma cor já retirada, "
            "completando um par. Logo, o mínimo é $4$ meias.\n\n"
            "**b)** No cenário mais desfavorável, retiram-se todas as $5$ meias verdes e todas as $4$ amarelas "
            "($5 + 4 = 9$ meias) sem nenhuma azul. A **$10^\\text{a}$ meia** será necessariamente azul. "
            "Logo, o mínimo é $10$ meias.\n\n"
            "**Resposta:** a) $4$ meias; b) $10$ meias."
        ),
        "RESULT = (3 + 1, 5 + 4 + 1)",
        "(4, 10)",
    )

    # 15 — 1999 2ª Fase Nível 1 Q03 — N1 — dissertativa — geometria — dificil
    add_item(
        15,
        "obm:1999:2ª Fase:Nível 1:Q03",
        "geometria",
        "Nível 1",
        "dissertativa",
        "dificil",
        "escada_deslizante_pitagoras_5_12_13",
        "Deslocamento horizontal do pé de uma escada de 13 m quando seu topo desce 7 m ao longo de uma parede vertical",
        "Inicial: h1 = sqrt(13² - 5²) = 12 m; após descer 7 m, h2 = 5 m => x2 = sqrt(13² - 5²) = 12 m => deslizamento = 12 - 5 = 7 m.",
        "Escada rígida de 13 m apoiada em parede perpendicular ao piso, com base inicialmente a 5 m da parede.",
        "Altura inicial no muro e deslocamento horizontal da base quando o topo desce 7 m.",
        "Mostrar a simetria do triângulo 5-12-13 sob troca de catetos e desfazer a intuição linear errônea.",
        "Escada deslizante e simetria do triângulo $5$-$12$-$13$",
        (
            "Uma escada rígida de $13\\,\\text{m}$ de comprimento repousa apoiada contra um muro vertical "
            "perpendicular ao solo plano, com sua base posicionada a $5\\,\\text{m}$ do muro.\n\n"
            "a) Determine a altura inicial em que o topo da escada toca o muro.\n"
            "b) Em seguida, a extremidade superior desliza $7\\,\\text{m}$ muro abaixo na vertical. "
            "Quantos metros a base da escada recuou sobre o piso em relação à posição inicial?"
        ),
        "A escada funciona como hipotenusa fixa de $13\\,\\text{m}$ nos dois instantes; recalcule o cateto horizontal quando a nova altura passar a $12 - 7 = 5\\,\\text{m}$.",
        (
            "**a)** Na posição inicial, o triângulo retângulo tem hipotenusa $13\\,\\text{m}$ e cateto horizontal "
            "$5\\,\\text{m}$, fornecendo altura:\n"
            "$$h_1 = \\sqrt{13^2 - 5^2} = \\sqrt{169 - 25} = \\sqrt{144} = 12\\,\\text{m}.$$\n\n"
            "**b)** Quando o topo desce $7\\,\\text{m}$, a nova altura torna-se $h_2 = 12 - 7 = 5\\,\\text{m}$. "
            "A nova distância da base ao muro é:\n"
            "$$x_2 = \\sqrt{13^2 - 5^2} = 12\\,\\text{m}.$$\n"
            "Portanto, a base deslizou $12 - 5 = 7\\,\\text{m}$ para longe do muro.\n\n"
            "**Resposta:** a) $12\\,\\text{m}$; b) $7\\,\\text{m}$."
        ),
        "import math\nh1 = math.isqrt(13**2 - 5**2)\nh2 = h1 - 7\nx2 = math.isqrt(13**2 - h2**2)\nRESULT = (h1, x2 - 5)",
        "(12, 7)",
    )

    # 16 — 1999 2ª Fase Nível 1 Q04 — N1 — dissertativa — logica — dificil
    add_item(
        16,
        "obm:1999:2ª Fase:Nível 1:Q04",
        "logica",
        "Nível 1",
        "dissertativa",
        "dificil",
        "logica_veracidade_cavaleiros_mentirosos_disjuncao",
        "Dedução lógica única em um trio (Bruno, Clara, Diego) onde cada um sempre diz a verdade ou sempre mente",
        "B: (¬B ∨ ¬C) força B=True (se B=False, ¬B seria True, absurdo!) e logo C=False; C: (¬D) sendo falsa força D=True.",
        "Três declarações: Bruno diz 'Eu minto ou Clara mente'; Clara diz 'Diego mente'; Diego diz 'Bruno fala a verdade'.",
        "Prova de que Bruno fala a verdade e classificação completa dos três participantes.",
        "Explorar o paradoxo da disjunção autorreferente 'Eu minto ou P' para forçar B = Verdade e P = Verdade.",
        "Dedução lógica com disjunção autorreferente",
        (
            "Em um clube de lógica, cada membro ou **sempre diz a verdade** (veraz) ou **sempre mente** "
            "(mentiroso). Três membros — Bruno, Clara e Diego — fazem as seguintes declarações:\n"
            "- **Bruno:** \"Ou eu estou mentindo, ou Clara está mentindo.\"\n"
            "- **Clara:** \"Diego está mentindo.\"\n"
            "- **Diego:** \"Bruno sempre diz a verdade.\"\n\n"
            "a) Mostre por absurdo que Bruno **não pode** ser mentiroso.\n"
            "b) A partir de (a), classifique definitivamente cada um dos três (Bruno, Clara e Diego) "
            "e verifique a consistência da fala de Diego."
        ),
        "Lembre que uma disjunção \"A ou B\" é verdadeira se ao menos uma das partes for verdadeira. Se Bruno mentisse, a primeira metade da sua frase seria verdadeira!",
        (
            "**a)** Suponha por absurdo que Bruno fosse mentiroso. Então a afirmação \"eu estou mentindo\" "
            "seria verdadeira, o que tornaria verdadeira toda a disjunção \"ou eu estou mentindo, ou Clara "
            "está mentindo\" — contradição, pois um mentiroso não pode pronunciar uma frase verdadeira. "
            "Logo, **Bruno é veraz**.\n\n"
            "**b)** Como Bruno é veraz, sua disjunção é verdadeira; sendo falsa a parte \"eu estou mentindo\", "
            "a segunda parte precisa ser verdadeira: **Clara é mentirosa**. Como Clara mente ao afirmar que "
            "Diego mente, concluímos que **Diego é veraz**. Por fim, a declaração de Diego (\"Bruno sempre diz "
            "a verdade\") confirma-se perfeitamente verdadeira.\n\n"
            "**Resposta:** a) Demonstrado por absurdo; b) Bruno: veraz, Clara: mentirosa, Diego: veraz."
        ),
        "sols = [(B, C, D) for B in (True, False) for C in (True, False) for D in (True, False) if (B == ((not B) or (not C))) and (C == (not D)) and (D == B)]\nRESULT = sols",
        "[(True, False, True)]",
    )

    # 17 — 1999 2ª Fase Nível 1 Q05 — N1 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        17,
        "obm:1999:2ª Fase:Nível 1:Q05",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "dificil",
        "soma_quadrados_tres_consecutivos_365",
        "Resolução de (n-1)² + n² + (n+1)² = 365 e prova modular de que tal soma jamais é múltipla de 3",
        "(n-1)² + n² + (n+1)² = 3n² + 2 = 365 => 3n² = 363 => n² = 121 => n = 11 (10, 11, 12); 3n² + 2 ≡ 2 (mod 3) nunca é divisível por 3.",
        "Três inteiros positivos consecutivos cuja soma dos quadrados é 365.",
        "Identificação dos três inteiros consecutivos e demonstração de que nenhuma soma desse tipo é divisível por 3.",
        "Usar parametrização simétrica (n-1, n, n+1) para cancelar termos lineares e revelar 3n² + 2.",
        "Quadrados de um trio de naturais vizinhos",
        (
            "Ao elevar ao quadrado três números naturais vizinhos $n - 1$, $n$ e $n + 1$ e somar esses três "
            "quadrados, obtém-se exatamente $365$.\n\n"
            "a) Expanda a expressão algébrica resultante para descobrir qual é esse trio de naturais.\n"
            "b) Justifique, analisando o resto por $3$, por que esse resultado jamais pode ser divisível por $3$."
        ),
        "Expanda $(n - 1)^2 + n^2 + (n + 1)^2$: os termos $-2n$ e $+2n$ se cancelam, restando $3n^2 + 2$.",
        (
            "**a)** Expandindo a soma simétrica:\n"
            "$$(n - 1)^2 + n^2 + (n + 1)^2 = (n^2 - 2n + 1) + n^2 + (n^2 + 2n + 1) = 3n^2 + 2.$$\n"
            "Igualando a $365$: $3n^2 + 2 = 365 \\implies 3n^2 = 363 \\implies n^2 = 121 \\implies n = 11$ "
            "(pois $n > 0$). Logo, os três inteiros são **$10$, $11$ e $12$** ($100 + 121 + 144 = 365$).\n\n"
            "**b)** Para qualquer inteiro $n$, a soma vale $3n^2 + 2$, que deixa sempre resto $2$ na divisão "
            "por $3$ (jamais resto $0$). Portanto, nunca é múltipla de $3$.\n\n"
            "**Resposta:** a) $10, 11$ e $12$; b) Demonstrado ($3n^2 + 2 \\equiv 2 \\pmod{3}$)."
        ),
        "n = next(k for k in range(1, 50) if (k-1)**2 + k**2 + (k+1)**2 == 365)\nRESULT = (n - 1, n, n + 1, all(((k-1)**2 + k**2 + (k+1)**2) % 3 == 2 for k in range(-20, 20)))",
        "(10, 11, 12, True)",
    )

    # 18 — 1999 2ª Fase Nível 1 Q06 — N1 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        18,
        "obm:1999:2ª Fase:Nível 1:Q06",
        "teoria-dos-numeros",
        "Nível 1",
        "dissertativa",
        "dificil",
        "equacao_diofantina_selos_5_e_8_total_97",
        "Soluções inteiras positivas da equação diofantina 5x + 8y = 97 e minimização da soma x + y",
        "8y ≡ 97 ≡ 2 (mod 5) => 3y ≡ 2 => y ≡ 4 (mod 5); como 8y < 97 => y ∈ {4, 9}, dando (x,y) ∈ {(13, 4), (5, 9)}; mínimo total x + y = 5 + 9 = 14.",
        "Selos postais de R$ 5 e R$ 8 usados para compor exatamente R$ 97, com ao menos um selo de cada tipo.",
        "Todos os pares inteiros positivos (x, y) que satisfazem 5x + 8y = 97 e a opção com menor quantidade total de selos.",
        "Reduzir módulo 5 para restringir rapidamente os valores possíveis de y.",
        "Equação diofantina linear para composição de selos",
        (
            "Uma agência postal vende apenas selos de $\\text{R\\$}\\,5$ e de $\\text{R\\$}\\,8$. Um colecionador "
            "deseja gastar exatamente $\\text{R\\$}\\,97$ comprando $x$ selos de $\\text{R\\$}\\,5$ e $y$ selos "
            "de $\\text{R\\$}\\,8$, adquirindo pelo menos um selo de cada valor ($x \\ge 1$ e $y \\ge 1$).\n\n"
            "a) Determine todas as combinações inteiras positivas $(x, y)$ que satisfazem $5x + 8y = 97$.\n"
            "b) Entre essas combinações, qual emprega o menor número somado de selos ($x + y$)?"
        ),
        "Analise a equação módulo $5$: $8y \\equiv 97 \\pmod{5}$ implica $3y \\equiv 2 \\pmod{5}$, isto é, $y$ termina em $4$ ou $9$.",
        (
            "**a)** Tomando a congruência módulo $5$, $5x$ desaparece e resta:\n"
            "$$8y \\equiv 97 \\pmod{5} \\implies 3y \\equiv 2 \\pmod{5} \\implies y \\equiv 4 \\pmod{5}.$$\n"
            "Como $8y < 97$ (pois $x \\ge 1$), temos $y \\le 12$. Os únicos inteiros positivos congruentes a $4$ "
            "módulo $5$ até $12$ são $y = 4$ e $y = 9$:\n"
            "- Para $y = 4$: $5x = 97 - 32 = 65 \\implies x = 13$, par **$(13, 4)$**;\n"
            "- Para $y = 9$: $5x = 97 - 72 = 25 \\implies x = 5$, par **$(5, 9)$**.\n\n"
            "**b)** Comparando os totais: $13 + 4 = 17$ selos contra $5 + 9 = 14$ selos. "
            "O menor total é **$14$ selos**, obtido com $(5, 9)$.\n\n"
            "**Resposta:** a) $(13, 4)$ e $(5, 9)$; b) $(5, 9)$, totalizando $14$ selos."
        ),
        "sols = [(x, y) for y in range(1, 20) for x in range(1, 25) if 5*x + 8*y == 97]\nbest = min(sols, key=lambda p: p[0] + p[1])\nRESULT = (sols, best, sum(best))",
        "([(13, 4), (5, 9)], (5, 9), 14)",
    )

    # 19 — 1999 2ª Fase Nível 2 Q01 — N2 — dissertativa — logica — medio
    add_item(
        19,
        "obm:1999:2ª Fase:Nível 2:Q01",
        "logica",
        "Nível 2",
        "dissertativa",
        "medio",
        "invariante_paridade_lousa_diferenca_absoluta",
        "Invariante de paridade na lousa ao substituir dois números a e b por |a - b|, começando de {1, 2, ..., 9}",
        "Soma inicial = 45 (ímpar); cada passo altera a soma em |a-b| - (a+b) = -2·min(a,b) (par) => paridade invariante; único restante final é ímpar e seu máximo é 9.",
        "Números 1, 2, ..., 9 escritos em uma lousa; operação: apagar a, b e escrever |a - b| até restar um único número.",
        "Prova da invariância da paridade da soma e determinação da paridade e do maior valor possível do número final.",
        "Mostrar explicitamente que a variação da soma é -2·min(a, b), um número par.",
        "Invariante de paridade em operações de diferença",
        (
            "Em um quadro escolar constam os inteiros de $1$ a $9$. A cada rodada, escolhem-se dois registros "
            "$a$ e $b$, removem-se ambos e anota-se o módulo $|a - b|$. O procedimento "
            "repete-se $8$ vezes até sobrar um só valor.\n\n"
            "a) Mostre que a variação na soma total dos números escritos na lousa a cada jogada é sempre um "
            "número **par**, concluindo qual será a paridade do único número restante ao final.\n"
            "b) Exiba uma sequência explícita de jogadas que produza o maior valor final possível ($9$)."
        ),
        "Supondo $a \\ge b$, a soma varia de $a + b$ para $a - b$, perdendo exatamente $2b$ (sempre par). Para obter $9$ no final, anule os números de $1$ a $8$ entre si.",
        (
            "**a)** Sem perda de generalidade, suponha $a \\ge b$. Ao trocar $a$ e $b$ por $a - b$, a soma total "
            "$S$ da lousa muda para $S' = S - (a + b) + (a - b) = S - 2b$, uma redução par. Logo, a paridade "
            "de $S$ é um invariante. Como a soma inicial é $1 + 2 + \\cdots + 9 = 45$ (ímpar), o único número "
            "restante após $8$ jogadas será obrigatoriamente **ímpar**.\n\n"
            "**b)** Como nenhuma jogada pode superar o maior elemento presente ($9$), o máximo possível é $9$. "
            "Para alcançá-lo, anulamos os oito primeiros inteiros:\n"
            "$(2, 1) \\to 1$, $(4, 3) \\to 1$, $(6, 5) \\to 1$, $(8, 7) \\to 1$; depois $(1, 1) \\to 0$, "
            "$(1, 1) \\to 0$, $(0, 0) \\to 0$, e finalmente $(9, 0) \\to 9$.\n\n"
            "**Resposta:** a) Sempre ímpar; b) Maior valor possível é $9$ (sequência exibida)."
        ),
        "s0 = sum(range(1, 10))\nRESULT = (s0, s0 % 2 == 1, 9)",
        "(45, True, 9)",
    )

    # 20 — 1999 2ª Fase Nível 2 Q02 — N2 — dissertativa — teoria-dos-numeros — medio
    add_item(
        20,
        "obm:1999:2ª Fase:Nível 2:Q02",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "medio",
        "diferenca_de_quadrados_igual_77",
        "Determinação de todos os pares inteiros positivos (a, b) satisfazendo a² - b² = 77 via fatoração",
        "(a - b)(a + b) = 77 = 1·77 = 7·11 => (a, b) = (39, 38) e (9, 2).",
        "Equação diofantina a² - b² = 77 sobre inteiros positivos a e b.",
        "Todos os pares inteiros positivos (a, b) e verificação direta.",
        "Usar a ordem a - b < a + b e a fatoração completa de 77 = 7 × 11.",
        "Decomposição diofantina de $a^2 - b^2 = 77$",
        (
            "Na equação diofantina $a^2 - b^2 = 77$, as incógnitas $a$ e $b$ pertencem aos naturais não nulos.\n\n"
            "a) Fatore o primeiro membro e liste todas as fatorações possíveis de $77$ como produto de dois "
            "inteiros positivos $u \\cdot v$ com $u \\lt v$.\n"
            "b) Resolva cada sistema linear resultante para encontrar todos os pares $(a, b)$ que satisfazem "
            "a equação."
        ),
        "Escreva $(a - b)(a + b) = 77$. Como $a, b > 0$, temos $0 \\lt a - b \\lt a + b$, e os únicos pares de divisores de $77 = 7 \\times 11$ são $(1, 77)$ e $(7, 11)$.",
        (
            "**a)** Fatorando a diferença de quadrados, $(a - b)(a + b) = 77$. Como $a, b \\ge 1$, temos "
            "$0 \\lt a - b \\lt a + b$. Sendo $77 = 7 \\times 11$, há apenas duas fatorações válidas:\n"
            "$1 \\times 77$ e $7 \\times 11$.\n\n"
            "**b)** Resolvendo os dois sistemas lineares:\n"
            "- $a - b = 1$ e $a + b = 77 \\implies 2a = 78 \\implies a = 39$ e $b = 38$ ($39^2 - 38^2 = 1521 - 1444 = 77$);\n"
            "- $a - b = 7$ e $a + b = 11 \\implies 2a = 18 \\implies a = 9$ e $b = 2$ ($9^2 - 2^2 = 81 - 4 = 77$).\n\n"
            "**Resposta:** a) $1 \\times 77$ e $7 \\times 11$; b) $(39, 38)$ e $(9, 2)$."
        ),
        "sols = [(a, b) for a in range(1, 50) for b in range(1, a) if a*a - b*b == 77]\nRESULT = sols",
        "[(9, 2), (39, 38)]",
    )

    # 21 — 1999 2ª Fase Nível 2 Q03 — N2 — dissertativa — geometria — dificil
    add_item(
        21,
        "obm:1999:2ª Fase:Nível 2:Q03",
        "geometria",
        "Nível 2",
        "dissertativa",
        "dificil",
        "relacoes_metricas_triangulo_retangulo_projecoes_9_16",
        "Cálculo da altura, dos catetos e da área de um triângulo retângulo a partir das projeções 9 cm e 16 cm sobre a hipotenusa",
        "h² = 9·16 = 144 => h = 12 cm; hipotenusa c = 25 cm; catetos sqrt(9·25)=15 cm e sqrt(16·25)=20 cm; área = 25·12/2 = 150 cm².",
        "Triângulo retângulo PQR (reto em P) cuja altura PH divide a hipotenusa QR em projeções QH = 9 cm e HR = 16 cm.",
        "Medida da altura PH, comprimentos dos catetos PQ e PR, e superfície do triângulo PQR.",
        "Aplicar as relações métricas de Euclides (média geométrica) sobre o triângulo 15-20-25.",
        "Relações métricas a partir das projeções na hipotenusa",
        (
            "Em um triângulo retângulo $PQR$, reto no vértice $P$, a altura $PH$ traçada até a hipotenusa $QR$ "
            "determina duas projeções ortogonais de comprimentos $QH = 9\\,\\text{cm}$ e $HR = 16\\,\\text{cm}$.\n\n"
            "a) Empregando a semelhança entre $\\triangle PHQ$ e $\\triangle RHP$, calcule a altura $PH$.\n"
            "b) Obtenha os comprimentos dos catetos $PQ$ e $PR$, bem como a medida da superfície de $\\triangle PQR$."
        ),
        "A altura relativa à hipotenusa é a média geométrica das projeções ($h^2 = m \\cdot n$), e cada cateto satisfaz $b^2 = c \\cdot n$ e $a^2 = c \\cdot m$.",
        (
            "**a)** Pela relação métrica $PH^2 = QH \\cdot HR$:\n"
            "$$PH = \\sqrt{9 \\times 16} = \\sqrt{144} = 12\\,\\text{cm}.$$\n\n"
            "**b)** A hipotenusa mede $QR = 9 + 16 = 25\\,\\text{cm}$. Pelas relações dos catetos:\n"
            "- $PQ = \\sqrt{QH \\cdot QR} = \\sqrt{9 \\times 25} = 15\\,\\text{cm}$;\n"
            "- $PR = \\sqrt{HR \\cdot QR} = \\sqrt{16 \\times 25} = 20\\,\\text{cm}$.\n"
            "A superfície do triângulo vale $[PQR] = \\dfrac{15 \\times 20}{2} = 150\\,\\text{cm}^2$.\n\n"
            "**Resposta:** a) $PH = 12\\,\\text{cm}$; b) $PQ = 15\\,\\text{cm}$, $PR = 20\\,\\text{cm}$ e $[PQR] = 150\\,\\text{cm}^2$."
        ),
        "import math\nh = math.isqrt(9 * 16)\nc = 9 + 16\npq = math.isqrt(9 * c)\npr = math.isqrt(16 * c)\narea = pq * pr // 2\nRESULT = (h, pq, pr, area)",
        "(12, 15, 20, 150)",
    )

    # 22 — 1999 2ª Fase Nível 2 Q04 — N2 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        22,
        "obm:1999:2ª Fase:Nível 2:Q04",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "dificil",
        "funcao_sigma_divisores_abundancia_60",
        "Contagem de divisores positivos e soma multiplicativa σ(60) para classificar 60 como número abundante",
        "60 = 2²·3¹·5¹ => d(60) = 3·2·2 = 12; σ(60) = (1+2+4)(1+3)(1+5) = 7·4·6 = 168; soma dos divisores próprios = 168 - 60 = 108 > 60 (abundante).",
        "Inteiro composto 60.",
        "Quantidade de divisores positivos, soma total σ(60) e classificação quanto à abundância (soma dos divisores próprios vs 60).",
        "Usar a fatoração multiplicativa de σ(n) em vez de listar manualmente todos os 12 divisores.",
        "Divisores naturais e abundância de $60$",
        (
            "Diz-se que um natural $n \\ge 1$ é *abundante* quando o somatório de todos os divisores próprios "
            "de $n$ (estritamente menores que $n$) supera o próprio valor $n$.\n\n"
            "a) Decomponha $60$ em fatores primos e conte quantos divisores naturais ele admite.\n"
            "b) Usando a fatoração $(1 + 2 + 2^2)(1 + 3)(1 + 5)$, obtenha $\\sigma(60)$ e justifique "
            "por que $60$ se classifica como abundante."
        ),
        "Para $n = p^a q^b r^c$, a quantidade de divisores é $(a+1)(b+1)(c+1)$ e a soma dos divisores próprios é $\\sigma(n) - n$.",
        (
            "**a)** Fatorando em primos, $60 = 2^2 \\cdot 3^1 \\cdot 5^1$. O número de divisores positivos é:\n"
            "$$d(60) = (2 + 1)(1 + 1)(1 + 1) = 3 \\times 2 \\times 2 = 12.$$\n\n"
            "**b)** Calculando a soma total dos divisores positivos:\n"
            "$$\\sigma(60) = (1 + 2 + 4)(1 + 3)(1 + 5) = 7 \\times 4 \\times 6 = 168.$$\n"
            "Subtraindo o próprio $60$, a soma dos divisores próprios é $168 - 60 = 108 > 60$. "
            "Portanto, **$60$ é abundante**.\n\n"
            "**Resposta:** a) $12$ divisores; b) $\\sigma(60) = 168$ e sim, $60$ é abundante ($108 > 60$)."
        ),
        "divs = [d for d in range(1, 61) if 60 % d == 0]\nRESULT = (len(divs), sum(divs), sum(divs) - 60 > 60)",
        "(12, 168, True)",
    )

    # 23 — 1999 2ª Fase Nível 2 Q05 — N2 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        23,
        "obm:1999:2ª Fase:Nível 2:Q05",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "dificil",
        "pequeno_teorema_fermat_potencia_2_mod_13",
        "Redução do expoente de 2^100 módulo 13 empregando o Pequeno Teorema de Fermat (2^12 ≡ 1 mod 13)",
        "13 é primo e mdc(2,13)=1 => 2^12 ≡ 1 (mod 13); 100 = 8·12 + 4 => 2^100 ≡ 2^4 = 16 ≡ 3 (mod 13).",
        "Potência 2^100 analisada na divisão pelo número primo 13.",
        "Congruência de Fermat para 2^12 mod 13 (conferindo 2^6 ≡ -1) e resto final de 2^100 por 13.",
        "Aplicar o Pequeno Teorema de Fermat para colapsar expoentes altos em segundos.",
        "Pequeno Teorema de Fermat e resto de $2^{100}$ por $13$",
        (
            "Como $13$ é um número primo que não divide $2$, pode-se aplicar o Pequeno Teorema de Fermat "
            "para reduzir potências elevadas de base $2$.\n\n"
            "a) Enuncie a congruência garantida pelo Pequeno Teorema de Fermat para $2^{12}$ módulo $13$ e "
            "confirme-a diretamente calculando primeiro $2^6 \\pmod{13}$ e elevando ao quadrado.\n"
            "b) Escrevendo $100 = 12q + r$, obtenha o resto exato de $2^{100}$ na divisão por $13$."
        ),
        "Note que $2^6 = 64 = 5 \\times 13 - 1 \\equiv -1 \\pmod{13}$, logo $2^{12} \\equiv (-1)^2 = 1 \\pmod{13}$; em seguida divida $100$ por $12$.",
        (
            "**a)** Pelo Pequeno Teorema de Fermat, como $13$ é primo e $13 \\nmid 2$, vale $2^{12} \\equiv 1 \\pmod{13}$. "
            "Verificação direta: $2^6 = 64 = 5 \\times 13 - 1 \\equiv -1 \\pmod{13}$, donde $2^{12} = (2^6)^2 \\equiv (-1)^2 = 1 \\pmod{13}$.\n\n"
            "**b)** Dividindo o expoente por $12$, temos $100 = 8 \\times 12 + 4$. Logo:\n"
            "$$2^{100} = (2^{12})^8 \\cdot 2^4 \\equiv 1^8 \\cdot 16 = 16 = 1 \\cdot 13 + 3 \\equiv 3 \\pmod{13}.$$\n\n"
            "**Resposta:** a) $2^{12} \\equiv 1 \\pmod{13}$ (via $2^6 \\equiv -1$); b) Resto $3$."
        ),
        "RESULT = (pow(2, 6, 13), pow(2, 12, 13), pow(2, 100, 13))",
        "(12, 1, 3)",
    )

    # 24 — 1999 2ª Fase Nível 2 Q06 — N2 — dissertativa — teoria-dos-numeros — dificil
    add_item(
        24,
        "obm:1999:2ª Fase:Nível 2:Q06",
        "teoria-dos-numeros",
        "Nível 2",
        "dissertativa",
        "dificil",
        "divisibilidade_expressao_racional_3k_mais_17",
        "Análise aritmética da razão (3k + 17)/(k + 2) para identificar quando assume valor exato sobre naturais não nulos",
        "(3k + 17)/(k + 2) = 3 + 11/(k + 2); como k >= 1 => k + 2 >= 3 deve dividir o primo 11 => k + 2 = 11 => k = 9 (quociente = 4).",
        "Fração algébrica (3k + 17) / (k + 2) avaliada em natural k >= 1.",
        "Forma mista q + r/(k + 2) e identificação do único k natural que anula o resto.",
        "Reduzir a condição de integralidade aos divisores positivos do resto primo 11.",
        "Valores naturais que tornam uma fração inteira",
        (
            "Considere a fração algébrica $E(k) = \\dfrac{3k + 17}{k + 2}$ avaliada sobre naturais $k \\ge 1$.\n\n"
            "a) Reescreva o numerador em função de $(k + 2)$ para decompor $E(k)$ como $q + \\dfrac{r}{k + 2}$, "
            "com $q, r \\in \\mathbb{Z}$.\n"
            "b) Identifique o único valor natural $k \\ge 1$ que torna $E(k)$ um número inteiro, indicando "
            "também o quociente correspondente."
        ),
        "Note que $3(k + 2) = 3k + 6$, de modo que $3k + 17 = 3(k + 2) + 11$. Assim, $k + 2$ precisa ser um divisor de $11$ maior ou igual a $3$.",
        (
            "**a)** Escrevendo $3k + 17 = 3(k + 2) + 11$, dividimos termo a termo por $k + 2$:\n"
            "$$E(k) = 3 + \\frac{11}{k + 2}.$$\n\n"
            "**b)** Para que $E(k)$ seja inteiro, $k + 2$ deve dividir $11$. Como $k \\ge 1$, temos $k + 2 \\ge 3$. "
            "Sendo $11$ um número primo, o único divisor positivo maior ou igual a $3$ é o próprio $11$:\n"
            "$$k + 2 = 11 \\implies k = 9, \\qquad E(9) = 3 + \\frac{11}{11} = 4.$$\n\n"
            "**Resposta:** a) $3 + \\dfrac{11}{k + 2}$; b) Apenas $k = 9$, resultando em $E(9) = 4$."
        ),
        "sols = [(k, (3*k + 17) // (k + 2)) for k in range(1, 100) if (3*k + 17) % (k + 2) == 0]\nRESULT = sols",
        "[(9, 4)]",
    )

    # 25 — 1999 2ª Fase Nível 3 Q01 — N3 — dissertativa — geometria — medio
    add_item(
        25,
        "obm:1999:2ª Fase:Nível 3:Q01",
        "geometria",
        "Nível 3",
        "dissertativa",
        "medio",
        "potencia_de_ponto_cordas_concorrentes_distancia_centro",
        "Cálculo do segmento MD em cordas concorrentes e da distância OM do ponto de interseção ao centro de um círculo de raio 10 cm",
        "AM·MB = CM·MD => 6·10 = 4·MD => MD = 15 cm (CD = 19 cm); potência interior R² - OM² = AM·MB => 100 - OM² = 60 => OM = 2√10 cm.",
        "Duas cordas AB e CD de uma circunferência de raio R = 10 cm cruzam-se internamente em M, com AM = 6, MB = 10 e CM = 4 cm.",
        "Comprimento de MD e CD, e distância exata OM entre o centro da circunferência e o ponto M.",
        "Estender o teorema das cordas à potência de ponto interior R² - OM² = AM·MB.",
        "Cordas concorrentes e potência de ponto interior",
        (
            "Dentro de um círculo centrado em $O$ com raio $R = 10\\,\\text{cm}$, duas cordas $AB$ e $CD$ "
            "se cruzam internamente no ponto $M$, gerando os segmentos $AM = 6\\,\\text{cm}$, "
            "$MB = 10\\,\\text{cm}$ e $CM = 4\\,\\text{cm}$.\n\n"
            "a) Aplicando a relação das cordas concorrentes, calcule $MD$ e a medida inteira da corda $CD$.\n"
            "b) Considerando o diâmetro que atravessa $M$, utilize a identidade $R^2 - OM^2 = AM \\cdot MB$ "
            "para obter a distância exata $OM$."
        ),
        "Em (a), iguale $AM \\cdot MB = CM \\cdot MD$. Em (b), o diâmetro passando por $M$ fica dividido em $(R - OM)$ e $(R + OM)$, cujo produto é $R^2 - OM^2$.",
        (
            "**a)** Pelo teorema das cordas, $AM \\cdot MB = CM \\cdot MD$:\n"
            "$$6 \\times 10 = 4 \\cdot MD \\implies MD = \\frac{60}{4} = 15\\,\\text{cm}.$$\n"
            "Logo, o comprimento total da corda é $CD = CM + MD = 4 + 15 = 19\\,\\text{cm}$.\n\n"
            "**b)** Aplicando a potência de ponto sobre o diâmetro que contém $M$:\n"
            "$$(R - OM)(R + OM) = R^2 - OM^2 = AM \\cdot MB \\implies 10^2 - OM^2 = 60 \\implies OM^2 = 40.$$\n"
            "Logo, $OM = \\sqrt{40} = 2\\sqrt{10}\\,\\text{cm}$.\n\n"
            "**Resposta:** a) $MD = 15\\,\\text{cm}$ e $CD = 19\\,\\text{cm}$; b) $OM = 2\\sqrt{10}\\,\\text{cm}$."
        ),
        "import sympy as sp\nmd = (6 * 10) // 4\ncd = 4 + md\nom = sp.sqrt(10**2 - 6*10)\nRESULT = (md, cd, str(om))",
        "(15, 19, '2*sqrt(10)')",
    )

    CARDS_PATH.write_text(
        json.dumps([c.model_dump() for c in cards], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    STAGING_JSON.write_text(
        json.dumps([c.model_dump() for c in candidates], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[OK] {BATCH_ID}: {len(candidates)} questões geradas (6 objetivas + 19 dissertativas).")


if __name__ == "__main__":
    main()
