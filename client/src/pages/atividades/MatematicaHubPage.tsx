import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_MATEMATICA_ITEMS } from "../../config/navigation";

export function MatematicaHubPage() {
  return (
    <section className="view active" aria-labelledby="matematica-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática" },
        ]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Atividades • Matemática —</span>
          <h1 id="matematica-title">
            Pratique <span className="text-gold">Matemática</span>
          </h1>
          <p className="hero-subline">
            Selecione o formato de treino: por tema específico, misto, por
            olimpíada ou focado em ENEM, vestibulares e concursos.
          </p>
        </div>
      </div>

      <div className="category-grid">
        {ATIVIDADES_MATEMATICA_ITEMS.map((item) => (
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
    </section>
  );
}
