# PreparOlímpia — Contexto Completo do Projeto

> **Documento de referência para humanos e novos chats.** Este arquivo reúne a visão geral, arquitetura atual, modelos de dados, rotas, convenções, deploy e skills recomendadas para que qualquer sessão consiga se contextualizar rapidamente sem precisar reler o repositório inteiro.
>
> Para a visão de **novas funcionalidades e melhorias futuras** (ainda **não implementadas** no código atual), consulte [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md).

---

## 1. Visão Geral e Missão

O **PreparOlímpia** é uma plataforma educacional **gratuita e sem fins lucrativos** voltada para estudantes do Ensino Fundamental e Médio se prepararem para olimpíadas de matemática (atualmente: **Mandacaru**, **Canguru**, **OBMEP** e **OBM**).

Princípios do projeto:
- **Curadoria direta e legal:** não hospeda PDFs ou provas de terceiros; todos os botões apontam para os portais oficiais das instituições organizadoras (boas práticas da Lei nº 9.610/98).
- **100% gratuito:** nenhum material de terceiros é comercializado ou colocado atrás de paywall.
- **Banco próprio autoral:** questões e resoluções armazenadas no MongoDB devem ser originais da equipe (sem cópia literal de provas protegidas).
- **Progressão acessível:** o checklist de preparação funciona mesmo sem login (via `localStorage`) e sincroniza na conta quando o aluno autentica.

---

## 2. Stack e Versões Principais

| Camada | Tecnologias |
| --- | --- |
| **Raiz (Monorepo simples)** | `npm` scripts, `concurrently` `^9.1.2`, ESM (`"type": "module"`) |
| **Frontend (`client/`)** | React `^19.0.0`, React DOM `^19.0.0`, React Router DOM `^7.4.0`, TypeScript `^5.8.2`, Vite `^6.2.1`, CSS puro (`src/styles.css`) |
| **Backend (`server/`)** | Node.js, Express `^5.1.0`, TypeScript `^5.8.2`, `tsx` `^4.19.3`, Mongoose `^9.13.6` (MongoDB), Zod `^4.6.7`, `jsonwebtoken` `^9.0.2`, `bcryptjs` `^3.0.2`, `helmet` `^8.1.0`, `cors` `^2.8.5`, `dotenv` `^16.4.7` |
| **Deploy** | Vercel (projeto único: `client/dist` estático + serverless function `api/index.js` servindo `/api/*`) |

---

## 3. Estrutura de Pastas e Arquivos

```text
Site/
├── api/
│   └── index.js                 # Entrypoint serverless da Vercel (reexporta server/dist/app.js)
├── client/
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts           # Dev server em :5173 com proxy /api -> http://localhost:4000
│   └── src/
│       ├── main.tsx
│       ├── App.tsx              # Definição das rotas React Router
│       ├── styles.css           # Estilos globais (tema visual atual)
│       ├── types.ts             # Tipos compartilhados no frontend
│       ├── components/
│       │   ├── BrandLogo.tsx
│       │   ├── Emblems.tsx      # Emblemas SVG das olimpíadas
│       │   └── Layout.tsx       # Header, pill-nav, footer, fundo decorativo
│       ├── context/
│       │   └── AuthContext.tsx  # Estado de auth JWT + checklist local/remoto
│       ├── data/
│       │   └── olympiads.ts     # Fallback local do catálogo de olimpíadas
│       ├── lib/
│       │   └── api.ts           # Wrapper fetch para /api com Bearer token
│       └── pages/
│           ├── HomePage.tsx     # Hero, cards de níveis e barra de recursos
│           ├── OlympiadPage.tsx # Template reutilizado por Mandacaru, Canguru, OBMEP e OBM
│           ├── Nivel3Page.tsx   # Hub de escolha entre OBMEP e OBM
│           ├── QuestionsPage.tsx# Listagem do banco de questões com filtros básicos
│           ├── AuthPage.tsx     # Login e cadastro
│           ├── SobrePage.tsx    # Missão e diretrizes de direitos autorais
│           └── ContatoPage.tsx  # Formulário local (ainda sem envio por e-mail/API)
├── server/
│   ├── .env.example
│   ├── package.json
│   ├── tsconfig.json
│   └── src/
│       ├── index.ts             # Bootstrap HTTP local (PORT 4000)
│       ├── app.ts               # Configuração Express (helmet, cors, JSON, rotas, erros)
│       ├── config/
│       │   ├── env.ts           # Leitura e defaults das variáveis de ambiente
│       │   └── db.ts            # Conexão Mongoose com cache global (compatível com serverless)
│       ├── data/
│       │   └── olympiads.ts     # Catálogo estático das 4 olimpíadas
│       ├── middleware/
│       │   └── auth.ts          # requireDatabase, requireAuth (JWT), requireRole
│       ├── models/
│       │   ├── User.ts          # Schema Mongoose de usuário
│       │   └── Question.ts      # Schema Mongoose de questão autoral
│       └── routes/
│           ├── health.ts        # GET /api/health
│           ├── olympiads.ts     # GET /api/olympiads e /:slug
│           ├── auth.ts          # Register, login, me e me/checklist
│           └── questions.ts     # CRUD de questões autorais
├── package.json                 # Scripts raiz (dev, build, typecheck)
├── vercel.json                  # Config de build/rewrites na Vercel
├── README.md                    # Este documento (contexto atual)
└── ROADMAP_IDEIAS.md            # Ideias futuras (ainda não implementadas)
```

