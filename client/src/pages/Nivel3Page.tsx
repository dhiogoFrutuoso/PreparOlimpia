import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { ObmepSketch, ObmInfinityLogo } from "../components/Emblems";

export function Nivel3Page() {
  return (
    <section className="view active" aria-labelledby="nivel3-title">
      <div className="olympiad-hero centered-hero">
        <div className="trophy-line-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="#ffffff" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
            <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6" />
            <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18" />
            <path d="M4 22h16" />
            <path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22" />
            <path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22" />
            <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z" />
            <circle cx="12" cy="8" r="2" fill="#f7b718" stroke="#f7b718" />
          </svg>
        </div>
        <div>
          <span className="eyebrow">— Nível 3 —</span>
          <h1 id="nivel3-title">
            Escolha sua
            <br />
            <span className="text-gold">Olimpíada</span>
          </h1>
        </div>
      </div>

      <div className="glass-panel narrow-panel text-center">
        <p className="panel-lead">
          No Nível 3, você pode se preparar para a <strong className="text-gold">OBMEP</strong> ou a{" "}
          <strong className="text-gold">OBM</strong>.
          <br />
          Escolha a competição que deseja estudar:
        </p>
      </div>

      <div className="choice-stack">
        <article className="choice-card">
          <div className="choice-logo" aria-hidden="true">
            <ObmepSketch />
          </div>
          <div className="choice-divider" aria-hidden="true" />
          <div className="choice-body">
            <h2>OBMEP</h2>
            <p>Olimpíada Brasileira de Matemática das Escolas Públicas.</p>
            <Link to="/obmep" className="btn-gold wide">
              <span>Selecionar OBMEP</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
          </div>
        </article>

        <article className="choice-card">
          <div className="choice-logo" aria-hidden="true">
            <ObmInfinityLogo />
          </div>
          <div className="choice-divider" aria-hidden="true" />
          <div className="choice-body">
            <h2>OBM</h2>
            <p>Olimpíada Brasileira de Matemática.</p>
            <Link to="/obm" className="btn-gold wide">
              <span>Selecionar OBM</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
          </div>
        </article>
      </div>

      <div className="tagline-row">
        <span className="tagline-line" />
        <p>Prepare-se, estude e evolua!</p>
        <span className="tagline-line" />
      </div>
    </section>
  );
}
