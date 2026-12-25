import { Breadcrumb } from "../components/layout/Breadcrumb";

export function SobrePage() {
  return (
    <section className="view active" aria-labelledby="sobre-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Sobre o site" }]}
      />

      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Propósito —</span>
          <h1 id="sobre-title">
            Sobre o <span className="text-gold">PreparOlímpia</span>
          </h1>
        </div>
      </div>

      <div className="glass-panel">
        <h2 className="section-heading">O que o site busca</h2>
        <p className="panel-lead">
          O <strong>PreparOlímpia</strong> existe para facilitar a preparação de
          estudantes que querem evoluir em matemática e em olimpíadas do
          conhecimento. A proposta é reunir, de forma gratuita e organizada,
          guias de prova, links oficiais e atividades práticas acessíveis tanto
          pelo celular quanto pelo computador.
        </p>
      </div>

      <div className="glass-panel">
        <h2 className="section-heading">Curadoria e Direitos Autorais</h2>
        <p className="panel-caption">
          Seguindo boas práticas da Lei de Direitos Autorais do Brasil (Lei nº 9.610/98):
        </p>
        <ul className="info-list">
          <li>
            <strong>Links oficiais diretos:</strong> não hospedamos PDFs de
            terceiros; os botões apontam diretamente para os portais oficiais
            das instituições organizadoras.
          </li>
          <li>
            <strong>Créditos e fontes:</strong> cada olimpíada é identificada
            com nome, níveis oficiais e endereço original.
          </li>
          <li>
            <strong>100% gratuito:</strong> nenhum material de terceiros é
            colocado atrás de paywall ou comercializado.
          </li>
          <li>
            <strong>Banco autoral:</strong> as questões e resoluções publicadas
            no site são originais e inspiradas no estilo das provas oficiais.
          </li>
        </ul>
      </div>
    </section>
  );
}
