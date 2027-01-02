# Guia Fixo — Esteira de Produção do Banco de Questões Autorais (PreparOlímpia)

Este documento é a referência permanente e vinculante para toda criação, validação, auditoria e retomada em lotes do banco de questões 100% autorais do **PreparOlímpia**. Qualquer sessão futura ou operador deve seguir integralmente as especificações abaixo sem alterar o padrão real em produção.

---

## 1. Escopo, Cobertura e Meta de Volume

O banco autoral espelha a cobertura das **7 olimpíadas com banco de questões** do site (1:1 em relação ao acervo oficial mapeado em `examquestiontags`), preservando a separação jurídica e técnica entre acervo oficial (somente metadados + links) e acervo autoral (questões inéditas completas em `questions`):

| Olimpíada (`olympiad`) | Área | Oficiais mapeadas (`examquestiontags`) | Autorais iniciais | Meta novas autorais | Meta total olímpica | Níveis oficiais (`level`) | Formatos (`type`) |
|---|---|---:|---:|---:|---:|---|---|
| `obmep` | Matemática | 1.672 | 2 | 1.670 | 1.672 | `Mirim 1`, `Mirim 2`, `Nível 1`, `Nível 2`, `Nível 3` | 1ª Fase: `multipla_escolha` (~1.066) · 2ª Fase: `dissertativa` (~606) |
| `canguru` | Matemática | 839 | 2 | 837 | 839 | `Nível P (Pre-Ecolier)`, `Nível E (Ecolier)`, `Nível B (Benjamin)`, `Nível C (Cadet)`, `Nível J (Junior)`, `Nível S (Student)` | `multipla_escolha` (100%) |
| `mandacaru` | Matemática | 782 | 2 | 780 | 782 | `Cajuína`, `Luiz Gonzaga`, `Zumbi dos Palmares`, `Lampião` | `multipla_escolha` (100%) |
| `obm` | Matemática | 396 | 2 | 394 | 396 | `Nível 1`, `Nível 2`, `Nível 3`, `Universitário` (históricos `Geral` distribuídos em `Nível 1–3`) | 1ª Fase: `multipla_escolha` (~64) · 2ª/3ª/Fase Única: `dissertativa` (~332) |
| `oba` | Astronomia + Astronáutica (inclui Foguetes) | 262 | 0 | 262 | 262 | `Nível 1`, `Nível 2`, `Nível 3`, `Nível 4` | `multipla_escolha` (100%) · 70% Astronomia / 30% Astronáutica |
| `omif` | Matemática | 235 | 0 | 235 | 235 | `Ensino Médio Técnico` | 1ª Fase/Simulado: `multipla_escolha` (~205) · 2ª Fase: `dissertativa` (~30) |
| `cactus` | Matemática | 73 | 0 | 73 | 73 | `Nível A`, `Nível 1`, `Nível 2` (simulados `Nível 1 e 2` distribuídos entre `Nível 1` e `Nível 2`) | `multipla_escolha` (100%) |
| **Total Olímpico** | — | **4.259** | **8** | **4.251** | **4.259** | — | ~3.291 `multipla_escolha` · ~968 `dissertativa` |

### Regras Permanentes de Produto
- **OBAFOG (`obafog`):** **não** possui banco de questões nem simulados (bloqueada no enum `Question` e nos testes unitários). Questões sobre **foguetes, propulsão, propelente, velocidades espaciais e satélites** pertencem exclusivamente a `olympiad: "oba"` com `topic` em `astronautica-base`, `astronautica-aprofundamento` ou `astronautica-ensino-medio`.
- **ENEM, Vestibulares, Concursos e Geral (`enem`, `vestibulares`, `concursos`, `geral`):** já possuem 16 questões autorais no banco; não possuem trilhas nem `examquestiontags`. Permanecem intactas e preservadas.
- **Zero referências institucionais:** jamais citar nomes de instituições, projetos de extensão ou equipe nos enunciados, dicas, soluções ou figuras.

---

## 2. Schema Real do MongoDB (Contrato Público Inalterável)

Coleção de produção: **`questions`** (definida em `server/src/models/Question.ts` e validada por `server/src/lib/questionSchemas.ts`).
**Nenhum campo extra** deve ser gravado dentro de `questions` (todas as rotas públicas usam `.lean()`). Rastreabilidade e auditoria ficam na coleção separada **`author_question_audits`** referenciando `questionId`.

