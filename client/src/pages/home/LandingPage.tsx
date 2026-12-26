import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import {
  CanguruEmblem,
  MandacaruEmblem,
  ObmepObmBadge,
} from "../../components/Emblems";

function GeometryDiagram() {
  return (
    <svg
      viewBox="0 0 320 260"
      className="hero-geometry-svg"
      role="img"
      aria-hidden="true"
    >
      {/* Coordinate axes */}
      <line x1="20" y1="210" x2="300" y2="210" stroke="rgba(216,228,251,0.28)" strokeWidth="1" />
      <line x1="60" y1="20" x2="60" y2="245" stroke="rgba(216,228,251,0.28)" strokeWidth="1" />

      {/* Parabola curve */}
      <path
        d="M 38 175 Q 160 15 282 175"
        fill="none"
        stroke="rgba(247,183,24,0.45)"
        strokeWidth="1.5"
        strokeDasharray="4 5"
      />

      {/* Circumscribed circle */}
      <circle
        cx="170"
        cy="132"
        r="78"
        fill="none"
        stroke="rgba(255,255,255,0.24)"
        strokeWidth="1.25"
      />

      {/* Inscribed right triangle */}
      <polygon
        points="92,132 248,132 198,60"
        fill="rgba(247,183,24,0.1)"
        stroke="#f7b718"
        strokeWidth="2"
        strokeLinejoin="round"
      />

      {/* Altitude dashed line */}
      <line
        x1="198"
        y1="60"
        x2="198"
        y2="132"
        stroke="rgba(255,255,255,0.6)"
        strokeWidth="1.2"
        strokeDasharray="3 4"
      />
      <rect
        x="190"
        y="124"
        width="8"
        height="8"
        fill="none"
        stroke="rgba(255,255,255,0.75)"
        strokeWidth="1"
      />

      {/* Vertices */}
      <circle cx="92" cy="132" r="4" fill="#ffcb38" />
      <circle cx="248" cy="132" r="4" fill="#ffcb38" />
      <circle cx="198" cy="60" r="4" fill="#f4f7ff" />
      <circle cx="170" cy="132" r="3" fill="rgba(255,255,255,0.75)" />

      {/* Crisp annotations */}
      <text x="76" y="150" fill="#dbe6fb" fontFamily="JetBrains Mono, monospace" fontSize="11">A</text>
      <text x="253" y="150" fill="#dbe6fb" fontFamily="JetBrains Mono, monospace" fontSize="11">B</text>
      <text x="195" y="47" fill="#ffcb38" fontFamily="JetBrains Mono, monospace" fontSize="11">C</text>
      <text x="206" y="99" fill="rgba(219,230,251,0.78)" fontFamily="JetBrains Mono, monospace" fontSize="10">h</text>
      <text x="150" y="149" fill="rgba(219,230,251,0.68)" fontFamily="JetBrains Mono, monospace" fontSize="10">r</text>
      <text x="86" y="230" fill="rgba(219,230,251,0.6)" fontFamily="JetBrains Mono, monospace" fontSize="10">
        a² + b² = c²
      </text>
      <text x="220" y="230" fill="rgba(247,183,24,0.85)" fontFamily="JetBrains Mono, monospace" fontSize="10">
        f(x) = ax² + bx
      </text>
    </svg>
  );
}

