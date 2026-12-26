import { expect, test } from "@playwright/test";
import authorQuestionsSeed from "../server/src/data/seeds/authorQuestions.json" with { type: "json" };
import pastExamsSeed from "../server/src/data/seeds/pastExams.json" with { type: "json" };

interface SeedQuestion {
  title: string;
  statement: string;
  olympiad: string;
  level: string;
  topic: string;
  subtopic?: string;
  competency?: string;
  difficulty: string;
  type: "multipla_escolha" | "dissertativa";
  options: Array<{ label: string; text: string }>;
  correctOption?: string;
  hint?: string;
  authorSolution?: string;
  isOriginal: boolean;
  sourceNote: string;
}

const QUESTIONS_WITH_IDS = (authorQuestionsSeed as SeedQuestion[]).map((q, i) => ({
  ...q,
  _id: `seed-q-${i + 1}`,
}));

const EXAMS_WITH_IDS = (pastExamsSeed as Array<Record<string, unknown>>).map((e, i) => ({
  ...e,
  _id: `seed-exam-${i + 1}`,
}));

async function setupApiMocks(page: import("@playwright/test").Page) {
  await page.route("**/api/questions**", async (route) => {
    const url = new URL(route.request().url());
    const olympiad = (url.searchParams.get("olympiad") || "").toLowerCase();
    const topic = url.searchParams.get("topic") || "";
    const subtopic = (url.searchParams.get("subtopic") || "").toLowerCase();
    const competency = (url.searchParams.get("competency") || "").toUpperCase();
    const difficulty = (url.searchParams.get("difficulty") || "").toLowerCase();
    const pageNum = Number(url.searchParams.get("page") || "1");
    const limit = Number(url.searchParams.get("limit") || "10");

    const filtered = QUESTIONS_WITH_IDS.filter((q) => {
      if (olympiad && q.olympiad !== olympiad) return false;
      if (topic && q.topic !== topic) return false;
      if (subtopic && (q.subtopic || "").toLowerCase() !== subtopic) return false;
      if (competency && (q.competency || "").toUpperCase() !== competency) return false;
      if (difficulty && q.difficulty !== difficulty) return false;
      return true;
    });

    const totalPages = Math.max(1, Math.ceil(filtered.length / limit));
    const start = (pageNum - 1) * limit;
    const items = filtered.slice(start, start + limit);

    await route.fulfill({
      status: 200,
      contentType: "application/json",
      body: JSON.stringify({
        items,
        total: filtered.length,
        page: pageNum,
        limit,
        totalPages,
        filters: {
          olympiads: [...new Set(QUESTIONS_WITH_IDS.map((q) => q.olympiad))],
          topics: [...new Set(QUESTIONS_WITH_IDS.map((q) => q.topic))],
          subtopics: [...new Set(QUESTIONS_WITH_IDS.map((q) => q.subtopic).filter(Boolean))],
          competencies: [...new Set(QUESTIONS_WITH_IDS.map((q) => q.competency).filter(Boolean))],
          levels: [...new Set(QUESTIONS_WITH_IDS.map((q) => q.level))],
          difficulties: ["facil", "medio", "dificil"],
        },
      }),
    });
  });

  await page.route("**/api/olympiads/*/exams**", async (route) => {
    const url = new URL(route.request().url());
    const match = /\/api\/olympiads\/([^/]+)\/exams/.exec(url.pathname);
    const slug = match?.[1] || "";
    const items = EXAMS_WITH_IDS.filter((e) => e.olympiad === slug);
    await route.fulfill({
      status: 200,
      contentType: "application/json",
      body: JSON.stringify({
        olympiad: slug,
        items,
        total: items.length,
        filters: {
          years: [...new Set(items.map((i) => Number(i.year)))].sort((a, b) => b - a),
          levels: [...new Set(items.map((i) => String(i.level)))],
          phases: [...new Set(items.map((i) => String(i.phase)))],
        },
      }),
    });
  });
}

