import { Link } from "react-router-dom";
import { QuestionsPage } from "../QuestionsPage";

const CONCURSOS_SUBTOPICS = [
  { value: "porcentagem", label: "Porcentagem" },
  { value: "regra-de-tres", label: "Regra de três" },
  { value: "juros", label: "Juros" },
  { value: "logica", label: "Raciocínio lógico" },
  { value: "probabilidade", label: "Probabilidade" },
];

export function ConcursosPage() {
  return (
    <QuestionsPage
      lockedOlympiad="concursos"
      breadcrumbLabel="Concursos"
      title="Matemática para Concursos"
      description="Prática focada em porcentagem, regra de três, juros, raciocínio lógico e probabilidade, com filtros por assunto e dificuldade, correção imediata e solução passo a passo."
      simuladoTo="/atividades/simulados?olympiad=concursos"
      simuladoLabel="Simulado Concursos"
      subtopicOptions={CONCURSOS_SUBTOPICS}
      subtopicLabel="Assunto"
      hideTopicFilter
      hideLevelFilter
      bottomBand={
        <section
          className="paper-band compact-band"
          aria-labelledby="conc-dicas-title"
        >
          <h2 id="conc-dicas-title">Foco prático para provas objetivas de concursos</h2>
          <p>
            Priorize rapidez em conversões de porcentagem, identificação de
            grandezas direta ou inversamente proporcionais e tabelas-verdade
            básicas. Você também pode montar uma bateria cronometrada em{" "}
            <Link
              to="/atividades/simulados?olympiad=concursos"
              className="paper-inline-link"
            >
              Simulados
            </Link>
            .
          </p>
        </section>
      }
    />
  );
}
