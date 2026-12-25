export type NavIconName =
  | "home"
  | "route"
  | "compass"
  | "bookmark"
  | "award"
  | "trophy"
  | "star"
  | "rocket"
  | "book"
  | "calculator"
  | "layers"
  | "shuffle"
  | "target"
  | "graduation"
  | "fileCheck"
  | "briefcase"
  | "clock"
  | "play"
  | "users"
  | "barChart"
  | "user"
  | "info"
  | "mail"
  | "shield"
  | "menu";

export interface NavItem {
  label: string;
  to: string;
  description?: string;
  icon: NavIconName;
  comingSoon?: boolean;
  matchPrefixes?: string[];
}

export interface NavGroup {
  id: string;
  label: string;
  to: string;
  description: string;
  icon: NavIconName;
  comingSoon?: boolean;
  items: NavItem[];
}

export const BOTTOM_NAV_ITEMS: Array<{
  label: string;
  to?: string;
  icon: NavIconName;
  isMenu?: boolean;
  matchPrefixes?: string[];
}> = [
  { label: "Início", to: "/", icon: "home" },
  { label: "Trilhas", to: "/trilhas", icon: "route", matchPrefixes: ["/trilhas"] },
  { label: "Olimpíadas", to: "/olimpiadas", icon: "trophy", matchPrefixes: ["/olimpiadas"] },
  { label: "Atividades", to: "/atividades", icon: "book", matchPrefixes: ["/atividades"] },
  { label: "Menu", icon: "menu", isMenu: true },
];

export const TRILHAS_ITEMS: NavItem[] = [
  {
    label: "Todas as trilhas",
    to: "/trilhas/todas",
    description:
      "Planos guiados para OBMEP, Canguru, Mandacaru, OBM, ENEM, Vestibulares, Concursos, OBA e OBAFOG.",
    icon: "compass",
    comingSoon: true,
  },
  {
    label: "Minhas trilhas",
    to: "/trilhas/minhas",
    description: "Acompanhe as trilhas iniciadas e retome exatamente de onde parou.",
    icon: "bookmark",
    comingSoon: true,
  },
  {
    label: "Metas e selos",
    to: "/trilhas/metas",
    description: "Sequência de estudos, objetivos semanais e conquistas desbloqueadas.",
    icon: "award",
    comingSoon: true,
  },
];

export const OLIMPIADAS_MATEMATICA_ITEMS: NavItem[] = [
  {
    label: "Mandacaru",
    to: "/olimpiadas/mandacaru",
    description: "Raciocínio lógico e cultura nordestina para Fundamental e Médio.",
    icon: "trophy",
  },
  {
    label: "Canguru",
    to: "/olimpiadas/canguru",
    description: "Competição internacional com desafios criativos de múltipla escolha.",
    icon: "trophy",
  },
  {
    label: "OBMEP",
    to: "/olimpiadas/obmep",
    description: "A maior olimpíada de matemática do Brasil, com provas e portal oficial.",
    icon: "trophy",
  },
  {
    label: "OBM",
    to: "/olimpiadas/obm",
    description: "Desafios nacionais com foco em lógica e demonstrações matemáticas.",
    icon: "trophy",
  },
];

export const OLIMPIADAS_ASTRONOMIA_ITEMS: NavItem[] = [
  {
    label: "OBA",
    to: "/olimpiadas/oba",
    description: "Olimpíada Brasileira de Astronomia e Astronáutica: guia e provas oficiais.",
    icon: "star",
    comingSoon: true,
  },
  {
    label: "OBAFOG",
    to: "/olimpiadas/obafog",
    description: "Olimpíada Brasileira de Foguetes: etapas, regulamento e preparação.",
    icon: "rocket",
    comingSoon: true,
  },
];

export const ATIVIDADES_MATEMATICA_ITEMS: NavItem[] = [
  {
    label: "Conteúdos específicos",
    to: "/atividades/matematica/conteudos",
    description:
      "Álgebra, Geometria, Combinatória, Lógica, Teoria dos Números e Probabilidade.",
    icon: "layers",
    comingSoon: true,
  },
  {
    label: "Mistos",
    to: "/atividades/matematica/mistos",
    description: "Banco de questões autorais combinando diferentes temas e dificuldades.",
    icon: "shuffle",
  },
  {
    label: "Olimpíadas específicas",
    to: "/atividades/matematica/olimpiadas",
    description: "Listas e questões inspiradas no estilo de Mandacaru, Canguru, OBMEP e OBM.",
    icon: "target",
    comingSoon: true,
  },
  {
    label: "ENEM",
    to: "/atividades/matematica/enem",
    description: "Treino de Matemática direcionado ao formato e competências do ENEM.",
    icon: "graduation",
    comingSoon: true,
  },
  {
    label: "Vestibulares",
    to: "/atividades/matematica/vestibulares",
    description: "Exercícios de Matemática no estilo dos principais vestibulares do país.",
    icon: "fileCheck",
    comingSoon: true,
  },
  {
    label: "Concursos",
    to: "/atividades/matematica/concursos",
    description: "Questões de Matemática e raciocínio lógico voltadas para concursos.",
    icon: "briefcase",
    comingSoon: true,
  },
];

