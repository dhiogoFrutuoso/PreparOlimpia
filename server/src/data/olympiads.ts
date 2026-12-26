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
  slug: "mandacaru" | "canguru" | "obmep" | "obm" | "cactus" | "omif" | "oba" | "obafog";
  group: "nivel-1" | "nivel-2" | "nivel-3" | "astronomia";
  subjectLabel?: string;
  eyebrow: string;
  title: string;
  subtitle: string;
  description: string;
  copyrightNote: string;
  pastExamsCtaLabel?: string;
  activitiesLink?: {
    label: string;
    to: string;
  };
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
  {
    slug: "cactus",
    group: "nivel-2",
    eyebrow: "— Nível 2 —",
    title: "Olimpíada Cactus de Matemática",
    subtitle: "Inclusão, raciocínio lógico e resolução de problemas",
    description:
      "A Olimpíada Cactus de Matemática, organizada pela Associação Cactus, aproxima estudantes de escolas públicas do universo olímpico com provas de múltipla escolha que estimulam interpretação, lógica e confiança na matemática.",
    copyrightNote:
      "Curadoria direta para os canais oficiais da Associação Cactus e do Portal Olímpico, sem hospedar PDFs de terceiros.",
    levels: [
      { badge: "Nível A", label: "Nível A", grades: "3º ao 5º ano (EF) · conforme edital" },
      { badge: "Nível 1", label: "Nível 1", grades: "6º e 7º anos (EF)" },
      { badge: "Nível 2", label: "Nível 2", grades: "8º e 9º anos (EF)" },
    ],
    tips: [
      "Leia cada enunciado com calma e identifique exatamente o que a pergunta pede.",
      "Elimine alternativas absurdas usando estimativas rápidas antes de fazer contas longas.",
      "Pratique problemas de contagem, lógica, frações e geometria intuitiva.",
      "Use as provas de Mandacaru e Canguru como treino complementar de múltipla escolha.",
    ],
    links: [
      {
        label: "Site oficial da Associação Cactus",
        url: "https://associacaocactus.org.br/",
        primary: true,
      },
      {
        label: "Portal Olímpico (gestão e materiais)",
        url: "https://www.portalolimpico.com.br/",
      },
    ],
  },
  {
    slug: "omif",
    group: "nivel-3",
    eyebrow: "— Nível 3 —",
    title: "OMIF",
    subtitle: "Olimpíada de Matemática das Instituições Federais",
    description:
      "A OMIF é uma competição nacional voltada a estudantes de cursos técnicos integrados ao Ensino Médio da Rede Federal. Com provas objetivas e desafios colaborativos, incentiva a matemática aplicada, a lógica e o trabalho em equipe.",
    copyrightNote:
      "Acesso direto ao acervo oficial de provas, gabaritos e resoluções em omif.com.br, sem hospedar PDFs de terceiros.",
    levels: [
      { badge: "1ª Fase", label: "1ª Fase", grades: "Ensino Médio Técnico Integrado · objetiva" },
      { badge: "2ª Fase", label: "2ª Fase", grades: "Final nacional · provas e oficinas" },
      { badge: "Simulados", label: "Simulados", grades: "Listas e desafios preparatórios oficiais" },
    ],
    tips: [
      "Resolva as provas oficiais da 1ª Fase cronometrando o ritmo por questão.",
      "Revise funções, geometria plana e espacial, combinatória e probabilidade.",
      "Confira as resoluções comentadas oficiais para aprender atalhos algébricos.",
      "Treine também questões da OBMEP Nível 3 e vestibulares para ganhar repertório.",
    ],
    links: [
      {
        label: "Provas, gabaritos e materiais oficiais",
        url: "https://omif.com.br/materiais-estudo",
        primary: true,
      },
      {
        label: "Portal oficial da OMIF",
        url: "https://omif.com.br/",
      },
    ],
  },
  {
    slug: "oba",
    group: "astronomia",
    subjectLabel: "Olimpíada de Astronomia e Astronáutica",
    eyebrow: "— Astronomia e Astronáutica —",
    title: "OBA",
    subtitle: "Olimpíada Brasileira de Astronomia e Astronáutica",
    description:
      "A OBA é uma olimpíada nacional em fase única que reúne questões de Astronomia e Astronáutica para todos os anos do Ensino Fundamental e do Ensino Médio. A prova conta com 10 questões (7 de Astronomia e 3 de Astronáutica) voltadas à compreensão científica e ao raciocínio contextualizado.",
    copyrightNote:
      "Acesso direto ao portal oficial da OBA (site.oba.org.br), sem hospedar PDFs de terceiros.",
    pastExamsCtaLabel: "Ver provas antigas organizadas",
    activitiesLink: {
      label: "Estudar conteúdos por edital (6 categorias)",
      to: "/atividades/astronomia/oba",
    },
    levels: [
      { badge: "Nível 1", label: "Nível 1", grades: "1º ao 3º ano (EF)" },
      { badge: "Nível 2", label: "Nível 2", grades: "4º e 5º anos (EF)" },
      { badge: "Nível 3", label: "Nível 3", grades: "6º ao 9º ano (EF)" },
      { badge: "Nível 4", label: "Nível 4", grades: "Ensino Médio" },
    ],
    tips: [
      "Resolva provas antigas do seu nível e revise os gabaritos oficiais.",
      "Separe o estudo entre Astronomia (7 questões) e Astronáutica (3 questões).",
      "Revise fases da Lua, eclipses, estações do ano e Sistema Solar.",
      "Acompanhe missões espaciais atuais e o programa espacial brasileiro.",
      "Pratique leitura atenta de textos e figuras antes de marcar a resposta.",
    ],
    links: [
      {
        label: "Provas e gabaritos oficiais",
        url: "https://site.oba.org.br/provas-e-gabaritos",
        primary: true,
      },
      {
        label: "Regulamento oficial (OBA e OBAFOG)",
        url: "https://site.oba.org.br/regulamento-oba-e-obafog",
      },
    ],
  },
  {
    slug: "obafog",
    group: "astronomia",
    subjectLabel: "Olimpíada Brasileira de Foguetes",
    eyebrow: "— Foguetes Experimentais —",
    title: "OBAFOG",
    subtitle: "Olimpíada Brasileira de Foguetes (antiga MOBFOG)",
    description:
      "A OBAFOG é uma olimpíada prática de fase única realizada na própria escola, em que estudantes projetam, constroem e lançam foguetes experimentais. Os modelos variam de canudo e papel até garrafa PET, reação química, propulsão sólida, multiestágio e eletrônica embarcada.",
    copyrightNote:
      "Acesso direto aos regulamentos e páginas oficiais da OBAFOG em site.oba.org.br.",
    pastExamsCtaLabel: "Ver regulamentos e materiais oficiais",
    activitiesLink: {
      label: "Roteiros, desafios e checklist da OBAFOG",
      to: "/atividades/astronomia/obafog",
    },
    levels: [
      { badge: "Nível 1", label: "Nível 1 · Modelo 1", grades: "1º ao 3º ano (EF) · canudo" },
      { badge: "Nível 2", label: "Nível 2 · Modelo 2", grades: "4º e 5º anos (EF) · papel" },
      { badge: "Nível 3", label: "Nível 3 · Modelo 3", grades: "6º ao 9º ano (EF) · PET água/ar" },
      { badge: "Nível 4", label: "Nível 4 · Modelos 4–7", grades: "Ensino Médio · químico/sólido/eletrônica" },
    ],
    tips: [
      "Leia atentamente o regulamento oficial do modelo do seu nível.",
      "Teste a aerodinâmica (aletas, centro de massa e centro de pressão) antes do lançamento oficial.",
      "Siga todas as orientações de segurança e distância mínima da base de lançamento.",
      "Registre alcance, ângulo, pressão ou proporção de reagentes em um caderno de testes.",
    ],
    links: [
      {
        label: "Regulamentos oficiais (Modelos 1 a 7)",
        url: "https://site.oba.org.br/regulamento-oba-e-obafog",
        primary: true,
      },
      {
        label: "Conheça a OBAFOG (portal oficial)",
        url: "https://site.oba.org.br/o-que-e-a-obafog",
      },
      {
        label: "Jornada de Foguetes",
        url: "https://site.oba.org.br/o-que-e-jornada-de-foguetes",
      },
    ],
  },
];
