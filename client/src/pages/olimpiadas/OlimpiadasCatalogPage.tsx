import { Link } from "react-router-dom";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { NavIcon } from "../../components/common/NavIcon";
import {
  CanguruEmblem,
  MandacaruEmblem,
  ObmepSketch,
  ObmInfinityLogo,
} from "../../components/Emblems";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { OLIMPIADAS_ASTRONOMIA_ITEMS } from "../../config/navigation";

const MATH_CARDS = [
  {
    slug: "mandacaru",
    title: "Mandacaru",
    subtitle: "Raciocínio lógico e cultura nordestina (4º ano ao EM).",
    to: "/olimpiadas/mandacaru",
  },
  {
    slug: "canguru",
    title: "Canguru",
    subtitle: "Desafios internacionais criativos de múltipla escolha.",
    to: "/olimpiadas/canguru",
  },
  {
    slug: "obmep",
    title: "OBMEP",
    subtitle: "A maior olimpíada de matemática do Brasil, organizada pelo IMPA.",
    to: "/olimpiadas/obmep",
  },
  {
    slug: "obm",
    title: "OBM",
    subtitle: "Competição nacional com foco em criatividade e demonstrações.",
    to: "/olimpiadas/obm",
  },
] as const;

export function OlimpiadasCatalogPage() {
  return (
    <section className="view active" aria-labelledby="olimpiadas-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Olimpíadas" }]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Guias e Provas Oficiais —</span>
          <h1 id="olimpiadas-title">
            Todas as <span className="text-gold">Olimpíadas</span>
          </h1>
          <p className="hero-subline">
            Escolha a competição para conferir seus níveis oficiais, dicas de
            preparo e acesso direto às provas anteriores.
          </p>
        </div>
      </div>

      {/* Matemática */}
      <div className="section-block">
        <div className="section-title-row">
          <h2 className="section-heading">Matemática</h2>
        </div>

        <div className="olympiad-catalog-grid">
          {MATH_CARDS.map((card) => (
            <article key={card.slug} className="level-card catalog-card">
              <div className="catalog-emblem" aria-hidden="true">
                {card.slug === "mandacaru" && <MandacaruEmblem />}
                {card.slug === "canguru" && <CanguruEmblem />}
                {card.slug === "obmep" && <ObmepSketch />}
                {card.slug === "obm" && <ObmInfinityLogo />}
              </div>
              <h3>{card.title}</h3>
              <p className="card-desc">{card.subtitle}</p>
              <Link to={card.to} className="btn-gold">
                <span>Acessar guia</span>
                <span aria-hidden="true">›</span>
              </Link>
            </article>
          ))}
        </div>
      </div>

      {/* Astronomia e Foguetes */}
      <div className="section-block">
        <div className="section-title-row">
          <h2 className="section-heading">Astronomia e Foguetes</h2>
          <ComingSoonBadge compact />
        </div>

        <div className="category-grid two-col">
          {OLIMPIADAS_ASTRONOMIA_ITEMS.map((item) => (
            <Link
              key={item.to}
              to={item.to}
              className="category-card category-card-glass is-soon"
            >
              <div className="category-card-top">
                <span className="category-icon-wrap" aria-hidden="true">
                  <NavIcon name={item.icon} className="category-icon" />
                </span>
                <ComingSoonBadge />
              </div>
              <div className="category-card-body">
                <h3>{item.label}</h3>
                <p>{item.description}</p>
              </div>
              <span className="category-card-arrow" aria-hidden="true">
                Ver prévia <span>›</span>
              </span>
            </Link>
          ))}
        </div>
      </div>
    </section>
  );
}
