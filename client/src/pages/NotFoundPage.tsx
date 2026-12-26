import { LuArrowLeft, LuArrowRight } from "react-icons/lu";
import { Link, useLocation } from "react-router-dom";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { useDocumentMeta } from "../components/common/RouteMeta";

const RECOVERY_LINKS = [
  {
    index: "01",
    title: "Olimpíadas de Matemática",
    description:
      "Guias de preparação, níveis oficiais e checklists para Mandacaru, Canguru, OBMEP e OBM.",
    to: "/olimpiadas",
    cta: "Abrir catálogo",
  },
  {
    index: "02",
    title: "Astronomia e Foguetes",
    description:
      "Seção dedicada à OBA (6 categorias do edital) e à OBAFOG (roteiros para os modelos 1 a 7).",
    to: "/atividades/astronomia",
    cta: "Explorar OBA e OBAFOG",
  },
  {
    index: "03",
    title: "Banco de Questões Mistos",
    description:
      "Questões autorais com correção imediata, dicas, solução comentada passo a passo e fórmulas KaTeX.",
    to: "/atividades/matematica/mistos",
    cta: "Resolver questões",
  },
  {
    index: "04",
    title: "Provas Antigas Oficiais",
    description:
      "Acesso direto às provas, gabaritos e regulamentos publicados pelos portais oficiais da OBMEP e demais provas.",
    to: "/olimpiadas/obmep/provas",
    cta: "Ver provas oficiais",
  },
  {
    index: "05",
    title: "Contato e aviso de link quebrado",
    description:
      "Se você chegou aqui por um link interno ou externo com problema, avise para corrigirmos.",
    to: "/contato",
    cta: "Enviar mensagem",
  },
];

export function NotFoundPage() {
  const { pathname } = useLocation();

  useDocumentMeta({
    title: "Página não encontrada (404) — PreparOlímpia",
    description:
      "O endereço acessado não existe ou foi movido. Use os atalhos para voltar às olimpíadas, provas antigas ou banco de questões do PreparOlímpia.",
    robots: "noindex, follow",
  });

  return (
    <section
      className="view active editorial-section system-page"
      aria-labelledby="not-found-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Página não encontrada" },
        ]}
      />

      <div className="system-hero">
        <span className="system-code tabular-num" aria-hidden="true">
          404
        </span>
        <div className="system-copy">
          <h1 id="not-found-title">Essa página saiu do mapa.</h1>
          <p className="system-lead">
            O endereço{" "}
            <code className="system-path">{pathname}</code> não existe ou foi
            movido durante a reorganização das categorias. Seus checklists,
            rascunhos e progresso de estudo continuam intactos.
          </p>
          <div className="hero-cta-row">
            <Link to="/" className="btn-gold">
              <LuArrowLeft className="inline-icon" aria-hidden="true" />
              <span>Voltar ao início</span>
            </Link>
            <Link to="/olimpiadas" className="btn-outline-light">
              <span>Ver olimpíadas</span>
            </Link>
          </div>
        </div>
      </div>

      <section className="system-shortcuts" aria-labelledby="atalhos-404-title">
        <h2 id="atalhos-404-title" className="editorial-heading">
          Para onde você pode ir agora
        </h2>
        <p className="system-shortcuts-lead">
          Os endereços mais procurados do site estão logo abaixo:
        </p>

        <ul className="hairline-list system-link-list">
          {RECOVERY_LINKS.map((item) => (
            <li key={item.to}>
              <span className="mono-index">{item.index}</span>
              <div className="system-link-body">
                <strong>{item.title}</strong>
                <p>{item.description}</p>
                <Link to={item.to} className="system-inline-link">
                  <span>{item.cta}</span>
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </Link>
              </div>
            </li>
          ))}
        </ul>

        <div className="system-quick-exams" aria-label="Atalhos rápidos de provas antigas">
          <span className="system-quick-label">Provas oficiais por olimpíada:</span>
          <div className="system-quick-links">
            <Link to="/olimpiadas/mandacaru/provas">Mandacaru</Link>
            <Link to="/olimpiadas/canguru/provas">Canguru</Link>
            <Link to="/olimpiadas/obmep/provas">OBMEP</Link>
            <Link to="/olimpiadas/obm/provas">OBM</Link>
            <Link to="/olimpiadas/oba/provas">OBA</Link>
            <Link to="/olimpiadas/obafog/provas">OBAFOG</Link>
          </div>
        </div>
      </section>
    </section>
  );
}
