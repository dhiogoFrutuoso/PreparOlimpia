import { CategoryCard } from "../../components/common/CategoryCard";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { OLIMPIADAS_MATEMATICA_ITEMS } from "../../config/navigation";

export function OlimpiadasAtividadesPage() {
  return (
    <section className="view active" aria-labelledby="mat-olimp-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Olimpíadas específicas" },
        ]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <ComingSoonBadge label="Em breve" />
          <h1 id="mat-olimp-title">
            Questões por <span className="text-gold">Olimpíada</span>
          </h1>
          <p className="hero-subline">
            Escolha uma competição para acessar o filtro de questões autorais
            inspiradas no estilo e nos níveis daquela prova.
          </p>
        </div>
      </div>

      <div className="category-grid two-col">
        {OLIMPIADAS_MATEMATICA_ITEMS.map((item) => {
          const slug = item.to.split("/").pop() || "";
          return (
            <CategoryCard
              key={item.to}
              to={`/atividades/matematica/mistos?olympiad=${slug}`}
              title={item.label}
              description={item.description}
              icon="target"
              comingSoon
              ctaLabel="Abrir filtro"
            />
          );
        })}
      </div>
    </section>
  );
}
