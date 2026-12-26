import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { ATIVIDADES_ASTRONOMIA_ITEMS, OBA_TOPICOS } from "../../config/navigation";

export function AstronomiaHubPage() {
  return (
    <section className="view active editorial-section" aria-labelledby="astronomia-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes" },
        ]}
      />

      <header className="page-intro">
        <h1 id="astronomia-title">Astronomia e Foguetes</h1>
        <p>
          Estude para a OBA e para a OBAFOG com conteúdos organizados por edital,
          provas e regulamentos oficiais, roteiros práticos e checklist de preparo.
        </p>
      </header>

      <div className="category-grid two-col">
        {ATIVIDADES_ASTRONOMIA_ITEMS.map((item) => (
          <CategoryCard
            key={item.to}
            to={item.to}
            title={item.label}
            description={item.description}
            icon={item.icon}
          />
        ))}
      </div>

      <div className="section-block">
        <div className="section-title-row">
          <h2 className="section-heading">Categorias do edital da OBA</h2>
          <Link to="/atividades/astronomia/oba" className="inline-section-link">
            <span>Abrir filtros completos</span>
            <LuArrowRight className="inline-icon" aria-hidden="true" />
          </Link>
        </div>

        <ul className="topic-index-list">
          {OBA_TOPICOS.map((topico, index) => (
            <li key={topico.slug}>
              <Link
                to={`/atividades/astronomia/oba?topic=${topico.slug}`}
                className="topic-index-row"
              >
                <span className="topic-index-num tabular-num">
                  {String(index + 1).padStart(2, "0")}
                </span>
                <div className="topic-index-body">
                  <h2>{topico.label}</h2>
                  <p>{topico.description}</p>
                </div>
                <div className="topic-index-meta">
                  <span className="topic-count tabular-num">
                    {topico.subtopics.length}{" "}
                    {topico.subtopics.length === 1 ? "tópico" : "tópicos"}
                  </span>
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </div>
              </Link>
            </li>
          ))}
        </ul>
      </div>

      <div className="quick-links-row">
        <Link to="/olimpiadas/oba" className="btn-outline-light">
          <span>Guia da OBA</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
        <Link to="/olimpiadas/oba/provas" className="btn-outline-light">
          <span>Provas antigas da OBA</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
        <Link to="/olimpiadas/obafog" className="btn-outline-light">
          <span>Guia da OBAFOG</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
        <Link to="/olimpiadas/obafog/provas" className="btn-outline-light">
          <span>Regulamentos da OBAFOG</span>
          <LuArrowRight className="inline-icon" aria-hidden="true" />
        </Link>
      </div>
    </section>
  );
}
