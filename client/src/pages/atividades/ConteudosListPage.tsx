import { CategoryCard } from "../../components/common/CategoryCard";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS } from "../../config/navigation";

export function ConteudosListPage() {
  return (
    <section className="view active" aria-labelledby="conteudos-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Conteúdos específicos" },
        ]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <ComingSoonBadge label="Em breve" />
          <h1 id="conteudos-title">
            Conteúdos <span className="text-gold">Específicos</span>
          </h1>
          <p className="hero-subline">
            Estudo direcionado por tema, reunindo resumo, questões filtradas e
            recomendações de videoaulas gratuitas no mesmo lugar.
          </p>
        </div>
      </div>

      <div className="category-grid">
        {MATEMATICA_TOPICOS.map((topico) => (
          <CategoryCard
            key={topico.slug}
            to={`/atividades/matematica/conteudos/${topico.slug}`}
            title={topico.label}
            description={topico.description}
            icon="layers"
            comingSoon
          />
        ))}
      </div>
    </section>
  );
}
