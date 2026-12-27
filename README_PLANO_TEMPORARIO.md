# PreparOlímpia — Novo Plano Temporário de Execução

> [!NOTE]
> **MANTER ESTE ARQUIVO AO FINALIZAR!**
> Este documento organiza em ordem de prioridade (da mais importante para a menos importante) tudo o que foi planejado e implementado no PreparOlímpia com base no mapeamento do repositório.
> Assim que uma etapa for concluída e validada (`typecheck`, `build` e `test:e2e`), marque os itens. **NÃO apague este arquivo (`README_PLANO_TEMPORARIO.md`) ao concluir o plano** — ele deve ser preservado como histórico de execução.

---

## Ordem de Prioridade das Etapas

1. **Etapa 1 — Qualidade, SEO Técnico, PWA Básico e Limpeza de Legado** *(alto impacto e baixo esforço)*
2. **Etapa 2 — Direitos LGPD na Conta (`/perfil`) e Segurança Avançada de Autenticação** *(essencial para público estudantil em produção)*
3. **Etapa 3 — Conteúdo Real do Banco Próprio, Imagens e Painel Administrativo (`admin`)** *(ativa o diferencial da plataforma)*
4. **Etapa 4 — Automação de CI/CD, Testes de Backend, Observabilidade e Operação** *(confiabilidade em produção)*
5. **Etapa 5 — Curadoria de Videoaulas/Cursos e Simulados Cronometrados** *(engajamento e prática guiada)*
6. **Etapa 6 — Trilhas de Estudo Anuais, Metas, Streaks e Selos** *(retenção contínua)*
7. **Etapa 7 — Expansão para ENEM, Vestibulares, Concursos e Novas Olimpíadas** *(ampliação de alcance)*
8. **Etapa 8 — Chatbot Tutor de Matemática e Física/Astronomia** *(valor agregado com controle de custos e segurança)*
9. **Etapa 9 — Comunidade: Ranking Geral e Salas de Estudo** *(funcionalidades sociais — maior risco de moderação/anti-cheat)*

---

## Etapa 1 — Qualidade, SEO Técnico, PWA Básico e Limpeza de Legado
- [x] **Assets essenciais em `client/public/`:** adicionar `favicon.svg` / `favicon.ico`, ícones PWA, `manifest.webmanifest`, `robots.txt` e `sitemap.xml`.
- [x] **Metadados em `client/index.html`:** atualizar `<meta name="description">` (incluindo OBA, OBAFOG e o banco interativo de questões autorais), adicionar Open Graph / Twitter Card e títulos/descrições dinâmicos por rota.
- [x] **Code-splitting e performance:** aplicar `React.lazy` + `Suspense` nas rotas (principalmente `QuestionsPage` / KaTeX) para reduzir o bundle inicial (`index-*.js`, hoje ~702 kB).
- [x] **Páginas de sistema:** criar página **404** própria (em vez de redirecionar `*` para `/`) e tela amigável de erro inesperado (**500**) / aviso offline.
- [x] **Remover código legado:** excluir `client/src/components/Layout.tsx`, `client/src/pages/HomePage.tsx` e `client/src/pages/Nivel3Page.tsx` (após confirmar ausência de imports).
- [x] **Alinhar flag `comingSoon`:** remover `comingSoon: true` / `ComingSoonBadge` de `/atividades/matematica/olimpiadas` em `client/src/config/navigation.ts` e `OlimpiadasAtividadesPage.tsx` quando o fluxo filtrado estiver validado.

---

## Etapa 2 — Direitos LGPD na Conta (`/perfil`) e Segurança Avançada
- [x] **Página `/perfil` (substituir `ComingSoonPage`):**
  - [x] Resumo de progresso (questões resolvidas, acertos, aproveitamento e checklist).
  - [x] Edição de dados básicos (nome e apelido público opcional para privacidade de menores).
  - [x] **Exportação de dados/progresso** (JSON).
  - [x] **Exclusão permanente de conta e dados** (com confirmação segura no backend).
