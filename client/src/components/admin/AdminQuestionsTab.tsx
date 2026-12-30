import { useCallback, useEffect, useState, type ChangeEvent, type FormEvent } from "react";
import {
  LuEye,
  LuEyeOff,
  LuImage,
  LuPencil,
  LuPlus,
  LuRotateCcw,
  LuTrash2,
  LuUpload,
  LuX,
} from "react-icons/lu";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
import type {
  AdminQuestionPayload,
  QuestionDifficulty,
  QuestionItem,
  QuestionOption,
} from "../../types";
import { MathText } from "../common/MathText";
import { LoadMoreFooter } from "../common/LoadMoreFooter";

const PAGE_STEP = 10;

interface AdminQuestionsTabProps {
  cloudinaryConfigured: boolean;
  onDataChange: () => Promise<void> | void;
}

const OLYMPIAD_OPTIONS = [
  { value: "mandacaru", label: "Mandacaru" },
  { value: "canguru", label: "Canguru" },
  { value: "obmep", label: "OBMEP" },
  { value: "obm", label: "OBM" },
  { value: "cactus", label: "Cactus" },
  { value: "omif", label: "OMIF" },
  { value: "oba", label: "OBA (Astronomia)" },
  { value: "enem", label: "ENEM" },
  { value: "vestibulares", label: "Vestibulares" },
  { value: "concursos", label: "Concursos" },
  { value: "geral", label: "Geral" },
] as const;

type AuthorOlympiad = (typeof OLYMPIAD_OPTIONS)[number]["value"];

const DEFAULT_OPTIONS: QuestionOption[] = [
  { label: "A", text: "" },
  { label: "B", text: "" },
  { label: "C", text: "" },
  { label: "D", text: "" },
  { label: "E", text: "" },
];

interface QuestionFormState {
  title: string;
  statement: string;
  olympiad: AuthorOlympiad;
  level: string;
  topic: string;
  difficulty: QuestionDifficulty;
  type: "multipla_escolha" | "dissertativa";
  options: QuestionOption[];
  correctOption: string;
  hint: string;
  authorSolution: string;
  figureUrl: string;
  figureAlt: string;
  figureCaption: string;
  sourceNote: string;
  published: boolean;
}

function emptyForm(): QuestionFormState {
  return {
    title: "",
    statement: "",
    olympiad: "obmep",
    level: "Nível 2",
    topic: "algebra",
    difficulty: "medio",
    type: "multipla_escolha",
    options: DEFAULT_OPTIONS.map((o) => ({ ...o })),
    correctOption: "A",
    hint: "",
    authorSolution: "",
    figureUrl: "",
    figureAlt: "",
    figureCaption: "",
    sourceNote: "Questão autoral PreparOlímpia.",
    published: false,
  };
}

function fromQuestion(q: QuestionItem): QuestionFormState {
  const validOlympiad = OLYMPIAD_OPTIONS.some((o) => o.value === q.olympiad)
    ? (q.olympiad as AuthorOlympiad)
    : "geral";
  const opts =
    q.options && q.options.length > 0
      ? q.options.map((o) => ({ label: o.label, text: o.text }))
      : DEFAULT_OPTIONS.map((o) => ({ ...o }));
  return {
    title: q.title,
    statement: q.statement,
    olympiad: validOlympiad,
    level: q.level,
    topic: q.topic,
    difficulty: q.difficulty,
    type: q.type,
    options: opts,
    correctOption: q.correctOption || "",
    hint: q.hint || "",
    authorSolution: q.authorSolution || "",
    figureUrl: q.figure?.url || "",
    figureAlt: q.figure?.alt || "",
    figureCaption: q.figure?.caption || "",
    sourceNote: q.sourceNote || "Questão autoral PreparOlímpia.",
    published: Boolean(q.published),
  };
}

