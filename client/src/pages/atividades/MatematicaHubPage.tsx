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

      <header className="page-intro">
        <h1 id="matematica-title">Matemática</h1>
        <p>
          Escolha entre <strong>Questões oficiais</strong> (provas anteriores com
          PDFs originais), <strong>Questões autorais</strong> (inéditas com
          correção imediata e base dos simulados) ou treinos para ENEM,
          vestibulares e concursos.
        </p>
      </header>

      <div className="section-block">
        <h2 className="section-heading">Frentes de estudo</h2>
        <div className="category-grid">
          {ATIVIDADES_MATEMATICA_ITEMS.map((item) => (
            <CategoryCard
              key={item.to}
              to={item.to}
              title={item.label}
              description={item.description}
              icon={item.icon}
              comingSoon={item.comingSoon}
              ctaLabel={item.comingSoon ? "Ver detalhes" : "Abrir"}
            />
          ))}
        </div>
      </div>
    </section>
  );
}