test.describe("Etapa 7 — ENEM, Vestibulares, Concursos e Novas Olimpíadas", () => {
  test("ENEM exibe questões autorais, filtros por competência/tema, KaTeX e links oficiais do INEP", async ({
    page,
  }) => {
    await setupApiMocks(page);
    await page.goto("/atividades/matematica/enem", { waitUntil: "networkidle" });

    await expect(
      page.getByRole("heading", { name: "Matemática para o ENEM" })
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: /Provas e gabaritos no gov\.br/i })
    ).toHaveAttribute("href", /gov\.br\/inep/);
    await expect(
      page.getByRole("link", { name: /Repositório Institucional do INEP/i })
    ).toHaveAttribute("href", /hdl\.handle\.net/);

    await expect(page.locator("article.question-card-editorial")).toHaveCount(5);

    // Filtrar por competência C7
    await page.getByLabel("Competência").selectOption("C7");
    await expect(page.locator("article.question-card-editorial")).toHaveCount(2);

    // Filtrar por tema estatistica
    await page.getByLabel("Tema ENEM").selectOption("estatistica");
    await expect(page.locator("article.question-card-editorial")).toHaveCount(1);
    await expect(
      page.getByRole("heading", { name: /Mediana e média/i })
    ).toBeVisible();

    // Abrir solução comentada com KaTeX
    await page.getByRole("button", { name: /Ver solução comentada/i }).click();
    await expect(page.locator(".solution-callout .katex").first()).toBeVisible();
  });

  test("Vestibulares exibe listas com filtros e resolução comentada em KaTeX", async ({
    page,
  }) => {
    await setupApiMocks(page);
    await page.goto("/atividades/matematica/vestibulares", {
      waitUntil: "networkidle",
    });

    await expect(
      page.getByRole("heading", { name: "Matemática para Vestibulares" })
    ).toBeVisible();
    await expect(page.locator("article.question-card-editorial")).toHaveCount(4);

    await page.getByLabel("Assunto").selectOption("progressoes");
    await expect(page.locator("article.question-card-editorial")).toHaveCount(1);
    await page.getByRole("button", { name: /Ver solução comentada/i }).click();
    await expect(page.locator(".solution-callout .katex").first()).toBeVisible();
  });

  test("Concursos exibe foco em porcentagem, regra de três, juros, lógica e probabilidade", async ({
    page,
  }) => {
    await setupApiMocks(page);
    await page.goto("/atividades/matematica/concursos", {
      waitUntil: "networkidle",
    });

    await expect(
      page.getByRole("heading", { name: "Matemática para Concursos" })
    ).toBeVisible();
    await expect(page.locator("article.question-card-editorial")).toHaveCount(5);

    await page.getByLabel("Assunto").selectOption("juros");
    await expect(page.locator("article.question-card-editorial")).toHaveCount(1);
    await expect(
      page.getByRole("heading", { name: /Juros compostos/i })
    ).toBeVisible();

    // Responder corretamente e confirmar feedback imediato
    await page.locator("label.question-option-item").first().click();
    await page.getByRole("button", { name: /Confirmar resposta/i }).click();
    await expect(page.locator(".question-feedback-banner.is-correct")).toBeVisible();
  });

  test("Matemática hub não exibe badge 'Em breve' após liberação de ENEM, Vestibulares e Concursos", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica", { waitUntil: "networkidle" });
    await expect(page.locator("main").getByText(/Em breve/i)).toHaveCount(0);
    await expect(page.locator("main").getByRole("link", { name: /ENEM/i })).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Vestibulares/i })
    ).toBeVisible();
    await expect(
      page.locator("main").getByRole("link", { name: /Concursos/i })
    ).toBeVisible();
  });

  test("Guias e provas oficiais de Cactus e OMIF carregam corretamente", async ({
    page,
  }) => {
    await setupApiMocks(page);

    await page.goto("/olimpiadas", { waitUntil: "networkidle" });
    await expect(page.locator("main").getByRole("heading", { name: "Cactus" })).toBeVisible();
    await expect(page.locator("main").getByRole("heading", { name: "OMIF" })).toBeVisible();

    await page.goto("/olimpiadas/cactus", { waitUntil: "networkidle" });
    await expect(
      page.getByRole("heading", { name: /Olimpíada Cactus de Matemática/i })
    ).toBeVisible();

    await page.goto("/olimpiadas/cactus/provas", { waitUntil: "networkidle" });
    await expect(page.locator(".exam-row").first()).toBeVisible();

    await page.goto("/olimpiadas/omif", { waitUntil: "networkidle" });
    await expect(page.getByRole("heading", { name: "OMIF", exact: true })).toBeVisible();

    await page.goto("/olimpiadas/omif/provas", { waitUntil: "networkidle" });
    await expect(page.locator(".exam-row").first()).toBeVisible();
  });

  test("Zero overflow horizontal em 360px, 390px e 1440px nas novas rotas da Etapa 7", async ({
    page,
  }) => {
    test.setTimeout(90_000);
    await setupApiMocks(page);
    const routes = [
      "/atividades/matematica/enem",
      "/atividades/matematica/vestibulares",
      "/atividades/matematica/concursos",
      "/olimpiadas/cactus",
      "/olimpiadas/cactus/provas",
      "/olimpiadas/omif",
      "/olimpiadas/omif/provas",
    ];
    const viewports = [
      { width: 360, height: 740 },
      { width: 390, height: 844 },
      { width: 1440, height: 900 },
    ];

    for (const vp of viewports) {
      await page.setViewportSize(vp);
      for (const route of routes) {
        await page.goto(route, { waitUntil: "domcontentloaded" });
        await expect(page.locator("h1").first()).toBeVisible();
        await page.waitForTimeout(250);
        const overflow = await page.evaluate(() => {
          return document.documentElement.scrollWidth > window.innerWidth + 1;
        });
        expect(
          overflow,
          `Overflow horizontal detectado em ${route} (${vp.width}×${vp.height})`
        ).toBe(false);
      }
    }
  });
});
