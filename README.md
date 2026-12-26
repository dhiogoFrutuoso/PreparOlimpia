# PreparOlímpia — Contexto do Projeto

> **Documento de referência para humanos e novos chats.** Reúne visão geral, arquitetura atual, modelos de dados, rotas, scripts, testes e deploy do repositório.
>
> - Ideias e funcionalidades futuras: [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md)
> - Guia rápido para agentes de IA: [AGENTS.md](AGENTS.md)

---

## 1. Visão Geral e Princípios

O **PreparOlímpia** é uma plataforma educacional **gratuita** voltada para estudantes do Ensino Fundamental e Médio se prepararem para:
- **Matemática:** Mandacaru, Canguru, OBMEP, OBM, Cactus, OMIF, conteúdos específicos, ENEM, vestibulares e concursos.
- **Astronomia e Foguetes:** OBA e OBAFOG (seção dedicada em expansão).

Princípios do projeto:
- **Curadoria direta e legal:** não hospeda PDFs ou provas de terceiros; links apontam para os portais oficiais das instituições organizadoras (boas práticas da Lei nº 9.610/98).
- **100% gratuito:** nenhum material é comercializado ou colocado atrás de paywall.
- **Banco próprio autoral:** questões e resoluções armazenadas no MongoDB devem ser originais (sem cópia literal de provas protegidas).
- **Progressão acessível:** o checklist de preparação funciona sem login (via `localStorage`) e sincroniza na conta quando o estudante autentica.

---

## 2. Stack e Versões Principais

| Camada | Tecnologias |
| --- | --- |
| **Raiz (Monorepo simples)** | `npm` scripts, `concurrently` `^9.1.2`, ESM (`"type": "module"`) |
| **Frontend (`client/`)** | React `^19.0.0`, React DOM `^19.0.0`, React Router DOM `^7.4.0`, `react-icons` `^5.7.0`, `katex`, TypeScript `^5.8.2`, Vite `^6.2.1`, CSS puro (`src/styles.css`) |
| **Backend (`server/`)** | Node.js, Express `^5.1.0`, TypeScript `^5.8.2`, `tsx` `^4.19.3`, Mongoose `^9.13.6` (MongoDB), Zod `^4.6.7`, `jsonwebtoken` `^9.0.2`, `bcryptjs` `^3.0.2`, `cookie-parser`, `express-rate-limit`, `helmet` `^8.1.0`, `cors` `^2.8.5`, `dotenv` `^16.4.7`, `cloudinary` `^2.12.1` |
| **Testes E2E (`e2e/`)** | `@playwright/test` `^1.66.1` (desktop `1440×900` e mobile `390×844`) |
| **Deploy** | Vercel (projeto único: `client/dist` estático + serverless function `api/index.js` servindo `/api/*`) |

---

## 3. Estrutura Real de Pastas e Arquivos

