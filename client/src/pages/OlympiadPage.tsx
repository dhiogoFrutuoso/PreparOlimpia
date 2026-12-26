import { useEffect, useState } from "react";
import {
  LuArrowLeft,
  LuArrowRight,
  LuArrowUpRight,
  LuBrain,
  LuCircleCheck,
  LuFileText,
  LuLightbulb,
} from "react-icons/lu";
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
} from "../components/Emblems";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { useAuth } from "../context/AuthContext";
import { OLYMPIADS_FALLBACK } from "../data/olympiads";
import { api } from "../lib/api";
import type { OlympiadInfo, OlympiadSlug } from "../types";

export function OlympiadPage({ slug }: { slug: OlympiadSlug }) {
  const [data, setData] = useState<OlympiadInfo>(OLYMPIADS_FALLBACK[slug]);
  const { isKeyChecked, toggleChecklistKey, user } = useAuth();

  useEffect(() => {
    setData(OLYMPIADS_FALLBACK[slug]);
    let cancelled = false;
    api
      .getOlympiad(slug)
      .then((res) => {
        if (!cancelled) setData(res);
      })
      .catch(() => {
        // Fallback metadata already rendered
      });
    return () => {
      cancelled = true;
    };
  }, [slug]);

  const primaryLink = data.links.find((l) => l.primary) || data.links[0];
  const secondaryLinks = data.links.filter((l) => l !== primaryLink);
  const gridColsClass = data.levels.length === 4 ? "cols-4" : "cols-3";

  const logoElement = (
    <div className="olympiad-logo-tile">
      {slug === "mandacaru" && <MandacaruEmblem />}
      {slug === "canguru" && <CanguruEmblem />}
      {slug === "obmep" && <ObmepLogo />}
      {slug === "obm" && <ObmLogo />}
      {slug === "cactus" && <CactusEmblem />}
      {slug === "omif" && <OmifEmblem />}
      {slug === "oba" && <ObaEmblem />}
      {slug === "obafog" && <ObafogEmblem />}
    </div>
  );

  const subjectLabel = data.subjectLabel || "Olimpíada de Matemática";
  const showPrepSteps = slug === "mandacaru" || slug === "canguru";

  return (
    <section className="view active" aria-labelledby={`title-${slug}`}>
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Olimpíadas", to: "/olimpiadas" },
          { label: data.title },
        ]}
      />
      <div className={`olympiad-hero${slug === "obm" ? " reverse-mobile" : ""}`}>
        {slug !== "obm" && logoElement}
        {slug !== "obm" && <div className="vertical-divider" aria-hidden="true" />}

        <div>
          <span className="eyebrow">— {subjectLabel} —</span>
          <h1 id={`title-${slug}`}>{data.title}</h1>
          <p className="hero-subline">{data.subtitle}</p>
        </div>

        {slug === "obm" && (
          <>
            <div className="vertical-divider" aria-hidden="true" />
            {logoElement}
          </>
        )}
      </div>

      <div className="glass-panel">
        <p className="panel-lead">{data.description}</p>
      </div>

      <div className="glass-panel">
        <h2 className="section-heading">Conheça os níveis oficiais</h2>
        <div className={`sublevel-grid ${gridColsClass}`}>
          {data.levels.map((level) => (
            <div key={level.label} className="sublevel-card">
              {level.badge ? (
                <span className="mini-pill">{level.badge}</span>
              ) : (
                <strong>{level.label}</strong>
              )}
              <span>{level.grades}</span>
            </div>
          ))}
        </div>
      </div>

      {showPrepSteps && (
        <div className="glass-panel">
          <h2 className="section-heading">Prepare-se para a prova</h2>
          <div className="prep-grid">
            <div className="prep-step">
              <LuFileText aria-hidden="true" />
              <span>
                Resolva provas
                <br />
                anteriores
              </span>
            </div>
            <div className="prep-step">
              <LuCircleCheck aria-hidden="true" />
              <span>
                Confira os
                <br />
                gabaritos
              </span>
            </div>
            <div className="prep-step">
              <LuBrain aria-hidden="true" />
              <span>
                Treine seu
                <br />
                raciocínio
              </span>
            </div>
          </div>
        </div>
      )}

      {primaryLink && (
        <div className="cta-stack">
          <Link to={`/olimpiadas/${slug}/provas`} className="btn-cta-lg">
            <LuFileText aria-hidden="true" />
            <span>{data.pastExamsCtaLabel || "Ver provas antigas organizadas"}</span>
          </Link>

          {data.activitiesLink && (
            <Link to={data.activitiesLink.to} className="btn-outline-light">
              <span>{data.activitiesLink.label}</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
          )}

          <div className="secondary-links">
            <a
              href={primaryLink.url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn-outline-light"
            >
              <span>{primaryLink.label}</span>
              <LuArrowUpRight className="inline-icon" aria-hidden="true" />
            </a>
            {secondaryLinks.map((link) => (
              <a
                key={link.url}
                href={link.url}
                target="_blank"
                rel="noopener noreferrer"
                className="btn-outline-light"
              >
                <span>{link.label}</span>
                <LuArrowUpRight className="inline-icon" aria-hidden="true" />
              </a>
            ))}
          </div>

          <p className="cta-note">{data.copyrightNote}</p>
        </div>
      )}

      <div className={slug === "obmep" ? "light-card tips-card" : "glass-panel tips-panel-dark"}>
        <div className="tips-header">
          <span className="bulb-icon" aria-hidden="true">
            <LuLightbulb />
          </span>
          <h2>Dicas de Preparação</h2>
        </div>
        <ul className="checklist">
          {data.tips.map((tip, index) => {
            const key = `${slug}-${index + 1}`;
            return (
              <li key={key}>
                <label>
                  <input
                    type="checkbox"
                    checked={isKeyChecked(key)}
                    onChange={() => toggleChecklistKey(key)}
                  />
                  <span>{tip}</span>
                </label>
              </li>
            );
          })}
        </ul>
        <p className="checklist-hint">
          {user
            ? "Seu progresso está sincronizado com sua conta PreparOlímpia."
            : "Seu progresso fica salvo neste navegador. Faça login para sincronizar no MongoDB."}
        </p>
      </div>

      <div className="back-wrap">
        <Link to="/olimpiadas" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Olimpíadas</span>
        </Link>
      </div>
      <div className="tagline-row">
        <span className="tagline-line" />
        <p>Estude, pratique e evolua!</p>
        <span className="tagline-line" />
      </div>
    </section>
  );
}
