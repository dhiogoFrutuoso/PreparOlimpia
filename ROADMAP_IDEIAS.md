# PreparOlímpia — Roadmap de Ideias Futuras

> [!IMPORTANT]
> **Documento puramente conceitual (NÃO implementado).**
> Nenhuma das ideias abaixo foi aplicada ao código atual do site. O layout, a identidade visual e parte da arquitetura ainda serão reformulados antes da implementação.
>
> Para o contexto técnico do que **já existe hoje**, consulte [README.md](README.md).

---

## Visão Geral da Evolução

O objetivo é evoluir o **PreparOlímpia** de um portal simples de curadoria de links oficiais para uma **plataforma completa de estudo, prática, gamificação e comunidade** para olimpíadas de matemática e vestibulares (ENEM, OBMEP, Canguru, Mandacaru, Cactus, Olimpíadas do IFCE, OBM, entre outras).

---

## As 8 Ideias Planejadas

### 1. Chatbot Tutor de Matemática (com contexto das questões)
- **Ideia:** Chatbots com contexto geral das questões, raciocínio matemático e didática docente avançada para auxiliar os alunos nos estudos.
- **O que deve entregar:**
  - Explicação passo a passo de conceitos e resoluções (priorizando ensinar a pensar, e não só entregar a resposta pronta).
  - Modo de dicas progressivas (dica leve → orientação de estratégia → resolução comentada).
  - Contexto ciente da questão, do nível do aluno (Fundamental/Médio) e do tópico estudado.
  - Suporte a formatação matemática legível (ex.: LaTeX/KaTeX no futuro).
- **Cuidados futuros:** controle de custos/limites de uso da API de IA, moderação de conteúdo e prompt pedagógico sólido para evitar alucinações matemáticas.

---

### 2. Recomendação de Videoaulas e Cursos Online Gratuitos
- **Ideia:** Interface dedicada para recomendar videoaulas e cursos online gratuitos relacionados aos conteúdos que o site aborda.
- **O que deve entregar:**
  - Curadoria organizada por assunto, nível de dificuldade e prova/olimpíada.
  - Filtros rápidos (ex.: plataforma/canal, duração, formato: aula única ou curso completo).
  - Links externos diretos para plataformas gratuitas (ex.: Portal da OBMEP, YouTube, Khan Academy e projetos educacionais).
  - Opção do aluno marcar aulas/cursos como assistidos ou salvos.
- **Cuidados futuros:** manter curadoria atualizada para evitar links quebrados e sempre dar crédito aos autores/canais originais.

---

### 3. Botões com Links Diretos para Provas Antigas das Olimpíadas
- **Ideia:** Botões claros e diretos que levam às provas antigas das olimpíadas.
- **O que deve entregar:**
  - Acesso rápido organizado por olimpíada, ano/edição e nível (com gabaritos e resoluções oficiais quando disponíveis).
  - Cobertura ampliada além das atuais (ex.: Mandacaru, Canguru, OBMEP, OBM, **Cactus**, **Olimpíadas do IFCE**, ENEM e outras).
  - Identificação clara de que o link direciona ao portal oficial (mantendo conformidade com direitos autorais).
- **Cuidados futuros:** nunca hospedar PDFs protegidos de terceiros; usar apenas links oficiais e verificar periodicamente se as URLs continuam válidas.

---

### 4. Estudo Direcionado por Conteúdo Específico
- **Ideia:** Interface com conteúdos específicos para estudo direcionado, filtrando questões daquele tema e recomendando videoaulas e cursos gratuitos no mesmo lugar.
- **O que deve entregar:**
  - Página/hub por tópico (ex.: Combinatória, Geometria, Álgebra, Teoria dos Números, Lógica, Probabilidade, Estatística).
  - Integração de três pilares na mesma tela: **resumo/guia do conteúdo + questões filtradas do tema + videoaulas/cursos recomendados**.
  - Indicação de progresso do aluno por tópico e sugestão do próximo passo.
- **Relação com outras ideias:** conecta diretamente o Banco de Questões (ideia 7), as Videoaulas/Cursos (ideia 2) e o Chatbot Tutor (ideia 1).

---

### 5. Trilhas / Linhas de Estudo Anuais com Progressão e Selos
- **Ideia:** Linhas de estudo estruturadas para preparação ao longo de todo o ano — por exemplo, **Linha ENEM**, **OBMEP**, **Canguru**, **Mandacaru**, **Cactus**, **Olimpíadas do IFCE** etc.
- **O que deve entregar:**
  - Grade/cronograma anual dividido por etapas, semanas ou módulos.
  - Combinação de teoria, videoaulas, cursos, listas de questões e simulados periódicos.
  - **Ênfase visual na progressão do aluno:** barra de progresso, metas, streaks (sequência de dias estudados) e revisão de pontos fracos.
  - **Sistema de recompensas e selos (badges):** conquistas ao concluir módulos, manter constância, finalizar simulados ou dominar uma trajetória de ensino completa.
