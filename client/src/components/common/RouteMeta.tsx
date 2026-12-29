import { useEffect } from "react";
import { useLocation } from "react-router-dom";
import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../../config/navigation";
import { getObafogCourseBySlug } from "../../data/obafogCourses";
import { STUDY_TRACKS } from "../../data/studyTracks";

export interface DocumentMetaConfig {
  title: string;
  description: string;
  robots?: string;
  canonicalPath?: string;
}

const SITE_NAME = "PreparOlímpia";
const CANONICAL_ORIGIN = (
  import.meta.env.VITE_SITE_URL || "https://preparolimpia.vercel.app"
).replace(/\/+$/, "");
const OG_IMAGE_URL = `${CANONICAL_ORIGIN}/og-image.png`;

const DEFAULT_META: DocumentMetaConfig = {
  title: "PreparOlímpia — Olimpíadas de Matemática, Astronomia e Foguetes",
  description:
    "Plataforma educacional gratuita para estudantes do Ensino Fundamental e Médio se prepararem para Matemática (Mandacaru, Canguru, OBMEP e OBM) e Astronomia e Foguetes (OBA e OBAFOG), com banco interativo de questões autorais e links oficiais de provas antigas.",
  robots: "index, follow",
};

const OLYMPIAD_META_NAMES: Record<string, string> = {
  mandacaru: "Olimpíada Mandacaru",
  canguru: "Canguru de Matemática",
  obmep: "OBMEP",
  obm: "OBM",
  cactus: "Olimpíada Cactus",
  omif: "OMIF",
  oba: "OBA",
  obafog: "OBAFOG",
};

