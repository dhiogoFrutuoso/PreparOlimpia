import { expect, test } from "@playwright/test";
import fs from "node:fs";
import path from "node:path";

interface SeedQuestion {
  area?: string;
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
  const areas = parseList(url.searchParams.get("area")).map((v) =>
    v.toLowerCase()
  );
  const olympiads = parseList(url.searchParams.get("olympiad")).map((v) =>
    v.toLowerCase()
  );
  const years = parseList(url.searchParams.get("year")).map(Number);
  const levels = parseList(url.searchParams.get("level"));
  const phases = parseList(url.searchParams.get("phase"));
  const topics = parseList(url.searchParams.get("topic"));
  const subtopics = parseList(url.searchParams.get("subtopic"));
  const difficulties = parseList(url.searchParams.get("difficulty"));
  const qRaw = (url.searchParams.get("q") || "").trim();
  const limit = Math.min(500, Math.max(1, Number(url.searchParams.get("limit") || "10") || 10));
  const skip = Math.max(0, Number(url.searchParams.get("skip") || "0") || 0);
  const tokens = qRaw
    ? qRaw
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLowerCase()
        .split(/\s+/)
        .filter(Boolean)
    : [];

  type Field =
    | "area"
    | "olympiad"
    | "year"
    | "level"
    | "phase"
    | "topic"
    | "subtopic"
    | "difficulty";

  const matches = (item: SeedQuestion, exclude?: Field) => {
    const itemArea = item.area || "matematica";
    if (exclude !== "area" && areas.length && !areas.includes(itemArea)) return false;
    if (exclude !== "olympiad" && olympiads.length && !olympiads.includes(item.olympiad))
      return false;
    if (exclude !== "year" && years.length && !years.includes(item.year)) return false;
    if (exclude !== "level" && levels.length && !levels.includes(item.level)) return false;
    if (exclude !== "phase" && phases.length && !phases.includes(item.phase)) return false;
    if (exclude !== "topic" && topics.length && !topics.includes(item.topic)) return false;
    if (
      exclude !== "subtopic" &&
      subtopics.length &&
      !item.subtopics.some((sub) => subtopics.includes(sub))
    )
      return false;
    if (
      exclude !== "difficulty" &&
      difficulties.length &&
      !difficulties.includes(item.difficulty)
    )
      return false;
    if (tokens.length > 0) {
      const hay = [
        item.title,
        item.summary,
        item.olympiad,
        item.year,
        item.level,
        item.phase,
        item.topic,
        item.difficulty,
        `q${item.questionNumber}`,
        `q${String(item.questionNumber).padStart(2, "0")}`,
        ...item.subtopics,
      ]
        .join(" ")
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLowerCase();
      if (!tokens.every((t) => hay.includes(t))) return false;
    }
    return true;
  };