### Campos exatos de `questions`
| Campo | Tipo | Obrigatório | Regra / Limite |
|---|---|---|---|
| `title` | `string` | Sim | 3–140 chars, sanitizado com `sanitizeMathContent` |
| `statement` | `string` | Sim | 10–10.000 chars, KaTeX (`$...$` / `$$...$$`), sem tags HTML |
| `olympiad` | `string` | Sim | Enum: `mandacaru`, `canguru`, `obmep`, `obm`, `cactus`, `omif`, `oba`, `enem`, `vestibulares`, `concursos`, `geral` |
| `level` | `string` | Sim | 1–60 chars (níveis oficiais da tabela acima) |
| `topic` | `string` | Sim | Matemática: `algebra`, `geometria`, `combinatoria`, `teoria-dos-numeros`, `logica`, `probabilidade-estatistica` · OBA: `astronomia-base`, `astronomia-aprofundamento`, `astronomia-ensino-medio`, `astronautica-base`, `astronautica-aprofundamento`, `astronautica-ensino-medio` |
| `subtopic` | `string` | Não (`""`) | Normalizado em minúsculas (≤80 chars). Na **OBA**, usar exatamente os 30 slugs oficiais de `OBA_TOPICOS` em `client/src/config/navigation.ts` |
| `competency` | `string` | Não (`""`) | Maiúsculas (≤20 chars); usado apenas no ENEM (`C1`–`C7`); `""` nas olimpíadas |
| `difficulty` | `string` | Sim | Enum: `facil`, `medio`, `dificil` |
| `type` | `string` | Sim | Enum: `multipla_escolha`, `dissertativa` |
| `options` | `Array<{label, text}>` | Sim | 5 alternativas `A`–`E` (min 2, max 10; `text` ≤1.000 chars) em `multipla_escolha`; `[]` em `dissertativa` |
| `correctOption` | `string` | Condicional | `"A"`–`"E"` (obrigatório existir em `options`) em `multipla_escolha`; `""` em `dissertativa` |
| `hint` | `string` | Recomendado (100%) | 1–2 frases estratégicas (≤2.000 chars) sem entregar o resultado final |
| `authorSolution` | `string` | Obrigatório no banco (100%) | Solução comentada passo a passo (≤15.000 chars) encerrando com a alternativa correta ou conclusão dos subitens |
| `figure` | `{url, alt, caption} \| null` | Não (`null`) | `url` deve ser `/figures/...(svg\|png\|jpg\|jpeg\|webp)` ou `https://...` (sem espaços nem `..`); `alt` 3–240 chars obrigatório se houver figura; `caption` ≤240 chars |
| `isOriginal` | `boolean` | Sim | Sempre `true` |
| `sourceNote` | `string` | Sim | Padrão olímpico: `"Questão autoral PreparOlímpia."` (jamais sugerir vínculo ou endosso oficial) |
| `published` | `boolean` | Sim | Controlado na etapa de promoção/publicação |
| `deletedAt` | `Date \| null` | Sim | Sempre `null` na criação |
| `createdBy` | `ObjectId` | Sim | `_id` do usuário `admin` existente em `users` |

### Convenções de Texto e Fórmulas (`MathText.tsx`)
- **Inline:** `$...$` (não pode cruzar quebra de linha; sem espaço imediatamente após o primeiro `$` ou antes do fechamento).
- **Bloco:** `$$...$$` (em parágrafo próprio separado por `\n\n`).
- **Decimais PT-BR:** usar `{,}` dentro do LaTeX (ex.: `$4{,}8\text{ cm}$`, `$0{,}625$`).
- **Milhar em LaTeX:** usar `\,` (ex.: `$1\,200$`, `$9\,000\text{ L}$`).
- **Unidades:** sempre em `\text{...}` (ex.: `$24\text{ cm}^2$`, `$11{,}2\text{ km/s}$`).
- **Moeda:** escrever `R$ 4.800,00` fora de cifrões matemáticos (`MathText` reconhece `R$ ` como texto comum).
- **Sem HTML/Markdown complexo:** apenas parágrafos separados por `\n\n`, listas simples com `- ` e subitens `(a)`, `(b)`, `(c)`.

---

## 3. Abordagem Pedagógica e Temática por Olimpíada