```text
Site/
├── .agents/                          # Skills locais do repositório (design system e QA Playwright)
├── .github/
│   └── workflows/
│       └── ci.yml                    # Pipeline de CI (typecheck, build, audit, test:server e test:e2e)
├── api/
│   └── index.js                      # Entrypoint serverless da Vercel (reexporta server/dist/app.js)
├── client/
│   ├── index.html                    # Metadados SEO, Open Graph, Twitter Card, PWA e fontes
│   ├── public/
│   │   ├── apple-touch-icon.png      # Ícone iOS (180×180)
│   │   ├── favicon.ico               # Favicon legado (16×16 e 32×32)
│   │   ├── favicon.svg               # Favicon vetorial derivado da BrandLogo
│   │   ├── figures/                  # Figuras geométricas SVG otimizadas para questões autorais
│   │   ├── icon-192.png              # Ícone PWA (192×192)
│   │   ├── icon-512.png              # Ícone PWA (512×512)
│   │   ├── icon-maskable-512.png     # Ícone PWA maskable (512×512)
│   │   ├── manifest.webmanifest      # Manifesto PWA em pt-BR com atalhos
│   │   ├── robots.txt                # Regras de indexação (ajuste o domínio se usar domínio próprio)
│   │   ├── sitemap.xml               # Mapa das rotas públicas implementadas
│   │   └── logos/                    # Emblemas locais das olimpíadas
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts                # Dev server em :5173 com proxy /api -> http://localhost:4000
│   └── src/
│       ├── main.tsx
│       ├── App.tsx                   # Rotas React Router com React.lazy + Suspense e AppErrorBoundary
│       ├── styles.css                # Estilos globais
│       ├── types.ts                  # Tipos compartilhados no frontend
│       ├── config/
│       │   └── navigation.ts         # Fonte única da arquitetura de navegação e tópicos
│       ├── components/
│       │   ├── admin/                # Abas do painel administrativo (questões, provas/tags, contato)
│       │   ├── BrandLogo.tsx
│       │   ├── Emblems.tsx           # Emblemas SVG das olimpíadas
│       │   ├── common/
│       │   │   ├── AppErrorBoundary.tsx # Tela amigável de erro inesperado (500) sem expor stack trace
│       │   │   ├── CategoryCard.tsx
│       │   │   ├── ComingSoonBadge.tsx
│       │   │   ├── ComingSoonPage.tsx
│       │   │   ├── MathText.tsx        # Renderização segura de fórmulas KaTeX ($...$ e $$...$$)
│       │   │   ├── NavIcon.tsx
│       │   │   ├── OfflineBanner.tsx   # Aviso discreto de modo offline / reconexão
│       │   │   ├── RouteMeta.tsx       # Atualização dinâmica de title, description, OG e robots por rota
│       │   │   └── TurnstileWidget.tsx # Integração opcional Cloudflare Turnstile
│       │   └── layout/               # Shell mobile-first atual
│       │       ├── AppShell.tsx
│       │       ├── BottomNav.tsx
│       │       ├── Breadcrumb.tsx
│       │       ├── CategoryDrawer.tsx
│       │       └── TopBar.tsx
│       ├── context/
│       │   └── AuthContext.tsx       # Estado de auth via cookie HttpOnly + checklist local/remoto
│       ├── data/
│       │   ├── olympiads.ts          # Fallback local do catálogo de olimpíadas
│       │   ├── studyTracks.ts        # Catálogo anual de trilhas (OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG)
│       │   └── topicGuides.ts        # Resumos, conceitos-chave e dicas dos 6 temas de Matemática
│       ├── lib/
│       │   ├── api.ts                # Wrapper fetch para /api com credentials: "include"
│       │   └── studyMetrics.ts       # Cálculo de streak (America/Sao_Paulo), metas semanais, pontos fracos e selos
│       └── pages/
│           ├── AdminPage.tsx         # Painel administrativo restrito a role === "admin" (/admin)
│           ├── AuthPage.tsx          # Login e cadastro (apelido opcional, senha forte + Turnstile opcional)
│           ├── ContatoPage.tsx       # Formulário conectado a POST /api/contact (honeypot + LGPD)
│           ├── ForgotPasswordPage.tsx # Solicitação de link de redefinição (/esqueci-senha)
│           ├── NotFoundPage.tsx      # Página 404 editorial com atalhos úteis
│           ├── OlympiadPage.tsx      # Template para Mandacaru, Canguru, OBMEP, OBM, OBA e OBAFOG
│           ├── PerfilPage.tsx        # Perfil, resumo de progresso e direitos LGPD (/perfil)
│           ├── PrivacidadePage.tsx   # Política de Privacidade (LGPD, menores, cookies e tokenVersion)
│           ├── QuestionsPage.tsx     # Banco interativo de questões autorais (/atividades/matematica/mistos)
│           ├── ResetPasswordPage.tsx # Redefinição de senha com token de uso único (/redefinir-senha)
│           ├── SobrePage.tsx         # Missão e diretrizes de direitos autorais
│           ├── TermosPage.tsx        # Termos de Uso da plataforma
│           ├── VerifyEmailPage.tsx   # Confirmação de e-mail por token (/verificar-email)
│           ├── home/
│           │   └── LandingPage.tsx
│           ├── trilhas/
│           │   ├── MetasSelosPage.tsx    # Metas semanais, streak (America/Sao_Paulo) e selos por progresso real
│           │   ├── MinhasTrilhasPage.tsx # Painel pessoal, retomada rápida e revisão de pontos fracos
│           │   ├── TodasTrilhasPage.tsx  # Catálogo anual em módulos/semanas com progresso local/sincronizado
│           │   └── TrilhasHubPage.tsx    # Hub de trilhas com resumo rápido
│           ├── olimpiadas/
│           │   ├── OlimpiadasCatalogPage.tsx
│           │   └── PastExamsPage.tsx # Provas antigas oficiais com filtros por ano/nível/fase
│           └── atividades/
│               ├── AtividadesHubPage.tsx
│               ├── AstronomiaHubPage.tsx # Hub de Astronomia e Foguetes (OBA e OBAFOG)
│               ├── ConteudosListPage.tsx
│               ├── ConteudoTopicPage.tsx # Guia do tópico, atalhos, questões mapeadas e videoaulas recomendadas
│               ├── MatematicaHubPage.tsx
│               ├── ObaAtividadesPage.tsx # Índice numerado das 6 categorias da OBA
│               ├── ObaTopicPage.tsx      # Filtros facetados multi-seleção por categoria/subtópico da OBA
│               ├── ObafogAtividadesPage.tsx # Roteiros por modelo (1–7), desafios e checklist OBAFOG
│               ├── OlimpiadasAtividadesPage.tsx
│               ├── SimuladosPage.tsx     # Simulados cronometrados com revisão KaTeX e histórico
│               └── VideoaulasPage.tsx    # Curadoria de videoaulas/cursos gratuitos com filtros e progresso
├── server/
│   ├── .env.example
│   ├── package.json
│   ├── tsconfig.json
│   └── src/
│       ├── index.ts                  # Bootstrap HTTP local (PORT 4000)
│       ├── app.ts                    # Configuração Express (helmet, cors, JSON, rotas, erros)
│       ├── config/
│       │   ├── db.ts                 # Conexão Mongoose com cache global (compatível com serverless)
│       │   └── env.ts                # Leitura e defaults das variáveis de ambiente
│       ├── data/
│       │   ├── authorQuestionsSeed.ts # Loader do seed de questões autorais
│       │   ├── olympiads.ts          # Catálogo estático das olimpíadas
│       │   ├── pastExamsSeed.ts      # Helpers/dados de apoio para provas antigas
│       │   ├── videoLessonsSeed.ts   # Loader do seed de videoaulas e cursos gratuitos
│       │   └── seeds/
│       │       ├── authorQuestions.json # Seed inicial de questões originais com KaTeX e figuras
│       │       ├── canguru.json      # Seed de provas da Canguru
│       │       ├── pastExams.json    # Seed consolidado de provas antigas oficiais
│       │       ├── questionTags.json # Seed de questões mapeadas por tema/subtópico
│       │       └── videoLessons.json # Curadoria inicial de aulas/cursos externos gratuitos
│       ├── lib/
│       │   ├── cloudinary.ts         # Helper opcional para upload de figuras geométricas
│       │   ├── email.ts              # Interface desacoplada de e-mail transacional (Resend ou no-op seguro)
│       │   ├── questionSchemas.ts    # Schemas Zod compartilhados de Question (inclui figure/soft delete)
│       │   ├── security.ts           # Tokens opacos, hash SHA-256, sanitização e Turnstile
│       │   ├── simuladoSchemas.ts    # Schemas Zod e cálculo de desempenho por tema/dificuldade
│       │   └── videoSchemas.ts       # Schemas Zod de VideoLesson e progresso de aulas
│       ├── middleware/
│       │   ├── auth.ts               # requireDatabase, requireAuth (JWT + tokenVersion), requireRole
│       │   ├── csrf.ts               # Proteção CSRF por Origin/Referer
│       │   ├── rateLimit.ts          # Rate limits por categoria de rota
│       │   └── requestLogger.ts      # Log estruturado JSON (sem PII/cookies/tokens/IP bruto)
│       ├── models/
│       │   ├── ExamQuestionTag.ts    # Mapeamento facetado de questões de provas antigas
│       │   ├── PastExam.ts           # Catálogo de links oficiais de provas antigas
│       │   ├── Question.ts           # Questões autorais do banco próprio
│       │   ├── SimuladoAttempt.ts    # Histórico de simulados cronometrados por usuário
│       │   ├── User.ts               # Usuários, papéis, checklist, questões e videoaulas sincronizadas
│       │   └── VideoLesson.ts        # Curadoria de videoaulas e cursos gratuitos externos
│       ├── routes/
│       │   ├── admin.ts              # /api/admin (RBAC estrito admin)
│       │   ├── auth.ts               # /api/auth
│       │   ├── examQuestions.ts      # /api/exam-questions
│       │   ├── health.ts             # /api/health
│       │   ├── olympiads.ts          # /api/olympiads
│       │   ├── questions.ts          # /api/questions
│       │   ├── simulados.ts          # /api/simulados
│       │   └── videos.ts             # /api/videos
│       └── scripts/
│           ├── checkOfficialLinks.mjs   # Verifica URLs oficiais (MongoDB ou seeds JSON) com timeout/relatório
│           ├── collectOfficialLinks.mjs # Utilitário para coleta de links oficiais
│           └── seed.ts                  # Popula PastExam e ExamQuestionTag no MongoDB
│   └── tests/
│       ├── api-routes.test.ts        # Testes HTTP de RBAC/IDOR, CSRF, filtros, paginação, progresso e contato
│       └── security-and-schemas.test.ts # Testes de sanitização, isSafeFigureUrl, Zod e requestLogger
├── e2e/
│   ├── faceted-filters.spec.ts       # Testes dos filtros facetados multi-seleção (com mock da API)
│   ├── questions-interactive.spec.ts # Testes da resolução interativa, KaTeX, paginação e progresso
│   └── smoke.spec.ts                 # Smoke, responsividade sem overflow e redirecionamentos
├── playwright.config.ts              # Config Playwright (desktop 1440×900 e mobile 390×844)
├── package.json                      # Scripts raiz
├── vercel.json                       # Config de build/rewrites na Vercel
├── AGENTS.md                         # Guia local para agentes de IA
├── README.md                         # Este documento
└── ROADMAP_IDEIAS.md                 # Ideias futuras (não implementadas)
```

