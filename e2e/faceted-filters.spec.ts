import { expect, test } from "@playwright/test";
import fs from "node:fs";
import path from "node:path";

interface SeedQuestion {
  olympiad: string;
  year: number;
  phase: string;
  level: string;
  questionNumber: number;
  title: string;
  summary: string;
  topic: string;
  subtopics: string[];
  difficulty: "facil" | "medio" | "dificil";
  examPdfUrl: string;
  answerKeyUrl?: string;
  solutionUrl?: string;
  officialPortalUrl?: string;
}

const seedPath = path.resolve("server/src/data/seeds/questionTags.json");
const seedData: Array<SeedQuestion & { _id: string }> = JSON.parse(
  fs.readFileSync(seedPath, "utf8")
).map((item: SeedQuestion, index: number) => ({
  ...item,
  _id: `q-${index + 1}`,
}));

function parseList(value: string | null): string[] {
  if (!value) return [];
  return value
    .split(",")
    .map((v) => v.trim())
    .filter(Boolean);
}

function buildApiResponse(urlString: string) {
  const url = new URL(urlString);
  const olympiads = parseList(url.searchParams.get("olympiad")).map((v) =>
    v.toLowerCase()
  );
  const years = parseList(url.searchParams.get("year")).map(Number);
  const levels = parseList(url.searchParams.get("level"));
  const phases = parseList(url.searchParams.get("phase"));
  const topics = parseList(url.searchParams.get("topic"));
  const difficulties = parseList(url.searchParams.get("difficulty"));

  const matches = (
    item: SeedQuestion,
    exclude?: "olympiad" | "year" | "level" | "phase" | "topic" | "difficulty"
  ) => {
    if (exclude !== "olympiad" && olympiads.length && !olympiads.includes(item.olympiad))
      return false;
    if (exclude !== "year" && years.length && !years.includes(item.year)) return false;
    if (exclude !== "level" && levels.length && !levels.includes(item.level)) return false;
    if (exclude !== "phase" && phases.length && !phases.includes(item.phase)) return false;
    if (exclude !== "topic" && topics.length && !topics.includes(item.topic)) return false;
    if (
      exclude !== "difficulty" &&
      difficulties.length &&
      !difficulties.includes(item.difficulty)
    )
      return false;
    return true;
  };

  const facet = <T extends string | number>(
    field: "olympiad" | "year" | "level" | "phase" | "topic" | "difficulty",
    getter: (item: SeedQuestion) => T,
    sorter: (a: { value: T; count: number }, b: { value: T; count: number }) => number
  ) => {
    const counts = new Map<T, number>();
    for (const item of seedData) {
      if (!matches(item, field)) continue;
      const val = getter(item);
      counts.set(val, (counts.get(val) || 0) + 1);
    }
    return Array.from(counts.entries())
      .map(([value, count]) => ({ value, count }))
      .sort(sorter);
  };

  const allMatching = seedData.filter((item) => matches(item));
  const items = allMatching
    .slice()
    .sort(
      (a, b) =>
        b.year - a.year ||
        a.phase.localeCompare(b.phase) ||
        a.level.localeCompare(b.level) ||
        a.questionNumber - b.questionNumber
    )
    .slice(0, 200);

  const facets = {
    olympiads: facet("olympiad", (i) => i.olympiad, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
    years: facet("year", (i) => i.year, (a, b) => b.value - a.value),
    levels: facet("level", (i) => i.level, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    phases: facet("phase", (i) => i.phase, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    topics: facet("topic", (i) => i.topic, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
    difficulties: facet("difficulty", (i) => i.difficulty, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
  };

  return {
    items,
    total: allMatching.length,
    returned: items.length,
    facets,
    filters: {
      olympiads: facets.olympiads.map((o) => o.value),
      years: facets.years.map((o) => o.value),
      levels: facets.levels.map((o) => o.value),
      phases: facets.phases.map((o) => o.value),
      topics: facets.topics.map((o) => o.value),
      difficulties: facets.difficulties.map((o) => o.value),
    },
  };
}

test.describe("Filtros multifacetados dependentes (examquestiontags)", () => {
  test.beforeEach(async ({ page }) => {
    await page.route("**/api/exam-questions**", async (route) => {
      const payload = buildApiResponse(route.request().url());
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify(payload),
      });
    });
  });

  test("permite multi-seleção, cálculo cruzado, sincronização na URL e PDF oficial", async ({
    page,
    isMobile,
  }) => {
    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });

    if (isMobile) {
      await page.getByRole("button", { name: /Filtros/i }).click();
    }

    // 1. Selecionar Canguru → deve manter apenas anos/níveis existentes para a Canguru
    const olympiadGroup = page.locator("fieldset.facet-group").filter({
      has: page.locator("legend", { hasText: /^Olimpíada/ }),
    });
    const yearGroup = page.locator("fieldset.facet-group").filter({
      has: page.locator("legend", { hasText: /^Ano/ }),
    });
    const levelGroup = page.locator("fieldset.facet-group").filter({
      has: page.locator("legend", { hasText: /^Nível/ }),
    });

    await olympiadGroup.getByText("Canguru", { exact: true }).click();
    await expect(page).toHaveURL(/olympiad=canguru/);

    // Nível exclusivo da OBMEP não deve aparecer para Canguru
    await expect(levelGroup.getByText("Nível 1", { exact: true })).toHaveCount(0);
    // Nível da Canguru deve aparecer
    await expect(levelGroup.getByText(/Nível B \(Benjamin\)/)).toBeVisible();

    // 2. Empilhar OBMEP junto com Canguru (união dentro do mesmo filtro)
    await olympiadGroup.getByText("OBMEP", { exact: true }).click();
    await expect(page).toHaveURL(/olympiad=canguru%2Cobmep|olympiad=canguru,obmep/);
    await expect(levelGroup.getByText("Nível 1", { exact: true })).toBeVisible();

    // 3. Selecionar múltiplos anos (2023 + 2024)
    await yearGroup.getByText("2024", { exact: true }).click();
    await yearGroup.getByText("2023", { exact: true }).click();
    await expect(page).toHaveURL(/year=2024%2C2023|year=2024,2023/);

    // 4. Recarregar página → estado deve permanecer sincronizado pela URL
    await page.reload({ waitUntil: "networkidle" });
    await expect(
      page.locator(".active-filter-chips").getByRole("button", {
        name: /Olimpíada: Canguru/i,
      })
    ).toBeVisible();
    await expect(
      page.locator(".active-filter-chips").getByRole("button", {
        name: /Olimpíada: OBMEP/i,
      })
    ).toBeVisible();
    await expect(
      page.locator(".active-filter-chips").getByRole("button", {
        name: /Ano: 2024/i,
      })
    ).toBeVisible();

    // 5. Verificar que os links de abertura continuam apontando para PDF oficial externo
    const pdfLinks = page.locator("a.btn-exam-primary");
    await expect(pdfLinks.first()).toBeVisible();
    const href = await pdfLinks.first().getAttribute("href");
    expect(href).toMatch(/^https?:\/\//);
    await expect(pdfLinks.first()).toHaveAttribute("target", "_blank");

    // 6. Zero overflow horizontal
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);

    // 7. Limpar filtros deve remover parâmetros da URL
    await page.getByRole("button", { name: "Limpar filtros" }).first().click();
    await expect(page).toHaveURL(/\/atividades\/matematica\/conteudos\/algebra$/);
  });

  test("selecionar ano 2018 remove olimpíadas sem questões em 2018", async ({
    page,
    isMobile,
  }) => {
    const sample2018 = seedData.filter((q) => q.year === 2018);
    const olympiadsIn2018 = new Set(sample2018.map((q) => q.olympiad));

    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });

    if (isMobile) {
      await page.getByRole("button", { name: /Filtros/i }).click();
    }

    const yearGroup = page.locator("fieldset.facet-group").filter({
      has: page.locator("legend", { hasText: /^Ano/ }),
    });
    const olympiadGroup = page.locator("fieldset.facet-group").filter({
      has: page.locator("legend", { hasText: /^Olimpíada/ }),
    });

    await yearGroup.getByText("2018", { exact: true }).click();
    await expect(page).toHaveURL(/year=2018/);

    if (!olympiadsIn2018.has("mandacaru")) {
      await expect(olympiadGroup.getByText("Mandacaru", { exact: true })).toHaveCount(0);
    }
    if (!olympiadsIn2018.has("canguru")) {
      await expect(olympiadGroup.getByText("Canguru", { exact: true })).toHaveCount(0);
    }
  });
});
