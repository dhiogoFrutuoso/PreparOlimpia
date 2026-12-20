export function SobrePage() {
  return (
    <section className="view active" aria-labelledby="sobre-title">
      <div className="olympiad-hero centered-hero">
        <div>
          <span className="eyebrow">— Projeto Educacional —</span>
          <h1 id="sobre-title">
            Sobre o <span className="text-gold">PreparOlímpia</span>
          </h1>
        </div>
      </div>

      <div className="glass-panel">
        <h2 className="section-heading">Nossa Missão</h2>
        <p className="panel-lead">
          O <strong>PreparOlímpia</strong> é uma iniciativa educacional gratuita e sem fins lucrativos criada para ajudar estudantes do Ensino Fundamental e Médio a se prepararem para olimpíadas de matemática e conhecimento.
        </p>
      </div>

      <div className="glass-panel">
        <h2 className="section-heading">Curadoria e Direitos Autorais</h2>
        <p className="panel-caption">
          Seguindo boas práticas da Lei de Direitos Autorais do Brasil (Lei nº 9.610/98):
        </p>
        <ul className="info-list">
          <li>
            <strong>Links oficiais diretos:</strong> não hospedamos PDFs de terceiros; todos os botões apontam diretamente para os portais oficiais das instituições organizadoras.
          </li>
          <li>
            <strong>Créditos e fontes:</strong> cada olimpíada é identificada com nome, níveis e endereço oficial.
          </li>
          <li>
            <strong>100% gratuito:</strong> nenhum material de terceiros é colocado atrás de paywall ou comercializado.
          </li>
          <li>
            <strong>Banco autoral:</strong> as questões e resoluções publicadas no nosso banco MongoDB serão sempre originais da equipe.
          </li>
        </ul>
      </div>
    </section>
  );
}