- **Mandacaru (`mandacaru`):** problemas contextualizados acessíveis, com elementos do cotidiano brasileiro e cultura nordestina (feiras, música, artesanato, agricultura, festas regionais, transporte local), estimulando leitura atenta e raciocínio lógico limpo.
- **Canguru (`canguru`):** enunciados curtos, criativos e elegantes de múltipla escolha (5 alternativas), com forte apelo visual, contagem, padrões, dobraduras, tabuleiros, malhas e lógica espacial. Progressão clara de 3 níveis de dificuldade (`facil` / `medio` / `dificil`).
- **OBMEP (`obmep`):**
  - *1ª Fase (`multipla_escolha`):* situações-problema criativas resolvíveis por uma ideia-chave limpa sem contas exaustivas.
  - *2ª Fase (`dissertativa`):* estrutura clássica com itens encadeados `(a)`, `(b)` e `(c)` de dificuldade crescente, exigindo justificativa clara.
- **OBM (`obm`):** enunciados concisos e matematicamente rigorosos. Na 1ª fase antiga, objetivas técnicas; na 2ª/3ª/Fase Única, dissertativas exigindo demonstração completa, construção de invariantes, teoria dos números, desigualdades, geometria sintética ou combinatória avançada.
- **Cactus (`cactus`):** múltipla escolha inclusiva e acolhedora, contextualizada na escola e no dia a dia de estudantes do Fundamental (`Nível A`, `Nível 1`, `Nível 2`), valorizando estimativa, interpretação e raciocínio lógico.
- **OMIF (`omif`):** matemática aplicada ao Ensino Médio Técnico (oficinas, sensores, programação, logística, produção, gráficos, geometria prática e probabilidade). 1ª fase objetiva; 2ª fase dissertativa com argumentação técnica.
- **OBA (`oba`):** questões científicas rigorosas e contextualizadas divididas entre **Astronomia (~70%)** e **Astronáutica (~30%, incluindo foguetes, propulsão, propelente, satélites, sondas, ISS e velocidades espaciais)**:
  - *Níveis 1 e 2 (`*-base`):* linguagem clara e lúdica, foco conceitual/observacional (Terra, atmosfera, rotação/translação, Lua, eclipses, Sistema Solar, foguetes/sondas/satélites).
  - *Nível 3 (`*-aprofundamento`):* coordenadas, solstícios/equinócios, marés, Leis de Kepler, gravitação, brilho/luminosidade, unidades astronômicas, exploração espacial e Programa Espacial Brasileiro.
  - *Nível 4 (`*-ensino-medio`):* quantitativo com cálculos físicos/astronômicos (Kepler, gravitação universal, Lei de Hubble, espectro eletromagnético/Doppler, evolução estelar, velocidades circular e de escape, razão de massa/propelente e órbitas).

---

## 4. Norma de Abstração e Identidade Visual por Olimpíada (Autonomia Editorial)

O pipeline **não** impõe uma única estética rígida e uniforme a todas as provas. Antes de produzir os lotes de cada olimpíada e nível, analisa-se de forma autônoma o **nível de abstração, a linguagem editorial e o perfil visual** próprios daquela prova a partir do seu corpus oficial e das normas visuais do site:

### A. Perfil Visual por Grau de Abstração
1. **Olimpíadas contextualizadas e lúdicas** (`obmep` Mirim/N1/N2, `canguru`, `mandacaru`, `cactus` e `oba` N1–N3):
   - Quando a questão envolver cena, objeto, personagem, tabuleiro, artesanato, natureza, astronomia ou situação cotidiana, produzir **ilustrações vetoriais coloridas, expressivas e bem trabalhadas, contextualizadas diretamente com o tema da questão** (`visualStyle: "ilustracao_contextualizada"`), utilizando as paletas temáticas curadas em `tools/question-pipeline/stage5_figures/svg_kit.py` (`canguru_ludico`, `obmep_ilustrado`, `mandacaru_nordeste`, `cactus_escolar`, `oba_espacial`).
   - Manter harmonia com o design editorial limpo do PreparOlímpia, alto contraste, tipografia legível (`Plus Jakarta Sans`) e zero poluição visual.