- **Objetivo principal:** aumentar engajamento e motivação contínua durante o ano inteiro.

---

### 6. Ranking Geral de Progressão
- **Ideia:** Ranking geral mostrando o nível de progressão dos alunos para incentivar dedicação e criar um senso saudável de competição.
- **O que deve entregar:**
  - Pontuação baseada em progresso real (questões resolvidas, trilhas avançadas, simulados feitos, constância).
  - Possibilidade de filtros (ex.: ranking geral, semanal/mensal, por olimpíada/trilha ou por série/nível).
  - Exibição de selos e nível do estudante junto ao nome/apelido.
- **Cuidados futuros:** regras claras anti-fraude (não pontuar apenas por clicar sem resolver), opção de privacidade/apelido para menores de idade e equilíbrio para não desmotivar quem acabou de começar (ex.: ligas ou ranking semanal).

---

### 7. Banco de Questões Próprio (Inspirado em Provas Oficiais)
- **Ideia:** Criar um banco de questões próprio, filtrável por conteúdo (**Combinatória**, **Geometria**, **Álgebra**, etc.), com exercícios inéditos inspirados/parodiando o estilo das provas oficiais para ampliar a variedade de treino.
- **O que deve entregar:**
  - Questões **autorais** inspiradas na estrutura, no raciocínio e na dificuldade de olimpíadas reais (sem copiar enunciados protegidos).
  - Filtros completos: conteúdo/tópico, subtópico, olimpíada de referência, nível, dificuldade e tipo (múltipla escolha ou dissertativa).
  - Resolução interativa na plataforma (marcar alternativa, feedback imediato, dica opcional e solução comentada).
  - Fluxo administrativo para a equipe cadastrar, revisar e publicar novas questões com qualidade.
- **Observação:** o backend atual já possui um rascunho inicial de modelo e rotas para questões (`Question`), mas ele será revisado e expandido conforme o novo design.

---

### 8. Salas de Estudo e Disputa entre Amigos
- **Ideia:** Criar salas dentro da própria plataforma onde alunos possam adicionar amigos e disputar entre si.
- **O que deve entregar:**
  - Criação de salas privadas (por código/link de convite) ou turmas/grupos de estudo.
  - Lista de amigos / sistema de convite e gerenciamento simples de membros.
  - Desafios e minissimulados compartilhados dentro da sala (ex.: quem resolve mais questões certas ou conclui uma meta semanal).
  - Placar interno exclusivo da sala (competição amigável entre colegas e escolas).
- **Cuidados futuros:** privacidade/segurança para estudantes (sem chat livre sem moderação inicialmente, ou com moderação adequada), limites de criação de salas e regras claras de pontuação.

---

## Requisitos Fundamentais de Site (Checklist para Não Esquecer)

Além das 8 ideias de produto, esta seção reúne tudo o que um site educacional público (especialmente com contas de estudantes, ranking, salas e IA) precisa ter antes de ir para produção em larga escala.

### A. Legal, Privacidade e LGPD
- [ ] **Termos de Uso:** regras de uso da plataforma, limitações de responsabilidade, regras de conduta e condições para uso gratuito.
- [ ] **Política de Privacidade (LGPD — Lei nº 13.709/2018):** quais dados são coletados, finalidade, base legal, tempo de retenção, compartilhamento com terceiros (ex.: MongoDB Atlas, Vercel, provedor de IA/e-mail) e direitos do titular.
- [ ] **Política de Cookies e Banner de Consentimento:** informar claramente cookies e `localStorage` usados, separando os **estritamente necessários** (sessão/preferências) de eventuais **opcionais** (analytics/métricas), com opção de aceitar, recusar ou revogar a qualquer momento.
- [ ] **Proteção de Menores (LGPD Art. 14 / ECA):** como o público é do Ensino Fundamental e Médio, minimizar coleta de dados pessoais, usar apelidos/iniciais no ranking e salas, evitar exposição pública de e-mail/nome completo e prever consentimento dos pais/responsáveis quando aplicável.
- [ ] **Direitos do Titular:** fluxo para o aluno **editar dados**, **exportar progresso** e **excluir conta e dados** permanentemente.
- [ ] **Direitos Autorais e Créditos (Lei nº 9.610/98):** manter a regra de não hospedar PDFs de terceiros, creditar portais oficiais (Mandacaru, Canguru, OBMEP/IMPA, OBM, Cactus, IFCE, ENEM) e deixar um aviso de autoria para as questões próprias e canal de remoção (*takedown*) em caso de contestação.
- [ ] **Canal de Contato / DPO:** e-mail ou formulário real para dúvidas de privacidade, solicitações LGPD e suporte.

