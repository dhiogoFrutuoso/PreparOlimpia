import { CategoryCard } from "../../components/common/CategoryCard";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_ASTRONOMIA_ITEMS } from "../../config/navigation";

export function AstronomiaHubPage() {
  return (
    <section className="view active" aria-labelledby="astronomia-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes" },
        ]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <ComingSoonBadge label="Em breve" />
          <h1 id="astronomia-title">
            Astronomia e <span className="text-gold">Foguetes</span>
          </h1>
          <p className="hero-subline">
            Seção especial dedicada à OBA e à OBAFOG, separada das atividades
            de Matemática.
          </p>
        </div>
      </div>

      <div className="category-grid two-col">
        {ATIVIDADES_ASTRONOMIA_ITEMS.map((item) => (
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