2. **Olimpíadas formais/abstratas e itens puramente analíticos** (`obm`, demonstrações da 2ª fase avançada, problemas algébricos/combinatórios puros e esquemas de precisão técnica da `omif` / `oba` N4):
   - Manter representações **formais, sóbrias e de alta precisão técnica/geométrica** (`visualStyle: "esquema_tecnico_formal"`, paletas `editorial_formal` ou `omif_tecnico`) ou **apenas texto** (`visualStyle: "texto_puro"`) quando a abstração pura for mais fiel à prova, sem ilustrações decorativas desnecessárias.
3. **Decisão caso a caso na Ficha Abstrata:**
   - Cada `AbstractCard` avalia o grau de abstração esperado pela olimpíada e pelo nível (ex.: OBMEP Mirim/N1 vs. N3; OBA N1–N2 vs. N4; OMIF técnico aplicado vs. OBM formal) para decidir tanto o registro narrativo do enunciado quanto o estilo da figura (`texto_puro`, `ilustracao_contextualizada` ou `esquema_tecnico_formal`).

### B. Padrão Técnico e QA Visual Obrigatório
- **Formato:** SVG vetorial limpo, salvo em produção em `client/public/figures/<olympiad>/<slug>.svg` (em staging durante validação: `.pipeline-work/03_staging_candidates/<lote>/figures/<olympiad>/<slug>.svg`).
- **Canvas:** `viewBox` proporcional (`360×220`, `400×250`, `420×260` ou `440×260`, respeitando `max-height: 360px` no CSS), com fundo explícito de alto contraste.
- **Tipografia:** `font-family="Plus Jakarta Sans, Arial, sans-serif"`, rótulos `12–16px`, contraste AA/AAA garantido (em fundos escuros espaciais da OBA, usar textos claros `#f8fafc` / cartões de legenda nítidos).
- **Acessibilidade e QA Visual:** todo SVG deve conter `role="img"` e `aria-label` descritivo e passar na checagem automatizada via **Playwright/Chromium** (`visual_qa.mjs` via `getBBox()`, garantindo zero corte fora do `viewBox` e zero sobreposição de textos) além de conferência visual dos PNGs renderizados.

---

## 5. Blindagem Jurídica — Método "Sala Limpa" e Auditoria Global

### A. Barreira Sala Limpa (Clean Room Design — Lei nº 9.610/98)
1. **Zona Restrita (`.pipeline-work/01_official_restricted/`):** armazena cache local de PDFs/textos oficiais extraídos e índice de `examquestiontags`. **Nunca versionada no Git** (listada no `.gitignore`). Acessada apenas pelos Estágios 1 (Extração), 2 (Ficha Abstrata) e 6 (Auditoria Anti-Plágio).
2. **Ficha Abstrata (`.pipeline-work/02_abstract_cards/`):** contém exclusivamente o esqueleto lógico/habilidade, conceito central, estrutura de dado vs pedido, nível, dificuldade, tema/subtópico e necessidade de figura — **zero** trechos literais, nomes, números ou cenário narrativo da questão oficial.
3. **Zona Limpa (Estágio 3 — Geração):** lê **apenas** a Ficha Abstrata + catálogo rotativo de contextos (`tools/question-pipeline/config/contexts.json`) + este guia. Trocar apenas nomes ou números ("maquiagem") é proibido; cenário, narrativa, valores e figura devem ser genuinamente inéditos.

### B. Validação por Código (Zero Erro de Gabarito)
- Toda questão determinística (Matemática e cálculos de Física/Astronomia/Astronáutica) acompanha uma prova executável em Python (`sympy`, `fractions`, `itertools`, checagem dimensional) que confirma:
  1. Valor/resultado exato da solução;
  2. Unicidade da alternativa correta entre `A`–`E` (sem empates nem duplicatas);
  3. Coerência entre `correctOption`, `options` e `authorSolution`.
- **Trava obrigatória de balanceamento de gabarito (A–E):** nos lotes de múltipla escolha (`A`–`E`), o validador (`stage4_verify/verify_batch.py`) e o persistidor (`stage7_persist/persist_batch.py`) bloqueiam automaticamente qualquer lote com viés de posição. A distribuição dos gabaritos deve permanecer balanceada em torno de **~20% para cada letra (`A, B, C, D, E`)**, variando deliberadamente a posição da resposta correta mesmo quando as alternativas numéricas estiverem ordenadas em ordem crescente (ajustando os distratores acima e abaixo do valor correto).
- Além disso, cada documento passa pelo **validador estrito Zod + sanitizador do próprio servidor** (`createQuestionSchema` + `sanitizeQuestionPayload`) e pelo **verificador de sintaxe KaTeX** compatível com `MathText.tsx`.

