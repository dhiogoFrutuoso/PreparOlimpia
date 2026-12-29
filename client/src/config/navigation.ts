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
      "Planos anuais divididos por módulos e semanas para OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG.",
    icon: "compass",
  },
  {
    label: "Minhas trilhas",
    to: "/trilhas/minhas",
    description: "Acompanhe as trilhas iniciadas e retome exatamente de onde parou.",
    icon: "bookmark",
  },
  {
    label: "Metas e selos",
    to: "/trilhas/metas",
    description: "Sequência de estudos, objetivos semanais e conquistas desbloqueadas.",
    icon: "award",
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
  {
    label: "Cactus",
    to: "/olimpiadas/cactus",
    description: "Provas de múltipla escolha com foco em raciocínio lógico e inclusão escolar.",
    icon: "trophy",
  },
  {
    label: "OMIF",
    to: "/olimpiadas/omif",
    description: "Competição nacional para estudantes do Ensino Médio Técnico da Rede Federal.",
    icon: "trophy",
  },
];

export const OLIMPIADAS_ASTRONOMIA_ITEMS: NavItem[] = [
  {
    label: "OBA",
    to: "/olimpiadas/oba",
    description: "Olimpíada Brasileira de Astronomia e Astronáutica: guia e provas oficiais.",
    icon: "star",
  },
  {
    label: "OBAFOG",
    to: "/olimpiadas/obafog",
    description: "Olimpíada Brasileira de Foguetes: níveis, regulamentos e preparação.",
    icon: "rocket",
  },
];

export const ATIVIDADES_MATEMATICA_ITEMS: NavItem[] = [
  {
    label: "Questões oficiais",
    to: "/atividades/matematica/oficiais",
    description:
      "Provas e questões oficiais de olimpíadas organizadas por conteúdos específicos ou em modo misto, com links diretos aos PDFs oficiais.",
    icon: "fileCheck",
  },
  {
    label: "Questões autorais",
    to: "/atividades/matematica/autorais",
    description:
      "Questões inéditas criadas pelo PreparOlímpia — separadas das provas oficiais — por conteúdos ou inspiradas nas olimpíadas (base dos simulados).",
    icon: "layers",
  },
  {
    label: "ENEM",
    to: "/atividades/matematica/enem",
    description:
      "Questões autorais no estilo do ENEM e links diretos para provas e gabaritos oficiais do INEP.",
    icon: "graduation",
  },
  {
    label: "Vestibulares",
    to: "/atividades/matematica/vestibulares",
    description: "Questões autorais de Matemática no estilo dos principais vestibulares.",
    icon: "book",
  },
  {
    label: "Concursos",
    to: "/atividades/matematica/concursos",
    description: "Questões autorais de Matemática e raciocínio lógico voltadas para concursos.",
    icon: "briefcase",
  },
];

export const MATEMATICA_OFICIAIS_ITEMS: NavItem[] = [
  {
    label: "Conteúdos específicos oficiais",
    to: "/atividades/matematica/conteudos",
    description:
      "Questões oficiais mapeadas em Álgebra, Geometria, Combinatória, Teoria dos Números, Raciocínio Lógico e Probabilidade.",
    icon: "layers",
  },
  {
    label: "Mistos oficiais",
    to: "/atividades/matematica/oficiais/mistos",
    description:
      "Todas as questões oficiais reunidas em um único índice com filtros livres por olimpíada, ano, nível, fase, tema e dificuldade.",
    icon: "shuffle",
  },
];

export const MATEMATICA_AUTORAIS_ITEMS: NavItem[] = [
  {
    label: "Questões autorais por conteúdos",
    to: "/atividades/matematica/mistos",
    description:
      "Lista interativa de questões autorais por conteúdo de Matemática ou mistas, com correção imediata, dicas e solução comentada.",
    icon: "shuffle",
  },
  {
    label: "Inspiradas nas olimpíadas",
    to: "/atividades/matematica/olimpiadas",
    description:
      "Questões autorais inspiradas no estilo das provas oficiais de Mandacaru, Canguru, OBMEP, OBM, Cactus e OMIF.",
    icon: "target",
  },
];

export const ATIVIDADES_ASTRONOMIA_ITEMS: NavItem[] = [
  {
    label: "OBA",
    to: "/atividades/astronomia/oba",
    description:
      "Astronomia e Astronáutica em 6 categorias com filtro por subtópico do edital.",
    icon: "star",
  },
  {
    label: "OBAFOG",
    to: "/atividades/astronomia/obafog",
    description:
      "Roteiros por modelo de foguete, desafios práticos e checklist de preparação.",
    icon: "rocket",
  },
];