const EXACT_ROUTE_META: Record<string, DocumentMetaConfig> = {
  "/": DEFAULT_META,
  "/trilhas": {
    title: "Trilhas de Estudo — PreparOlímpia",
    description:
      "Visão geral das rotas anuais de preparação para olimpíadas de Matemática, Astronomia e Foguetes, ENEM, vestibulares e concursos.",
  },
  "/trilhas/todas": {
    title: "Todas as Trilhas — PreparOlímpia",
    description:
      "Catálogo anual de trilhas guiadas por semanas e módulos para OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG, com teoria, videoaulas, questões e simulados.",
  },
  "/trilhas/minhas": {
    title: "Minhas Trilhas — PreparOlímpia",
    description:
      "Painel pessoal para acompanhar percentual concluído, retomar rapidamente a próxima etapa e revisar pontos fracos com base no seu progresso real.",
    robots: "noindex, follow",
  },
  "/trilhas/metas": {
    title: "Metas e Selos — PreparOlímpia",
    description:
      "Configure metas semanais, acompanhe sua sequência de dias estudados (streak) e desbloqueie selos pelo seu progresso em questões, videoaulas, simulados e trilhas.",
    robots: "noindex, follow",
  },
  "/olimpiadas": {
    title: "Olimpíadas de Matemática, Astronomia e Foguetes — PreparOlímpia",
    description:
      "Catálogo completo com guias, níveis oficiais, dicas práticas e links diretos de provas anteriores para Mandacaru, Canguru, OBMEP, OBM, Cactus, OMIF, OBA e OBAFOG.",
  },
  "/olimpiadas/mandacaru": {
    title: "Olimpíada Mandacaru de Matemática: guia e níveis — PreparOlímpia",
    description:
      "Guia de preparação para a Olimpíada Mandacaru de Matemática: níveis oficiais, checklist de estudo, dicas de raciocínio lógico e links oficiais de provas antigas.",
  },
  "/olimpiadas/canguru": {
    title: "Canguru de Matemática Brasil: guia e níveis — PreparOlímpia",
    description:
      "Prepare-se para o Canguru de Matemática Brasil com resumo dos níveis, estratégias para questões de múltipla escolha, checklist e acesso às provas oficiais.",
  },
  "/olimpiadas/obmep": {
    title: "OBMEP: guia das fases, níveis e dicas — PreparOlímpia",
    description:
      "Guia prático da OBMEP para os níveis 1, 2 e 3: como funcionam a 1ª e a 2ª fase, checklist de preparação e acesso direto às provas e soluções oficiais do IMPA.",
  },
  "/olimpiadas/obm": {
    title: "OBM: guia de preparação, níveis e provas — PreparOlímpia",
    description:
      "Entenda os níveis e o estilo dissertativo da Olimpíada Brasileira de Matemática (OBM), organize seu checklist e acesse o acervo oficial de provas e gabaritos.",
  },
  "/olimpiadas/cactus": {
    title: "Olimpíada Cactus de Matemática: guia e níveis — PreparOlímpia",
    description:
      "Guia da Olimpíada Cactus de Matemática com divisão dos níveis A, 1 e 2, dicas de resolução e links diretos para os canais oficiais da Associação Cactus.",
  },
  "/olimpiadas/omif": {
    title: "OMIF: guia, fases e provas oficiais — PreparOlímpia",
    description:
      "Prepare-se para a Olimpíada de Matemática das Instituições Federais (OMIF) com resumo das fases, checklist de estudo e links para provas, gabaritos e resoluções oficiais.",
  },
  "/olimpiadas/oba": {
    title: "OBA: guia de Astronomia e Astronáutica — PreparOlímpia",
    description:
      "Guia da Olimpíada Brasileira de Astronomia e Astronáutica (OBA) com divisão dos níveis 1 a 4, temas cobrados, checklist de estudo e provas oficiais.",
  },
  "/olimpiadas/obafog": {
    title: "OBAFOG: guia de modelos e foguetes — PreparOlímpia",
    description:
      "Preparação para a Olimpíada Brasileira de Foguetes (OBAFOG): níveis e modelos de 1 a 7, regulamentos oficiais, segurança e dicas práticas de construção e lançamento.",
  },
  "/atividades": {
    title: "Atividades de Estudo — PreparOlímpia",
    description:
      "Pratique Matemática (conteúdos, questões autorais mistas e por olimpíada) e Astronomia e Foguetes (OBA e OBAFOG) em listas gratuitas e organizadas.",
  },
  "/atividades/matematica": {
    title: "Atividades de Matemática — PreparOlímpia",
    description:
      "Escolha entre Questões Oficiais de olimpíadas, Questões Autorais inéditas (base dos simulados), ENEM, Vestibulares e Concursos.",
  },
  "/atividades/matematica/oficiais": {
    title: "Questões Oficiais de Matemática — PreparOlímpia",
    description:
      "Acervo oficial de questões de olimpíadas por conteúdos específicos ou em modo misto, com links diretos aos PDFs, gabaritos e resoluções oficiais.",
  },
  "/atividades/matematica/oficiais/mistos": {
    title: "Questões Oficiais Mistas de Matemática — PreparOlímpia",
    description:
      "Explore juntas todas as questões oficiais mapeadas de OBMEP, OBM, Canguru, Mandacaru, Cactus e OMIF com filtros livres.",
  },
  "/atividades/matematica/autorais": {
    title: "Questões Autorais de Matemática — PreparOlímpia",
    description:
      "Questões inéditas criadas pelo PreparOlímpia, separadas das provas oficiais, organizadas por conteúdos ou inspiradas nas olimpíadas.",
  },
  "/atividades/matematica/conteudos": {
    title: "Conteúdos Específicos Oficiais de Matemática — PreparOlímpia",
    description:
      "Estude questões oficiais mapeadas de provas olímpicas divididas em Álgebra, Geometria, Combinatória, Teoria dos Números, Raciocínio Lógico e Probabilidade e Estatística.",
  },
  "/atividades/matematica/mistos": {
    title: "Banco de Questões Autorais por Conteúdo — PreparOlímpia",
    description:
      "Resolva questões autorais de Matemática por tema ou em modo misto, com correção imediata, dicas sob demanda, solução comentada e fórmulas em KaTeX.",
  },
  "/atividades/matematica/olimpiadas": {
    title: "Questões Autorais Inspiradas em Olimpíadas — PreparOlímpia",
    description:
      "Listas de questões autorais inspiradas no estilo de Mandacaru, Canguru, OBMEP, OBM, Cactus e OMIF, separadas das provas oficiais.",
  },
  "/atividades/matematica/enem": {
    title: "Matemática para o ENEM — PreparOlímpia",
    description:
      "Questões autorais no estilo do ENEM com filtros por competência, tema e dificuldade, resoluções comentadas em KaTeX e links oficiais de provas e gabaritos do INEP.",
  },
  "/atividades/matematica/vestibulares": {
    title: "Matemática para Vestibulares — PreparOlímpia",
    description:
      "Listas autorais de Matemática organizadas por assunto e dificuldade para vestibulares, com correção imediata, dicas sob demanda e resoluções comentadas em KaTeX.",
  },
  "/atividades/matematica/concursos": {
    title: "Matemática para Concursos — PreparOlímpia",
    description:
      "Treino de porcentagem, regra de três, juros, raciocínio lógico e probabilidade com filtros por assunto e dificuldade, correção imediata e solução passo a passo.",
  },
  "/atividades/astronomia": {
    title: "Astronomia e Foguetes (OBA e OBAFOG) — PreparOlímpia",
    description:
      "Área dedicada à OBA e à OBAFOG: 6 categorias do edital de Astronomia e Astronáutica, filtros por subtópico e roteiros práticos para os modelos de foguete.",
  },
  "/atividades/astronomia/oba": {
    title: "Atividades da OBA por Categoria — PreparOlímpia",
    description:
      "Índice das 6 categorias oficiais da OBA (Astronomia e Astronáutica nos níveis 1 a 4) com acesso direto aos tópicos e filtros por subtópico do edital.",
  },
  "/atividades/astronomia/obafog": {
    title: "Roteiros e Checklist da OBAFOG — PreparOlímpia",
    description:
      "Guia prático dos Modelos 1 a 7 da OBAFOG, desafios de lançamento, regras de segurança e checklist salvo automaticamente para preparar seu foguete.",
  },
  "/atividades/simulados": {
    title: "Simulados Cronometrados — PreparOlímpia",
    description:
      "Monte simulados por olimpíada ou mistos com cronômetro opcional, resumo de desempenho por tema e dificuldade e revisão comentada com KaTeX.",
  },
  "/atividades/videoaulas": {
    title: "Videoaulas e Cursos Gratuitos — PreparOlímpia",
    description:
      "Curadoria de aulas e cursos gratuitos externos (Portal da OBMEP, YouTube, Khan Academy) com crédito aos autores e filtros por conteúdo, dificuldade e duração.",
  },
  "/comunidade/ranking": {
    title: "Ranking Geral (Em breve) — PreparOlímpia",
    description:
      "Ranking geral e semanal em preparação para acompanhar evolução de forma saudável.",
    robots: "noindex, follow",
  },
  "/comunidade/salas": {
    title: "Salas de Estudo (Em breve) — PreparOlímpia",
    description:
      "Salas privadas de estudo em preparação para treinar em grupo com desafios semanais.",
    robots: "noindex, follow",
  },
  "/entrar": {
    title: "Entrar ou Criar Conta — PreparOlímpia",
    description:
      "Acesse sua conta gratuita no PreparOlímpia para sincronizar checklists de preparação e histórico de questões resolvidas entre dispositivos.",
    robots: "noindex, follow",
  },
  "/esqueci-senha": {
    title: "Recuperar Senha — PreparOlímpia",
    description:
      "Solicite um link único e temporário para redefinir a senha da sua conta no PreparOlímpia.",
    robots: "noindex, follow",
  },
  "/redefinir-senha": {
    title: "Redefinir Senha — PreparOlímpia",
    description:
      "Crie uma nova senha forte para acessar sua conta no PreparOlímpia.",
    robots: "noindex, follow",
  },
  "/verificar-email": {
    title: "Verificação de E-mail — PreparOlímpia",
    description:
      "Confirme seu endereço de e-mail para proteger sua conta no PreparOlímpia.",
    robots: "noindex, follow",
  },
  "/perfil": {
    title: "Meu Perfil e Privacidade — PreparOlímpia",
    description:
      "Acompanhe seu resumo de progresso, edite nome e apelido público, exporte seus dados em JSON ou exclua sua conta conforme a LGPD.",
    robots: "noindex, follow",
  },
  "/admin": {
    title: "Painel Administrativo — PreparOlímpia",
    description:
      "Área restrita para gestão do banco de questões autorais, acervo de provas oficiais e caixa de mensagens.",
    robots: "noindex, nofollow",
  },
  "/sobre": {
    title: "Sobre o PreparOlímpia",
    description:
      "Conheça a proposta educacional gratuita do PreparOlímpia, o foco em Matemática, Astronomia e Foguetes e as regras de curadoria e direitos autorais.",
  },
  "/contato": {
    title: "Contato — PreparOlímpia",
    description:
      "Envie dúvidas, sugestões de conteúdo, aviso de link quebrado ou solicitações relacionadas a dados pessoais e direitos autorais.",
  },
  "/privacidade": {
    title: "Política de Privacidade (LGPD) — PreparOlímpia",
    description:
      "Saiba como o PreparOlímpia trata dados pessoais, cookies de sessão, armazenamento local no navegador e direitos previstos na LGPD.",
  },
  "/termos": {
    title: "Termos de Uso — PreparOlímpia",
    description:
      "Condições de uso gratuito do PreparOlímpia, respeito a direitos autorais, conteúdo autoral e diretrizes de segurança.",
  },
};