### B. Cibersegurança e Proteção de Contas
- [ ] **Proteção Anti-Bot (CAPTCHA):** integrar **Cloudflare Turnstile**, **reCAPTCHA** ou **hCaptcha** em cadastro, login (após falhas), recuperação de senha, formulário de contato e criação de salas para evitar spam e bots.
- [ ] **Rate Limiting e Anti-Força Bruta:** limitar requisições por IP/usuário em rotas sensíveis (`/auth/*`, contato, chatbot de IA, envio de respostas e criação de salas) para evitar abuso e DDoS.
- [ ] **Sessão e Autenticação Seguras:**
  - Avaliar migrar o token JWT de `localStorage` para **cookie `HttpOnly`, `Secure` e `SameSite=Lax/Strict`** (reduz risco de roubo via XSS).
  - Implementar **expiração curta + refresh token** (ou rotação/revogação de sessão ao sair ou trocar senha).
  - **Verificação de e-mail** no cadastro e fluxo seguro de **recuperação de senha** (token único com validade curta).
  - **MFA (2FA)** recomendado para contas `admin` que gerenciam o banco de questões.
  - Política de senhas fortes e bloqueio temporário após tentativas falhas consecutivas.
- [ ] **Cabeçalhos de Segurança HTTP:** configurar corretamente no `helmet`/Vercel: `Content-Security-Policy (CSP)`, `Strict-Transport-Security (HSTS)`, `X-Content-Type-Options: nosniff`, `Referrer-Policy` e `Permissions-Policy`.
- [ ] **Proteção contra OWASP Top 10:**
  - **NoSQL Injection:** validar e tipar toda entrada com `zod` (nunca passar `req.body`/`req.query` cru para o Mongoose).
  - **XSS:** sanitizar conteúdo dinâmico e renderização de Markdown/LaTeX/respostas da IA (evitar `dangerouslySetInnerHTML` sem sanitização).
  - **CSRF:** proteção adequada caso passe a usar cookies de sessão.
  - **Controle de acesso (IDOR/RBAC):** sempre conferir no backend se o usuário tem permissão para acessar/editar aquela sala, perfil ou questão.
  - **CORS restrito:** manter whitelist exata de origens em produção (nunca `*` com credenciais).
- [ ] **Segurança Específica para IA (Chatbot Tutor):**
  - Chave de API sempre no backend (nunca no frontend).
  - Proteção contra *prompt injection* e desvio de assunto.
  - Cota diária/mensal de mensagens por aluno para evitar estouro de custos.
  - Não enviar dados pessoais sensíveis do aluno para o provedor de IA.
- [ ] **Segurança de Segredos e Dependências:**
  - Nunca commitar `.env`, chaves ou tokens (usar Vercel Environment Variables + `.gitignore`).
  - Rodar auditoria periódica (`npm audit` / Dependabot) e manter pacotes atualizados.
  - Rotacionar `JWT_SECRET` e credenciais do banco caso haja suspeita de vazamento.

### C. Cookies, Privacidade Técnica e Analytics
- [ ] **Inventário de Armazenamento:** documentar cada cookie e chave de `localStorage` (finalidade, duração e se é essencial).
- [ ] **Analytics respeitoso à privacidade:** se adicionar métricas de uso, preferir solução leve/compatível com LGPD e ativar somente conforme consentimento.
- [ ] **Zero rastreadores desnecessários:** não carregar scripts de anúncios ou terceiros sem necessidade clara em um projeto educacional gratuito.

### D. Confiabilidade, Monitoramento e Operação
- [ ] **Backups Automáticos e Teste de Restauração:** backup periódico do MongoDB Atlas (usuários, progresso, banco de questões, trilhas e salas) e procedimento documentado de restore.
- [ ] **Monitoramento de Erros e Uptime:** ferramenta de observabilidade (ex.: logs estruturados, Sentry ou similar) e alerta caso a API ou o site fiquem fora do ar.
- [ ] **Monitoramento de Custos:** alertas de uso em Vercel, MongoDB Atlas e API de IA para evitar surpresas.
- [ ] **Ambientes Separados:** manter configurações isoladas de `development`, `preview/staging` e `production` (nunca testar alterações destrutivas no banco de produção).
- [ ] **Qualidade e CI/CD:** rodar `typecheck`, `build` e testes automatizados (unitários/E2E) antes de publicar em produção.
- [ ] **Controle de Integridade do Banco:** validação de schemas, índices corretos e proteção contra exclusão acidental (soft delete para questões/salas quando útil).

