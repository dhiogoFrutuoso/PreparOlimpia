import { CategoryCard } from "../../components/common/CategoryCard";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_EXTRAS_ITEMS } from "../../config/navigation";

export function AtividadesHubPage() {
  return (
    <section className="view active" aria-labelledby="atividades-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Atividades" }]}
      />

      <header className="page-intro">
        <h1 id="atividades-title">Atividades</h1>
        <p>
          Escolha a área de estudo para acessar conteúdos específicos, questões
          mistas, listas por prova alvo e recursos extras.
        </p>
      </header>

      <div className="section-block">
        <h2 className="section-heading">Áreas de estudo</h2>
        <div className="category-grid two-col">
          <CategoryCard
            to="/atividades/matematica"
            eyebrow="Foco principal"
            title="Matemática"
            description="Conteúdos específicos, questões mistas, olimpíadas específicas, ENEM, vestibulares e concursos."
            icon="calculator"
            ctaLabel="Ver subcategorias"
          />

          <CategoryCard
            to="/atividades/astronomia"
            eyebrow="Seção dedicada"
            title="Astronomia e Foguetes"
            description="Preparação e atividades focadas na OBA e na OBAFOG."
            icon="rocket"
            comingSoon
          />
        </div>
      </div>

      <div className="section-block">
        <div className="section-title-row">
          <h2 className="section-heading">Recursos complementares</h2>
          <ComingSoonBadge compact />
        </div>
        <div className="category-grid two-col">
          {ATIVIDADES_EXTRAS_ITEMS.map((item) => (
            <CategoryCard
              key={item.to}
              to={item.to}
              title={item.label}
              description={item.description}
              icon={item.icon}
              comingSoon={item.comingSoon}
              variant="glass"
            />
          ))}
        </div>
      </div>
    </section>
  );
}
