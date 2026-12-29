import { useEffect, useState } from "react";
import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";

export function ConteudosListPage() {
  const [counts, setCounts] = useState<Record<string, number> | null>(null);
  const [totalMapped, setTotalMapped] = useState<number | null>(null);

  useEffect(() => {
    let cancelled = false;
    api
      .getExamQuestionsSummary({ area: "matematica" })
      .then((res) => {
        if (cancelled) return;
        setCounts(res.counts);
        setTotalMapped(res.total);
      })
      .catch(() => {
        // Sem MongoDB conectado, a navegação por tema continua funcionando
      });
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <section className="view active editorial-section" aria-labelledby="conteudos-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões oficiais", to: "/atividades/matematica/oficiais" },
          { label: "Conteúdos específicos" },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-official">
          Acervo oficial · links diretos para PDFs dos organizadores
        </span>
        <h1 id="conteudos-title">Conteúdos específicos oficiais</h1>
        <p>
          Questões de provas oficiais organizadas por tema, nível, ano e
          dificuldade, separadas do banco autoral, com acesso direto ao PDF
          original da prova e resolução.
        </p>
        {totalMapped !== null && totalMapped > 0 && (
          <p className="results-summary tabular-num">
            {totalMapped.toLocaleString("pt-BR")} questões oficiais mapeadas no acervo
          </p>
        )}
      </header>

      <ul className="topic-index-list">
        {MATEMATICA_TOPICOS.map((topico, index) => {
          const count = counts ? counts[topico.slug] ?? 0 : null;
          return (
            <li key={topico.slug}>
              <Link
                to={`/atividades/matematica/conteudos/${topico.slug}`}
                className="topic-index-row"
              >
                <span className="topic-index-num tabular-num">
                  {String(index + 1).padStart(2, "0")}
                </span>
                <div className="topic-index-body">
                  <h2>{topico.label}</h2>
                  <p>{topico.description}</p>
                </div>
                <div className="topic-index-meta">
                  {count !== null && (
                    <span className="topic-count tabular-num">
                      {count} {count === 1 ? "questão" : "questões"}
                    </span>
                  )}
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </div>
              </Link>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