export function AdminQuestionsTab({
  cloudinaryConfigured,
  onDataChange,
}: AdminQuestionsTabProps) {
  const [items, setItems] = useState<QuestionItem[]>([]);
  const [total, setTotal] = useState(0);
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);
  const [statusFilter, setStatusFilter] = useState("all");
  const [olympiadFilter, setOlympiadFilter] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [feedback, setFeedback] = useState("");
  const [isError, setIsError] = useState(false);

  const [editorOpen, setEditorOpen] = useState(false);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [form, setForm] = useState<QuestionFormState>(emptyForm);
  const [saving, setSaving] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [showPreview, setShowPreview] = useState(true);

  const loadQuestions = useCallback(async () => {
    setLoading(true);
    try {
      const params: Record<string, string> = { limit: "50", status: statusFilter };
      if (olympiadFilter) params.olympiad = olympiadFilter;
      if (searchQuery.trim()) params.q = searchQuery.trim();
      const res = await api.adminListQuestions(params);
      setItems(res.items);
      setTotal(res.total);
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error ? err.message : "Erro ao carregar questões."
      );
    } finally {
      setLoading(false);
    }
  }, [statusFilter, olympiadFilter, searchQuery]);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
    void loadQuestions();
  }, [loadQuestions]);

  function openNew() {
    setEditingId(null);
    setForm(emptyForm());
    setFeedback("");
    setIsError(false);
    setEditorOpen(true);
  }

  function openEdit(q: QuestionItem) {
    setEditingId(q._id);
    setForm(fromQuestion(q));
    setFeedback("");
    setIsError(false);
    setEditorOpen(true);
  }

  function updateOption(index: number, value: string) {
    setForm((prev) => {
      const next = prev.options.map((opt, idx) =>
        idx === index ? { ...opt, text: value } : opt
      );
      return { ...prev, options: next };
    });
  }

  async function handleFileUpload(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;

    if (file.size > 2 * 1024 * 1024) {
      setIsError(true);
      setFeedback("A imagem precisa ter no máximo 2 MB.");
      return;
    }

    setUploading(true);
    setFeedback("");
    setIsError(false);

    try {
      const dataUri = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result || ""));
        reader.onerror = () => reject(new Error("Não foi possível ler o arquivo."));
        reader.readAsDataURL(file);
      });

      const uploaded = await api.adminUploadQuestionImage({
        dataUri,
        name: file.name.replace(/\.[^.]+$/, ""),
      });

      setForm((prev) => ({ ...prev, figureUrl: uploaded.url }));
      setIsError(false);
      setFeedback("Figura enviada com sucesso. Preencha o texto alternativo (alt).");
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error ? err.message : "Falha ao enviar a figura."
      );
    } finally {
      setUploading(false);
    }
  }

  async function handleSave(event: FormEvent) {
    event.preventDefault();
    setFeedback("");
    setIsError(false);

    const hasFigureUrl = form.figureUrl.trim().length > 0;
    if (hasFigureUrl && form.figureAlt.trim().length < 3) {
      setIsError(true);
      setFeedback(
        "Informe o texto alternativo (alt) descritivo para a figura antes de salvar."
      );
      return;
    }

    const filteredOptions =
      form.type === "multipla_escolha"
        ? form.options
            .map((opt) => ({
              label: opt.label.trim().toUpperCase(),
              text: opt.text.trim(),
            }))
            .filter((opt) => opt.text.length > 0)
        : [];

    if (form.type === "multipla_escolha" && filteredOptions.length < 2) {
      setIsError(true);
      setFeedback("Preencha pelo menos 2 alternativas para questões objetivas.");
      return;
    }

    const payload: AdminQuestionPayload = {
      title: form.title.trim(),
      statement: form.statement.trim(),
      olympiad: form.olympiad,
      level: form.level.trim(),
      topic: form.topic.trim(),
      difficulty: form.difficulty,
      type: form.type,
      options: filteredOptions,
      correctOption:
        form.type === "multipla_escolha" ? form.correctOption.trim().toUpperCase() : "",
      hint: form.hint.trim(),
      authorSolution: form.authorSolution.trim(),
      figure: hasFigureUrl
        ? {
            url: form.figureUrl.trim(),
            alt: form.figureAlt.trim(),
            caption: form.figureCaption.trim(),
          }
        : null,
      isOriginal: true,
      sourceNote: form.sourceNote.trim() || "Questão autoral PreparOlímpia.",
      published: form.published,
    };

    setSaving(true);
    try {
      if (editingId) {
        await api.adminUpdateQuestion(editingId, payload);
        setFeedback("Questão atualizada com sucesso.");
      } else {
        await api.adminCreateQuestion(payload);
        setFeedback("Questão criada com sucesso.");
      }
      setIsError(false);
      setEditorOpen(false);
      await loadQuestions();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(
        err instanceof Error ? err.message : "Não foi possível salvar a questão."
      );
    } finally {
      setSaving(false);
    }
  }

  async function handleTogglePublish(q: QuestionItem) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminUpdateQuestion(q._id, {
        published: !q.published,
        ...(q.deletedAt ? { restore: true } : {}),
      });
      await loadQuestions();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Erro ao atualizar status.");
    }
  }

  async function handleArchive(q: QuestionItem) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminArchiveQuestion(q._id);
      setFeedback(`Questão "${q.title}" arquivada (soft delete).`);
      await loadQuestions();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Erro ao arquivar questão.");
    }
  }

  async function handleRestore(q: QuestionItem) {
    setFeedback("");
    setIsError(false);
    try {
      await api.adminUpdateQuestion(q._id, { restore: true, published: false });
      setFeedback(`Questão "${q.title}" restaurada como rascunho.`);
      await loadQuestions();
      await onDataChange();
    } catch (err) {
      setIsError(true);
      setFeedback(err instanceof Error ? err.message : "Erro ao restaurar questão.");
    }
  }

  return (
    <div className="admin-section">
      <div className="admin-toolbar">
        <div className="admin-filters-inline">
          <div className="form-field">
            <label htmlFor="admin-q-status">Status</label>
            <select
              id="admin-q-status"
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
            >
              <option value="all">Todas</option>
              <option value="published">Publicadas</option>
              <option value="draft">Rascunhos</option>
              <option value="deleted">Arquivadas</option>
            </select>
          </div>

          <div className="form-field">
            <label htmlFor="admin-q-olympiad">Olimpíada</label>
            <select
              id="admin-q-olympiad"
              value={olympiadFilter}
              onChange={(e) => setOlympiadFilter(e.target.value)}
            >
              <option value="">Todas</option>
              {OLYMPIAD_OPTIONS.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  {opt.label}
                </option>
              ))}
            </select>
          </div>

          <div className="form-field admin-search-field">
            <label htmlFor="admin-q-search">Buscar</label>
            <input
              id="admin-q-search"
              type="search"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Título ou enunciado..."
            />
          </div>
        </div>

        <button type="button" className="btn-gold" onClick={openNew}>
          <LuPlus className="inline-icon" aria-hidden="true" />
          <span>Nova questão</span>
        </button>
      </div>

      {feedback && (
        <p
          className={`profile-feedback ${isError ? "is-error" : "is-ok"}`}
          role="status"
        >
          {feedback}
        </p>
      )}

      {editorOpen && (
        <div className="paper-band admin-editor-band">
          <div className="admin-editor-head">
            <h2>{editingId ? "Editar questão autoral" : "Nova questão autoral"}</h2>
            <div className="admin-editor-head-actions">
              <button
                type="button"
                className="paper-action-link"
                onClick={() => setShowPreview((prev) => !prev)}
              >
                {showPreview ? "Ocultar prévia" : "Ver prévia KaTeX"}
              </button>
              <button
                type="button"
                className="admin-icon-close"
                aria-label="Fechar editor"
                onClick={() => setEditorOpen(false)}
              >
                <LuX aria-hidden="true" />
              </button>
            </div>
          </div>

          <div
            className={`admin-editor-layout${showPreview ? " has-preview" : ""}`}
          >
            <form className="admin-form" onSubmit={handleSave}>
              <div className="profile-field">
                <label htmlFor="q-title">Título</label>
                <input
                  id="q-title"
                  type="text"
                  value={form.title}
                  onChange={(e) => setForm((p) => ({ ...p, title: e.target.value }))}
                  minLength={3}
                  maxLength={140}
                  required
                />
              </div>

              <div className="admin-form-grid-4">
                <div className="profile-field">
                  <label htmlFor="q-olympiad">Olimpíada</label>
                  <select
                    id="q-olympiad"
                    value={form.olympiad}
                    onChange={(e) =>
                      setForm((p) => ({
                        ...p,
                        olympiad: e.target.value as AuthorOlympiad,
                      }))
                    }
                  >
                    {OLYMPIAD_OPTIONS.map((opt) => (
                      <option key={opt.value} value={opt.value}>
                        {opt.label}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="profile-field">
                  <label htmlFor="q-level">Nível</label>
                  <input
                    id="q-level"
                    type="text"
                    value={form.level}
                    onChange={(e) => setForm((p) => ({ ...p, level: e.target.value }))}
                    placeholder="Nível 1"
                    required
                  />
                </div>

                <div className="profile-field">
                  <label htmlFor="q-topic">Tema</label>
                  <select
                    id="q-topic"
                    value={form.topic}
                    onChange={(e) => setForm((p) => ({ ...p, topic: e.target.value }))}
                  >
                    {MATEMATICA_TOPICOS.map((t) => (
                      <option key={t.slug} value={t.slug}>
                        {t.label}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="profile-field">
                  <label htmlFor="q-difficulty">Dificuldade</label>
                  <select
                    id="q-difficulty"
                    value={form.difficulty}
                    onChange={(e) =>
                      setForm((p) => ({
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

              <div className="admin-form-grid-2">
                <div className="profile-field">
                  <label htmlFor="q-type">Formato</label>
                  <select
                    id="q-type"
                    value={form.type}
                    onChange={(e) =>
                      setForm((p) => ({
                        ...p,
                        type: e.target.value as "multipla_escolha" | "dissertativa",
                      }))
                    }
                  >
                    <option value="multipla_escolha">Múltipla escolha</option>
                    <option value="dissertativa">Dissertativa</option>
                  </select>
                </div>

                <div className="profile-field">
                  <label htmlFor="q-source">Nota de autoria</label>
                  <input
                    id="q-source"
                    type="text"
                    value={form.sourceNote}
                    onChange={(e) =>
                      setForm((p) => ({ ...p, sourceNote: e.target.value }))
                    }
                    maxLength={240}
                  />
                </div>
              </div>

              <div className="profile-field">
                <label htmlFor="q-statement">
                  Enunciado (suporta KaTeX com $...$ e $$...$$)
                </label>
                <textarea
                  id="q-statement"
                  rows={5}
                  value={form.statement}
                  onChange={(e) =>
                    setForm((p) => ({ ...p, statement: e.target.value }))
                  }
                  required
                />
              </div>

              {form.type === "multipla_escolha" && (
                <fieldset className="admin-options-fieldset">
                  <legend>Alternativas e gabarito</legend>
                  {form.options.map((opt, idx) => (
                    <div key={opt.label} className="admin-option-row">
                      <span className="admin-option-key">{opt.label}</span>
                      <input
                        type="text"
                        aria-label={`Texto da alternativa ${opt.label}`}
                        value={opt.text}
                        onChange={(e) => updateOption(idx, e.target.value)}
                        placeholder={`Alternativa ${opt.label}...`}
                      />
                    </div>
                  ))}
                  <div className="profile-field admin-correct-select">
                    <label htmlFor="q-correct">Alternativa correta</label>
                    <select
                      id="q-correct"
                      value={form.correctOption}
                      onChange={(e) =>
                        setForm((p) => ({ ...p, correctOption: e.target.value }))
                      }
                    >
                      <option value="">Sem gabarito objetivo</option>
                      {form.options.map((opt) => (
                        <option key={opt.label} value={opt.label}>
                          {opt.label}
                        </option>
                      ))}
                    </select>
                  </div>
                </fieldset>
              )}

              <div className="profile-field">
                <label htmlFor="q-hint">Dica (opcional)</label>
                <textarea
                  id="q-hint"
                  rows={2}
                  value={form.hint}
                  onChange={(e) => setForm((p) => ({ ...p, hint: e.target.value }))}
                />
              </div>

              <div className="profile-field">
                <label htmlFor="q-solution">Solução comentada passo a passo</label>
                <textarea
                  id="q-solution"
                  rows={5}
                  value={form.authorSolution}
                  onChange={(e) =>
                    setForm((p) => ({ ...p, authorSolution: e.target.value }))
                  }
                />
              </div>

              <fieldset className="admin-figure-fieldset">
                <legend>
                  <LuImage className="inline-icon" aria-hidden="true" /> Figura geométrica
                  (opcional)
                </legend>
                <div className="admin-form-grid-2">
                  <div className="profile-field">
                    <label htmlFor="q-fig-url">URL HTTPS ou /figures/...</label>
                    <input
                      id="q-fig-url"
                      type="text"
                      value={form.figureUrl}
                      onChange={(e) =>
                        setForm((p) => ({ ...p, figureUrl: e.target.value }))
                      }
                      placeholder="/figures/triangulo-retangulo-altura.svg"
                    />
                  </div>
                  <div className="profile-field">
                    <label htmlFor="q-fig-caption">Legenda (opcional)</label>
                    <input
                      id="q-fig-caption"
                      type="text"
                      value={form.figureCaption}
                      onChange={(e) =>
                        setForm((p) => ({ ...p, figureCaption: e.target.value }))
                      }
                      maxLength={240}
                    />
                  </div>
                </div>

                <div className="profile-field">
                  <label htmlFor="q-fig-alt">
                    Texto alternativo (alt — obrigatório se houver figura)
                  </label>
                  <input
                    id="q-fig-alt"
                    type="text"
                    value={form.figureAlt}
                    onChange={(e) =>
                      setForm((p) => ({ ...p, figureAlt: e.target.value }))
                    }
                    placeholder="Descreva a figura de forma acessível para leitores de tela..."
                    maxLength={240}
                  />
                </div>

                <div className="admin-upload-row">
                  <label
                    className={`admin-upload-btn${!cloudinaryConfigured ? " is-disabled" : ""}`}
                  >
                    <LuUpload className="inline-icon" aria-hidden="true" />
                    <span>
                      {uploading
                        ? "Enviando..."
                        : cloudinaryConfigured
                          ? "Enviar imagem (Cloudinary)"
                          : "Cloudinary não configurado (use URL/SVG)"}
                    </span>
                    <input
                      type="file"
                      accept="image/png,image/jpeg,image/webp,image/gif"
                      disabled={!cloudinaryConfigured || uploading}
                      onChange={(e) => {
                        void handleFileUpload(e);
                      }}
                      className="sr-only"
                    />
                  </label>
                </div>
              </fieldset>

              <label className="admin-checkbox-row" htmlFor="q-published">
                <input
                  id="q-published"
                  type="checkbox"
                  checked={form.published}
                  onChange={(e) =>
                    setForm((p) => ({ ...p, published: e.target.checked }))
                  }
                />
                <span>Publicar imediatamente no banco público</span>
              </label>

              <div className="profile-form-actions">
                <button type="submit" className="btn-gold" disabled={saving}>
                  {saving ? "Salvando..." : editingId ? "Salvar alterações" : "Criar questão"}
                </button>
                <button
                  type="button"
                  className="paper-action-link"
                  onClick={() => setEditorOpen(false)}
                >
                  Cancelar
                </button>
              </div>
            </form>

            {showPreview && (
              <aside className="admin-preview-pane" aria-label="Pré-visualização ao vivo">
                <p className="admin-preview-label">Pré-visualização ao vivo</p>
                <h3 className="admin-preview-title">
                  <MathText inline text={form.title || "Título da questão"} />
                </h3>
                <MathText
                  text={form.statement || "O enunciado renderizado com KaTeX aparecerá aqui."}
                />
                {form.figureUrl.trim() && (
                  <figure className="question-figure">
                    <img
                      src={form.figureUrl.trim()}
                      alt={form.figureAlt.trim() || "Pré-visualização da figura"}
                    />
                    {form.figureCaption.trim() && (
                      <figcaption>{form.figureCaption.trim()}</figcaption>
                    )}
                  </figure>
                )}
                {form.type === "multipla_escolha" && (
                  <ul className="admin-preview-options">
                    {form.options
                      .filter((o) => o.text.trim())
                      .map((opt) => (
                        <li
                          key={opt.label}
                          className={
                            form.correctOption === opt.label ? "is-correct" : ""
                          }
                        >
                          <strong>{opt.label})</strong>{" "}
                          <MathText inline text={opt.text} />
                        </li>
                      ))}
                  </ul>
                )}
                {form.authorSolution.trim() && (
                  <div className="admin-preview-solution">
                    <strong>Solução comentada</strong>
                    <MathText text={form.authorSolution} />
                  </div>
                )}
              </aside>
            )}
          </div>
        </div>
      )}

      <p className="results-summary tabular-num">
        {total} {total === 1 ? "questão listada" : "questões listadas"}
      </p>

      {loading ? (
        <div className="state-band">
          <p>Carregando questões...</p>
        </div>
      ) : items.length === 0 ? (
        <div className="state-band">
          <p>Nenhuma questão encontrada para os filtros selecionados.</p>
        </div>
      ) : (
        <>
          <div className="admin-list">
            {items.slice(0, visibleCount).map((q) => {
              const isArchived = Boolean(q.deletedAt);
            return (
              <article key={q._id} className="admin-list-row">
                <div className="admin-list-main">
                  <div className="admin-row-meta">
                    <span className="admin-row-badge">{q.olympiad.toUpperCase()}</span>
                    <span>{q.level}</span>
                    <span>{q.topic}</span>
                    <span
                      className={`admin-status-tag ${
                        isArchived
                          ? "is-archived"
                          : q.published
                            ? "is-published"
                            : "is-draft"
                      }`}
                    >
                      {isArchived ? "Arquivada" : q.published ? "Publicada" : "Rascunho"}
                    </span>
                    {q.figure?.url && (
                      <span className="admin-row-flag">Com figura</span>
                    )}
                  </div>
                  <h3>{q.title}</h3>
                </div>

                <div className="admin-row-actions">
                  <button
                    type="button"
                    className="btn-admin-action"
                    onClick={() => openEdit(q)}
                  >
                    <LuPencil className="inline-icon" aria-hidden="true" />
                    <span>Editar</span>
                  </button>

                  {isArchived ? (
                    <button
                      type="button"
                      className="btn-admin-action"
                      onClick={() => {
                        void handleRestore(q);
                      }}
                    >
                      <LuRotateCcw className="inline-icon" aria-hidden="true" />
                      <span>Restaurar</span>
                    </button>
                  ) : (
                    <>
                      <button
                        type="button"
                        className="btn-admin-action"
                        onClick={() => {
                          void handleTogglePublish(q);
                        }}
                      >
                        {q.published ? (
                          <LuEyeOff className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuEye className="inline-icon" aria-hidden="true" />
                        )}
                        <span>{q.published ? "Despublicar" : "Publicar"}</span>
                      </button>
                      <button
                        type="button"
                        className="btn-admin-action is-danger"
                        onClick={() => {
                          void handleArchive(q);
                        }}
                      >
                        <LuTrash2 className="inline-icon" aria-hidden="true" />
                        <span>Arquivar</span>
                      </button>
                    </>
                  )}
                </div>
              </article>
            );
          })}
          </div>
          <LoadMoreFooter
            shownCount={Math.min(visibleCount, items.length)}
            totalCount={items.length}
            itemLabelSingular="questão"
            itemLabelPlural="questões"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </>
      )}
    </div>
  );
}