---

## 4. Rotas do Frontend (`client/src/App.tsx`)

Todas as rotas são renderizadas dentro de `AppShell`.

### Rotas implementadas

| Rota | Componente | Descrição |
| --- | --- | --- |
| `/` | `LandingPage` | Página inicial com atalhos principais |
| `/trilhas` | `TrilhasHubPage` | Hub de trilhas de estudo com resumo rápido de progresso e sequência |
| `/trilhas/todas` | `TodasTrilhasPage` | Catálogo anual em módulos/semanas para OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG |
| `/trilhas/minhas` | `MinhasTrilhasPage` | Painel pessoal com percentual concluído, retomada rápida e revisão de pontos fracos |
| `/trilhas/metas` | `MetasSelosPage` | Metas semanais configuráveis, sequência de dias (`America/Sao_Paulo`) e selos |
| `/olimpiadas` | `OlimpiadasCatalogPage` | Catálogo de olimpíadas de Matemática e Astronomia |
| `/olimpiadas/mandacaru` | `OlympiadPage slug="mandacaru"` | Guia da Olimpíada Mandacaru |
| `/olimpiadas/canguru` | `OlympiadPage slug="canguru"` | Guia da Olimpíada Canguru |
| `/olimpiadas/obmep` | `OlympiadPage slug="obmep"` | Guia da OBMEP |
| `/olimpiadas/obm` | `OlympiadPage slug="obm"` | Guia da OBM |
| `/olimpiadas/cactus` | `OlympiadPage slug="cactus"` | Guia da Olimpíada Cactus de Matemática (Níveis A, 1 e 2) e links oficiais |
| `/olimpiadas/omif` | `OlympiadPage slug="omif"` | Guia da OMIF (Ensino Médio Técnico) e links diretos para provas/resoluções oficiais |
| `/olimpiadas/oba` | `OlympiadPage slug="oba"` | Guia da OBA (Níveis 1–4, dicas, checklist e links oficiais) |
| `/olimpiadas/obafog` | `OlympiadPage slug="obafog"` | Guia da OBAFOG (níveis/modelos 1–7, dicas e links oficiais) |
| `/olimpiadas/:slug/provas` | `PastExamsPage` | Listagem de provas antigas / regulamentos oficiais com filtros |
| `/atividades` | `AtividadesHubPage` | Hub geral de atividades |
| `/atividades/matematica` | `MatematicaHubPage` | Hub de atividades de Matemática |
| `/atividades/matematica/conteudos` | `ConteudosListPage` | Lista de conteúdos específicos de Matemática |
| `/atividades/matematica/conteudos/:slug` | `ConteudoTopicPage` | Guia rápido do tema, atalhos para questões autorais/simulado, questões mapeadas e videoaulas recomendadas |
| `/atividades/matematica/mistos` | `QuestionsPage` | Banco interativo de questões autorais (correção imediata, dicas, solução comentada, filtros, paginação, progresso e KaTeX) |
| `/atividades/matematica/olimpiadas` | `OlimpiadasAtividadesPage` | Atividades filtradas por olimpíada (Mandacaru, Canguru, OBMEP, OBM, Cactus e OMIF) com estratégia e links oficiais |
| `/atividades/matematica/enem` | `EnemPage` | Questões autorais no estilo do ENEM com filtros por competência (`C1–C7`), tema e dificuldade, KaTeX e links oficiais do INEP |
| `/atividades/matematica/vestibulares` | `VestibularesPage` | Listas autorais por assunto e dificuldade com dicas e resoluções comentadas em KaTeX |
| `/atividades/matematica/concursos` | `ConcursosPage` | Treino focado em porcentagem, regra de três, juros, raciocínio lógico e probabilidade com filtros e solução passo a passo |
| `/atividades/simulados` | `SimuladosPage` | Simulados cronometrados por olimpíada ou mistos, resumo por tema/dificuldade, revisão KaTeX e histórico |
| `/atividades/videoaulas` | `VideoaulasPage` | Curadoria de videoaulas e cursos gratuitos externos com crédito aos autores, filtros e marcação de assistidas/salvas |
| `/atividades/astronomia` | `AstronomiaHubPage` | Hub de Astronomia e Foguetes (OBA, OBAFOG e 6 categorias do edital) |
| `/atividades/astronomia/oba` | `ObaAtividadesPage` | Índice numerado das 6 categorias da OBA (3 Astronomia + 3 Astronáutica) |
| `/atividades/astronomia/oba/:slug` | `ObaTopicPage` | Tópicos mapeados da OBA com filtros facetados multi-seleção por subtópico |
| `/atividades/astronomia/obafog` | `ObafogAtividadesPage` | Roteiros práticos dos Modelos 1–7, desafios e checklist da OBAFOG |
| `/entrar` | `AuthPage` | Login e criação de conta (apelido opcional, cookie `HttpOnly` + Turnstile opcional) |
| `/esqueci-senha` | `ForgotPasswordPage` | Solicitação de link único de redefinição de senha (sem enumeração de e-mails) |
| `/redefinir-senha` | `ResetPasswordPage` | Redefinição de senha com token temporário de uso único e revogação de sessões |
| `/verificar-email` | `VerifyEmailPage` | Confirmação de e-mail por token com validade curta |
| `/perfil` | `PerfilPage` | Resumo de progresso, edição de nome/apelido, exportação JSON e exclusão de conta (LGPD) |
| `/admin` | `AdminPage` | Painel administrativo restrito a `role === "admin"`: questões autorais (KaTeX + figura + soft delete), provas/tags e caixa de mensagens |
| `/sobre` | `SobrePage` | Propósito, curadoria e direitos autorais |
| `/contato` | `ContatoPage` | Formulário conectado a `POST /api/contact` (anti-spam honeypot, LGPD e Turnstile opcional) |
| `/privacidade` | `PrivacidadePage` | Política de Privacidade (LGPD, proteção a menores, cookies e direitos do titular) |
| `/termos` | `TermosPage` | Termos de Uso gratuito, direitos autorais e regras de segurança |

### Rotas em construção (`ComingSoonPage`)

| Grupo | Rotas |
| --- | --- |
| **Comunidade** | `/comunidade/ranking`, `/comunidade/salas` |

### Redirecionamentos de compatibilidade e fallback

| Rota antiga | Destino |
| --- | --- |
| `/nivel-1` | `/olimpiadas/mandacaru` |
| `/nivel-2` | `/olimpiadas/canguru` |
| `/nivel-3` | `/olimpiadas` |
| `/obmep` | `/olimpiadas/obmep` |
| `/obm` | `/olimpiadas/obm` |
| `/questoes` | `/atividades/matematica/mistos` |
| `*` | `NotFoundPage` (404 editorial com atalhos reais e `noindex`) |

