---
name: preparolimpia-design-system
description: Regras de UI/UX, direção visual matemática editorial e checklist anti-"cara de IA" específicas para o PreparOlímpia. Use sempre que criar, ajustar ou revisar páginas, componentes ou CSS em client/src.
---

# PreparOlímpia — Design System & UI/UX Anti-"Cara de IA"

## Identidade da Marca (Preservar)
- **Temática:** Matemática editorial — rigor, clareza e foco olímpico.
- **Paleta:** Azul marinho profundo (`#0b1f4d`–`#163a84`), dourado de destaque (`#f2b318` / `#ffc93c`), superfícies claras nítidas (`#f4f7fc`) para leitura longa e texto escuro de alto contraste (`#0e2458`).
- **Assinatura visual:** Logo PreparOlímpia, ondas leves de contraste no topo/rodapé e glifos matemáticos (`π`, `Σ`, `△`, `√x`, `∫`, `α`) discretos — nunca poluindo a leitura.

## Princípios Visuais e Layout (Atualizados)
1. **Shell LXP com páginas internas centralizadas:** navbar superior fixa + sidebar esquerda fixa de categorias no desktop (gaveta + bottom nav no mobile). Todas as páginas internas têm container centralizado com padding confortável (`max-width: 1180px`, `margin: 0 auto`); a Landing Page ocupa largura total dentro do workspace.
2. **Cards apenas onde agregam vitrine visual:** usar **cards vitrine com arte no topo, título dourado, descrição interna e CTA** na **Landing Page** e no **catálogo de Trilhas** (`/trilhas` e `/trilhas/todas`). Nas demais páginas de estudo (Atividades, Matemática, Olimpíadas, Cursos, Metas), manter **layout editorial plano e limpo** com divisórias `1px`, sem sopa de caixas glass.
3. **Nitidez máxima de texto:** nunca usar texto lavado/apagado sobre fundo escuro. Títulos em `#ffffff` / `#f8d57e`, corpo em `#e6eefc` e metadados no mínimo `#b8c9e8`.
4. **Selo "Em breve" discreto:** texto simples `(em breve)` em cor neutra, sem badge chamativo.
5. **Copy humana e transparente:** destacar que o PreparOlímpia é uma iniciativa gratuita e sem fins lucrativos. Proibido mencionar projeto de extensão, IFCE, orientador ou equipe.

## Ergonomia Mobile-First
- Validar sempre em `360px`, `390px` e `1440px`.
- Alvo mínimo de toque `44×44px` em botões, links de menu e bottom nav.
- `BottomNav` fixa com 5 itens (`Início`, `Trilhas`, `Olimpíadas`, `Atividades`, `Menu`) respeitando `env(safe-area-inset-bottom)`.
- Todo hub principal mostra suas subcategorias logo no topo da página.
- Zero overflow horizontal (`scrollWidth <= innerWidth`).
- Respeitar `prefers-reduced-motion`.
