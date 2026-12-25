import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  CanguruEmblem,
  MandacaruEmblem,
  ObmepSketch,
  ObmTriangleLogo,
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
        {slug === "mandacaru" && (
          <div className="olympiad-badge-icon">
            <MandacaruEmblem className="emblem-svg-lg" />
          </div>
        )}
        {slug === "canguru" && (
          <div className="olympiad-badge-icon">
            <CanguruEmblem color="#f7a018" className="emblem-svg-lg" />
          </div>
        )}
        {slug === "obmep" && (
          <div className="olympiad-badge-icon">
            <ObmepSketch color="#ffffff" />
          </div>
        )}

        {slug !== "obm" && <div className="vertical-divider" aria-hidden="true" />}

        <div>
          <span className="eyebrow">— Olimpíada de Matemática —</span>
          <h1 id={`title-${slug}`}>{data.title}</h1>
          <p className="hero-subline">{data.subtitle}</p>
        </div>

        {slug === "obm" && (
          <>
            <div className="vertical-divider" aria-hidden="true" />
            <div className="obm-badge-card" aria-hidden="true">
              <ObmTriangleLogo />
            </div>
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

      {slug !== "obmep" && slug !== "obm" && (
        <div className="glass-panel">
          <h2 className="section-heading">Prepare-se para a prova</h2>
          <div className="prep-grid">
            <div className="prep-step">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" />
                <path d="M14 2v6h6M8 13h8M8 17h5" />
              </svg>
              <span>
                Resolva provas
                <br />
                anteriores
              </span>
            </div>
            <div className="prep-step">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <circle cx="12" cy="12" r="9" />
                <path d="m8.5 12.5 2.5 2.5 4.5-5" />
              </svg>
              <span>
                Confira os
                <br />
                gabaritos
              </span>
            </div>
            <div className="prep-step">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 4.44-2Z" />
                <path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-4.44-2Z" />
              </svg>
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
          <a
            href={primaryLink.url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn-cta-lg"
          >
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" />
              <polyline points="15 3 21 3 21 9" />
              <line x1="10" y1="14" x2="21" y2="3" />
            </svg>
            <span>{primaryLink.label}</span>
          </a>

          {secondaryLinks.length > 0 && (
            <div className="secondary-links">
              {secondaryLinks.map((link) => (
                <a
                  key={link.url}
                  href={link.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="btn-outline-light"
                >
                  {link.label} ↗
                </a>
              ))}
            </div>
          )}

          <p className="cta-note">{data.copyrightNote}</p>
        </div>
      )}

      <div className={slug === "obmep" ? "light-card tips-card" : "glass-panel tips-panel-dark"}>
        <div className="tips-header">
          <span className="bulb-icon" aria-hidden="true">
            💡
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
          ← Voltar para Olimpíadas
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
