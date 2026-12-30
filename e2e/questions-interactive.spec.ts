import { expect, test } from "@playwright/test";

const MOCK_QUESTIONS = [
  {
    _id: "q-alg-01",
    title: "Soma de quadrados simples",
    statement:
      "Se $x + y = 7$ e $xy = 10$, qual é o valor de $$x^2 + y^2$$?\n\nConsidere também que um caderno custa R$ 10 e uma caneta R$ 5.",
    olympiad: "obmep",
    level: "Nível 2",
    topic: "algebra",
    difficulty: "facil",
    type: "multipla_escolha",
    options: [
      { label: "A", text: "$19$" },
      { label: "B", text: "$29$" },
      { label: "C", text: "$39$" },
      { label: "D", text: "$49$" },
    ],
    correctOption: "B",
    hint: "Lembre-se da identidade $(x + y)^2 = x^2 + 2xy + y^2$.",
    authorSolution:
      "Elevando $x + y = 7$ ao quadrado, obtemos:\n\n$$(x + y)^2 = 49 \\implies x^2 + y^2 + 2(10) = 49$$\n\nLogo, $x^2 + y^2 = 29$.",
    isOriginal: true,
    sourceNote: "Questão autoral PreparOlímpia.",
  },
  {
    _id: "q-geo-02",
    title: "Área de triângulo retângulo",
    statement:
      "Um triângulo retângulo possui catetos medindo $6\\text{ cm}$ e $8\\text{ cm}$. Qual é a sua área?",
    olympiad: "canguru",
    level: "Nível 1",
    topic: "geometria",
    difficulty: "medio",
    type: "multipla_escolha",
    options: [
      { label: "A", text: "$14\\text{ cm}^2$" },
      { label: "B", text: "$24\\text{ cm}^2$" },
      { label: "C", text: "$48\\text{ cm}^2$" },
    ],
    correctOption: "B",
    hint: "Use $A = \\frac{b \\cdot h}{2}$ com os catetos como base e altura.",
    authorSolution: "Calculamos $A = \\frac{6 \\cdot 8}{2} = 24\\text{ cm}^2$.",
    isOriginal: true,
    sourceNote: "Questão autoral PreparOlímpia.",
  },
  {
    _id: "q-dis-03",
    title: "Paridade na soma de inteiros",
    statement:
      "Prove que a soma de dois números ímpares consecutivos é sempre divisível por $4$.",
    olympiad: "obm",
    level: "Nível 2",
    topic: "teoria-dos-numeros",
    difficulty: "dificil",
    type: "dissertativa",
    options: [],
    hint: "Escreva os ímpares consecutivos como $2k - 1$ e $2k + 1$.",
    authorSolution:
      "Sejam $2k - 1$ e $2k + 1$ dois ímpares consecutivos, com $k \\in \\mathbb{Z}$. A soma é:\n\n$$(2k - 1) + (2k + 1) = 4k$$\n\nComo $k$ é inteiro, $4k$ é múltiplo de $4$.",
    isOriginal: true,
    sourceNote: "Questão autoral PreparOlímpia.",
  },
];

function buildQuestionsResponse(urlString: string) {
  const url = new URL(urlString);
  const olympiad = (url.searchParams.get("olympiad") || "").toLowerCase();
  const topic = url.searchParams.get("topic") || "";
  const level = url.searchParams.get("level") || "";
  const difficulty = (url.searchParams.get("difficulty") || "").toLowerCase();
  const qParam = (url.searchParams.get("q") || "").trim().toLowerCase();
  const page = Number(url.searchParams.get("page") || "1");
  const pageSize = 2;

  const filtered = MOCK_QUESTIONS.filter((q) => {
    if (olympiad && q.olympiad !== olympiad) return false;
    if (topic && q.topic !== topic) return false;
    if (level && q.level !== level) return false;
    if (difficulty && q.difficulty !== difficulty) return false;
    if (qParam) {
      const hay = `${q.title} ${q.statement} ${q.olympiad} ${q.level} ${q.topic} ${q.difficulty}`.toLowerCase();
      if (!hay.includes(qParam)) return false;
    }
    return true;
  });

  const totalPages = Math.max(1, Math.ceil(filtered.length / pageSize));
  const start = (page - 1) * pageSize;
  const items = filtered.slice(start, start + pageSize);

  return {
    items,
    total: filtered.length,
    page,
    limit: pageSize,
    totalPages,
    hasMore: start + items.length < filtered.length,
    filters: {
      olympiads: ["canguru", "obm", "obmep"],
      topics: ["algebra", "geometria", "teoria-dos-numeros"],
      levels: ["Nível 1", "Nível 2"],
      difficulties: ["facil", "medio", "dificil"],
    },
  };
}

