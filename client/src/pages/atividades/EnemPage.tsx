import { LuExternalLink } from "react-icons/lu";
import { Link } from "react-router-dom";
import { QuestionsPage } from "../QuestionsPage";

const ENEM_COMPETENCIES = [
  { value: "C1", label: "C1 — Números e operações" },
  { value: "C2", label: "C2 — Geometria" },
  { value: "C3", label: "C3 — Grandezas e medidas" },
  { value: "C4", label: "C4 — Variação e grandezas" },
  { value: "C5", label: "C5 — Álgebra e funções" },
  { value: "C6", label: "C6 — Gráficos e tabelas" },
  { value: "C7", label: "C7 — Estatística e probabilidade" },
];

const ENEM_SUBTOPICS = [
  { value: "interpretacao", label: "Interpretação e proporção" },
  { value: "funcoes", label: "Funções" },
  { value: "estatistica", label: "Estatística" },
  { value: "geometria", label: "Geometria" },
  { value: "probabilidade", label: "Probabilidade" },
];

export function EnemPage() {
  return (
    <QuestionsPage
      lockedOlympiad="enem"
      breadcrumbLabel="ENEM"
      title="Matemática para o ENEM"
      description="Questões autorais no estilo do ENEM com foco em interpretação, funções, estatística, geometria e probabilidade, acompanhadas de dica sob demanda e resolução comentada em KaTeX."
      simuladoTo="/atividades/simulados?olympiad=enem"
      simuladoLabel="Simulado ENEM"
      competencyOptions={ENEM_COMPETENCIES}
      subtopicOptions={ENEM_SUBTOPICS}
      subtopicLabel="Tema ENEM"
      hideTopicFilter
      hideLevelFilter
      headerBand={
        <section
          className="paper-band compact-band"
          aria-labelledby="enem-inep-links-title"
        >
          <div className="paper-band-header">
            <div>
              <h2 id="enem-inep-links-title">Provas e gabaritos oficiais (INEP)</h2>
              <p>
                Acesso direto ao portal do governo federal e ao repositório oficial
                do INEP — não hospedamos PDFs de terceiros.
              </p>
            </div>
          </div>
          <div className="olympiad-practice-actions">
            <a
              href="https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos"
              target="_blank"
              rel="noopener noreferrer"
              className="btn-exam-primary"
            >
              <span>Provas e gabaritos no gov.br</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </a>
            <a
              href="https://hdl.handle.net/20.500.14135/568"
              target="_blank"
              rel="noopener noreferrer"
              className="btn-exam-secondary"
            >
              <span>Repositório Institucional do INEP</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </a>
          </div>
        </section>
      }
      bottomBand={
        <section
          className="paper-band compact-band"
          aria-labelledby="enem-dicas-tempo-title"
        >
          <h2 id="enem-dicas-tempo-title">Gestão de tempo para a prova de Matemática</h2>
          <ul className="hairline-list">
            <li>
              <span className="mono-index">01</span>
              <div>
                <strong>Garanta primeiro as questões fáceis e médias</strong>
                <p>
                  Na TRI do ENEM, coerência pedagógica pesa bastante. Não trave em
                  um item difícil antes de ler toda a prova.
                </p>
              </div>
            </li>
            <li>
              <span className="mono-index">02</span>
              <div>
                <strong>Leia o comando final antes do texto longo</strong>
                <p>
                  Identificar logo o que a questão pergunta evita releituras e ajuda
                  a filtrar dados relevantes de tabelas e gráficos.
                </p>
              </div>
            </li>
            <li>
              <span className="mono-index">03</span>
              <div>
                <strong>Use aproximações e unidades com cuidado</strong>
                <p>
                  Conferir conversões como metros cúbicos para litros e porcentagens
                  sucessivas reduz erros de distração.
                </p>
              </div>
            </li>
          </ul>
        </section>
      }
      errorFallbackLinks={
        <>
          <a
            href="https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos"
            target="_blank"
            rel="noopener noreferrer"
            className="btn-gold"
          >
            <span>Abrir provas oficiais do INEP</span>
            <LuExternalLink className="inline-icon" aria-hidden="true" />
          </a>
          <Link to="/atividades/matematica/conteudos" className="btn-outline-light">
            <span>Explorar conteúdos mapeados</span>
          </Link>
        </>
      }
    />
  );
}
