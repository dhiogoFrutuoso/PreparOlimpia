import { useCallback, useEffect, useMemo, useState, type FormEvent } from "react";
import { LuPencil, LuPlus, LuTrash2, LuX } from "react-icons/lu";
import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
import { matchesSearchTokens, tokenizeSearchQuery } from "../../lib/searchFilter";
import { ListSearchBar } from "../common/ListSearchBar";
import { LoadMoreFooter } from "../common/LoadMoreFooter";

const PAGE_STEP = 10;
import type {
  ExamArea,
  ExamQuestionTagItem,
  ExamTopicSlug,
  PastExamItem,
  PastExamOlympiadSlug,
  QuestionDifficulty,
} from "../../types";

interface AdminArchiveTabProps {
  onDataChange: () => Promise<void> | void;
}

const ALL_OLYMPIADS: PastExamOlympiadSlug[] = [
  "mandacaru",
  "canguru",
  "obmep",
  "obm",
  "cactus",
  "omif",
  "oba",
  "obafog",
];

const ALL_TOPICS = [
  ...MATEMATICA_TOPICOS.map((t) => ({ slug: t.slug as ExamTopicSlug, label: t.label })),
  ...OBA_TOPICOS.map((t) => ({ slug: t.slug as ExamTopicSlug, label: t.shortLabel })),
];

