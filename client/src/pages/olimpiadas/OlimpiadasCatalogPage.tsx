import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import {
  CactusEmblem,
  CanguruEmblem,
  MandacaruEmblem,
  ObaEmblem,
  ObafogEmblem,
  ObmepLogo,
  ObmLogo,
  OmifEmblem,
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
    subtitle: "Competição nacional com foco em lógica e demonstrações.",
    to: "/olimpiadas/obm",
  },
  {
    slug: "cactus",
    title: "Cactus",
    subtitle: "Provas de múltipla escolha com foco em lógica e inclusão escolar.",
    to: "/olimpiadas/cactus",
  },
  {
    slug: "omif",
    title: "OMIF",
    subtitle: "Competição nacional para o Ensino Médio Técnico da Rede Federal.",
    to: "/olimpiadas/omif",
  },
] as const;

export function OlimpiadasCatalogPage() {
  return (
    <section className="view active" aria-labelledby="olimpiadas-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Olimpíadas" }]}
      />

      <header className="page-intro">
        <h1 id="olimpiadas-title">Olimpíadas</h1>
        <p>
          Escolha a competição para conferir seus níveis oficiais, dicas de
          preparo e links diretos para provas anteriores.
        </p>
      </header>

      <div className="section-block">
        <h2 className="section-heading">Matemática</h2>

        <div className="olympiad-catalog-grid">
          {MATH_CARDS.map((card) => (
            <Link key={card.slug} to={card.to} className="olympiad-item-card">
              <div className="catalog-emblem">
                {card.slug === "mandacaru" && <MandacaruEmblem />}
                {card.slug === "canguru" && <CanguruEmblem />}
                {card.slug === "obmep" && <ObmepLogo />}
                {card.slug === "obm" && <ObmLogo />}
                {card.slug === "cactus" && <CactusEmblem />}
                {card.slug === "omif" && <OmifEmblem />}
              </div>
              <h3>{card.title}</h3>
              <p>{card.subtitle}</p>
              <span className="olympiad-item-cta">
                <span>Acessar guia</span>
                <LuArrowRight className="inline-icon" aria-hidden="true" />
              </span>
            </Link>
          ))}
        </div>
      </div>

      <div className="section-block">
        <div className="section-title-row">
          <h2 className="section-heading">Astronomia e Foguetes</h2>
        </div>

        <div className="upcoming-rows">
          {OLIMPIADAS_ASTRONOMIA_ITEMS.map((item) => (
            <Link key={item.to} to={item.to} className="upcoming-row">
              <span className="upcoming-row-logo">
                {item.to.endsWith("/oba") && <ObaEmblem />}
                {item.to.endsWith("/obafog") && <ObafogEmblem />}
              </span>
              <div className="upcoming-row-body">
                <strong>{item.label}</strong>
                <p>{item.description}</p>
              </div>
              <div className="upcoming-row-end">
                <span className="olympiad-item-cta">
                  <span>Acessar guia</span>
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </span>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </section>
  );
}
