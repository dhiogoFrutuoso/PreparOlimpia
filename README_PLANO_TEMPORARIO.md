# PreparOlímpia — Plano Temporário de Execução

> [!CAUTION]
> **ARQUIVO TEMPORÁRIO — APAGAR AO FINALIZAR!**
> Este documento serve apenas para guiar a sequência de tarefas entre sessões/chats.
> **Assim que a Etapa 4 estiver concluída e validada, delete este arquivo (`README_PLANO_TEMPORARIO.md`) e faça o commit da remoção.**

---

## Ordem Obrigatória das Etapas

1. **Etapa 1 — Atualizar o `README.md` principal** *(próxima tarefa)*
2. **Etapa 2 — Implementar camada de Cibersegurança (e base LGPD/Privacidade)**
3. **Etapa 3 — Popular as páginas da OBA e da OBAFOG (provas antigas + conteúdos por edital)**
4. **Etapa 4 — Resolução interativa de questões**

---

## Etapa 1 — Atualizar o `README.md` principal
- [x] Sincronizar a estrutura de pastas real (`client/src/components/layout/`, `client/src/pages/*`, `server/src/models/*`, `server/src/routes/*`, `server/src/data/seeds/*`, `server/src/scripts/*`, `e2e/`).
- [x] Documentar todas as rotas atuais do frontend (`client/src/App.tsx`) e quais ainda usam `ComingSoonPage`.
- [x] Documentar todas as rotas atuais da API, incluindo `/api/exam-questions` (filtros facetados multi-seleção, `/summary`, `/facets`, CRUD `admin`) e rotas de provas antigas em `/api/olympiads`.
- [x] Documentar os modelos Mongoose atuais: `User`, `Question`, `PastExam` e `ExamQuestionTag`.
- [x] Documentar os scripts reais do `package.json` (`dev`, `dev:client`, `dev:server`, `build`, `typecheck`, `seed`, `test:e2e`, `test:e2e:ui`) e a suíte Playwright.
- [x] Atualizar a seção de estado atual e pendências (incluindo o link para este plano temporário enquanto existir, ou removê-lo no final).

---

