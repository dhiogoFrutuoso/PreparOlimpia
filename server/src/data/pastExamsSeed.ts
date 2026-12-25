import type { MathTopicSlug, QuestionDifficulty } from "../models/ExamQuestionTag.js";
import type { PastExamOlympiad } from "../models/PastExam.js";
import pastExamsRaw from "./seeds/pastExams.json" with { type: "json" };

export interface PastExamSeedItem {
  olympiad: PastExamOlympiad;
  year: number;
  edition: string;
  phase: string;
  level: string;
  variant: string;
  examPdfUrl: string;
  answerKeyUrl: string;
  solutionUrl: string;
  officialPortalUrl: string;
}

export interface ExamQuestionTagSeedItem {
  olympiad: PastExamOlympiad;
  year: number;
  phase: string;
  level: string;
  variant?: string;
  questionNumber: number;
  title: string;
  summary: string;
  topic: MathTopicSlug;
  subtopics: string[];
  difficulty: QuestionDifficulty;
  examPdfUrl: string;
  answerKeyUrl: string;
  solutionUrl: string;
  officialPortalUrl: string;
}

const OBMEP_PORTAL = "https://www.obmep.org.br/provas.htm";

// Todas as 346 provas oficiais coletadas via `npm --prefix server run collect:exams`
// diretamente dos portais oficiais: OBMEP (2005-2025), OBM, Mandacaru e OBA.
// Obs.: Canguru exige cadastro no portal oficial; OBAFOG é olímpiada prática sem provas escritas públicas.
export const PAST_EXAMS_SEED: PastExamSeedItem[] = pastExamsRaw as PastExamSeedItem[];