  const facet = <T extends string | number>(
    field: Field,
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

  const subtopicCounts = new Map<string, number>();
  for (const item of seedData) {
    if (!matches(item, "subtopic")) continue;
    for (const sub of item.subtopics) {
      subtopicCounts.set(sub, (subtopicCounts.get(sub) || 0) + 1);
    }
  }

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
    .slice(skip, skip + limit);

  const facets = {
    areas: facet("area", (i) => i.area || "matematica", (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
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
    subtopics: Array.from(subtopicCounts.entries())
      .map(([value, count]) => ({ value, count }))
      .sort((a, b) => b.count - a.count || a.value.localeCompare(b.value, "pt-BR")),
    difficulties: facet("difficulty", (i) => i.difficulty, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
  };

  return {
    items,
    total: allMatching.length,
    returned: items.length,
    skip,
    limit,
    hasMore: skip + items.length < allMatching.length,
    facets,
    filters: {
      areas: facets.areas.map((o) => o.value),
      olympiads: facets.olympiads.map((o) => o.value),
      years: facets.years.map((o) => o.value),
      levels: facets.levels.map((o) => o.value),
      phases: facets.phases.map((o) => o.value),
      topics: facets.topics.map((o) => o.value),
      subtopics: facets.subtopics.map((o) => o.value),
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

  test("permite multi-seleção via select, linhas agrupadas por categoria, URL sync e PDF oficial", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });

    const olympiadSelect = page.locator("#topic-filter-olympiad");
    const yearSelect = page.locator("#topic-filter-year");
    const levelSelect = page.locator("#topic-filter-level");

    // Apenas a linha de Tema (padrão da rota) deve aparecer inicialmente
    await expect(
      page.locator(".facet-group").filter({ hasText: /^Olimpíada/i })
    ).toHaveCount(0);
    await expect(
      page.locator(".facet-group").filter({ hasText: /^Ano/i })
    ).toHaveCount(0);
    await expect(
      page.locator(".facet-group").filter({ hasText: /^Tema/i })
    ).toHaveCount(1);

    // 1. Selecionar Canguru → cria linha Olimpíada e filtra anos/níveis da Canguru
    await olympiadSelect.selectOption("canguru");
    await expect(page).toHaveURL(/olympiad=canguru/);

    await expect(
      levelSelect.locator("option", { hasText: /^Nível 1 \(/ })
    ).toHaveCount(0);
    await expect(
      levelSelect.locator("option", { hasText: /Nível B \(Benjamin\)/ })
    ).toHaveCount(1);

    // 2. Empilhar OBMEP junto com Canguru (união dentro do mesmo filtro)
    await olympiadSelect.selectOption("obmep");
    await expect(page).toHaveURL(/olympiad=canguru%2Cobmep|olympiad=canguru,obmep/);
    await expect(
      levelSelect.locator("option", { hasText: /^Nível 1 \(/ })
    ).toHaveCount(1);

    // 3. Selecionar múltiplos anos (2024 + 2023) → cria linha Ano separada abaixo de Olimpíada
    await yearSelect.selectOption("2024");
    await yearSelect.selectOption("2023");
    await expect(page).toHaveURL(/year=2024%2C2023|year=2024,2023/);

    // Ordem das linhas selecionadas: Olimpíada, Ano, Tema
    const groupTitles = await page.locator(".facet-group .facet-legend").allTextContents();
    expect(groupTitles).toEqual(["Olimpíada", "Ano", "Tema"]);

    // 4. Recarregar página → estado deve permanecer sincronizado pela URL
    await page.reload({ waitUntil: "networkidle" });
    await expect(
      page.getByRole("button", { name: /Remover filtro Olimpíada: Canguru/i })
    ).toBeVisible();
    await expect(
      page.getByRole("button", { name: /Remover filtro Olimpíada: OBMEP/i })
    ).toBeVisible();
    await expect(
      page.getByRole("button", { name: /Remover filtro Ano: 2024/i })
    ).toBeVisible();

    // 5. Remover filtro pelo X do card
    await page.getByRole("button", { name: /Remover filtro Ano: 2023/i }).click();
    await expect(page).toHaveURL(/year=2024(?!,)/);

    // 6. Verificar que os links de abertura continuam apontando para PDF oficial externo
    const pdfLinks = page.locator("a.btn-exam-primary");
    await expect(pdfLinks.first()).toBeVisible();
    const href = await pdfLinks.first().getAttribute("href");
    expect(href).toMatch(/^https?:\/\//);
    await expect(pdfLinks.first()).toHaveAttribute("target", "_blank");

    // 7. Zero overflow horizontal
    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);

    // 8. Limpar filtros deve remover parâmetros da URL
    await page.getByRole("button", { name: "Limpar filtros" }).first().click();
    await expect(page).toHaveURL(/\/atividades\/matematica\/conteudos\/algebra$/);
  });

  test("selecionar ano 2018 remove olimpíadas sem questões em 2018", async ({
    page,
  }) => {
    const sample2018 = seedData.filter((q) => q.year === 2018);
    const olympiadsIn2018 = new Set(sample2018.map((q) => q.olympiad));

    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });

    await page.locator("#topic-filter-year").selectOption("2018");
    await expect(page).toHaveURL(/year=2018/);

    const olympiadSelect = page.locator("#topic-filter-olympiad");

    if (!olympiadsIn2018.has("mandacaru")) {
      await expect(
        olympiadSelect.locator("option", { hasText: /^Mandacaru/ })
      ).toHaveCount(0);
    }
    if (!olympiadsIn2018.has("canguru")) {
      await expect(
        olympiadSelect.locator("option", { hasText: /^Canguru/ })
      ).toHaveCount(0);
    }
  });

  test("OBA permite filtrar pelas 6 categorias e por subtópico do edital", async ({
    page,
  }) => {
    await page.route("**/api/exam-questions/summary**", async (route) => {
      const counts: Record<string, number> = {};
      let total = 0;
      for (const item of seedData) {
        if (item.area === "astronomia" || item.area === "astronautica") {
          counts[item.topic] = (counts[item.topic] || 0) + 1;
          total += 1;
        }
      }
      await route.fulfill({
        status: 200,
        contentType: "application/json",
        body: JSON.stringify({ counts, total }),
      });
    });

    await page.goto("/atividades/astronomia/oba", { waitUntil: "networkidle" });

    // As 6 categorias devem aparecer como lista numerada compacta (igual Matemática)
    await expect(page.locator(".topic-index-row")).toHaveCount(6);

    // Clicar em Astronomia — Ensino Médio (Nível 4) leva à página dedicada da categoria
    await page.getByRole("link", { name: /Astronomia — Ensino Médio \(Nível 4\)/i }).click();
    await expect(page).toHaveURL(/\/atividades\/astronomia\/oba\/astronomia-ensino-medio$/);

    // Filtrar por subtópico usando o select compacto
    await page.locator("#oba-filter-subtopic").selectOption("lei-de-hubble");
    await expect(page).toHaveURL(/subtopic=lei-de-hubble/);

    await expect(page.locator(".mapped-question-row").first()).toBeVisible();
    const href = await page.locator("a.btn-exam-primary").first().getAttribute("href");
    expect(href).toMatch(/^https?:\/\//);

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth > window.innerWidth + 1
    );
    expect(overflow).toBe(false);
  });

  test("garante contraste WCAG AA (>= 4.5:1) em Resumo do tema e cards de questões mapeadas (Matemática e OBA)", async ({
    page,
  }) => {
    const checkContrast = async (selectors: string[]) => {
      const results = await page.evaluate((sels) => {
        function parseRgb(raw: string): [number, number, number, number] | null {
          const m = raw.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
          if (!m) return null;
          return [Number(m[1]), Number(m[2]), Number(m[3]), m[4] === undefined ? 1 : Number(m[4])];
        }
        function luminance([r, g, b]: [number, number, number]) {
          const toLin = (c: number) => {
            const s = c / 255;
            return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
          };
          return 0.2126 * toLin(r) + 0.7152 * toLin(g) + 0.0722 * toLin(b);
        }
        function getEffectiveBg(el: Element): [number, number, number] {
          let cur: Element | null = el;
          while (cur) {
            const parsed = parseRgb(getComputedStyle(cur).backgroundColor);
            if (parsed && parsed[3] > 0.5) return [parsed[0], parsed[1], parsed[2]];
            cur = cur.parentElement;
          }
          return [255, 255, 255];
        }

        return sels.map((sel) => {
          const el = document.querySelector(sel);
          if (!el) return { sel, missing: true, ratio: 0, fg: "", bg: "" };
          const fgParsed = parseRgb(getComputedStyle(el).color) || [0, 0, 0, 1];
          const bg = getEffectiveBg(el);
          const l1 = luminance([fgParsed[0], fgParsed[1], fgParsed[2]]);
          const l2 = luminance(bg);
          const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
          return {
            sel,
            missing: false,
            ratio: Number(ratio.toFixed(2)),
            fg: getComputedStyle(el).color,
            bg: `rgb(${bg.join(", ")})`,
          };
        });
      }, selectors);

      for (const r of results) {
        expect(r.missing, `Seletor ausente: ${r.sel}`).toBe(false);
        expect(
          r.ratio,
          `Contraste insuficiente em "${r.sel}" (fg=${r.fg}, bg=${r.bg})`
        ).toBeGreaterThanOrEqual(4.5);
      }
    };

    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });
    await expect(page.locator(".mapped-question-row").first()).toBeVisible();
    await checkContrast([
      ".topic-guide-band .topic-guide-heading",
      ".topic-guide-band .topic-guide-summary",
      ".topic-guide-band .topic-guide-subheading",
      ".topic-guide-band .topic-guide-list li",
      ".mapped-question-row h3",
      ".mapped-question-row .mapped-question-summary",
      ".mapped-question-row .subtopic-list li",
    ]);

    await page.goto("/atividades/astronomia/oba/astronomia-ensino-medio", {
      waitUntil: "networkidle",
    });
    await expect(page.locator(".mapped-question-row").first()).toBeVisible();
    await checkContrast([
      ".mapped-question-row h3",
      ".mapped-question-row .mapped-question-summary",
      ".mapped-question-row .subtopic-list li",
    ]);
  });
});