- [x] **Fluxos de autenticação essenciais:**
  - [x] **Recuperação de senha** (token único de uso, hash SHA-256 no banco e validade curta) com interface desacoplada de e-mail transacional.
  - [x] **Verificação de e-mail** no cadastro (estrutura, token com hash/expiração e rota `/verificar-email`, sem bloquear estudo enquanto e-mail não estiver configurado).
  - [x] **Bloqueio temporário / backoff** progressivo após falhas consecutivas de login por conta (sem enumeração de e-mails).
  - [x] **Revogação real de sessão** via `tokenVersion` validado em `requireAuth` (incrementado no `/logout`, redefinição de senha e exclusão).
  - [ ] **MFA (2FA)** recomendado para contas `admin` *(documentado para implementação dedicada junto ao painel `admin` na Etapa 3, evitando inchar o escopo da Etapa 2)*.
- [x] **Consentimento de cookies (se aplicável):** `PrivacidadePage.tsx` revisada explicando o uso exclusivo do cookie essencial `HttpOnly` (sem banner invasivo desnecessário) e armazenamento local.
- [ ] **Produção (ação manual na Vercel):** checklist documentado em `server/.env.example`, `client/.env.example` e `README.md` para configurar `TURNSTILE_SECRET_KEY`, `VITE_TURNSTILE_SITE_KEY`, `APP_BASE_URL` e (opcional) `RESEND_API_KEY`/`EMAIL_FROM` no painel da Vercel.

---

## Etapa 3 — Conteúdo Real do Banco Próprio, Imagens e Painel `admin`
- [x] **Seed inicial de questões autorais (`Question`):** conjunto revisado de 10 questões originais em `server/src/data/seeds/authorQuestions.json` (múltipla escolha e dissertativas, com `hint`, `authorSolution`, figuras geométricas SVG e fórmulas KaTeX), integrado de forma idempotente em `server/src/scripts/seed.ts`.
- [x] **Painel administrativo (`admin`):**
  - CRUD visual de **questões autorais** em `/admin` (criar, editar, revisar, pré-visualizar KaTeX e figura ao vivo, publicar/despublicar, soft delete com `deletedAt` e restauração).
  - Gestão de **`PastExam`** e **`ExamQuestionTag`** (links oficiais, anos, níveis, fases e subtópicos).
  - Caixa de entrada para visualizar, filtrar e atualizar status (`new`, `in_review`, `resolved`) das mensagens de **`/api/contact`** (incluindo `erro-questao`, `link-quebrado`, `takedown` e `privacidade-lgpd`).
- [x] **Suporte a imagens/figuras geométricas:** modelo `Question` estendido com `figure` (`url`, `alt` obrigatório, `caption`), figuras SVG otimizadas em `client/public/figures/`, renderização responsiva em `QuestionsPage.tsx` e helper/endpoint opcional `cloudinary` (`POST /api/admin/questions/upload-image`) ativado por variáveis de ambiente.
- [x] **Fluxo de reporte de erro / *takedown*:** botão discreto nas questões (`QuestionsPage.tsx`) e nas provas (`PastExamsPage.tsx`) redirecionando para `/contato` com assunto e referência pré-preenchidos.
- [ ] **MFA (TOTP RFC 6238) para contas `admin`:** mantido como próximo item dedicado de hardening operacional (sem inchar o escopo atual).

---

## Etapa 4 — CI/CD, Testes de Backend, Observabilidade e Operação
- [x] **Workflows de CI/CD (`.github/workflows/`):** executar automaticamente em PR/push `npm run typecheck`, `npm run build`, `npm audit` e `npm run test:e2e` (e `npm run test:server`, com cache do Chromium do Playwright em `.github/workflows/ci.yml`).
- [x] **Testes automatizados no backend (`server/`):** cobrir validação `zod`, RBAC/IDOR, paginação/filtros de `/api/questions`, `/api/exam-questions`, `/api/auth/me/progress`, `/api/auth/me/checklist` e `/api/contact` (além de sanitização, `isSafeFigureUrl`, `sanitizeMathContent`, CSRF e `requestLogger` usando `node --test` + `tsx`).
- [x] **Rotina de verificação de links externos:** script em `server/src/scripts/checkOfficialLinks.mjs` (`npm --prefix server run check:links`) para checar URLs oficiais em `PastExam` e `ExamQuestionTag` (ou seeds JSON sem `MONGODB_URI`), com timeout, concorrência controlada e relatório de links quebrados (`404`/timeout/erro).
- [x] **Observabilidade e logs:** logs estruturados em JSON na API (`requestLogger` com `X-Request-Id` sem tokens/cookies/IP bruto/PII) e documentação de monitoramento de erros/uptime (Sentry opcional) e alertas de uso/custo (Vercel, MongoDB Atlas).
- [x] **Ambientes e backup:** documentação da separação `development`, `preview` e `production` e checklist de backup/restauração do MongoDB Atlas em `README.md` e `server/.env.example`.