### E. Governança, Moderação e Anti-Abuso
- [ ] **Código de Conduta e Regras de Comunidade:** especialmente para ranking e salas com amigos.
- [ ] **Moderação de Nomes e Conteúdo:** filtro contra apelidos/nomes de sala ofensivos e botão de **denunciar** usuário/sala/erro em questão.
- [ ] **Anti-Cheat no Ranking:** validação de pontuação exclusivamente no backend, tempo mínimo razoável por questão, limite de tentativas e revisão de pontuações anômalas.
- [ ] **Formulário de Contato Real:** envio via serviço de e-mail transacional ou gravação no banco, com anti-spam (Turnstile/reCAPTCHA + rate limit).
- [ ] **Checagem de Links Externos:** rotina periódica para identificar e atualizar links quebrados de provas, videoaulas e cursos.

### F. Acessibilidade, UX e Padrões Web
- [ ] **Acessibilidade (WCAG AA):** contraste adequado, navegação completa por teclado, foco visível, labels em formulários, textos alternativos em imagens/figuras geométricas e suporte a leitores de tela.
- [ ] **Responsividade e Performance:** design mobile-first, lazy loading de imagens/rotas, otimização de bundle e Core Web Vitals saudáveis.
- [ ] **Páginas de Sistema e Estados:** páginas 404/500 claras, estados de carregamento, erro amigável (sem expor stack trace ao usuário) e modo offline/manutenção básico.
- [ ] **SEO Técnico Básico:** `title` e `meta description` por página, Open Graph (compartilhamento bonito no WhatsApp/Instagram), `sitemap.xml`, `robots.txt` e favicon/ícones PWA.
- [ ] **Internacionalização de Datas e Formatos:** fuso horário consistente (ex.: `America/Sao_Paulo` ou UTC no banco) para streaks diários e ranking semanal.

---

## Sugestão de Fases para Implementação Futura

> Ordem sugerida para discutir e ajustar quando começarmos o redesign:

1. **Fase 0 — Redesign Visual e Arquitetura:** definir nova identidade visual, layout mobile-first, estrutura de navegação e base de segurança (cookies/sessão, cabeçalhos, rate limit, anti-bot e páginas legais mínimas).
2. **Fase 1 — Base de Conteúdo (Ideias 3, 2 e 7):** ampliar links oficiais de provas antigas, estruturar recomendações de videoaulas/cursos gratuitos e evoluir o banco de questões próprias com filtros completos e resolução interativa.
3. **Fase 2 — Aprendizado Guiado (Ideias 4 e 5):** criar hubs de estudo direcionado por conteúdo e lançar as primeiras linhas de estudo anuais com progressão e selos.
4. **Fase 3 — Tutoria Inteligente e Gamificação (Ideias 1 e 6):** integrar o chatbot tutor de matemática (com contexto das questões, cotas e proteção contra *prompt injection*) e o ranking geral com regras anti-cheat e privacidade.
5. **Fase 4 — Comunidade e Social (Ideia 8):** adicionar amigos, salas privadas, desafios/placares entre grupos e moderação/denúncias.
6. **Fase Contínua — Operação e Conformidade:** backups testados, monitoramento de erros/custos, auditoria de dependências (`npm audit`), revisão de links externos e acessibilidade.

---

## Decisões Pendentes para Próximos Chats

Antes de codificar qualquer item acima, vale definir:
- Qual será a nova identidade visual / layout principal (paleta, tipografia, navegação)?
- Quais provas entram primeiro nas trilhas anuais (ex.: começar com OBMEP + ENEM ou OBMEP + Canguru + Mandacaru)?
- Qual provedor/modelo de IA será usado no Chatbot Tutor e qual será o limite gratuito por aluno?
- O banco de questões terá suporte a fórmulas em LaTeX e imagens/figuras geométricas (upload/SVG)?
- Como será a política de privacidade e perfil de estudantes (principalmente menores de idade) no ranking e nas salas?
- Qual provedor anti-bot usar (**Cloudflare Turnstile** vs **reCAPTCHA** vs **hCaptcha**) e qual serviço de e-mail transacional para contato, verificação de e-mail e recuperação de senha?
- O armazenamento de sessão será migrado de `localStorage` para cookies `HttpOnly` + `Secure` + `SameSite`?
- Quais ferramentas serão usadas para monitoramento de erros/uptime e analytics compatível com LGPD?
