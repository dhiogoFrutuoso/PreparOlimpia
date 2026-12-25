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
1. **Sem "sopa de caixas glass":** não embrulhe toda seção em `.glass-panel` idêntico. Alterne **seções abertas sobre o fundo**, **faixas limpas de contraste** (`surface-band`), **linhas divisórias finas** (`1px`) e **superfícies sólidas** apenas onde agrupamento realmente importa.
2. **Sem eyebrow/pill automático em todo título:** evite colocar pílulas douradas acima de todo `<h1>`. Use tipografia, escala e respiro para criar hierarquia.
3. **Selo "Em breve" discreto:** quando um item ainda não existe, prefira um indicador tipográfico sutil (ponto âmbar + texto discreto ou tag pequena em cinza-azulado), sem borda tracejada gritante ou badges chamativos repetidos em toda a tela.
4. **Ritmo editorial:** varie a composição entre seções (ex.: hero assimétrico, lista numerada em linhas finas, grade limpa de olimpíadas, catálogo de categorias). Evite repetir a mesma grade de 3 cards iguais em sequência.
5. **Copy humana e direta:** frases curtas, objetivas e úteis para o estudante. Sem adjetivos vazios de marketing ("revolucione", "potencialize sua jornada", "tudo em um só lugar"). Sem mencionar projeto de extensão, IFCE, orientador ou equipe.
6. **Tipografia forte e intencional:**
   - Títulos: `Fraunces` ou `Plus Jakarta Sans` / `Montserrat` com tracking apertado e peso real.
   - Corpo: `Plus Jakarta Sans` (`15px–16px`, `line-height: 1.6`, `max-width: 62ch`).
   - Números/índices: `tabular-nums` e estilo editorial limpo (ex.: `01`, `02`, `03` sem círculos brilhantes gigantes).

## Ergonomia Mobile-First
- Validar sempre em `360px`, `390px` e `1440px`.
- Alvo mínimo de toque `44×44px` em botões, links de menu e bottom nav.
- `BottomNav` fixa com 5 itens (`Início`, `Trilhas`, `Olimpíadas`, `Atividades`, `Menu`) respeitando `env(safe-area-inset-bottom)`.
- Todo hub principal mostra suas subcategorias logo no topo da página.
- Zero overflow horizontal (`scrollWidth <= innerWidth`).
- Respeitar `prefers-reduced-motion`.
