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

## Arquitetura de Rotas
- Fonte única de navegação: `client/src/config/navigation.ts`
- Layout mobile-first: `client/src/components/layout/` (`AppShell`, `TopBar`, `BottomNav`, `CategoryDrawer`, `Breadcrumb`)
- Hubs principais sempre exibem suas subcategorias diretamente na página: `/trilhas`, `/olimpiadas`, `/atividades`, `/atividades/matematica`, `/atividades/astronomia`
- Itens ainda não implementados usam `ComingSoonBadge` / `ComingSoonPage` de forma discreta
