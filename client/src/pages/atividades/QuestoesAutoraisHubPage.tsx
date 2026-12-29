import { LuArrowLeft, LuArrowRight, LuClock } from "react-icons/lu";
import { Link } from "react-router-dom";
import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import {
  MATEMATICA_AUTORAIS_ITEMS,
  MATEMATICA_TOPICOS,
} from "../../config/navigation";

export function QuestoesAutoraisHubPage() {
  return (
    <section
      className="view active editorial-section"
      aria-labelledby="autorais-hub-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões autorais" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <span className="origin-badge origin-author">
            Banco autoral PreparOlímpia · separado das provas oficiais
          </span>
          <h1 id="autorais-hub-title">Questões Autorais de Matemática</h1>
          <p>
            Questões inéditas com correção imediata, dicas sob demanda e solução
            comentada em KaTeX. Este acervo é segregado das provas oficiais e
            serve como base exclusiva dos simulados cronometrados.
          </p>
        </div>
        <Link
          to="/atividades/simulados"
          className="btn-outline-light portal-direct-link"
        >
          <LuClock className="inline-icon" aria-hidden="true" />
          <span>Montar simulado autoral</span>
        </Link>
      </header>

      <div className="section-block">
        <h2 className="section-heading">Escolha como praticar</h2>
        <div className="category-grid two-col">
          {MATEMATICA_AUTORAIS_ITEMS.map((item) => (
            <CategoryCard
              key={item.to}
              to={item.to}
              title={item.label}
              description={item.description}
              icon={item.icon}
              ctaLabel="Abrir"
            />
          ))}
        </div>
      </div>

      <div className="section-block">
        <h2 className="section-heading">Atalhos diretos por conteúdo autoral</h2>
        <ul className="topic-index-list">
          {MATEMATICA_TOPICOS.map((topico, index) => (
            <li key={topico.slug}>
              <Link
                to={`/atividades/matematica/mistos?topic=${topico.slug}`}
                className="topic-index-row"
              >
                <span className="topic-index-num tabular-num">
                  {String(index + 1).padStart(2, "0")}
                </span>
                <div className="topic-index-body">
                  <h3>{topico.label}</h3>
                  <p>{topico.description}</p>
                </div>
                <div className="topic-index-meta">
                  <span className="topic-count">Autorais</span>
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </div>
              </Link>
            </li>
          ))}
        </ul>
      </div>

      <div className="back-wrap">
        <Link to="/atividades/matematica" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Matemática</span>
        </Link>
      </div>
    </section>
  );
}
