---
name: preparolimpia-playwright-qa
description: Workflow local de QA visual, responsividade, acessibilidade básica e regressão de navegação do PreparOlímpia usando Playwright. Use após qualquer edição visual ou estrutural em client/src.
---

# PreparOlímpia — Playwright QA Workflow

## Pré-requisito
Gerar o build atualizado antes de rodar os testes contra o `vite preview`:
`npm run build:client`

## Executar Suíte Completa
`npm run test:e2e`

Executa os specs em `e2e/` em dois viewports:
- **desktop:** `1440×900` (Chromium)
- **mobile:** `390×844` (Pixel 7)

## Checklist de Inspeção Visual (Antes / Depois)
1. **Sem overflow horizontal** em nenhuma rota crítica.
2. **Hierarquia do primeiro viewport:** título, objetivo e ação principal legíveis sem rolar (desktop e mobile).
3. **Header e logo:** contraste nítido da logo `PreparOlímpia` sobre a área clara superior, sem colidir com botões ou conteúdo.
4. **Menu agrupado:** dropdown desktop (`Categorias`) e gaveta mobile (`≡`) abrem, fecham e navegam corretamente.
5. **Bottom nav mobile:** fixa na base, sem cobrir conteúdo final do rodapé.
6. **Console limpo:** nenhum erro de runtime ou asset quebrado (exceto `/api/*` se o backend não estiver ativo).

## Captura de Screenshots para Revisão
Salve capturas temporárias fora de `client/src` (por exemplo em `%TEMP%` ou na pasta de artefatos da conversa) e **remova temporários** que não devam ficar commitados no repositório.
