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

      <div className="olympiad-hero centered-hero">
        <div>
          <ComingSoonBadge label="Em breve" />
          <h1 id="trilhas-title">
            Trilhas de <span className="text-gold">Estudo</span>
          </h1>
          <p className="hero-subline">
            Rotas organizadas passo a passo para você estudar com constância para
            olimpíadas, ENEM, vestibulares e concursos.
          </p>
        </div>
      </div>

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

      <div className="glass-panel">
        <h2 className="section-heading">Trilhas previstas no planejamento</h2>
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
      </div>
    </section>
  );
}