### C. Auditoria Anti-Plágio Global (1 contra Todas — v1.1 Reapertada)
Cada questão candidata é comparada contra:
- **Todo o corpus oficial** (todas as 4.259 entradas de `examquestiontags` + todos os enunciados oficiais extraídos dos PDFs disponíveis de todas as olimpíadas, anos e níveis);
- **Todo o banco autoral** (todas as questões já salvas em `questions` no MongoDB + todas as questões do lote em staging).

Camadas e limiares de bloqueio automático (configuráveis em `tools/question-pipeline/config/thresholds.json`):
1. **TF-IDF Palavras (1–2 grams) + Cosseno:** bloqueio se `>= 0.28` contra oficial ou `>= 0.45` contra outra autoral.
2. **TF-IDF Caracteres (3–5 grams wb) + Cosseno:** bloqueio se `>= 0.48` contra oficial (PDF completo) ou `>= 0.55` contra outra autoral.
3. **N-grams literais consecutivos (5-grams normalizados):** bloqueio imediato se houver `>= 1` **5-gram literal** idêntico contra o corpus oficial (`>= 2` contra autoral), mantendo em whitelist apenas conectivos puramente gramaticais e expressões matemáticas/científicas inevitáveis; além disso, bloqueio se houver `> 1` 4-gram de palavras de conteúdo idêntico contra oficial (`> 2` contra autoral).
4. **RapidFuzz (`token_set_ratio` / `partial_ratio`):** bloqueio se `partial_ratio >= 68` (para textos ≥ 60 chars) ou `token_set_ratio >= 65` contra oficial (`>= 72` contra autoral).
5. **Registro obrigatório de colisão:** qualquer bloqueio grava `status: "blocked"`, motivo detalhado e o **ID exato (`collisionId`)** da questão oficial ou autoral causadora, alimentando a lista de contextos proibidos na reescrita.

### D. Política de Promoção e Fila da Fase 2
- **Visibilidade na gravação:** todo lote 100% aprovado em todos os gates (Sala Limpa, prova Python, Zod/KaTeX, balanceamento A–E, Playwright SVG QA e Auditoria Global 1-vs-todas reapertada) é gravado diretamente no MongoDB com **`published: true`** via `persist_batch.py --publish --confirm-write`.
- **Ordem oficial da fila:** encerrar 100% de cada olimpíada da menor para a maior: `cactus` → `omif` → `oba` → `obm` → `mandacaru` → `canguru` → `obmep`, em lotes controlados de 20 a 30 questões por ciclo.

---

## 6. Funcionamento do Checkpoint e Retomada em Lotes

O estado global da expansão é controlado em `.pipeline-work/checkpoint.json` (com backups automáticos por lote em `.pipeline-work/04_audit_reports/`):

- **Chave única de cada slot oficial:** `officialRefId = "{olympiad}:{year}:{phase}:{level}:Q{questionNumber}"` (1:1 com os 4.259 documentos de `examquestiontags`).
- **Estados possíveis por item:**
  - `pending` — aguardando geração de ficha abstrata;
  - `abstracted` — ficha abstrata criada e sanitizada;
  - `staged` — questão autoral + figura + código de prova prontos em staging;
  - `verified` — aprovada em validação matemática/código + visual + schema + auditoria global 1-vs-todas;
  - `blocked` — bloqueada na auditoria ou validação (registra `reason` e `collisionIds[]` para reescrita);
  - `persisted` — gravada na coleção `questions` do MongoDB + registro salvo em `author_question_audits` (armazena `questionObjectId`).
- **Idempotência garantida:** ao retomar em qualquer sessão futura, a fila pula automaticamente itens em `verified`/`persisted` e contabiliza o progresso exato por olimpíada, nível, tema e dificuldade.
- **Rastreabilidade no MongoDB:** cada questão persistida em `questions` recebe um documento irmão na coleção `author_question_audits` com `{ questionId, officialRefId, batchId, abstractCardHash, codeProofPassed, visualQaPassed, auditScores, collisionHistory, pipelineVersion, createdAt }`.