---

## 4. Rotas do Frontend (`client/src/App.tsx`)

| Rota | Componente | Descrição |
| --- | --- | --- |
| `/` | `HomePage` | Página inicial com hero, cards dos Níveis 1, 2 e 3 e barra de recursos |
| `/nivel-1` | `OlympiadPage slug="mandacaru"` | Olimpíada Mandacaru de Matemática |
| `/nivel-2` | `OlympiadPage slug="canguru"` | Olimpíada Canguru de Matemática |
| `/nivel-3` | `Nivel3Page` | Hub para OBMEP e OBM |
| `/obmep` | `OlympiadPage slug="obmep"` | OBMEP (provas, banco oficial e Portal da OBMEP/IMPA) |
| `/obm` | `OlympiadPage slug="obm"` | OBM (provas e gabaritos oficiais) |
| `/questoes` | `QuestionsPage` | Banco de questões autorais (filtros atuais: olimpíada e dificuldade) |
| `/sobre` | `SobrePage` | Missão, curadoria e direitos autorais |
| `/contato` | `ContatoPage` | Formulário de contato (registro local apenas) |
| `/entrar` | `AuthPage` | Login e criação de conta |
| `*` | `Navigate` | Redireciona para `/` |

---

## 5. API REST (`server/src/app.ts`)

Base local via proxy do Vite: `/api`.

### Saúde e Catálogo
- `GET /api/health` — status da API e conexão com o MongoDB.
- `GET /api/olympiads` — lista o catálogo estático (`OLYMPIADS`).
- `GET /api/olympiads/:slug` — retorna os detalhes e links oficiais de uma olimpíada (`mandacaru`, `canguru`, `obmep`, `obm`).

### Autenticação e Progresso
- `POST /api/auth/register` — cria usuário com `role: "student"`, hash `bcryptjs` (custo 12) e retorna `{ token, user }`.
- `POST /api/auth/login` — valida credenciais e retorna `{ token, user }`.
- `GET /api/auth/me` *(JWT)* — retorna perfil autenticado.
- `PUT /api/auth/me/checklist` *(JWT)* — salva `completedChecklistKeys` deduplicadas (máx. 200 itens).

### Banco de Questões Autorais
- `GET /api/questions` — lista até 50 questões com `published: true`. Aceita query params: `olympiad`, `level`, `topic`, `difficulty`.
- `GET /api/questions/:id` — retorna uma questão publicada específica.
- `POST /api/questions` *(JWT + `admin`)* — cria questão autoral.
- `PATCH /api/questions/:id` *(JWT + `admin`)* — atualiza parcialmente.
- `DELETE /api/questions/:id` *(JWT + `admin`)* — remove questão.

---

## 6. Modelos de Dados (Mongoose)

### `User` (`server/src/models/User.ts`)
- `name`: string (2–100 chars, obrigatório)
- `email`: string (único, lowercase, obrigatório)
- `passwordHash`: string (`select: false`, obrigatório)
- `role`: `"student" | "admin"` (default `"student"`)
- `completedChecklistKeys`: `string[]` (default `[]`)
- `timestamps`: `createdAt`, `updatedAt`

### `Question` (`server/src/models/Question.ts`)
- `title`: string (máx. 140)
- `statement`: string
- `olympiad`: `"mandacaru" | "canguru" | "obmep" | "obm" | "geral"` (indexado)
- `level`: string (indexado)
- `topic`: string (indexado)
- `difficulty`: `"facil" | "medio" | "dificil"` (default `"medio"`, indexado)
- `type`: `"multipla_escolha" | "dissertativa"` (default `"multipla_escolha"`)
- `options`: `[{ label, text }]`
- `correctOption`: string (opcional)
- `authorSolution`: string (default `""`)
- `isOriginal`: boolean (default `true`)
- `sourceNote`: string (default `"Questão autoral da equipe PreparOlímpia."`)
- `published`: boolean (default `false`, indexado)
- `createdBy`: `ObjectId` ref `User`
- `timestamps`: `createdAt`, `updatedAt`