export function LandingPage() {
  return (
    <section className="view active landing-view" aria-labelledby="hero-title">
      {/* 1. Open Editorial Hero */}
      <div className="hero-block">
        <div className="hero-copy">
          <h1 id="hero-title">
            Matemática de olimpíada,{" "}
            <span className="text-gold">organizada de verdade.</span>
          </h1>
          <p className="hero-subtitle">
            O PreparOlímpia reúne guias de prova, links oficiais de edições
            anteriores e treino por categoria para quem estuda pelo celular ou
            pelo computador — sem pagar nada.
          </p>
          <div className="hero-cta-row">
            <Link to="/olimpiadas" className="btn-gold">
              <span>Explorar Olimpíadas</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
            <a href="#motivo" className="btn-outline-light">
              Por que o site existe
            </a>
          </div>
        </div>

        <div className="hero-diagram" aria-hidden="true">
          <GeometryDiagram />
        </div>
      </div>

      {/* 2. Open Split Section — Why it exists */}
      <section id="motivo" className="editorial-split" aria-labelledby="motivo-title">
        <div className="editorial-split-lead">
          <h2 id="motivo-title" className="editorial-heading">
            Por que o PreparOlímpia existe
          </h2>
          <p>
            Quem começa a estudar para olimpíadas geralmente perde tempo
            procurando provas em sites diferentes, sem saber qual nível fazer ou
            que assunto revisar primeiro.
          </p>
          <p>
            A proposta aqui é simples: reunir o que realmente importa em uma
            estrutura limpa, gratuita e fácil de usar no dia a dia.
          </p>
        </div>

        <ul className="hairline-list">
          <li>
            <span className="mono-index">01</span>
            <div>
              <strong>Sem bagunça de categorias</strong>
              <p>
                Trilhas, olimpíadas e atividades separadas de forma direta, sem
                misturar níveis diferentes no mesmo menu.
              </p>
            </div>
          </li>
          <li>
            <span className="mono-index">02</span>
            <div>
              <strong>Acesso direto e gratuito</strong>
              <p>
                Todos os links apontam para os portais oficiais das provas e
                gabaritos, sem hospedar PDFs de terceiros.
              </p>
            </div>
          </li>
          <li>
            <span className="mono-index">03</span>
            <div>
              <strong>Confortável no celular</strong>
              <p>
                Barra inferior fixa, menu agrupado em gaveta e leitura confortável
                para estudar em qualquer lugar.
              </p>
            </div>
          </li>
        </ul>
      </section>

      {/* 3. Solid Light Editorial Band — What the site seeks */}
      <section className="paper-band" aria-labelledby="busca-title">
        <div className="paper-band-header">
          <h2 id="busca-title">O que o site busca entregar</h2>
          <p>
            Foco principal em Matemática, com uma seção própria dedicada a
            Astronomia e Foguetes.
          </p>
        </div>

        <div className="paper-grid">
          <div className="paper-cell">
            <h3>Olimpíadas de Matemática</h3>
            <p>
              Guias objetivos, níveis internos oficiais e provas anteriores de
              Mandacaru, Canguru, OBMEP e OBM.
            </p>
          </div>
          <div className="paper-cell">
            <h3>ENEM, Vestibulares e Concursos</h3>
            <p>
              Expansão organizada dentro de Atividades de Matemática para quem
              quer aproveitar a mesma base em outras provas.
            </p>
          </div>
          <div className="paper-cell">
            <h3>OBA e OBAFOG</h3>
            <p>
              Seção separada para Astronomia, Astronáutica e Foguetes — tanto no
              catálogo de olimpíadas quanto nas atividades.
            </p>
          </div>
          <div className="paper-cell">
            <h3>Evolução contínua</h3>
            <p>
              Checklists salvos na conta hoje e, nas próximas etapas, trilhas
              guiadas, conteúdos por tema, simulados e videoaulas gratuitas.
            </p>
          </div>
        </div>
      </section>

      {/* 4. Explore Categories */}
      <section className="open-section" aria-labelledby="categorias-title">
        <div className="open-section-head">
          <h2 id="categorias-title" className="editorial-heading">
            Comece por uma categoria
          </h2>
          <p>
            Cada página mostra suas subcategorias logo de cara para você não
            ficar perdido no menu.
          </p>
        </div>

        <div className="entry-grid">
          <Link to="/olimpiadas" className="entry-card entry-card-featured">
            <div className="entry-emblems" aria-hidden="true">
              <MandacaruEmblem className="mini-emblem" />
              <CanguruEmblem className="mini-emblem" />
              <ObmepObmBadge />
            </div>
            <h3>Olimpíadas</h3>
            <p>
              Mandacaru, Canguru, OBMEP, OBM, OBA e OBAFOG com guias, níveis e
              links oficiais.
            </p>
            <span className="entry-link-cta">
              <span>Explorar olimpíadas</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </span>
          </Link>

          <Link to="/atividades" className="entry-card">
            <span className="mono-index dark">A</span>
            <h3>Atividades</h3>
            <p>
              Matemática (conteúdos, mistos, olimpíadas, ENEM, vestibulares e
              concursos) e Astronomia/Foguetes.
            </p>
            <span className="entry-link-cta">
              <span>Abrir atividades</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </span>
          </Link>

          <Link to="/trilhas" className="entry-card entry-card-muted">
            <div className="entry-card-meta">
              <span className="mono-index dark">T</span>
              <ComingSoonBadge compact />
            </div>
            <h3>Trilhas de Estudo</h3>
            <p>
              Todas as trilhas, minhas trilhas e metas semanais organizadas por
              prova.
            </p>
            <span className="entry-link-cta">
              <span>Ver prévia</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </span>
          </Link>
        </div>
      </section>

      {/* 5. Open 3-step horizontal strip */}
      <section className="open-section steps-strip" aria-labelledby="passos-title">
        <h2 id="passos-title" className="editorial-heading">
          Como usar na prática
        </h2>
        <ol className="editorial-steps">
          <li>
            <span className="mono-step">01</span>
            <strong>Escolha a prova ou tema</strong>
            <p>Entre em Olimpíadas, Atividades ou Trilhas e veja as subopções.</p>
          </li>
          <li>
            <span className="mono-step">02</span>
            <strong>Abra provas oficiais e dicas</strong>
            <p>Confira os níveis corretos da competição e marque o checklist.</p>
          </li>
          <li>
            <span className="mono-step">03</span>
            <strong>Treine com regularidade</strong>
            <p>Resolva questões mistas e salve seu progresso com conta gratuita.</p>
          </li>
        </ol>
      </section>

      {/* 6. Simple Closing CTA */}
      <section className="closing-strip">
        <div>
          <h2>Comece agora, mesmo sem cadastro.</h2>
          <p>
            Crie uma conta gratuita só quando quiser sincronizar seus checklists
            entre o celular e o computador.
          </p>
        </div>
        <div className="hero-cta-row">
          <Link to="/olimpiadas" className="btn-gold">
            <span>Ir para Olimpíadas</span>
            <LuArrowRight className="inline-icon" aria-hidden="true" />
          </Link>
          <Link to="/entrar" className="btn-outline-light">
            Criar conta
          </Link>
        </div>
      </section>
    </section>
  );
}
