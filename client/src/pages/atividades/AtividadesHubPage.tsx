import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_EXTRAS_ITEMS } from "../../config/navigation";

export function AtividadesHubPage() {
  return (
    <section className="view active" aria-labelledby="atividades-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Atividades" }]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Prática e Treino —</span>
          <h1 id="atividades-title">
            Central de <span className="text-gold">Atividades</span>
          </h1>
          <p className="hero-subline">
            Escolha a área para acessar conteúdos específicos, questões mistas,
            listas por prova alvo e recursos extras.
          </p>
        </div>
      </div>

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
        <h2 className="section-heading">Recursos complementares</h2>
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