---

## 7. Como Rodar Localmente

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
   - `CLIENT_ORIGIN` — ex.: `http://localhost:5173` (pode ter múltiplas origens separadas por vírgula)
3. Rode frontend e backend juntos:
   ```bash
   npm run dev
   ```
   - Frontend: `http://localhost:5173`
   - API: `http://localhost:4000/api/health`
4. Verificação de tipos e build:
   ```bash
   npm run typecheck
   npm run build
   ```

> **Nota:** Sem `MONGODB_URI`, a API sobe normalmente e o catálogo público de olimpíadas continua funcionando (com fallback local no frontend); rotas de login e questões retornam `503`.

---

## 8. Deploy na Vercel (Projeto Único)

Configurado via [vercel.json](vercel.json) e [api/index.js](api/index.js):
- **Build command:** `npm run build`
- **Output directory:** `client/dist`
- **API Serverless:** `/api` e `/api/(.*)` redirecionados para `api/index.js` (que inclui `server/dist/**` e reutiliza cache de conexão Mongoose).
- **SPA fallback:** qualquer outra rota entrega `/index.html`.
- **Variáveis na Vercel:** `MONGODB_URI`, `JWT_SECRET`, `JWT_EXPIRES_IN` e (opcional) `CLIENT_ORIGIN`.

---

## 9. Estado Atual e Pontos em Aberto

- **Formulário de contato (`ContatoPage.tsx`):** apenas valida e exibe mensagem local; não envia e-mail nem grava no backend.
- **Banco de questões (`QuestionsPage.tsx`):** exibe enunciados e alternativas, mas ainda não tem interface de resolução interativa, filtro por `topic`/`level`, paginação ou painel `admin` para cadastro.
- **Visual e navegação:** o site atual ainda passará por redesign e expansão estrutural antes/durante a implementação das ideias de [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md).
- **Testes automatizados:** ainda não há suíte de testes unitários ou E2E configurada.
- **Persistência de token:** JWT salvo em `localStorage` sob a chave `preparolimpia_token`; checklist local em `preparolimpia_checklist_v1`.

---

## 10. Skills e Competências para Novos Chats

### Skills técnicas exigidas pelo repositório
- **React 19 + React Router 7 + TypeScript:** componentes funcionais, hooks, tipagem estrita (`tsc --noEmit`).
- **Vite 6:** proxy local `/api`, build estático para `client/dist`.
- **CSS responsivo puro:** manutenção de `client/src/styles.css` (ou migração planejada no futuro redesign).
- **Node.js + Express 5 + Zod 4:** validação de payloads, tratamento de erros assíncronos e middlewares.
- **MongoDB + Mongoose 9:** modelagem de schemas, índices e cache de conexão para serverless.
- **Segurança web básica:** `helmet`, `cors` com whitelist, `bcryptjs`, JWT e checagem de `role`.
- **Deploy Vercel:** funções serverless Node, `vercel.json` e variáveis de ambiente.

### Skills de agente úteis para evoluir o projeto (sob demanda)
Ative apenas quando a tarefa específica exigir:
- `create-a-backend` / `vercel-storage` — evolução da API, novos modelos de dados, persistência e tempo real (salas/ranking).
- `ai-sdk` / `build-agents` / `gemini-api-cli` — quando implementar o chatbot tutor de matemática.
- `deployments-cicd` / `env-vars` — ajustes de deploy e variáveis na Vercel.
- `verification` — validação ponta a ponta (UI → API → MongoDB → resposta).
- `a11y-debugging` / `chrome-devtools` — acessibilidade, navegação por teclado, contraste e performance.
- `get-context` / `ideate` / `image-to-code` — quando iniciar o redesign visual do site.

### Regras rápidas de continuidade para qualquer chat
1. **Não quebrar o fluxo atual:** antes de grandes mudanças, manter `npm run typecheck` e `npm run build` passando.
2. **Respeitar direitos autorais:** não adicionar PDFs de provas de terceiros nem copiar enunciados oficiais protegidos.
3. **Sem segredos no código:** nunca commitar `server/.env`, tokens ou chaves de API.
4. **Atualizar documentação:** sempre que adicionar novas rotas, modelos ou páginas, atualizar este `README.md`.
5. **Consultar o roadmap antes de propor arquitetura:** todas as 8 ideias planejadas estão registradas em [ROADMAP_IDEIAS.md](ROADMAP_IDEIAS.md).
6. **Commit automático sem coautoria:** ao concluir alterações e validar com `typecheck`/`build`, a IA deve fazer o commit automaticamente no Git **sem** adicionar o Antigravity como coautor/parceiro (não incluir trailers `Co-authored-by:` na mensagem do commit).
