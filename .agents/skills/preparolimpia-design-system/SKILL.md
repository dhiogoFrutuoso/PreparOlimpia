---
name: preparolimpia-design-system
description: Regras de UI/UX, direção visual matemática editorial e checklist anti-"cara de IA" específicas para o PreparOlímpia. Use sempre que criar, ajustar ou revisar páginas, componentes ou CSS em client/src.
---

# PreparOlímpia — Design System & UI/UX Anti-"Cara de IA"

## Identidade da Marca (Preservar)
- **Temática:** Matemática editorial — rigor, clareza e foco olímpico.
- **Paleta:** Azul marinho profundo (`#0b1f4d`–`#163a84`), dourado de destaque (`#f2b318` / `#ffc93c`), superfícies claras nítidas (`#f4f7fc`) para leitura longa e texto escuro de alto contraste (`#0e2458`).
- **Assinatura visual:** Logo PreparOlímpia, ondas leves de contraste no topo/rodapé e glifos matemáticos (`π`, `Σ`, `△`, `√x`, `∫`, `α`) discretos — nunca poluindo a leitura.

## Princípios Anti-"Cara de IA" (Obrigatórios)
1. **ZERO cards e ZERO "sopa de caixas":** **proibido** usar cards (`.glass-panel`, `.paper-band` em bloco solto, caixas com sombra/borda arredondada/elevação, grids de cards). Estruture todas as páginas com **layout editorial plano e direto**: listas corridas, tabelas simples, linhas divisórias finas (`1px`), colunas tipográficas e espaço em branco real.
2. **ZERO botões "bonitinhos"/decorativos:** **proibido** usar botões com gradiente, brilho, sombra elevada, pílulas arredondadas chamativas, hover com `translateY`/escala ou ícones decorativos em excesso. Use **links de texto claros (sublinhados ou com seta discreta `→`)** e **botões utilitários planos e sóbrios** (borda simples `1px` ou preenchimento chapado sem efeito, raio mínimo `2px–4px` ou `0`, apenas quando for ação real de formulário/estado).
3. **Sem eyebrow/pill automático em todo título:** proibido colocar pílulas douradas, badges decorativos ou eyebrows acima de `<h1>`/`<h2>`. Use apenas tipografia, escala e respiro para hierarquia.
4. **Selo "Em breve" discreto:** quando um item ainda não existe, use apenas texto simples e discreto (ex.: `(em breve)` em cor neutra), sem badge, sem borda tracejada e sem caixa.
5. **Ritmo editorial real:** páginas devem parecer um **caderno/livro técnico ou portal acadêmico limpo** (tipo documentação bem diagramada, jornal técnico ou índice de provas), nunca uma landing page SaaS gerada por IA.
6. **Copy humana e direta:** frases curtas, objetivas e úteis para o estudante. Sem adjetivos vazios de marketing ("revolucione", "potencialize sua jornada", "tudo em um só lugar"). Sem mencionar projeto de extensão, IFCE, orientador ou equipe.
7. **Tipografia forte e intencional:**
   - Títulos: `Bricolage Grotesque` / `Plus Jakarta Sans` com tracking apertado e peso real.
   - Corpo: `Plus Jakarta Sans` (`15px–16px`, `line-height: 1.6`, `max-width: 62ch`).
   - Números/índices: `tabular-nums` e estilo editorial limpo (ex.: `01`, `02`, `03` sem círculos ou caixas).

## Ergonomia Mobile-First
- Validar sempre em `360px`, `390px` e `1440px`.
- Alvo mínimo de toque `44×44px` em botões, links de menu e bottom nav.
- `BottomNav` fixa com 5 itens (`Início`, `Trilhas`, `Olimpíadas`, `Atividades`, `Menu`) respeitando `env(safe-area-inset-bottom)`.
- Todo hub principal mostra suas subcategorias logo no topo da página.
- Zero overflow horizontal (`scrollWidth <= innerWidth`).
- Respeitar `prefers-reduced-motion`.