function resolveMetaForPath(pathname: string): DocumentMetaConfig {
  const normalized = pathname !== "/" ? pathname.replace(/\/+$/, "") : "/";

  if (EXACT_ROUTE_META[normalized]) {
    return EXACT_ROUTE_META[normalized];
  }

  // /olimpiadas/:slug/provas
  const examsMatch = /^\/olimpiadas\/([^/]+)\/provas$/.exec(normalized);
  if (examsMatch) {
    const slug = examsMatch[1].toLowerCase();
    const name = OLYMPIAD_META_NAMES[slug] || slug.toUpperCase();
    return {
      title: `Provas Antigas Oficiais: ${name} — PreparOlímpia`,
      description: `Filtre por ano, nível e fase as provas, gabaritos e regulamentos oficiais de ${name} com links diretos para o portal organizador.`,
      robots: "index, follow",
    };
  }

  // /atividades/matematica/conteudos/:slug
  const mathTopicMatch = /^\/atividades\/matematica\/conteudos\/([^/]+)$/.exec(normalized);
  if (mathTopicMatch) {
    const slug = mathTopicMatch[1];
    const topic = MATEMATICA_TOPICOS.find((item) => item.slug === slug);
    if (topic) {
      return {
        title: `${topic.label} — Questões Mapeadas | PreparOlímpia`,
        description: `Pratique ${topic.label} com questões de provas olímpicas filtráveis por olimpíada, ano, nível e dificuldade. ${topic.description}`,
        robots: "index, follow",
      };
    }
  }

  // /atividades/astronomia/oba/:slug
  const obaTopicMatch = /^\/atividades\/astronomia\/oba\/([^/]+)$/.exec(normalized);
  if (obaTopicMatch) {
    const slug = obaTopicMatch[1];
    const topic = OBA_TOPICOS.find((item) => item.slug === slug);
    if (topic) {
      return {
        title: `${topic.shortLabel} (${topic.levelsHint}) — OBA | PreparOlímpia`,
        description: `${topic.description} Filtre questões da OBA por subtópico, ano e dificuldade.`,
        robots: "index, follow",
      };
    }
  }

  // /trilhas/curso/:trackId
  const trackCourseMatch = /^\/trilhas\/curso\/([^/]+)$/.exec(normalized);
  if (trackCourseMatch) {
    const id = trackCourseMatch[1];
    const track = STUDY_TRACKS.find((t) => t.id === id || t.olympiad === id);
    if (track) {
      return {
        title: `${track.title} — Curso | PreparOlímpia`,
        description: `${track.subtitle} ${track.description}`,
        robots: "index, follow",
      };
    }
  }

  // /atividades/astronomia/obafog/:courseSlug
  const obafogCourseMatch = /^\/atividades\/astronomia\/obafog\/([^/]+)$/.exec(normalized);
  if (obafogCourseMatch) {
    const course = getObafogCourseBySlug(obafogCourseMatch[1]);
    if (course) {
      return {
        title: `${course.title} — OBAFOG | PreparOlímpia`,
        description: course.shortDescription,
        robots: "index, follow",
      };
    }
  }

  // Qualquer rota desconhecida cai na 404
  return {
    title: "Página não encontrada (404) — PreparOlímpia",
    description:
      "O endereço acessado não foi encontrado. Use os atalhos para voltar às olimpíadas de Matemática, Astronomia e Foguetes, banco de questões ou provas antigas.",
    robots: "noindex, follow",
  };
}

