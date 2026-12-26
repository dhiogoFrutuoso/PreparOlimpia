import { useEffect, useState } from "react";
import { LuArrowLeft, LuArrowRight, LuExternalLink } from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { OBA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";

export function ObaAtividadesPage() {
  const [counts, setCounts] = useState<Record<string, number> | null>(null);
  const [totalMapped, setTotalMapped] = useState<number | null>(null);

  useEffect(() => {
    let cancelled = false;
    api
      .getExamQuestionsSummary({ area: "astronomia,astronautica" })
      .then((res) => {
        if (cancelled) return;
        setCounts(res.counts);
        setTotalMapped(res.total);
      })
      .catch(() => {
        // Sem MongoDB conectado, a navegação por categoria continua funcionando
      });
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <section className="view active editorial-section" aria-labelledby="oba-ativ-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
          { label: "OBA" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <h1 id="oba-ativ-title">OBA — Astronomia e Astronáutica</h1>
          <p>
            Conteúdos organizados em 6 categorias conforme o edital oficial, com
            acesso direto às provas e gabaritos oficiais.
          </p>
          {totalMapped !== null && totalMapped > 0 && (
            <p className="results-summary tabular-num">
              {totalMapped} tópicos mapeados no banco (OBA 2018–2025)
            </p>
          )}
        </div>
        <Link
          to="/olimpiadas/oba/provas"
          className="btn-outline-light portal-direct-link"
        >
          <span>Provas antigas da OBA</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </Link>
      </header>

      <ul className="topic-index-list">
        {OBA_TOPICOS.map((topico, index) => {
          const count = counts ? counts[topico.slug] ?? 0 : null;
          return (
            <li key={topico.slug}>
              <Link
                to={`/atividades/astronomia/oba/${topico.slug}`}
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

      <div className="back-wrap">
        <Link to="/atividades/astronomia" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Astronomia e Foguetes</span>
        </Link>
      </div>
    </section>
  );
}
