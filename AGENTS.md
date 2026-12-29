# PreparOlímpia — Guia Local para Agentes de IA

## Objetivo do Site
Plataforma educacional gratuita com foco em **Matemática** (Mandacaru, Canguru, OBMEP, OBM, conteúdos específicos, ENEM, vestibulares e concursos) e seção dedicada para **Astronomia e Foguetes** (OBA e OBAFOG). Não incluir referências institucionais, nomes de projetos de extensão ou equipe nas páginas públicas.

## Comandos Principais
- `npm run dev:client` — servidor Vite de desenvolvimento
- `npm run typecheck` — checagem TypeScript de `server` e `client`
- `npm run build:client` — build de produção do cliente (`client/dist`)
- `npm run test:e2e` — executa testes Playwright (desktop `1440×900` e mobile `390×844`)

## Skills Locais do Repositório
- `.agents/skills/preparolimpia-design-system/SKILL.md` — regras de UI/UX, estética matemática editorial e checklist anti-"cara de IA"
- `.agents/skills/preparolimpia-playwright-qa/SKILL.md` — fluxo de validação visual e responsiva com Playwright

## Decisões de Produto Permanentes
- **Trilhas de Estudo:** Criar trilhas apenas para **olimpíadas** (OBMEP, Mandacaru, Canguru, OBM, Cactus, OMIF, OBA e OBAFOG). **Não** criar trilhas para ENEM, Vestibulares ou Concursos — essas três áreas devem ter apenas o banco de questões oficiais/autorais.
- **OBAFOG:** **Não** possui banco de questões nem simulados; funciona exclusivamente como álbum/guia prático passo a passo de como realizar a OBAFOG (segurança, construção, lançamento, pontuação e modelos 1 a 7).
- **E-mail e recuperação de senha:** Desativados por enquanto (não exigir `RESEND_API_KEY` nem fluxos de e-mail).
- **Chatbot Tutor (roadmap):** Usar modelo gratuito do OpenRouter via servidor, com foco em docência e questões olímpicas, atuando como professor particular com acesso apenas ao histórico e métricas **não pessoais** de estudo na plataforma e com camadas rígidas de cibersegurança (anti prompt injection, rate limit, sanitização e isolamento de contexto).
- **Git / GitHub:** Nenhum arquivo `README*.md` deve ser versionado ou enviado ao repositório (mantidos no `.gitignore`).

## Arquitetura de Rotas
- Fonte única de navegação: `client/src/config/navigation.ts`
- Layout mobile-first: `client/src/components/layout/` (`AppShell`, `TopBar`, `BottomNav`, `CategoryDrawer`, `Breadcrumb`)
- Hubs principais sempre exibem suas subcategorias diretamente na página: `/trilhas`, `/olimpiadas`, `/atividades`, `/atividades/matematica`, `/atividades/astronomia`
- Itens ainda não implementados usam `ComingSoonBadge` / `ComingSoonPage` de forma discreta
