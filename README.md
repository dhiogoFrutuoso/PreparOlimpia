# PreparOlímpia

Plataforma educacional gratuita para ajudar estudantes do Ensino Fundamental e Médio a se prepararem para olimpíadas de matemática (Mandacaru, Canguru, OBMEP e OBM) usando curadoria de links oficiais e preparada para login e banco de questões autorais.

## Stack

- **Frontend (`client/`):** React 19, TypeScript, Vite, React Router
- **Backend (`server/`):** Node.js, Express 5, TypeScript, Mongoose (MongoDB), Zod, JWT, bcryptjs

## Estrutura

- `client/` — interface web responsiva com todas as páginas (`Início`, `Nível 1`, `Nível 2`, `Nível 3`, `OBMEP`, `OBM`, `Questões`, `Sobre`, `Contato` e `Entrar`).
- `server/` — API REST com:
  - `GET /api/health` — status da API e conexão com MongoDB
  - `GET /api/olympiads` e `GET /api/olympiads/:slug` — catálogo e links oficiais
  - `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me`, `PUT /api/auth/me/checklist` — autenticação JWT e progresso do aluno
  - `GET /api/questions`, `GET /api/questions/:id`, `POST /api/questions`, `PATCH /api/questions/:id`, `DELETE /api/questions/:id` — banco de questões autorais (escrita restrita a `admin`)

## Como rodar

1. Instale as dependências:

   ```bash
   npm install
   npm --prefix server install
   npm --prefix client install
   ```

2. Configure as variáveis de ambiente do servidor copiando `server/.env.example` para `server/.env` e preenchendo:
   - `MONGODB_URI` (MongoDB local ou MongoDB Atlas)
   - `JWT_SECRET` (segredo forte aleatório)

3. Inicie frontend e backend juntos:

   ```bash
   npm run dev
   ```

   - Frontend: `http://localhost:5173`
   - API: `http://localhost:4000/api/health`

## Deploy na Vercel (1 projeto único)

O repositório está pronto para rodar frontend e backend juntos em um único projeto na Vercel usando [vercel.json](vercel.json) e o entrypoint serverless [api/index.js](api/index.js):

- **Static output:** `client/dist`
- **API Serverless:** `/api/*` → Express (`server/dist/app.js`) com cache de conexão Mongoose
- **Variáveis de ambiente na Vercel:** `MONGODB_URI`, `JWT_SECRET`, `JWT_EXPIRES_IN` (ex.: `7d`) e `CLIENT_ORIGIN` (opcional se mesmo domínio; use a URL final caso tenha domínio customizado)

## Direitos autorais e curadoria

O projeto não hospeda PDFs de provas de terceiros — todos os botões redirecionam para os portais oficiais das instituições organizadoras (Mandacaru, Canguru de Matemática Brasil, OBMEP/IMPA e OBM). Questões cadastradas no MongoDB devem ser autorais da equipe.