function normalizeCanonicalPath(pathname: string): string {
  if (!pathname || pathname === "/") return "/";
  const withLeadingSlash = pathname.startsWith("/") ? pathname : `/${pathname}`;
  const trimmed = withLeadingSlash.replace(/\/+$/, "");
  return trimmed || "/";
}

function buildCanonicalUrl(pathname: string): string {
  return `${CANONICAL_ORIGIN}${normalizeCanonicalPath(pathname)}`;
}

function upsertMetaTag(
  attribute: "name" | "property",
  key: string,
  content: string
) {
  const selector = `meta[${attribute}="${key}"]`;
  let tag = document.head.querySelector<HTMLMetaElement>(selector);
  if (!tag) {
    tag = document.createElement("meta");
    tag.setAttribute(attribute, key);
    document.head.appendChild(tag);
  }
  tag.setAttribute("content", content);
}

function upsertLinkTag(rel: string, href: string) {
  let link = document.head.querySelector<HTMLLinkElement>(`link[rel="${rel}"]`);
  if (!link) {
    link = document.createElement("link");
    link.setAttribute("rel", rel);
    document.head.appendChild(link);
  }
  link.setAttribute("href", href);
}

export function applyDocumentMeta(meta: DocumentMetaConfig) {
  const canonicalPath =
    meta.canonicalPath ??
    (typeof window !== "undefined" ? window.location.pathname : "/");
  const canonicalUrl = buildCanonicalUrl(canonicalPath);

  document.title = meta.title;
  upsertLinkTag("canonical", canonicalUrl);
  upsertMetaTag("name", "description", meta.description);
  upsertMetaTag("name", "robots", meta.robots || "index, follow");
  upsertMetaTag("property", "og:site_name", SITE_NAME);
  upsertMetaTag("property", "og:url", canonicalUrl);
  upsertMetaTag("property", "og:title", meta.title);
  upsertMetaTag("property", "og:description", meta.description);
  upsertMetaTag("property", "og:image", OG_IMAGE_URL);
  upsertMetaTag("name", "twitter:title", meta.title);
  upsertMetaTag("name", "twitter:description", meta.description);
  upsertMetaTag("name", "twitter:image", OG_IMAGE_URL);
}

export function useDocumentMeta(meta: DocumentMetaConfig) {
  const { title, description, robots, canonicalPath } = meta;
  useEffect(() => {
    applyDocumentMeta({ title, description, robots, canonicalPath });
  }, [title, description, robots, canonicalPath]);
}

export function RouteMeta() {
  const { pathname } = useLocation();

  useEffect(() => {
    const meta = resolveMetaForPath(pathname);
    applyDocumentMeta({ ...meta, canonicalPath: pathname });
  }, [pathname]);

  return null;
}