---

## Etapa 5 — Videoaulas/Cursos Gratuitos e Simulados Cronometrados
- [x] **Videoaulas e Cursos (`/atividades/videoaulas`):**
  - Modelo e rotas de curadoria com links externos gratuitos (Portal da OBMEP, YouTube, Khan Academy etc.) e crédito aos autores.
  - Filtros por conteúdo, dificuldade, plataforma, duração e formato (aula única / curso).
  - Opção de marcar aulas como **assistidas ou salvas** (local para visitantes + sincronizado para autenticados).
- [x] **Integração nos hubs de conteúdo:** conectar resumo/guia do tópico + questões mapeadas + questões autorais + videoaulas recomendadas na mesma página de conteúdo.
- [x] **Simulados (`/atividades/simulados`):**
  - Montagem de simulados por olimpíada ou mistos.
  - Cronômetro opcional, envio final com resumo de desempenho por tema/dificuldade e histórico de tentativas no MongoDB.

---

## Etapa 6 — Trilhas de Estudo Anuais, Metas, Streaks e Selos
- [x] **Todas as Trilhas (`/trilhas/todas`):** catálogo anual dividido em módulos/semanas (combinando teoria, videoaulas, listas de questões e simulados).
- [x] **Minhas Trilhas (`/trilhas/minhas`):** painel pessoal com percentual concluído, retomada rápida e revisão de pontos fracos.
- [x] **Metas e Selos (`/trilhas/metas`):** metas semanais, sequência de dias estudados (*streak* com fuso consistente `America/Sao_Paulo` / UTC) e sistema de conquistas/badges desbloqueadas por progresso real.

---

## Etapa 7 — Expansão para ENEM, Vestibulares, Concursos e Novas Olimpíadas
- [x] **ENEM (`/atividades/matematica/enem`):** questões autorais no estilo do ENEM, filtros por competência/tema e links oficiais de provas e gabaritos anteriores.
- [x] **Vestibulares (`/atividades/matematica/vestibulares`):** listas por tema/dificuldade e resoluções comentadas.
- [x] **Concursos (`/atividades/matematica/concursos`):** foco em porcentagem, regra de três, juros, lógica e probabilidade.
- [x] **Novas olimpíadas:** ampliar guias e acervo de links oficiais (`PastExam` / `ExamQuestionTag`) para **Cactus** e outras competições previstas no roadmap.

---

## Etapa 8 — Chatbot Tutor de Matemática e Física/Astronomia
- [ ] **API segura no backend:** chave do provedor de IA exclusivamente no servidor, validação `zod`, rate limiting e cota diária/mensal por usuário para controle de custos.
- [ ] **Experiência pedagógica:** modo de dicas progressivas (dica leve → estratégia → resolução passo a passo), ciente da questão/nível/tópico e com renderização via `MathText` (KaTeX).
- [ ] **Proteção e privacidade:** mitigação contra *prompt injection*, bloqueio de desvio de assunto e proibição de enviar dados pessoais do estudante ao provedor externo.

---

## Etapa 9 — Comunidade: Ranking Geral e Salas de Estudo
- [ ] **Código de conduta e moderação:** regras claras para menores de idade, filtro contra apelidos/nomes ofensivos e fluxo de denúncia.
- [ ] **Ranking Geral (`/comunidade/ranking`):**
  - Ranking geral e semanal/mensal com pontuação validada exclusivamente no backend (anti-cheat).
  - Uso obrigatório de apelidos/iniciais (sem expor e-mail ou nome completo).
- [ ] **Salas de Estudo (`/comunidade/salas`):**
  - Criação de salas privadas por código/link de convite.
  - Desafios, metas semanais e placar interno exclusivo do grupo (evitar chat livre sem moderação).