export const ATIVIDADES_ASTRONOMIA_ITEMS: NavItem[] = [
  {
    label: "OBA",
    to: "/atividades/astronomia/oba",
    description: "Questões e revisões guiadas de Astronomia e Astronáutica.",
    icon: "star",
    comingSoon: true,
  },
  {
    label: "OBAFOG",
    to: "/atividades/astronomia/obafog",
    description: "Desafios e conteúdos preparatórios para a Olimpíada de Foguetes.",
    icon: "rocket",
    comingSoon: true,
  },
];

export const ATIVIDADES_EXTRAS_ITEMS: NavItem[] = [
  {
    label: "Simulados",
    to: "/atividades/simulados",
    description: "Treinos cronometrados para testar ritmo e estratégia de prova.",
    icon: "clock",
    comingSoon: true,
  },
  {
    label: "Videoaulas e cursos",
    to: "/atividades/videoaulas",
    description: "Curadoria de aulas e cursos gratuitos organizados por tema.",
    icon: "play",
    comingSoon: true,
  },
];

export const MATEMATICA_TOPICOS: Array<{
  slug: string;
  label: string;
  description: string;
}> = [
  {
    slug: "algebra",
    label: "Álgebra",
    description: "Equações, funções, sequências, polinômios e manipulação algébrica.",
  },
  {
    slug: "geometria",
    label: "Geometria",
    description: "Plana, espacial, ângulos, áreas, semelhança e construções.",
  },
  {
    slug: "combinatoria",
    label: "Combinatória",
    description: "Contagem, permutações, princípio multiplicativo e casa dos pombos.",
  },
  {
    slug: "teoria-dos-numeros",
    label: "Teoria dos Números",
    description: "Divisibilidade, primos, MDC/MMC, restos e aritmética modular.",
  },
  {
    slug: "logica",
    label: "Raciocínio Lógico",
    description: "Dedução, padrões, enigmas, verdade/mentira e lógica visual.",
  },
  {
    slug: "probabilidade-estatistica",
    label: "Probabilidade e Estatística",
    description: "Chances, médias, gráficos, tabelas e interpretação de dados.",
  },
];

export const NAV_GROUPS: NavGroup[] = [
  {
    id: "trilhas",
    label: "Trilhas de Estudo",
    to: "/trilhas",
    description: "Rotas de preparação organizadas por objetivo e progressão.",
    icon: "route",
    comingSoon: true,
    items: TRILHAS_ITEMS,
  },
  {
    id: "olimpiadas",
    label: "Olimpíadas",
    to: "/olimpiadas",
    description: "Guias, níveis internos, dicas e links oficiais de provas antigas.",
    icon: "trophy",
    items: [...OLIMPIADAS_MATEMATICA_ITEMS, ...OLIMPIADAS_ASTRONOMIA_ITEMS],
  },
  {
    id: "atividades",
    label: "Atividades",
    to: "/atividades",
    description: "Pratique por disciplina, conteúdo, modo misto ou prova alvo.",
    icon: "book",
    items: [
      {
        label: "Matemática",
        to: "/atividades/matematica",
        description: "Conteúdos, mistos, olimpíadas, ENEM, vestibulares e concursos.",
        icon: "calculator",
      },
      {
        label: "Astronomia e Foguetes",
        to: "/atividades/astronomia",
        description: "OBA e OBAFOG em uma seção dedicada.",
        icon: "rocket",
        comingSoon: true,
      },
      ...ATIVIDADES_EXTRAS_ITEMS,
    ],
  },
  {
    id: "comunidade",
    label: "Comunidade",
    to: "/comunidade/ranking",
    description: "Engajamento saudável e estudo em grupo.",
    icon: "users",
    comingSoon: true,
    items: [
      {
        label: "Ranking geral",
        to: "/comunidade/ranking",
        description: "Acompanhe a evolução geral e semanal entre estudantes.",
        icon: "barChart",
        comingSoon: true,
      },
      {
        label: "Salas de estudo",
        to: "/comunidade/salas",
        description: "Crie salas privadas com amigos e dispute desafios de treino.",
        icon: "users",
        comingSoon: true,
      },
    ],
  },
];

export const ACCOUNT_LINKS: NavItem[] = [
  { label: "Entrar / Cadastrar", to: "/entrar", icon: "user" },
  { label: "Meu perfil", to: "/perfil", icon: "award", comingSoon: true },
];

export const INSTITUTIONAL_LINKS: NavItem[] = [
  { label: "Sobre o site", to: "/sobre", icon: "info" },
  { label: "Contato", to: "/contato", icon: "mail" },
  { label: "Termos e Privacidade", to: "/privacidade", icon: "shield", comingSoon: true },
];
