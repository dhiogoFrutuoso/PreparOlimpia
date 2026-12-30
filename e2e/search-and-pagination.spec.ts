import { expect, test } from "@playwright/test";

test.describe("Pesquisa global em listas, Ver mais (+10) e acervo OMIF/Cactus", () => {
  test("carrega 10 questões por vez, expande com Ver mais (+10) e pesquisa OMIF/Cactus em Conteúdos específicos", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica/conteudos/algebra", {
      waitUntil: "networkidle",
    });

    // Inicia carregando exatamente 10 questões
    const rows = page.locator(".mapped-question-row");
    await expect(rows).toHaveCount(10);
    await expect(page.locator(".results-summary")).toContainText("Mostrando 10 de");

    const loadMoreBtn = page.getByRole("button", { name: /Ver mais \(\+10\)/i });
    await expect(loadMoreBtn).toBeVisible();

    // Contraste WCAG AA na barra de pesquisa e no botão Ver mais
    const contrastCheck = await page.evaluate(() => {
      function parseRgb(raw: string): [number, number, number] {
        const m = raw.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)/);
        return m ? [Number(m[1]), Number(m[2]), Number(m[3])] : [0, 0, 0];
      }
      function lum([r, g, b]: [number, number, number]) {
        const lin = (c: number) => {
          const s = c / 255;
          return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
        };
        return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
      }
      function ratio(sel: string) {
        const el = document.querySelector(sel);
        if (!el) return 0;
        const st = getComputedStyle(el);
        const l1 = lum(parseRgb(st.color));
        const l2 = lum(parseRgb(st.backgroundColor));
        return Number(((Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05)).toFixed(2));
      }
      return {
        searchRatio: ratio(".list-search-input"),
        loadMoreRatio: ratio(".btn-load-more"),
      };
    });
    expect(contrastCheck.searchRatio).toBeGreaterThanOrEqual(4.5);
    expect(contrastCheck.loadMoreRatio).toBeGreaterThanOrEqual(4.5);

    // Clica em "Ver mais" -> passa para 20 questões
    await loadMoreBtn.click();
    await expect(rows).toHaveCount(20);
    await expect(page.locator(".results-summary")).toContainText("Mostrando 20 de");

    // OMIF e Cactus devem estar disponíveis no filtro de Olimpíada com rótulos corretos
    const olympiadSelect = page.locator("#topic-filter-olympiad");
    await expect(olympiadSelect.locator('option[value="omif"]')).toHaveText(/^OMIF \(/);
    await expect(olympiadSelect.locator('option[value="cactus"]')).toHaveText(/^Cactus \(/);

    // Pesquisa livre por olimpíada + ano + número da questão
    const searchInput = page.locator("#topic-questions-search");
    await searchInput.fill("OMIF 2026");
    await expect(page).toHaveURL(/q=OMIF\+2026|q=OMIF%202026/);
    await expect(rows.first()).toBeVisible();
    await expect(rows.first()).toContainText("OMIF 2026");

    // Limpar pesquisa via botão X
    await page.getByRole("button", { name: "Limpar pesquisa" }).click();
    await expect(searchInput).toHaveValue("");
    await expect(rows).toHaveCount(10);
  });

  test("Mistos oficiais carrega 10 em 10 e encontra questões da Cactus com resolução em vídeo", async ({
    page,
  }) => {
    await page.goto("/atividades/matematica/oficiais/mistos", {
      waitUntil: "networkidle",
    });

    const rows = page.locator(".mapped-question-row");
    await expect(rows).toHaveCount(10);
    await page.getByRole("button", { name: /Ver mais \(\+10\)/i }).click();
    await expect(rows).toHaveCount(20);

    const searchInput = page.locator("#oficiais-mistos-search");
    await searchInput.fill("Cactus 2023 Q01");
    await expect(rows.first()).toBeVisible();
    await expect(rows.first()).toContainText("Cactus 2023");
    await expect(rows.first()).toContainText("Q01");
    await expect(rows.first()).toContainText("Resolução (Vídeo)");
  });

  test("Provas antigas da OMIF (26 provas) e Cactus (14 provas) paginam 10 em 10 e aceitam pesquisa", async ({
    page,
  }) => {
    await page.goto("/olimpiadas/omif/provas", { waitUntil: "networkidle" });
    const examRows = page.locator(".exam-row");
    await expect(examRows).toHaveCount(10);
    await expect(page.getByRole("button", { name: /Ver mais \(\+10\)/i })).toBeVisible();

    await page.getByRole("button", { name: /Ver mais \(\+10\)/i }).click();
    await expect(examRows).toHaveCount(20);

    await page.locator("#past-exams-search").fill("2026");
    await expect(examRows.first()).toBeVisible();
    await expect(page.locator(".exam-year-group")).toHaveCount(1);

    await page.goto("/olimpiadas/cactus/provas", { waitUntil: "networkidle" });
    await expect(examRows).toHaveCount(10);
    await page.getByRole("button", { name: /Ver mais \(\+4\)/i }).click();
    await expect(examRows).toHaveCount(14);
  });

  test("Videoaulas, Trilhas e OBAFOG têm barra de pesquisa e carregamento 10 em 10", async ({
    page,
  }) => {
    await page.goto("/atividades/videoaulas", { waitUntil: "networkidle" });
    const videoRows = page.locator(".video-lesson-row");
    await expect(videoRows).toHaveCount(10);

    await page.getByRole("button", { name: /Ver mais \(\+10\)/i }).click();
    await expect(videoRows).toHaveCount(20);

    await page.locator("#videos-catalog-search").fill("geometria");
    await expect(page).toHaveURL(/q=geometria/);
    await expect(videoRows.first()).toBeVisible();
    await expect
      .poll(async () => videoRows.count())
      .toBeLessThanOrEqual(10);
    const countAfterSearch = await videoRows.count();
    expect(countAfterSearch).toBeGreaterThan(0);

    // Trilhas
    await page.goto("/trilhas/todas", { waitUntil: "networkidle" });
    await page.locator("#todas-trilhas-search").fill("OBMEP");
    await expect(page.locator(".showcase-card").first()).toContainText(/OBMEP/i);

    // OBAFOG cursos
    await page.goto("/atividades/astronomia/obafog", { waitUntil: "networkidle" });
    await page.locator("#obafog-courses-search").fill("segurança");
    await expect(page.locator(".course-catalog-row").first()).toContainText(/Segurança/i);
  });

  test("zero overflow horizontal em 360px com barra de pesquisa e botão Ver mais", async ({
    page,
  }) => {
    await page.setViewportSize({ width: 360, height: 800 });
    for (const route of [
      "/atividades/matematica/conteudos/algebra",
      "/atividades/videoaulas",
      "/olimpiadas/omif/provas",
      "/trilhas/todas",
    ]) {
      await page.goto(route, { waitUntil: "networkidle" });
      await expect(page.locator(".list-search-input").first()).toBeVisible();
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth > window.innerWidth + 1
      );
      expect(overflow, `Overflow horizontal detectado em ${route}`).toBe(false);
    }
  });
});
