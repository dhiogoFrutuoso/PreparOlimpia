import { Link } from "react-router-dom";
import { CanguruEmblem, MandacaruEmblem, ObmepObmBadge } from "../components/Emblems";

export function HomePage() {
  return (
    <section className="view active" aria-labelledby="hero-title">
      <div className="hero-block">
        <div className="hero-copy">
          <div className="accent-bar" aria-hidden="true" />
          <div>
            <h1 id="hero-title">
              Prepare-se para
              <br />
              as <span className="text-gold">Olimpíadas!</span>
            </h1>
            <p className="hero-subtitle">
              Estude, treine e desafie seus conhecimentos com a gente! Curadoria gratuita com acesso direto às provas e gabaritos oficiais.
            </p>
          </div>
        </div>

        <div className="hero-trophy" aria-hidden="true">
          <svg viewBox="0 0 220 220" className="trophy-glow-svg">
            <defs>
              <linearGradient id="trophyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stopColor="#ffe47a" stopOpacity="0.88" />
                <stop offset="55%" stopColor="#f5b316" stopOpacity="0.58" />
                <stop offset="100%" stopColor="#c98000" stopOpacity="0.22" />
              </linearGradient>
              <radialGradient id="trophyAura" cx="50%" cy="45%" r="50%">
                <stop offset="0%" stopColor="#ffc83b" stopOpacity="0.45" />
                <stop offset="100%" stopColor="#ffc83b" stopOpacity="0" />
              </radialGradient>
            </defs>
            <circle cx="110" cy="100" r="88" fill="url(#trophyAura)" />
            <path
              d="M72 42h76v16h26v18c0 22-14 38-34 42-6 12-16 20-25 23v27h24c4 0 8 3 8 8v8H73v-8c0-5 4-8 8-8h24v-27c-9-3-19-11-25-23-20-4-34-20-34-42V58h26V42Zm-10 30v4c0 12 7 22 17 26-4-10-6-20-7-30H62Zm96 0h-10c-1 10-3 20-7 30 10-4 17-14 17-26v-4Z"
              fill="url(#trophyGrad)"
            />
          </svg>
        </div>
      </div>

      <div className="level-cards-grid">
        <article className="level-card">
          <span className="level-pill">Nível 1</span>
          <div className="level-emblem">
            <MandacaruEmblem />
          </div>
          <h2>
            Olimpíada
            <br />
            Mandacaru
          </h2>
          <p className="card-desc">
            Raciocínio lógico e cultura nordestina para Fundamental e Médio.
          </p>
          <Link to="/nivel-1" className="btn-gold">
            <span>Acessar</span>
            <span aria-hidden="true">›</span>
          </Link>
        </article>

        <article className="level-card">
          <span className="level-pill">Nível 2</span>
          <div className="level-emblem">
            <CanguruEmblem />
          </div>
          <h2>
            Olimpíada
            <br />
            Canguru
          </h2>
          <p className="card-desc">
            Competição internacional com desafios criativos de múltipla escolha.
          </p>
          <Link to="/nivel-2" className="btn-gold">
            <span>Acessar</span>
            <span aria-hidden="true">›</span>
          </Link>
        </article>

        <article className="level-card">
          <span className="level-pill">Nível 3</span>
          <div className="level-emblem level-emblem-obmep-obm">
            <ObmepObmBadge />
          </div>
          <h2>
            OBMEP
            <br />
            &amp; OBM
          </h2>
          <p className="card-desc">
            As maiores olimpíadas nacionais de matemática do Brasil.
          </p>
          <Link to="/nivel-3" className="btn-gold">
            <span>Acessar</span>
            <span aria-hidden="true">›</span>
          </Link>
        </article>
      </div>

      <div className="features-bar" aria-label="Recursos de preparação">
        <Link to="/questoes" className="feature-item feature-link">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 4.44-2Z" />
            <path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-4.44-2Z" />
          </svg>
          <span>
            Questões
            <br />
            Autorais
          </span>
        </Link>
        <div className="feature-item">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <rect x="2" y="3" width="20" height="14" rx="2" />
            <path d="M8 21h8M12 17v4" />
            <path d="m10 8 5 2.5L10 13V8Z" />
          </svg>
          <span>
            Simulados
            <br />
            e Treinos
          </span>
        </div>
        <div className="feature-item">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M3 3v18h18" />
            <path d="M7 16v-4M12 16V9M17 16v-7" />
            <path d="m7 9 5-4 5 2" />
          </svg>
          <span>
            Dicas e
            <br />
            Estratégias
          </span>
        </div>
        <div className="feature-item">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" />
          </svg>
          <span>
            Desenvolva
            <br />
            seu Potencial
          </span>
        </div>
      </div>
    </section>
  );
}
