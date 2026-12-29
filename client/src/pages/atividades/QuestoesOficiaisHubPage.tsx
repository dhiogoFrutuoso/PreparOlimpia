import { useEffect, useState } from "react";
import { LuArrowLeft, LuExternalLink } from "react-icons/lu";
import { Link } from "react-router-dom";
import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_OFICIAIS_ITEMS } from "../../config/navigation";
import { api } from "../../lib/api";

export function QuestoesOficiaisHubPage() {
  const [totalMapped, setTotalMapped] = useState<number | null>(null);

  useEffect(() => {
    let cancelled = false;
    api
      .getExamQuestionsSummary({ area: "matematica" })
      .then((res) => {
        if (!cancelled) setTotalMapped(res.total);
      })
      .catch(() => {
        // segue navegável mesmo sem contagem
      });
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="oficiais-hub-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões oficiais" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <span className="origin-badge origin-official">
            Acervo oficial · links diretos para provas dos organizadores
          </span>
          <h1 id="oficiais-hub-title">Questões Oficiais de Matemática</h1>
          <p>
            Índice de questões retiradas de provas oficiais (OBMEP, OBM, Canguru,
            Mandacaru, Cactus e OMIF), sempre separadas das questões autorais,
            com acesso direto ao PDF, gabarito e resolução oficial.
          </p>
          {totalMapped !== null && totalMapped > 0 && (
            <p className="results-summary tabular-num">
              {totalMapped.toLocaleString("pt-BR")} questões oficiais mapeadas
            </p>
          )}
        </div>
        <Link to="/olimpiadas" className="btn-outline-light portal-direct-link">
          <span>Provas antigas por olimpíada</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </Link>
      </header>

      <div className="section-block">
        <h2 className="section-heading">Como explorar as questões oficiais</h2>
        <div className="category-grid two-col">
          {MATEMATICA_OFICIAIS_ITEMS.map((item) => (
            <CategoryCard
              key={item.to}
              to={item.to}
              title={item.label}
              description={item.description}
              icon={item.icon}
              ctaLabel="Abrir"
            />
          ))}
        </div>
      </div>

      <div className="back-wrap">
        <Link to="/atividades/matematica" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Matemática</span>
        </Link>
      </div>
    </section>
  );
}
