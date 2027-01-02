"""Schemas Pydantic estritos 100% compatíveis com server/src/models/Question.ts
e server/src/lib/questionSchemas.ts, além dos contratos de Ficha Abstrata,
Auditoria Global e Checkpoint.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

QUESTION_OLYMPIAD_VALUES = (
    "mandacaru",
    "canguru",
    "obmep",
    "obm",
    "cactus",
    "omif",
    "oba",
    "enem",
    "vestibulares",
    "concursos",
    "geral",
)

OLYMPIAD_EXPANSION_SLUGS = (
    "mandacaru",
    "canguru",
    "obmep",
    "obm",
    "cactus",
    "omif",
    "oba",
)

QUESTION_DIFFICULTY_VALUES = ("facil", "medio", "dificil")
QUESTION_TYPE_VALUES = ("multipla_escolha", "dissertativa")

MATH_TOPICS = (
    "algebra",
    "geometria",
    "combinatoria",
    "teoria-dos-numeros",
    "logica",
    "probabilidade-estatistica",
)

OBA_TOPICS = (
    "astronomia-base",
    "astronomia-aprofundamento",
    "astronomia-ensino-medio",
    "astronautica-base",
    "astronautica-aprofundamento",
    "astronautica-ensino-medio",
)

ALL_VALID_TOPICS = MATH_TOPICS + OBA_TOPICS

OBA_SUBTOPICS = {
    "forma-e-atmosfera-da-terra",
    "rotacao-polos-equador-dia-noite",
    "translacao-ano-estacoes",
    "fases-da-lua-meses-eclipses",
    "sistema-solar-estrelas-galaxias-constelacoes",
    "coordenadas-solsticios-equinocios-mares",
    "origem-astronomia-e-universo",
    "elementos-quimicos-fenomenos",
    "leis-de-kepler",
    "gravitacao-forca-peso",
    "brilho-fluxo-magnitude-luminosidade",
    "unidades-de-distancia",
    "lei-de-hubble",
    "ondas-espectro-eletromagnetico-doppler",
    "calor-magnetismo-manchas-solares",
    "evolucao-estelar-estagios-finais",
    "origem-sistema-solar-universo",
    "foguetes-sondas-satelites",
    "conquista-espaco-exploracao-marte",
    "programa-espacial-brasileiro",
    "efeito-estufa-camada-ozonio",
    "corpo-humano-no-espaco",
    "foguetes-historicos-e-atuais",
    "corrida-espacial-guerra-fria",
    "comunicacao-de-astronautas",
    "velocidades-espaciais-escape",
    "tipos-de-orbita-controle-orbital",
    "reentrada-atmosferica",
    "proporcao-combustivel-propelente",
    "satelites-iss-telescopios-espaciais",
}

SAFE_LOCAL_FIGURE_RE = re.compile(
    r"^/figures/[a-zA-Z0-9._/-]+\.(svg|png|jpg|jpeg|webp)$", re.IGNORECASE
)
DANGEROUS_HTML_RE = re.compile(
    r"<\s*/?\s*(script|style|iframe|object|embed|svg|math|img|div|span|p|br|table|a)\b",
    re.IGNORECASE,
)


def is_safe_figure_url(raw: str) -> bool:
    value = raw.strip()
    if not value:
        return False
    if value.startswith("/figures/"):
        if ".." in value or "\\" in value or " " in value:
            return False
        return bool(SAFE_LOCAL_FIGURE_RE.match(value))
    return value.startswith("https://") and len(value) <= 1000


class QuestionOption(BaseModel):
    model_config = ConfigDict(extra="forbid")

    label: str = Field(..., min_length=1, max_length=4)
    text: str = Field(..., min_length=1, max_length=1000)

    @field_validator("label")
    @classmethod
    def normalize_label(cls, v: str) -> str:
        return v.strip().upper()

    @field_validator("text")
    @classmethod
    def clean_text(cls, v: str) -> str:
        cleaned = v.strip()
        if DANGEROUS_HTML_RE.search(cleaned):
            raise ValueError("Texto da alternativa contém tag HTML proibida.")
        return cleaned


class QuestionFigure(BaseModel):
    model_config = ConfigDict(extra="forbid")

    url: str = Field(..., min_length=1, max_length=1000)
    alt: str = Field(..., min_length=3, max_length=240)
    caption: str = Field(default="", max_length=240)

    @field_validator("url")
    @classmethod
    def validate_url(cls, v: str) -> str:
        cleaned = v.strip()
        if not is_safe_figure_url(cleaned):
            raise ValueError(
                "URL de figura inválida: use /figures/...(svg|png|jpg|jpeg|webp) ou https://..."
            )
        return cleaned

    @field_validator("alt", "caption")
    @classmethod
    def trim_strings(cls, v: str) -> str:
        return v.strip()


class AuthorQuestionPayload(BaseModel):
    """Espelha exatamente o schema público da coleção `questions` no MongoDB."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(..., min_length=3, max_length=140)
    statement: str = Field(..., min_length=10, max_length=10000)
    olympiad: Literal[
        "mandacaru",
        "canguru",
        "obmep",
        "obm",
        "cactus",
        "omif",
        "oba",
        "enem",
        "vestibulares",
        "concursos",
        "geral",
    ]
    level: str = Field(..., min_length=1, max_length=60)
    topic: str = Field(..., min_length=2, max_length=80)
    subtopic: str = Field(default="", max_length=80)
    competency: str = Field(default="", max_length=20)
    difficulty: Literal["facil", "medio", "dificil"] = "medio"
    type: Literal["multipla_escolha", "dissertativa"] = "multipla_escolha"
    options: list[QuestionOption] = Field(default_factory=list, max_length=10)
    correctOption: str = Field(default="", max_length=4)
    hint: str = Field(..., min_length=10, max_length=2000)
    authorSolution: str = Field(..., min_length=20, max_length=15000)
    figure: Optional[QuestionFigure] = None
    isOriginal: Literal[True] = True
    sourceNote: str = Field(default="Questão autoral PreparOlímpia.", max_length=240)
    published: bool = False

    @field_validator("title", "statement", "hint", "authorSolution", "sourceNote")
    @classmethod
    def validate_no_html(cls, v: str) -> str:
        cleaned = v.strip()
        if DANGEROUS_HTML_RE.search(cleaned):
            raise ValueError("Campo contém tag HTML/SVG proibida pelo sanitizador.")
        return cleaned

    @field_validator("subtopic")
    @classmethod
    def normalize_subtopic(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("competency")
    @classmethod
    def normalize_competency(cls, v: str) -> str:
        return v.strip().upper()

    @field_validator("correctOption")
    @classmethod
    def normalize_correct(cls, v: str) -> str:
        return v.strip().upper()

    @model_validator(mode="after")
    def validate_cross_fields(self) -> "AuthorQuestionPayload":
        if self.olympiad == "oba":
            if self.topic not in OBA_TOPICS:
                raise ValueError(f"Tópico inválido para OBA: {self.topic}")
            if self.subtopic and self.subtopic not in OBA_SUBTOPICS:
                raise ValueError(f"Subtópico inválido para OBA: {self.subtopic}")
        elif self.olympiad in ("mandacaru", "canguru", "obmep", "obm", "cactus", "omif"):
            if self.topic not in MATH_TOPICS:
                raise ValueError(f"Tópico inválido para olimpíada de Matemática: {self.topic}")

        if self.type == "multipla_escolha":
            if len(self.options) < 2:
                raise ValueError("Questão de múltipla escolha exige ao menos 2 alternativas.")
            labels = [o.label for o in self.options]
            if len(set(labels)) != len(labels):
                raise ValueError("Rótulos de alternativas duplicados.")
            texts = [o.text.strip().lower() for o in self.options]
            if len(set(texts)) != len(texts):
                raise ValueError("Existem alternativas com texto idêntico.")
            if not self.correctOption or self.correctOption not in labels:
                raise ValueError("correctOption deve corresponder a uma alternativa válida.")
        else:
            if len(self.options) != 0:
                raise ValueError("Questão dissertativa deve ter options=[].")
            if self.correctOption != "":
                raise ValueError("Questão dissertativa deve ter correctOption=''.")

        return self


class AbstractCard(BaseModel):
    """Ficha Abstrata da Barreira Sala Limpa — zero trechos/cenários da questão oficial."""

    model_config = ConfigDict(extra="forbid")

    officialRefId: str
    olympiad: Literal["mandacaru", "canguru", "obmep", "obm", "cactus", "omif", "oba"]
    area: Literal["matematica", "astronomia", "astronautica"]
    targetLevel: str
    targetPhase: str
    targetType: Literal["multipla_escolha", "dissertativa"]
    topic: str
    subtopic: str = ""
    difficulty: Literal["facil", "medio", "dificil"]
    coreSkill: str = Field(..., min_length=10, max_length=300)
    mathematicalOrScientificMechanism: str = Field(..., min_length=10, max_length=500)
    givenStructure: str = Field(..., min_length=5, max_length=300)
    askedStructure: str = Field(..., min_length=5, max_length=300)
    inversionDirective: str = Field(..., min_length=5, max_length=300)
    requiresFigure: bool = False
    figureArchetype: str = ""
    visualStyle: Literal["texto_puro", "ilustracao_contextualizada", "esquema_tecnico_formal"] = "texto_puro"
    abstractionProfile: str = ""
    sourceKind: Literal["pdf_extracted", "metadata_only"] = "metadata_only"
    createdAt: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class CollisionDetail(BaseModel):
    collisionId: str
    source: Literal["official_pdf", "official_tag", "author_mongo", "author_staging"]
    olympiad: str
    metric: str
    score: float
    threshold: float
    snippet: str = ""


class AuditResult(BaseModel):
    candidateId: str
    officialRefId: str
    olympiad: str
    passed: bool
    maxOfficialWordCosine: float = 0.0
    maxOfficialCharCosine: float = 0.0
    maxOfficial5GramMatches: int = 0
    maxOfficial5GramJaccard: float = 0.0
    maxOfficialPartialRatio: float = 0.0
    maxOfficialTokenSetRatio: float = 0.0
    closestOfficialId: str = ""
    maxAuthorWordCosine: float = 0.0
    maxAuthorCharCosine: float = 0.0
    maxAuthor5GramMatches: int = 0
    maxAuthorTokenSetRatio: float = 0.0
    closestAuthorId: str = ""
    collisions: list[CollisionDetail] = Field(default_factory=list)
    checkedOfficialDocs: int = 0
    checkedAuthorDocs: int = 0
    auditedAt: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


class StagedCandidate(BaseModel):
    """Envelope de staging contendo a questão pura + metadados de prova/auditoria."""

    candidateId: str
    officialRefId: str
    batchId: str
    contextDomain: str
    contextScenario: str
    question: AuthorQuestionPayload
    proofCode: str = ""
    proofExpectedAnswer: str = ""
    figureSpec: Optional[dict] = None
    validationStatus: Literal["pending", "passed", "failed"] = "pending"
    validationNotes: list[str] = Field(default_factory=list)
    visualQaStatus: Literal["not_applicable", "pending", "passed", "failed"] = "not_applicable"
    visualQaNotes: list[str] = Field(default_factory=list)
    auditStatus: Literal["pending", "passed", "blocked"] = "pending"
    auditResult: Optional[AuditResult] = None
    createdAt: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