---

## 5. API REST (`server/src/app.ts`)

Base local via proxy do Vite: `/api`. Middlewares globais: `trust proxy`, `requestLogger` (JSON estruturado com `X-Request-Id`, método, caminho sem query string, status e duração — sem cookies, tokens, IP bruto ou PII), `helmet()` endurecido (CSP, HSTS em produção, `nosniff`, `Referrer-Policy`, `frameguard`), `Permissions-Policy`, `cors()` com whitelist estrita (`CLIENT_ORIGIN`), `cookieParser()`, `express.json({ limit: "256kb" })` e proteção CSRF por `Origin`/`Referer` (`requireSameOriginCsrf`). Rotas `/api/*` inexistentes retornam `404` e erros não tratados retornam `500` com log estruturado sem expor stack trace ao cliente.

### Saúde (`/api/health`)
- `GET /api/health` — retorna `status`, `service`, `env` (`development` | `preview` | `production`), `database` (`connected` | `disconnected`), `authConfigured`, `runtime` (`vercel-serverless` | `node`) e `timestamp`. Tenta conectar ao MongoDB se `MONGODB_URI` estiver configurada.

### Olimpíadas e Provas Antigas (`/api/olympiads`)
- `GET /api/olympiads` — lista o catálogo estático (`OLYMPIADS`).
- `GET /api/olympiads/:slug/exams` — lista provas publicadas (`PastExam`) da olimpíada (`mandacaru`, `canguru`, `obmep`, `obm`, `cactus`, `omif`, `oba`, `obafog`), ordenadas por `year desc`, `phase`, `level`, `variant`. Query params opcionais: `year` (inteiro `1979–2100`), `level`, `phase`. Retorna `{ olympiad, items, total, filters: { years, levels, phases } }`.
- `GET /api/olympiads/:slug` — retorna os detalhes e links oficiais de uma olimpíada do catálogo estático.

### Questões Mapeadas com Filtros Facetados (`/api/exam-questions`)
- `GET /api/exam-questions/summary` — contagem de questões/tópicos publicados agrupada por `topic` e `total`. Aceita `?area=` (`matematica` por padrão, `astronomia`, `astronautica`, `oba` ou lista separada por vírgula).
- `GET /api/exam-questions/facets` — calcula contagens facetadas (excluindo o próprio campo em cada faceta, incluindo `areas` e `subtopics`) e listas de filtros disponíveis para os query params aplicados.
- `GET /api/exam-questions` — lista itens mapeados publicados com `facets` e `filters`. Aceita **filtros multi-seleção** (parâmetros repetidos ou separados por vírgula): `area`, `olympiad`, `year`, `level`, `phase`, `topic`, `subtopic`, `difficulty`, além de `limit` (default `200`, máximo `500`).
- `GET /api/exam-questions/:id` — retorna uma questão mapeada publicada por `ObjectId`.
- `POST /api/exam-questions` *(JWT + `admin`)* — cria novo mapeamento (valida com Zod; retorna `409` em duplicidade de chave composta).
- `PATCH /api/exam-questions/:id` *(JWT + `admin`)* — atualiza parcialmente.
- `DELETE /api/exam-questions/:id` *(JWT + `admin`)* — remove o registro (`204`).

### Autenticação, Perfil e Direitos LGPD (`/api/auth`)
Rate limiting geral (`60 req / 15 min`) em `/api/auth` e estrito (`10 req / 15 min`) em operações sensíveis (`/register`, `/login`, `/forgot-password`, `/reset-password`, `/verify-email`, `/resend-verification` e `DELETE /me`). Sessão via cookie `preparolimpia_session` (`HttpOnly`, `Secure` em produção, `SameSite=Lax`), com fallback compatível para header `Authorization: Bearer`. Toda sessão validada por `requireAuth` verifica `tokenVersion` no banco para permitir revogação real no servidor.
- `POST /api/auth/register` — cria usuário com `role: "student"`, `nickname` opcional, política de senha forte (mín. 8 chars, maiúscula, minúscula e número), Turnstile opcional, hash `bcryptjs` (custo 12), gera token de verificação de e-mail (salvo apenas como SHA-256), define cookie `HttpOnly` e retorna `{ user, emailVerificationSent }`.
- `POST /api/auth/login` — valida credenciais (mitigação de timing attack), bloqueio temporário/backoff progressivo após 5 falhas consecutivas (`1, 2, 5, 10, 15 min`) sem vazar se o e-mail existe, Turnstile opcional, define cookie `HttpOnly` e retorna `{ user }`.
- `POST /api/auth/logout` — incrementa `tokenVersion` (revogando todas as sessões ativas) quando houver token válido e limpa o cookie `HttpOnly`.
- `POST /api/auth/forgot-password` — gera token aleatório de uso único, armazena apenas hash SHA-256 + validade curta (`PASSWORD_RESET_EXPIRES_MINUTES`, padrão `30 min`), aciona o serviço desacoplado de e-mail e sempre retorna resposta genérica (sem enumeração e sem expor token).
- `POST /api/auth/reset-password` — valida token via hash SHA-256 e validade, aplica nova senha forte, limpa bloqueio de login, incrementa `tokenVersion` para encerrar sessões anteriores e limpa o cookie.
- `POST /api/auth/verify-email` — confirma e-mail via hash SHA-256 do token e expiração (`EMAIL_VERIFY_EXPIRES_HOURS`, padrão `24h`).
- `POST /api/auth/resend-verification` *(auth)* — reenvia link de confirmação de e-mail quando o usuário ainda não verificou (sem bloquear o estudo enquanto e-mail não estiver configurado).
- `GET /api/auth/me` *(auth)* — retorna perfil autenticado (`name`, `nickname`, `emailVerified`, `createdAt`, `completedChecklistKeys`, `questionProgress`).
- `PATCH /api/auth/me` *(auth + rate limit)* — atualiza `name` e/ou `nickname` público opcional (sanitizado e validado com Zod).
- `GET /api/auth/me/export` *(auth)* — exporta dados pessoais básicos, resumo de progresso, checklist e histórico de questões em JSON com `Content-Disposition: attachment` e `Cache-Control: no-store` (sem `passwordHash`, `tokenVersion` ou hashes internos).
- `DELETE /api/auth/me` *(auth + rate limit estrito)* — exclui permanentemente a conta e seus dados exigindo confirmação explícita (`"EXCLUIR"`) e senha atual, incrementando `tokenVersion` e limpando o cookie `HttpOnly`.
- `PUT /api/auth/me/checklist` *(auth)* — salva `completedChecklistKeys` deduplicadas (máx. 200 itens, cada chave até 60 chars, formato alfanumérico/`_`/`-`/`:`).
- `PUT /api/auth/me/progress` *(auth + rate limit)* — sincroniza o histórico de questões resolvidas (`questionProgress`, máx. 500 registros deduplicados por `questionId`, validados com Zod).
- `PUT /api/auth/me/videos` *(auth + rate limit)* — sincroniza videoaulas marcadas como assistidas ou salvas (`videoProgress`, máx. 500 registros deduplicados por `videoId`, validados com Zod).
- `PUT /api/auth/me/tracks` *(auth + rate limit)* — sincroniza trilhas iniciadas/pausadas (`trackProgress`), metas semanais (`studyGoals`) e datas de estudo (`studyActivityDates` no fuso `America/Sao_Paulo`).

