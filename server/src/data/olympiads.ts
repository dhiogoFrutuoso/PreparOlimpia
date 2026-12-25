export interface OlympiadLevel {
  label: string;
  grades: string;
  badge?: string;
}

export interface OlympiadLink {
  label: string;
  url: string;
  primary?: boolean;
}

export interface OlympiadInfo {
  slug: "mandacaru" | "canguru" | "obmep" | "obm";
  group: "nivel-1" | "nivel-2" | "nivel-3";
  eyebrow: string;
  title: string;
  subtitle: string;
  description: string;
  copyrightNote: string;
  levels: OlympiadLevel[];
  tips: string[];
  links: OlympiadLink[];
}

export const OLYMPIADS: OlympiadInfo[] = [
  {
    slug: "mandacaru",
    group: "nivel-1",
    eyebrow: "— Nível 1 —",
    title: "Olimpíada Mandacaru de Matemática",
    subtitle: "Cultura nordestina e raciocínio lógico",
    description:
      "A Olimpíada Mandacaru de Matemática é uma competição que incentiva o aprendizado da matemática e valoriza a cultura nordestina. Ela propõe desafios para estudantes do Ensino Fundamental e do Ensino Médio, estimulando o raciocínio lógico, a criatividade e a resolução de problemas.",
    copyrightNote:
      "Curadoria direta para o portal oficial da Olimpíada Mandacaru de Matemática.",
    levels: [
      { label: "Cajuína", grades: "4º e 5º anos" },
      { label: "Luiz Gonzaga", grades: "6º e 7º anos" },
      { label: "Zumbi dos Palmares", grades: "8º e 9º anos" },
      { label: "Lampião", grades: "Ensino Médio" },
    ],
    tips: [
      "Resolva provas de edições anteriores.",
      "Confira os gabaritos oficiais e entenda cada erro.",
      "Treine interpretação de problemas contextualizados.",
    ],
    links: [
      {
        label: "ACESSAR BANCO DE QUESTÕES",
        url: "https://olimpiadamandacaru.com.br/",
        primary: true,
      },
    ],
  },
  {
    slug: "canguru",
    group: "nivel-2",
    eyebrow: "— Nível 2 —",
    title: "Olimpíada Canguru",
    subtitle: "Competição internacional de matemática",
    description:
      "A Olimpíada Canguru de Matemática é uma competição internacional que desafia estudantes com questões criativas de raciocínio lógico em diferentes faixas etárias.",
    copyrightNote:
      "Direcionamento direto ao portal oficial Canguru de Matemática Brasil (respeitando direitos da Kangourou sans Frontières).",
    levels: [
      { label: "Nível P (Pre-Ecolier)", grades: "3º e 4º anos (EF)" },
      { label: "Nível E (Ecolier)", grades: "5º e 6º anos (EF)" },
      { label: "Nível B (Benjamin)", grades: "7º e 8º anos (EF)" },
      { label: "Nível C (Cadet)", grades: "9º ano (EF)" },
      { label: "Nível J (Junior)", grades: "1ª e 2ª séries (EM)" },
      { label: "Nível S (Student)", grades: "3ª série (EM)" },
    ],
    tips: [
      "Resolva provas anteriores cronometrando o tempo.",
      "Comece pelas questões que você domina para ganhar confiança.",
      "Pratique lógica visual, contagem e padrões.",
    ],
    links: [
      {
        label: "ACESSAR PROVAS ANTERIORES E GABARITOS",
        url: "https://www.cangurudematematicabrasil.com.br/pt-br/o-concurso/provas-anteriores",
        primary: true,
      },
    ],
  },
  {
    slug: "obmep",
    group: "nivel-3",
    eyebrow: "— Nível 3 —",
    title: "OBMEP",
    subtitle: "Olimpíada Brasileira de Matemática das Escolas Públicas",
    description:
      "A OBMEP é a maior olimpíada de matemática do Brasil, organizada pelo IMPA, e tem como objetivo estimular o estudo da matemática e revelar talentos em todo o país.",
    copyrightNote:
      "Acesso direto ao site e portal oficial da OBMEP/IMPA, sem hospedar PDFs de terceiros.",
    levels: [
      { badge: "Nível 1", label: "Nível 1", grades: "6º e 7º anos" },
      { badge: "Nível 2", label: "Nível 2", grades: "8º e 9º anos" },
      { badge: "Nível 3", label: "Nível 3", grades: "Ensino Médio" },
    ],
    tips: [
      "Resolva questões de edições anteriores.",
      "Estude os conteúdos de matemática básica e avançada.",
      "Treine o raciocínio lógico e a resolução de problemas.",
      "Revise os principais tópicos antes da prova.",
    ],
    links: [
      {
        label: "Acessar provas anteriores e gabaritos",
        url: "https://www.obmep.org.br/provas.htm",
        primary: true,
      },
      {
        label: "Banco de Questões (OBMEP)",
        url: "https://www.obmep.org.br/banco.htm",
      },
      {
        label: "Portal da OBMEP (IMPA)",
        url: "https://portaldaobmep.impa.br/",
      },
    ],
  },
  {
    slug: "obm",
    group: "nivel-3",
    eyebrow: "— Nível 3 —",
    title: "OBM",
    subtitle: "Olimpíada Brasileira de Matemática",
    description:
      "A OBM é uma competição nacional que busca desenvolver o raciocínio lógico, a criatividade e o domínio da matemática entre estudantes de todo o Brasil.",
    copyrightNote:
      "Acesso direto ao acervo oficial de provas e gabaritos em obm.org.br.",
    levels: [
      { label: "Nível 1", grades: "6º e 7º anos" },
      { label: "Nível 2", grades: "8º e 9º anos" },
      { label: "Nível 3", grades: "Ensino Médio" },
    ],
    tips: [
      "Resolva questões de anos anteriores.",
      "Desenvolva o raciocínio lógico e a escrita de demonstrações.",
      "Treine com simulados cronometrados.",
    ],
    links: [
      {
        label: "Acessar provas anteriores e gabaritos",
        url: "https://www.obm.org.br/como-se-preparar/provas-e-gabaritos/",
        primary: true,
      },
    ],
  },
];