## Etapa 2 — Cibersegurança (e base de LGPD)
- [ ] **Rate limiting** e proteção contra força bruta em rotas sensíveis (`/api/auth/*`, futuras rotas de contato e envio de respostas).
- [ ] **Cabeçalhos de segurança HTTP** completos via `helmet` / `vercel.json` (CSP compatível com o frontend, HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`).
- [ ] **Sessão e autenticação mais seguras:** avaliar/migrar JWT de `localStorage` para cookie `HttpOnly`, `Secure` e `SameSite`, além de política de senha forte, revogação/logout seguro e proteção CSRF quando usar cookies.
- [ ] **Proteção anti-bot (CAPTCHA)** (ex.: Cloudflare Turnstile) em cadastro, login após falhas e formulário de contato.
- [ ] **Validação e endurecimento OWASP Top 10:** revisar entradas com `zod`, checar IDOR/RBAC em rotas autenticadas, sanitização contra XSS e CORS estrito por whitelist.
- [ ] **Auditoria de dependências e segredos:** rodar `npm audit` em raiz/`client`/`server`, corrigir vulnerabilidades críticas/altas e garantir que `.env` e segredos não sejam expostos.
- [ ] **Base de LGPD / Legal:** substituir `ComingSoonPage` de `/privacidade` e `/termos` com páginas reais adequadas a público estudantil (incluindo menores de idade), e ligar o formulário de `ContatoPage.tsx` ao backend com proteção anti-spam.

---

## Etapa 3 — Popular as páginas da OBA e da OBAFOG

### Diretriz geral
- Seguir **o mesmo padrão estrutural e visual das páginas de Matemática** (`OlympiadPage`, `PastExamsPage`, `ConteudosListPage`, `ConteudoTopicPage` e filtros facetados multi-seleção).
- **Não** hospedar PDFs de terceiros: usar apenas links oficiais de provas, gabaritos e portais oficiais.
- Manter compatibilidade com as rotas existentes em `client/src/App.tsx` e `client/src/config/navigation.ts`:
  - `/olimpiadas/oba` e `/olimpiadas/oba/provas`
  - `/olimpiadas/obafog` e `/olimpiadas/obafog/provas`
  - `/atividades/astronomia`, `/atividades/astronomia/oba` e `/atividades/astronomia/obafog`
- Remover `comingSoon: true` dos itens correspondentes quando forem publicados.

### OBA — Provas antigas e aba de Física (Astronomia e Astronáutica)
- [ ] Popular o catálogo `PastExam` com **todas as provas antigas oficiais da OBA** disponíveis (anos, fases, níveis 1 a 4, gabaritos e portal oficial).
- [ ] Criar/expandir a aba de **Física / Astronomia e Astronáutica** com questões mapeadas por conteúdo de acordo com o edital da OBA.
- [ ] Como há muitos conteúdos, dividir o modelo e a interface em **6 categorias principais** (3 de Astronomia + 3 de Astronáutica), e dentro de cada uma permitir **filtrar por conteúdo específico** (subtópicos), no mesmo modelo facetado de Matemática:

#### Categorias de Astronomia (3)
1. **Astronomia — Base (Níveis 1 e 2)**
   - Forma e atmosfera da Terra
   - Rotação, polos, equador, pontos cardeais, dia e noite
   - Translação, ano e estações do ano
   - Fases da Lua, meses relacionados e eclipses
   - Objetos do Sistema Solar (planetas, satélites, asteroides, cometas), estrelas, galáxias e reconhecimento de constelações
2. **Astronomia — Aprofundamento (Nível 3)**
   - Coordenadas geográficas, solstícios, equinócios, zonas térmicas, marés e horário de verão
   - Origem e desenvolvimento da Astronomia e do Universo
   - Elementos químicos e fenômenos físicos/químicos
   - Leis de Kepler
   - Gravitação (força gravitacional e peso)
   - Brilho, fluxo, magnitude e luminosidade
   - Unidades de distância (unidade astronômica, ano-luz, mês-luz, dia-luz, segundo-luz)
3. **Astronomia — Ensino Médio (Nível 4)**
   - Tudo do Nível 3 +
   - Lei de Hubble
   - Ondas e espectro eletromagnético (comprimento de onda, frequência, velocidade de propagação, efeito Doppler)
   - Calor, magnetismo, campo magnético da Terra e manchas solares
   - Evolução estelar e estágios finais (anãs brancas, pulsares, buracos negros)
   - Origem do Sistema Solar e do Universo

#### Categorias de Astronáutica (3)
4. **Astronáutica — Base (Níveis 1 e 2)**
   - O que são e para que servem foguetes, sondas e satélites
5. **Astronáutica — Aprofundamento (Nível 3)**
   - Conquista do espaço e exploração de Marte
   - Papel do programa espacial brasileiro
   - Efeito estufa e camada de ozônio
   - Corpo humano no espaço
   - Foguetes históricos e atuais (Saturno, Ariane, Soyuz, Próton e lançadores privados como SpaceX)
6. **Astronáutica — Ensino Médio (Nível 4)**
   - Corrida Espacial e Guerra Fria
   - Comunicação de astronautas
   - Velocidades de veículos espaciais, velocidade circular e velocidade de escape
   - Tipos de órbita (circular, elíptica, polar, geoestacionária), campo gravitacional terrestre e controle orbital
   - Reentrada atmosférica
   - Proporção de combustível/propelente na massa do foguete
   - Satélites meteorológicos, sensoriamento remoto, ISS e telescópios espaciais (como Hubble e James Webb)

### OBAFOG
- [ ] Popular guia completo da **OBAFOG** (`/olimpiadas/obafog`), níveis/categorias, regulamento, dicas e links oficiais de provas/materiais anteriores (`/olimpiadas/obafog/provas`).
- [ ] Popular a seção de atividades da **OBAFOG** (`/atividades/astronomia/obafog`) com roteiros/desafios e checklist de preparação.

### Validação da Etapa 3
- [ ] Atualizar `ExamQuestionTag` (e/ou criar campo de área/categoria e subtópico estruturado) e rotas `/api/exam-questions` sem quebrar os filtros de Matemática.
- [ ] Rodar `npm run seed`, `npm run typecheck`, `npm run build` e testes E2E (`npm run test:e2e`).

---

## Etapa 4 — Resolução interativa de questões
- [ ] Evoluir `QuestionsPage.tsx` (e a experiência nos hubs de conteúdo) para permitir:
  - Selecionar alternativa (múltipla escolha) e confirmar resposta.
  - Feedback imediato (acerto/erro) sem recarregar a página.
  - Exibição opcional de **dica** e **solução comentada passo a passo**.
  - Filtros completos (`olympiad`, `topic`, `level`, `difficulty`) e paginação.
- [ ] Salvar histórico/progresso das questões resolvidas para usuários autenticados (com fallback em `localStorage` para visitantes, se fizer sentido).
- [ ] Avaliar suporte a renderização matemática (ex.: KaTeX) para fórmulas de Matemática e Física/Astronomia.
- [ ] Ao concluir e validar a Etapa 4 com `typecheck`, `build` e `test:e2e`, **apagar este arquivo (`README_PLANO_TEMPORARIO.md`)**.
