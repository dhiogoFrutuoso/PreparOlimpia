import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { NavIcon } from "../../components/common/NavIcon";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_MATEMATICA_ITEMS } from "../../config/navigation";

export function MatematicaHubPage() {
  const readyItems = ATIVIDADES_MATEMATICA_ITEMS.filter((item) => !item.comingSoon);
  const upcomingItems = ATIVIDADES_MATEMATICA_ITEMS.filter((item) => item.comingSoon);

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
          Estude por conteúdos específicos, pratique no banco misto ou treine
          diretamente para olimpíadas, ENEM, vestibulares e concursos.
        </p>
      </header>

      <div className="editorial-section">
        {readyItems.map((item) => (
          <Link key={item.to} to={item.to} className="featured-action-card">
            <div className="featured-action-body">
              <span className="featured-kicker">Disponível agora</span>
              <h2>{item.label}</h2>
              <p>{item.description}</p>
            </div>
            <span className="btn-gold">
              <span>Abrir</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </span>
          </Link>
        ))}
      </div>

      {upcomingItems.length > 0 && (
        <div className="section-block">
          <div className="section-title-row">
            <h2 className="section-heading">Outras subcategorias de Matemática</h2>
            <ComingSoonBadge compact />
          </div>

          <div className="upcoming-rows">
            {upcomingItems.map((item) => (
              <Link key={item.to} to={item.to} className="upcoming-row">
                <span className="upcoming-row-icon" aria-hidden="true">
                  <NavIcon name={item.icon} className="category-icon" />
                </span>
                <div className="upcoming-row-body">
                  <strong>{item.label}</strong>
                  <p>{item.description}</p>
                </div>
                <div className="upcoming-row-end">
                  <ComingSoonBadge compact />
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </div>
              </Link>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}