> **MFA (2FA) para contas `admin`:** planejado como próxima subetapa junto ao painel administrativo (Etapa 3), usando TOTP (RFC 6238) com segredo criptografado em repouso e códigos de recuperação em hash, mantendo o escopo atual focado nos direitos LGPD e segurança essencial de sessão.

### Contato (`/api/contact`)
- `POST /api/contact` — rate limit (`5 req / 15 min`), validação `zod`, aceite LGPD obrigatório, campo honeypot anti-spam (`website`), Turnstile opcional e persistência em `ContactMessage` (sem armazenar IP bruto). Assuntos aceitos: `duvida`, `sugestao`, `erro-questao`, `link-quebrado`, `takedown`, `privacidade-lgpd`, `outro`.

### Painel Administrativo (`/api/admin`) *(todas as rotas exigem `requireDatabase` + `requireAuth` + `requireRole("admin")`)*
- `GET /api/admin/overview` — contagens de questões (publicadas, rascunhos, arquivadas), provas, tags, mensagens e flag `cloudinaryConfigured`.
- `GET /api/admin/questions`, `POST /api/admin/questions`, `PATCH /api/admin/questions/:id`, `DELETE /api/admin/questions/:id` — gestão completa de questões autorais com figura validada (`alt` obrigatório), prévia no frontend, publicação, soft delete (`deletedAt`) e restauração (`restore: true`).
- `POST /api/admin/questions/upload-image` — upload opcional de figura geométrica (PNG, JPEG, WEBP ou SVG até ~2 MB) via Cloudinary quando configurado por variáveis de ambiente.
- `GET /api/admin/past-exams`, `POST /api/admin/past-exams`, `PATCH /api/admin/past-exams/:id`, `DELETE /api/admin/past-exams/:id` — gestão de `PastExam`.
- `GET /api/admin/exam-questions`, `POST /api/admin/exam-questions`, `PATCH /api/admin/exam-questions/:id`, `DELETE /api/admin/exam-questions/:id` — gestão de `ExamQuestionTag`.
- `GET /api/admin/contact`, `PATCH /api/admin/contact/:id` — inbox de mensagens com filtros por status (`new`, `in_review`, `resolved`) e assunto, e atualização de status/`adminNote`.

### Videoaulas e Cursos Gratuitos (`/api/videos`)
- `GET /api/videos` — lista videoaulas e cursos externos publicados (`VideoLesson`) com filtros `topic`, `area`, `olympiad`, `difficulty`, `platform`, `format` (`aula` | `curso`) e `duration` (`curta` ≤ 15 min | `media` 16–45 min | `longa` > 45 min), além de paginação (`page`, `limit`).
- `GET /api/videos/:id` — retorna uma videoaula publicada por `ObjectId`.

### Simulados Cronometrados (`/api/simulados`)
- `GET /api/simulados/questions` — monta um simulado aleatório a partir de questões publicadas de múltipla escolha (`Question`), aceitando `olympiad` (`misto`, `mandacaru`, `canguru`, `obmep`, `obm`, `geral`), `topic`, `level`, `difficulty` e `count` (`1–30`).
- `GET /api/simulados/attempts` *(auth)* — lista o histórico de tentativas do usuário autenticado (mais recentes primeiro).
- `POST /api/simulados/attempts` *(auth + rate limit)* — corrige o simulado no servidor consultando as questões reais no MongoDB, calcula desempenho por tema e dificuldade e persiste `SimuladoAttempt`.
- `DELETE /api/simulados/attempts/:id` *(auth + rate limit)* — remove uma tentativa própria do usuário (com escopo `userId` contra IDOR).

### Banco de Questões Autorais (`/api/questions`)
- `GET /api/questions` — lista questões com `published: true` e `deletedAt: null` e paginação (`page` default `1`, `limit` default `10`, máx. `50`). Aceita filtros `olympiad`, `topic`, `subtopic`, `competency`, `level` e `difficulty`. Retorna `{ items, total, page, limit, totalPages, filters }`.
- `GET /api/questions/:id` — retorna uma questão publicada específica (não arquivada).
- `POST /api/questions` *(JWT + `admin`)* — cria questão autoral vinculada a `createdBy` (incluindo `hint` e `figure` opcionais).
- `PATCH /api/questions/:id` *(JWT + `admin`)* — atualiza parcialmente (aceita `restore: true`).
- `DELETE /api/questions/:id` *(JWT + `admin`)* — soft delete (`published: false`, `deletedAt: new Date()`).

---

## 6. Modelos de Dados (Mongoose)

### `User` (`server/src/models/User.ts`)
- `name`: string (`2–100` chars, obrigatório, trim)
- `nickname`: string opcional (até `40` chars, default `""`, exibido futuramente em rankings/salas para privacidade de menores)
- `email`: string (único, lowercase, trim, obrigatório)
- `passwordHash`: string (`select: false`, obrigatório)
- `role`: `"student" | "admin"` (default `"student"`, obrigatório)
- `tokenVersion`: number (default `0`, usado para revogação real de sessões no servidor)
- `failedLoginAttempts`: number (`select: false`, default `0`, contador de falhas consecutivas)
- `lockUntil`: `Date | null` (`select: false`, default `null`, janela de bloqueio temporário progressivo)
- `emailVerified`: boolean (default `false`)
- `emailVerifyTokenHash`: `string | null` (`select: false`, hash SHA-256)
- `emailVerifyExpiresAt`: `Date | null` (`select: false`)
- `passwordResetTokenHash`: `string | null` (`select: false`, hash SHA-256)
- `passwordResetExpiresAt`: `Date | null` (`select: false`)
- `lastPasswordChangedAt`: `Date | null` (default `null`)
- `completedChecklistKeys`: `string[]` (default `[]`)
- `questionProgress`: `[{ questionId, selectedOption?, correct, selfAssessed, answeredAt }]` (sem `_id`, default `[]`)
- `videoProgress`: `[{ videoId, watched, saved, updatedAt }]` (sem `_id`, default `[]`)
- `trackProgress`: `[{ trackId, status, completedStepIds, startedAt, updatedAt, lastActivityAt }]` (sem `_id`, default `[]`)
- `studyGoals`: `{ weeklyQuestionsTarget, weeklyVideosTarget, weeklyModulesTarget, timezone }` (default `10 / 2 / 1 / "America/Sao_Paulo"`)
- `studyActivityDates`: `string[]` (datas `YYYY-MM-DD` no fuso `America/Sao_Paulo`, default `[]`)
- `timestamps`: `createdAt`, `updatedAt`