test.describe("Resolução interativa de questões (Etapa 4)", () => {
  test.beforeEach(async ({ page }) => {
    await page.route("**/api/questions**", async (route) => {
      const payload = buildQuestionsResponse(route.request().url());
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify(payload),
      });
    });

    await page.route("**/api/auth/me", async (route) => {
      await route.fulfill({
        status: 401,
        contentType: "application/json",
        body: JSON.stringify({ error: "Sessão ausente." }),
      });
    });
  });

  test("múltipla escolha, KaTeX, dica, solução, progresso local, paginação e dissertativa", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica/mistos", { waitUntil: "networkidle" });

    // KaTeX renderizado no enunciado e nas alternativas; moeda comum preservada como texto
    const firstCard = page.locator('[data-question-id="q-alg-01"]');
    await expect(firstCard).toBeVisible();
    await expect(firstCard.locator(".katex").first()).toBeVisible();
    await expect(firstCard.locator(".math-block .katex-display")).toBeVisible();
    await expect(firstCard).toContainText("R$ 10 e uma caneta R$ 5.");

    // Selecionar alternativa errada (A) e confirmar -> feedback imediato e destaque
    await firstCard.getByText("A", { exact: true }).click();
    const confirmBtn = firstCard.getByRole("button", { name: "Confirmar resposta" });
    const confirmBox = await confirmBtn.boundingBox();
    expect(confirmBox && confirmBox.height >= 44).toBe(true);
    await confirmBtn.click();

    await expect(firstCard.getByRole("status")).toContainText("Alternativa incorreta");
    await expect(firstCard.locator(".question-option-item.is-wrong")).toHaveCount(1);
    await expect(firstCard.locator(".question-option-item.is-correct")).toHaveCount(1);
    await expect(page.getByTestId("progress-resolved")).toHaveText("1");
    await expect(page.getByTestId("progress-correct")).toHaveText("0");

    // Abrir dica e solução comentada sob demanda
    const hintBtn = firstCard.getByRole("button", { name: "Ver dica" });
    await hintBtn.click();
    await expect(firstCard.locator(".hint-callout")).toBeVisible();
    await expect(firstCard.locator(".hint-callout .katex").first()).toBeVisible();

    const solBtn = firstCard.getByRole("button", { name: "Ver solução comentada" });
    await solBtn.click();
    await expect(firstCard.locator(".solution-callout")).toBeVisible();
    await expect(firstCard.locator(".solution-callout .katex-display")).toBeVisible();

    // Tentar novamente e acertar (B)
    await firstCard.getByRole("button", { name: "Tentar novamente" }).click();
    await firstCard.getByText("B", { exact: true }).click();
    await firstCard.getByRole("button", { name: "Confirmar resposta" }).click();
    await expect(firstCard.getByRole("status")).toContainText("Resposta correta!");
    await expect(page.getByTestId("progress-resolved")).toHaveText("1");
    await expect(page.getByTestId("progress-correct")).toHaveText("1");

    // Recarregar página e confirmar persistência em localStorage
    await page.reload({ waitUntil: "networkidle" });
    await expect(page.getByTestId("progress-resolved")).toHaveText("1");
    await expect(page.getByTestId("progress-correct")).toHaveText("1");
    await expect(
      page.locator('[data-question-id="q-alg-01"]').getByRole("status")
    ).toContainText("Resposta correta!");

    // Carregamento incremental via "Ver mais" (questão dissertativa)
    await page.getByRole("button", { name: /Ver mais/i }).click();
    const essayCard = page.locator('[data-question-id="q-dis-03"]');
    await expect(essayCard).toBeVisible();
    // Questão anterior continua visível após carregar mais
    await expect(page.locator('[data-question-id="q-alg-01"]')).toBeVisible();

    // Preencher rascunho, revelar solução e registrar autoavaliação
    await essayCard.locator("textarea").fill("Soma de 2k-1 e 2k+1 dá 4k.");
    await essayCard.getByRole("button", { name: "Ver solução comentada" }).click();
    await expect(essayCard.locator(".solution-callout")).toBeVisible();
    await essayCard
      .getByRole("button", { name: /Acertei \/ cheguei ao resultado/i })
      .click();
    await expect(page.getByTestId("progress-resolved")).toHaveText("2");
    await expect(page.getByTestId("progress-correct")).toHaveText("2");

    // Filtros completos (tema + olimpíada + nível + dificuldade)
    await page.locator("#filter-topic").selectOption("geometria");
    await expect(page).toHaveURL(/topic=geometria/);
    await expect(page).not.toHaveURL(/page=2/);
    await expect(page.locator('[data-question-id="q-geo-02"]')).toBeVisible();

    await page.locator("#filter-olympiad").selectOption("canguru");
    await page.locator("#filter-level").selectOption("Nível 1");
    await page.locator("#filter-difficulty").selectOption("medio");
    await expect(page).toHaveURL(/olympiad=canguru/);
    await expect(page).toHaveURL(/level=N%C3%ADvel\+1|level=N%C3%ADvel%201/);
    await expect(page).toHaveURL(/difficulty=medio/);

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("layout em 360px não apresenta overflow horizontal com fórmulas", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 780 });
    await page.goto("/atividades/matematica/mistos", { waitUntil: "networkidle" });
    await expect(page.locator('[data-question-id="q-alg-01"]')).toBeVisible();
    await page
      .locator('[data-question-id="q-alg-01"]')
      .getByRole("button", { name: "Ver solução comentada" })
      .click();

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });
});