export function AdminArchiveTab({ onDataChange }: AdminArchiveTabProps) {
  const [subTab, setSubTab] = useState<"exams" | "tags">("exams");
  const [olympiadFilter, setOlympiadFilter] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);
  const [exams, setExams] = useState<PastExamItem[]>([]);
  const [tags, setTags] = useState<ExamQuestionTagItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  // Estado do editor de PastExam
  const [examFormOpen, setExamFormOpen] = useState(false);
  const [editingExamId, setEditingExamId] = useState<string | null>(null);
  const [examForm, setExamForm] = useState({
    olympiad: "obmep" as PastExamOlympiadSlug,
    year: 2025,
    edition: "",
    phase: "1ª Fase",
    level: "Nível 2",
    variant: "",
    examPdfUrl: "",
    answerKeyUrl: "",
    solutionUrl: "",
    officialPortalUrl: "",
    published: true,
  });

  // Estado do editor de ExamQuestionTag
  const [tagFormOpen, setTagFormOpen] = useState(false);
  const [editingTagId, setEditingTagId] = useState<string | null>(null);
  const [tagForm, setTagForm] = useState({
    area: "matematica" as ExamArea,
    olympiad: "obmep" as PastExamOlympiadSlug,
    year: 2025,
    phase: "1ª Fase",
    level: "Nível 2",
    questionNumber: 1,
    title: "",
    summary: "",
    topic: "algebra" as ExamTopicSlug,
    subtopicsText: "",
    difficulty: "medio" as QuestionDifficulty,
    examPdfUrl: "",
    answerKeyUrl: "",
    solutionUrl: "",
    officialPortalUrl: "",
    published: true,
  });

  const loadData = useCallback(async () => {
    setLoading(true);
    try {
      const params: Record<string, string> = { limit: "100" };
      if (olympiadFilter) params.olympiad = olympiadFilter;
      if (subTab === "exams") {
        const res = await api.adminListPastExams(params);
        setExams(res.items);
      } else {
        const res = await api.adminListExamTags(params);
        setTags(res.items);
      }
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Erro ao carregar acervo.");
    } finally {
      setLoading(false);
    }
  }, [subTab, olympiadFilter]);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
    void loadData();
  }, [loadData]);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
  }, [searchQuery, subTab]);

  const filteredExams = useMemo(() => {
    const tokens = tokenizeSearchQuery(searchQuery);
    if (tokens.length === 0) return exams;
    return exams.filter((e) =>
      matchesSearchTokens(tokens, [
        e.olympiad,
        e.year,
        e.edition,
        e.phase,
        e.level,
        e.variant,
      ])
    );
  }, [exams, searchQuery]);

  const filteredTags = useMemo(() => {
    const tokens = tokenizeSearchQuery(searchQuery);
    if (tokens.length === 0) return tags;
    return tags.filter((t) =>
      matchesSearchTokens(
        tokens,
        [
          t.olympiad,
          t.year,
          t.phase,
          t.level,
          t.topic,
          t.title,
          t.summary,
          `q${t.questionNumber}`,
          ...(t.subtopics || []),
        ],
        t.questionNumber
      )
    );
  }, [tags, searchQuery]);

  async function handleSaveExam(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);
    try {
      const payload = {
        ...examForm,
        year: Number(examForm.year),
      };
      if (editingExamId) {
        await api.adminUpdatePastExam(editingExamId, payload);
        setFeedback("Prova oficial atualizada.");
      } else {
        await api.adminCreatePastExam(payload);
        setFeedback("Prova oficial cadastrada.");
      }
      setExamFormOpen(false);
      await loadData();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Falha ao salvar prova.");
    }
  }

  async function handleDeleteExam(item: PastExamItem) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminDeletePastExam(item._id);
      setFeedback("Prova removida do catálogo.");
      await loadData();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Falha ao remover prova.");
    }
  }

  async function handleSaveTag(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);
    try {
      const subtopics = tagForm.subtopicsText
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);
      const payload = {
        area: tagForm.area,
        olympiad: tagForm.olympiad,
        year: Number(tagForm.year),
        phase: tagForm.phase.trim(),
        level: tagForm.level.trim(),
        questionNumber: Number(tagForm.questionNumber),
        title: tagForm.title.trim(),
        summary: tagForm.summary.trim(),
        topic: tagForm.topic,
        subtopics,
        difficulty: tagForm.difficulty,
        examPdfUrl: tagForm.examPdfUrl.trim(),
        answerKeyUrl: tagForm.answerKeyUrl.trim(),
        solutionUrl: tagForm.solutionUrl.trim(),
        officialPortalUrl: tagForm.officialPortalUrl.trim(),
        published: tagForm.published,
      };
      if (editingTagId) {
        await api.adminUpdateExamTag(editingTagId, payload);
        setFeedback("Mapeamento atualizado.");
      } else {
        await api.adminCreateExamTag(payload);
        setFeedback("Mapeamento criado.");
      }
      setTagFormOpen(false);
      await loadData();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Falha ao salvar mapeamento.");
    }
  }

  async function handleDeleteTag(item: ExamQuestionTagItem) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminDeleteExamTag(item._id);
      setFeedback("Mapeamento removido.");
      await loadData();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Falha ao remover mapeamento.");
    }
  }

  return (
    <div className="admin-section">
      <div className="admin-toolbar">
        <div className="admin-filters-inline">
          <div className="admin-subtabs" role="tablist" aria-label="Tipo de registro">
            <button
              type="button"
              role="tab"
              aria-selected={subTab === "exams"}
              className={`admin-subtab-btn${subTab === "exams" ? " active" : ""}`}
              onClick={() => {
                setSubTab("exams");
                setTagFormOpen(false);
              }}
            >
              Provas (PastExam)
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={subTab === "tags"}
              className={`admin-subtab-btn${subTab === "tags" ? " active" : ""}`}
              onClick={() => {
                setSubTab("tags");
                setExamFormOpen(false);
              }}
            >
              Tags (ExamQuestionTag)
            </button>
          </div>

          <div className="form-field">
            <label htmlFor="admin-archive-olympiad">Olimpíada</label>
            <select
              id="admin-archive-olympiad"
              value={olympiadFilter}
              onChange={(e) => setOlympiadFilter(e.target.value)}
            >
              <option value="">Todas</option>
              {ALL_OLYMPIADS.map((slug) => (
                <option key={slug} value={slug}>
                  {slug.toUpperCase()}
                </option>
              ))}
            </select>
          </div>
        </div>

        <button
          type="button"
          className="btn-gold"
          onClick={() => {
            setFeedback("");
            setIsError(false);
            if (subTab === "exams") {
              setEditingExamId(null);
              setExamForm({
                olympiad: "obmep",
                year: new Date().getFullYear(),
                edition: "",
                phase: "1ª Fase",
                level: "Nível 2",
                variant: "",
                examPdfUrl: "",
                answerKeyUrl: "",
                solutionUrl: "",
                officialPortalUrl: "",
                published: true,
              });
              setExamFormOpen(true);
            } else {
              setEditingTagId(null);
              setTagForm({
                area: "matematica",
                olympiad: "obmep",
                year: new Date().getFullYear(),
                phase: "1ª Fase",
                level: "Nível 2",
                questionNumber: 1,
                title: "",
                summary: "",
                topic: "algebra",
                subtopicsText: "",
                difficulty: "medio",
                examPdfUrl: "",
                answerKeyUrl: "",
                solutionUrl: "",
                officialPortalUrl: "",
                published: true,
              });
              setTagFormOpen(true);
            }
          }}
        >
          <LuPlus className="inline-icon" aria-hidden="true" />
          <span>{subTab === "exams" ? "Nova prova" : "Nova tag"}</span>
        </button>
      </div>

      {feedback && (
        <p className={`profile-feedback ${isError ? "is-error" : "is-ok"}`} role="status">
          {feedback}
        </p>
      )}

      {examFormOpen && subTab === "exams" && (
        <div className="paper-band admin-editor-band">
          <div className="admin-editor-head">
            <h2>{editingExamId ? "Editar prova oficial" : "Nova prova oficial"}</h2>
            <button
              type="button"
              className="admin-icon-close"
              aria-label="Fechar formulário de prova"
              onClick={() => setExamFormOpen(false)}
            >
              <LuX aria-hidden="true" />
            </button>
          </div>
          <form className="admin-form" onSubmit={handleSaveExam}>
            <div className="admin-form-grid-4">
              <div className="profile-field">
                <label htmlFor="ex-olympiad">Olimpíada</label>
                <select
                  id="ex-olympiad"
                  value={examForm.olympiad}
                  onChange={(e) =>
                    setExamForm((p) => ({
                      ...p,
                      olympiad: e.target.value as PastExamOlympiadSlug,
                    }))
                  }
                >
                  {ALL_OLYMPIADS.map((slug) => (
                    <option key={slug} value={slug}>
                      {slug.toUpperCase()}
                    </option>
                  ))}
                </select>
              </div>
              <div className="profile-field">
                <label htmlFor="ex-year">Ano</label>
                <input
                  id="ex-year"
                  type="number"
                  min={1979}
                  max={2100}
                  value={examForm.year}
                  onChange={(e) =>
                    setExamForm((p) => ({ ...p, year: Number(e.target.value) }))
                  }
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="ex-phase">Fase</label>
                <input
                  id="ex-phase"
                  type="text"
                  value={examForm.phase}
                  onChange={(e) => setExamForm((p) => ({ ...p, phase: e.target.value }))}
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="ex-level">Nível</label>
                <input
                  id="ex-level"
                  type="text"
                  value={examForm.level}
                  onChange={(e) => setExamForm((p) => ({ ...p, level: e.target.value }))}
                  required
                />
              </div>
            </div>

            <div className="admin-form-grid-2">
              <div className="profile-field">
                <label htmlFor="ex-pdf">URL da Prova (PDF)</label>
                <input
                  id="ex-pdf"
                  type="url"
                  value={examForm.examPdfUrl}
                  onChange={(e) =>
                    setExamForm((p) => ({ ...p, examPdfUrl: e.target.value }))
                  }
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="ex-portal">Portal oficial</label>
                <input
                  id="ex-portal"
                  type="url"
                  value={examForm.officialPortalUrl}
                  onChange={(e) =>
                    setExamForm((p) => ({ ...p, officialPortalUrl: e.target.value }))
                  }
                  required
                />
              </div>
            </div>

            <div className="admin-form-grid-2">
              <div className="profile-field">
                <label htmlFor="ex-key">URL do Gabarito (opcional)</label>
                <input
                  id="ex-key"
                  type="url"
                  value={examForm.answerKeyUrl}
                  onChange={(e) =>
                    setExamForm((p) => ({ ...p, answerKeyUrl: e.target.value }))
                  }
                />
              </div>
              <div className="profile-field">
                <label htmlFor="ex-sol">URL da Resolução (opcional)</label>
                <input
                  id="ex-sol"
                  type="url"
                  value={examForm.solutionUrl}
                  onChange={(e) =>
                    setExamForm((p) => ({ ...p, solutionUrl: e.target.value }))
                  }
                />
              </div>
            </div>

            <label className="admin-checkbox-row" htmlFor="ex-published">
              <input
                id="ex-published"
                type="checkbox"
                checked={examForm.published}
                onChange={(e) =>
                  setExamForm((p) => ({ ...p, published: e.target.checked }))
                }
              />
              <span>Publicada</span>
            </label>

            <div className="profile-form-actions">
              <button type="submit" className="btn-gold">
                Salvar prova
              </button>
              <button
                type="button"
                className="paper-action-link"
                onClick={() => setExamFormOpen(false)}
              >
                Cancelar
              </button>
            </div>
          </form>
        </div>
      )}

      {tagFormOpen && subTab === "tags" && (
        <div className="paper-band admin-editor-band">
          <div className="admin-editor-head">
            <h2>{editingTagId ? "Editar questão mapeada" : "Nova questão mapeada"}</h2>
            <button
              type="button"
              className="admin-icon-close"
              aria-label="Fechar formulário de tag"
              onClick={() => setTagFormOpen(false)}
            >
              <LuX aria-hidden="true" />
            </button>
          </div>
          <form className="admin-form" onSubmit={handleSaveTag}>
            <div className="admin-form-grid-4">
              <div className="profile-field">
                <label htmlFor="tg-area">Área</label>
                <select
                  id="tg-area"
                  value={tagForm.area}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, area: e.target.value as ExamArea }))
                  }
                >
                  <option value="matematica">Matemática</option>
                  <option value="astronomia">Astronomia</option>
                  <option value="astronautica">Astronáutica</option>
                </select>
              </div>
              <div className="profile-field">
                <label htmlFor="tg-olympiad">Olimpíada</label>
                <select
                  id="tg-olympiad"
                  value={tagForm.olympiad}
                  onChange={(e) =>
                    setTagForm((p) => ({
                      ...p,
                      olympiad: e.target.value as PastExamOlympiadSlug,
                    }))
                  }
                >
                  {ALL_OLYMPIADS.map((slug) => (
                    <option key={slug} value={slug}>
                      {slug.toUpperCase()}
                    </option>
                  ))}
                </select>
              </div>
              <div className="profile-field">
                <label htmlFor="tg-year">Ano</label>
                <input
                  id="tg-year"
                  type="number"
                  min={1979}
                  max={2100}
                  value={tagForm.year}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, year: Number(e.target.value) }))
                  }
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="tg-num">Nº questão</label>
                <input
                  id="tg-num"
                  type="number"
                  min={1}
                  max={100}
                  value={tagForm.questionNumber}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, questionNumber: Number(e.target.value) }))
                  }
                  required
                />
              </div>
            </div>

            <div className="admin-form-grid-4">
              <div className="profile-field">
                <label htmlFor="tg-phase">Fase</label>
                <input
                  id="tg-phase"
                  type="text"
                  value={tagForm.phase}
                  onChange={(e) => setTagForm((p) => ({ ...p, phase: e.target.value }))}
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="tg-level">Nível</label>
                <input
                  id="tg-level"
                  type="text"
                  value={tagForm.level}
                  onChange={(e) => setTagForm((p) => ({ ...p, level: e.target.value }))}
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="tg-topic">Tópico</label>
                <select
                  id="tg-topic"
                  value={tagForm.topic}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, topic: e.target.value as ExamTopicSlug }))
                  }
                >
                  {ALL_TOPICS.map((t) => (
                    <option key={t.slug} value={t.slug}>
                      {t.label}
                    </option>
                  ))}
                </select>
              </div>
              <div className="profile-field">
                <label htmlFor="tg-diff">Dificuldade</label>
                <select
                  id="tg-diff"
                  value={tagForm.difficulty}
                  onChange={(e) =>
                    setTagForm((p) => ({
                      ...p,
                      difficulty: e.target.value as QuestionDifficulty,
                    }))
                  }
                >
                  <option value="facil">Fácil</option>
                  <option value="medio">Média</option>
                  <option value="dificil">Difícil</option>
                </select>
              </div>
            </div>

            <div className="profile-field">
              <label htmlFor="tg-title">Título / descrição curta</label>
              <input
                id="tg-title"
                type="text"
                value={tagForm.title}
                onChange={(e) => setTagForm((p) => ({ ...p, title: e.target.value }))}
                minLength={3}
                maxLength={160}
                required
              />
            </div>

            <div className="profile-field">
              <label htmlFor="tg-subtopics">Subtópicos (separados por vírgula)</label>
              <input
                id="tg-subtopics"
                type="text"
                value={tagForm.subtopicsText}
                onChange={(e) =>
                  setTagForm((p) => ({ ...p, subtopicsText: e.target.value }))
                }
                placeholder="ex: leis-de-kepler, gravitação"
              />
            </div>

            <div className="admin-form-grid-2">
              <div className="profile-field">
                <label htmlFor="tg-pdf">URL oficial da prova (PDF)</label>
                <input
                  id="tg-pdf"
                  type="url"
                  value={tagForm.examPdfUrl}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, examPdfUrl: e.target.value }))
                  }
                  required
                />
              </div>
              <div className="profile-field">
                <label htmlFor="tg-portal">Portal oficial (opcional)</label>
                <input
                  id="tg-portal"
                  type="url"
                  value={tagForm.officialPortalUrl}
                  onChange={(e) =>
                    setTagForm((p) => ({ ...p, officialPortalUrl: e.target.value }))
                  }
                />
              </div>
            </div>

            <label className="admin-checkbox-row" htmlFor="tg-published">
              <input
                id="tg-published"
                type="checkbox"
                checked={tagForm.published}
                onChange={(e) =>
                  setTagForm((p) => ({ ...p, published: e.target.checked }))
                }
              />
              <span>Publicada</span>
            </label>

            <div className="profile-form-actions">
              <button type="submit" className="btn-gold">
                Salvar tag
              </button>
              <button
                type="button"
                className="paper-action-link"
                onClick={() => setTagFormOpen(false)}
              >
                Cancelar
              </button>
            </div>
          </form>
        </div>
      )}

      {loading ? (
        <div className="state-band">
          <p>Carregando acervo...</p>
        </div>
      ) : subTab === "exams" ? (
        <>
          <ListSearchBar
            id="admin-archive-exams-search"
            label="Pesquisar provas no acervo"
            placeholder="Pesquisar por olimpíada, ano, fase ou nível..."
            value={searchQuery}
            onChange={setSearchQuery}
          />
          <div className="admin-list">
            {filteredExams.length === 0 ? (
              <div className="state-band">
                <p>Nenhuma prova cadastrada.</p>
              </div>
            ) : (
              filteredExams.slice(0, visibleCount).map((exam) => (
              <article key={exam._id} className="admin-list-row">
                <div className="admin-list-main">
                  <div className="admin-row-meta">
                    <span className="admin-row-badge">{exam.olympiad.toUpperCase()}</span>
                    <span>{exam.year}</span>
                    <span>{exam.phase}</span>
                    <span>{exam.level}</span>
                    <span
                      className={`admin-status-tag ${
                        exam.published === false ? "is-draft" : "is-published"
                      }`}
                    >
                      {exam.published === false ? "Oculta" : "Publicada"}
                    </span>
                  </div>
                  <h3>
                    {exam.olympiad.toUpperCase()} {exam.year} — {exam.phase} ({exam.level})
                  </h3>
                </div>
                <div className="admin-row-actions">
                  <button
                    type="button"
                    className="btn-admin-action"
                    onClick={() => {
                      setEditingExamId(exam._id);
                      setExamForm({
                        olympiad: exam.olympiad,
                        year: exam.year,
                        edition: exam.edition || "",
                        phase: exam.phase,
                        level: exam.level,
                        variant: exam.variant || "",
                        examPdfUrl: exam.examPdfUrl,
                        answerKeyUrl: exam.answerKeyUrl || "",
                        solutionUrl: exam.solutionUrl || "",
                        officialPortalUrl: exam.officialPortalUrl,
                        published: exam.published !== false,
                      });
                      setExamFormOpen(true);
                    }}
                  >
                    <LuPencil className="inline-icon" aria-hidden="true" />
                    <span>Editar</span>
                  </button>
                  <button
                    type="button"
                    className="btn-admin-action is-danger"
                    onClick={() => {
                      void handleDeleteExam(exam);
                    }}
                  >
                    <LuTrash2 className="inline-icon" aria-hidden="true" />
                    <span>Remover</span>
                  </button>
                </div>
              </article>
            ))
          )}
          </div>
          <LoadMoreFooter
            shownCount={Math.min(visibleCount, filteredExams.length)}
            totalCount={filteredExams.length}
            itemLabelSingular="prova"
            itemLabelPlural="provas"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </>
      ) : (
        <>
          <ListSearchBar
            id="admin-archive-tags-search"
            label="Pesquisar questões mapeadas"
            placeholder="Pesquisar por título, tema, olimpíada, ano ou nº da questão..."
            value={searchQuery}
            onChange={setSearchQuery}
          />
          <div className="admin-list">
            {filteredTags.length === 0 ? (
              <div className="state-band">
                <p>Nenhuma questão mapeada encontrada.</p>
              </div>
            ) : (
              filteredTags.slice(0, visibleCount).map((tag) => (
              <article key={tag._id} className="admin-list-row">
                <div className="admin-list-main">
                  <div className="admin-row-meta">
                    <span className="admin-row-badge">{tag.olympiad.toUpperCase()}</span>
                    <span>{tag.year}</span>
                    <span>Q{tag.questionNumber}</span>
                    <span>{tag.topic}</span>
                  </div>
                  <h3>{tag.title}</h3>
                </div>
                <div className="admin-row-actions">
                  <button
                    type="button"
                    className="btn-admin-action"
                    onClick={() => {
                      setEditingTagId(tag._id);
                      setTagForm({
                        area: tag.area || "matematica",
                        olympiad: tag.olympiad,
                        year: tag.year,
                        phase: tag.phase,
                        level: tag.level,
                        questionNumber: tag.questionNumber,
                        title: tag.title,
                        summary: tag.summary || "",
                        topic: tag.topic,
                        subtopicsText: (tag.subtopics || []).join(", "),
                        difficulty: tag.difficulty,
                        examPdfUrl: tag.examPdfUrl,
                        answerKeyUrl: tag.answerKeyUrl || "",
                        solutionUrl: tag.solutionUrl || "",
                        officialPortalUrl: tag.officialPortalUrl || "",
                        published: tag.published !== false,
                      });
                      setTagFormOpen(true);
                    }}
                  >
                    <LuPencil className="inline-icon" aria-hidden="true" />
                    <span>Editar</span>
                  </button>
                  <button
                    type="button"
                    className="btn-admin-action is-danger"
                    onClick={() => {
                      void handleDeleteTag(tag);
                    }}
                  >
                    <LuTrash2 className="inline-icon" aria-hidden="true" />
                    <span>Remover</span>
                  </button>
                </div>
              </article>
            ))
          )}
          </div>
          <LoadMoreFooter
            shownCount={Math.min(visibleCount, filteredTags.length)}
            totalCount={filteredTags.length}
            itemLabelSingular="questão mapeada"
            itemLabelPlural="questões mapeadas"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </>
      )}
    </div>
  );
}