### `VideoLesson` (`server/src/models/VideoLesson.ts`)
- `title`, `description`, `url` (HTTPS), `platform` (`"portal-obmep" | "youtube" | "khan-academy" | "outro"`), `author` (crédito explícito), `authorUrl`
- `area` (`"matematica" | "astronomia" | "astronautica"`), `topic`, `olympiads`, `difficulty`, `format` (`"aula" | "curso"`), `durationMinutes`, `language`, `published`
- **Índices:** único em `{ title, topic, platform }`; composto em `{ published, topic, difficulty, platform, format, durationMinutes }`.
- `timestamps`: `createdAt`, `updatedAt`

### `SimuladoAttempt` (`server/src/models/SimuladoAttempt.ts`)
- `userId` (ref `User`, indexado), `title`, `olympiad` (`"mandacaru" | "canguru" | "obmep" | "obm" | "geral" | "misto"`), `level`, `difficulty`
- `questionIds`, `answers` (`[{ questionId, selectedOption, correct, topic, difficulty }]`)
- `totalQuestions`, `correctCount`, `accuracyPercent`, `timerEnabled`, `timeLimitSeconds`, `elapsedSeconds`
- `byTopic` (`[{ topic, total, correct, accuracyPercent }]`), `byDifficulty` (`[{ difficulty, total, correct, accuracyPercent }]`), `completedAt`
- **Índice composto:** `{ userId: 1, completedAt: -1 }`.
- `timestamps`: `createdAt`, `updatedAt`

### `Question` (`server/src/models/Question.ts`)
- `title`: string (máx. `140`, obrigatório)
- `statement`: string (obrigatório)
- `olympiad`: `"mandacaru" | "canguru" | "obmep" | "obm" | "cactus" | "omif" | "enem" | "vestibulares" | "concursos" | "geral"` (obrigatório, indexado)
- `level`: string (obrigatório, indexado)
- `topic`: string (obrigatório, indexado)
- `subtopic`: string (opcional, default `""`, indexado)
- `competency`: string (opcional, default `""`, ex.: `C1–C7` do ENEM, indexado)
- `difficulty`: `"facil" | "medio" | "dificil"` (default `"medio"`, indexado)
- `type`: `"multipla_escolha" | "dissertativa"` (default `"multipla_escolha"`)
- `options`: `[{ label, text }]` (sem `_id`, default `[]`)
- `correctOption`: string (opcional)
- `hint`: string (dica opcional exibida sob demanda, default `""`)
- `authorSolution`: string (solução comentada passo a passo, default `""`)
- `figure`: `{ url, alt, caption? } | null` (figura geométrica opcional com URL HTTPS ou `/figures/...` e `alt` obrigatório)
- `isOriginal`: boolean (default `true`)
- `sourceNote`: string (default `"Questão autoral PreparOlímpia."`)
- `published`: boolean (default `false`, indexado)
- `deletedAt`: `Date | null` (soft delete, default `null`, indexado)
- `createdBy`: `ObjectId` ref `User` (obrigatório)
- **Índice composto:** `{ published: 1, deletedAt: 1, olympiad: 1, topic: 1, level: 1, difficulty: 1, createdAt: -1 }`.
- `timestamps`: `createdAt`, `updatedAt`

### `PastExam` (`server/src/models/PastExam.ts`)
- `olympiad`: `"mandacaru" | "canguru" | "obmep" | "obm" | "oba" | "obafog"` (obrigatório, indexado)
- `year`: number (`1979–2100`, obrigatório, indexado)
- `edition`: string (default `""`)
- `phase`: string (obrigatório, indexado)
- `level`: string (obrigatório, indexado)
- `variant`: string (default `""`)
- `examPdfUrl`: string (obrigatório)
- `answerKeyUrl`: string (default `""`)
- `solutionUrl`: string (default `""`)
- `officialPortalUrl`: string (obrigatório)
- `published`: boolean (default `true`, indexado)
- **Índices:** único em `{ olympiad, year, phase, level, variant }`; consulta em `{ olympiad, year: -1, phase, level }`.
- `timestamps`: `createdAt`, `updatedAt`

### `ExamQuestionTag` (`server/src/models/ExamQuestionTag.ts`)
- `pastExamId`: `ObjectId | null` ref `PastExam` (default `null`)
- `area`: `"matematica" | "astronomia" | "astronautica"` (default `"matematica"`, indexado)
- `olympiad`: `"mandacaru" | "canguru" | "obmep" | "obm" | "oba" | "obafog"` (obrigatório, indexado)
- `year`: number (`1979–2100`, obrigatório, indexado)
- `phase`: string (obrigatório, default `"1ª Fase"`)
- `level`: string (obrigatório, indexado)
- `questionNumber`: number (`1–100`, obrigatório)
- `title`: string (máx. `160`, obrigatório)
- `summary`: string (máx. `400`, default `""`)
- `topic`: `MATH_TOPICS` (`"algebra"`, `"geometria"`, `"combinatoria"`, `"teoria-dos-numeros"`, `"logica"`, `"probabilidade-estatistica"`) ou `OBA_TOPICS` (`"astronomia-base"`, `"astronomia-aprofundamento"`, `"astronomia-ensino-medio"`, `"astronautica-base"`, `"astronautica-aprofundamento"`, `"astronautica-ensino-medio"`) (obrigatório, indexado)
- `subtopics`: `string[]` (default `[]`, indexado)
- `difficulty`: `"facil" | "medio" | "dificil"` (obrigatório, default `"medio"`, indexado)
- `examPdfUrl`: string (obrigatório)
- `answerKeyUrl`: string (default `""`)
- `solutionUrl`: string (default `""`)
- `officialPortalUrl`: string (default `""`)
- `published`: boolean (default `true`, indexado)
- **Índices:** único em `{ olympiad, year, phase, level, questionNumber }`; consultas em `{ topic, olympiad, year: -1, difficulty }` e `{ area, topic, olympiad, year: -1, difficulty }`.
- `timestamps`: `createdAt`, `updatedAt`

---

## 7. Scripts e Como Rodar Localmente

### Instalação e ambiente
1. Instale as dependências:
   ```bash
   npm install
   npm --prefix server install
   npm --prefix client install
   ```
2. Copie `server/.env.example` para `server/.env` e preencha:
   - `MONGODB_URI` — MongoDB Atlas ou local (`mongodb://127.0.0.1:27017/preparolimpia`)
   - `JWT_SECRET` — segredo aleatório forte
   - `JWT_EXPIRES_IN` — ex.: `7d`
   - `CLIENT_ORIGIN` — ex.: `http://localhost:5173` (múltiplas origens separadas por vírgula)
   - `TURNSTILE_SECRET_KEY` — *(opcional)* ativa verificação Cloudflare Turnstile no backend
3. *(Opcional)* Copie `client/.env.example` para `client/.env` e preencha `VITE_TURNSTILE_SITE_KEY` para exibir o widget anti-robô nos formulários.

### Scripts da raiz (`package.json`)