// Lote piloto de etiquetagem (OBMEP 2023–2024) em conformidade com direitos autorais:
// nenhum enunciado oficial é copiado; apenas metadados, tema, dificuldade e link oficial.
export const EXAM_QUESTION_TAGS_SEED: ExamQuestionTagSeedItem[] = [
  // OBMEP 2024 • 2ª Fase • Nível 2
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 1,
    title: "A cesta de papéis de Ana e Pedro",
    summary: "Cortes sucessivos em 3 e 5 pedaços explorando paridade, restos e invariantes.",
    topic: "teoria-dos-numeros",
    subtopics: ["paridade", "restos", "invariantes"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 2,
    title: "A brincadeira de Euclides",
    summary: "Tabuleiro de divisões sucessivas por 3 envolvendo quocientes, restos e reconstrução inversa.",
    topic: "teoria-dos-numeros",
    subtopics: ["divisao-euclidiana", "quociente-e-resto"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 3,
    title: "Quadrado recortado em seis peças",
    summary: "Comparação e cálculo de áreas usando decomposição de figuras planas e proporções.",
    topic: "geometria",
    subtopics: ["areas", "decomposicao-de-figuras", "proporcao"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 4,
    title: "Contagem com restrições em diagramas",
    summary: "Análise de possibilidades e existência em diagramas com restrições de vizinhança.",
    topic: "combinatoria",
    subtopics: ["contagem", "diagramas", "restricoes"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 5,
    title: "Os dados de Marina",
    summary: "Empilhamento de dados usando soma das faces opostas, máximos e mínimos.",
    topic: "logica",
    subtopics: ["faces-opostas", "otimizacao", "visao-espacial"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2024,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 6,
    title: "Ordenação linha-coluna",
    summary: "Problema avançado de arranjo matricial, propriedades numéricas e generalização.",
    topic: "combinatoria",
    subtopics: ["matrizes", "generalizacao", "argumentacao"],
    difficulty: "dificil",
    examPdfUrl: "https://drive.google.com/file/d/15cWqUjTams81jua8Uu0_28jJwbeoNolg/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1FVzJdz7HRam_Sv_Cx92aXeEk4I7SpazT/view",
    officialPortalUrl: OBMEP_PORTAL,
  },

  // OBMEP 2023 • 2ª Fase • Nível 2
  {
    olympiad: "obmep",
    year: 2023,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 1,
    title: "Os cartões de Aninha",
    summary: "Sequências de cartões numerados seguindo regras de transição e divisibilidade.",
    topic: "logica",
    subtopics: ["sequencias", "deducao", "divisibilidade"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1yYojVG1kRvVq3jofiMfSh9haMqXAotJJ/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1mz2C09Ikpz5TZ9cjkzNlM_h8mHy-F90Z/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 2,
    title: "As somas de Carlinhos",
    summary: "Manipulação de expressões algébricas e relações entre números inteiros.",
    topic: "algebra",
    subtopics: ["expressoes-algebricas", "equacoes", "inteiros"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/1yYojVG1kRvVq3jofiMfSh9haMqXAotJJ/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1mz2C09Ikpz5TZ9cjkzNlM_h8mHy-F90Z/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "2ª Fase",
    level: "Nível 2",
    questionNumber: 3,
    title: "Os tapetes de Marco",
    summary: "Composição e decomposição de regiões retangulares explorando áreas e perímetros.",
    topic: "geometria",
    subtopics: ["areas", "perimetro", "ladrilhamento"],
    difficulty: "medio",
    examPdfUrl: "https://drive.google.com/file/d/1yYojVG1kRvVq3jofiMfSh9haMqXAotJJ/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/1mz2C09Ikpz5TZ9cjkzNlM_h8mHy-F90Z/view",
    officialPortalUrl: OBMEP_PORTAL,
  },

  // OBMEP 2023 • 1ª Fase • Nível 1
  {
    olympiad: "obmep",
    year: 2023,
    phase: "1ª Fase",
    level: "Nível 1",
    questionNumber: 1,
    title: "Retirada de latas da pilha",
    summary: "Determinação do número mínimo de retiradas em uma pilha de latas com restrição de apoio.",
    topic: "logica",
    subtopics: ["raciocinio-visual", "minimo"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1FmsUWfm05YtfrWLZIn0edsAArpXonxF0/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/10UtBGT0gMBepL8rpZIO62175tuzjguEh/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "1ª Fase",
    level: "Nível 1",
    questionNumber: 2,
    title: "Comparação de preços entre lojas",
    summary: "Leitura de tabela de preços e cálculo da diferença entre dois cenários de compra.",
    topic: "probabilidade-estatistica",
    subtopics: ["tabelas", "interpretacao-de-dados", "aritmetica"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1FmsUWfm05YtfrWLZIn0edsAArpXonxF0/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/10UtBGT0gMBepL8rpZIO62175tuzjguEh/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "1ª Fase",
    level: "Nível 1",
    questionNumber: 3,
    title: "Metade da fotografia do colar",
    summary: "Identificação da metade complementar de uma imagem com base em continuidade e simetria.",
    topic: "geometria",
    subtopics: ["simetria", "visao-espacial"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1FmsUWfm05YtfrWLZIn0edsAArpXonxF0/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/10UtBGT0gMBepL8rpZIO62175tuzjguEh/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "1ª Fase",
    level: "Nível 1",
    questionNumber: 4,
    title: "Ordem de colagem dos cartões triangulares",
    summary: "Dedução da sequência em que triângulos sobrepostos foram colados na cartolina.",
    topic: "logica",
    subtopics: ["ordenacao", "sobreposicao"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1FmsUWfm05YtfrWLZIn0edsAArpXonxF0/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/10UtBGT0gMBepL8rpZIO62175tuzjguEh/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
  {
    olympiad: "obmep",
    year: 2023,
    phase: "1ª Fase",
    level: "Nível 1",
    questionNumber: 5,
    title: "Sobreposição de carimbos retangulares",
    summary: "Combinação visual de três carimbos em grade para reproduzir o padrão final.",
    topic: "combinatoria",
    subtopics: ["padroes-visuais", "grade", "combinacao"],
    difficulty: "facil",
    examPdfUrl: "https://drive.google.com/file/d/1FmsUWfm05YtfrWLZIn0edsAArpXonxF0/view",
    answerKeyUrl: "",
    solutionUrl: "https://drive.google.com/file/d/10UtBGT0gMBepL8rpZIO62175tuzjguEh/view",
    officialPortalUrl: OBMEP_PORTAL,
  },
];
