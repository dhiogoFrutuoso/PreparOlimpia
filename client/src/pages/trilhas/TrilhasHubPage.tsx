import { CategoryCard } from "../../components/common/CategoryCard";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { TRILHAS_ITEMS } from "../../config/navigation";

export function TrilhasHubPage() {
  return (
    <section className="view active" aria-labelledby="trilhas-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Trilhas de Estudo" }]}
      />

      <header className="page-intro">
        <div className="page-intro-title-row">
          <h1 id="trilhas-title">Trilhas de Estudo</h1>
          <ComingSoonBadge />
        </div>
        <p>
          Rotas organizadas passo a passo para manter constância durante o ano
          todo em olimpíadas, ENEM, vestibulares e concursos.
        </p>
      </header>

      <div className="category-grid">
        {TRILHAS_ITEMS.map((item) => (
          <CategoryCard
            key={item.to}
            to={item.to}
            title={item.label}
            description={item.description}
            icon={item.icon}
            comingSoon={item.comingSoon}
          />
        ))}
      </div>

      <section className="open-section">
        <h2 className="section-heading">Provas previstas nas trilhas</h2>
        <div className="tag-cloud">
          {[
            "OBMEP",
            "Mandacaru",
            "Canguru",
            "OBM",
            "ENEM (Matemática)",
            "Vestibulares (Matemática)",
            "Concursos (Matemática)",
            "OBA",
            "OBAFOG",
          ].map((label) => (
            <span key={label} className="topic-chip">
              {label}
            </span>
          ))}
        </div>
      </section>
    </section>
  );
}
