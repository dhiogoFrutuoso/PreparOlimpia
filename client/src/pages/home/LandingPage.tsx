import { LuArrowDown, LuArrowRight } from "react-icons/lu";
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
    title: "Trilhas de Estudo",
    kicker: "Planos anuais por módulos",
    image: "/photos/trilhas.jpg",
    description:
      "Rotas completas separadas por módulos e semanas para OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG, com acompanhamento de metas e selos.",
    cta: "Ver trilhas",
    to: "/trilhas/todas",
  },
  {
    title: "Atividades e Questões",
    kicker: "Banco autoral · ENEM · Vestibulares · Concursos",
    image: "/photos/atividades.jpg",
    description:
      "Questões inéditas comentadas com fórmulas matemáticas, dicas sob demanda e filtros por assunto, olimpíada, ENEM, vestibulares e concursos.",
    cta: "Abrir atividades",
    to: "/atividades",
  },
  {
    title: "Simulados Cronometrados",
    kicker: "Treino no ritmo de prova",
    image: "/photos/simulados.jpg",
    description:
      "Monte simulados por competição ou mistos, controle o cronômetro regressivo e analise seu aproveitamento por tema e dificuldade.",
    cta: "Montar simulado",
    to: "/atividades/simulados",
  },
  {
    title: "Videoaulas e Cursos Online",
    kicker: "Recomendações gratuitas",
    image: "/photos/videoaulas.jpg",
    description:
      "Curadoria de aulas e cursos externos gratuitos (Portal da OBMEP, YouTube e Khan Academy) filtráveis por conteúdo, nível e duração.",
    cta: "Ver videoaulas",
    to: "/atividades/videoaulas",
  },
  {
    title: "Olimpíadas e Provas Oficiais",
    kicker: "8 competições organizadas",
    image: "/photos/olimpiadas.jpg",
    description:
      "Guias claros de níveis e links diretos para os portais oficiais de provas antigas e gabaritos de Mandacaru, Canguru, OBMEP, OBM, Cactus e OMIF.",
    cta: "Ver olimpíadas",
    to: "/olimpiadas",
  },
  {
    title: "Astronomia e Foguetes",
    kicker: "OBA e OBAFOG",
    image: "/photos/astronomia.jpg",
    description:
      "Tópicos do edital da OBA com filtros por subtópico e cursos práticos separados da OBAFOG sobre segurança, construção de foguetes e pontuação.",
    cta: "Abrir Astronomia",
    to: "/atividades/astronomia",
  },
];

const QUICK_OLYMPIADS = [
  { name: "Mandacaru", logo: "/logos/mandacaru.png", to: "/olimpiadas/mandacaru" },
  { name: "Canguru", logo: "/logos/canguru.webp", to: "/olimpiadas/canguru" },
  { name: "OBMEP", logo: "/logos/obmep.png", to: "/olimpiadas/obmep" },
  { name: "OBM", logo: "/logos/obm.png", to: "/olimpiadas/obm" },
  {
    name: "Cactus",
    logo: "/logos/cactus.png",
    to: "/olimpiadas/cactus",
    tint: true,
  },
  { name: "OMIF", logo: "/logos/omif.svg", to: "/olimpiadas/omif" },
  { name: "OBA", logo: "/logos/oba.png", to: "/olimpiadas/oba" },
  { name: "OBAFOG", logo: "/logos/obafog.png", to: "/olimpiadas/obafog" },
];

export function LandingPage() {
  return (
    <div className="koka-landing" aria-labelledby="hero-title">
      {/* 1. HERO MÁGICO (preservado conforme aprovado na Imagem 2) */}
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

      {/* 2. SOBRE A INICIATIVA — Editorial limpo, direto e sem cara de IA */}
      <section id="sobre" className="landing-clean-section" aria-labelledby="sobre-title">
        <div className="koka-container">
          <div className="landing-about-grid">
            <div className="landing-about-lead">
              <h2 id="sobre-title">
                Iniciativa gratuita e sem fins lucrativos
              </h2>
              <p>
                O PreparOlímpia existe com um objetivo direto: organizar o
                estudo de estudantes do Ensino Fundamental e Médio que querem
                participar de olimpíadas de Matemática, Astronomia e Foguetes —
                além de aproveitar essa base no ENEM, vestibulares e concursos.
              </p>
              <p>
                Não há mensalidades, planos pagos, venda de apostilas nem
                anúncios invasivos. Todo o acesso é aberto.
              </p>
            </div>

            <ul className="landing-principles-list">
              <li>
                <strong>100% gratuito, sem fins comerciais</strong>
                <p>
                  Qualquer estudante pode estudar trilhas, questões e simulados
                  sem pagar nada e sem precisar de cadastro prévio.
                </p>
              </li>
              <li>
                <strong>Links oficiais e respeito aos direitos autorais</strong>
                <p>
                  Não hospedamos PDFs de terceiros: cada prova antiga leva
                  diretamente ao portal da olimpíada organizadora. O banco de
                  questões da plataforma é autoral.
                </p>
              </li>
              <li>
                <strong>Progresso salvo no seu ritmo</strong>
                <p>
                  Seu avanço fica salvo no navegador automaticamente. Criar uma
                  conta gratuita é opcional e serve só para sincronizar entre
                  celular e computador.
                </p>
              </li>
            </ul>
          </div>
        </div>
      </section>

      {/* 3. VITRINE — Cards com fotos reais da internet */}
      <section
        id="explorar"
        className="landing-clean-section landing-showcase-band"
        aria-labelledby="vitrine-title"
      >
        <div className="koka-container">
          <header className="landing-section-head">
            <h2 id="vitrine-title">O que você encontra no PreparOlímpia</h2>
            <p>
              Escolha uma frente de estudo para começar agora mesmo.
            </p>
          </header>

          <div className="showcase-grid">
            {SHOWCASE_FEATURES.map((feat) => (
              <article key={feat.title} className="showcase-card">
                <div className="showcase-card-media">
                  <img src={feat.image} alt={feat.title} />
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
                  </div>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* 4. ACESSO DIRETO ÀS OLIMPÍADAS — Diretório prático com logos oficiais */}
      <section className="landing-clean-section" aria-labelledby="olimpiadas-dir-title">
        <div className="koka-container">
          <div className="landing-dir-head">
            <div>
              <h2 id="olimpiadas-dir-title">Olimpíadas contempladas</h2>
              <p>Acesse diretamente o guia de níveis e provas oficiais de cada competição.</p>
            </div>
            <Link to="/olimpiadas" className="landing-dir-all">
              <span>Ver todas</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </Link>
          </div>

          <div className="landing-olympiads-grid">
            {QUICK_OLYMPIADS.map((item) => (
              <Link key={item.name} to={item.to} className="landing-olympiad-tile">
                <span className="landing-olympiad-logo">
                  <img
                    src={item.logo}
                    alt={item.name}
                    className={item.tint ? "logo-cactus-tint" : undefined}
                  />
                </span>
                <span className="landing-olympiad-name">{item.name}</span>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
