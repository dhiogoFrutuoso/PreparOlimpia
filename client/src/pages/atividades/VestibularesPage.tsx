import { Link } from "react-router-dom";
import { QuestionsPage } from "../QuestionsPage";

const VESTIBULAR_SUBTOPICS = [
  { value: "funcoes", label: "Funções" },
  { value: "progressoes", label: "Progressões (PA/PG)" },
  { value: "geometria", label: "Geometria" },
  { value: "combinatoria", label: "Combinatória" },
  { value: "probabilidade", label: "Probabilidade" },
];

export function VestibularesPage() {
  return (
    <QuestionsPage
      lockedOlympiad="vestibulares"
      breadcrumbLabel="Vestibulares"
      title="Matemática para Vestibulares"
      description="Listas autorais organizadas por tema e dificuldade, com correção imediata, dicas sob demanda e resoluções comentadas em KaTeX no estilo dos principais vestibulares do país."
      simuladoTo="/atividades/simulados?olympiad=vestibulares"
      simuladoLabel="Simulado Vestibulares"
      subtopicOptions={VESTIBULAR_SUBTOPICS}
      subtopicLabel="Assunto"
      hideLevelFilter
      bottomBand={
        <section
          className="paper-band compact-band"
          aria-labelledby="vest-dicas-title"
        >
          <h2 id="vest-dicas-title">Como usar esta lista na revisão</h2>
          <p>
            Resolva cada item registrando o passo a passo no papel antes de abrir a
            solução comentada. Para aprofundar a teoria com videoaulas gratuitas,
            acesse os{" "}
            <Link to="/atividades/matematica/conteudos" className="paper-inline-link">
              Conteúdos específicos
            </Link>{" "}
            ou a curadoria em{" "}
            <Link to="/atividades/videoaulas" className="paper-inline-link">
              Videoaulas e cursos
            </Link>
            .
          </p>
        </section>
      }
    />
  );
}
