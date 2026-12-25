import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { api } from "../lib/api";
import type { QuestionItem } from "../types";

export function QuestionsPage() {
  const [searchParams] = useSearchParams();
  const [olympiad, setOlympiad] = useState(searchParams.get("olympiad") || "");
  const [difficulty, setDifficulty] = useState("");
  const [items, setItems] = useState<QuestionItem[]>([]);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [errorMessage, setErrorMessage] = useState("");

  useEffect(() => {
    const fromUrl = searchParams.get("olympiad") || "";
    if (fromUrl) setOlympiad(fromUrl);
  }, [searchParams]);

  useEffect(() => {
    let cancelled = false;
    setStatus("loading");
    setErrorMessage("");

    const params: Record<string, string> = {};
    if (olympiad) params.olympiad = olympiad;
    if (difficulty) params.difficulty = difficulty;

    api
      .getQuestions(params)
      .then((res) => {
        if (!cancelled) {
          setItems(res.items);
          setStatus("ready");
        }
      })
      .catch((err) => {
        if (!cancelled) {
          setErrorMessage(
            err instanceof Error
              ? err.message
              : "Banco de questões indisponível no momento."
          );
          setStatus("error");
        }
      });

    return () => {
      cancelled = true;
    };
  }, [olympiad, difficulty]);

  return (
    <section className="view active" aria-labelledby="questoes-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Mistos" },
        ]}
      />
      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Matemática • Treino Misto —</span>
          <h1 id="questoes-title">
            Banco de <span className="text-gold">Questões Autorais</span>
          </h1>
          <p className="hero-subline">
            Questões inéditas filtráveis por olimpíada e dificuldade para
            praticar vários temas em sequência.
          </p>
        </div>
      </div>

      <div className="glass-panel filter-bar">
        <div className="form-field">
          <label htmlFor="filter-olympiad">Olimpíada</label>
          <select
            id="filter-olympiad"
            value={olympiad}
            onChange={(e) => setOlympiad(e.target.value)}
          >
            <option value="">Todas</option>
            <option value="mandacaru">Mandacaru</option>
            <option value="canguru">Canguru</option>
            <option value="obmep">OBMEP</option>
            <option value="obm">OBM</option>
            <option value="geral">Geral</option>
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="filter-difficulty">Dificuldade</label>
          <select
            id="filter-difficulty"
            value={difficulty}
            onChange={(e) => setDifficulty(e.target.value)}
          >
            <option value="">Todas</option>
            <option value="facil">Fácil</option>
            <option value="medio">Média</option>
            <option value="dificil">Difícil</option>
          </select>
        </div>
      </div>

      {status === "loading" && (
        <div className="glass-panel text-center">
          <p className="panel-lead">Carregando questões...</p>
        </div>
      )}

      {status === "error" && (
        <div className="glass-panel text-center">
          <h2 className="section-heading">Banco de dados ainda não conectado</h2>
          <p className="panel-lead">{errorMessage}</p>
          <p className="cta-note">
            Assim que você configurar <code>MONGODB_URI</code> no arquivo <code>server/.env</code>, as questões autorais cadastradas aparecerão aqui automaticamente.
          </p>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="glass-panel text-center">
          <h2 className="section-heading">Nenhuma questão publicada ainda</h2>
          <p className="panel-lead">
            A estrutura do banco de questões já está pronta. Conforme novas
            questões autorais forem publicadas, elas aparecerão aqui com filtros
            por olimpíada, nível e dificuldade.
          </p>
        </div>
      )}

      {status === "ready" && items.length > 0 && (
        <div className="question-list">
          {items.map((q) => (
            <article key={q._id} className="light-card question-card">
              <div className="question-meta">
                <span className="mini-pill">{q.olympiad.toUpperCase()}</span>
                <span className="meta-tag">{q.level}</span>
                <span className="meta-tag">{q.topic}</span>
                <span className="meta-tag">{q.difficulty}</span>
              </div>
              <h3>{q.title}</h3>
              <p className="question-statement">{q.statement}</p>
              {q.options.length > 0 && (
                <ul className="question-options">
                  {q.options.map((opt) => (
                    <li key={opt.label}>
                      <strong>{opt.label})</strong> {opt.text}
                    </li>
                  ))}
                </ul>
              )}
              <p className="question-source">{q.sourceNote}</p>
            </article>
          ))}
        </div>
      )}
    </section>
  );
}