export const ATIVIDADES_EXTRAS_ITEMS: NavItem[] = [
  {
    label: "Simulados",
    to: "/atividades/simulados",
    description:
      "Treinos cronometrados montados exclusivamente com questões autorais.",
    icon: "clock",
  },
  {
    label: "Videoaulas e cursos",
    to: "/atividades/videoaulas",
    description:
      "Cursos públicos do YouTube e plataformas oficiais gratuitos por tema, com créditos e fontes.",
    icon: "play",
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

export interface ObaSubtopicMeta {
  slug: string;
  label: string;
}

export interface ObaTopicMeta {
  slug: string;
  area: "astronomia" | "astronautica";
  areaLabel: string;
  label: string;
  shortLabel: string;
  levelsHint: string;
  description: string;
  subtopics: ObaSubtopicMeta[];
}

export const OBA_TOPICOS: ObaTopicMeta[] = [
  {
    slug: "astronomia-base",
    area: "astronomia",
    areaLabel: "Astronomia",
    label: "Astronomia — Base (Níveis 1 e 2)",
    shortLabel: "Astronomia · Base",
    levelsHint: "Níveis 1 e 2",
    description:
      "Forma e atmosfera da Terra, rotação, translação, fases da Lua, eclipses, Sistema Solar, estrelas e constelações.",
    subtopics: [
      { slug: "forma-e-atmosfera-da-terra", label: "Forma e atmosfera da Terra" },
      {
        slug: "rotacao-polos-equador-dia-noite",
        label: "Rotação, polos, equador, pontos cardeais, dia e noite",
      },
      { slug: "translacao-ano-estacoes", label: "Translação, ano e estações do ano" },
      { slug: "fases-da-lua-meses-eclipses", label: "Fases da Lua, meses e eclipses" },
      {
        slug: "sistema-solar-estrelas-galaxias-constelacoes",
        label: "Sistema Solar, estrelas, galáxias e constelações",
      },
    ],
  },
  {
    slug: "astronomia-aprofundamento",
    area: "astronomia",
    areaLabel: "Astronomia",
    label: "Astronomia — Aprofundamento (Nível 3)",
    shortLabel: "Astronomia · Nível 3",
    levelsHint: "Nível 3",
    description:
      "Coordenadas geográficas, solstícios, marés, Leis de Kepler, gravitação, brilho e luminosidade, e unidades astronômicas de distância.",
    subtopics: [
      {
        slug: "coordenadas-solsticios-equinocios-mares",
        label: "Coordenadas geográficas, solstícios, equinócios, zonas térmicas, marés e horário de verão",
      },
      {
        slug: "origem-astronomia-e-universo",
        label: "Origem e desenvolvimento da Astronomia e do Universo",
      },
      {
        slug: "elementos-quimicos-fenomenos",
        label: "Elementos químicos e fenômenos físicos/químicos",
      },
      { slug: "leis-de-kepler", label: "Leis de Kepler" },
      { slug: "gravitacao-forca-peso", label: "Gravitação (força gravitacional e peso)" },
      {
        slug: "brilho-fluxo-magnitude-luminosidade",
        label: "Brilho, fluxo, magnitude e luminosidade",
      },
      {
        slug: "unidades-de-distancia",
        label: "Unidades de distância (UA, ano-luz, mês-luz, dia-luz, segundo-luz)",
      },
    ],
  },
  {
    slug: "astronomia-ensino-medio",
    area: "astronomia",
    areaLabel: "Astronomia",
    label: "Astronomia — Ensino Médio (Nível 4)",
    shortLabel: "Astronomia · Nível 4",
    levelsHint: "Nível 4",
    description:
      "Todo o conteúdo do Nível 3 somado à Lei de Hubble, espectro eletromagnético e efeito Doppler, magnetismo solar e evolução estelar.",
    subtopics: [
      {
        slug: "coordenadas-solsticios-equinocios-mares",
        label: "Coordenadas, solstícios, equinócios e marés (Nível 3+)",
      },
      { slug: "leis-de-kepler", label: "Leis de Kepler (Nível 3+)" },
      { slug: "gravitacao-forca-peso", label: "Gravitação universal e peso (Nível 3+)" },
      {
        slug: "brilho-fluxo-magnitude-luminosidade",
        label: "Brilho, fluxo, magnitude e luminosidade (Nível 3+)",
      },
      { slug: "unidades-de-distancia", label: "Unidades de distância (Nível 3+)" },
      { slug: "lei-de-hubble", label: "Lei de Hubble" },
      {
        slug: "ondas-espectro-eletromagnetico-doppler",
        label: "Ondas e espectro eletromagnético (comprimento, frequência, velocidade e efeito Doppler)",
      },
      {
        slug: "calor-magnetismo-manchas-solares",
        label: "Calor, magnetismo, campo magnético da Terra e manchas solares",
      },
      {
        slug: "evolucao-estelar-estagios-finais",
        label: "Evolução estelar e estágios finais (anãs brancas, pulsares, buracos negros)",
      },
      {
        slug: "origem-sistema-solar-universo",
        label: "Origem do Sistema Solar e do Universo",
      },
    ],
  },
  {
    slug: "astronautica-base",
    area: "astronautica",
    areaLabel: "Astronáutica",
    label: "Astronáutica — Base (Níveis 1 e 2)",
    shortLabel: "Astronáutica · Base",
    levelsHint: "Níveis 1 e 2",
    description:
      "Introdução aos foguetes, sondas e satélites: o que são, como se diferenciam e para que servem na exploração espacial.",
    subtopics: [
      {
        slug: "foguetes-sondas-satelites",
        label: "O que são e para que servem foguetes, sondas e satélites",
      },
    ],
  },
  {
    slug: "astronautica-aprofundamento",
    area: "astronautica",
    areaLabel: "Astronáutica",
    label: "Astronáutica — Aprofundamento (Nível 3)",
    shortLabel: "Astronáutica · Nível 3",
    levelsHint: "Nível 3",
    description:
      "Conquista do espaço, Marte, Programa Espacial Brasileiro, efeito estufa, corpo humano no espaço e foguetes históricos e atuais.",
    subtopics: [
      {
        slug: "conquista-espaco-exploracao-marte",
        label: "Conquista do espaço e exploração de Marte",
      },
      {
        slug: "programa-espacial-brasileiro",
        label: "Papel do programa espacial brasileiro",
      },
      {
        slug: "efeito-estufa-camada-ozonio",
        label: "Efeito estufa e camada de ozônio",
      },
      { slug: "corpo-humano-no-espaco", label: "Corpo humano no espaço" },
      {
        slug: "foguetes-historicos-e-atuais",
        label: "Foguetes históricos e atuais (Saturno, Ariane, Soyuz, Próton e SpaceX)",
      },
    ],
  },
  {
    slug: "astronautica-ensino-medio",
    area: "astronautica",
    areaLabel: "Astronáutica",
    label: "Astronáutica — Ensino Médio (Nível 4)",
    shortLabel: "Astronáutica · Nível 4",
    levelsHint: "Nível 4",
    description:
      "Corrida Espacial, comunicações, velocidades circular e de escape, órbitas, reentrada, propelente, satélites, ISS e telescópios espaciais.",
    subtopics: [
      { slug: "corrida-espacial-guerra-fria", label: "Corrida Espacial e Guerra Fria" },
      { slug: "comunicacao-de-astronautas", label: "Comunicação de astronautas" },
      {
        slug: "velocidades-espaciais-escape",
        label: "Velocidades de veículos espaciais, circular e de escape",
      },
      {
        slug: "tipos-de-orbita-controle-orbital",
        label: "Tipos de órbita, campo gravitacional terrestre e controle orbital",
      },
      { slug: "reentrada-atmosferica", label: "Reentrada atmosférica" },
      {
        slug: "proporcao-combustivel-propelente",
        label: "Proporção de combustível/propelente na massa do foguete",
      },
      {
        slug: "satelites-iss-telescopios-espaciais",
        label: "Satélites meteorológicos, sensoriamento remoto, ISS, Hubble e James Webb",
      },
    ],
  },
];

export const OBA_SUBTOPIC_LABELS: Record<string, string> = Object.fromEntries(
  OBA_TOPICOS.flatMap((topic) => topic.subtopics.map((sub) => [sub.slug, sub.label]))
);

export const NAV_GROUPS: NavGroup[] = [
  {
    id: "trilhas",
    label: "Trilhas de Estudo",
    to: "/trilhas",
    description: "Rotas de preparação organizadas por objetivo e progressão.",
    icon: "route",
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
        description: "Questões oficiais, questões autorais, ENEM, vestibulares e concursos.",
        icon: "calculator",
      },
      {
        label: "Astronomia e Foguetes",
        to: "/atividades/astronomia",
        description: "OBA e OBAFOG em uma seção dedicada.",
        icon: "rocket",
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
  { label: "Meu perfil", to: "/perfil", icon: "award" },
];

export const INSTITUTIONAL_LINKS: NavItem[] = [
  { label: "Sobre o site", to: "/sobre", icon: "info" },
  { label: "Contato", to: "/contato", icon: "mail" },
  { label: "Termos e Privacidade", to: "/privacidade", icon: "shield" },
];
