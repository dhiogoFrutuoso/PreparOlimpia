import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";

const OLYMPIAD_PRACTICE_ITEMS = [
  {
    index: "01",
    slug: "mandacaru",
    name: "Mandacaru",
    focus: "Raciocínio lógico, leitura atenta e problemas contextualizados.",
    strategy:
      "Ótima para ganhar ritmo antes de provas mais longas. Vale treinar interpretação de enunciados e contas mentais limpas.",
  },
  {
    index: "02",
    slug: "canguru",
    name: "Canguru",
    focus: "Múltipla escolha com padrões visuais, lógica e criatividade.",
    strategy:
      "O tempo é curto e os erros custam pontos. Priorize as questões que você entende na primeira leitura e elimine alternativas absurdas.",
  },
  {
    index: "03",
    slug: "obmep",
    name: "OBMEP",
    focus: "Problemas de ideia nova na 1ª fase e argumentação escrita na 2ª.",
    strategy:
      "Treine explicar o raciocínio em frases curtas e testar casos pequenos antes de generalizar. As provas oficiais têm soluções muito didáticas.",
  },
  {
    index: "04",
    slug: "obm",
    name: "OBM",
    focus: "Demonstrações rigorosas em Álgebra, Geometria, Combinatória e Números.",
    strategy:
      "Reserve mais tempo por questão e registre cada passo no rascunho. Compare sua justificativa com a solução comentada para fechar lacunas.",
  },
  {
    index: "05",
    slug: "cactus",
    name: "Cactus",
    focus: "Múltipla escolha acessível com lógica, contagem e geometria intuitiva.",
    strategy:
      "Combine o guia da Cactus com questões fáceis e médias de Mandacaru e Canguru para ganhar segurança na leitura dos enunciados.",
  },
  {
    index: "06",
    slug: "omif",
    name: "OMIF",
    focus: "Matemática aplicada, funções, probabilidade e raciocínio para o Ensino Médio Técnico.",
    strategy:
      "Explore o acervo oficial de provas e resoluções da OMIF e complemente o treino com listas de Vestibulares e OBMEP Nível 3.",
  },
];

export function OlimpiadasAtividadesPage() {
  return (
    <section
      className="view active editorial-section"
      aria-labelledby="mat-olimp-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões autorais", to: "/atividades/matematica/autorais" },
          { label: "Inspiradas nas olimpíadas" },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-author">
          Questões autorais inspiradas · não são cópias de provas oficiais
        </span>
        <h1 id="mat-olimp-title">Questões por Olimpíada</h1>
        <p>
          Questões inéditas criadas no estilo de cada competição (separadas das
          provas oficiais). Use o botão de provas oficiais se quiser consultar
          os cadernos originais dos organizadores.
        </p>
      </header>

      <ul className="hairline-list olympiad-practice-list">
        {OLYMPIAD_PRACTICE_ITEMS.map((item) => (
          <li key={item.slug} className="olympiad-practice-row">
            <span className="mono-index">{item.index}</span>
            <div className="olympiad-practice-body">
              <div className="olympiad-practice-head">
                <h2>{item.name}</h2>
                <span className="olympiad-practice-focus">{item.focus}</span>
              </div>
              <p>{item.strategy}</p>
              <div className="olympiad-practice-actions">
                <Link
                  to={`/atividades/matematica/mistos?olympiad=${item.slug}`}
                  className="btn-gold"
                >
                  <span>Autorais no estilo {item.name}</span>
                  <LuArrowRight className="inline-icon" aria-hidden="true" />
                </Link>
                <Link
                  to={`/olimpiadas/${item.slug}/provas`}
                  className="btn-outline-light"
                >
                  <span>Provas oficiais</span>
                </Link>
                <Link
                  to={`/olimpiadas/${item.slug}`}
                  className="system-inline-link"
                >
                  <span>Guia e níveis</span>
                </Link>
              </div>
            </div>
          </li>
        ))}
      </ul>

      <section className="paper-band compact-band" aria-labelledby="dica-olimp-title">
        <h2 id="dica-olimp-title">Como aproveitar melhor o filtro por competição</h2>
        <p>
          Se você está começando agora, misture listas de Mandacaru e Canguru
          para construir velocidade e confiança antes de avançar para questões
          dissertativas da OBMEP e da OBM. Quando quiser focar em uma fraqueza
          específica, use também a área de{" "}
          <Link to="/atividades/matematica/conteudos" className="paper-inline-link">
            Conteúdos específicos
          </Link>
          .
        </p>
      </section>
    </section>
  );
}