| Script | Descrição |
| --- | --- |
| `npm run dev` | Executa `dev:server` (`:4000`) e `dev:client` (`:5173`) em paralelo via `concurrently` |
| `npm run dev:client` | Sobe apenas o servidor Vite de desenvolvimento |
| `npm run dev:server` | Sobe apenas a API Express com `tsx watch` |
| `npm run build` | Compila `server` (`server/dist`) e `client` (`client/dist`) |
| `npm run build:client` | Build de produção do frontend (`client/dist`) |
| `npm run build:server` | Build de produção da API (`server/dist`) |
| `npm run typecheck` | Executa `tsc --noEmit` em `server` e `client` |
| `npm run seed` | Executa `server/src/scripts/seed.ts` para popular `PastExam` (445 registros), `ExamQuestionTag` (3.957 tags), `Question` (24 questões autorais: olimpíadas, ENEM, vestibulares e concursos) e `VideoLesson` (19 videoaulas/cursos gratuitos) |
| `npm run test:server` | Roda a suíte de testes de backend (`node --import tsx --test tests/*.test.ts`) |
| `npm run test:e2e` | Roda a suíte Playwright (desktop e mobile) |
| `npm run test:e2e:ui` | Abre o runner interativo do Playwright |

No pacote `server/`, também há os scripts utilitários:
- `npm --prefix server run collect:exams` (`server/src/scripts/collectOfficialLinks.mjs`)
- `npm --prefix server run check:links` (`server/src/scripts/checkOfficialLinks.mjs`) — verifica URLs oficiais em `PastExam` e `ExamQuestionTag` no MongoDB (ou nos seeds JSON `pastExams.json` e `questionTags.json` quando sem `MONGODB_URI`), com timeout, concorrência controlada e relatório de alertas/links quebrados sem abortar no primeiro erro. Suporta `--source=auto|seeds|db`, `--timeout=8000`, `--concurrency=8`, `--max-urls=N`, `--json=relatorio.json` e `--no-fail`.

> **Nota:** Sem `MONGODB_URI`, a API sobe normalmente e o catálogo público de olimpíadas continua funcionando (com fallback local no frontend); rotas que dependem do banco retornam `503`.

---

## 8. Testes End-to-End (Playwright)

Configurados em [playwright.config.ts](playwright.config.ts):
- **Servidor de teste:** `npm --prefix client run preview -- --host 127.0.0.1 --port 4173 --strictPort` (rode `npm run build:client` antes se houver alterações no frontend).
- **Projetos:** `desktop` (`1440×900`, Desktop Chrome) e `mobile` (`390×844`, Pixel 7).
- **Relatórios:** `list` e `html` (`playwright-report/`), com `trace: "retain-on-failure"` e `screenshot: "only-on-failure"`.

Suítes atuais em `e2e/`:
- `e2e/smoke.spec.ts` — verifica carregamento das rotas principais sem overflow horizontal (em `360px`, `390px` e `1440px`) e sem erros de console (ignorando chamadas `/api/` no preview estático), página 404 dedicada, metadados SEO dinâmicos (`title`/`description`) entre rotas, status ativo de `/atividades/matematica/olimpiadas` e redirecionamentos de compatibilidade.
- `e2e/faceted-filters.spec.ts` — valida o comportamento dos filtros facetados multi-seleção usando os dados de `server/src/data/seeds/questionTags.json`.
- `e2e/questions-interactive.spec.ts` — valida resolução interativa em `/atividades/matematica/mistos` (múltipla escolha, feedback imediato, dica, solução comentada, dissertativa com rascunho/autoavaliação, filtros, paginação, progresso em `localStorage`, renderização KaTeX e responsividade em `360px`).
- `e2e/profile.spec.ts` — valida `/perfil` (estado visitante sem overflow em `360px`/`390px`/`1440px` e fluxo autenticado mockado: edição de nome/apelido, exportação JSON e confirmação de exclusão de conta), além de `/esqueci-senha`, `/redefinir-senha` e `/verificar-email`.
- `e2e/admin.spec.ts` — valida `/admin` (bloqueio para visitantes e estudantes, renderização das abas de questões, provas/tags e mensagens para `admin` mockado sem overflow em `360px`/`390px`/`1440px`), figuras geométricas responsivas com `alt` e fluxo de reporte de erro nas questões e provas.
- `e2e/videoaulas-and-simulados.spec.ts` — valida `/atividades/videoaulas` (filtros, marcação assistida/salva, crédito aos autores), integração de guia/atalhos/videoaulas em `/atividades/matematica/conteudos/algebra`, `/atividades/simulados` (montagem, cronômetro, pausar/retomar, envio, resumo por tema/dificuldade e revisão KaTeX) e ausência de overflow em `360px`/`390px`/`1440px`.
- `e2e/trilhas.spec.ts` — valida `/trilhas`, `/trilhas/todas` (filtros, iniciar/pausar trilha e concluir etapas), `/trilhas/minhas` (percentual, retomada rápida e revisão de pontos fracos), `/trilhas/metas` (streak em `America/Sao_Paulo`, metas semanais configuráveis e desbloqueio real de selos) e ausência de overflow em `360px`/`390px`/`1440px`.
- `e2e/expansao-etapa7.spec.ts` — valida `/atividades/matematica/enem`, `/atividades/matematica/vestibulares`, `/atividades/matematica/concursos` (filtros por competência/assunto, KaTeX, links oficiais do INEP e ausência de "Em breve"), guias e provas oficiais de `/olimpiadas/cactus` e `/olimpiadas/omif`, e zero overflow horizontal em `360px`/`390px`/`1440px`.

---

## 9. CI/CD, Observabilidade, Ambientes e Deploy na Vercel

### Pipeline de CI (`.github/workflows/ci.yml`)
Executado automaticamente em `push` e `pull_request` na branch `main`:
1. `npm ci`, `npm --prefix server ci` e `npm --prefix client ci`
2. `npm run typecheck`
3. `npm run build`
4. `npm audit --omit=dev --audit-level=high` (nos três pacotes, sem quebrar por avisos baixos/moderados)
5. `npm run test:server`
6. Instalação com cache do Chromium do Playwright e execução de `npm run test:e2e` (publicando `playwright-report/` em caso de falha)

### Observabilidade, Monitoramento e Alertas
- **Logs estruturados:** `requestLogger` emite uma linha JSON por requisição (`timestamp`, `level`, `event`, `env`, `requestId`, `method`, `path` sem query string, `status`, `durationMs`), sem registrar tokens, cookies, corpo da requisição, IP bruto ou dados pessoais. Erros não tratados em `/api/*` usam `event: "api_error"` com `requestId` (`X-Request-Id`).
- **Uptime e erros:** configure monitor externo de uptime apontando para `GET /api/health` (esperando HTTP `200` e `database: "connected"`). Para rastreamento de exceções em produção, use Sentry opcional (`SENTRY_DSN` reservado em `server/.env.example`) mantendo sanitização de PII (`sendDefaultPii: false`).
- **Alertas de uso e custo:** ative notificações de cota/faturamento na **Vercel** (Functions/Bandwidth) e no **MongoDB Atlas** (conexões, armazenamento, CPU e IOPS).
- **Checagem periódica de links oficiais:** agende `npm --prefix server run check:links -- --json=links-report.json` (ex.: semanalmente via cron/GitHub Actions) para detectar `404`/timeouts nas provas externas.

