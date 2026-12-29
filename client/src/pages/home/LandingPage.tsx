import {
  LuArrowDown,
  LuArrowRight,
  LuBookOpen,
  LuClock,
  LuCompass,
  LuPlay,
  LuRocket,
  LuTrophy,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { BrandLogo } from "../../components/BrandLogo";

const FLOATING_FORMULAS = [
  { content: <>e<sup>iπ</sup> + 1 = 0</>, pos: "f1" },
  { content: <>a<sup>2</sup> + b<sup>2</sup> = c<sup>2</sup></>, pos: "f2" },
  { content: <>φ = (1 + √5) / 2</>, pos: "f3" },
  { content: <>Σ 1/n<sup>2</sup> = π<sup>2</sup>/6</>, pos: "f4" },
  { content: <>V − A + F = 2</>, pos: "f5" },
  { content: <>F = G · m<sub>1</sub>m<sub>2</sub> / r<sup>2</sup></>, pos: "f6" },
];

const SHOWCASE_FEATURES = [
  {
    title: "TRILHAS DE ESTUDO",
    kicker: "PLANOS ANUAIS",
    image: "/art/track-obmep.jpg",
    description:
      "Rotas completas separadas por módulos e semanas para OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG, com acompanhamento de progresso e selos.",
    cta: "Explorar trilhas",
    to: "/trilhas/todas",
    icon: LuCompass,
  },
  {
    title: "ATIVIDADES E QUESTÕES",
    kicker: "BANCO AUTORAL · ENEM · VESTIBULARES",
    image: "/art/track-canguru.jpg",
    description:
      "Resolva questões autorais interativas com fórmulas em KaTeX, dicas sob demanda e resoluções comentadas por tema, competição, ENEM ou concursos.",
    cta: "Abrir atividades",
    to: "/atividades",
    icon: LuBookOpen,
  },
  {
    title: "SIMULADOS CRONOMETRADOS",
    kicker: "RITMO REAL DE PROVA",
    image: "/art/track-obm.jpg",
    description:
      "Monte simulados personalizados por olimpíada ou mistos, controle o tempo regressivo e confira seu desempenho detalhado por tema e dificuldade.",
    cta: "Montar simulado",
    to: "/atividades/simulados",
    icon: LuClock,
  },
  {
    title: "VIDEOAULAS E CURSOS ONLINE",
    kicker: "CURADORIA GRATUITA",
    image: "/art/track-mandacaru.jpg",
    description:
      "Recomendações organizadas de videoaulas e cursos externos gratuitos (Portal da OBMEP, YouTube e Khan Academy) filtráveis por assunto e duração.",
    cta: "Ver videoaulas",
    to: "/atividades/videoaulas",
    icon: LuPlay,
  },
  {
    title: "OLIMPÍADAS E PROVAS OFICIAIS",
    kicker: "8 COMPETIÇÕES CATALOGADAS",
    image: "/art/hero-mathmagic.jpg",
    description:
      "Guias claros de níveis e links diretos para os portais oficiais de provas antigas e gabaritos de Mandacaru, Canguru, OBMEP, OBM, Cactus e OMIF.",
    cta: "Ver olimpíadas",
    to: "/olimpiadas",
    icon: LuTrophy,
  },
  {
    title: "ASTRONOMIA E FOGUETES",
    kicker: "OBA & OBAFOG",
    image: "/art/track-oba.jpg",
    description:
      "Estude os 6 blocos do edital da OBA por subtópico e acesse cursos práticos separados da OBAFOG sobre segurança, construção de foguetes e pontuação.",
    cta: "Abrir Astronomia",
    to: "/atividades/astronomia",
    icon: LuRocket,
  },
];

const TIMELINE_PILLARS = [
  {
    side: "left",
    title: "100% Gratuito e Sem Fins Lucrativos",
    body: "O PreparOlímpia é uma iniciativa educacional independente e sem fins lucrativos. Nenhum conteúdo é vendido, trancado atrás de assinaturas ou poluído com anúncios — o único objetivo é ajudar estudantes a evoluírem de verdade.",
  },
  {
    side: "right",
    title: "Curadoria Oficial e Banco Autoral",
    body: "Seguimos rigorosamente o respeito aos direitos autorais: nunca hospedamos PDFs de terceiros. Todas as provas antigas apontam diretamente para os portais oficiais das olimpíadas, enquanto as questões interativas e resoluções comentadas são próprias.",
  },
  {
    side: "left",
    title: "Da Descoberta ao Pódio no Seu Ritmo",
    body: "Você pode começar a estudar agora mesmo sem criar conta. Se quiser sincronizar seu avanço em trilhas, simulados, questões e metas semanais entre celular e computador, basta criar uma conta gratuita.",
  },
];

export function LandingPage() {
  return (
    <div className="koka-landing" aria-labelledby="hero-title">
      {/* 1. HERO MÁGICO — Logo centralizada + Universo Matemático */}
      <section className="koka-hero">
        <div
          className="koka-hero-bg"
          style={{ backgroundImage: 'url("/art/hero-mathmagic.jpg")' }}
          aria-hidden="true"
        />
        <div className="koka-hero-vignette" aria-hidden="true" />

        <div className="koka-floating-formulas" aria-hidden="true">
          {FLOATING_FORMULAS.map((item) => (
            <span key={item.pos} className={`koka-formula ${item.pos}`}>
              {item.content}
            </span>
          ))}
        </div>

        <div className="koka-hero-content">
          <div className="koka-hero-logo">
            <BrandLogo light />
          </div>

          <h1 id="hero-title" className="koka-hero-title">
            O UNIVERSO DA <span className="koka-gold">MATEMÁTICA</span> E DAS{" "}
            <span className="koka-gold">OLIMPÍADAS</span>
          </h1>

          <p className="koka-hero-subtitle">
            Uma iniciativa gratuita e sem fins lucrativos reunindo trilhas de
            estudo, provas oficiais anteriores, banco interativo de questões,
            simulados cronometrados e videoaulas selecionadas.
          </p>

          <div className="koka-hero-actions">
            <Link to="/trilhas/todas" className="koka-btn-primary">
              <span>Explorar Trilhas</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
            <a href="#sobre" className="koka-btn-ghost">
              <span>Conhecer a iniciativa</span>
              <LuArrowDown className="inline-icon" aria-hidden="true" />
            </a>
          </div>
        </div>
      </section>

      {/* 2. SOBRE — Iniciativa Sem Fins Lucrativos (Timeline Dourada Estilo KokaSouls) */}
      <section id="sobre" className="koka-section koka-about-section" aria-labelledby="sobre-title">
        <div className="koka-divider-line" aria-hidden="true" />

        <div className="koka-container">
          <header className="koka-section-header">
            <h2 id="sobre-title" className="koka-section-title">
              UMA INICIATIVA <span className="koka-gold">SEM FINS LUCRATIVOS</span>
            </h2>
            <p className="koka-section-lead">
              Feita para tornar a preparação para olimpíadas de Matemática,
              Astronomia e Foguetes clara, organizada e acessível para qualquer
              estudante.
            </p>
          </header>

          <div className="koka-timeline">
            {TIMELINE_PILLARS.map((pillar, index) => (
              <article
                key={pillar.title}
                className={`koka-timeline-card is-${pillar.side}`}
              >
                <span className="koka-timeline-index tabular-num">
                  0{index + 1}
                </span>
                <h3>{pillar.title}</h3>
                <p>{pillar.body}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* 3. VITRINE — Cards do Que Tem no Site (Fundo Cósmico + Estilo Imagem 3) */}
      <section
        id="explorar"
        className="koka-section koka-showcase-section"
        aria-labelledby="vitrine-title"
      >
        <div
          className="koka-showcase-bg"
          style={{ backgroundImage: 'url("/art/cosmos-showcase.jpg")' }}
          aria-hidden="true"
        />
        <div className="koka-showcase-overlay" aria-hidden="true" />

        <div className="koka-container koka-showcase-inner">
          <header className="koka-section-header">
            <h2 id="vitrine-title" className="koka-section-title">
              TUDO O QUE VOCÊ ENCONTRA NO{" "}
              <span className="koka-gold">PREPAROLÍMPIA</span>
            </h2>
            <p className="koka-section-lead">
              Escolha por onde começar: trilhas guiadas, questões interativas,
              simulados, videoaulas gratuitas ou provas oficiais.
            </p>
          </header>

          <div className="showcase-grid">
            {SHOWCASE_FEATURES.map((feat) => {
              const Icon = feat.icon;
              return (
                <article key={feat.title} className="showcase-card">
                  <div className="showcase-card-media">
                    <img
                      src={feat.image}
                      alt={feat.title}
                    />
                  </div>

                  <div className="showcase-card-body">
                    <header className="showcase-card-head">
                      <h3>{feat.title}</h3>
                      <p className="showcase-card-kicker">{feat.kicker}</p>
                    </header>

                    <div className="showcase-card-box">
                      <p>{feat.description}</p>
                    </div>

                    <div className="showcase-card-footer">
                      <Link to={feat.to} className="showcase-card-btn">
                        <span>{feat.cta}</span>
                        <LuArrowRight className="inline-icon" aria-hidden="true" />
                      </Link>
                      <span className="showcase-card-icon-badge" aria-hidden="true">
                        <Icon />
                      </span>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </section>

      {/* 4. NÚMEROS REAIS & CHAMADA FINAL */}
      <section className="koka-section koka-closing-section" aria-labelledby="cta-final-title">
        <div className="koka-divider-line" aria-hidden="true" />

        <div className="koka-container">
          <div className="koka-stats-bar tabular-num">
            <div className="koka-stat">
              <strong>8</strong>
              <span>Competições organizadas</span>
            </div>
            <div className="koka-stat">
              <strong>445+</strong>
              <span>Provas oficiais catalogadas</span>
            </div>
            <div className="koka-stat">
              <strong>6</strong>
              <span>Trilhas anuais em módulos</span>
            </div>
            <div className="koka-stat">
              <strong>100%</strong>
              <span>Gratuito e sem fins lucrativos</span>
            </div>
          </div>

          <div className="koka-closing-box">
            <h2 id="cta-final-title" className="koka-section-title">
              COMECE A ESTUDAR <span className="koka-gold">AGORA MESMO</span>
            </h2>
            <p className="koka-section-lead">
              Explore as olimpíadas e atividades livremente, ou crie uma conta
              gratuita para salvar seu histórico e suas metas semanais.
            </p>
            <div className="koka-hero-actions">
              <Link to="/olimpiadas" className="koka-btn-primary">
                <span>Explorar Olimpíadas</span>
                <LuArrowRight className="inline-icon" aria-hidden="true" />
              </Link>
              <Link to="/entrar" className="koka-btn-ghost">
                <span>Criar conta gratuita</span>
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
