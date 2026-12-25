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

      <header className="page-intro">
        <div className="page-intro-title-row">
          <h1 id="mat-olimp-title">Questões por Olimpíada</h1>
          <ComingSoonBadge />
        </div>
        <p>
          Escolha uma competição para abrir o filtro de questões autorais
          inspiradas no estilo daquela prova.
        </p>
      </header>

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
