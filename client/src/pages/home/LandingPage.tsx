import { Link } from "react-router-dom";
import { ComingSoonBadge } from "../../components/common/ComingSoonBadge";
import { NavIcon } from "../../components/common/NavIcon";
import {
  CanguruEmblem,
  MandacaruEmblem,
  ObmepObmBadge,
} from "../../components/Emblems";

export function LandingPage() {
  return (
    <section className="view active landing-view" aria-labelledby="hero-title">
      {/* 1. Hero */}
      <div className="hero-block">
        <div className="hero-copy">
          <div className="accent-bar" aria-hidden="true" />
          <div>
            <span className="eyebrow">Matemática • Olimpíadas • Provas</span>
            <h1 id="hero-title">
              Estude com foco e clareza para as{" "}
              <span className="text-gold">Olimpíadas!</span>
            </h1>
            <p className="hero-subtitle">
              O PreparOlímpia reúne guias, links oficiais de provas anteriores e
              prática organizada para você se preparar gratuitamente — do celular
              ou do computador.
            </p>
            <div className="hero-cta-row">
              <Link to="/olimpiadas" className="btn-gold">
                <span>Explorar Olimpíadas</span>
                <span aria-hidden="true">›</span>
              </Link>
              <a href="#por-que-existe" className="btn-outline-light">
                Entender o site
              </a>
            </div>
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

      {/* 2. Por que o PreparOlímpia existe */}
      <div id="por-que-existe" className="glass-panel landing-section">
        <h2 className="section-heading">Por que o PreparOlímpia existe?</h2>
        <p className="panel-lead">
          Estudar para olimpíadas e provas de matemática muitas vezes fica mais
          difícil do que deveria: provas espalhadas em vários sites, falta de um
          caminho claro por onde começar e materiais pagos. O{" "}
          <strong className="text-gold">PreparOlímpia</strong> existe para
          organizar essa jornada em um único lugar, gratuito e direto ao ponto.
        </p>

        <div className="contrast-grid">
          <div className="contrast-item">
            <span className="contrast-kicker">Menos confusão</span>
            <strong>Tudo organizado por categoria</strong>
            <p>
              Separação clara entre trilhas, olimpíadas e atividades práticas
              para você achar rápido o que precisa.
            </p>
          </div>
          <div className="contrast-item">
            <span className="contrast-kicker">Acesso gratuito</span>
            <strong>Sem barreiras ou assinaturas</strong>
            <p>
              Direcionamento direto para provas, gabaritos e portais oficiais,
              com espaço para questões autorais.
            </p>
          </div>
          <div className="contrast-item">
            <span className="contrast-kicker">Feito para o celular</span>
            <strong>Navegação pensada para o dia a dia</strong>
            <p>
              Interface leve, botões fáceis de tocar e atalhos rápidos para
              estudar em qualquer lugar.
            </p>
          </div>
        </div>
      </div>

      {/* 3. O que buscamos */}
      <div className="glass-panel landing-section">
        <h2 className="section-heading">O que o site busca entregar</h2>
        <div className="goals-grid">
          <div className="goal-card">
            <span className="goal-icon" aria-hidden="true">
              <NavIcon name="calculator" />
            </span>
            <div>
              <h3>Foco forte em Matemática</h3>
              <p>
                Preparação para olimpíadas (Mandacaru, Canguru, OBMEP e OBM) e
                expansão para conteúdos específicos, ENEM, vestibulares e
                concursos.
              </p>
            </div>
          </div>

          <div className="goal-card">
            <span className="goal-icon" aria-hidden="true">
              <NavIcon name="rocket" />
            </span>
            <div>
              <h3>Espaço para OBA e OBAFOG</h3>
              <p>
                Além da matemática, uma seção dedicada a Astronomia e Foguetes
                com preparo direcionado para a OBA e a OBAFOG.
              </p>
            </div>
          </div>

          <div className="goal-card">
            <span className="goal-icon" aria-hidden="true">
              <NavIcon name="route" />
            </span>
            <div>
              <h3>Evolução guiada por trilhas</h3>
              <p>
                Rotinas organizadas por objetivo para ajudar o estudante a
                manter constância e acompanhar o próprio avanço.
              </p>
            </div>
          </div>

          <div className="goal-card">
            <span className="goal-icon" aria-hidden="true">
              <NavIcon name="shield" />
            </span>
            <div>
              <h3>Fontes oficiais e transparência</h3>
              <p>
                Sem hospedar PDFs de terceiros: todo link aponta diretamente para
                os sites oficiais das competições.
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* 4. Como funciona */}
      <div className="glass-panel landing-section">
        <h2 className="section-heading">Como usar o site em 3 passos</h2>
        <ol className="steps-timeline">
          <li>
            <span className="step-number">1</span>
            <div>
              <strong>Escolha sua categoria</strong>
              <p>
                Comece por uma olimpíada específica, explore as trilhas de
                estudo ou vá direto para as atividades.
              </p>
            </div>
          </li>
          <li>
            <span className="step-number">2</span>
            <div>
              <strong>Consulte níveis, dicas e provas oficiais</strong>
              <p>
                Veja os níveis internos de cada prova, use o checklist de
                preparação e abra o banco oficial de edições anteriores.
              </p>
            </div>
          </li>
          <li>
            <span className="step-number">3</span>
            <div>
              <strong>Pratique e acompanhe sua evolução</strong>
              <p>
                Resolva questões por tema, modo misto ou prova alvo e salve seu
                progresso com uma conta gratuita.
              </p>
            </div>
          </li>
        </ol>
      </div>

      {/* 5. Explore por categoria */}
      <div className="landing-section">
        <div className="section-title-row">
          <h2 className="section-heading">Explore por categoria</h2>
        </div>

        <div className="level-cards-grid">
          <article className="level-card landing-category-card">
            <div className="level-card-badge-row">
              <span className="level-pill">Trilhas</span>
              <ComingSoonBadge compact />
            </div>
            <div className="landing-cat-icon" aria-hidden="true">
              <NavIcon name="route" className="landing-cat-svg" />
            </div>
            <h2>Trilhas de Estudo</h2>
            <p className="card-desc">
              Todas as trilhas, minhas trilhas e metas de progressão para o ano
              inteiro.
            </p>
            <Link to="/trilhas" className="btn-gold">
              <span>Ver subcategorias</span>
              <span aria-hidden="true">›</span>
            </Link>
          </article>

          <article className="level-card landing-category-card">
            <div className="level-card-badge-row">
              <span className="level-pill">Olimpíadas</span>
            </div>
            <div className="landing-emblem-row" aria-hidden="true">
              <MandacaruEmblem className="mini-emblem" />
              <CanguruEmblem className="mini-emblem" />
              <ObmepObmBadge />
            </div>
            <h2>Olimpíadas</h2>
            <p className="card-desc">
              Mandacaru, Canguru, OBMEP, OBM e em breve seção especial para OBA
              e OBAFOG.
            </p>
            <Link to="/olimpiadas" className="btn-gold">
              <span>Explorar</span>
              <span aria-hidden="true">›</span>
            </Link>
          </article>

          <article className="level-card landing-category-card">
            <div className="level-card-badge-row">
              <span className="level-pill">Atividades</span>
            </div>
            <div className="landing-cat-icon" aria-hidden="true">
              <NavIcon name="book" className="landing-cat-svg" />
            </div>
            <h2>Atividades</h2>
            <p className="card-desc">
              Matemática (conteúdos, mistos, ENEM, vestibulares, concursos) e em
              breve OBA/OBAFOG.
            </p>
            <Link to="/atividades" className="btn-gold">
              <span>Praticar</span>
              <span aria-hidden="true">›</span>
            </Link>
          </article>
        </div>
      </div>

      {/* 6. CTA Final */}
      <div className="glass-panel landing-cta-final text-center">
        <h2>Pronto para começar sua preparação?</h2>
        <p className="panel-lead">
          Explore gratuitamente agora mesmo ou crie sua conta para sincronizar
          seu progresso nos checklists de estudo.
        </p>
        <div className="hero-cta-row centered">
          <Link to="/olimpiadas" className="btn-gold">
            <span>Ir para Olimpíadas</span>
            <span aria-hidden="true">›</span>
          </Link>
          <Link to="/entrar" className="btn-outline-light">
            Criar conta gratuita
          </Link>
        </div>
      </div>
    </section>
  );
}