### Separação de Ambientes
- **`development`:** execução local (`npm run dev`), banco local ou cluster de desenvolvimento isolado, `JWT_SECRET` exclusivo e `TURNSTILE_SECRET_KEY` opcional.
- **`preview`:** deployments de PR na Vercel (`VERCEL_ENV=preview`), banco de staging separado, `JWT_SECRET` distinto de produção e `CLIENT_ORIGIN` adequado.
- **`production`:** branch `main` na Vercel (`VERCEL_ENV=production`), MongoDB Atlas dedicado, backups automáticos ativos, `TURNSTILE_SECRET_KEY` + `VITE_TURNSTILE_SITE_KEY`, `APP_BASE_URL` e `CLIENT_ORIGIN` em `https://`.

### Checklist de Backup e Restauração (MongoDB Atlas)
- [ ] Ativar snapshots automáticos diários no cluster de produção (ou Continuous Cloud Backup em planos M10+).
- [ ] Definir política de retenção mínima (ex.: 7 dias diários + 4 semanas).
- [ ] Manter rotina complementar eventual de exportação lógica segura (`mongodump --uri="$MONGODB_URI" --archive=backup.gz --gzip`) fora do repositório.
- [ ] Testar restauração periodicamente (ex.: trimestralmente) em um banco **temporário isolado** (nunca sobre produção), validando contagens de `users`, `questions`, `pastexams`, `examquestiontags` e `contactmessages`.
- [ ] Validar `GET /api/health` e um fluxo de leitura/autenticação após o teste, removendo o banco temporário ao final.

### Deploy na Vercel (Projeto Único)

Configurado via [vercel.json](vercel.json) e [api/index.js](api/index.js):
- **Build command:** `npm run build`
- **Output directory:** `client/dist`
- **API Serverless:** `/api` e `/api/(.*)` redirecionados para `api/index.js` (que reexporta `server/dist/app.js` e reutiliza o cache de conexão Mongoose).
- **SPA fallback:** qualquer outra rota entrega `/index.html`.
- **Variáveis na Vercel (checklist de produção):**
  - `MONGODB_URI` — string de conexão do MongoDB Atlas
  - `JWT_SECRET` — segredo aleatório forte (mín. 32–48 bytes)
  - `JWT_EXPIRES_IN` — ex.: `7d`
  - `CLIENT_ORIGIN` — domínio final em `https://` (ex.: `https://preparolimpia.vercel.app`)
  - `APP_BASE_URL` — URL pública base usada nos links de redefinição/verificação
  - `TURNSTILE_SECRET_KEY` — chave secreta Cloudflare Turnstile (par de `VITE_TURNSTILE_SITE_KEY` no frontend)
  - `VITE_TURNSTILE_SITE_KEY` — chave pública do widget Turnstile (escopo frontend/build)
  - `RESEND_API_KEY` e `EMAIL_FROM` — *(opcional)* ativa envio de e-mails transacionais de recuperação e verificação
  - `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` e `CLOUDINARY_FOLDER` — *(opcional)* ativa upload de figuras geométricas no painel `/admin`
  - `LOG_REQUESTS` — *(opcional, padrão `true`)* logs estruturados JSON de requisições HTTP
  - `SENTRY_DSN` — *(opcional)* reservado para integração futura de monitoramento de erros

---

## 10. Estado Atual e Pendências

- **Implementado:** navegação mobile-first (`AppShell`, `TopBar`, `BottomNav`, `CategoryDrawer`, `Breadcrumb`), páginas de olimpíadas de Matemática (`Mandacaru`, `Canguru`, `OBMEP`, `OBM`) e de Astronomia/Foguetes (`OBA`, `OBAFOG`), catálogo de provas e regulamentos oficiais (`PastExam` + `/api/olympiads/:slug/exams`), mapeamento facetado multi-seleção por conteúdo/área/subtópico (`ExamQuestionTag` + `/api/exam-questions`), banco interativo de questões autorais (`QuestionsPage` em chunk lazy com KaTeX isolado via `React.lazy` + `Suspense`), página ativa de atividades por olimpíada (`/atividades/matematica/olimpiadas`), roteiros e checklist da OBAFOG, assets PWA/SEO em `client/public/` (`favicon.svg`, `favicon.ico`, ícones PNG, `manifest.webmanifest`, `robots.txt` e `sitemap.xml`), metadados dinâmicos por rota (`RouteMeta` / `useDocumentMeta`), páginas de sistema (`NotFoundPage` 404, `AppErrorBoundary` 500 e `OfflineBanner`), autenticação JWT com cookie `HttpOnly` e revogação via `tokenVersion`, bloqueio progressivo por falhas de login, fluxos de recuperação de senha e verificação de e-mail desacoplados, página `/perfil` com direitos LGPD (resumo, edição de nome/apelido, exportação JSON e exclusão permanente), páginas legais LGPD atualizadas e suíte Playwright.
- **Em aberto / próximos passos:** acompanhe a visão de longo prazo em [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md).
- **Pontos específicos pendentes no código atual:**
  - Autenticação em duas etapas (MFA/TOTP RFC 6238) para contas `admin` permanece no planejamento de hardening operacional.
  - Demais rotas listadas em `ComingSoonPage` (trilhas, ENEM/vestibulares/concursos e comunidade) ainda aguardam implementação.
  - Se o site passar a usar domínio próprio em produção, atualizar as URLs base em `client/public/robots.txt` e `client/public/sitemap.xml` (hoje apontando para `https://preparolimpia.vercel.app`).
  - Persistência atual no navegador: sessão via cookie `HttpOnly` (`preparolimpia_session`), checklist local em `preparolimpia_checklist_v1`, progresso de questões em `preparolimpia_question_progress_v1`, progresso de videoaulas em `preparolimpia_video_progress_v1`, histórico local de simulados em `preparolimpia_simulado_history_v1` (fallbacks para visitantes; sincronizados no MongoDB quando autenticado) e rascunhos dissertativos em `preparolimpia_question_drafts_v1` (somente local).

---

## 11. Regras de Continuidade

1. **Não quebrar o fluxo atual:** antes de concluir mudanças de código, manter `npm run typecheck`, `npm run build` e (quando aplicável) `npm run test:e2e` passando.
2. **Respeitar direitos autorais:** não adicionar PDFs de provas de terceiros nem copiar enunciados oficiais protegidos.
3. **Sem segredos no código:** nunca commitar `server/.env`, tokens ou chaves de API.
4. **Atualizar documentação:** sempre que adicionar novas rotas, modelos ou páginas, atualizar este `README.md`.
5. **Seguir o roadmap:** consultar [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md) antes de propor arquitetura.
6. **Commit automático sem coautoria:** ao concluir alterações e validar, fazer commit automaticamente no Git **sem** incluir trailers `Co-authored-by:` na mensagem.
